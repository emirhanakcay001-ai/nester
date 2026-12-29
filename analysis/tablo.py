"""Ham puanlardan ρ tablosu ve %95 önyükleme aralıkları. Kullanım: python analysis/tablo.py results/dev/g3_<model>.json"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from nester.stats import separation_ratio_ci


def main(path: Path) -> None:
    d = json.loads(path.read_text())
    for key, r in d["rules"].items():
        f = path.with_name(f"{path.stem}__{key}.npz")
        if not f.exists():
            continue
        z, names = np.load(f, allow_pickle=False), list(r["accuracy"])
        print(f"\n### {d['manifest']['model']} · {key} · özgün uyum {r['accuracy']}\n\n| Koşul | " + " | ".join(names) + " | φ orta / son katman |\n|" + "---|" * (len(names) + 2))
        last = {name: max(run["curve"], key=int) for name, run in r["runs"].items()}
        items = [(k, k, r["reference"][k]) for k in r["reference"]] + [(n, f"{n}|{last[n]}".replace("|", "__").replace(":", "-"), r["runs"][n]["curve"][last[n]]) for n in r["runs"]]
        for name, arr, m in items:
            v, lo, hi = separation_ratio_ci(z[arr], z["base"], z["y"])
            phi = list(m["phi"].values())
            print(f"| {name} | " + " | ".join(f"{a:+.2f} [{b:+.2f}, {c:+.2f}]" for a, b, c in zip(v, lo, hi)) + f" | {phi[len(phi) // 2]:+.2f} / {phi[-1]:+.2f} |")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        main(Path(a))
