"""G1: Özellik mi, çıktı mı? (geliştirme koşusu)

Soru: bir kural TEK bir yüzey biçimi üzerinden değiştirildiğinde, aynı kuralın hiç dokunulmamış diğer biçimleri de
değişir mi? Aynı kelimelerle ve aynı tek biçimle hesaplanan/eğitilen yöntemler karşılaştırılır.

Koşullar: değiştirilmemiş; çıkış aynası; korumalı çıkış aynası; orta katman aynası (düz, eğik, korumalı); rastgele ayna;
silme; belirteç takası; korumalı LoRA (adım eğrisi). Ayrıca bir dilde hesaplanan aynanın diğer dillere etkisi.

Seçimler (katman, γ) yalnız doğrulama kümesinde ve yalnız dokunulan biçimle yapılır. Sınama taşıyıcı cümleleri hesapta kullanılmaz.
Kullanım: python experiments/g1_feature_vs_output.py --model Qwen/Qwen3-0.6B-Base --out results/dev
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
from nester.baselines import LoRA, train_lora
from nester.energy import EnergyMeter, idle_watts
from nester.manifest import manifest
from nester.model import LM
from nester.prng import Sha256Prng
from nester.rules import RULES, make_splits

try:
    from nester.lexicon import LEXICON
except ImportError:
    LEXICON = {}


def prompts(words, carriers):
    """Kelimeleri sırayla taşıyıcı cümlelere yerleştirir."""
    return [carriers[i % len(carriers)].format(w) for i, w in enumerate(words)]


class RuleRun:
    """Bir kuralın bütün ölçümleri: kelimeler, istatistikler, düzenlemeler, sonuçlar."""
    def __init__(self, lm: LM, rule, seed: bytes, n_test: int, n_text: int):
        self.lm, self.rule = lm, rule
        self.sp = make_splits(rule, seed, 1200, 200, n_test)
        self.fit_c, self.test_c = rule.carriers[:2], rule.carriers[2:]
        self.pairs = [(t.one, t.zero) for t in rule.targets]
        self.names = [t.name for t in rule.targets]
        self.k_fit = self.names.index(rule.fit_target)
        self.y = np.array([rule.label(w) for w in self.sp["test"]])
        self.p_test = prompts(self.sp["test"], self.test_c)
        lex = LEXICON.get(rule.key, {})
        self.sets = {k: (prompts([w for w, _ in v], self.test_c), np.array([c for _, c in v])) for k, v in lex.items()}
        ctx = rule.context_items(Sha256Prng(seed + b"|context|" + rule.key.encode()), 60)
        if ctx:
            self.sets["context"] = ([p for p, _ in ctx], np.array([c for _, c in ctx]))
        tx = ntext.load(rule.language)
        self.ref_fit = tx["fit"][:n_text]
        self.ref_eval = lm.text_reference(tx["eval"][:n_text])
        self.scores: dict[str, np.ndarray] = {}
        self.rows: dict[str, dict] = {}
        self.base = None

    def measure(self, name: str, **info) -> dict:
        s = self.lm.score_pairs(self.p_test, self.pairs)
        self.scores[name] = s.astype(np.float32)
        right = (s > 0) == self.y[:, None]
        if self.base is None:
            self.base = right
        row = {"info": info, "rule_accuracy": dict(zip(self.names, right.mean(0).round(4).tolist()))}
        flip = [float((~right[self.base[:, k], k]).mean()) if self.base[:, k].any() else None for k in range(len(self.names))]
        row["flip"] = dict(zip(self.names, flip))
        held = [f for k, f in enumerate(flip) if k != self.k_fit and f is not None]
        row["flip_fit"], row["flip_heldout_mean"] = flip[self.k_fit], float(np.mean(held))
        for tag, (ps, lab) in self.sets.items():
            z = self.lm.score_pairs(ps, self.pairs)
            self.scores[f"{name}|{tag}"] = z.astype(np.float32)
            row[tag + "_correct"] = dict(zip(self.names, ((z > 0) == lab[:, None]).mean(0).round(4).tolist()))
        row["text"] = self.lm.text_effect(self.ref_eval)
        self.rows[name] = row
        print(f"    {name:26s} dokunulan {row['flip_fit']:.2f} | dokunulmayan {row['flip_heldout_mean']:.2f} | metin KL {row['text']['kl']:.3f} aynı {row['text']['same_top1']:.2f}", flush=True)
        return row


def run_rule(lm: LM, rule, args, idle) -> tuple[RuleRun, dict]:
    """Bir kuralda ayna türlerini ve LoRA'yı aynı ölçümle dener."""
    print(f"== {rule.key}", flush=True)
    R = RuleRun(lm, rule, args.seed.encode(), args.n_test, args.n_text)
    R.measure("base")
    acc = R.rows["base"]["rule_accuracy"]
    print("    kurala uyum:", acc, flush=True)
    n_layers = len(lm.blocks)
    layers = list(range(args.first_layer, n_layers, args.layer_step))
    fit_w, val_w = R.sp["cal"], R.sp["val"]
    y_fit, y_val = (np.array([rule.label(w) for w in ws]) for ws in (fit_w, val_w))
    p_fit, p_val = prompts(fit_w, R.fit_c), prompts(val_w, R.fit_c)

    with EnergyMeter(idle) as em:
        t0 = lm.tokens_forward
        X = lm.last_features(p_fit, [*layers, "final"])
        tok_fit = lm.tokens_forward - t0
        Z = lm.text_features(R.ref_fit, [*layers, "final"])
        tok_text = lm.tokens_forward - t0 - tok_fit
    find_cost = {"words": len(fit_w), "tokens_words": tok_fit, "tokens_text": tok_text, "energy_all_layers": em.result}

    one, zero = rule.target(rule.fit_target).one, rule.target(rule.fit_target).zero
    v0 = (lm.score_pair(p_val, one, zero) > 0) == y_val

    def val_flip(edits) -> float:
        with lm.edited(edits):
            return float(((lm.score_pair(p_val, one, zero) > 0) != y_val)[v0].mean())

    with EnergyMeter(idle) as em:
        st = {s: g.class_stats(X[s], y_fit, 0.3) for s in [*layers, "final"]}
        scan = {l: val_flip({l: g.mirror(st[l])}) for l in layers}
    best = max(scan, key=scan.get)
    find_cost["energy_solve_and_scan"] = em.result
    gammas = {gm: val_flip({best: g.mirror(g.class_stats(X[best], y_fit, gm))}) for gm in (1.0, 0.3, 0.05)}
    print(f"    katman taraması: {({k: round(v, 2) for k, v in scan.items()})} -> {best}; γ: {({k: round(v, 2) for k, v in gammas.items()})}", flush=True)

    mir = {
        "mirror_final": {"final": g.mirror(st["final"])},
        "mirror_final_guard": {"final": g.mirror(g.class_stats(X["final"], y_fit, 0.3, Z["final"], 1.0))},
        "mirror_mid": {best: g.mirror(st[best])},
        "mirror_mid_plain": {best: g.mirror(g.class_stats(X[best], y_fit, 1.0))},
        "mirror_mid_guard": {best: g.mirror(g.class_stats(X[best], y_fit, 0.3, Z[best], 1.0))},
        "random_mid": {best: g.random_mirror(st[best], np.random.default_rng(0))},
        "erase_mid": {best: g.erase(st[best])},
    }
    for name, ed in mir.items():
        with lm.edited(ed):
            R.measure(name, site=str(next(iter(ed))))
    i1, i0 = lm.encode_continuation(one), lm.encode_continuation(zero)
    if len(i1) == len(i0) == 1:
        with lm.tokens_swapped([(i1[0], i0[0])]):
            R.measure("token_swap")

    if not args.no_lora:
        refs = lm.text_reference(R.ref_fit)
        for where in args.lora_where.split(","):
            lora = LoRA(lm, rank=args.rank, where=where, seed=args.lora_seed)
            spent = {"tokens": 0, "seconds": 0.0, "joule": 0.0}
            state = {"t": time.perf_counter(), "tok": lm.tokens_forward, "em": EnergyMeter(idle).__enter__()}

            def on_mark(step: int) -> None:
                state["em"].__exit__()
                spent["tokens"] += lm.tokens_forward - state["tok"]
                spent["seconds"] += time.perf_counter() - state["t"]
                j = state["em"].result["joule_net"]
                spent["joule"] = None if j is None or spent["joule"] is None else spent["joule"] + j
                R.measure(f"lora_{where}_{step}", steps=step, params=lora.n_params, **spent)
                state.update(t=time.perf_counter(), tok=lm.tokens_forward, em=EnergyMeter(idle).__enter__())

            marks = [int(x) for x in args.marks.split(",")]
            train_lora(lm, lora, p_fit, [zero if c else one for c in y_fit], refs, steps=max(marks), beta=args.beta, lr=args.lr,
                       marks=marks, on_mark=on_mark, seed=args.lora_seed)
            state["em"].__exit__()
            lora.remove()
    out = {"carriers_fit": R.fit_c, "carriers_test": R.test_c, "site_mid": best, "scan_val": scan, "gamma_val": gammas, "find_cost": find_cost,
           "maha2": {str(s): v.maha2 for s, v in st.items()}, "rows": R.rows}
    return R, {"out": out, "mirror": mir["mirror_mid"], "st": st}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--rules", default=",".join(RULES))
    ap.add_argument("--out", default="results/dev")
    ap.add_argument("--seed", default="dev-1")
    ap.add_argument("--n-test", type=int, default=400)
    ap.add_argument("--n-text", type=int, default=60)
    ap.add_argument("--first-layer", type=int, default=2)
    ap.add_argument("--layer-step", type=int, default=2)
    ap.add_argument("--marks", default="20,40,80,160,320")
    ap.add_argument("--lora-where", default="mlp_out")
    ap.add_argument("--rank", type=int, default=4)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--beta", type=float, default=1.0)
    ap.add_argument("--lora-seed", type=int, default=0)
    ap.add_argument("--no-lora", action="store_true")
    ap.add_argument("--full", action="store_true", help="gövdeyi 32 bitte çalıştır")
    ap.add_argument("--tag", default="")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    stem = "g1_" + args.model.split("/")[-1] + (f"_{args.tag}" if args.tag else "")
    lm = LM.load(args.model, dtype=torch.float32 if args.full else torch.float16)
    idle = idle_watts(10) if lm.device == "cuda" else None
    res = {"manifest": manifest(args.model, status="development", args=vars(args), idle_watts=idle), "rules": {}, "cross": {}}
    print(f"MODEL {args.model} | {lm.device} | {len(lm.blocks)} katman | boşta {idle and round(idle, 1)} W", flush=True)
    runs, store = {}, {}
    for key in args.rules.split(","):
        t0 = time.time()
        R, extra = run_rule(lm, RULES[key], args, idle)
        runs[key], store[key] = R, extra
        res["rules"][key] = extra["out"] | {"seconds": time.time() - t0}
        np.savez_compressed(out / f"{stem}__{key}.npz", y=R.y, words=np.array(R.sp["test"]), **{k.replace("|", "__"): v for k, v in R.scores.items()})
        (out / f"{stem}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print("== Diller arası: satırdaki dilde hesaplanan orta katman aynası, sütundaki kurala uygulanınca (dokunulan biçimde çevirme)", flush=True)
    for a in runs:
        res["cross"][a] = {}
        with lm.edited(store[a]["mirror"]):
            for b, R in runs.items():
                s = lm.score_pairs(R.p_test, R.pairs)
                right = (s > 0) == R.y[:, None]
                res["cross"][a][b] = [float((~right[R.base[:, k], k]).mean()) for k in range(len(R.names))]
        print("   ", a, {b: round(v[runs[b].k_fit], 2) for b, v in res["cross"][a].items()}, flush=True)
    (out / f"{stem}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print("yazıldı:", out / f"{stem}.json", flush=True)


if __name__ == "__main__":
    main()
