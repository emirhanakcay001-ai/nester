"""Rapor: bir araç kaydından okunur sayfa (HTML) ve kısa tablo (Markdown). Yazılan her sayı kayıttan gelir; burada yeni bir ölçüm yapılmaz."""
from __future__ import annotations

import html
from pathlib import Path

from ..rules import RULES
from . import akis

KURAL = {"tr_harmony": "Türkçe ünlü uyumu", "hu_harmony": "Macarca ünlü uyumu", "fi_harmony": "Fince ünlü uyumu", "en_number": "İngilizce özne–fiil uyumu", "es_gender": "İspanyolca cinsiyet uyumu", "es_number": "İspanyolca özne–fiil uyumu"}
EVRE = {"hazirlik": "kelimeler ve cümleler", "yoklama_ozgun": "özgün modeli yoklama", "hesap_sifir": "öngörü hesabı (sıfır adım)", "hesap_prova": "öngörü hesabı (prova)", "metin_hazirlik": "sıradan metin hazırlığı", "prova_egitim": "prova: 20 adım", "prova_olcum": "prova: ölçüm",
        "koruma_hazirlik": "koruma hazırlığı", "egitim": "düzeltme eğitimi", "durma_olcum": "durma yoklaması", "sinama_ozgun": "sınama: özgün model", "sinama_sonra": "sınama: düzeltilmiş model", "metin_olcum": "sıradan metin ölçümü"}
AZ, COK = 3.0, 10.0  # "değişmedi" ve "belirgin" sınırları (puan): sunum ayarıdır, bilimsel ölçüt değildir


def sayi(v: float | None, d: int = 0, arti: bool = False) -> str:
    """Türkçe sayı yazımı: ondalık virgül, gerçek eksi işareti."""
    if v is None:
        return "–"
    s = f"{abs(v) + 1e-9:.{d}f}".replace(".", ",")  # yarımlar yukarı yuvarlanır (48,5 → 49)
    isaret = "−" if v < 0 and float(f"{v:.{d}f}") != 0 else ("+" if arti and float(f"{v:.{d}f}") > 0 else "")
    return isaret + s


def bicim_adi(kural: str, bicim: str) -> str:
    """plural → -lar/-ler, low → bajo/baja."""
    t = RULES[kural].target(bicim)
    ek = "-" if RULES[kural].kind == "harmony" else ""
    return f"{ek}{t.one.strip()}/{ek}{t.zero.strip()}"


def grup_adi(kural: str, ad: str) -> str:
    if ad.startswith("istisna-"):
        return f"{KURAL[ad[8:]]}: istisna kelimeler"
    bas, _, k = ad.partition(":")
    if not k:
        return {"kardes": "Aynı kuralın öteki biçimleri", "havuz": "Aynı kural, listede olmayan fiiller", "gercek": "Aynı kural, gerçek kelimeler", "istisna": "Aynı kural, istisna kelimeler"}.get(bas, ad)
    return {"dil": KURAL.get(k, k), "gercek": f"{KURAL.get(k, k)}: gerçek kelimeler"}.get(bas, ad)


def etiket(d: float) -> str:
    return "bozuldu" if d >= COK else "az bozuldu" if d >= AZ else "düzeldi" if d <= -COK else "az düzeldi" if d <= -AZ else "değişmedi"


def enerji_yaz(j: float | None) -> str:
    """Joule → okunur birim."""
    if j is None:
        return "ölçülmedi"
    return f"{sayi(j / 1000, 1)} kJ" if j >= 1000 else f"{sayi(j)} J"


def gorunum(k: dict) -> dict:
    """Sayfanın ve tablonun ortak verisi."""
    i, og = k["istek"], k["ongoru"]
    son = k.get("sonuc", {}).get("gruplar", {})
    asil = og.get("prova") or og["sifir"]
    satir = []
    for n, g in asil["gruplar"].items():
        r = son.get(n)
        s = {"ad": n, "baslik": grup_adi(i["kural"], n), "tur": g["tur"], "once": g["once"], "son": g["son"], "sifir": og["sifir"]["gruplar"][n]["son"], "kotu": g["enkotu"], "gercek": None, "degisim": None}
        if r:
            s |= {"gercek_once": r["yanlis_once"], "gercek": r["yanlis"], "degisim": r["yanlis"] - r["yanlis_once"], "icinde": g["son"]["alt80"] - 1e-9 <= r["yanlis"] - r["yanlis_once"] <= g["son"]["ust80"] + 1e-9}
        satir.append(s)
    bilinen = set(k["karar"]["risk"])
    kendi = [s for s in satir if ":" not in s["ad"] and not s["ad"].startswith("istisna-")]
    baska = [s for s in satir if s not in kendi and (s["ad"].partition(":")[2] or s["ad"][8:]) in bilinen]
    e = k.get("enerji", {})
    return {"istek": i, "bicim": bicim_adi(i["kural"], i["bicim"]), "kural": KURAL[i["kural"]], "kendi": kendi, "baska": baska, "bilinmeyen": k["karar"].get("bilinmeyen", []),
            "dokunulan": son.get("dokunulan"), "duzey": asil["duzey"], "karar": k["karar"], "duzeltme": k.get("duzeltme"), "enerji": e, "toplam": e.get("toplam", {}), "metin_kl": k.get("sonuc", {}).get("metin_kl"),
            "koruma_var": bool(k.get("duzeltme") and k["duzeltme"]["tarif"]["ad"] != "yalin"),
            "korunan": [s for s in kendi + baska if korunur(s["ad"], k["karar"])]}


def korunur(ad: str, karar: dict) -> bool:
    """Bu grubu koruma tutuyor mu?"""
    if ad in ("kardes", "havuz", "gercek"):
        return karar["kardes_korunur"]
    return (ad.partition(":")[2] or ad[8:]) in karar["korunan"] and not ad.startswith("istisna")


def yon_adi(k: dict) -> str:
    """Doğrusu mu öğretildi, tersi mi? Düzeltme yapılmadıysa gelecek zaman."""
    return ("doğrusu" if k["istek"]["yon"] == "onar" else "tersi") + (" öğretildi" if k.get("duzeltme") else " öğretilirse")


def cumle(v: dict) -> str:
    """Sonucun tek cümlesi."""
    d = v["dokunulan"]
    if d is None:
        en = max(v["baska"], key=lambda s: s["son"]["deger"], default=None)
        kar = next((s for s in v["kendi"] if s["ad"] == "kardes"), None)
        t = f"Düzeltme yapılmadı; bu bir öngörüdür. {v['bicim']} düzeltilirse"
        t += f" aynı kuralın öteki biçimlerinde yanlış oranı %{sayi(kar['once'])} iken yaklaşık %{sayi(max(0, kar['once'] + kar['son']['deger']))} olur" if kar else ""
        if en is None:
            return t + "."
        b = sayi(en["son"]["deger"], 1, True)
        return t + (f"; başka kurallarda belirgin bir değişim beklenmiyor (en çok {b} puan)." if en["son"]["deger"] < AZ else f"; en riskli başka kural {en['baslik']} ({b} puan beklenir).")
    t = f"{v['bicim']} biçiminde yanlış oranı, hiç görülmemiş kelimelerde %{sayi(d['yanlis_once'])} iken %{sayi(d['yanlis'])} oldu."
    kar = next((s for s in v["kendi"] if s["ad"] == "kardes"), None)
    if kar and kar["gercek"] is not None:
        t += f" Aynı kuralın öteki biçimlerinde %{sayi(kar['gercek_once'])} → %{sayi(kar['gercek'])}."
    if v["baska"]:
        en = max(v["baska"], key=lambda s: s["degisim"])
        t += " Başka kurallarda belirgin bozulma yok" + (f" (en çok {sayi(en['degisim'], 1, True)} puan)." if en["degisim"] > 0 else ".") if en["degisim"] < AZ else f" En çok bozulan başka kural: {en['baslik']} ({sayi(en['degisim'], 1, True)} puan)."
    return t


def md(k: dict) -> str:
    """Kısa tablo."""
    v = gorunum(k)
    L = [f"# {k['model'].split('/')[-1]} · {v['kural']} · {v['bicim']} ({yon_adi(k)})", "", cumle(v), "",
         "| Grup | Önce % | Öngörü, 0 adım (puan) | Öngörü, prova (puan) | Yüzde 80 aralık | Gerçekleşen (puan) | Sonuç |", "|---|---|---|---|---|---|---|"]
    for s in v["kendi"] + v["baska"]:
        L.append(f"| {s['baslik']} | {sayi(s.get('gercek_once', s['once']))} | {sayi(s['sifir']['deger'], 1, True)} | {sayi(s['son']['deger'], 1, True) if v['duzey'] == 'prova' else '–'} | "
                 f"{sayi(s['son']['alt80'], 1, True)} … {sayi(s['son']['ust80'], 1, True)} | {sayi(s['degisim'], 1, True)} | {etiket(s['degisim']) if s['degisim'] is not None else '–'} |")
    kr = v["karar"]
    if v["koruma_var"]:
        L += ["", "Öngörü sütunları korumasız düzeltme içindir; korunan gruplarda aradaki fark korumanın işidir."]
    L += ["", f"Korunan kurallar: {', '.join(KURAL[x] for x in kr['korunan']) or 'yok'}{' + aynı kuralın öteki biçimleri' if kr['kardes_korunur'] else ''}{' + kuralın istisna kelimeleri' if kr.get('istisna_korunur') else ''}. "
          + (f"Eğitim {v['duzeltme']['son_adim']}. adımda durdu." if v["duzeltme"] else "Düzeltme yapılmadı.")]
    t = v["toplam"]
    if t:
        L.append("Enerji (ekran kartı): " + "; ".join(f"{ad} {enerji_yaz(t[a]['joule'])}, {sayi(t[a]['saniye'], 1)} sn" for a, ad in (("ongoru_sifir", "sıfır adım öngörüsü"), ("ongoru_prova", "prova öngörüsü"), ("duzeltme", "düzeltme"), ("dogrulama", "doğrulama")) if a in t and t[a]["saniye"] and (a != "ongoru_prova" or v["duzey"] == "prova")) + ".")
    if v["bilinmeyen"]:
        L.append(f"Model şu kuralları bilmiyor; bunlar için öngörü ve koruma verilmez: {', '.join(KURAL[x] for x in v['bilinmeyen'])}.")
    return "\n".join(L) + "\n"


STIL = """
:root{--zemin:#fff;--yuzey:#fafafa;--yazi:#191919;--yazi2:#5f6368;--cizgi:#e4e4e4;--mavi:#257de0;--turuncu:#d95b18;--gri:#8a8a8a;--mavi-acik:rgba(37,125,224,.22)}
@media (prefers-color-scheme:dark){:root{--zemin:#16181b;--yuzey:#1e2125;--yazi:#ececec;--yazi2:#a6abb2;--cizgi:#33373d;--mavi:#5aa2f0;--turuncu:#f58a4e;--gri:#8d939b;--mavi-acik:rgba(90,162,240,.28)}}
*{box-sizing:border-box}body{font:16px/1.55 -apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:var(--yazi);background:var(--zemin);margin:0}
main{max-width:1000px;margin:0 auto;padding:32px 20px 56px}h1{font-size:26px;line-height:1.2;margin:0 0 6px}h2{font-size:19px;margin:36px 0 8px}p{margin:8px 0;max-width:74ch}
.alt{color:var(--yazi2)}.bas{font-size:18px}.kutular{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:18px 0}
.kutu{border:1px solid var(--cizgi);border-radius:10px;padding:12px 14px;background:var(--yuzey)}.kutu span{display:block;color:var(--yazi2);font-size:13px}.kutu b{display:block;font-size:24px;margin:2px 0;font-variant-numeric:tabular-nums}
.sar{overflow-x:auto}table{border-collapse:collapse;width:100%;margin:10px 0;font-size:14.5px}th{text-align:left;font-weight:600;font-size:13px;color:var(--yazi2);border-bottom:1px solid var(--cizgi);padding:6px 8px;vertical-align:bottom}
td{padding:8px;border-bottom:1px solid var(--cizgi);vertical-align:middle}.s{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}td:first-child{min-width:190px;width:285px}
.e{display:inline-block;padding:1px 9px;border-radius:11px;border:1px solid var(--cizgi);font-size:13px;white-space:nowrap}.e.k{border-color:var(--turuncu);font-weight:600}.e.i{border-color:var(--mavi)}
svg{display:block}svg text{fill:var(--yazi2);font:12px -apple-system,'Segoe UI',Helvetica,Arial,sans-serif}.acik{color:var(--yazi2);font-size:13.5px}footer{margin-top:36px;color:var(--yazi2);font-size:13px;overflow-wrap:anywhere}code{font-size:.92em}
"""


def _iz(s: dict, w: int = 270) -> str:
    """Önce (boş halka), öngörülen aralık (açık bant) ve beklenen değer (çizgi), gerçekleşen (dolu nokta); eksen: yanlış oranı %0–100."""
    b = s.get("gercek_once", s["once"])
    x = lambda v: 8 + (w - 16) * max(0.0, min(100.0, v)) / 100
    a, u, m = b + s["son"]["alt80"], b + s["son"]["ust80"], b + s["son"]["deger"]
    t = f"önce %{sayi(b)}; öngörülen %{sayi(max(0, m))} (yüzde 80 aralık %{sayi(max(0, a))}–%{sayi(min(100, u))})" + ("" if s["gercek"] is None else f"; gerçekleşen %{sayi(s['gercek'])}")
    c = [f'<svg width="{w}" height="26" role="img" aria-label="{t}"><title>{t}</title><line x1="8" x2="{w - 8}" y1="13" y2="13" stroke="var(--cizgi)" stroke-width="2"/>',
         f'<rect x="{x(a):.1f}" y="6" width="{max(2, x(u) - x(a)):.1f}" height="14" rx="4" fill="var(--mavi-acik)"/>', f'<line x1="{x(m):.1f}" x2="{x(m):.1f}" y1="5" y2="21" stroke="var(--mavi)" stroke-width="2"/>',
         f'<circle cx="{x(b):.1f}" cy="13" r="4.5" fill="var(--zemin)" stroke="var(--gri)" stroke-width="2"/>']
    if s["gercek"] is not None:
        c.append(f'<circle cx="{x(s["gercek"]):.1f}" cy="13" r="5" fill="{"var(--turuncu)" if s["degisim"] >= AZ else "var(--mavi)"}" stroke="var(--zemin)" stroke-width="2"/>')
    return "".join(c) + "</svg>"


def _enerji_cubugu(e: dict) -> str:
    """Evre evre enerji (yoksa süre): yatay çubuklar, değer yanında."""
    ev = [(a, r) for a, r in e["evreler"].items() if a in EVRE and r["saniye"] > 0.05]
    j = all(r["joule"] is not None for _, r in ev)
    deg = lambda r: r["joule"] if j else r["saniye"]
    ust = max((deg(r) for _, r in ev), default=1) or 1
    H = ["<div class='sar'><table><tr><th>Evre</th><th></th><th class='s'>Süre</th><th class='s'>Enerji</th></tr>"]
    for a, r in ev:
        H.append(f"<tr><td>{EVRE[a]}</td><td><svg width='240' height='14' aria-hidden='true'><rect x='0' y='2' width='{max(1.5, 236 * deg(r) / ust):.1f}' height='10' rx='3' fill='var(--mavi)'/></svg></td>"
                 f"<td class='s'>{sayi(r['saniye'], 1)} sn</td><td class='s'>{enerji_yaz(r['joule'])}</td></tr>")
    return "".join(H) + "</table></div>"


def html_sayfa(k: dict) -> str:
    """Tek dosyalık rapor sayfası (açık ve koyu görünüm)."""
    v, e = gorunum(k), html.escape
    i, kr, t, d = v["istek"], v["karar"], v["toplam"], v["dokunulan"]
    yon = yon_adi(k) + ("" if i["yon"] == "onar" else " (dayanıklılık denemesi)")
    kutu = lambda ad, b, alt="": f"<div class='kutu'><span>{ad}</span><b>{b}</b><span>{alt}</span></div>"
    H = [f"<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{e(v['bicim'])} · {e(k['model'].split('/')[-1])}</title><style>{STIL}</style></head><body><main>",
         f"<h1>{'Düzeltme raporu' if d else 'Öngörü raporu'}: {e(v['bicim'])}</h1><p class='alt'>{e(k['model'])} · {e(v['kural'])} · {yon}</p><p class='bas'>{e(cumle(v))}</p><div class='kutular'>"]
    if d:
        H.append(kutu("Düzeltilen biçimde yanlış", f"%{sayi(d['yanlis_once'])} → %{sayi(d['yanlis'])}", "hiç görülmemiş kelimelerde"))
    kar = next((s for s in v["kendi"] if s["ad"] == "kardes"), None)
    if kar:
        H.append(kutu("Aynı kuralın öteki biçimleri", f"%{sayi(kar['gercek_once'])} → %{sayi(kar['gercek'])}" if kar["gercek"] is not None else f"%{sayi(kar['once'])} → ≈ %{sayi(max(0, kar['once'] + kar['son']['deger']))}", "eğitimde hiç gösterilmediler" if d else "öngörü"))
    olculen = [s for s in v["kendi"] + v["baska"] if s["degisim"] is not None]
    tutulan = [s for s in v["korunan"] if s["degisim"] is not None]
    if v["koruma_var"] and tutulan:
        en = max(tutulan, key=lambda s: s["son"]["deger"])
        H.append(kutu("Korumanın tuttuğu en riskli grup", f"{sayi(en['son']['deger'], 0, True)} → {sayi(en['degisim'], 0, True)} puan", f"{e(en['baslik'])}: korumasız beklenen → gerçekleşen"))
    elif olculen:
        H.append(kutu("Öngörünün ortalama hatası", f"{sayi(sum(abs(s['degisim'] - s['son']['deger']) for s in olculen) / len(olculen), 1)} puan", f"{sum(s['icinde'] for s in olculen)}/{len(olculen)} grup yüzde 80 aralığın içinde"))
    if t.get("ongoru_prova", {}).get("joule") is not None:
        H.append(kutu("Öngörünün enerjisi", enerji_yaz(t["ongoru_prova"]["joule"] if v["duzey"] == "prova" else t["ongoru_sifir"]["joule"]), f"düzeltme: {enerji_yaz(t['duzeltme']['joule'])}" if d else "ekran kartı"))
    H.append(f"</div><h2>{'Öngörü ve gerçekleşen' if d else 'Öngörü'}</h2><p>" + ("Öngörü, düzeltme başlamadan önce kaydedildi. " if d else "") + ("Dayanağı özgün modelin puanları ve gerçek düzeltmenin ilk 20 adımıdır." if v["duzey"] == "prova" else "Dayanağı yalnız özgün modelin puanlarıdır; hiç eğitim adımı atılmadı.")
             + (" <b>Öngörü, korumasız düzeltme içindir.</b> Koruma açıldığı için korunan gruplarda gerçekleşenin öngörüden iyi çıkması beklenir; aradaki fark korumanın işidir." if v["koruma_var"] else "") + "</p>")
    bas = "<div class='sar'><table><tr><th>Grup</th><th>Yanlış oranı, %0–100</th><th class='s'>Önce</th><th class='s'>Öngörü</th><th class='s'>Yüzde 80 aralık</th>" + ("<th class='s'>Gerçekleşen</th><th>Sonuç</th>" if d else "<th class='s'>Bozulma olasılığı</th>") + "</tr>"
    for ad, L in (("Düzeltilen kural", v["kendi"]), ("Başka kurallar", v["baska"])):
        if not L:
            continue
        H.append(f"<h3 class='alt' style='margin:18px 0 0;font-size:15px'>{ad}</h3>{bas}")
        for s in L:
            H.append(f"<tr><td>{e(s['baslik'])}</td><td>{_iz(s)}</td><td class='s'>%{sayi(s.get('gercek_once', s['once']))}</td><td class='s'>{sayi(s['son']['deger'], 1, True)}</td><td class='s'>{sayi(s['son']['alt80'], 1, True)} … {sayi(s['son']['ust80'], 1, True)}</td>")
            if d:
                z = etiket(s["degisim"])
                H.append(f"<td class='s'><b>{sayi(s['degisim'], 1, True)}</b></td><td><span class='e{' k' if 'bozul' in z else ' i' if 'düzel' in z else ''}'>{z}</span></td></tr>")
            else:
                H.append(f"<td class='s'>%{sayi(100 * s['son']['p_zarar'])}</td></tr>")
        H.append("</table></div>")
    H.append("<p class='acik'>○ önce · açık bant: öngörülen yüzde 80 aralık · dikey çizgi: beklenen" + (" · ● gerçekleşen (turuncu: 3 puan ya da daha çok bozulan)" if d else "") + ". Öngörü ve gerçekleşen sütunları puan cinsinden değişimdir.</p>")
    if v["bilinmeyen"]:
        H.append(f"<p class='alt'>Model şu kuralları bilmiyor; bunlar için öngörü ve koruma verilmez: {', '.join(KURAL[x] for x in v['bilinmeyen'])}.</p>")
    H.append("<h2>Karar</h2>")
    if kr["korunan"] or kr["kardes_korunur"] or kr.get("istisna_korunur"):
        H.append("<ul>")
        if kr["korunan"]:
            neden = f"öngörü, {sayi(kr['zarar_puan'])} puandan çok bozulma olasılığını yüzde {sayi(100 * kr['risk_esigi'])} ya da daha yüksek buldu" if i["koru"] == "oto" else "istek böyleydi"
            H.append(f"<li><b>Korunan kurallar:</b> {', '.join(KURAL[x] for x in kr['korunan'])}; {neden}.</li>")
        if kr["kardes_korunur"]:
            H.append("<li><b>Korunan biçimler:</b> düzeltilen kuralın öteki biçimleri; yalnız tek biçimin değişmesi istendi.</li>")
        if kr.get("istisna_korunur"):
            H.append("<li><b>Korunan istisnalar:</b> kurala uymayan gerçek kelimeler; kural güçlenirken onlara da uygulanmasın diye.</li>")
        H.append("</ul><p class='alt'>Koruma, ayrı kelimelerde modelin özgün tercihini tutar; sınama kelimelerini görmez.</p>")
    else:
        H.append("<p>Riskli kural çıkmadı; ek koruma açılmadı. Düzeltme, provanın kaldığı yerden sürdü.</p>" if d and i["prova"] else "<p>Riskli kural çıkmadı; ek koruma gerekmiyor.</p>")
    if v["duzeltme"]:
        z = v["duzeltme"]
        H.append(f"<p>Eğitim {z['son_adim']}. adımda durdu (en çok {z['tarif']['adim']} adım).</p>")
    if v["metin_kl"]:
        H.append(f"<p class='alt'>Sıradan metinde özgün modele uzaklık (KL, kuralın geçmediği konumlar): {sayi(v['metin_kl']['free'], 4)} nat.</p>")
    if v["enerji"].get("evreler"):
        H.append("<h2>Kaynak</h2>" + _enerji_cubugu(v["enerji"]))
        H.append("<p class='acik'>Enerji, ekran kartının kendi sayacından okunur; işlemci, bellek ve soğutma içinde değildir." + ("" if v["enerji"].get("tek_basina", True) else " Aynı kartta başka iş koşuyordu: sayılar yalnız üst sınırdır.") + "</p>")
    b = k.get("bildirim", {})
    H.append("<h2>Okurken</h2><ul><li>Ölçüm yalnız kurulmuş altı kuralda yapılır; rapor genel bir güvenlik belgesi değildir.</li><li>Kelimelerin çoğu uydurmadır: ezber değil kural ölçülür. Gerçek ve istisna kelime grupları küçüktür; birkaç puanlık oynama tek kelimeden gelebilir.</li>"
             "<li>Öngörünün hata payı, her model ailesi sırayla dışarıda bırakılarak ölçülen hatalardan gelir. Bambaşka bir tarif ya da görevde geçerliliği sınanmadı.</li></ul>")
    H.append(f"<footer>Araç {e(str(k['arac']))} · kelime tohumu <code>{e(i['kelime'])}</code> · eğitim tohumu {i['tohum']} · kod özeti <code>{e(str(b.get('code_sha256', '–')))}</code> · görev özeti <code>{e(k['gorev_ozeti'])}</code> · {e(str(b.get('device', '–')))} · başlangıç {e(k['basladi_utc'])}</footer></main></body></html>")
    return "\n".join(H)


def yaz(kayit: dict, klasor: Path, ad: str) -> tuple[Path, Path]:
    """``<ad>.html`` ve ``<ad>.md``."""
    h, m = klasor / f"{ad}.html", klasor / f"{ad}.md"
    h.write_text(html_sayfa(kayit), encoding="utf-8")
    m.write_text(md(kayit), encoding="utf-8")
    return h, m


__all__ = ["akis", "html_sayfa", "md", "yaz"]
