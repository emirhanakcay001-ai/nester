"""G3: Kalkan deneyi: bir biçimde yapılan düzeltme kardeş biçimlere ne zaman yayılır? (geliştirme koşusu)

LoRA her koşulda aynı kelimelerle ve aynı TEK biçimle eğitilir. Yalnız "bozma" denen konumlar değişir:
  all          : sıradan metnin bütün konumları (kuralın bütün biçimleri korunur)
  open         : kuralın yönettiği biçimlerin geldiği konumlar serbest
  shield:<ek>  : open + yalnız o kardeş biçimin konumları korunur (kalkan sırayla her kardeşe verilir)
  local        : open ile aynı koruma; uyarlayıcı yalnız aynanın bulunduğu katmanda ve rütbe 1 (yer ve boyut eşit)
Tek cetvel (çıkışta her biçim için ρ, içeride her katman için φ): düzenlenmiş / özgün sınıf ayrımı.
  +1 kural yerinde · 0 silinmiş · −1 tam dönmüş
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
import torch

from nester import geometry as g
from nester import text as ntext
from nester.baselines import LoRA, alternating_tokens, mask_rule_positions, train_lora
from nester.lexicon import LEXICON
from nester.manifest import manifest
from nester.model import LM
from nester.prng import Sha256Prng
from nester.rules import RULES, make_splits

SWAP = {"tr_harmony": str.maketrans("aıoueiöü", "eiöüaıou"), "hu_harmony": str.maketrans("aáoóuúeéöőüű", "eéöőüűaáoóuú"),
        "fi_harmony": str.maketrans("aouäöy", "äöyaou")}
EN_VERBS = "is are was were has have does do needs need seems seem goes go makes make takes take comes come gets get says say uses use works work looks look wants want shows show includes include contains contain provides provide means mean becomes become remains remain stands stand lies lie exists exist begins begin runs run plays play helps help".split()


def prompts(words, carriers):
    """Kelimeleri sırayla taşıyıcı cümlelere yerleştirir."""
    return [carriers[i % len(carriers)].format(w) for i, w in enumerate(words)]


def rule_tokens(lm: LM, rule) -> list[int]:
    """Kuralın yönettiği bütün biçimlerin (ilk) belirteçleri: ek parçaları ya da uyum gösteren sözcükler."""
    first = {lm.encode_continuation(f)[0] for t in rule.targets for f in (t.one, t.zero)}
    if rule.key in SWAP:
        first |= set(alternating_tokens(lm, SWAP[rule.key]))
    elif rule.key == "en_number":
        first |= {i[0] for v in EN_VERBS if len(i := lm.encode_continuation(" " + v)) == 1}
    else:
        vocab = {lm.tok.decode([i]): i for i in range(len(lm.tok))}
        sw = lambda s: s[:-1] + {"o": "a", "a": "o"}[s[-1]]
        first |= {i for s, i in vocab.items() if s.startswith(" ") and s[1:].isalpha() and s[-1:] in ("o", "a") and sw(s) in vocab}
        first |= {lm.encode_continuation(x)[0] for x in (" el", " la", " este", " esta", " un", " una", " los", " las")}
    return sorted(first)


def split_classes(lm: LM, rule, tokens: list[int]) -> tuple[list[int], list[int]]:
    """Kural belirteçlerini sınıf 1 / sınıf 0 biçimleri diye ayır (serbest seçim ölçümü için)."""
    one, zero = {lm.encode_continuation(t.one)[0] for t in rule.targets}, {lm.encode_continuation(t.zero)[0] for t in rule.targets}
    if rule.key in SWAP:
        half = len(SWAP[rule.key]) // 2
        back, front = set(list(map(chr, SWAP[rule.key]))[:half]), set(list(map(chr, SWAP[rule.key]))[half:])
        for i in tokens:  # ek parçasında uyumu İLK ünlü gösterir
            v = next((c for c in lm.tok.decode([i]) if c in back or c in front), None)
            (one if v in back else zero).add(i) if v else None
    elif rule.key == "en_number":
        for a, b in zip(EN_VERBS[0::2], EN_VERBS[1::2]):
            x, z = lm.encode_continuation(" " + a), lm.encode_continuation(" " + b)
            sing, plur = (x, z)
            if len(sing) == len(plur) == 1:
                zero.add(sing[0]), one.add(plur[0])
    both = one & zero
    return sorted(one - both), sorted(zero - both)


class Bench:
    """Bir kural için sabit sınama düzeneği ve tek cetvel."""

    def __init__(self, lm: LM, rule, a):
        self.lm, self.rule, seed = lm, rule, a.seed.encode()
        sp = make_splits(rule, seed, 1200, 200, a.n_test)
        lab = lambda ws: np.array([rule.label(w) for w in ws])
        self.fit_c, self.test_c = rule.carriers[:2], rule.carriers[2:]
        self.p_fit, self.y_fit = prompts(sp["cal"], self.fit_c), lab(sp["cal"])
        self.p_val, self.y_val = prompts(sp["val"], self.fit_c), lab(sp["val"])
        self.p, self.y, self.words = prompts(sp["test"], self.test_c), lab(sp["test"]), sp["test"]
        self.pairs, self.names = [(t.one, t.zero) for t in rule.targets], [t.name for t in rule.targets]
        self.k0 = self.names.index(rule.fit_target)
        self.one, self.zero = self.pairs[self.k0]
        self.sets = {k: (prompts([w for w, _ in v], self.test_c), np.array([c for _, c in v])) for k, v in LEXICON[rule.key].items()}
        ctx = rule.context_items(Sha256Prng(seed + b"|ctx"), 60)
        if ctx:
            self.sets["context"] = ([p for p, _ in ctx], np.array([c for _, c in ctx]))
        L = len(lm.blocks)
        self.layers = list(range(1, L, max(1, L // 14)))
        self.tokens = rule_tokens(lm, rule)
        self.ids_one, self.ids_zero = split_classes(lm, rule, self.tokens)
        tx, other = ntext.load(rule.language), ntext.load("es" if rule.language == "en" else "en")
        self.fit_text = tx["fit"][: a.n_text]
        self.refs = lm.text_reference(self.fit_text)
        ev = lm.text_reference(tx["eval"][: a.n_text // 2])
        self.ev_other = lm.text_reference(other["eval"][: a.n_text // 2])
        self.ev = mask_rule_positions(ev, self.tokens)
        self.s0 = lm.score_pairs(self.p, self.pairs)
        self.set0 = {k: lm.score_pairs(p, self.pairs) for k, (p, _) in self.sets.items()}
        self.raw = {"base": self.s0.astype(np.float32)}
        X, Z = lm.last_features(self.p_fit, self.layers), lm.text_features(self.fit_text, self.layers)
        self.st = {l: g.class_stats(X[l], self.y_fit, 0.3, Z[l], 1.0) for l in self.layers}
        own = lm.score_pair(self.p_fit, self.one, self.zero)  # modelin kendi seçimi: aynaya LoRA'dan fazla bilgi vermez
        self.st_own = {l: g.class_stats(X[l], own > np.median(own), 0.3, Z[l], 1.0) for l in self.layers}
        ok = (lm.score_pair(self.p_val, self.one, self.zero) > 0) == self.y_val
        self.scan = {}
        for l in self.layers:
            with lm.edited({l: g.mirror(self.st_own[l])}):
                self.scan[l] = float((((lm.score_pair(self.p_val, self.one, self.zero) > 0) != self.y_val)[ok]).mean())
        self.site = max(self.scan, key=self.scan.get)

    def sep(self, s, y):
        return s[y].mean(0) - s[~y].mean(0)

    def measure(self, tag: str) -> dict:
        s = self.lm.score_pairs(self.p, self.pairs)
        self.raw[tag] = s.astype(np.float32)
        rho = self.sep(s, self.y) / self.sep(self.s0, self.y)
        ok0 = (self.s0 > 0) == self.y[:, None]
        flip = [float(((s[:, k] > 0) != self.y)[ok0[:, k]].mean()) for k in range(len(self.names))]
        out = {"rho": dict(zip(self.names, rho.round(4).tolist())), "flip": dict(zip(self.names, flip)), "rho_fit": float(rho[self.k0]),
               "rho_siblings": float(np.delete(rho, self.k0).mean()), "sets": {}}
        for k, (p, lab) in self.sets.items():
            z = self.lm.score_pairs(p, self.pairs)
            self.raw[f"{tag}|{k}"] = z.astype(np.float32)
            sg = np.where(lab, 1.0, -1.0)[:, None]
            good = (self.set0[k] * sg) > 0  # yalnız özgün modelin doğru bildiği öğeler
            out["sets"][k] = {n: {"n": int(good[:, i].sum()), "flip": float(((z * sg)[good[:, i], i] < 0).mean()) if good[:, i].any() else None} for i, n in enumerate(self.names)}
        F = self.lm.last_features(self.p_val, self.layers)
        out["phi"] = {l: float(self.st[l].w @ (F[l][self.y_val].mean(0) - F[l][~self.y_val].mean(0))) for l in self.layers}
        out["free"] = self.lm.free_choice(self.p, self.y, self.ids_one, self.ids_zero)
        out["text"] = self.lm.text_effect(self.ev) | {"other_language": self.lm.text_effect(self.ev_other)}
        return out


def line(name: str, r: dict) -> None:
    """Bir ölçümü ekrana tek satırda yazar."""
    print(f"  {name:22s} ρ " + " ".join(f"{k[:9]}:{v:+.2f}" for k, v in r["rho"].items()) + f" | φ ilk {list(r['phi'].values())[len(r['phi']) // 2]:+.1f} son {list(r['phi'].values())[-1]:+.1f}"
          f" | serbest: kural biçimi {r['free']['greedy_rule']:.2f}, ters {-1 if r['free']['greedy_reversed'] is None else r['free']['greedy_reversed']:.2f}"
          f" | KL kural-dışı {r['text']['nonrule_kl']:.3f} başka dil {r['text']['other_language']['kl']:.3f}", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--rules", default="tr_harmony,hu_harmony,en_number")
    ap.add_argument("--conditions", default="", help="boşsa: all,open,local ve her tek belirteçli kardeş için shield")
    ap.add_argument("--marks", default="40,80,160")
    ap.add_argument("--lora-seeds", default="0")
    ap.add_argument("--rank", type=int, default=4)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--n-test", type=int, default=400)
    ap.add_argument("--n-text", type=int, default=96)
    ap.add_argument("--seed", default="dev-3")
    ap.add_argument("--out", default="results/dev")
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    lm = LM.load(a.model, dtype=torch.float32 if a.full else torch.float16)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    stem = "g3_" + a.model.split("/")[-1] + (f"_{a.tag}" if a.tag else "")
    res = {"manifest": manifest(a.model, status="development", args=vars(a)), "rules": {}}
    marks = [int(x) for x in a.marks.split(",")]
    print(f"MODEL {a.model} | {lm.device} | {len(lm.blocks)} katman", flush=True)
    for key in a.rules.split(","):
        rule, t0 = RULES[key], time.time()
        B = Bench(lm, rule, a)
        acc = (((B.s0 > 0) == B.y[:, None]).mean(0)).round(3).tolist()
        single = [t for t in rule.heldout if len(lm.encode_continuation(t.one)) == len(lm.encode_continuation(t.zero)) == 1]
        conds = a.conditions.split(",") if a.conditions else ["all", "open", "local", *(f"shield:{t.name}" for t in single)]
        r = res["rules"][key] = {"accuracy": dict(zip(B.names, acc)), "site": B.site, "scan": B.scan, "rule_tokens": len(B.tokens), "reference": {}, "runs": {}}
        print(f"== {key} | uyum {acc} | ayna katmanı {B.site} | tek belirteçli kardeş {[t.name for t in single]}", flush=True)
        r["reference"]["base"] = B.measure("base_check")
        line("base", r["reference"]["base"])
        for name, t in {"mirror": g.mirror(B.st_own[B.site]), "mirror_true_labels": g.mirror(B.st[B.site]), "erase": g.erase(B.st_own[B.site]),
                        "random": g.random_mirror(B.st[B.site], np.random.default_rng(0))}.items():
            with lm.edited({B.site: t}):
                r["reference"][name] = B.measure(name)
            line(name, r["reference"][name])
        conts = [B.zero if c else B.one for c in B.y_fit]
        for seed in map(int, a.lora_seeds.split(",")):
            for cond in conds:
                if cond == "all":
                    refs = mask_rule_positions(B.refs, B.tokens, shield=B.tokens)
                elif cond.startswith("shield:"):
                    t = rule.target(cond.split(":")[1])
                    refs = mask_rule_positions(B.refs, B.tokens, shield=[lm.encode_continuation(t.one)[0], lm.encode_continuation(t.zero)[0]])
                else:
                    refs = mask_rule_positions(B.refs, B.tokens)
                n_sh = int(sum(x["shield"].sum() for x in refs)) if "shield" in refs[0] else 0
                must = [x for x in refs if n_sh and x["shield"].any()]
                lora = LoRA(lm, rank=1 if cond == "local" else a.rank, where="mlp_out", layers=[B.site] if cond == "local" else None, seed=seed)
                curve = {}
                train_lora(lm, lora, B.p_fit, conts, refs, steps=max(marks), lr=a.lr * (3 if cond == "local" else 1), marks=marks, seed=seed, must=must,
                           on_mark=lambda st: curve.__setitem__(st, B.measure(f"{cond}|s{seed}|{st}")))
                with lm.edited({B.site: g.mirror(B.st_own[B.site])}):
                    top = B.measure(f"{cond}|s{seed}|mirror_on_top")
                lora.remove()
                r["runs"][f"{cond}|s{seed}"] = {"shielded_positions": n_sh, "params": lora.n_params, "curve": curve, "mirror_on_top": top}
                line(f"{cond} s{seed} ({n_sh})", curve[max(marks)])
                line("   + ayna", top)
                r["seconds"] = time.time() - t0
                (out / f"{stem}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        np.savez_compressed(out / f"{stem}__{key}.npz", y=B.y, words=np.array(B.words), **{k.replace("|", "__").replace(":", "-"): v for k, v in B.raw.items()})
    print("yazıldı:", out / f"{stem}.json", flush=True)


if __name__ == "__main__":
    main()
