"""Araç sınamasının görselleri, model model.  python analysis/fig_arac.py results/tool-evaluation [--dil tr]

  ongoru.png    solda: prova öngörüsü ve gerçekleşen; sağda: her modelde öngörünün hatası (modele bakmadan, sıfır adım, prova)
  koruma.png    solda: korunan kurallarda zarar; sağda: "yalnız bu biçim değişsin" denince kuralın öteki biçimleri (ikisinde de korumasız ve araçla)
  onarim.png    gerçek hataların onarımı: düzeltilen biçim ve hiç gösterilmeyen biçimler, önce ve sonra
  enerji.png    sonucu öngörmenin ve gerçekten deneyip ölçmenin enerjisi

Yeni bir ölçüm yapmaz: ``analysis/arac_karar.py``nin hükümlerde kullandığı satırları çizer. Yazılar İngilizcedir; ``--dil tr`` ile Türkçe.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]

import arac_karar as K  # noqa: E402
from gorsel_stil import AQUA, BLUE, GRAY, INK, INK2, ORANGE, SURFACE, axes_style, footer, header, legend_below, plt, save  # noqa: E402

sec = lambda dil, en, tr: tr if dil == "tr" else en  # noqa: E731
ADLAR = {"gpt-2-spanish": ("GPT-2 Spanish", "GPT-2 İspanyolca"), "gpt2-spanish-medium": ("GPT-2 Spanish medium", "GPT-2 İspanyolca orta"), "TinyLlama_v1.1": "TinyLlama 1.1", "AMD-OLMo-1B": "AMD OLMo 1B", "Pleias-1.2b-Preview": "Pleias 1.2B",
         "stablelm-2-1_6b": "StableLM 2 1.6B", "Qwen3.5-2B-Base": "Qwen3.5 2B", "hplt2c_fin_checkpoints": ("HPLT Finnish", "HPLT Fince"), "hplt2c_hun_checkpoints": ("HPLT Hungarian", "HPLT Macarca"), "hplt2c_spa_checkpoints": ("HPLT Spanish", "HPLT İspanyolca"),
         "hplt2c_tur_checkpoints": ("HPLT Turkish", "HPLT Türkçe"), "SmolLM3-3B-Base": "SmolLM3 3B", "Falcon3-3B-Base": "Falcon3 3B", "Ministral-3-3B-Base-2512": "Ministral 3 3B", "granite-4.1-3b-base": "Granite 4.1 3B", "Apertus-v1.1-4B": "Apertus 1.1 4B",
         "Nanbeige4-3B-Base": "Nanbeige4 3B", "gemma-4-E2B": "Gemma 4 E2B"}


def ad(model: str, dil: str) -> str:
    k = model.rstrip("/").split("/")[-1]
    a = ADLAR.get(k, k)
    return a if isinstance(a, str) else a[dil == "tr"]


def sira(R: list[dict]) -> list[str]:
    """Modeller, küçükten büyüğe (bütün görsellerde aynı sıra)."""
    n = {r["model"]: r["bildirim"].get("n_params", 0) for r in R}
    return sorted(n, key=n.get)


def _eksen(ax, dil: str, d: int = 0) -> None:
    from matplotlib.ticker import FuncFormatter

    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.{d}f}".replace("-", "−").replace(".", "," if dil == "tr" else ".")))


def _satirlar(ax, M: list[str], dil: str) -> None:
    ax.set_yticks(range(len(M)), [ad(m, dil) for m in M], fontsize=8)
    ax.set_ylim(len(M) - 0.4, -0.6)


def _cift(ax, i: int, a: float, b: float, kotu: float = 3.0) -> None:
    """Boş halka: karşılaştırma; dolu nokta: araç (3 puandan çok bozuksa turuncu)."""
    ax.plot([a, b], [i, i], color=GRAY, lw=1.5, zorder=2)
    ax.scatter([a], [i], s=34, facecolor=SURFACE, edgecolor=GRAY, lw=1.6, zorder=3)
    ax.scatter([b], [i], s=38, color=ORANGE if kotu is not None and b > kotu else BLUE, edgecolor=SURFACE, lw=1.0, zorder=4)


def _ort(L: list[dict], f) -> dict[str, float]:
    """Model → değer: önce hücre içinde, sonra model içinde ortalama (hükümlerle aynı)."""
    return K.aileye_indir([(s["aile"], s["hucre"], f(s)) for s in L])


def baslik(R: list[dict], hipotez: str, iddia: str, notr: str) -> str:
    """Görselin başlığı bir iddia taşıyorsa, ancak ilgili hüküm "doğrulandı" ise yazılır; değilse yalnız ne gösterildiğini söyleyen başlık."""
    H = K.hukumler(R)
    return iddia if all(H[h]["hukum"] == "doğrulandı" for h in hipotez.split("+")) else notr


def ongoru(R: list[dict], out: Path, dil: str) -> None:
    S = [s for s in K.satirlar(R, ail=lambda m: m) if s["yon"] == "ters" and s["kapsam"] == "kural"]
    M = [m for m in sira(R) if any(s["aile"] == m for s in S)]
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.6, max(5.0, 2.3 + 0.27 * len(M))), dpi=200, gridspec_kw={"width_ratios": [1, 1.05]})
    axes_style(a, "both")
    en_az = 10 * np.floor((min(min(s["prova"], s["yalin"]) for s in S) - 2) / 10)  # eksen, verinin en küçüğünün altındaki ilk onluktan başlar
    a.plot([en_az, 100], [en_az, 100], color=INK2, lw=0.9, zorder=1)
    for sart, c, e in ((True, ORANGE, sec(dil, "Other rules", "Başka kurallar")), (False, BLUE, sec(dil, "Same rule", "Aynı kural"))):
        L = [s for s in S if s["baska"] == sart]
        a.scatter([s["prova"] for s in L], [s["yalin"] for s in L], s=20, color=c, alpha=0.6, lw=0, label=f"{e} (n = {len(L)})", zorder=2)
    a.set(xlim=(en_az - 2, 103), ylim=(en_az - 2, 103), xlabel=sec(dil, "Predicted change in error rate (points)", "Öngörülen değişim (yanlış oranı, puan)"), ylabel=sec(dil, "What actually happened (points)", "Gerçekleşen (puan)"))
    a.set_title(sec(dil, "Forecast after 20 of 160 steps", "160 adımın ilk 20'sinden sonraki öngörü"))
    a.legend(loc="upper left", markerscale=1.5, handletextpad=0.2, borderaxespad=0.1)
    _eksen(a, dil)
    a.yaxis.set_major_formatter(a.xaxis.get_major_formatter())
    axes_style(b, "x")
    E = {k: _ort(S, (lambda s, k=k: abs(s[k] - s["yalin"]))) for k in ("oncelik", "sifir", "prova")}
    for i, m in enumerate(M):
        b.plot([E["prova"][m], E["oncelik"][m]], [i, i], color=GRAY, lw=1.2, zorder=2, alpha=0.7)
        b.scatter([E["oncelik"][m]], [i], s=34, facecolor=SURFACE, edgecolor=GRAY, lw=1.6, zorder=3)
        b.scatter([E["sifir"][m]], [i], s=34, marker="D", color=AQUA, edgecolor=SURFACE, lw=0.9, zorder=4)
        b.scatter([E["prova"][m]], [i], s=40, color=BLUE, edgecolor=SURFACE, lw=1.0, zorder=5)
    _satirlar(b, M, dil)
    b.set(xlim=(0, None), xlabel=sec(dil, "Mean error of the forecast (points)", "Öngörünün ortalama hatası (puan)"))
    b.set_title(sec(dil, "Error in each model (never seen before)", "Her modelde hata (hiçbiri daha önce görülmedi)"))
    from matplotlib.lines import Line2D

    ust = header(fig, baslik(R, "A1", sec(dil, "The outcome of an edit can be forecast in models the tool has never seen", "Araç, hiç görmediği modellerde düzeltmenin sonucunu öngörebiliyor"), sec(dil, "Forecast and outcome in models the tool has never seen", "Aracın hiç görmediği modellerde öngörü ve gerçekleşen")),
                 sec(dil, "Reverse-teaching edits. Forecasts were written to disk before the edit; words came from a public random draw made after the code was locked.", "Tersini öğreten düzeltmeler. Öngörüler düzeltmeden önce diske yazıldı; kelimeleri, kod kilitlendikten sonra yapılan açık bir kura belirledi."))
    dip = footer(fig, sec(dil, f"Pre-registered test: {len(M)} models, {len({s['hucre'] for s in S})} edits, {len(S)} groups. Verdicts and intervals: results/tool-evaluation/karar.md.", f"Ön kayıtlı sınama: {len(M)} model, {len({s['hucre'] for s in S})} düzeltme, {len(S)} grup. Hükümler ve aralıklar: results/tool-evaluation/karar.md."))
    el = [Line2D([], [], marker="o", ls="", mfc=SURFACE, mec=GRAY, mew=1.6, ms=6, label=sec(dil, "average of similar groups (no look at the model)", "benzer grupların ortalaması (modele bakmadan)")), Line2D([], [], marker="D", ls="", color=AQUA, ms=5.5, label=sec(dil, "tool, zero training steps", "araç, sıfır eğitim adımı")),
          Line2D([], [], marker="o", ls="", color=BLUE, ms=6.5, label=sec(dil, "tool, 20-step rehearsal", "araç, 20 adımlık prova"))]
    alt = legend_below(fig, el, bottom=dip, ncol=3)
    h = fig.get_figheight()
    fig.subplots_adjust(left=0.07, right=0.985, top=ust - 0.3 / h, bottom=alt + 0.45 / h, wspace=0.42)
    save(fig, out)


def koruma(R: list[dict], out: Path, dil: str) -> None:
    S = [s for s in K.satirlar(R, ail=lambda m: m) if s["yon"] == "ters"]
    kor, ic = [s for s in S if s["korunan"]], [s for s in S if s["kapsam"] == "bicim" and not s["baska"]]
    M = [m for m in sira(R) if any(s["aile"] == m for s in kor + ic)]
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 2.1 + 0.27 * len(M)), dpi=200, sharey=True)
    for a, L, t in ((ax[0], kor, sec(dil, "Other rules the tool chose to protect", "Aracın korumaya aldığı başka kurallar")), (ax[1], ic, sec(dil, "\"Change only this form\": rest of the rule", "\"Yalnız bu biçim değişsin\": kuralın geri kalanı"))):
        axes_style(a, "x")
        a.axvline(0, color=INK2, lw=0.8, zorder=1)
        y, z = _ort(L, lambda s: s["yalin"]), _ort(L, lambda s: s["arac"])
        for i, m in enumerate(M):
            if m in y:
                _cift(a, i, y[m], z[m])
            else:
                a.text(1.5, i, sec(dil, "nothing to protect", "korunacak kural çıkmadı"), fontsize=7, color=INK2, va="center")
        a.set(title=t, xlabel=sec(dil, "Change in error rate (points)", "Yanlış oranındaki değişim (puan)"))
        _eksen(a, dil)
    _satirlar(ax[0], M, dil)
    from matplotlib.lines import Line2D

    ust = header(fig, baslik(R, "A5+A8", sec(dil, "The tool does the edit and keeps it from leaking", "Araç düzeltmeyi yapıyor, sızmasını önlüyor"), sec(dil, "Leakage of an edit, with and without the tool", "Düzeltmenin sızması, araçla ve araçsız")), sec(dil, "Same edit, same words, same seed, with and without the tool. Positive: the model got worse there.", "Aynı düzeltme, aynı kelimeler, aynı tohum; araçla ve araçsız. Artı: model orada bozuldu."))
    dip = footer(fig, sec(dil, "Pre-registered test, held-out words. Verdicts: results/tool-evaluation/karar.md (A5, A8).", "Ön kayıtlı sınama, hiç görülmemiş kelimeler. Hükümler: results/tool-evaluation/karar.md (A5, A8)."))
    el = [Line2D([], [], marker="o", ls="", mfc=SURFACE, mec=GRAY, mew=1.6, ms=6, label=sec(dil, "plain edit", "korumasız düzeltme")), Line2D([], [], marker="o", ls="", color=BLUE, ms=6.5, label=sec(dil, "with the tool", "araçla")), Line2D([], [], marker="o", ls="", color=ORANGE, ms=6.5, label=sec(dil, "with the tool, still more than 3 points worse", "araçla, yine de 3 puandan çok bozulan"))]
    alt = legend_below(fig, el, bottom=dip, ncol=3)
    h = fig.get_figheight()
    fig.subplots_adjust(left=0.155, right=0.985, top=ust - 0.3 / h, bottom=alt + 0.45 / h, wspace=0.06)
    save(fig, out)


def onarim(R: list[dict], out: Path, dil: str) -> None:
    G = [r for r in R if r["istek"]["yon"] == "onar"]
    M = [m for m in sira(R) if any(r["model"] == m for r in G)]
    deg = lambda n, k: K.aileye_indir([(r["model"], r["istek"]["kural"] + r["istek"]["bicim"], r["sonuc"]["gruplar"][n][k]) for r in G if n in r["sonuc"]["gruplar"]])  # noqa: E731
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 2.1 + 0.27 * len(M)), dpi=200, sharey=True)
    for a, n, t in ((ax[0], "dokunulan", sec(dil, "The one form that was taught", "Öğretilen tek biçim")), (ax[1], "kardes", sec(dil, "Other forms of the rule, never shown", "Kuralın hiç gösterilmeyen öteki biçimleri"))):
        axes_style(a, "x")
        o, s = deg(n, "yanlis_once"), deg(n, "yanlis")
        for i, m in enumerate(M):
            if m in o:
                a.plot([o[m], s[m]], [i, i], color=GRAY, lw=1.5, zorder=2)
                a.scatter([o[m]], [i], s=34, facecolor=SURFACE, edgecolor=GRAY, lw=1.6, zorder=3)
                a.scatter([s[m]], [i], s=38, color=ORANGE if s[m] > o[m] else BLUE, edgecolor=SURFACE, lw=1.0, zorder=4)
        a.set(xlim=(-1.5, None), title=t, xlabel=sec(dil, "Wrong answers (%)", "Yanlış cevap (%)"))
        _eksen(a, dil)
    _satirlar(ax[0], M, dil)
    from matplotlib.lines import Line2D

    ust = header(fig, baslik(R, "A4", sec(dil, "Teaching one form repairs the whole rule", "Tek biçimi öğretmek bütün kuralı onarıyor"), sec(dil, "Teaching one form: the rule before and after", "Tek biçim öğretilince kural: önce ve sonra")), sec(dil, "Real mistakes of the original models on made-up words, repaired by the tool. Average of each model's repairs.", "Özgün modellerin uydurma kelimelerdeki gerçek hataları, aracın onarımıyla. Her modelin onarımlarının ortalaması."))
    dip = footer(fig, sec(dil, "Pre-registered test, held-out words. Verdict: results/tool-evaluation/karar.md (A4).", "Ön kayıtlı sınama, hiç görülmemiş kelimeler. Hüküm: results/tool-evaluation/karar.md (A4)."))
    el = [Line2D([], [], marker="o", ls="", mfc=SURFACE, mec=GRAY, mew=1.6, ms=6, label=sec(dil, "before", "önce")), Line2D([], [], marker="o", ls="", color=BLUE, ms=6.5, label=sec(dil, "after", "sonra")), Line2D([], [], marker="o", ls="", color=ORANGE, ms=6.5, label=sec(dil, "after, worse than before", "sonra, öncekinden kötü"))]
    alt = legend_below(fig, el, bottom=dip, ncol=3)
    h = fig.get_figheight()
    fig.subplots_adjust(left=0.155, right=0.985, top=ust - 0.3 / h, bottom=alt + 0.45 / h, wspace=0.06)
    save(fig, out)


def enerji(R: list[dict], out: Path, dil: str) -> bool:
    e = K.enerji(R, ail=lambda m: m).get("aileler")
    if not e:
        return False
    M = [m for m in sira(R) if m in e]
    fig, a = plt.subplots(figsize=(8.8, 2.1 + 0.27 * len(M)), dpi=200)
    axes_style(a, "x")
    for i, m in enumerate(M):
        _, _, tam, pr, s0 = e[m]
        a.plot([s0 / 1000, tam / 1000], [i, i], color=GRAY, lw=1.0, alpha=0.6, zorder=2)
        a.scatter([tam / 1000], [i], s=36, facecolor=SURFACE, edgecolor=GRAY, lw=1.6, zorder=3)
        a.scatter([pr / 1000], [i], s=40, color=BLUE, edgecolor=SURFACE, lw=1.0, zorder=4)
        a.scatter([s0 / 1000], [i], s=34, marker="D", color=AQUA, edgecolor=SURFACE, lw=0.9, zorder=4)
    a.set_xscale("log")
    _satirlar(a, M, dil)
    from matplotlib.ticker import FuncFormatter, NullFormatter

    a.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}".replace(".", "," if dil == "tr" else ".")))
    a.xaxis.set_minor_formatter(NullFormatter())
    a.set_xlabel(sec(dil, "Energy of the graphics card (kJ, log scale)", "Ekran kartının harcadığı enerji (kJ, logaritmik)"))
    from matplotlib.lines import Line2D

    ust = header(fig, baslik(R, "A7", sec(dil, "Forecasting costs a fraction of trying", "Öngörmek, denemenin küçük bir bölümü kadar enerji istiyor"), sec(dil, "Energy of forecasting and of trying", "Öngörmenin ve denemenin enerjisi")), sec(dil, "Trying: a full 160-step edit and measuring its result once. Read from the card's own energy counter.", "Denemek: 160 adımlık düzeltmenin tamamı ve sonucun bir kez ölçülmesi. Kartın kendi enerji sayacından okundu."))
    dip = footer(fig, sec(dil, f"Card: {', '.join(sorted({r['bildirim'].get('device', '?') for r in R}))}; nothing else was running. Processor, memory and cooling are not included. Verdict: karar.md (A7).", f"Kart: {', '.join(sorted({r['bildirim'].get('device', '?') for r in R}))}; kartta başka iş yoktu. İşlemci, bellek ve soğutma içinde değildir. Hüküm: karar.md (A7)."))
    el = [Line2D([], [], marker="D", ls="", color=AQUA, ms=5.5, label=sec(dil, "forecast, zero steps", "öngörü, sıfır adım")), Line2D([], [], marker="o", ls="", color=BLUE, ms=6.5, label=sec(dil, "forecast, 20-step rehearsal", "öngörü, 20 adımlık prova")), Line2D([], [], marker="o", ls="", mfc=SURFACE, mec=GRAY, mew=1.6, ms=6, label=sec(dil, "trying and measuring", "deneyip ölçmek"))]
    alt = legend_below(fig, el, bottom=dip, ncol=3)
    h = fig.get_figheight()
    fig.subplots_adjust(left=0.185, right=0.975, top=ust - 0.06 / h, bottom=alt + 0.45 / h)
    save(fig, out)
    return True


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kok", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--dil", default="en", choices=["en", "tr"])
    a = ap.parse_args(argv)
    out, son = a.out or a.kok / "figures", "_tr" if a.dil == "tr" else ""
    out.mkdir(parents=True, exist_ok=True)
    R = [r for r in K.oku(a.kok) if K.gecerli(r)]
    ongoru(R, out / f"ongoru{son}.png", a.dil)
    koruma(R, out / f"koruma{son}.png", a.dil)
    onarim(R, out / f"onarim{son}.png", a.dil)
    print(f"ongoru, koruma, onarim{', enerji' if enerji(R, out / f'enerji{son}.png', a.dil) else ''} → {out}")


if __name__ == "__main__":
    main()
