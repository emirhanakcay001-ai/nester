"""SpreadBench görselleri.  python analysis/figures.py results/bench-dev   → <kök>/figures/*.png

  spread_<görev>  : kardeş biçimler ne kadar döndü (korumasız), "yalnız çıkış geometrisi" payıyla
  guard_<görev>   : koruma etkisi; kendi biçimine ve diğer kardeşlere taşan (plaseboya göre, eşleştirilmiş)
  dose_<görev>    : koruma örneği sayısına göre iki etki
  cell_<model>_<görev> : tek hücrenin J ısı haritası

Yazılar İngilizcedir. Renkler ve yerleşim ``analysis/gorsel_stil.py`` içindedir.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from matplotlib.colors import Normalize

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gorsel_stil import AQUA, BLUE, INK, INK2, ORANGE, SIGNED, SURFACE, axes_style, footer, header, ink_on, legend_below, plt, save  # noqa: E402
from model_boyu import published  # noqa: E402

from nester.bench.report import contrasts, load_cell  # noqa: E402

TASK = {"en_number": "English verb agreement (is/are changed)", "hu_harmony": "Hungarian vowel harmony (-ban/-ben changed)", "tr_harmony": "Turkish vowel harmony (-lar/-ler changed)",
        "en_sentiment": "Product reviews (good/bad changed)", "fi_harmony": "Finnish vowel harmony (-issa/-issä changed)", "es_gender": "Spanish gender agreement (nuevo/nueva changed)"}


def true_size(r: dict) -> int:
    """Modelin yayımlanan parametre sayısı (``analysis/model_boyu.py``)."""
    return published(r["model"], r["n_params"])


def _size(n) -> str:
    return "" if not n else f"{n / 1e9:.1f}B" if n >= 1e9 else f"{n / 1e6:.0f}M"


def _err(ax, y, est, color, marker, label=None):
    """Kestirim ve aralığı; aralığı olmayan (üçten az tohum) kestirim içi boş çizilir."""
    m, lo, hi = est
    if lo is not None:
        ax.plot([lo, hi], [y, y], color=color, lw=2, zorder=2)
    ax.plot([m], [y], marker=marker, ms=7.6, color=color if lo is not None else SURFACE, mec=color if lo is None else SURFACE, mew=1.5 if lo is None else 1.1, ls="", zorder=3, label=label)


def _note(rows: list[dict], status: str) -> str:
    lo, hi = min(r["seeds"] for r in rows), max(r["seeds"] for r in rows)
    return f"{status} runs; training seeds per point: {lo if lo == hi else f'{lo}–{hi}'}. Bars: 95% t intervals over seeds; hollow marker: fewer than 3 seeds."


def forest(rows: list[dict], task: str, out: Path, status: str) -> None:
    """Yayılma, kendi etkisi ve taşma: model model nokta ve aralık."""
    sp = sorted((r for r in rows if r["contrast"] == "spread"), key=true_size)
    if sp:
        fig, ax = plt.subplots(figsize=(6.8, 0.36 * len(sp) + 2.1), dpi=180)
        axes_style(ax, "x")
        ax.axvline(0, color=INK2, lw=0.8, zorder=1)
        for i, r in enumerate(sp):
            if r["geometry_only"] is not None:
                ax.plot([r["geometry_only"]], [i], marker="D", ms=6, color=INK2, ls="", label="output geometry alone" if i == 0 else None, zorder=2)
            _err(ax, i, r["est"], BLUE, "o", "after fine-tuning on one form" if i == 0 else None)
        ax.set_yticks(range(len(sp)), [f"{r['model']} ({_size(true_size(r))})" for r in sp])
        ax.set_xlim(-1.05, 1.05)
        ax.set_ylim(-0.6, len(sp) - 0.4)
        ax.set_xlabel("Untouched sibling forms:  −1 still follow the rule · 0 rule lost · +1 reversed")
        top = header(fig, "Does the change spread?", TASK.get(task, task))
        bottom = legend_below(fig, *ax.get_legend_handles_labels(), bottom=footer(fig, _note(sp, status)))
        fig.tight_layout(rect=(0.004, bottom, 0.99, top))
        save(fig, out / f"spread_{task}.png")
    k = max((r["k"] for r in rows if r["contrast"] == "own" and r["k"] == 16), default=None) or max((r["k"] for r in rows if r["contrast"] == "own"), default=None)
    own = {r["model"]: r for r in rows if r["contrast"] == "own" and r["k"] == k}
    spill = {r["model"]: r for r in rows if r["contrast"] == "spill" and r["k"] == k}
    if own:
        ms = sorted(own, key=lambda m: true_size(own[m]))
        fig, ax = plt.subplots(figsize=(6.8, 0.42 * len(ms) + 2.1), dpi=180)
        axes_style(ax, "x")
        ax.axvline(0, color=INK2, lw=0.8, zorder=1)
        for i, m in enumerate(ms):
            _err(ax, i + 0.15, own[m]["est"], ORANGE, "s", "effect on the guarded form" if i == 0 else None)
            if m in spill:
                _err(ax, i - 0.15, spill[m]["est"], AQUA, "^", "effect on the other siblings" if i == 0 else None)
        ax.set_yticks(range(len(ms)), [f"{m} ({_size(true_size(own[m]))})" for m in ms])
        ax.set_ylim(-0.6, len(ms) - 0.4)
        ax.set_xlabel("Protection relative to placebo guards (0 = none, +2 = complete)")
        top = header(fig, f"What do {k} guard examples of one form protect?", TASK.get(task, task))
        bottom = legend_below(fig, *ax.get_legend_handles_labels(), bottom=footer(fig, _note(list(own.values()), status)))
        fig.tight_layout(rect=(0.004, bottom, 0.99, top))
        save(fig, out / f"guard_{task}.png")


def dose(rows: list[dict], task: str, out: Path, status: str) -> None:
    """Koruma örneği sayısına göre kendi etkisi ve taşma."""
    ms = [m for m in dict.fromkeys(r["model"] for r in rows) if len({r["k"] for r in rows if r["model"] == m and r["contrast"] == "own"}) > 2]
    if not ms:
        return
    fig, axes = plt.subplots(1, len(ms), figsize=(max(5.6, 3 * len(ms) + 1.2), 4.4), dpi=180, sharey=True, squeeze=False)
    for ax, m in zip(axes[0], ms):
        axes_style(ax)
        ax.axhline(0, color=INK2, lw=0.8, zorder=1)
        for name, col, mk, lab in (("own", ORANGE, "s", "effect on the guarded form"), ("spill", AQUA, "^", "effect on the other siblings")):
            rs = sorted((r for r in rows if r["model"] == m and r["contrast"] == name), key=lambda r: r["k"])
            x = range(len(rs))
            if all(r["est"][1] is not None for r in rs):
                ax.fill_between(x, [r["est"][1] for r in rs], [r["est"][2] for r in rs], color=col, alpha=0.14, lw=0)
            ax.plot(x, [r["est"][0] for r in rs], color=col, lw=2, marker=mk, ms=7.4, mec=SURFACE, mew=1.1, label=lab, zorder=3)
            ax.set_xticks(x, [r["k"] for r in rs])
        ax.set_title(m, fontweight="bold")
        ax.set_xlabel("Number of guard examples")
    axes[0][0].set_ylabel("Protection relative to placebo guards")
    top = header(fig, "How many guard examples are needed?", TASK.get(task, task))
    bottom = legend_below(fig, *axes[0][0].get_legend_handles_labels(), bottom=footer(fig, _note([r for r in rows if r["model"] in ms], status).replace("Bars", "Bands")))
    fig.tight_layout(rect=(0.004, bottom, 0.99, top))
    save(fig, out / f"dose_{task}.png")


NAMES = {"none": "Unedited", "random": "Ruler: random direction", "erase": "Ruler: feature erased", "mirror": "Ruler: feature mirrored", "swap": "Swap the two output words", "head": "Output geometry only", "lora": "Fine-tuned, no guards"}


def cell(c: dict, out: Path) -> None:
    """Bir hücrede yöntem × biçim J tablosu."""
    order = [e for e in ("none", "random", "erase", "mirror", "swap", "head", "lora") if c["runs"].get(e)]
    order += sorted((e for e in c["runs"] if e.startswith("lora:k=16,") and c["runs"][e]), key=lambda e: "placebo" not in e)
    n = c["names"]
    M = np.stack([np.mean([r["j"] for r in c["runs"][e].values()], 0) for e in order])
    F = {f["name"]: f for f in c["info"]["forms"]}
    pair = lambda f: f"{F[f]['one'].strip()}/{F[f]['zero'].strip()}"
    fig, ax = plt.subplots(figsize=(max(5.6, 0.95 * len(n) + 2.5), 0.34 * len(order) + 1.75), dpi=170)
    norm = Normalize(-1, 1)
    for i, e in enumerate(order):
        g = e.split("guard=")[1] if "guard=" in e else None
        for j, f in enumerate(n):
            fill = SIGNED(norm(np.clip(M[i, j], -1, 1)))
            ax.add_patch(plt.Rectangle((j - 0.485, i - 0.46), 0.97, 0.92, fc=fill, ec=INK if g == f else "none", lw=1.8 if g == f else 0, zorder=3 if g == f else 2))  # çerçeve: korunan biçim
            ax.text(j, i, f"{M[i, j]:+.2f}".replace("-", "−"), ha="center", va="center", fontsize=8.5, color=ink_on(fill), zorder=4)
    ax.set_xlim(-0.52, len(n) - 0.48)
    ax.set_ylim(len(order) - 0.48, -0.52)
    ax.set_xticks(range(len(n)), [pair(f) + ("\n(changed)" if i == 0 else "") + ("" if c["ok"][i] else "\n(not valid)") for i, f in enumerate(n)], linespacing=1.1)
    ax.set_yticks(range(len(order)), [NAMES.get(e) or ("16 placebo guards" if "placebo" in e else f"16 guards on {pair(e.split('guard=')[1])}") for e in order])
    ax.xaxis.tick_top()
    m = c["info"]["manifest"]["model"].split("/")[-1]
    sd = max(len(v) for v in c["runs"].values())
    top = header(fig, f"{m} · {TASK.get(c['info']['task'], c['info']['task'])}", "J: +1 follows the rule · 0 no rule · −1 reversed. Outlined: the guarded form.")
    bottom = footer(fig, f"Mean over up to {sd} training seed{'s' if sd > 1 else ''}; 400 held-out items. {str(c['info']['key']['status']).capitalize()} run.")
    fig.tight_layout(rect=(0.004, bottom, 0.99, top))
    save(fig, out / f"cell_{m}_{c['info']['task']}.png")


def main(root: Path) -> None:
    out = root / "figures"
    out.mkdir(exist_ok=True)
    cells = [load_cell(p) for p in sorted(root.glob("*/*/_session.json"))]
    status = "Development" if all(c["info"]["key"]["status"] == "development" for c in cells) else "Confirmatory"
    for c in cells:
        cell(c, out)
    rows = [r for c in cells for r in contrasts(c)]
    for t in dict.fromkeys(r["task"] for r in rows):
        rt = [r for r in rows if r["task"] == t]
        forest(rt, t, out, status)
        dose(rt, t, out, status)
    print("\n".join(sorted(str(p) for p in out.glob("*.png"))))


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "results/bench-dev"))
