"""Dört göz görseli.  python analysis/fig_k9.py results/dev/k9_rule_language   →  <kök>/figures/k9_dort_goz.png

Önce ``python analysis/k9_tablo.py <kök>`` çalışmış olmalıdır; bu betik yalnız onun yazdığı ``k9_tablo.json`` dosyasını okur, yeni bir şey hesaplamaz.

Yatay eksen: düzeltilen kurala göre dört göz (aynı kuralın diğer biçimleri · aynı tür kural, başka dil · başka tür kural, aynı dil · başka tür kural, başka dil).
Dikey eksen: yanlış oranındaki artış (yüzde puanı). Her nokta bir hücredeki bir gruptur (tohumların ortalaması); kalın çizgi gözün ortalaması, dikey çizgi yüzde 95
aralığıdır (hücreler yeniden örneklenerek). İki pano: en kötü an ve son. Yazılar İngilizcedir; ``lang="tr"`` ile Türkçe çizilir. Dipnot, koşunun geliştirme mi
doğrulayıcı mı olduğunu klasörden okur (``analysis/gorsel_notu.py``). Gözün kimliği yalnız renge bağlı değildir: her gözün adı ekseninde yazılıdır.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gorsel_notu import DEV, note, tr  # noqa: E402
from gorsel_stil import AQUA, BLUE, GRAY, INK, INK2, ORANGE, SURFACE, axes_style, footer, header, plt, save  # noqa: E402

NOTE = DEV  # main() kökün klasörüne göre değiştirir (doğrulayıcı koşuda başka dipnot)
QUADS = (("kardes", "Other forms of\nthe same rule", BLUE), ("dil:benzer", "Same kind of rule,\nanother language", ORANGE),
         ("ayni-dil:ilgisiz", "Different rule,\nsame language", AQUA), ("dil:ilgisiz", "Different rule,\nanother language", GRAY))
STOPS = (("at_peak", "Worst moment during the edit"), ("at_end", "End of the edit"))


def offsets(values: list[float], width: float = 0.2, near: float = 2.5) -> list[float]:
    """Üst üste binen noktaları yana açar: nokta, kendisine ``near`` puandan yakın olanların kullanmadığı en iç sıraya konur (tohumsuz; hep aynı sonucu verir).

    Sıralar 0, +1, −1, +2, −2 … diye denenir; en dıştaki nokta ``width`` sınırını aşmasın diye aralık gerekirse daraltılır.
    """
    lane = [0] * len(values)
    placed: list[int] = []
    for i in np.argsort(values, kind="stable"):
        used = {lane[j] for j in placed if values[i] - values[j] <= near}
        k = 0
        while (slot := ((k + 1) // 2) * (1 if k % 2 else -1)) in used:
            k += 1
        lane[i] = slot
        placed.append(int(i))
    step = min(width / 3, width / max((abs(v) for v in lane), default=1) if any(lane) else width)
    return [v * step for v in lane]


def quad_figure(S: dict, out: Path, lang: str = "en") -> bool:
    """Dört gözün noktaları, ortalamaları ve aralıkları; göz yoksa çizmez. ``lang`` "tr": yazılar Türkçe (anlatım belgesi için)."""
    Q = {q["kind"]: q for q in S.get("quadrants") or []}
    if not Q:
        return False
    groups = [g for c in S.get("cells") or [] for g in c["groups"]]
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 5.0), dpi=200, sharey=True)
    for ax, (stop, title) in zip(axes, STOPS):
        axes_style(ax)
        ax.axhline(0, color=INK2, lw=0.8, zorder=1)
        for x, (kind, _, color) in enumerate(QUADS):
            vals = [g[stop] for g in groups if g["kind"] == kind and g.get(stop) is not None]
            if not vals or kind not in Q:
                continue
            hollow = color == GRAY
            ax.plot([x + d for d in offsets(vals)], vals, marker="o", ms=6.4, ls="", color=SURFACE if hollow else color, mec=color if hollow else SURFACE, mew=1.3 if hollow else 0.9, zorder=3)
            z = Q[kind][stop]["by_cell"]
            if z.get("lo") is not None:
                ax.plot([x + 0.35, x + 0.35], [z["lo"], z["hi"]], color=INK, lw=1.3, solid_capstyle="butt", zorder=4)
            ax.plot([x + 0.28, x + 0.42], [z["mean"], z["mean"]], color=INK, lw=2.6, solid_capstyle="butt", zorder=5)
            ax.text(x + 0.46, z["mean"], f"{z['mean']:+.0f}".replace("-", "−"), va="center", ha="left", fontsize=9, color=INK)
        ax.set_xticks(range(len(QUADS)), [tr(lab, lang) for _, lab, _ in QUADS], linespacing=1.2, va="top")
        ax.tick_params(axis="x", pad=7)
        ax.set_xlim(-0.42, len(QUADS) - 0.2)
        ax.set_title(tr(title, lang), pad=8)
    axes[0].set_ylabel(tr("Rise in wrong answers (percentage points)", lang))
    top = header(fig, tr("Where does a single-form edit spread?", lang), tr("Rise in wrong answers on forms that were never shown during the edit, by kind of rule and language.", lang))
    foot = tr("Each dot is one group of untouched forms in one cell (mean of seeds): {groups} groups, {cells} cells; models: {models}. Bar: mean; vertical line: 95% interval (cells resampled). ", lang)
    bottom = footer(fig, foot.format(groups=sum(q["n"] for q in Q.values()), cells=S.get("n_cells", 0), models=", ".join(S.get("models") or [])) + tr(NOTE, lang))
    fig.tight_layout(rect=(0.004, bottom, 0.996, top), w_pad=1.6)
    out.parent.mkdir(parents=True, exist_ok=True)
    save(fig, out)
    return True


def main(root: Path) -> None:
    p = root / "k9_tablo.json"
    if not p.is_file():
        raise SystemExit(f"{p} yok; önce: python analysis/k9_tablo.py {root}")
    global NOTE
    NOTE = note(root)
    out = root / "figures" / "k9_dort_goz.png"
    print(f"yazıldı: {out}" if quad_figure(json.loads(p.read_text()), out) else "çizilecek göz yok")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "results/dev/k9_rule_language"))
