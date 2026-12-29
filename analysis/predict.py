"""Yayılma eğitimden ÖNCE tahmin edilebilir mi? (keşif)

Her (model, görev, kardeş) için eğitimsiz iki öngörü ile gerçekleşen yayılma karşılaştırılır:
  geometri : `head`   — yalnız çıkış satırlarının benzerliği
  özellik  : `mirror` — ortak iç özelliğin çevrilmesi
Yayılma = −J_kardeş(LoRA) / J_kardeş(özgün): 1 tam döndü, −1 hiç değişmedi. Aralık: hücreler üzerinden önyükleme (kardeşler bağımsız değildir).
Kullanım: python analysis/predict.py results/bench-dev
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

from nester.bench.report import load_cell, usable


def table(root: Path) -> list[dict]:
    """Kardeş biçim başına gerçekleşen yayılma ile iki öngörü (çıkış geometrisi, ortak özellik)."""
    out = []
    for p in sorted(root.glob("*/*/_session.json")):
        c = load_cell(p)
        lo = [r for r in c["runs"].get("lora", {}).values() if usable(r, c["info"]["base_j"][c["names"][0]])]
        if not c["valid"] or not lo or not c["runs"].get("head"):
            continue
        one = lambda e: next(iter(c["runs"][e].values()))["j"]
        for i, n in enumerate(c["names"]):
            if i and c["ok"][i]:
                b = c["info"]["base_j"][n]
                out.append({"model": c["info"]["manifest"]["model"].split("/")[-1], "n_params": c["info"]["manifest"].get("n_params"), "task": c["info"]["task"], "sibling": n, "seeds": len(lo),
                            "geometry": -one("head")[i] / b, "feature": -one("mirror")[i] / b, "actual": float(-np.mean([r["j"][i] for r in lo]) / b)})
    return out


def main(root: Path) -> None:
    rows = table(root)
    with open(root / "tahmin.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    y, cells = np.array([r["actual"] for r in rows]), [f"{r['model']}|{r['task']}" for r in rows]
    uniq = sorted(set(cells))
    idx = {u: [i for i, c in enumerate(cells) if c == u] for u in uniq}
    rng = np.random.default_rng(0)
    print(f"{len(rows)} kardeş, {len(uniq)} hücre; gerçekleşen yayılma ortanca {np.median(y):.2f}, en az {y.min():.2f}")
    for name in ("geometry", "feature"):
        x = np.array([r[name] for r in rows])
        bs = []
        for _ in range(2000):
            i = np.concatenate([idx[uniq[k]] for k in rng.integers(len(uniq), size=len(uniq))]).astype(int)
            if len(set(x[i])) > 2 and len(set(y[i])) > 2:
                bs.append(spearmanr(x[i], y[i]).statistic)
        print(f"{name:9s} Spearman {spearmanr(x, y).statistic:+.2f} [{np.quantile(bs, .025):+.2f}, {np.quantile(bs, .975):+.2f}] | ortalama mutlak hata {np.abs(np.clip(x, -1, 1) - y).mean():.2f}")
    print(f"{'sabit':9s} hep ortancayı tahmin etmenin hatası {np.abs(np.median(y) - y).mean():.2f}")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "results/bench-dev"))
