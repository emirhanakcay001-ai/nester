"""Ana görsel: hangi koşulda hangi kardeş biçim döndü? (ρ ısı haritası; +1 kural yerinde, 0 silinmiş, −1 tam dönmüş)

Kullanım: python analysis/fig_shield.py results/dev/g3_<model>.json   → aynı klasörde fig_<model>_<kural>.png ve .csv
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
from matplotlib.colors import Normalize

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "analysis"), str(ROOT)]
from gorsel_notu import note  # noqa: E402
from gorsel_stil import INK, INK2, SIGNED, footer, header, ink_on, plt, save  # noqa: E402

LANGUAGE = {"tr": "Turkish", "hu": "Hungarian", "fi": "Finnish", "en": "English", "es": "Spanish"}
LABEL = {"all": "Protect all forms of the rule", "open": "Protect only text without the rule", "local": "Same, one layer, rank 1", "mirror": "Reference: feature mirrored",
         "erase": "Reference: feature erased", "random": "Reference: random direction"}


def rows_of(r: dict) -> list[tuple[str, dict, str | None]]:
    """Görselin satırları: başvuru müdahaleleri ve koşulların tohum ortalamaları."""
    out = [(LABEL[k], r["reference"][k]["rho"], None) for k in ("random", "erase", "mirror") if k in r["reference"]]
    groups: dict[str, list[dict]] = {}
    for name, run in r["runs"].items():
        groups.setdefault(name.split("|")[0], []).append(run["curve"][max(run["curve"], key=int)]["rho"])
    for cond, rs in groups.items():
        mean = {k: float(np.mean([x[k] for x in rs])) for k in rs[0]}
        sh = cond.split(":")[1] if ":" in cond else None
        out.append((f"Protect only “{sh.replace('_', ' ')}”" if sh else LABEL.get(cond, cond), mean, sh))
    return out


def draw(path: Path) -> None:
    """Bir kaydın her kuralı için kalkan görselini ve sayı tablosunu yazar."""
    d = json.loads(path.read_text())
    model = d["manifest"]["model"].split("/")[-1]
    from nester.rules import RULES

    for key, r in d["rules"].items():
        if not r["runs"]:
            continue
        rule, rows = RULES[key], rows_of(r)
        shown = [t for t in rule.targets if all(t.name in row for _, row, _ in rows)]  # kayıttan sonra kurala eklenen biçimler o kayıtta ölçülmemiştir
        names = [t.name for t in shown]
        M = np.array([[row[n] for n in names] for _, row, _ in rows])
        fig, ax = plt.subplots(figsize=(1.0 * len(names) + 3.0, 0.37 * len(rows) + 1.75), dpi=180)
        norm = Normalize(-1, 1)
        for i, (_, _, sh) in enumerate(rows):
            for j, n in enumerate(names):
                fill = SIGNED(norm(np.clip(M[i, j], -1, 1)))
                kept = sh == n  # kalkanın bulunduğu göze: kalın çerçeve (kimlik yalnız renge bağlı değildir)
                ax.add_patch(plt.Rectangle((j - 0.485, i - 0.46), 0.97, 0.92, fc=fill, ec=INK if kept else "none", lw=1.8 if kept else 0, zorder=3 if kept else 2))
                ax.text(j, i, f"{round(M[i, j], 2) + 0.0:+.2f}".replace("-", "−"), ha="center", va="center", fontsize=8.5, color=ink_on(fill), fontweight="bold" if kept else None, zorder=4)
        ax.axhline(2.5, color=INK2, lw=1, zorder=1)  # üstte cetvelin bilinen noktaları, altta deney koşulları
        ax.set_xlim(-0.52, len(names) - 0.48)
        ax.set_ylim(len(rows) - 0.48, -0.52)
        ax.set_xticks(range(len(names)), [f"{t.one.strip()}/{t.zero.strip()}" + ("\n(trained)" if t.name == rule.fit_target else "") for t in shown], linespacing=1.1)
        ax.set_yticks(range(len(rows)), [x for x, _, _ in rows])
        ax.xaxis.tick_top()
        seeds = len({k.split("|")[1] for k in r["runs"]})
        top = header(fig, f"{model} · {LANGUAGE.get(rule.language, rule.language)}: rule strength after changing one form", "+1 rule intact · 0 erased · −1 reversed. Outlined: the protected form.")
        bottom = footer(fig, f"{seeds} training seed{'s' if seeds > 1 else ''}, made-up words. {note(path.parent)}")
        fig.tight_layout(rect=(0.004, bottom, 0.99, top))
        out = str(path.with_name(f"fig_{path.stem}_{key}"))
        save(fig, out + ".png")
        with open(out + ".csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["condition", *names])
            w.writerows([lab, *(round(row[n], 4) for n in names)] for lab, row, _ in rows)
        print(out + ".png")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        draw(Path(a))
