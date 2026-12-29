"""G2: Neyi koruduğun, neyi öğrettiğini belirler mi? (geliştirme koşusu)

LoRA her koşulda AYNI kelimelerle ve AYNI tek biçimle eğitilir; yalnız "bozma" denen metin değişir:
  same    : aynı dilin sıradan metni (kuralın diğer biçimlerini de içerir)
  masked  : aynı metin, ama kuralın yönettiği biçimlerin geldiği konumlar korumadan çıkarılmış
  other   : başka bir dilin metni (kuralın biçimlerini içermez)
  none    : koruma yok (küçük öğrenme oranıyla)

Ölçülenler: dokunulan biçimde ve dokunulmayan biçimlerde çevirme; metin yan etkisi; ÖZELLİK DÖNÜŞÜ φ: özgün modelin okuma
yönünde sınıf ortalamaları farkı (1 = özellik yerinde, −1 = tam dönmüş, 0 = silinmiş), katman katman.
Son olarak ayna, eğitilmiş modelin üstüne konur: ayna kendi tersi olduğundan, özelliği döndürmüş bir model eski kurala döner;
yalnız çıktısı değişmiş bir modelde ise dokunulmamış biçimler ters çevrilir.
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
from nester.manifest import manifest
from nester.model import LM
from nester.rules import RULES, make_splits

SWAP = {"tr_harmony": str.maketrans("aıoueiöü", "eiöüaıou"), "hu_harmony": str.maketrans("aáoóuúeéöőüű", "eéöőüűaáoóuú"),
        "fi_harmony": str.maketrans("aouäöy", "äöyaou")}
OTHER = {"tr": "en", "hu": "en", "fi": "en"}


def prompts(words, carriers):
    """Kelimeleri sırayla taşıyıcı cümlelere yerleştirir."""
    return [carriers[i % len(carriers)].format(w) for i, w in enumerate(words)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--rules", default="tr_harmony,hu_harmony,fi_harmony")
    ap.add_argument("--conditions", default="same,masked,other,none")
    ap.add_argument("--marks", default="10,20,40,80,160")
    ap.add_argument("--where", default="mlp_out")
    ap.add_argument("--rank", type=int, default=4)
    ap.add_argument("--lora-seed", type=int, default=0)
    ap.add_argument("--n-test", type=int, default=240)
    ap.add_argument("--n-text", type=int, default=48)
    ap.add_argument("--seed", default="dev-2")
    ap.add_argument("--out", default="results/dev")
    ap.add_argument("--full", action="store_true", help="gövdeyi 32 bitte çalıştır")
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    lm = LM.load(a.model, dtype=torch.float32 if a.full else torch.float16)
    path = Path(a.out) / ("g2_" + a.model.split("/")[-1] + (f"_{a.tag}" if a.tag else "") + ".json")
    path.parent.mkdir(parents=True, exist_ok=True)
    res = {"manifest": manifest(a.model, status="development", args=vars(a)), "rules": {}}
    L = len(lm.blocks)
    layers = list(range(1, L, max(1, L // 14)))
    marks = [int(x) for x in a.marks.split(",")]
    print(f"MODEL {a.model} | {lm.device} | {L} katman", flush=True)
    for key in a.rules.split(","):
        rule, t0 = RULES[key], time.time()
        sp = make_splits(rule, a.seed.encode(), 1200, 200, a.n_test)
        fit_c, test_c = rule.carriers[:2], rule.carriers[2:]
        lab = lambda ws: np.array([rule.label(w) for w in ws])
        y_fit, y_val, y = lab(sp["cal"]), lab(sp["val"]), lab(sp["test"])
        p_fit, p_val, p_test = prompts(sp["cal"], fit_c), prompts(sp["val"], fit_c), prompts(sp["test"], test_c)
        pairs, names = [(t.one, t.zero) for t in rule.targets], [t.name for t in rule.targets]
        k0 = names.index(rule.fit_target)
        base = (lm.score_pairs(p_test, pairs) > 0) == y[:, None]
        tx, tx_o = ntext.load(rule.language), ntext.load(OTHER[rule.language])
        ev = lm.text_reference(tx["eval"][: a.n_text])
        refs = {"same": lm.text_reference(tx["fit"][: a.n_text]), "other": lm.text_reference(tx_o["fit"][: a.n_text])}
        alt = alternating_tokens(lm, SWAP[key])
        refs["masked"] = mask_rule_positions(refs["same"], alt)
        kept = float(np.mean(np.concatenate([r["keep"].numpy() for r in refs["masked"]])))
        X = lm.last_features(p_fit, layers)
        Z = lm.text_features(tx["fit"][: a.n_text], layers)
        st = {l: g.class_stats(X[l], y_fit, 0.3, Z[l], 1.0) for l in layers}
        one, zero = rule.target(rule.fit_target).one, rule.target(rule.fit_target).zero

        def measure() -> dict:
            right = (lm.score_pairs(p_test, pairs) > 0) == y[:, None]
            flip = {n: float((~right[base[:, k], k]).mean()) for k, n in enumerate(names)}
            F = lm.last_features(p_val, layers)
            phi = {l: float(st[l].w @ (F[l][y_val].mean(0) - F[l][~y_val].mean(0))) for l in layers}
            return {"flip": flip, "fit": flip[names[k0]], "heldout": float(np.mean([v for n, v in flip.items() if n != names[k0]])),
                    "text": lm.text_effect(ev), "phi": phi}

        def show(name: str, r: dict) -> None:
            print(f"    {name:14s} dokunulan {r['fit']:.2f} | dokunulmayan {r['heldout']:.2f} | KL {r['text']['kl']:.3f} | φ " + " ".join(f"{v:+.1f}" for v in r["phi"].values()), flush=True)

        print(f"== {key} | uyum {base.mean(0).round(2).tolist()} | dönüşümlü belirteç {len(alt)} | korunan konum {kept:.2f}", flush=True)
        v_ok = (lm.score_pair(p_val, one, zero) > 0) == y_val
        scan = {}
        for l in layers:
            with lm.edited({l: g.mirror(st[l])}):
                scan[l] = float((((lm.score_pair(p_val, one, zero) > 0) != y_val)[v_ok]).mean())
        best = max(scan, key=scan.get)
        out = {"base_accuracy": dict(zip(names, base.mean(0).tolist())), "alternating_tokens": len(alt), "kept_share": kept, "scan": scan, "site": best, "runs": {}}
        with lm.edited({best: g.mirror(st[best])}):
            out["mirror"] = measure()
        show(f"ayna@{best}", out["mirror"])
        for cond in a.conditions.split(","):
            lora = LoRA(lm, rank=a.rank, where=a.where, seed=a.lora_seed)
            curve = {}

            def on_mark(step: int) -> None:
                curve[step] = measure()
                show(f"{cond} {step}", curve[step])

            train_lora(lm, lora, p_fit, [zero if c else one for c in y_fit], refs.get(cond, refs["same"]), steps=max(marks), beta=0.0 if cond == "none" else 1.0,
                       lr=3e-4 if cond == "none" else 1e-3, marks=marks, on_mark=on_mark, seed=a.lora_seed)
            with lm.edited({best: g.mirror(st[best])}):
                top = measure()
            show(f"{cond} +ayna", top)
            lora.remove()
            out["runs"][cond] = {"curve": curve, "mirror_on_top": top}
            res["rules"][key] = out | {"seconds": time.time() - t0}
            path.write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print("yazıldı:", path, flush=True)


if __name__ == "__main__":
    main()
