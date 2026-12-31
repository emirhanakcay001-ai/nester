"""Doz–yanıt görselleri.  python analysis/fig_doz.py results/dev/k7_dose_full   → <kök>/figures/

  yol_<hücre>.png       : adım adım gerçek düzeltme. Yatay eksen eğitim adımı (logaritmik), dikey eksen yanlış cevap yüzdesi: dokunulan biçim,
                          aynı kuralın diğer biçimleri, başka dilde benzer kural, başka dilde ilgisiz kural. Bant: tohum aralığı.
  onizleme_<hücre>.png  : ön izleme ile gerçek düzeltme AYNI dozda. Yatay eksen doz (dokunulan biçimin ayrımı kendi özgün ayrımının kaç katı oynadı;
                          1 = silindi). Düz çizgi: gerçek düzeltme. Kesikli çizgi: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek).
  doz_ongoru.png        : bütün hücreler: silinme anı için ön izlemenin söylediği ile gerçekleşen (yanlış oranındaki değişim). Çapraz çizgi = tam isabet.
  doz_ongoru_prova.png  : aynı saçılım, kısa prova için.
  doz_duraklar.png      : başka dildeki kurallar: önce → silinme anı → en kötü an → son. Yalnız sona bakan ölçümün kaçırdığı.
  doz_erken.png         : ne kadar erken görülebilir? Ön izlemenin baktığı adım sayısına göre silinme anı öngörüsünün hatası (taban çizgileriyle).
  doz_izgara.png        : çok dilli modellerde ünlü uyumu düzeltmeleri, adım adım (küçük çoğullar).
  kilitli_ongoru_<kaynak>.png : kilitli sınama (kökte kilitli_sinama.json varsa): önceden kaydedilen ön izleme ↔ görülmemiş modellerde gerçekleşen.

Yazılar İngilizcedir; durak görseli ``lang="tr"`` ile Türkçe de çizilir. Dipnot, koşunun geliştirme mi doğrulayıcı mı olduğunu klasörden okur
(``analysis/gorsel_notu.py``); renkler ve yerleşim ``analysis/gorsel_stil.py`` içindedir.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from matplotlib.lines import Line2D

sys.path.insert(0, str(Path(__file__).resolve().parent))
from doz import Cell, load, unfinished  # noqa: E402
from gorsel_notu import DEV, note, tr  # noqa: E402
from gorsel_stil import AQUA, BLUE, DASHED, DOTTED, GRAY, INK, INK2, ORANGE, SURFACE, axes_style, footer, header, legend_below, percent, plt, save  # noqa: E402

NOTE = DEV  # main() kökün klasörüne göre değiştirir (doğrulayıcı koşuda başka dipnot)
TOUCH = {"tr_harmony": "Turkish -lar/-ler", "hu_harmony": "Hungarian -ban/-ben", "en_number": "English is/are", "fi_harmony": "Finnish -issa/-issä", "es_gender": "Spanish nuevo/nueva",
         "es_number": "Spanish son/es"}
KIND = {"tr_harmony": "harmony", "hu_harmony": "harmony", "fi_harmony": "harmony", "en_number": "number", "es_gender": "gender", "es_number": "number"}
LANGUAGE = {"tr_harmony": "tr", "hu_harmony": "hu", "fi_harmony": "fi", "en_number": "en", "es_gender": "es", "es_number": "es"}
SERIES = (("same", "Other forms of the same rule", BLUE), ("related", "Similar rule in another language", ORANGE), ("unrelated", "Unrelated rule in another language", GRAY),
          ("same_language", "Unrelated rule in the same language", AQUA))
OPTIONAL = ("same_language",)  # yalnız bulunduğu hücrenin açıklama kutusuna girer (eski görseller değişmesin)


def series_of(panel: str, task: str) -> str | None:
    """Panelin çizileceği seri: aynı kuralın diğer biçimleri, başka dilde benzer kural, başka dilde ilgisiz kural, aynı dilde ilgisiz kural. Diğer paneller bu görselde yer almaz."""
    head, _, key = panel.partition(":")
    if panel == "kardes":
        return "same"
    if head == "dil":
        if KIND.get(key) == KIND.get(task):
            return "related"
        return "same_language" if LANGUAGE.get(key) is not None and LANGUAGE.get(key) == LANGUAGE.get(task) else "unrelated"
    return None


def wrong_by_series(c: Cell, point: dict) -> dict[str, float]:
    """Bir ölçüm noktasında, görseldeki her çizgi için ortalama yanlış oranı."""
    g = c.group_stats(point)
    out: dict[str, list[float]] = {}
    for n, v in g.items():
        s = series_of(n, c.rec["task"])
        if s and "wrong" in v:
            out.setdefault(s, []).append(v["wrong"])
    return {s: float(np.mean(v)) for s, v in out.items()}


def curves(c: Cell, n_grid: int = 49, cap: float = 4.0, preview: str | None = None) -> dict:
    """Ortak doz ızgarasında: gerçek yol (tohum ortalaması, en az, en çok) ve ön izleme; seri başına yanlış yüzdesi.

    ``preview``: 'lora1' (tek adım + ölçek; her tohumun kendi ışını, ortalaması çizilir) ya da 'ray' (eğitimsiz gradyan ışını). Verilmezse kayıtta olan ilk uygun kaynak.
    """
    preview = preview or next((k for k in ("lora1", "ray") if k in c.sources()), None)
    paths = {sd: c.curve("path", sd) for sd in c.seeds}
    top = min(cap, min(max(c.dose(p) for p in pts) for pts in paths.values()))
    grid = np.linspace(0.0, top, n_grid)
    base = wrong_by_series(c, c.base)

    def sample(curve_list: list, g: np.ndarray) -> dict[str, np.ndarray]:
        out = {s: np.full((len(curve_list), len(g)), np.nan) for s in base}
        for i, pts in enumerate(curve_list):
            for j, D in enumerate(g):
                p = c.base if D == 0 else c.at_dose(pts, float(D))
                if p is not None:
                    for s, v in wrong_by_series(c, p).items():
                        out[s][i, j] = v
        return out

    real = sample(list(paths.values()), grid)
    ray, rgrid = {}, np.zeros(1)
    if preview:
        rays = [c.curve(preview, sd) for sd in c.seeds] if preview.startswith("lora") else [c.curve(preview)]
        rtop = min(cap, min(max(c.dose(p) for p in pts) for pts in rays))
        if rtop > 0:
            rgrid = np.linspace(0.0, rtop, max(2, int(n_grid * rtop / max(top, 1e-9))))
            ray = {s: np.nanmean(v, 0) for s, v in sample(rays, rgrid).items()}
    goal = [g["dose"] for sd in c.seeds if (g := c.goal(sd))]
    return {"grid": grid, "real": real, "ray_grid": rgrid, "ray": ray, "goal": float(np.mean(goal)) if goal else None, "top": top, "preview": preview}


def path_series(c: Cell) -> dict:
    """Adım adım, tohum × adım: dokunulan biçimde ve her seride yanlış yüzdesi; ayrıca doz."""
    from doz import stats

    steps = [t for t in c.rec["steps"] if c.point(f"s{c.seeds[0]}|t{t}") is not None]
    names = ["touched"] + [k for k, _, _ in SERIES]
    out = {n: np.full((len(c.seeds), len(steps) + 1), np.nan) for n in names} | {"dose": np.zeros((len(c.seeds), len(steps) + 1))}
    for i, sd in enumerate(c.seeds):
        for j, p in enumerate([c.base] + [c.point(f"s{sd}|t{t}") for t in steps]):
            out["dose"][i, j] = c.dose(p)
            out["touched"][i, j] = 100 * float(stats(p["kardes"], c.y["kardes"], c.tau["kardes"])["wrong"][0])
            for k, v in wrong_by_series(c, p).items():
                out[k][i, j] = v
    return {"steps": steps, "series": {k: v for k, v in out.items() if not np.isnan(v).all()}}


STEP_TICKS, STEP_LABELS = [0.5, 1, 2, 5, 10, 20, 50, 160], ["before", "1", "2", "5", "10", "20", "50", "160"]


def _step_axis(ax) -> None:
    """Logaritmik adım ekseni; özgün model 1. adımın soluna ("before") konur."""
    ax.set_xscale("log")
    ax.set_xticks(STEP_TICKS, STEP_LABELS)
    ax.minorticks_off()


def _apart(values: list[float], gap: float) -> list[float]:
    """Uç etiketlerinin dikey konumları: birbirine ``gap`` biriminden yakın olanlar yukarı kaydırılır (sıra korunur)."""
    order, out, last = sorted(range(len(values)), key=lambda i: values[i]), [0.0] * len(values), float("-inf")
    for i in order:
        out[i] = last = max(values[i], last + gap)
    return out


def draw_path(ax, c: Cell, title: str) -> None:
    """Zaman ekseninde gerçek düzeltme: önce ne bozuluyor, sonra ne toparlanıyor?"""
    ps = path_series(c)
    x = np.array([0.5] + ps["steps"], float)  # özgün model, logaritmik eksende 1. adımın soluna konur
    axes_style(ax)
    _step_axis(ax)
    dose = ps["series"]["dose"].mean(0)
    marks = []
    # Doz 1: ters öğretmede kural dokunulan biçimde silinmiştir; onarımda o biçimin sınıf ayrımı iki katına çıkmıştır.
    hit = np.where(dose >= 1.0)[0]
    if len(hit):
        marks.append((x[hit[0]], "rule erased\nin the edited form" if c.direction < 0 else "edited form's\nmargin doubled"))
    goal = [g["step"] for sd in c.seeds if (g := c.goal(sd))]
    if goal:
        marks.append((float(np.mean(goal)), "edit reaches\nits goal"))
    marks.sort()
    # İki işaret yan yanaysa yazılar üst üste biner: biri sola, diğeri sağa yaslanır. Yakınlık kâğıt üzerindeki uzaklıkla ölçülür (küçük panelde aynı adım farkı daha dardır).
    inch_per_decade = ax.get_position().width * ax.figure.get_figwidth() / np.log10(x[-1] * 1.6 / 0.45)
    close = len(marks) == 2 and np.log10(marks[1][0] / marks[0][0]) * inch_per_decade < 0.95
    for i, (xv, lab) in enumerate(marks):
        ax.axvline(xv, color=INK2, lw=0.9, ls=DOTTED, zorder=1)
        ha = ("right", "left")[i] if close else "center"
        ax.text(xv * ((0.95, 1.05)[i] if close else 1.0), 102.5, lab, ha=ha, va="bottom", fontsize=7, color=INK2, linespacing=1.15, multialignment=ha)
    styles = {"touched": ("The edited form itself", INK, (0, (1, 1.6)), 1.5)} | {k: (lab, col, "-", 2.0) for k, lab, col in SERIES}
    ends = []
    for key, (lab, col, ls, lw) in styles.items():
        if key not in ps["series"]:
            continue
        R = ps["series"][key]
        m = np.nanmean(R, 0)
        if key != "touched":
            ax.fill_between(x, np.nanmin(R, 0), np.nanmax(R, 0), color=col, alpha=0.14, lw=0, zorder=2)
        ax.plot(x, m, color=col, lw=lw, ls=ls, zorder=4 if key != "touched" else 3, label=lab)
        ends.append(float(m[-1]))
    for v, y in zip(ends, _apart(ends, 5.5)):
        ax.text(x[-1] * 1.1, y, percent(v), va="center", fontsize=8.5, color=INK)
    ax.set_xlim(0.45, x[-1] * 1.55)
    ax.set_ylim(-1, 100)
    ax.set_title(title, pad=27, fontweight="bold")
    ax.set_xlabel("Training step of the edit (log scale)")
    ax.set_ylabel("Wrong answers (%)")


def draw_text(ax, c: Cell, xmax: float) -> bool:
    """Yol görselinin alt şeridi: sıradan metindeki değişim (kendi dilinde, kuralın geçmediği konumlar; KL). Aynı adım ekseni; ayrı panel (ikinci eksen değil)."""
    per = [c.text(sd) for sd in c.seeds]
    steps = sorted({int(k) for x in per for k in x})
    if not steps:
        return False
    R = np.array([[x[str(k)]["own_free"] if str(k) in x else np.nan for k in steps] for x in per], float)
    x = np.array([0.5] + steps, float)
    R = np.concatenate([np.zeros((len(per), 1)), R], axis=1)  # özgün modelde değişim sıfırdır
    axes_style(ax)
    _step_axis(ax)
    m = np.nanmean(R, 0)
    ax.fill_between(x, np.nanmin(R, 0), np.nanmax(R, 0), color=INK2, alpha=0.14, lw=0, zorder=2)
    ax.plot(x, m, color=INK2, lw=1.8, zorder=3)
    top = int(np.nanargmax(m))
    ax.text(x[top] * 1.1, m[top], f"{m[top]:.2f}", va="center", fontsize=8, color=INK)
    ax.text(x[-1] * 1.1, m[-1], f"{m[-1]:.2f}", va="center", fontsize=8, color=INK)
    ax.set_xlim(0.45, xmax)
    ax.set_ylim(0, max(float(np.nanmax(R)) * 1.15, 0.05))
    ax.locator_params(axis="y", nbins=3)
    ax.set_ylabel("Ordinary text\nchange (KL)")
    ax.set_xlabel("Training step of the edit (log scale)")
    ax.tick_params(axis="x", pad=6)  # eksen adları, dikey eksenin en alttaki sayısına değmesin
    return True


def path_figure(c: Cell, title: str, out: Path) -> None:
    """Yol görseli: üstte grupların yanlış oranı, altta sıradan metindeki değişim (iki ayrı panel, ortak adım ekseni)."""
    has_text = any(c.text(sd) for sd in c.seeds)
    if has_text:
        fig, (ax, bx) = plt.subplots(2, 1, figsize=(6.6, 5.9), dpi=180, gridspec_kw={"height_ratios": [4, 1.15]})
    else:
        fig, ax = plt.subplots(figsize=(6.6, 4.6), dpi=180)
    bottom = footer(fig, "Lines: mean of seeds; bands: range over seeds. " + NOTE)
    fig.subplots_adjust(left=0.112, right=0.985)
    draw_path(ax, c, title)
    bottom = legend_below(fig, *ax.get_legend_handles_labels(), bottom=bottom)
    if has_text:
        ax.set_xlabel("")
        ax.tick_params(labelbottom=False)
        draw_text(bx, c, ax.get_xlim()[1])
    fig.subplots_adjust(top=1 - 0.62 / fig.get_figheight(), bottom=bottom + 0.42 / fig.get_figheight(), hspace=0.14)
    fig.align_ylabels()
    save(fig, out)


def preview_figure(c: Cell, title: str, out: Path) -> None:
    """Ön izleme ile gerçek düzeltme aynı dozda (yalnız ön izlemenin ulaştığı doza kadar). Uç değerler çizim alanının sağına yazılır."""
    cv = curves(c, cap=1.25)
    fig, ax = plt.subplots(figsize=(6.6, 4.7), dpi=180)
    axes_style(ax)
    stop = float(cv["ray_grid"][-1]) if len(cv["ray"]) else cv["top"]
    keep = cv["grid"] <= stop + 1e-9
    ends = []
    for key, label, color in SERIES:
        if key not in cv["real"]:
            continue
        R = cv["real"][key][:, keep]
        m = np.nanmean(R, 0)
        ax.fill_between(cv["grid"][keep], np.nanmin(R, 0), np.nanmax(R, 0), color=color, alpha=0.14, lw=0, zorder=2)
        ax.plot(cv["grid"][keep], m, color=color, lw=2, zorder=4)
        if key in cv["ray"]:
            ax.plot(cv["ray_grid"], cv["ray"][key], color=color, lw=2, ls=(0, (2.5, 2)), zorder=5)
            ends.append((float(m[-1]), float(cv["ray"][key][-1]), color))
    for (real, pred, color), y in zip(ends, _apart([e[0] for e in ends], 6.0)):  # yazının başındaki nokta, sayıların hangi gruba ait olduğunu gösterir
        ax.plot([1.022], [y], marker="o", ms=5, color=color, ls="", transform=ax.get_yaxis_transform(), clip_on=False)
        ax.annotate(f"edit {percent(real)} · preview {percent(pred)}", (1.022, y), xycoords=("axes fraction", "data"), xytext=(6, 0), textcoords="offset points", va="center", fontsize=8.5, color=INK)
    ax.set_xlim(0, stop)
    ax.set_ylim(-1, 100)
    ax.set_title(title, pad=10, fontweight="bold")
    ax.set_xlabel("Dose: how far the edited form was pushed (1 = its rule is erased)" if c.direction < 0 else "Dose: how far the edited form was pushed (1 = its margin has doubled)")
    ax.set_ylabel("Wrong answers on untouched forms (%)")
    h = [Line2D([], [], color=col, lw=2, label=lab) for k, lab, col in SERIES if k in cv["real"]]
    h += [Line2D([], [], color=INK2, lw=2, label="Real edit (mean of seeds; band: seed range)"),
          Line2D([], [], color=INK2, lw=2, ls=(0, (2.5, 2)), label="Preview: first optimizer step only, scaled up" if cv["preview"] != "ray" else "Preview: gradient direction, no training")]
    bottom = legend_below(fig, h, bottom=footer(fig, NOTE))
    fig.subplots_adjust(left=0.112, right=0.755, top=1 - 0.42 / fig.get_figheight(), bottom=bottom + 0.42 / fig.get_figheight())
    save(fig, out)


KIND_STYLE = {"kardes": ("Other forms of the same rule", BLUE, "o"), "havuz": ("Other forms of the same rule", BLUE, "o"), "gercek": ("Real words, same rule", BLUE, "s"),
              "dil:benzer": ("Similar rule in another language", ORANGE, "o"), "dil-gercek:benzer": ("Real words, similar rule in another language", ORANGE, "s"),
              "dil:ilgisiz": ("Unrelated rule in another language", GRAY, "o"), "dil-gercek:ilgisiz": ("Real words, unrelated rule in another language", GRAY, "s"),
              "ayni-dil:ilgisiz": ("Unrelated rule in the same language", AQUA, "o"), "ayni-dil-gercek:ilgisiz": ("Real words, unrelated rule in the same language", AQUA, "s")}


def scatter(rows: list[dict], skill: dict | None, out: Path, source: str, what: str = "one optimizer step, scaled up", headline: str = "Preview and real edit at the moment of erasure",
            prior: str = "average of other model families") -> bool:
    """Silinme anı: ön izleme ↔ gerçekleşen (yanlış oranındaki değişim, puan). Her nokta bir grup (bir hücrenin bir paneli)."""
    if not rows:
        return False
    width, height = 6.6, 8.5
    fig, ax = plt.subplots(figsize=(width, height), dpi=180)
    axes_style(ax, "both")
    lo = min(-5.0, min(min(r["f_wrong"], r["erase_wrong"]) for r in rows) - 3)
    hi = max(60.0, max(max(r["f_wrong"], r["erase_wrong"]) for r in rows) + 3)
    ax.plot([lo, hi], [lo, hi], color=INK2, lw=1, ls=DOTTED, zorder=1)
    present = {r["kind"] for r in rows}
    order = [k for k in KIND_STYLE if k in present] + sorted(present - set(KIND_STYLE))
    seen = set()
    for kind in sorted(order, key=lambda k: KIND_STYLE.get(k, ("", GRAY, "o"))[1] != GRAY):  # bağlam rengi altta kalır
        lab, col, mk = KIND_STYLE.get(kind, (kind, GRAY, "o"))
        P = [(r["f_wrong"], r["erase_wrong"]) for r in rows if r["kind"] == kind]
        ax.plot([p[0] for p in P], [p[1] for p in P], marker=mk, ms=6.2, color=col, mec=SURFACE, mew=0.9, ls="", zorder=3, label=None if (lab, col, mk) in seen else lab)
        seen.add((lab, col, mk))
    ax.set_xlim(lo, hi)
    ax.set_ylim(lo, hi)
    ax.set_aspect("equal")
    ax.set_xlabel("Preview: predicted rise in wrong answers (points)")
    ax.set_ylabel("Real edit, when the edited rule is erased (points)")
    sub = f"Preview: {what}. Dotted diagonal: perfect forecast."
    if skill and skill.get("n"):
        sub += (f"\n{skill['n']} groups · {skill['n_cells']} cells · {skill['n_families']} model families. Mean absolute error (points): preview {skill['mae_forecast']:.1f}; "
                f"{prior} {skill['mae_prior']:.1f}; “nothing changes” {skill['mae_nochange']:.1f}; seed to seed (best possible) {skill['mae_seed_ceiling']:.1f}.")
    header(fig, headline, sub)
    named = dict(zip(*ax.get_legend_handles_labels()[::-1]))
    labels = [lab for lab in dict.fromkeys(KIND_STYLE[k][0] for k in order if k in KIND_STYLE)] + [k for k in order if k not in KIND_STYLE]
    bottom = legend_below(fig, [named[lab] for lab in labels], labels, bottom=footer(fig, f"{NOTE} Forecast source: {source}."))
    side = width - 0.78  # kare çizim alanı, inç; açıklama kutusunun hemen üstüne oturur (eşit ölçekli eksende otomatik yerleşim eksen adını kaydırıyor)
    ax.set_position((0.64 / width, bottom + 0.45 / height, side / width, side / height))
    save(fig, out)
    return True


CLEAR = {"fc": SURFACE, "ec": "none", "pad": 0.8}  # yazının arkasındaki zemin: kılavuz çizgisi yazıyı kesmesin


def early_chart(E: dict, out: Path) -> bool:
    """"Ne kadar erken görülebilir?" Yatay eksen: öngörünün baktığı adım sayısı (ortalama); dikey eksen: silinme anındaki payda ortalama mutlak hata."""
    rows = [e for e in E.get("rows", []) if e["steps"] is not None]
    if not rows:
        return False
    fig, ax = plt.subplots(figsize=(6.8, 4.9), dpi=180)
    axes_style(ax)
    b = E["baselines"]
    top = max([e["mae_received"] for e in rows] + [b["prior_received"]]) * 1.38  # üstteki boşluk, silinme çizgisinin yazısı içindir
    xmax = max(e["steps"] for e in rows) + 1.6
    if E.get("erase_step_mean"):  # ufuk: düzeltilen biçimde kuralın silindiği ortalama adım
        xe = E["erase_step_mean"]
        xmax = max(xmax, xe + 0.35)
        ax.axvline(xe, color=INK2, lw=1.0, ls=DOTTED, zorder=1)
        right = xe < xmax / 2  # yazı, çizginin geniş kalan yanında ve bütün verilerin üstünde durur
        ax.text(xe + (0.12 if right else -0.12), top * 0.985, f"edited rule is erased\n(on average at step {xe:.1f})", ha="left" if right else "right", va="top", fontsize=8, color=INK2, bbox=CLEAR, zorder=3)
    reh = sorted((e for e in rows if e["source"].startswith("prova@")), key=lambda e: e["steps"])
    if reh:
        ax.plot([e["steps"] for e in reh], [e["mae_received"] for e in reh], color=BLUE, lw=2, marker="o", ms=7, mec=SURFACE, mew=1.1, zorder=4, label="Short rehearsal: first steps of the real edit")
        for e, shift in ((reh[0], (0, 7)), (reh[-1], (8, 2))):  # yalnız uç değerler yazılır; aradakileri eksen verir
            ax.annotate(f"{e['mae_received']:.2f}", (e["steps"], e["mae_received"]), xytext=shift, textcoords="offset points", ha="center" if not shift[0] else "left", va="bottom", fontsize=8.5, color=INK, bbox=CLEAR, zorder=3)
    one = next((e for e in rows if e["source"].startswith("lora1@")), None)
    if one:
        ax.plot([one["steps"]], [one["mae_received"]], marker="D", ms=7.5, color=ORANGE, mec=SURFACE, mew=1.1, ls="", zorder=5, label="Instant preview: one step, scaled up")
        ax.annotate(f"{one['mae_received']:.2f}", (one["steps"], one["mae_received"]), xytext=(0, 7), textcoords="offset points", ha="center", va="bottom", fontsize=8.5, color=INK)
    base = [(b["prior_received"], "average of other model families (does not look at the model)", GRAY), (b["ceiling_received"], "seed-to-seed difference (best possible)", INK2)]
    for y, lab, col in base:
        if y is not None:
            ax.axhline(y, color=col, lw=1.3, ls=DASHED, zorder=1, label=f"{lab[0].upper()}{lab[1:]}: {y:.2f}")
    ax.set_xlim(0.2, xmax)
    ax.set_ylim(0, top)
    ax.locator_params(axis="y", nbins=5)
    ax.yaxis.set_major_formatter("{x:.2f}")
    ax.set_xlabel(f"Steps of the real edit used for the preview (the full edit takes {E.get('full_steps')} steps)")
    ax.set_ylabel("Mean absolute error of the predicted share")
    up = header(fig, "How early can the side effects be seen?", f"{E['n']} groups in {rows[0]['n_cells']} cells. Share: how much of a rule is lost at the moment the edited rule is erased.")
    bottom = legend_below(fig, *ax.get_legend_handles_labels(), bottom=footer(fig, NOTE), ncol=1)
    fig.tight_layout(rect=(0.004, bottom, 0.99, up))
    save(fig, out)
    return True


def landmark_rows(L: list[dict], kinds=("dil:benzer",), lang: str = "en") -> list[tuple]:
    """Durak görselinin satırları: (etiket, önce, silinme anı, en kötü an, son), yanlış yüzdesi. Satır: hücre × panel; en çok bozulan üstte.

    Aynı model ve aynı dil çifti birden çok kez varsa (başka bir biçime dokunulmuş hücre) etikete dokunulan biçim eklenir; yoksa iki satır ayırt edilemez.
    """
    raw = []
    for r in L:
        for n, g in r["groups"].items():
            if g["kind"] in kinds and g["at_erase"] is not None:
                a, b = TOUCH.get(r["task"], r["task"]).split(" ")[0], TOUCH.get(n.split(":", 1)[1], n).split(" ")[0]
                raw.append(((r["model"], a, b), r.get("dokun"), (g["base"], g["base"] + g["at_erase"], g["base"] + g["at_peak"], g["base"] + g["at_end"])))
    twice = {k for k, _, _ in raw if sum(k == q for q, _, _ in raw) > 1}
    label = tr("{model} · {a}{form} → {b}", lang)
    rows = [(label.format(model=k[0], a=tr(k[1], lang), form=" (" + tr(d, lang) + ")" if k in twice and d else "", b=tr(k[2], lang)), *v) for k, d, v in raw]
    return sorted(rows, key=lambda x: -(x[3] - x[1]))


def landmark_chart(L: list[dict], out: Path, kinds=("dil:benzer",), lang: str = "en") -> bool:
    """Başka dildeki kural grupları: önce → en kötü an → son (yanlış yüzdesi). Satır: hücre × panel. ``lang`` "tr": yazılar Türkçe.

    Başlık sonuç bildirmez: aynı betik doğrulayıcı koşuyu da çizer.
    """
    rows = landmark_rows(L, kinds, lang)
    if not rows:
        return False
    height = 0.31 * len(rows) + 2.35
    fig, ax = plt.subplots(figsize=(8.4, height), dpi=180)
    axes_style(ax, "x")
    for i, (_, b, _, pk, en) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.plot([min(b, en, pk), max(b, en, pk)], [y, y], color="#c4c4c4", lw=2, zorder=2, clip_on=False)
        ax.plot([b], [y], marker="o", ms=7, color=SURFACE, mec=GRAY, mew=1.5, ls="", zorder=3, clip_on=False)
        ax.plot([pk], [y], marker="D", ms=6.6, color=ORANGE, mec=SURFACE, mew=1.0, ls="", zorder=4, clip_on=False)
        ax.plot([en], [y], marker="o", ms=7.6, color=BLUE, mec=SURFACE, mew=1.1, ls="", zorder=5, clip_on=False)
        ax.annotate(f"{percent(b, lang)} → {percent(pk, lang)} → {percent(en, lang)}", (1.0, y), xycoords=("axes fraction", "data"), xytext=(10, 0), textcoords="offset points", va="center", fontsize=8.5, color=INK)
    ax.set_yticks(range(len(rows)), [r[0] for r in rows][::-1])
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.7, len(rows) - 0.3)
    ax.set_xlabel(tr("Wrong answers on the similar rule of the other language (%)", lang))
    h = [Line2D([], [], marker="o", ms=7, color=SURFACE, mec=GRAY, mew=1.5, ls="", label=tr("before the edit", lang)),
         Line2D([], [], marker="D", ms=6.6, color=ORANGE, mec=SURFACE, ls="", label=tr("worst moment during the edit", lang)),
         Line2D([], [], marker="o", ms=7.6, color=BLUE, mec=SURFACE, ls="", label=tr("end of the edit", lang))]
    top = header(fig, tr("The similar rule of another language while one form is edited", lang),
                 tr("Wrong answers before the edit → at the worst moment → at the end. Rows: model and edited language → measured language.", lang))
    bottom = legend_below(fig, h, ncol=3, bottom=footer(fig, tr("Worst moment: the step is chosen on the other seeds and the value is read on this seed, so it can fall below the end value. ", lang) + tr(NOTE, lang)))
    fig.tight_layout(rect=(0.004, bottom, 0.99, top))
    save(fig, out)
    return True


def grid(cells: list[tuple[dict, Cell]], out: Path, ncol: int = 3) -> bool:
    """Küçük çoğullar: seçilen hücrelerin adım adım yolları yan yana."""
    if not cells:
        return False
    ncol = min(ncol, len(cells))
    nrow = -(-len(cells) // ncol)
    fig, axes = plt.subplots(nrow, ncol, figsize=(4.4 * ncol, 3.3 * nrow + 1.5), dpi=150, squeeze=False)
    for ax in axes.ravel()[len(cells):]:
        ax.axis("off")
    present = {k for _, c in cells for k in wrong_by_series(c, c.base)}
    h = [Line2D([], [], color=INK, lw=1.5, ls=(0, (1, 1.6)), label="The edited form itself")] + [Line2D([], [], color=col, lw=2, label=lab) for k, lab, col in SERIES if k not in OPTIONAL or k in present]
    top = header(fig, "Vowel harmony edited in one language: wrong answers along the edit", "One panel per model and edited form. Lines: mean of seeds; bands: range over seeds.")
    bottom = legend_below(fig, h, ncol=len(h) if ncol > 1 else 2, bottom=footer(fig, NOTE))
    for i, (rec, c) in enumerate(cells):
        ax = axes.ravel()[i]
        draw_path(ax, c, cell_title(rec))
        ax.set_xlabel("Training step (log scale)" if i >= len(cells) - ncol else "")
        ax.set_ylabel("Wrong answers (%)" if i % ncol == 0 else "")
    fig.tight_layout(rect=(0.002, bottom, 0.998, top), h_pad=1.4, w_pad=1.2)
    save(fig, out)
    return True


def locked_scatters(root: Path, out: Path) -> list[Path]:
    """Kilitli sınama (``<kök>/kilitli_sinama.json`` varsa): önceden kaydedilen öngörü ↔ görülmemiş hücrelerde gerçekleşen; her birincil öngörü için bir saçılım."""
    f = root / "kilitli_sinama.json"
    if not f.exists():
        return []
    import json

    done = []
    for src, k in json.loads(f.read_text()).items():
        if not k.get("n"):
            continue
        e = k["erase"]["wrong"]
        skill = {"n": k["n"], "n_cells": k["n_cells"], "n_families": k["n_families"]} | {x: e[x] for x in ("mae_forecast", "mae_prior", "mae_nochange", "mae_seed_ceiling")}
        what = "one optimizer step, scaled up" if src.startswith("lora1") else f"short rehearsal (the real edit, up to dose {src.split('@')[1]})"
        p = out / f"kilitli_ongoru_{src.split('@')[0]}.png"
        if scatter(k["rows"], skill, p, src, what, headline="Held-out models: previews recorded before the edits", prior="same kind of group in the development cells"):
            done.append(p)
    return done


def touched_label(task: str, dokun: str | None) -> str:
    """Düzeltilen biçimin okunur adı (dil + ek çifti). Olağan biçimde hazır etiket; başka bir biçime dokunulmuşsa ek çifti kural tanımından okunur, okunamazsa biçimin adı köşeli ayraçla yazılır.

    Eskiden başka biçimde de olağan biçimin eki yazılıyordu ("Hungarian -ban/-ben [dative]"); oysa o hücrede düzeltilen ek -nak/-nek'tir.
    """
    base = TOUCH.get(task, task)
    if not dokun or dokun in ("plural", "inessive", "be_present", "new", "be"):
        return base
    lang = base.split(" ")[0]
    try:
        from nester.rules import RULES

        t = RULES[task].target(dokun)
        dash = "-" if RULES[task].kind == "harmony" else ""
        return f"{lang} {dash}{t.one.strip()}/{dash}{t.zero.strip()}"
    except (ImportError, KeyError, StopIteration, AttributeError):
        return f"{lang} [{dokun}]"


def cell_title(rec: dict) -> str:
    """Görselin başlığı: model ve düzeltilen biçim."""
    return f"{rec['model'].split('/')[-1]} · edited: {touched_label(rec['task'], rec.get('dokun'))}" + (" (repair)" if rec["yon"] == "onar" else "")


def main(root: Path) -> None:
    global NOTE
    NOTE = note(root)
    out = root / "figures"
    out.mkdir(exist_ok=True)
    files = sorted(p for p in root.glob("*_*.json") if not p.name.startswith(("doz_", "kilitli_", "tarif_", "_", ".")) and p.with_suffix(".npz").exists())
    for p in files:
        rec, Z = load(p)
        c = Cell(rec, Z)
        if not c.seeds or unfinished(rec, Z):  # yalnız öngörü evresi koşmuş: çizilecek yol yok; koşusu süren (yarım) hücre de çizilmez
            continue
        path_figure(c, cell_title(rec), out / f"yol_{p.stem}.png")
        preview_figure(c, cell_title(rec), out / f"onizleme_{p.stem}.png")
        print(f"yazıldı: {out}/yol_{p.stem}.png, onizleme_{p.stem}.png")
    import json

    from doz import KIND, fkey

    beceri = root / "doz_beceri.json"
    if beceri.exists():  # önce: python analysis/doz.py <kök>
        B = json.loads(beceri.read_text())
        src = fkey("lora1")
        if scatter(B.get("forecast_rows", {}).get(src, []), B.get("forecast_skill", {}).get(f"ters|{src}|wrong|0"), out / "doz_ongoru.png", src):
            print(f"yazıldı: {out}/doz_ongoru.png")
        reh = next((k for k in B.get("forecast_rows", {}) if k.startswith("prova@") and k in (B.get("warning_skill") or {})), None)  # birincil kısa prova
        if reh and scatter(B["forecast_rows"][reh], B.get("forecast_skill", {}).get(f"ters|{reh}|wrong|0"), out / "doz_ongoru_prova.png", reh,
                           f"short rehearsal (the real edit, up to dose {reh.split('@')[1]})"):
            print(f"yazıldı: {out}/doz_ongoru_prova.png")
        if landmark_chart(B.get("landmarks", []), out / "doz_duraklar.png"):
            print(f"yazıldı: {out}/doz_duraklar.png")
        if early_chart(B.get("early_curve") or {}, out / "doz_erken.png"):
            print(f"yazıldı: {out}/doz_erken.png")
    for q in locked_scatters(root, out):
        print(f"yazıldı: {q}")
    multi = []
    for p in files:  # ünlü uyumu düzeltilmiş ve başka dilde benzer kurala bakılmış hücreler
        rec, Z = load(p)
        if rec["yon"] == "ters" and KIND.get(rec["task"]) == "uyum" and any(n.startswith("dil:") and KIND.get(n.split(":", 1)[1]) == "uyum" for n in rec["panels"]):
            c = Cell(rec, Z)
            if c.seeds and not unfinished(rec, Z):  # yalnız öngörü evresi koşmuş hücrenin yolu yok: ızgaraya girmez; koşusu süren (yarım) hücre de girmez
                multi.append((rec, c))
    if grid(multi, out / "doz_izgara.png"):
        print(f"yazıldı: {out}/doz_izgara.png ({len(multi)} hücre)")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "results/dev/k7_dose_full"))
