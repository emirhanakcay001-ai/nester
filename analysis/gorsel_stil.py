"""Görsellerin ortak biçimi: renkler, yazı tipi, eksen düzeni, başlık ve dipnot.

Çizim betikleri (``fig_k9``, ``fig_doz``, ``fig_harita``, ``figures``, ``fig_shield``) renkleri ve yardımcıları buradan alır; böylece bütün görseller aynı görünür.

Renkler: mavi, turuncu ve su yeşili kimlik taşır; bu üçlü, renk körlüğü denetiminden bütün çiftleriyle geçer. Gri bağlam rengidir. Kimlik hiçbir görselde
yalnız renge bağlı değildir: işaret biçimi, eksen adı ya da açıklama kutusu da aynı bilgiyi verir. Yazılar seri renginde değil, metin renklerinde yazılır.

Yerleşim inç cinsinden verilir: başlık ve dipnot, görselin boyu ne olursa olsun kenardan aynı uzaklıkta durur ve çizim alanına taşmaz.
"""
from __future__ import annotations

import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, to_rgb

INK, INK2, GRID, SURFACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
BLUE, ORANGE, AQUA, GRAY = "#257de0", "#f47230", "#00b894", "#8a8a8a"
RISE = LinearSegmentedColormap.from_list("artis", ["#ffffff", "#cce3fd", "#84b9f3", "#338ced", "#1b64be"])  # sıfırdan yukarı tek yönlü büyüklük
SIGNED = LinearSegmentedColormap.from_list("isaretli", ["#c23133", "#ee9a97", "#efefef", "#84b9f3", "#1b64be"])  # −1 kırmızı · 0 gri · +1 mavi
DOTTED, DASHED = (0, (1, 2.5)), (0, (4, 3))
MARGIN = 0.16  # başlık ve dipnotun sol kenardan uzaklığı (inç)

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"], "font.size": 8.5,
    "text.color": INK, "axes.labelcolor": INK2, "axes.labelsize": 8.5, "axes.titlesize": 9.5, "axes.titlecolor": INK, "axes.titlelocation": "left",
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False, "axes.spines.bottom": False, "axes.axisbelow": True,
    "xtick.major.size": 0, "ytick.major.size": 0, "xtick.minor.size": 0, "ytick.minor.size": 0, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
    "xtick.labelcolor": INK, "ytick.labelcolor": INK, "grid.color": GRID, "grid.linewidth": 0.8, "grid.linestyle": "-",
    "legend.frameon": False, "legend.fontsize": 8.5, "legend.labelcolor": INK, "lines.solid_capstyle": "round", "lines.dash_capstyle": "round",
    "figure.facecolor": SURFACE, "savefig.facecolor": SURFACE, "axes.unicode_minus": True,
})


def axes_style(ax, grid: str | None = "y") -> None:
    """Eksen düzeni: çerçevesiz, ince ve düz kılavuz çizgileri (``grid``: "x", "y", "both" ya da None)."""
    if grid:
        ax.grid(axis=grid, zorder=0)
    ax.set_axisbelow(True)


def ink_on(color) -> str:
    """Dolu bir gözenin üstündeki yazının rengi: zeminin göreli parlaklığına göre beyaz ya da koyu (karşıtlığı yüksek olan)."""
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in to_rgb(color)]
    lum = 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
    return SURFACE if 1.05 / (lum + 0.05) >= (lum + 0.05) / 0.0592 else INK


def percent(value: float, lang: str = "en") -> str:
    """Yüzde yazımı: Türkçede işaret sayıdan önce (%15), İngilizcede sonra (15%) gelir."""
    return f"%{value:.0f}" if lang == "tr" else f"{value:.0f}%"


def _wrap(fig, text: str, size: float, indent: float) -> str:
    """Metni görselin genişliğine sığacak biçimde böler (ortalama harf genişliği punto boyunun yarısıdır)."""
    chars = int((fig.get_figwidth() - 2 * indent) * 72 / (0.5 * size))
    return "\n".join(line for part in text.split("\n") for line in (textwrap.wrap(part, chars, break_long_words=False) or [""]))


def header(fig, title: str, subtitle: str = "") -> float:
    """Sol üstte kalın başlık ve altında ikincil açıklama. Dönen: çizim alanının üst sınırı (görsel boyuna oranla)."""
    h, y = fig.get_figheight(), 0.17
    t = _wrap(fig, title, 11, MARGIN)
    fig.text(MARGIN / fig.get_figwidth(), 1 - y / h, t, fontsize=11, fontweight="bold", color=INK, va="top", ha="left", linespacing=1.2)
    y += 0.185 * (t.count("\n") + 1)
    if subtitle:
        s = _wrap(fig, subtitle, 8.5, MARGIN)
        fig.text(MARGIN / fig.get_figwidth(), 1 - (y + 0.04) / h, s, fontsize=8.5, color=INK2, va="top", ha="left", linespacing=1.35)
        y += 0.04 + 0.16 * (s.count("\n") + 1)
    return 1 - (y + 0.1) / h


def footer(fig, text: str) -> float:
    """Sol altta dipnot. Dönen: çizim alanının alt sınırı (görsel boyuna oranla)."""
    s = _wrap(fig, text, 7, MARGIN)
    fig.text(MARGIN / fig.get_figwidth(), 0.11 / fig.get_figheight(), s, fontsize=7, color=INK2, va="bottom", ha="left", linespacing=1.35)
    return (0.11 + 0.135 * (s.count("\n") + 1) + 0.08) / fig.get_figheight()


def legend_below(fig, handles, labels=None, *, bottom: float, ncol: int = 2) -> float:
    """Dipnotun üstüne, çizim alanının altına açıklama kutusu. ``bottom``: dipnotun üst sınırı. Dönen: çizim alanının yeni alt sınırı."""
    n = len(handles)
    rows = -(-n // ncol)
    fig.legend(handles, labels or [h.get_label() for h in handles], loc="lower left", bbox_to_anchor=(MARGIN / fig.get_figwidth() - 0.004, bottom), ncol=ncol, borderaxespad=0.2,
               columnspacing=1.8, handletextpad=0.6, handlelength=1.7, labelspacing=0.45)
    return bottom + (0.185 * rows + 0.1) / fig.get_figheight()


def save(fig, out) -> None:
    """Görseli yazar ve belleği boşaltır."""
    fig.savefig(out)
    plt.close(fig)
