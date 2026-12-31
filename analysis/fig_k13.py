"""Aracın görselleri (geliştirme verisi).  python analysis/fig_k13.py <çıktı klasörü> [--dil tr]

  ongoru.png        solda: öngörü ve gerçekleşen (her nokta bir düzeltmede bir grup; ailesi öngörücüden çıkarılmışken). Sağda: hata, bakılan şeye göre
  koruma.png        korumasız ve korumalı düzeltmede, başka kurallar arasında en çok bozulan grup (hücre hücre)
  onarim.png        gerçek bir hata tek biçimde onarılınca: düzeltilen biçim, öteki biçimler, istisnalar

Yeni bir ölçüm yapmaz; ``analysis/k13_ongoru.py`` tablosunu ve ``analysis/k13_koruma.py::hucre`` özetlerini kullanır. Yazılar İngilizcedir; ``--dil tr`` ile Türkçe.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]

from gorsel_stil import AQUA, BLUE, GRAY, INK, INK2, ORANGE, SURFACE, axes_style, footer, header, legend_below, plt, save  # noqa: E402
from k13_koruma import hucre, zararli  # noqa: E402

DILLER = {"tr_harmony": ("Turkish harmony", "Türkçe uyum"), "hu_harmony": ("Hungarian harmony", "Macarca uyum"), "fi_harmony": ("Finnish harmony", "Fince uyum"), "en_number": ("English number", "İngilizce sayı"), "es_number": ("Spanish number", "İspanyolca sayı"), "es_gender": ("Spanish gender", "İspanyolca cinsiyet")}
sec = lambda dil, en, tr: tr if dil == "tr" else en  # noqa: E731


def _virgul(ax, dil: str) -> None:
    """Türkçe görselde eksen sayılarında gerçek eksi (ondalık yoktur)."""
    from matplotlib.ticker import FuncFormatter

    f = FuncFormatter(lambda v, _: f"{v:.0f}".replace("-", "−"))
    ax.xaxis.set_major_formatter(f)
    ax.yaxis.set_major_formatter(f)


def ongoru(out: Path, dil: str) -> None:
    """Öngörü ile gerçekleşen, ve hatanın bakılan şeye göre azalışı."""
    from nester.tool import ongoru as g

    t = g.Tablo.oku()
    o = {d: t.ongorucu(d, "son", "ters") for d in g.DUZEYLER}
    p, s = o["prova"], o["sifir"]
    pr = np.array([p.oncelik(k, f) for k, f in zip(p.tur, p.aile)])
    kendi = np.array([":" not in k for k in p.tur])
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 5.1), dpi=200, gridspec_kw={"width_ratios": [1.15, 1]})
    axes_style(a, "both")
    a.plot([-20, 100], [-20, 100], color=INK2, lw=0.9, zorder=1)
    for m, c, ad in ((~kendi, ORANGE, sec(dil, "Other rules", "Başka kurallar")), (kendi, BLUE, sec(dil, "Same rule", "Aynı kural"))):
        a.scatter(p.disarida[m], p.y[m], s=11, color=c, alpha=0.45, lw=0, label=f"{ad} (n = {int(m.sum())})", zorder=2)
    a.set(xlim=(-22, 102), ylim=(-22, 102), xlabel=sec(dil, "Predicted change in error rate (points)", "Öngörülen değişim (yanlış oranı, puan)"), ylabel=sec(dil, "What actually happened (points)", "Gerçekleşen (puan)"))
    a.set_title(sec(dil, "After 20 of 160 training steps", "160 eğitim adımının ilk 20'sinden sonra"))
    a.legend(loc="upper left", markerscale=1.8, handletextpad=0.2, borderaxespad=0.1)
    _virgul(a, dil)
    axes_style(b, "x")
    satir = [(sec(dil, "Assume nothing changes", "\"Hiçbir şey değişmez\" de"), np.abs(p.y).mean(), GRAY), (sec(dil, "Average of similar groups\n(no look at the model)", "Benzer grupların ortalaması\n(modele bakmadan)"), np.abs(pr - p.y).mean(), GRAY),
             (sec(dil, "Tool, zero training steps", "Araç, sıfır eğitim adımı"), np.abs(s.disarida - s.y).mean(), BLUE), (sec(dil, "Tool, 20-step rehearsal", "Araç, 20 adımlık prova"), np.abs(p.disarida - p.y).mean(), BLUE)]
    for i, (ad, v, c) in enumerate(satir):
        b.barh(-i, v, height=0.52, color=c, zorder=2)
        b.text(v + 0.35, -i, f"{v:.1f}".replace(".", "," if dil == "tr" else "."), va="center", fontsize=9, color=INK)
    b.set_yticks([-i for i in range(len(satir))], [x[0] for x in satir])
    b.set(xlim=(0, max(x[1] for x in satir) * 1.14), xlabel=sec(dil, "Mean absolute error (points)", "Ortalama mutlak hata (puan)"))
    b.set_title(sec(dil, "Error of the forecast", "Öngörünün hatası"))
    ust = header(fig, sec(dil, "The outcome of an edit can be forecast before paying for it", "Düzeltmenin sonucu, düzeltme yapılmadan öngörülebiliyor"),
                 sec(dil, "Each point is one group in one edit; the model's whole family was removed from the forecaster before predicting it.", "Her nokta bir düzeltmede bir gruptur; öngörü yapılırken o modelin bütün ailesi öngörücüden çıkarıldı."))
    alt = footer(fig, sec(dil, f"Development data (exploratory): {len(p.y)} groups × seeds, {len(set(p.aile))} model families, reverse-teaching edits. Features and outcomes come from different sentences.",
                          f"Geliştirme verisi (keşif): {len(p.y)} grup × tohum, {len(set(p.aile))} model ailesi, tersini öğreten düzeltmeler. Öznitelikler ile sonuç ayrı cümlelerden hesaplandı."))
    fig.subplots_adjust(left=0.07, right=0.985, top=ust - 0.065, bottom=alt + 0.105, wspace=0.62)
    save(fig, out)


def _hucreler(kokler: list[Path]) -> dict[tuple, dict[str, dict]]:
    """(model, kural, biçim, yön) → tarif adı → özet."""
    out: dict[tuple, dict[str, dict]] = {}
    for k in kokler:
        for p in sorted(k.glob("*/*.json")):
            if p.with_suffix(".npz").exists() and (h := hucre(p)):
                out.setdefault((h["model"], h["kural"], h["bicim"], h["yon"]), {}).setdefault(h["tarif"], h)
    return out


def _ad(k: tuple, dil: str) -> str:
    return f"{k[0].replace('-Base', '')} · {DILLER[k[1]][dil == 'tr']}"


def koruma(kokler: list[Path], out: Path, dil: str, tarif: str) -> bool:
    """Her hücrede, korumasız düzeltmenin en çok bozduğu başka kural grubu: korumasız ve korumalı hâli."""
    H = {k: v for k, v in _hucreler(kokler).items() if k[3] == "ters" and {"yalin", tarif} <= set(v)}
    if not H:
        return False
    satir = []
    for k, v in H.items():
        z = zararli(v["yalin"])
        n = max(z, key=lambda n: v["yalin"]["gruplar"][n]["yol"][-1])
        satir.append((v["yalin"]["gruplar"][n]["yol"][-1], v[tarif]["gruplar"][n]["yol"][-1], f"{_ad(k, dil)}\n→ {DILLER[n.partition(':')[2]][dil == 'tr']}", -v["yalin"]["dokunulan_j"][160], -v[tarif]["dokunulan_j"][max(v[tarif]["dokunulan_j"])]))
    satir.sort()
    fig, a = plt.subplots(figsize=(8.6, 1.9 + 0.52 * len(satir)), dpi=200)
    axes_style(a, "x")
    a.axvline(0, color=INK2, lw=0.8, zorder=1)
    for i, (y, kr, _, _, _) in enumerate(satir):
        a.plot([kr, y], [i, i], color=GRAY, lw=1.6, zorder=2)
        a.scatter([y], [i], s=54, color=ORANGE, edgecolor=SURFACE, lw=1.2, zorder=3, label=sec(dil, "Plain edit", "Korumasız düzeltme") if i == 0 else None)
        a.scatter([kr], [i], s=54, marker="s", color=BLUE, edgecolor=SURFACE, lw=1.2, zorder=3, label=sec(dil, "With targeted protection", "Hedefli korumayla") if i == 0 else None)
    a.set_yticks(range(len(satir)), [s[2] for s in satir])
    a.set(ylim=(-0.6, len(satir) - 0.4), xlabel=sec(dil, "Change in error rate of the most-harmed other rule (points)", "En çok bozulan başka kuralda yanlış oranındaki değişim (puan)"))
    _virgul_x(a)
    ust = header(fig, sec(dil, "Leakage to other rules is not inevitable", "Başka kurallara sızma kaçınılmaz değil"), sec(dil, "Same edit, same words, same seeds; the only difference is a small protection term on separate words.", "Aynı düzeltme, aynı kelimeler, aynı tohumlar; tek fark, ayrı kelimelerde küçük bir koruma terimi."))
    dip = footer(fig, sec(dil, f"Development runs (exploratory); two seeds per cell; the edited form was still reversed (J from {-max(s[4] for s in satir):.2f} to {-min(s[4] for s in satir):.2f}).",
                          f"Geliştirme koşuları (keşif); hücre başına iki tohum; düzeltilen biçim yine ters döndü (J {-max(s[4] for s in satir):.2f} ile {-min(s[4] for s in satir):.2f} arası).".replace("-", "−").replace("0.", "0,").replace("1.0", "1,0")))
    alt = legend_below(fig, *a.get_legend_handles_labels(), bottom=dip, ncol=2)
    fig.subplots_adjust(left=0.36, right=0.97, top=ust - 0.02, bottom=alt + 0.42 / fig.get_figheight())
    save(fig, out)
    return True


def _virgul_x(a) -> None:
    from matplotlib.ticker import FuncFormatter

    a.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}".replace("-", "−")))


def onarim(kokler: list[Path], out: Path, dil: str) -> bool:
    """Onarım hücreleri: önce → sonra yanlış oranı; üç pano (düzeltilen biçim, gösterilmeyen biçimler, istisnalar)."""
    H = {k: v["yalin"] for k, v in _hucreler(kokler).items() if k[3] == "onar" and "yalin" in v}
    if not H:
        return False
    import json

    def dok(k, h):  # düzeltilen biçimin yanlış oranı: ham kayıttan
        from nester.tool import olcum as o

        for kok in kokler:
            p = next(iter(kok.glob(f"plain/{k[0]}_{k[1]}_onar_{k[2]}.json")), None)
            if p:
                r, Z = json.loads(p.read_text()), np.load(p.with_suffix(".npz"))
                y = np.array(r["panels"]["kardes"]["y"], bool)
                f = lambda S: o.dokunulan(S, Z["base|kardes"], y, 1.0)["yanlis"]  # noqa: E731
                return f(Z["base|kardes"]), float(np.mean([f(Z[f"s{s}|t{r['steps'][-1]}|kardes"]) for s in r["seeds"]]))

    L = sorted(((dok(k, h), k, h) for k, h in H.items()), key=lambda x: x[0][0])
    pano = [(sec(dil, "The edited form", "Düzeltilen biçim"), lambda d, h: d), (sec(dil, "Forms never shown", "Hiç gösterilmeyen biçimler"), lambda d, h: (h["gruplar"]["kardes"]["once"], h["gruplar"]["kardes"]["once"] + h["gruplar"]["kardes"]["yol"][-1])),
            (sec(dil, "Exceptions to the rule", "Kuralın istisnaları"), lambda d, h: (h["gruplar"].get("istisna", {}).get("istisna_once"), h["gruplar"].get("istisna", {}).get("istisna_son")))]
    fig, ax = plt.subplots(1, 3, figsize=(10.6, 1.9 + 0.29 * len(L)), dpi=200, sharey=True)
    for a, (ad, f) in zip(ax, pano):
        axes_style(a, "x")
        for i, (d, k, h) in enumerate(L):
            o_, s_ = f(d, h)
            if o_ is None:
                a.text(2, i, sec(dil, "no exception list", "istisna listesi yok"), fontsize=7, color=INK2, va="center")
                continue
            a.plot([o_, s_], [i, i], color=GRAY, lw=1.5, zorder=2)
            a.scatter([o_], [i], s=34, facecolor=SURFACE, edgecolor=GRAY, lw=1.6, zorder=3)
            a.scatter([s_], [i], s=38, color=ORANGE if s_ > o_ + 3 else BLUE, edgecolor=SURFACE, lw=1.0, zorder=4)
        a.set(xlim=(-3, 78), title=ad, xlabel=sec(dil, "Wrong answers (%)", "Yanlış cevap (%)"))
    ax[0].set_yticks(range(len(L)), [_ad(k, dil) for _, k, _ in L], fontsize=7.5)
    ax[0].set_ylim(-0.7, len(L) - 0.3)
    from matplotlib.lines import Line2D

    ust = header(fig, sec(dil, "Teaching one form repairs the whole rule, but strains its exceptions", "Tek biçimi öğretmek bütün kuralı onarıyor, ama istisnaları zorluyor"), sec(dil, "Real mistakes of the original models on made-up words; one form was taught, everything else was only measured.", "Özgün modellerin uydurma kelimelerdeki gerçek hataları; yalnız tek biçim öğretildi, geri kalanı yalnız ölçüldü."))
    dip = footer(fig, sec(dil, "Development runs (exploratory), plain recipe, 160 steps; means over seeds. Exception lists are short (7–12 held-out words).", "Geliştirme koşuları (keşif), yalın tarif, 160 adım; tohum ortalaması. İstisna listeleri kısadır (ölçülen 7–12 kelime)."))
    el = [Line2D([], [], marker="o", ls="", mfc=SURFACE, mec=GRAY, mew=1.6, ms=6, label=sec(dil, "before", "önce")), Line2D([], [], marker="o", ls="", color=BLUE, ms=6.5, label=sec(dil, "after", "sonra")), Line2D([], [], marker="o", ls="", color=ORANGE, ms=6.5, label=sec(dil, "after, more than 3 points worse", "sonra, 3 puandan çok bozulan"))]
    alt = legend_below(fig, el, bottom=dip, ncol=3)
    fig.subplots_adjust(left=0.225, right=0.985, top=ust - 0.25 / fig.get_figheight(), bottom=alt + 0.42 / fig.get_figheight(), wspace=0.08)
    save(fig, out)
    return True


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cikti", type=Path)
    ap.add_argument("--dil", default="en", choices=["en", "tr"])
    ap.add_argument("--koruma", type=Path, nargs="*", default=[ROOT / "results/dev" / x for x in ("k13_exceptions_excluded", "k13_protection2", "k13_protection_mac")])
    ap.add_argument("--onarim", type=Path, nargs="*", default=[ROOT / "results/dev" / x for x in ("k13_repair2", "k13_repair_rule", "k13_repair")])
    ap.add_argument("--tarif", default="tek4z")
    a = ap.parse_args(argv)
    a.cikti.mkdir(parents=True, exist_ok=True)
    son = "_tr" if a.dil == "tr" else ""
    ongoru(a.cikti / f"ongoru{son}.png", a.dil)
    print("ongoru", "koruma" if koruma([k for k in a.koruma if k.exists()], a.cikti / f"koruma{son}.png", a.dil, a.tarif) else "", "onarim" if onarim([k for k in a.onarim if k.exists()], a.cikti / f"onarim{son}.png", a.dil) else "")


if __name__ == "__main__":
    main()
