"""Harita deneyinin görselleri.  python analysis/fig_harita.py results/dev/k3_map   → <kök>/figures/*.png

  harita_matris   : model başına ızgara: satır = ters öğretilen kural, sütun = bakılan kural; hücre = yanlış cevap %, önce → sonra
  harita_diller   : bir dilde yapılan düzeltme nerelere ulaştı? (aynı dilin diğer ekleri · başka dilin benzer kuralı · ilgisiz kural) yanlış cevap %, önce → sonra
  harita_fiiller  : tek fiil çifti düzeltilince diğer fiil çiftleri ve ilgisiz çiftler ne kadar değişti; eğitimden önceki yoklama ne demişti
  harita_onar     : doğru kural tek biçimde öğretilince (onarım) yanlış cevap %, önce → sonra

Yazılar İngilizcedir. Renkler ve yerleşim ``analysis/gorsel_stil.py`` içindedir.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize
from matplotlib.lines import Line2D

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gorsel_notu import DEV, note  # noqa: E402
from gorsel_stil import AQUA, BLUE, GRAY, INK, INK2, ORANGE, RISE, SURFACE, axes_style, footer, header, ink_on, legend_below, percent, plt, save  # noqa: E402
from harita import DEFAULT_TOUCH, summarize  # noqa: E402

NOTE = DEV  # main() kökün klasörüne göre değiştirir
RULE = {"tr_harmony": "Turkish vowel harmony", "hu_harmony": "Hungarian vowel harmony", "fi_harmony": "Finnish vowel harmony", "en_number": "English verb agreement", "es_gender": "Spanish gender agreement"}
KIND = {"tr_harmony": "harmony", "hu_harmony": "harmony", "fi_harmony": "harmony", "en_number": "number", "es_gender": "gender"}
OTHER = {"elative": "-ból/-ből", "ablative": "-tól/-től", "adessive": "-nál/-nél"}  # olağan dışı dokunulan biçimler (farklı ünlü çiftleri)
TOUCH = {"tr_harmony": "Turkish -lar/-ler", "hu_harmony": "Hungarian -ban/-ben", "en_number": "English is/are", "fi_harmony": "Finnish -issa/-issä", "es_gender": "Spanish nuevo/nueva"}


def groups(s: dict) -> list[dict]:
    """Bir hücrenin okuma grupları: aynı kuralın dokunulmayan biçimleri; başka dilin benzer kuralı; ilgisiz kural. Her biri yanlış cevap % (önce, sonra)."""
    out = []
    for name in dict.fromkeys(r["panel"] for r in s["rows"]):
        rs = [r for r in s["rows"] if r["panel"] == name and r["kind"] == "uye"]
        if not rs or name.split(":")[0] in ("havuz", "gercek"):  # gerçek kelime panelleri (kendi dilinin ve diğer dilin) ayrı görselde
            continue
        if name == "kardes":
            kind, label = "same", f"{RULE.get(s['task'], s['task']).split(' ')[0]}: {len(rs)} untouched forms of the same rule"
        else:
            task = name.split(":", 1)[1]
            kind = "related" if KIND.get(task) == KIND.get(s["task"]) else "unrelated"
            label = f"{RULE.get(task, task)} ({len(rs)} forms)"
        out.append({"kind": kind, "label": label, "before": 100 * float(np.mean([r["wrong_base"] for r in rs])), "after": 100 * float(np.mean([r["wrong_after"] for r in rs]))})
    return out


def _dumbbells(ax, y: float, g: dict, color: str, pad: float = 2.5) -> None:
    """Önce (içi boş) → sonra (dolu)."""
    ax.plot([g["before"], g["after"]], [y, y], color=color, lw=2, zorder=2, clip_on=False)
    ax.plot([g["before"]], [y], marker="o", ms=6.6, color=SURFACE, mec=color, mew=1.5, ls="", zorder=3, clip_on=False)
    ax.plot([g["after"]], [y], marker="o", ms=7.4, color=color, mec=SURFACE, mew=1.1, ls="", zorder=4, clip_on=False)
    ax.text(max(g["before"], g["after"]) + pad, y, f"{percent(g['before'])} → {percent(g['after'])}", va="center", fontsize=8, color=INK)


def _stack(ax, blocks: list[tuple[str, list[dict]]], colors: dict[str, str], pad: float, xmax: float, slots: int) -> None:
    """Başlıklı satır öbekleri (bir öbek = bir hücre); ``slots``: panelin satır yüksekliği (bütün paneller aynı ölçekte çizilir)."""
    y, ticks, labels = 0.0, [], []
    for title, rows in blocks:
        ax.text(0, y, title, fontsize=8.5, color=INK, fontweight="bold", va="center", ha="left")
        y -= 1
        for g in rows:
            _dumbbells(ax, y, g, colors[g["kind"]], pad)
            ticks.append(y)
            labels.append(g["label"])
            y -= 1
        y -= 0.5
    ax.set_yticks(ticks, labels)
    ax.tick_params(labelsize=8)
    ax.tick_params(axis="y", pad=8)
    ax.set_ylim(0.8 - slots, 0.8)
    ax.set_xlim(0, xmax)
    axes_style(ax, "x")


def _columns(blocks: list[tuple[str, list[dict]]], ncol: int) -> list[list[tuple[str, list[dict]]]]:
    """Öbekleri sırayı bozmadan, boyları birbirine yakın ``ncol`` sütuna böler."""
    size = [len(rows) + 1.5 for _, rows in blocks]
    goal, out, used = sum(size) / ncol, [[]], 0.0
    for b, n in zip(blocks, size):
        if out[-1] and len(out) < ncol and used + n / 2 > goal * len(out):
            out.append([])
        out[-1].append(b)
        used += n
    return out


def languages(cells: list[dict], out: Path) -> bool:
    """Diller arası harita: yalnız başka bir dilin kuralına da bakılmış, ters öğretilen hücreler. Hücre çoksa sütunlara bölünür."""
    order = ["tr_harmony", "hu_harmony", "fi_harmony", "en_number", "es_gender"]
    cells = sorted((s for s in cells if s["yon"] == "ters" and any(g["kind"] != "same" for g in groups(s))), key=lambda s: (s["model"], order.index(s["task"]) if s["task"] in order else 9, s.get("dokun") or ""))
    if not cells:
        return False
    col = {"same": BLUE, "related": ORANGE, "unrelated": GRAY}
    usual = lambda s: not s.get("dokun") or s["dokun"] in ("plural", "inessive", "be_present", "new")
    what = lambda s: TOUCH.get(s["task"], s["task"]) if usual(s) else f"{RULE.get(s['task'], s['task']).split(' ')[0]} {OTHER.get(s['dokun'], s['dokun'])}"
    blocks = [(f"{s['model']} · reversed: {what(s)}", groups(s)) for s in cells]
    parts = _columns(blocks, 1 if sum(len(r) + 1.5 for _, r in blocks) <= 45 else 3)
    slots = max(sum(len(r) + 1.5 for _, r in b) for b in parts) + 0.6
    fig, axes = plt.subplots(1, len(parts), figsize=(6.6 * len(parts), 0.235 * slots + 1.95), dpi=170, squeeze=False)
    for ax, b in zip(axes[0], parts):
        _stack(ax, b, col, 2.6, 122, int(np.ceil(slots)))
        ax.set_xticks([0, 25, 50, 75, 100])
        ax.set_xlabel("Wrong answers on forms never shown in training (%)")
    h = [Line2D([], [], color=col[k], lw=2, marker="o", ms=6.5, label=t) for k, t in (("same", "same language, same rule"), ("related", "another language, same kind of rule"), ("unrelated", "another language, unrelated rule"))]
    h += [Line2D([], [], color=SURFACE, marker="o", ms=6.6, mec=INK2, mew=1.5, ls="", label="before"), Line2D([], [], color=INK2, marker="o", ms=7, ls="", label="after the correction")]
    top = header(fig, "Does a correction made in one language reach another language?", "One form of one rule is taught reversed; wrong answers on untouched forms, before → after.")
    bottom = legend_below(fig, h, ncol=len(h) if len(parts) > 1 else 2, bottom=footer(fig, f"Training data contained the corrected language only. Up to {max(s['seeds'] for s in cells)} seeds per cell. {NOTE}"))
    fig.tight_layout(rect=(0.004, bottom, 0.996, top), w_pad=1.5)
    save(fig, out)
    return True


def verbs(cells: list[dict], out: Path) -> bool:
    """Fiil havuzu: her çiftin hareketi (dokunulan çift = 1). Dolu: eğitimden sonra. Boş: eğitimden önceki tek adımlık yoklama.

    Satırlar bütün modellerde aynı sıradadır (ortalama harekete göre; ilgisiz çiftler en altta).
    """
    from nester.bench.tokens import EN_PL, EN_SG

    cells = [s for s in cells if s["yon"] == "ters" and any(r["panel"] == "havuz" for r in s["rows"])]
    if not cells:
        return False
    name = {"be_present": "are/is", "be_past": "were/was"} | {pl: f"{pl}/{sg}" for pl, sg in zip(EN_PL, EN_SG)}
    per = [{(r["kind"], r["pair"]): r for r in s["rows"] if r["panel"] in ("kardes", "havuz", "denetim") and r["kind"] != "dokunulan"} for s in cells]
    keys = sorted(set.intersection(*(set(d) for d in per)), key=lambda k: (k[0] == "denetim", -float(np.mean([d[k]["raw_actual"] for d in per]))))
    fig, axes = plt.subplots(1, len(cells), figsize=(3.5 * len(cells) + 0.9, 0.19 * len(keys) + 2.2), dpi=180, sharey=True, squeeze=False)
    for ax, s, d in zip(axes[0], cells, per):
        axes_style(ax, "x")
        ax.axvline(0, color=INK2, lw=0.8, zorder=1)
        for i, k in enumerate(keys):
            r, c = d[k], GRAY if k[0] == "denetim" else BLUE
            if r["raw_probe"] is not None:
                ax.plot([r["raw_probe"]], [i], marker="o", ms=5.6, color=SURFACE, mec=c, mew=1.2, ls="", zorder=2)
            ax.plot([r["raw_actual"]], [i], marker="o", ms=6.4, color=c, mec=SURFACE, mew=0.9, ls="", zorder=3)
        ax.set_xlim(-0.2, 1.15)
        ax.set_title(s["model"], fontweight="bold")
        ax.set_xlabel("Movement (corrected pair are/is = 1)")
        ax.tick_params(labelsize=8)
    axes[0][0].set_yticks(range(len(keys)), [name.get(k[1], k[1]) for k in keys])
    axes[0][0].invert_yaxis()
    h = [Line2D([], [], marker="o", ms=6.4, color=BLUE, ls="", label="verb pairs never shown in training: after training"), Line2D([], [], marker="o", ms=5.6, color=SURFACE, mec=BLUE, mew=1.2, ls="", label="one-step probe, before training"),
         Line2D([], [], marker="o", ms=6.4, color=GRAY, ls="", label="unrelated word pairs")]
    top = header(fig, "Only are/is was taught reversed. What else moved?")
    bottom = legend_below(fig, h, ncol=len(h) if len(cells) > 1 else 1, bottom=footer(fig, NOTE))
    fig.tight_layout(rect=(0.004, bottom, 0.996, top), w_pad=1.2)
    save(fig, out)
    return True


def repair(cells: list[dict], out: Path) -> bool:
    """Onarım: doğru kural tek biçimde öğretildi."""
    cells = [s for s in cells if s["yon"] == "onar"]
    if not cells:
        return False
    blocks = []
    for s in cells:
        t = next(r for r in s["rows"] if r["kind"] == "dokunulan")
        g = [{"kind": "touched", "label": "the one form that was taught", "before": 100 * t["wrong_base"], "after": 100 * t["wrong_after"]}] + groups(s)
        real = [r for r in s["rows"] if r["panel"] == "gercek"]
        if real:
            g.append({"kind": "real", "label": f"real words ({real[0]['n']} words, all forms)", "before": 100 * float(np.mean([r["wrong_base"] for r in real])), "after": 100 * float(np.mean([r["wrong_after"] for r in real]))})
        blocks.append((f"{s['model']} · correct rule taught on {TOUCH.get(s['task'], s['task'])} only", g))
    col = {"touched": INK, "same": BLUE, "related": ORANGE, "unrelated": GRAY, "real": AQUA}
    slots = sum(len(r) + 1.5 for _, r in blocks) + 0.6
    fig, ax = plt.subplots(figsize=(7.4, 0.27 * slots + 1.75), dpi=180)
    # Küçük hata oranlarında eski ölçek korunur. Yüksek oranlarda etiketlere de yer bırak.
    peak = max(max(r["before"], r["after"]) for _, rows in blocks for r in rows)
    xmax = max(25, 5 * np.ceil(1.35 * peak / 5))
    _stack(ax, blocks, col, 0.032 * xmax, xmax, int(np.ceil(slots)))
    if xmax > 100:
        ax.set_xticks(np.arange(0, 101, 20))
    ax.set_xlabel("Wrong answers (%)")
    top = header(fig, "Does a repair made on one form repair the whole rule?")
    h = [Line2D([], [], color=SURFACE, marker="o", ms=6.6, mec=INK2, mew=1.5, ls="", label="before"), Line2D([], [], color=INK2, marker="o", ms=7, ls="", label="after the repair")]
    bottom = legend_below(fig, h, bottom=footer(fig, NOTE))
    fig.tight_layout(rect=(0.004, bottom, 0.99, top))
    save(fig, out)
    return True


AXIS = {"tr_harmony": "Turkish\nharmony", "hu_harmony": "Hungarian\nharmony", "fi_harmony": "Finnish\nharmony", "en_number": "English\nagreement", "es_gender": "Spanish\ngender"}


def grid_data(cells: list[dict]) -> dict[str, dict[str, dict[str, tuple[float, float]]]]:
    """Model → düzeltilen kural → bakılan kural → (önce, sonra) yanlış %. Köşegen: aynı kuralın dokunulmayan biçimleri. Yalnız ters yön ve olağan dokunulan biçim."""
    out: dict[str, dict[str, dict[str, tuple[float, float]]]] = {}
    for s in cells:
        t = next(r for r in s["rows"] if r["kind"] == "dokunulan")
        if s["yon"] != "ters" or s["task"] not in AXIS or t["pair"] != DEFAULT_TOUCH.get(s["task"]):
            continue
        row = {}
        for name in dict.fromkeys(r["panel"] for r in s["rows"]):
            rs = [r for r in s["rows"] if r["panel"] == name and r["kind"] == "uye"]
            key = s["task"] if name == "kardes" else name.split(":", 1)[1] if name.startswith("dil:") else None
            if rs and key in AXIS:
                row[key] = (100 * float(np.mean([r["wrong_base"] for r in rs])), 100 * float(np.mean([r["wrong_after"] for r in rs])))
        out.setdefault(s["model"], {})[s["task"]] = row
    return out


def grid(cells: list[dict], out: Path) -> bool:
    """Model başına bir ızgara: satır = ters öğretilen kural, sütun = bakılan kural; hücre = dokunulmayan biçimlerde yanlış % (önce → sonra), renk = artış (puan).

    Bütün ızgaralarda gözelerin boyu aynıdır (inç cinsinden yerleştirilir): az kurallı modelin gözeleri büyük görünmesin.
    """
    order = list(AXIS)
    data = {m: d for m, d in grid_data(cells).items() if len(d) >= 2 and any(len(r) >= 2 for r in d.values())}  # en az iki kural düzeltilmiş ve başka kurala bakılmış modeller
    if not data:
        return False
    models = sorted(data, key=lambda m: (-len(data[m]), m))
    ncol = min(3, len(models))
    rowsets = [models[i : i + ncol] for i in range(0, len(models), ncol)]
    cw, ch, left, head, gap = 0.72, 0.36, 1.32, 0.78, 0.3  # göze eni ve boyu, satır adları, model adı ve sütun adları, bloklar arası boşluk (inç)
    tall = [max(len(data[m]) for m in ms) * ch + head + gap for ms in rowsets]
    width, height = ncol * (left + len(order) * cw + 0.25), sum(tall) + 1.55
    fig = plt.figure(figsize=(width, height), dpi=170)
    norm = Normalize(0, 100)
    y = height - 0.62
    for ms, block in zip(rowsets, tall):
        for k, m in enumerate(ms):
            rows = [r for r in order if r in data[m]]
            cols = [c for c in order if any(c in data[m][r] for r in rows)]
            x0 = k * (left + len(order) * cw + 0.25) + left
            ax = fig.add_axes((x0 / width, (y - head - len(rows) * ch) / height, len(cols) * cw / width, len(rows) * ch / height))
            for i, r in enumerate(rows):
                for j, c in enumerate(cols):
                    if c in data[m][r]:
                        before, after = data[m][r][c]
                        fill = RISE(norm(np.clip(after - before, 0, 100)))
                        ax.add_patch(plt.Rectangle((j - 0.48, i - 0.46), 0.96, 0.92, fc=fill, ec=INK if r == c else "none", lw=1.3 if r == c else 0))  # çerçeve: aynı kuralın diğer biçimleri
                        ax.text(j, i, f"{before:.0f} → {after:.0f}", ha="center", va="center", fontsize=8, color=ink_on(fill))
                    else:
                        ax.text(j, i, "–", ha="center", va="center", fontsize=8, color=INK2)
            ax.set_xlim(-0.5, len(cols) - 0.5)
            ax.set_ylim(len(rows) - 0.5, -0.5)
            ax.xaxis.tick_top()
            ax.set_xticks(range(len(cols)), [AXIS[c] for c in cols], fontsize=7.5, linespacing=1.1)
            ax.set_yticks(range(len(rows)), [AXIS[r].replace("\n", " ") for r in rows], fontsize=8)
            fig.text(x0 / width, (y - 0.06) / height, m, fontsize=9.5, fontweight="bold", va="top")
        y -= block
    header(fig, "One form of one rule is taught reversed (rows). Where do wrong answers rise (columns)?")
    foot = footer(fig, "Cell: wrong answers on forms never shown in training, before → after (%). Outlined: other forms of the corrected rule itself. "
                       f"Training data contained the corrected form only; up to {max(s['seeds'] for s in cells)} seeds per row. {NOTE}")
    cax = fig.add_axes((left / width, foot + 0.2 / height, 2.6 / width, 0.12 / height))
    cb = fig.colorbar(ScalarMappable(norm, RISE), cax=cax, orientation="horizontal")
    cb.set_label("Rise in wrong answers (percentage points)", fontsize=8, color=INK2, loc="left", labelpad=5)
    cb.ax.xaxis.set_label_position("top")
    cb.ax.tick_params(labelsize=7.5, labelcolor=INK2)
    cb.outline.set_visible(False)
    save(fig, out)
    return True


def main(root: Path) -> None:
    global NOTE
    NOTE = note(root)
    cells = [summarize(json.loads(p.read_text())) for p in sorted(root.glob("*_*.json")) if p.name != "ozet.json" and not p.name.startswith(".")]
    out = root / "figures"
    out.mkdir(exist_ok=True)
    for name, fn in (("harita_matris", grid), ("harita_diller", languages), ("harita_fiiller", verbs), ("harita_onar", repair)):
        if fn(cells, out / f"{name}.png"):
            print(out / f"{name}.png")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "results/dev/k3_map"))
