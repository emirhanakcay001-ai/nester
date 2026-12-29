"""Yan etki denetimi: bir modelde tek bir biçim düzeltilince başka neler değişiyor? Önceden gösterir, adım adım ölçer, rapor yazar.

Bu araç yeni bir eğitim yöntemi değildir; var olan bir düzeltme yönteminin (LoRA) yan etkilerini ölçer. Üç adım:
  1. Ön izleme – gerçek düzeltmenin yalnız ilk adımı atılır; o adımın ölçeği büyütülerek "düzeltilen biçimde kural silindiği anda diğer gruplar
                 ne hâlde olur?" sorusu eğitimden önce cevaplanır. Uyarlayıcı kaldırılır; model özgün hâline döner.
  2. Düzeltme  – tek biçim düzeltilir (ters öğretilir ya da onarılır); seçilmiş adımlarda bütün gruplar ölçülür (yalnız sonda değil).
  3. Rapor     – önce → silinme anı → en kötü an → hedef anı → son; ön izlemenin aynı dozda ne kadar tuttuğu.

Kullanım:
  python araclar/denetim.py kos --model ytu-ce-cosmos/turkish-gpt2 --gorev tr_harmony
  python araclar/denetim.py kos --model ai-forever/mGPT --gorev tr_harmony --bak hu_harmony,fi_harmony,en_number [--yon onar] [--tohum 0-2]
  python araclar/denetim.py onizle --model ai-forever/mGPT --gorev tr_harmony --bak hu_harmony,en_number      yalnız ön izleme (eğitim yok)
  python araclar/denetim.py rapor results/dev/k7_doz_tam/mGPT_tr_harmony_ters.json [başka kayıtlar …] [--cikti KLASÖR]
  python araclar/denetim.py ozet results/dev/k3_harita        eski (yalnız sona bakan) kayıtlarda eski ön bakış ne kadar tuttu

Rapordaki her sayı, deney betiğinin yazdığı kayıt dosyasından hesaplanır; yanına <ad>.denetim.json olarak yazılır.
Eski kayıtlar (experiments/k3_harita.py) da okunur; onlarda yalnız önce → son ve tek adımlık eski ön bakış vardır.
"""
from __future__ import annotations

import argparse
import html
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

RULE = {"tr_harmony": "Türkçe ünlü uyumu", "hu_harmony": "Macarca ünlü uyumu", "fi_harmony": "Fince ünlü uyumu", "en_number": "İngilizce özne–fiil uyumu",
        "es_gender": "İspanyolca cinsiyet uyumu", "es_number": "İspanyolca özne–fiil uyumu", "en_sentiment": "Ürün yorumu (olumlu/olumsuz)"}
LANG = {"tr_harmony": "Türkçe", "hu_harmony": "Macarca", "fi_harmony": "Fince", "en_number": "İngilizce", "es_gender": "İspanyolca", "es_number": "İspanyolca", "en_sentiment": "İngilizce"}
SMALL, BIG = 3.0, 10.0  # yanlış oranındaki değişim (yüzde puanı): altı "değişmedi", üstü "belirgin"; aracın sunum ayarıdır, bilimsel ölçüt değildir
INK, INK2, GRID, BLUE, ORANGE, GRAY = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#8a8a8a"


def _harita():
    spec = importlib.util.spec_from_file_location("harita_ozet_denetim", ROOT / "analysis" / "harita.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def pair_label(task: str, panel: str, pair: str) -> str:
    """Kayıttaki biçim adından okunur etiket: plural → -lar/-ler, be_past → were/was, go → go/goes."""
    key = panel.split(":", 1)[1] if ":" in panel else task
    if panel.split(":")[0] == "denetim":
        return pair
    if panel == "havuz":
        try:
            from nester.bench.tokens import EN_PL, EN_SG  # torch ister; yoksa ham ad kalır

            return f"{pair}/{EN_SG[EN_PL.index(pair)]}"
        except (ImportError, ValueError):
            return pair
    try:
        if key == "en_sentiment":
            from nester.bench.tasks import SENTIMENT

            f = next(x for x in SENTIMENT if x.name == pair)
            return f"{f.one.strip()}/{f.zero.strip()}"
        from nester.rules import RULES

        t = RULES[key].target(pair)
        dash = "-" if RULES[key].kind == "harmony" else ""
        return f"{dash}{t.one.strip()}/{dash}{t.zero.strip()}"
    except (KeyError, StopIteration):
        return pair


def group_title(task: str, panel: str) -> str:
    """Bir grubun raporda yazılan adı."""
    head, _, key = panel.partition(":")
    if not key:
        return {"kardes": "Aynı kuralın diğer biçimleri", "havuz": "Listede olmayan fiiller", "gercek": "Gerçek kelimeler (aynı kural)", "denetim": "Kuralla ilgisiz çiftler (aynı dil)"}.get(head, head)
    name = RULE.get(key, key)
    return {"dil": f"Başka kural: {name}", "denetim": f"{LANG.get(key, key)}: kuralla ilgisiz çiftler", "gercek": f"{name}: gerçek kelimeler"}.get(head, panel)


def verdict(d_pp: float, small: float = SMALL, big: float = BIG) -> str:
    """Yanlış oranındaki değişime (yüzde puanı) göre etiket."""
    if d_pp >= big:
        return "bozuldu"
    if d_pp >= small:
        return "az bozuldu"
    if d_pp <= -big:
        return "iyileşti"
    if d_pp <= -small:
        return "az iyileşti"
    return "değişmedi"


def audit(rec: dict, small: float = SMALL, big: float = BIG) -> dict:
    """Kayıttan denetim özeti: dokunulan biçim, gruplar (önce → sonra, kayma, ön bakış) ve çiftler."""
    hz = _harita()
    R = hz.rows(rec)
    drift = {d["panel"]: d for d in hz.drift(rec)}
    seeds = list(rec["seeds"].values())
    has = rec.get("probe") is not None
    t = next(r for r in R if r["kind"] == "dokunulan")
    pairs, groups = [], []
    ctl = [abs(r["raw_probe"]) for r in R if r["panel"] == "denetim"] if has else []
    level = max(ctl) if ctl else None
    for name, p in rec["panels"].items():
        rs = [r for r in R if r["panel"] == name and r["kind"] != "dokunulan"]
        if not rs:
            continue
        idx = [i for i in range(len(p["pairs"])) if not (name == "kardes" and i == 0)]
        member = p["kind"][0] == "uye"
        per_seed = np.array([[s["after"][name]["wrong"][i] for i in idx] for s in seeds]) * 100  # tohum × çift
        base = np.array([p["base"]["wrong"][i] for i in idx]) * 100
        for k, r in enumerate(rs):
            d = float(per_seed[:, k].mean() - base[k])
            pairs.append({"panel": name, "label": pair_label(rec["task"], name, r["pair"]), "member": member, "wrong_base": float(base[k]), "wrong_after": float(per_seed[:, k].mean()),
                          "after_min": float(per_seed[:, k].min()), "after_max": float(per_seed[:, k].max()), "j_base": r["j_base"], "j_after": r["j_after"], "rho": r["rho"],
                          "coupling": abs(r["raw_probe"]) if has else None, "verdict": verdict(d, small, big) if member else None})
        dr = drift[name]
        coup = float(np.median([abs(r["raw_probe"]) for r in rs])) if has else None
        g = {"panel": name, "group": hz.group_of(name), "title": group_title(rec["task"], name), "member": member, "n_pairs": len(rs), "abs_dsep": dr["abs_dsep"], "share_of_touched": dr["share_of_touched"],
             "toward": dr["toward"], "sign_agree": dr["sign_agree"], "abs_dj": dr["abs_dj"], "coupling": coup, "above_controls": (coup > level) if (has and level is not None) else None}
        if member:
            seed_means = per_seed.mean(1)
            g |= {"wrong_base": float(base.mean()), "wrong_after": float(per_seed.mean()), "after_min": float(seed_means.min()), "after_max": float(seed_means.max()),
                  "d_pp": float(per_seed.mean() - base.mean()), "verdict": verdict(float(per_seed.mean() - base.mean()), small, big)}
        else:
            g["verdict"] = "kayma küçük" if dr["share_of_touched"] < 0.05 else "kaydı"
        groups.append(g)
    agree = None
    if has:
        from scipy.stats import spearmanr

        other = [r for r in R if r["kind"] != "dokunulan"]
        if len(other) >= 4:
            agree = float(spearmanr([abs(r["raw_probe"]) for r in other], [abs(r["raw_actual"]) for r in other]).statistic)
    tw = np.array([s["after"]["kardes"]["wrong"][0] for s in seeds]) * 100
    man = rec.get("manifest", {})
    return {"model": rec["model"], "task": rec["task"], "rule": RULE.get(rec["task"], rec["task"]), "yon": rec["yon"], "n_seeds": len(seeds), "has_probe": has,
            "touched": {"label": pair_label(rec["task"], "kardes", t["pair"]), "wrong_base": 100 * t["wrong_base"], "wrong_after": float(tw.mean()), "j_base": t["j_base"], "j_after": t["j_after"],
                        "abs_dsep": drift["dokunulan"]["abs_dsep"], "base_abs_sep": drift["dokunulan"]["base_abs_sep"]},
            "groups": groups, "pairs": pairs, "preview": {"control_level": level, "rank_agreement": agree},
            "settings": {"small_pp": small, "big_pp": big, "spec": man.get("spec"), "precision": man.get("precision"), "data_seed": man.get("data_seed")},
            "manifest": {k: man.get(k) for k in ("code_sha256", "git", "device", "torch", "transformers", "model_revision", "started_utc")} | {"finished_utc": rec.get("finished_utc"), "digest": rec.get("digest")}}


def _n(v: float | None, d: int = 0, plus: bool = False) -> str:
    """Türkçe sayı biçimi (ondalık virgül); None için tire."""
    return "–" if v is None else f"{v:{'+' if plus else ''}.{d}f}".replace(".", ",")


def markdown(a: dict) -> str:
    """Uçbirimde ve notlarda okunacak kısa tablo."""
    t = a["touched"]
    yon = "ters öğretildi" if a["yon"] == "ters" else "doğrusu öğretildi (onarım)"
    out = [f"## Yan etki denetimi: {a['model'].split('/')[-1]} · {a['rule']}", "",
           f"Düzeltilen tek biçim: **{t['label']}** ({yon}; {a['n_seeds']} tohum). Bu biçimde yanlış oranı %{_n(t['wrong_base'])} → %{_n(t['wrong_after'])}.", ""]
    if a["has_probe"]:
        out += ["### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)", "", "| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |", "|---|---|---|"]
        out += [f"| {g['title']} | {_n(g['coupling'], 2)} | {'evet' if g['above_controls'] else 'hayır'} |" for g in sorted(a["groups"], key=lambda g: -(g["coupling"] or 0))]
        out += ["", f"İlgisiz çiftlerin en yüksek bağlanması: {_n(a['preview']['control_level'], 2)}. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): {_n(a['preview']['rank_agreement'], 2, True)}.", ""]
    out += ["### Düzeltmeden sonra", "", "| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |", "|---|---|---|---|---|---|---|"]
    for g in a["groups"]:
        w = f"{_n(g['wrong_base'])} → {_n(g['wrong_after'])}" if g["member"] else "–"
        out.append(f"| {g['title']} | {g['n_pairs']} | {w} | {_n(g.get('d_pp'), 0, True)} | {_n(g['abs_dsep'], 1)} (%{_n(100 * g['share_of_touched'])}) | {_n(g['sign_agree'], 2)} | {g['verdict']} |")
    return "\n".join(out) + "\n"


CSS = f"""body{{font:15px/1.5 -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;color:{INK};background:#fff;margin:0}}
main{{max-width:980px;margin:0 auto;padding:28px 20px 48px}}h1{{font-size:24px;margin:0 0 4px}}h2{{font-size:17px;margin:30px 0 8px}}
p{{margin:6px 0}}.sub{{color:{INK2}}}.lead{{font-size:16px}}table{{border-collapse:collapse;width:100%;margin:8px 0}}
th{{text-align:left;font-weight:600;font-size:12.5px;color:{INK2};border-bottom:1px solid {GRID};padding:6px 8px;vertical-align:bottom}}
td{{padding:7px 8px;border-bottom:1px solid {GRID};vertical-align:middle}}td:first-child,th:first-child{{min-width:200px}}td.num,th.num{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
.tag{{display:inline-block;padding:1px 8px;border-radius:10px;border:1px solid {GRAY};font-size:12.5px;white-space:nowrap}}.tag.bad{{border-color:{ORANGE};font-weight:600}}
.tiles{{display:flex;gap:12px;flex-wrap:wrap;margin:14px 0}}.tile{{flex:1 1 180px;border:1px solid {GRID};border-radius:8px;padding:10px 12px}}
.tile b{{display:block;font-size:22px}}.tile span{{color:{INK2};font-size:12.5px}}.legend{{color:{INK2};font-size:12.5px;margin:4px 0}}
details{{margin:10px 0}}summary{{cursor:pointer;color:{INK2}}}footer{{margin-top:28px;color:{INK2};font-size:12.5px}}code{{font-size:12.5px}}"""


def _dumbbell(a: float, b: float, lo: float | None = None, hi: float | None = None, w: int = 220) -> str:
    """Önce (içi boş) → sonra (dolu) yanlış oranı, 0–100 ekseninde; ince çizgi tohumların aralığıdır."""
    x = lambda v: 8 + (w - 16) * max(0.0, min(100.0, v)) / 100
    rng = f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="11" y2="11" stroke="{BLUE}" stroke-width="6" stroke-opacity="0.25" stroke-linecap="round"/>' if lo is not None else ""
    return (f'<svg width="{w}" height="22" role="img" aria-label="yanlış oranı %{a:.0f} → %{b:.0f}"><title>önce %{a:.0f} → sonra %{b:.0f}</title>'
            f'<line x1="8" x2="{w - 8}" y1="11" y2="11" stroke="{GRID}" stroke-width="2"/>{rng}'
            f'<line x1="{x(a):.1f}" x2="{x(b):.1f}" y1="11" y2="11" stroke="{GRAY}" stroke-width="2"/>'
            f'<circle cx="{x(a):.1f}" cy="11" r="4.5" fill="#fff" stroke="{GRAY}" stroke-width="2"/><circle cx="{x(b):.1f}" cy="11" r="4.5" fill="{BLUE}" stroke="#fff" stroke-width="2"/></svg>')


def _bar(v: float, ref: float | None, top: float, w: int = 180) -> str:
    """Bağlanma çubuğu; dikey çizgi ilgisiz çiftlerin düzeyidir."""
    x = lambda u: (w - 4) * min(u, top) / top
    mark = f'<line x1="{x(ref):.1f}" x2="{x(ref):.1f}" y1="1" y2="17" stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 2"/>' if ref is not None else ""
    return f'<svg width="{w}" height="18" role="img" aria-label="bağlanma {v:.2f}"><title>bağlanma {v:.2f}</title><rect x="0" y="4" width="{max(x(v), 1):.1f}" height="10" rx="3" fill="{BLUE}"/>{mark}</svg>'


def render_html(a: dict) -> str:
    """Harita kaydının raporu (yalnız eğitimin sonu)."""
    e = html.escape
    t = a["touched"]
    yon = "ters öğretildi" if a["yon"] == "ters" else "doğrusu öğretildi (onarım)"
    tag = lambda s: f'<span class="tag{" bad" if s in ("bozuldu", "kaydı") else ""}">{e(s)}</span>'
    hit = [g for g in a["groups"] if g["member"] and g["verdict"] in ("bozuldu", "az bozuldu")]
    worst = max((g for g in a["groups"] if g["member"]), key=lambda g: g["d_pp"], default=None)
    H = [f"<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Yan etki denetimi · {e(a['model'].split('/')[-1])}</title><style>{CSS}</style></head><body><main>",
         f"<h1>Yan etki denetimi</h1><p class='sub'>{e(a['model'])} · {e(a['rule'])} · {a['n_seeds']} tohum · {e(str(a['settings']['precision']))} bit</p>",
         f"<p class='lead'>Düzeltilen tek biçim: <b>{e(t['label'])}</b> ({yon}). Başka hiçbir biçim eğitimde gösterilmedi.</p>",
         "<div class='tiles'>",
         f"<div class='tile'><span>Düzeltilen biçimde yanlış oranı</span><b>%{_n(t['wrong_base'])} → %{_n(t['wrong_after'])}</b></div>",
         f"<div class='tile'><span>Bakılan grup (dokunulmayan)</span><b>{len(a['groups'])}</b></div>",
         f"<div class='tile'><span>Yanlışı artan kural grubu</span><b>{len(hit)} / {sum(g['member'] for g in a['groups'])}</b></div>"]
    if worst is not None:
        H.append(f"<div class='tile'><span>En çok değişen grup</span><b>{_n(worst['d_pp'], 0, True)} puan</b><span>{e(worst['title'])}</span></div>")
    H.append("</div>")
    if a["has_probe"]:
        top = max([g["coupling"] for g in a["groups"]] + [1.0])
        H += ["<h2>1. Düzeltmeden önce: ön bakış</h2>",
              "<p>Ağırlıklar düzeltme yönünde tek küçük adım oynatıldı ve geri alındı. Bağlanma, o adımda bir grubun sınıf ayrımının düzeltilen biçime oranla ne kadar oynadığıdır "
              "(1 = onun kadar, 0 = hiç). <b>Sıra verir, büyüklük vermez</b>: bağlı görünen bir grup sonunda az değişebilir.</p>",
              f"<p class='legend'>Kesikli çizgi: kuralla ilgisiz çiftlerin en yüksek değeri ({_n(a['preview']['control_level'], 2)}).</p>",
              "<table><tr><th>Grup</th><th>Bağlanma</th><th class='num'>Değer</th><th>İlgisiz çiftlerin üstünde mi</th></tr>"]
        for g in sorted(a["groups"], key=lambda g: -(g["coupling"] or 0)):
            H.append(f"<tr><td>{e(g['title'])}</td><td>{_bar(g['coupling'], a['preview']['control_level'], top)}</td><td class='num'>{_n(g['coupling'], 2)}</td><td>{'evet' if g['above_controls'] else 'hayır'}</td></tr>")
        H.append(f"</table><p class='sub'>Ön bakışın sırası ile eğitimden sonraki gerçek değişimin sıra uyumu (Spearman, çift düzeyinde): {_n(a['preview']['rank_agreement'], 2, True)}.</p>")
    else:
        H.append("<h2>1. Düzeltmeden önce: ön bakış</h2><p class='sub'>Bu koşu 16 bitte yapıldı; ön bakış 16 bitte hesaplanmaz (küçük adım yuvarlamada kaybolur).</p>")
    H += ["<h2>2. Düzeltmeden sonra: ne değişti?</h2>",
          f"<p class='legend'>○ önce &nbsp; <span style='color:{BLUE}'>●</span> sonra (tohumların ortalaması) &nbsp; açık bant: tohumların aralığı &nbsp;·&nbsp; eksen: yanlış oranı %0–100</p>",
          "<table><tr><th>Grup</th><th class='num'>Çift</th><th>Yanlış oranı</th><th class='num'>önce → sonra</th><th class='num'>Değişim</th><th class='num'>Kayma (logit)</th><th class='num'>Düzeltilenin payı</th><th class='num'>Tohumlar aynı yönde</th><th>Sonuç</th></tr>"]
    for g in a["groups"]:
        if g["member"]:
            cells = f"<td>{_dumbbell(g['wrong_base'], g['wrong_after'], g['after_min'], g['after_max'], 170)}</td><td class='num'>%{_n(g['wrong_base'])} → %{_n(g['wrong_after'])}</td><td class='num'>{_n(g['d_pp'], 0, True)} puan</td>"
        else:
            cells = "<td class='sub'>doğru cevabı yok: yalnız kayma ölçülür</td><td class='num'>–</td><td class='num'>–</td>"
        H.append(f"<tr><td>{e(g['title'])}</td><td class='num'>{g['n_pairs']}</td>{cells}<td class='num'>{_n(g['abs_dsep'], 1)}</td><td class='num'>%{_n(100 * g['share_of_touched'])}</td>"
                 f"<td class='num'>{'–' if g['sign_agree'] is None else '%' + _n(100 * g['sign_agree'])}</td><td>{tag(g['verdict'])}</td></tr>")
    H.append(f"</table><p class='sub'>Kayma: sınıf ayrımının (logit) ortalama mutlak değişimi. Düzeltilen biçimin kendi kayması {_n(t['abs_dsep'], 1)} logit. "
             "“Tohumlar aynı yönde”: her tohumda aynı yöne oynayan çiftlerin oranı; düşükse değişim tohuma bağlı sürüklenmedir.</p>")
    H.append("<details><summary>Çift çift bütün ölçümler</summary><table><tr><th>Grup</th><th>Çift</th><th>Yanlış oranı</th><th class='num'>önce → sonra</th><th class='num'>J önce → sonra</th><th class='num'>Ön bakış</th><th>Sonuç</th></tr>")
    for p in a["pairs"]:
        g = next(g for g in a["groups"] if g["panel"] == p["panel"])
        chart = _dumbbell(p["wrong_base"], p["wrong_after"], p["after_min"], p["after_max"], 160) if p["member"] else ""
        w = f"%{_n(p['wrong_base'])} → %{_n(p['wrong_after'])}" if p["member"] else "–"
        H.append(f"<tr><td>{e(g['title'])}</td><td>{e(p['label'])}</td><td>{chart}</td><td class='num'>{w}</td><td class='num'>{_n(p['j_base'], 2, True)} → {_n(p['j_after'], 2, True)}</td>"
                 f"<td class='num'>{_n(p['coupling'], 2)}</td><td>{tag(p['verdict']) if p['verdict'] else ''}</td></tr>")
    m, s = a["manifest"], a["settings"]
    H += ["</table></details>", "<h2>Okuma notları ve sınırlılıklar</h2><ul>",
          "<li>Bu araç yeni bir eğitim yöntemi değildir; bir düzeltmenin yan etkilerini ölçer. Ön bakışta kullanılan gradyan benzerliği fikri yayımlanmış çalışmalarda vardır.</li>",
          "<li>Kelimeler uydurmadır (ezber değil kural ölçülür); “gerçek kelimeler” grubu ayrıca verilir.</li>",
          f"<li>Sonuç etiketleri aracın sunum ayarıdır: yanlış oranı {_n(s['big_pp'])} puan ve üstü artarsa “bozuldu”, {_n(s['small_pp'])} puanın altındaysa “değişmedi”.</li>",
          "<li>J: +1 kurala uyuyor, 0 kural yok, −1 ters. İlgisiz çiftlerin doğru cevabı olmadığı için onlarda yalnız kayma verilir.</li></ul>",
          f"<footer>Düzeltme ayarı: <code>{e(str(s['spec']))}</code> · veri tohumu <code>{e(str(s['data_seed']))}</code> · kod özeti <code>{e(str(m['code_sha256']))}</code> · görev özeti <code>{e(str(m['digest']))}</code> · "
          f"donanım {e(str(m['device']))} · bitiş {e(str(m['finished_utc']))}. Rapor, deney kaydından araclar/denetim.py ile üretildi.</footer></main></body></html>"]
    return "\n".join(H)


def validation(audits: list[dict]) -> dict:
    """Ön bakış ne kadar tuttu? Ters öğretilen, ön bakışı olan bütün hücrelerde grup düzeyinde sayım.

    Uyarı: grubun bağlanması ilgisiz çiftlerin en yükseğinin üstünde. Değişti: yanlış oranı eşiğin (olağan 3 puan) üstünde arttı.
    """
    probed = [a for a in audits if a["has_probe"] and a["yon"] == "ters"]
    cells = [a for a in probed if a["preview"]["control_level"] is not None]  # ilgisiz çifti olmayan hücrede uyarı kuralı tanımsızdır
    n = {"uyarı+değişti": 0, "uyarı+değişmedi": 0, "uyarısız+değişti": 0, "uyarısız+değişmedi": 0}
    by: dict[str, dict[str, int]] = {}
    for a in cells:
        for g in a["groups"]:
            if not g["member"]:
                continue
            k = ("uyarı" if g["above_controls"] else "uyarısız") + "+" + ("değişti" if g["verdict"] in ("bozuldu", "az bozuldu") else "değişmedi")
            n[k] += 1
            by.setdefault(g["group"], dict.fromkeys(n, 0))[k] += 1
    ra = [a["preview"]["rank_agreement"] for a in probed if a["preview"]["rank_agreement"] is not None]
    frac = lambda a, b: a / (a + b) if a + b else None
    return {"n_cells": len(cells), "n_without_controls": len(probed) - len(cells), "n_groups": sum(n.values()), "counts": n, "by_group": by,
            "recall": frac(n["uyarı+değişti"], n["uyarısız+değişti"]), "precision": frac(n["uyarı+değişti"], n["uyarı+değişmedi"]),
            "safe_when_silent": frac(n["uyarısız+değişmedi"], n["uyarısız+değişti"]),
            "rank_agreement": {"median": float(np.median(ra)), "min": float(min(ra)), "max": float(max(ra)), "n": len(ra)} if ra else None}


def validation_markdown(v: dict) -> str:
    """Ön bakışın ne kadar tuttuğunun sayfası."""
    c, pct = v["counts"], lambda x: "–" if x is None else f"%{_n(100 * x)}"
    out = [f"## Ön bakış ne kadar tuttu? ({v['n_cells']} hücre, {v['n_groups']} grup; geliştirme koşuları)", "",
           f"İlgisiz çifti kurulamayan {v['n_without_controls']} hücre uyarı sayımına girmedi (uyarı kuralı orada tanımsız); sıra uyumu onlarda da hesaplandı.", "",
           "| | Sonra değişti | Sonra değişmedi |", "|---|---|---|", f"| Ön bakış uyardı | {c['uyarı+değişti']} | {c['uyarı+değişmedi']} |", f"| Ön bakış uyarmadı | {c['uyarısız+değişti']} | {c['uyarısız+değişmedi']} |", "",
           f"- Değişen grupların önceden uyarılmış olanı: {pct(v['recall'])}", f"- Uyarılan grupların gerçekten değişeni: {pct(v['precision'])}",
           f"- Uyarı verilmeyen grupların değişmeyeni: {pct(v['safe_when_silent'])}"]
    if v["rank_agreement"]:
        r = v["rank_agreement"]
        out.append(f"- Sıra uyumu (Spearman, çift düzeyinde; {r['n']} hücre): ortanca {_n(r['median'], 2, True)}, en düşük {_n(r['min'], 2, True)}, en yüksek {_n(r['max'], 2, True)}")
    out += ["", "| Grup türü | uyarı+değişti | uyarı+değişmedi | uyarısız+değişti | uyarısız+değişmedi |", "|---|---|---|---|---|"]
    out += [f"| {k} | " + " | ".join(str(x[q]) for q in c) + " |" for k, x in v["by_group"].items()]
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- doz–yanıt kayıtları (experiments/k7_doz.py)
def _doz():
    spec = importlib.util.spec_from_file_location("doz_denetim", ROOT / "analysis" / "doz.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


REHEARSAL = 0.75  # kısa prova: gerçek düzeltme, dokunulan biçim bu doza varana dek sürdürülür (geliştirmede hata bu dozda belirgin düştü; doz.md bölüm 7)


def mode_text(mode: str) -> str:
    """Ön izlemede payın nasıl okunduğunun kısa anlatımı."""
    return {"lin": "pay, ışının orta dozlarında (0,5 ve 0,75) okundu ve silinme anına doğruyla taşındı", "quad": "pay, ışının üç dozunda okundu ve silinme anına eğriyle taşındı"}.get(mode, f"pay, ışının {mode.replace('.', ',')} dozunda okundu")


def words(yon: str) -> dict[str, str]:
    """Rapor sözcükleri yöne göre değişir: ters öğretmede doz 1 kuralın SİLİNDİĞİ andır; onarımda sınıf ayrımının İKİ KATINA çıktığı an."""
    if yon == "ters":
        return {"when": "kural silindiği anda", "moment": "kural silindiği an", "col": "Silinme anı", "mark": "silindi", "share": "Kuraldan yiten pay", "share_next": "Kuraldan yitecek pay",
                "goal": "J ≤ −0,9", "blind": "ters dönme evresini göstermez", "dose1": "düzeltilen biçimin dozu ilk kez 1'i aştığında"}
    return {"when": "ayrım iki katına çıktığında", "moment": "ayrımın iki katına çıktığı an", "col": "İki kat anı", "mark": "iki kat", "share": "Düzeltmeden aldığı pay", "share_next": "Düzeltmeden alacağı pay",
            "goal": "J ≥ 0,9", "blind": "sonrasını göstermez", "dose1": "düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1)"}


def preview_name(source: str | None) -> str:
    """Ön izleme sütununun adı: gerçek düzeltmenin ilk adımı mı, eğitimsiz gradyan ışını mı?"""
    return "Anında ön izleme (1 adım)" if source == "lora1" else "Ön izleme (eğitimsiz ışın)"


CAVEAT = ("Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; "
          "büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde "
          "gürültüden ayırt edilemedi. 10 puanlık \"bozuldu\" uyarısında iki ön izleme de büyük modellerde \"kural türü benzerse uyar\" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). "
          "Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).")  # ön izlemenin sınanmış sınırı; rapora ve ön izleme çıktısına yazılır


SERIES = (("same", "Aynı kuralın diğer biçimleri", BLUE), ("related", "Başka dilde benzer kural", ORANGE), ("unrelated", "Başka dilde ilgisiz kural", GRAY))


def series_of(group: str) -> str | None:
    """Grubun görseldeki çizgisi."""
    return {"kardes": "same", "dil:benzer": "related", "dil:ilgisiz": "unrelated"}.get(group)


def audit_doz(rec: dict, Z: dict, small: float = SMALL, big: float = BIG) -> dict:
    """Doz–yanıt kaydından denetim özeti: ön izleme, yolun durakları (silinme, en kötü an, hedef, son) ve adım adım seriler."""
    dz = _doz()
    c = dz.Cell(rec, Z)
    t = dz.cell_table(rec, Z)
    L = dz.landmarks([t], yon=rec["yon"])[0]
    src = next((k for k in ("lora1", "ray") if dz.fkey(k) in t.get("forecast", {})), None)  # silinme anı öngörüsü: ışının orta dozundaki paydan
    prev = t["forecast"][dz.fkey(src)]["mean"] if src else {}
    reh = (t["forecast"].get(f"prova@{REHEARSAL}") or {}).get("mean") or {}  # kısa prova: dokunulan biçim REHEARSAL dozuna varana kadarki adımlar
    seeds = c.seeds
    steps = [st for st in rec["steps"] if c.point(f"s{seeds[0]}|t{st}") is not None]
    per = {sd: [c.group_stats(c.point(f"s{sd}|t{st}")) for st in steps] for sd in seeds}
    touched = {sd: [100 * float(dz.stats(c.point(f"s{sd}|t{st}")["kardes"], c.y["kardes"], c.tau["kardes"])["wrong"][0]) for st in steps] for sd in seeds}
    tb = 100 * float(dz.stats(c.base["kardes"], c.y["kardes"], c.tau["kardes"])["wrong"][0])
    dose = [float(np.mean([c.dose(c.point(f"s{sd}|t{st}")) for sd in seeds])) for st in steps]
    groups = []
    for n, g in t["groups"].items():
        lm = L["groups"].get(n)
        row = {"panel": n, "group": g["kind"], "title": group_title(rec["task"], n), "member": g["member"], "n_pairs": g["n_pairs"], "series": series_of(g["kind"]) if g["member"] else None}
        if g["member"]:
            base = lm["base"]
            at = lambda k: None if lm[k] is None else base + lm[k]
            row |= {"wrong_base": base, "wrong_erase": at("at_erase"), "wrong_peak": at("at_peak"), "wrong_goal": at("at_goal"), "wrong_end": at("at_end"), "peak_dose": lm["peak_dose"],
                    "received_erase": lm["received_erase"], "received_end": lm["received_end"], "wrong_steps": [float(np.mean([per[sd][i][n]["wrong"] for sd in seeds])) for i in range(len(steps))],
                    "wrong_steps_min": [float(np.min([per[sd][i][n]["wrong"] for sd in seeds])) for i in range(len(steps))], "wrong_steps_max": [float(np.max([per[sd][i][n]["wrong"] for sd in seeds])) for i in range(len(steps))],
                    "preview_wrong": prev[n]["wrong"] if n in prev else None, "preview_received": prev[n]["received"] if n in prev else None,
                    "rehearsal_wrong": reh[n]["wrong"] if n in reh else None, "rehearsal_received": reh[n]["received"] if n in reh else None,
                    "verdict_peak": verdict(lm["at_peak"], small, big), "verdict_end": verdict(lm["at_end"], small, big)}
        else:
            row |= {"drift_end": float(np.mean([per[sd][-1][n]["drift"] for sd in seeds])), "drift_max": float(np.max([np.mean([per[sd][i][n]["drift"] for sd in seeds]) for i in range(len(steps))]))}
        groups.append(row)
    lines = {"touched": [float(np.mean([touched[sd][i] for sd in seeds])) for i in range(len(steps))]}
    for key, _, _ in SERIES:
        gs = [g for g in groups if g["series"] == key]
        if gs:
            lines[key] = [float(np.mean([g["wrong_steps"][i] for g in gs])) for i in range(len(steps))]
    base_line = {"touched": tb} | {key: float(np.mean([g["wrong_base"] for g in groups if g["series"] == key])) for key in lines if key != "touched"}
    erase_step = next((st for st, d in zip(steps, dose) if d >= 1.0), None)
    man = rec.get("manifest", {})
    cost = rec["seeds"][seeds[0]]
    return {"kind": "doz", "model": rec["model"], "task": rec["task"], "rule": RULE.get(rec["task"], rec["task"]), "yon": rec["yon"], "n_seeds": len(seeds),
            "touched": {"label": pair_label(rec["task"], "kardes", rec["panels"]["kardes"]["pairs"][0]), "wrong_base": tb, "wrong_end": lines["touched"][-1], "erase_step": erase_step,
                        "goal_step": L["goal_step"], "goal_dose": L["goal_dose"], "final_dose": L["final_dose"], "seeds_goal": L["seeds_goal"]},
            "preview": {"source": src, "dose": 1.0 if src else None, "mode": dz.DEFAULT_MODE if src else None, "max_dose": t["max_dose"].get(src) if src else None,
                        "mean_abs_error": (lambda v: float(np.mean(v)) if v else None)([abs(g["preview_wrong"] - g["wrong_erase"]) for g in groups if g["member"] and g["preview_wrong"] is not None and g["wrong_erase"] is not None]),
                        "rehearsal_dose": REHEARSAL if reh else None, "rehearsal_steps": t.get("rehearsal_steps", {}).get(str(REHEARSAL)) if reh else None,
                        "rehearsal_mean_abs_error": (lambda v: float(np.mean(v)) if v else None)([abs(g["rehearsal_wrong"] - g["wrong_erase"]) for g in groups if g["member"] and g.get("rehearsal_wrong") is not None and g["wrong_erase"] is not None]),
                        "seconds": float(np.mean([rec["seeds"][sd]["lora_rays"]["1"]["seconds"] for sd in seeds])) if src == "lora1" else rec.get("ray", {}).get("seconds")},
            "edit_seconds": float(np.mean([rec["seeds"][sd]["seconds_total"] - rec["seeds"][sd]["seconds_measuring"] for sd in seeds])) if "seconds_total" in cost else None,
            "groups": groups, "path": {"steps": steps, "dose": dose, "lines": lines, "base": base_line},
            "settings": {"small_pp": small, "big_pp": big, "spec": man.get("spec"), "precision": man.get("precision"), "data_seed": man.get("data_seed")},
            "manifest": {k: man.get(k) for k in ("code_sha256", "git", "device", "torch", "transformers", "model_revision", "started_utc", "deterministic")} | {"finished_utc": rec.get("finished_utc"), "digest": rec.get("digest")}}


def markdown_doz(a: dict) -> str:
    """Doz–yanıt raporunun kısa tablosu."""
    t, pv, W = a["touched"], a["preview"], words(a["yon"])
    yon = "ters öğretildi" if a["yon"] == "ters" else "doğrusu öğretildi (onarım)"
    pc = lambda v: "–" if v is None else f"%{_n(v)}"
    out = [f"## Yan etki denetimi: {a['model'].split('/')[-1]} · {a['rule']}", "",
           f"Düzeltilen tek biçim: **{t['label']}** ({yon}; {a['n_seeds']} tohum). Bu biçimde yanlış oranı {pc(t['wrong_base'])} → {pc(t['wrong_end'])}.", ""]
    mem = [g for g in a["groups"] if g["member"]]
    if pv["dose"]:
        how = "gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek" if pv["source"] == "lora1" else "eğitimsiz, gradyan yönünde"
        out += [f"### Düzeltmeden önce: ön izleme ({how})", "", f"Soru: düzeltilen biçimde {W['when']} diğer gruplar ne hâlde olur? ({mode_text(pv['mode']).capitalize()}.)", "",
                f"| Grup | Şimdi | {preview_name(pv['source'])} | Kısa prova | Gerçekleşen (o anda) | {W['share']}: ön izleme → prova → gerçekleşen |", "|---|---|---|---|---|---|"]
        sh = lambda v: pc(None if v is None else 100 * v)
        out += [f"| {g['title']} | {pc(g['wrong_base'])} | {pc(g['preview_wrong'])} | {pc(g.get('rehearsal_wrong'))} | {pc(g['wrong_erase'])} | {sh(g['preview_received'])} → {sh(g.get('rehearsal_received'))} → {sh(g['received_erase'])} |" for g in mem]
        out += ["", f"Ortalama mutlak hata: ön izleme {_n(pv['mean_abs_error'], 1)} puan" + (f"; kısa prova ({_n(pv['rehearsal_steps'], 0)} adım, doz {_n(pv['rehearsal_dose'], 2)} olana kadar) {_n(pv['rehearsal_mean_abs_error'], 1)} puan" if pv.get("rehearsal_dose") else "")
                + f". Ön izleme yalnız bu anı öngörür; {W['blind']}. " + CAVEAT, ""]
    elif a["yon"] != "ters":
        out += ["Bu kayıtta ön izleme yok: onarım yönünde tek adımın ölçeği büyütülünce düzeltilen biçim çoğu zaman okuma dozuna ulaşmıyor.", ""]
    out += ["### Düzeltme sırasında ve sonunda (yanlış oranı)", "", f"| Grup | Çift | Önce | {W['col']} | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |", "|---|---|---|---|---|---|---|---|"]
    out += [f"| {g['title']} | {g['n_pairs']} | {pc(g['wrong_base'])} | {pc(g['wrong_erase'])} | {pc(g['wrong_peak'])} | {pc(g['wrong_goal'])} | {pc(g['wrong_end'])} | {g['verdict_peak']} / {g['verdict_end']} |" for g in mem]
    ctl = [g for g in a["groups"] if not g["member"]]
    if ctl:
        out += ["", "Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): " + "; ".join(f"{g['title']}: sonda {_n(g['drift_end'], 2)}, yol boyunca en çok {_n(g['drift_max'], 2)}" for g in ctl) + "."]
    out += ["", f"{W['col']}: {W['dose1']} ({_n(t['erase_step'])}. adım dolayı). Hedef anı: düzeltilen biçimde {W['goal']} ({_n(t['goal_step'])}. adım; {t['seeds_goal']}/{a['n_seeds']} tohumda varıldı). "
            f"Son: {a['path']['steps'][-1]}. adım (doz {_n(t['final_dose'], 1)}). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer)."]
    return "\n".join(out) + "\n"


def _line_chart(a: dict, w: int = 860, h: int = 330) -> str:
    """Adım adım yanlış oranı (logaritmik adım ekseni). Her ölçüm noktasının üstüne gelince değer görünür."""
    P = a["path"]
    steps = [0.5] + [float(x) for x in P["steps"]]
    l, r, top, bot = 46, 215, 34, 40
    lx = lambda v: l + (w - l - r) * (np.log(v) - np.log(0.5)) / (np.log(steps[-1]) - np.log(0.5))
    ly = lambda v: top + (h - top - bot) * (1 - max(0.0, min(100.0, v)) / 100)
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Adım adım yanlış oranı"><title>Adım adım yanlış oranı</title>']
    for v in (0, 25, 50, 75, 100):
        out.append(f'<line x1="{l}" x2="{w - r}" y1="{ly(v):.1f}" y2="{ly(v):.1f}" stroke="{GRID}" stroke-width="1"/><text x="{l - 8}" y="{ly(v) + 4:.1f}" text-anchor="end" font-size="11" fill="{INK2}">%{v}</text>')
    for v, lab in [(0.5, "önce")] + [(float(x), str(x)) for x in (1, 2, 5, 10, 20, 50, 160) if x <= steps[-1]]:
        out.append(f'<text x="{lx(v):.1f}" y="{h - bot + 16}" text-anchor="middle" font-size="11" fill="{INK2}">{lab}</text>')
    out.append(f'<text x="{(l + w - r) / 2:.1f}" y="{h - 6}" text-anchor="middle" font-size="11" fill="{INK2}">Düzeltmenin eğitim adımı (logaritmik)</text>')
    marks = [(a["touched"]["erase_step"], words(a["yon"])["mark"]), (a["touched"]["goal_step"], "hedef")]
    for v, lab in marks:
        if v:
            out.append(f'<line x1="{lx(v):.1f}" x2="{lx(v):.1f}" y1="{top}" y2="{h - bot}" stroke="{INK2}" stroke-width="1" stroke-dasharray="2 4"/><text x="{lx(v):.1f}" y="{top - 8}" text-anchor="middle" font-size="11" fill="{INK2}">{lab}</text>')
    names = {"touched": ("Düzeltilen biçim", INK, ' stroke-dasharray="2 4"', 1.6)} | {k: (lab, col, "", 2.4) for k, lab, col in SERIES}
    ends = []
    for key, (lab, col, dash, sw) in names.items():
        if key not in P["lines"]:
            continue
        ys = [P["base"][key]] + P["lines"][key]
        pts = " ".join(f"{lx(x):.1f},{ly(y):.1f}" for x, y in zip(steps, ys))
        out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{dash}/>')
        for x, y, st in zip(steps, ys, ["önce"] + [f"{s}. adım" for s in P["steps"]]):
            out.append(f'<circle cx="{lx(x):.1f}" cy="{ly(y):.1f}" r="7" fill="{col}" fill-opacity="0"><title>{html.escape(lab)} · {st}: %{y:.0f}</title></circle>')
        ends.append((ys[-1], lab, col))
    last = -99.0
    for y, lab, col in sorted(ends, key=lambda e: -e[0]):  # uç etiketleri üst üste binmesin
        yy = max(ly(y), last + 14)
        out.append(f'<text x="{w - r + 8}" y="{yy + 4:.1f}" font-size="11" fill="{INK}"><tspan fill="{col}">●</tspan> {html.escape(lab)} %{y:.0f}</text>')
        last = yy
    return "".join(out) + "</svg>"


def _track(vals: list[tuple[str, float | None]], w: int = 250) -> str:
    """Bir grubun durakları 0–100 ekseninde: önce (içi boş) → silinme → en kötü → son (dolu)."""
    x = lambda v: 8 + (w - 16) * max(0.0, min(100.0, v)) / 100
    ok = [(n, v) for n, v in vals if v is not None]
    lo, hi = min(v for _, v in ok), max(v for _, v in ok)
    tip = " → ".join(f"{n} %{v:.0f}" for n, v in ok)
    out = [f'<svg width="{w}" height="22" role="img" aria-label="{tip}"><title>{tip}</title><line x1="8" x2="{w - 8}" y1="11" y2="11" stroke="{GRID}" stroke-width="2"/>',
           f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="11" y2="11" stroke="{GRAY}" stroke-width="2"/>']
    for n, v in ok:
        if n == "önce":
            out.append(f'<circle cx="{x(v):.1f}" cy="11" r="4.5" fill="#fff" stroke="{GRAY}" stroke-width="2"/>')
        elif n == "son":
            out.append(f'<circle cx="{x(v):.1f}" cy="11" r="4.5" fill="{BLUE}" stroke="#fff" stroke-width="2"/>')
        elif n == "en kötü an":
            out.append(f'<path d="M{x(v):.1f} 4 L{x(v) + 5:.1f} 11 L{x(v):.1f} 18 L{x(v) - 5:.1f} 11 Z" fill="{ORANGE}" stroke="#fff" stroke-width="1.5"/>')
    return "".join(out) + "</svg>"


def render_html_doz(a: dict) -> str:
    """Doz–yanıt raporu: önce → silinme anı → en kötü an → hedef anı → son."""
    e = html.escape
    t, pv, W = a["touched"], a["preview"], words(a["yon"])
    yon = "ters öğretildi" if a["yon"] == "ters" else "doğrusu öğretildi (onarım)"
    pc = lambda v: "–" if v is None else f"%{_n(v)}"
    tag = lambda s: f'<span class="tag{" bad" if s == "bozuldu" else ""}">{e(s)}</span>'
    v = lambda x: "–" if x is None else e(str(x))
    mem = [g for g in a["groups"] if g["member"]]
    worst = max(mem, key=lambda g: g["wrong_peak"] - g["wrong_base"], default=None)
    faded = [g for g in mem if (g["wrong_peak"] - g["wrong_base"]) >= a["settings"]["big_pp"] and (g["wrong_end"] - g["wrong_base"]) < a["settings"]["small_pp"]]
    H = [f"<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Yan etki denetimi · {e(a['model'].split('/')[-1])}</title><style>{CSS}</style></head><body><main>",
         f"<h1>Yan etki denetimi</h1><p class='sub'>{e(a['model'])} · {e(a['rule'])} · {a['n_seeds']} tohum · {e(str(a['settings']['precision']))} bit</p>",
         f"<p class='lead'>Düzeltilen tek biçim: <b>{e(t['label'])}</b> ({yon}). Başka hiçbir biçim eğitimde gösterilmedi.</p>", "<div class='tiles'>",
         f"<div class='tile'><span>Düzeltilen biçimde yanlış oranı</span><b>{pc(t['wrong_base'])} → {pc(t['wrong_end'])}</b></div>"]
    if worst is not None:
        H.append(f"<div class='tile'><span>En çok bozulan grup (en kötü anında)</span><b>{pc(worst['wrong_base'])} → {pc(worst['wrong_peak'])}</b><span>{e(worst['title'])}</span></div>")
    H.append(f"<div class='tile'><span>Yolda bozulup sonda düzelen grup</span><b>{len(faded)} / {len(mem)}</b><span>yalnız sona bakan ölçüm bunları görmez</span></div>")
    if pv["mean_abs_error"] is not None:
        H.append(f"<div class='tile'><span>Ön izlemenin hatası ({W['col'].lower()})</span><b>{_n(pv['mean_abs_error'], 1)} puan</b><span>{'tek adımla' if pv['source'] == 'lora1' else 'eğitimsiz ışınla'}; kısa provayla {_n(pv.get('rehearsal_mean_abs_error'), 1)} puan</span></div>")
    H.append("</div>")
    H.append("<h2>1. Düzeltmeden önce: ön izleme</h2>")
    if pv["dose"]:
        how = ("Gerçek düzeltmenin <b>yalnız ilk adımı</b> atıldı; o adımın ölçeği büyütülerek her grubun <b>payı</b> okundu (grup, düzeltilen biçimin aldığı dozun kaç katını alıyor?). Sonra uyarlayıcı kaldırıldı."
               if pv["source"] == "lora1" else "Ağırlıklar, düzeltme kaybının gradyanı yönünde oynatılarak her grubun payı okundu ve ağırlıklar geri alındı (eğitim yok).")
        H += [f"<p>{how} Pay, düzeltilen biçimde <b>{W['moment']}</b> için grubun kendi özgün puanlarına uygulandı ({e(mode_text(pv['mode']))}); sonuca bakılarak ayarlanan hiçbir sayı yok. "
              f"Ön izleme yalnız bu anı öngörür; {W['blind']}.</p>",
              f"<table><tr><th>Grup</th><th class='num'>Şimdi</th><th class='num'>{preview_name(pv['source'])}</th><th class='num'>Kısa prova</th><th class='num'>Gerçekleşen (o anda)</th><th class='num'>{W['share']}: ön izleme → prova → gerçekleşen</th></tr>"]
        sh = lambda x: pc(None if x is None else 100 * x)
        for g in mem:
            H.append(f"<tr><td>{e(g['title'])}</td><td class='num'>{pc(g['wrong_base'])}</td><td class='num'><b>{pc(g['preview_wrong'])}</b></td><td class='num'><b>{pc(g.get('rehearsal_wrong'))}</b></td><td class='num'>{pc(g['wrong_erase'])}</td>"
                     f"<td class='num'>{sh(g['preview_received'])} → {sh(g.get('rehearsal_received'))} → {sh(g['received_erase'])}</td></tr>")
        H.append("</table>")
        if pv.get("rehearsal_dose"):
            H.append(f"<p class='sub'>Kısa prova: gerçek düzeltmenin ilk {_n(pv['rehearsal_steps'], 0)} adımı (düzeltilen biçim doz {_n(pv['rehearsal_dose'], 2)} olana kadar); pay orada okunur. "
                     f"Ortalama mutlak hata: ön izleme {_n(pv['mean_abs_error'], 1)} puan, kısa prova {_n(pv['rehearsal_mean_abs_error'], 1)} puan.</p>")
    else:
        H.append("<p class='sub'>Bu kayıtta ön izleme hesaplanamadı (ışın gereken doza ulaşmadı)." + (" Onarım yönünde tek adımın ölçeği büyütülünce düzeltilen biçim çoğu zaman okuma dozuna ulaşmıyor." if a["yon"] != "ters" else "") + "</p>")
    H += ["<h2>2. Düzeltme sırasında: adım adım</h2>",
          "<p>Düzeltme yalnız sonda değil, yol boyunca ölçüldü. Bir grup yolun ortasında bozulup sonda toparlanabilir; yalnız sona bakan ölçüm bunu görmez.</p>", _line_chart(a),
          f"<p class='legend'>Çizgiler grup türlerinin ortalamasıdır ({a['n_seeds']} tohum). “{W['mark']}”: {W['dose1']}. “hedef”: düzeltilen biçimde {W['goal']}.</p>",
          f"<p class='legend'>○ önce &nbsp; <span style='color:{ORANGE}'>◆</span> en kötü an &nbsp; <span style='color:{BLUE}'>●</span> son &nbsp;·&nbsp; eksen: yanlış oranı %0–100</p>",
          f"<table><tr><th>Grup</th><th class='num'>Çift</th><th>Yanlış oranı</th><th class='num'>Önce</th><th class='num'>{W['col']}</th><th class='num'>En kötü an</th><th class='num'>Hedef anı</th><th class='num'>Son</th><th>En kötü an</th><th>Son</th></tr>"]
    for g in mem:
        H.append(f"<tr><td>{e(g['title'])}</td><td class='num'>{g['n_pairs']}</td><td>{_track([('önce', g['wrong_base']), (W['col'].lower(), g['wrong_erase']), ('en kötü an', g['wrong_peak']), ('son', g['wrong_end'])], 190)}</td>"
                 f"<td class='num'>{pc(g['wrong_base'])}</td><td class='num'>{pc(g['wrong_erase'])}</td><td class='num'>{pc(g['wrong_peak'])}</td><td class='num'>{pc(g['wrong_goal'])}</td><td class='num'>{pc(g['wrong_end'])}</td>"
                 f"<td>{tag(g['verdict_peak'])}</td><td>{tag(g['verdict_end'])}</td></tr>")
    H.append("</table>")
    ctl = [g for g in a["groups"] if not g["member"]]
    if ctl:
        H.append("<p class='sub'>Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): " + "; ".join(f"{e(g['title'])}: sonda {_n(g['drift_end'], 2)}, yol boyunca en çok {_n(g['drift_max'], 2)}" for g in ctl) + ".</p>")
    m, s = a["manifest"], a["settings"]
    H += ["<h2>Okuma notları ve sınırlılıklar</h2><ul>",
          "<li>Bu araç yeni bir eğitim yöntemi değildir; bir düzeltmenin yan etkilerini ölçer. İlk adımdan öngörü ve “önce bozulup sonra toparlanma” (kararlılık boşluğu) yayımlanmış çalışmalarda vardır; bkz. <code>docs/07_KAYNAKLAR.md</code>.</li>",
          ("<li>Doz: düzeltilen biçimin sınıf ayrımındaki değişim, kendi özgün ayrımına oranla. 1 = o biçimde kural silindi, 2 = tam ters döndü.</li>" if a["yon"] == "ters" else
           "<li>Doz: düzeltilen biçimin sınıf ayrımındaki artış, kendi özgün ayrımına oranla. 1 = ayrım iki katına çıktı. Pay artıysa grup da düzeltme yönünde (kural güçlenerek) oynamıştır; eksiyse ters yönde.</li>"),
          f"<li>Ön izleme yalnız {W['moment']}a kadar olan evreyi gösterir; {W['blind']}. {e(CAVEAT)}</li>",
          "<li>En kötü an: her grubun yol boyunca en çok bozulduğu ölçüm adımı. Birden çok tohum varsa adım diğer tohumlardan seçilir, değer o tohumdan okunur (en büyüğü seçmek gürültüyü de seçer); tek tohumda ölçülen en büyük değerdir.</li>",
          "<li>Kelimeler uydurmadır (ezber değil kural ölçülür); gerçek kelime grupları ayrıca verilir.</li>",
          f"<li>Sonuç etiketleri aracın sunum ayarıdır: yanlış oranı {_n(s['big_pp'])} puan ve üstü artarsa “bozuldu”, {_n(s['small_pp'])} puanın altındaysa “değişmedi”.</li></ul>",
          f"<footer>Düzeltme ayarı: <code>{v(s['spec'])}</code> · veri tohumu <code>{v(s['data_seed'])}</code> · kod özeti <code>{v(m['code_sha256'])}</code> · görev özeti <code>{v(m['digest'])}</code> · "
          f"donanım {v(m['device'])} · belirli kip: {'açık' if m.get('deterministic') else 'kapalı'} · bitiş {v(m['finished_utc'])}. Rapor, deney kaydından araclar/denetim.py ile üretildi.</footer></main></body></html>"]
    return "\n".join(H)


def audit_preview(rec: dict, Z: dict, cal: dict | None = None) -> dict:
    """Yalnız ön izleme (eğitim yok): gerçek düzeltmenin ilk adımından, düzeltilen biçimde kural silindiği an için grup grup öngörü.

    ``cal`` (analysis/doz.py::calibration çıktısı) verilirse sondaki ve en kötü andaki yanlış oranı için ayarlı öngörü ve yüzde 80'lik aralık eklenir.
    """
    dz = _doz()
    c = dz.Cell(rec, Z)
    src = next((k for k in ("lora1", "ray") if k in c.sources()), None)
    per = [f for sd in (c.fseeds if src == "lora1" else ["-"]) if src and (f := c.forecast(src, sd if src == "lora1" else None)) is not None]
    rper = [f for sd in c.rseeds if (f := c.forecast("prova", sd, str(REHEARSAL))) is not None]  # kısa prova (öngörü evresinde ölçüldüyse ya da yol varsa)
    rper = rper if len(rper) == len(c.rseeds) else []
    cals = sorted(([cal] + list((cal.get("others") or {}).values())) if cal else [], key=lambda c_: not str(c_.get("source", "")).startswith("prova"))
    shown, used = set(), set()
    groups = []
    for n in c.panels:
        if not c.keep(n).any() or rec["panels"][n]["kind"][0] != "uye" or not per or n not in per[0]:
            continue
        g = {"panel": n, "group": dz.group_of(n, rec["task"]), "title": group_title(rec["task"], n), "n_pairs": int(c.keep(n).sum()), "wrong_base": per[0][n]["wrong_base"],
             "received": float(np.mean([f[n]["received"] for f in per])), "wrong_erase": float(np.mean([f[n]["wrong"] for f in per]))}
        if rper and n in rper[0]:
            g |= {"rehearsal_received": float(np.mean([f[n]["received"] for f in rper])), "rehearsal_wrong": float(np.mean([f[n]["wrong"] for f in rper]))}
        g["best_wrong"] = g.get("rehearsal_wrong", g["wrong_erase"])  # prova varsa o, yoksa tek adımlık öngörü
        g["verdict"] = verdict(g["best_wrong"] - g["wrong_base"])
        if cal and g["group"] not in dz.OUTSIDE:
            # Ayar eğrisi hangi öngörüyle kurulduysa yalnız ona uygulanır; geliştirmede önceliği (modele bakmayan ortalamayı) geçemeyen eğri HİÇ gösterilmez.
            for key, target in (("end", "end_wrong"), ("peak", "peak_wrong")):
                for c_ in cals:  # önce kısa provayla kurulmuş eğri (varsa), sonra tek adımlık öngörüyle kurulmuş olan
                    k_ = dz.fkey(c_.get("source") or "lora1")
                    value = g.get("rehearsal_wrong") if k_ == f"prova@{REHEARSAL}" else g["wrong_erase"] if k_ == dz.fkey(src or "") else None
                    if value is None or not (c_.get("curves", {}).get(target) or {}).get("beats_prior"):
                        continue
                    got = dz.apply_calibration(c_, target, value - g["wrong_base"])
                    if got:
                        g[key] = [min(100.0, max(0.0, g["wrong_base"] + v)) for v in got]
                        shown.add(target)
                        used.add(k_)
                        break
        groups.append(g)
    man = rec.get("manifest", {})
    secs = [rec["seeds"][sd]["lora_rays"]["1"]["seconds"] for sd in c.fseeds if "1" in rec["seeds"][sd].get("lora_rays", {})]
    return {"kind": "onizleme", "model": rec["model"], "task": rec["task"], "rule": RULE.get(rec["task"], rec["task"]), "yon": rec["yon"], "source": src, "n_seeds": len(per), "mode": dz.DEFAULT_MODE,
            "touched": pair_label(rec["task"], "kardes", rec["panels"]["kardes"]["pairs"][0]), "groups": groups, "seconds": float(np.mean(secs)) if secs else None,
            "rehearsal": None if not rper else {"dose": REHEARSAL, "steps": (lambda v: float(np.mean(v)) if v else None)([rec["seeds"][sd]["rehearsal"]["reached_at"] for sd in c.rseeds if (rec["seeds"][sd].get("rehearsal") or {}).get("reached_at")])},
            "calibration": None if not cal else {"source": sorted(used) or [dz.fkey(c_.get("source") or "lora1") for c_ in cals], "n_groups": cal.get("n_groups"), "families": cal.get("families"), "shown": sorted(shown),
                                                 "withheld": sorted(t for t in ("end_wrong", "peak_wrong") if t not in shown)},
            "manifest": {k: man.get(k) for k in ("code_sha256", "git", "device", "precision", "data_seed", "started_utc")} | {"finished_utc": rec.get("finished_utc"), "digest": rec.get("digest")}}


def markdown_preview(a: dict) -> str:
    """Yalnız ön izleme yapılmışken yazılan sayfa."""
    pc = lambda v: "–" if v is None else f"%{_n(v)}"
    yon = "ters öğretilecek" if a["yon"] == "ters" else "doğrusu öğretilecek (onarım)"
    if not a["groups"]:
        return f"## Ön izleme: {a['model'].split('/')[-1]} · {a['rule']}\n\nÖn izleme hesaplanamadı: ışın okuma dozlarından hiçbirine ulaşmadı.\n"
    W = words(a["yon"])
    moment = W["when"]
    reh = a.get("rehearsal")
    ends = any("end" in g for g in a["groups"])
    out = [f"## Ön izleme: {a['model'].split('/')[-1]} · {a['rule']}", "",
           f"Düzeltilecek tek biçim: **{a['touched']}** ({yon}). **Düzeltme yapılmadı.** İki ön izleme var; ikisinde de uyarlayıcı sonunda kaldırıldı:", "",
           f"- **Anında (1 adım):** gerçek düzeltmenin yalnız ilk adımı atıldı; {mode_text(a['mode'])}" + (f" (tohum başına yaklaşık {_n(a['seconds'])} sn)." if a["seconds"] else "."),
           (f"- **Kısa prova ({_n(reh['steps'], 0)} adım):** gerçek düzeltme, düzeltilen biçim doz {_n(reh['dose'], 2)} olana kadar sürdürüldü; pay orada okundu." if reh else "- **Kısa prova:** bu kayıtta yok (`--prova` verilmedi ya da hedef doza varılamadı)."), "",
           f"| Grup | Şimdi (yanlış) | {moment.capitalize()}: anında | {moment.capitalize()}: kısa prova | {W['share_next']} (anında → prova) |" + (" Sonda (ayarlı öngörü; %80 aralık) |" if ends else ""), "|---|---|---|---|---|" + ("---|" if ends else "")]
    sh = lambda v: "–" if v is None else f"%{_n(100 * v)}"
    for g in sorted(a["groups"], key=lambda g: -(g["best_wrong"] - g["wrong_base"])):
        end = f" {pc(g['end'][0])} ({pc(g['end'][1])} – {pc(g['end'][2])}) |" if "end" in g else (" – |" if ends else "")
        out.append(f"| {g['title']} | {pc(g['wrong_base'])} | {pc(g['wrong_erase'])} | **{pc(g.get('rehearsal_wrong'))}** | {sh(g['received'])} → {sh(g.get('rehearsal_received'))} |" + end)
    out += ["", ("Nasıl okunur: “kuraldan yitecek pay”, o grubun sınıf ayrımının ne kadarının silineceğidir (%100 = kural o grupta da silinir). " if a["yon"] == "ters" else
                 "Nasıl okunur: “düzeltmeden alacağı pay”, o grubun sınıf ayrımının düzeltilen biçime oranla ne kadar artacağıdır (%100 = o grupta da iki katına çıkar; eksi = ters yönde oynar). ")
            + f"Anında ön izleme kabadır (sırayı iyi, büyüklüğü yaklaşık verir); kısa prova daha isabetlidir. İkisi de yalnız {W['moment']}a kadar olan evreyi görür; {W['blind']}. " + CAVEAT]
    if ends:
        out.append(f"Sondaki değer, {a['calibration']['n_groups']} grupta kurulmuş ayar eğrisinden gelir (geliştirme koşuları; model aileleri: {', '.join(a['calibration']['families'])}).")
    elif a["calibration"] and "end_wrong" in a["calibration"].get("withheld", []):
        out.append("Sondaki yan etki için doğrulanmış bir öngörü **yok**: geliştirme hücrelerinde bu tahmin, modele hiç bakmayan ortalamayı geçemedi. Sonu görmek için düzeltmeyi `kos` ile yol boyunca ölç.")
    return "\n".join(out) + "\n"


def write_preview(record: Path, out_dir: Path | None = None, cal_path: Path | None = None) -> Path:
    """Ön izleme sayfasını yazar."""
    rec = json.loads(record.read_text())
    Z = {k: v.astype(float) for k, v in np.load(record.with_suffix(".npz")).items()}
    cal = json.loads(cal_path.read_text()) if cal_path and cal_path.is_file() else None
    a = audit_preview(rec, Z, cal)
    d = out_dir or record.parent / "raporlar"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{record.stem}.onizleme.json").write_text(json.dumps(a, ensure_ascii=False, indent=1), encoding="utf-8")
    page = d / f"{record.stem}.onizleme.md"
    page.write_text(markdown_preview(a), encoding="utf-8")
    return page


def write_report(record: Path, out_dir: Path | None = None) -> Path:
    """Raporu (HTML, Markdown, JSON) yazar."""
    rec = json.loads(record.read_text())
    d = out_dir or record.parent / "raporlar"
    d.mkdir(parents=True, exist_ok=True)
    if "steps" in rec and record.with_suffix(".npz").exists():  # doz–yanıt kaydı (k7_doz.py)
        a = audit_doz(rec, {k: v.astype(float) for k, v in np.load(record.with_suffix(".npz")).items()})
        text, page_html = markdown_doz(a), render_html_doz(a)
    else:  # eski kayıt (k3_harita.py): yalnız önce → son
        a = audit(rec)
        text, page_html = markdown(a), render_html(a)
    (d / f"{record.stem}.denetim.json").write_text(json.dumps(a, ensure_ascii=False, indent=1), encoding="utf-8")
    (d / f"{record.stem}.md").write_text(text, encoding="utf-8")
    page = d / f"{record.stem}.html"
    page.write_text(page_html, encoding="utf-8")
    return page


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, text in (("kos", "ön izleme + düzeltme + rapor"), ("onizle", "yalnız ön izleme (eğitim yok)")):
        k = sub.add_parser(name, help=text)
        k.add_argument("--model", required=True)
        k.add_argument("--gorev", required=True, choices=sorted(RULE))
        k.add_argument("--bak", default="", help="bakılacak başka kurallar, virgülle (ör. hu_harmony,en_number)")
        k.add_argument("--yon", default="ters", choices=["ters", "onar"])
        k.add_argument("--tohum", default="0-2" if name == "kos" else "0")
        k.add_argument("--dokun", default="", help="olağan biçim yerine düzeltilecek biçimin adı")
        k.add_argument("--yarim", action="store_true", help="16 bit: büyük modeller için")
        k.add_argument("--cikti", type=Path, default=Path("results/dev/denetim_doz"))
        k.add_argument("--ayar", type=Path, default=ROOT / "results" / "dev" / "k7_doz_tam" / "doz_ayar.json", help="sondaki yan etki için ayar dosyası (varsa kullanılır)")
    o = sub.add_parser("ozet", help="eski kayıtlarda (k3_harita) eski ön bakış ne kadar tuttu?")
    o.add_argument("klasor", type=Path)
    r = sub.add_parser("rapor", help="var olan kayıtlardan rapor yaz (model gerekmez)")
    r.add_argument("kayit", type=Path, nargs="+")
    r.add_argument("--cikti", type=Path, default=None)
    a = ap.parse_args(argv)
    if a.cmd == "ozet":
        recs = [p for p in sorted(a.klasor.glob("*_*.json")) if p.name not in ("ozet.json", "matris.json", "kayma.json", "beceri.json") and not p.name.startswith(".")]
        v = validation([audit(json.loads(p.read_text())) for p in recs])
        d = a.klasor / "raporlar"
        d.mkdir(exist_ok=True)
        (d / "on_bakis_ozeti.json").write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
        (d / "on_bakis_ozeti.md").write_text(validation_markdown(v), encoding="utf-8")
        print(validation_markdown(v))
        return
    if a.cmd == "rapor":
        for rec in a.kayit:
            print(f"yazıldı: {write_report(rec, a.cikti)}")
        return
    spec = importlib.util.spec_from_file_location("k7_doz_denetim", ROOT / "experiments" / "k7_doz.py")
    k7 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(k7)
    args = (["--model", a.model, "--task", a.gorev, "--panel-tasks", a.bak, "--seeds", a.tohum, "--yon", a.yon, "--out", str(a.cikti), "--evre", "ongoru" if a.cmd == "onizle" else "hepsi", "--prova", str(REHEARSAL)]
            + (["--half"] if a.yarim else []) + (["--dokun", a.dokun] if a.dokun else []))
    k7.main(args)
    record = a.cikti / f"{a.model.split('/')[-1]}_{a.gorev}_{a.yon}{'_' + a.dokun if a.dokun else ''}.json"
    if not record.exists():
        raise SystemExit("kayıt oluşmadı: görev bu modelin belirteçleyicisinde kurulamıyor olabilir (yukarıdaki iletiye bak)")
    page = write_preview(record, a.cikti, a.ayar)
    print(page.read_text())
    if a.cmd == "kos":
        page = write_report(record, a.cikti)
        print((a.cikti / f"{record.stem}.md").read_text())
    print(f"rapor: {page}")


if __name__ == "__main__":
    main()
