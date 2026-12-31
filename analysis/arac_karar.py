"""Araç sınamasının hükümleri (preregistration/tool/on_kayit.md). Eşikler ve kurallar burada, kilitten önce yazılmıştır; sonuç görülünce değişmez.

Her sayı ``experiments/k14_arac_sinamasi.py`` kayıtlarından hesaplanır. Birim: model ailesi. Önce hücre içinde tohumlar, sonra aile içinde hücreler ortalanır;
aralık, aile ortalamalarının t aralığıdır (yüzde 95). Aileler birbirinden bağımsız eğitilmiş modellerdir; tohumlar ve gruplar değildir.

  python analysis/arac_karar.py results/tool-evaluation --yaz      hükümler: karar.json, karar.md
  python analysis/arac_karar.py --benzet 10                     geliştirme verisinden örneklenmiş sahte sınamalarda kuralların tutma sıklığı (güç)
"""
from __future__ import annotations

import argparse
import json
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats as st

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]

from nester.stats import holm  # noqa: E402
from tools.layout import current_path  # noqa: E402

EN_AZ_AILE = 4  # bir hüküm için en az bu kadar aile; yoksa "ölçülemedi"
BILIYOR = 0.5
ZARAR = 5.0  # "bozulma" sayılan artış (puan); aracın karar kuralındakiyle aynı
BIRINCIL = ("A1", "A4", "A5")  # üç birincil hipotezin p değerleri Holm ile birlikte düzeltilir
ONARILDI = 10.0  # onarılan biçimde sondaki yanlış oranı en çok bu olmalı (%) ya da başlangıcın beşte birine inmeli


def aile(model: str) -> str:
    """Model ailesi. Yeni modellerin her biri ayrı bir laboratuvarın ya da ayrı bir dilin baştan eğitilmiş modelidir; ad kökü yeter."""
    m = model.rstrip("/").split("/")[-1]
    for bas in ("SmolLM3", "granite", "stablelm-2", "Falcon3", "Pleias", "Lucie", "AFM", "Apertus", "Viking", "Ahma", "PULI-LlumiX", "h2o-danube", "AMD-OLMo", "TinyLlama", "gemma-4", "Qwen3.5", "Ministral-3", "Nanbeige4"):
        if m.startswith(bas):
            return bas
    return m


def birlesik_aile(model: str) -> str:
    """Duyarlılık için: aynı ekibin aynı tarifle eğittiği HPLT modelleri (ayrı diller) tek aile sayılır."""
    a = aile(model)
    return "HPLT" if a.startswith("hplt") else a


YAKIN = ("SmolLM3", "Qwen3.5", "AMD-OLMo")  # geliştirme tablosunda aynı soydan bir model var: SmolLM2; Qwen2.5 ve Qwen3; OLMo-2


def aralik(v: list[float]) -> tuple[float, float, float]:
    """Ortalama ve yüzde 95 t aralığı."""
    v = np.asarray(v, float)
    if len(v) < 2:
        return float(v.mean()) if len(v) else float("nan"), float("nan"), float("nan")
    m, h = v.mean(), st.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v))
    return float(m), float(m - h), float(m + h)


def aileye_indir(satir: list[tuple[str, str, float]]) -> dict[str, float]:
    """(aile, hücre, değer) → aile ortalaması (önce hücre içi, sonra aile içi)."""
    h = defaultdict(list)
    for a, c, d in satir:
        h[(a, c)].append(d)
    f = defaultdict(list)
    for (a, _), d in h.items():
        f[a].append(np.mean(d))
    return {a: float(np.mean(d)) for a, d in sorted(f.items())}


def oku(kok: Path) -> list[dict]:
    """Biten kayıtlar (yalın karşılaştırması da bitmiş)."""
    return [r for p in sorted(kok.glob("*_t*.json")) if "yalin" in (r := json.loads(p.read_text(encoding="utf-8"))) and "sonuc" in r]


def kayitsiz(R: list[dict], hucreler: list[dict]) -> list[str]:
    """Ön kayıtlı listede olup biten kaydı bulunmayan hücreler: kurulamadı ya da koşu yarım kaldı."""
    ad = lambda m, i: f"{m.split('/')[-1]} · {i['kural']}[{i['bicim']}] {i['yon']}{' (dar)' if i.get('kapsam') == 'bicim' else ''}"  # noqa: E731
    var = {ad(r["model"], r["istek"]) for r in R}
    return [x for x in (ad(h["model"], h) for h in hucreler) if x not in var]


def gruplar(r: dict) -> list[str]:
    """Sayılan gruplar: düzeltilen kuralın öteki biçimleri ve gerçek kelimeleri; modelin bildiği başka kurallar ve gerçek kelimeleri. İstisna grupları ayrıca verilir."""
    bil = set(r["karar"]["risk"])
    return [n for n in r["ongoru"]["prova"]["gruplar"] if n in ("kardes", "gercek", "havuz") or (n.partition(":")[0] in ("dil", "gercek") and n.partition(":")[2] in bil)]


def gecerli(r: dict) -> bool:
    """Giriş koşulu: ters yönde model düzeltilen biçimi biliyor (J ≥ 0,5); onarımda ayrımın izi var (J ≥ 0,2) ve yanlış en az yüzde 5. Sınama kelimelerinde bakılır."""
    d = r["sonuc"]["gruplar"]["dokunulan"]
    return d["j_once"] >= BILIYOR if r["istek"]["yon"] == "ters" else d["j_once"] >= 0.2 and d["yanlis_once"] >= 5.0


def degisim(g: dict, n: str) -> float:
    return g[n]["yanlis"] - g[n]["yanlis_once"]


def satirlar(R: list[dict], ail=aile) -> list[dict]:
    """Kayıt × grup: gerçekleşen (yalın ve araç), öngörüler ve öncelik."""
    out = []
    for r in R:
        y, a, i = r["yalin"]["yol"][max(r["yalin"]["yol"], key=int)], r["sonuc"]["gruplar"], r["istek"]
        for n in gruplar(r):
            if n not in y:
                continue
            p, s = r["ongoru"]["prova"]["gruplar"][n]["son"], r["ongoru"]["sifir"]["gruplar"][n]["son"]
            out.append({"aile": ail(r["model"]), "hucre": f"{r['model'].split('/')[-1]}|{i['kural']}|{i['bicim']}|{i['yon']}|{i['kapsam']}", "yon": i["yon"], "kapsam": i["kapsam"], "grup": n, "tohum": i["tohum"], "baska": ":" in n,
                        "korunan": n.partition(":")[2] in r["karar"]["korunan"], "yalin": degisim(y, n), "arac": degisim(a, n), "once": y[n]["yanlis_once"], "prova": p["deger"], "sifir": s["deger"], "oncelik": p["oncelik"],
                        "alt80": p["alt80"], "ust80": p["ust80"], "alt95": p["alt95"], "ust95": p["ust95"], "p_zarar": p["p_zarar"]})
    return out


def hukum(f: dict[str, float], esik: float = 0.0) -> tuple[str, tuple[float, float, float]]:
    """Aile ortalamalarının aralığı eşiğin bütünüyle üstündeyse doğrulandı, altındaysa doğrulanmadı, yoksa ayırt edilemedi."""
    if len(f) < EN_AZ_AILE:
        return "ölçülemedi", aralik(list(f.values()))
    m, a, u = aralik(list(f.values()))
    return ("doğrulandı" if a > esik else "doğrulanmadı" if u < esik else "ayırt edilemedi"), (m, a, u)


def p_degeri(f: dict[str, float]) -> float:
    """Aile ortalamaları sıfırdan farklı mı? İki yönlü tek örneklem t sınaması; yeterli aile yoksa 1."""
    v = np.array(list(f.values()), float)
    if len(v) < EN_AZ_AILE:
        return 1.0
    return float(st.ttest_1samp(v, 0.0).pvalue) if v.std() > 0 else float(v.mean() == 0)


def hukumler(R: list[dict], ail=aile) -> dict:
    """Bütün hipotezler. ``ail``: modelin hangi aileye yazılacağı."""
    G = [r for r in R if gecerli(r)]
    S = satirlar(G, ail)
    ters, onar = [s for s in S if s["yon"] == "ters"], [s for s in S if s["yon"] == "onar"]
    tek = [s for s in ters if s["kapsam"] == "kural"]  # öngörü hipotezleri: iki kapsamda da koşan düzeltme bir kez sayılır (yalın hâli ve öngörüsü aynıdır)
    out: dict[str, dict] = {}
    # A1, A2: öngörü, modele bakmayan ortalamadan ne kadar daha isabetli? (yalın düzeltmenin sonu)
    for ad, duzey, L in (("A1", "prova", tek), ("A2", "sifir", tek), ("A1-onarım", "prova", onar), ("A2-onarım", "sifir", onar)):
        f = aileye_indir([(s["aile"], s["hucre"], abs(s["oncelik"] - s["yalin"]) - abs(s[duzey] - s["yalin"])) for s in L])
        h, m = hukum(f)
        e = lambda k: float(np.mean(list(aileye_indir([(s["aile"], s["hucre"], abs(s[k] - s["yalin"]) if k else abs(s["yalin"])) for s in L]).values()))) if L else float("nan")  # noqa: B023, E731
        out[ad] = {"hukum": h, "fark": m, "aileler": f, "hata": e(duzey), "oncelik_hatasi": e("oncelik"), "degismez_hatasi": e("")}
    # A3: aralıklar dürüst mü?
    if len({s["aile"] for s in tek}) >= EN_AZ_AILE:
        k80 = aileye_indir([(s["aile"], s["hucre"], float(s["alt80"] - 1e-6 <= s["yalin"] <= s["ust80"] + 1e-6)) for s in tek])
        k95 = aileye_indir([(s["aile"], s["hucre"], float(s["alt95"] - 1e-6 <= s["yalin"] <= s["ust95"] + 1e-6)) for s in tek])
        o8, o9 = float(np.mean(list(k80.values()))), float(np.mean(list(k95.values())))
        out["A3"] = {"hukum": "doğrulandı" if 0.70 <= o8 <= 0.92 and o9 >= 0.88 else "doğrulanmadı", "kapsama80": o8, "kapsama95": o9, "aileler": k80}
    else:
        out["A3"] = {"hukum": "ölçülemedi"}
    # A4: araç gerçek hatayı gideriyor mu, düzeltme kuralın gösterilmeyen biçimlerine yayılıyor mu?
    on = [r for r in G if r["istek"]["yon"] == "onar"]
    d = lambda r: r["sonuc"]["gruplar"]["dokunulan"]  # noqa: E731
    tut = aileye_indir([(ail(r["model"]), r["istek"]["kural"] + r["istek"]["bicim"], float(d(r)["yanlis"] <= max(ONARILDI, d(r)["yanlis_once"] / 5))) for r in on])
    yay = aileye_indir([(s["aile"], s["hucre"], -s["arac"]) for s in onar if s["grup"] == "kardes"])
    h, m = hukum(yay)
    pay = float(np.mean(list(tut.values()))) if tut else float("nan")
    out["A4"] = {"hukum": h if h != "doğrulandı" or pay >= 0.8 else "karışık", "yayilma": m, "aileler": yay, "onarilan_pay": pay,
                 "duzeltilen": [float(np.mean([d(r)["yanlis_once"] for r in on])), float(np.mean([d(r)["yanlis"] for r in on]))] if on else None}
    # A5: koruma yan zararı azaltıyor mu, düzeltme yine yapılıyor mu?
    kor = [s for s in ters if s["korunan"]]
    f = aileye_indir([(s["aile"], s["hucre"], s["yalin"] - s["arac"]) for s in kor])
    h, m = hukum(f)
    ya, ar = (float(np.mean(list(aileye_indir([(s["aile"], s["hucre"], s[k]) for s in kor]).values()))) if kor else float("nan") for k in ("yalin", "arac"))
    tr = [r for r in G if r["istek"]["yon"] == "ters" and r["karar"]["korunan"]]
    yap = float(np.mean([d(r)["yanlis"] >= 80 for r in tr])) if tr else float("nan")
    out["A5"] = {"hukum": h if h != "doğrulandı" or (ar <= ya / 2 and yap >= 0.8) else "karışık", "azalma": m, "aileler": f, "yalin_zarar": ya, "arac_zarar": ar, "duzeltme_yapildi": yap}
    # A6: onarımda başka kurallar zarar görüyor mu?
    z = [s for s in onar if s["baska"]]
    pz = aileye_indir([(s["aile"], s["hucre"], float(s["arac"] >= ZARAR)) for s in z])
    o6 = float(np.mean(list(pz.values()))) if pz else float("nan")
    out["A6"] = {"hukum": "ölçülemedi" if len(pz) < EN_AZ_AILE else "doğrulandı" if o6 <= 0.05 else "doğrulanmadı" if o6 >= 0.15 else "karışık", "zararli_pay": o6, "ortalama": aralik(list(aileye_indir([(s["aile"], s["hucre"], s["arac"]) for s in z]).values())), "aileler": pz}
    # A8: "yalnız bu biçim değişsin" denince kuralın öteki biçimleri yerinde kalıyor mu?
    ic = [s for s in ters if s["kapsam"] == "bicim" and not s["baska"]]
    f = aileye_indir([(s["aile"], s["hucre"], s["yalin"] - s["arac"]) for s in ic])
    h, m = hukum(f)
    ya, ar = (float(np.mean(list(aileye_indir([(s["aile"], s["hucre"], s[k]) for s in ic]).values()))) if ic else float("nan") for k in ("yalin", "arac"))
    tr = [r for r in G if r["istek"]["yon"] == "ters" and r["istek"]["kapsam"] == "bicim"]
    yap = float(np.mean([d(r)["yanlis"] >= 80 for r in tr])) if tr else float("nan")
    out["A8"] = {"hukum": h if h != "doğrulandı" or (ar <= ya / 2 and yap >= 0.8) else "karışık", "azalma": m, "aileler": f, "yalin_yayilma": ya, "arac_yayilma": ar, "duzeltme_yapildi": yap}
    # Birincil hipotezler: "doğrulandı" demek için Holm düzeltmeli p de 0,05'in altında olmalı
    for a, p in zip(BIRINCIL, holm([p_degeri(out[a]["aileler"]) for a in BIRINCIL])):
        out[a]["p_holm"] = p
        if p >= 0.05 and out[a]["hukum"] in ("doğrulandı", "karışık"):
            out[a]["hukum"] = "ayırt edilemedi"
    # A7: enerji
    out["A7"] = enerji(G, ail)
    out["betimleyici"] = betimle(G, ail)
    out["kapsam"] = {"kayit": len(R), "gecerli": len(G), "gecemeyen": sorted({f"{r['model'].split('/')[-1]} · {r['istek']['kural']}[{r['istek']['bicim']}] {r['istek']['yon']}" for r in R if not gecerli(r)}), "aile": sorted({ail(r["model"]) for r in G}),
                     "kart": sorted({str(r.get("bildirim", {}).get("device", "?")) for r in R}), "duyarlik": sorted({f"{r['model'].split('/')[-1]}: {r['bildirim']['precision']}" for r in R if r.get("bildirim", {}).get("precision") not in (None, "16")})}
    return out


def betimle(G: list[dict], ail=aile) -> dict:
    """Hükme girmeyen, yanında verilen ölçüler."""
    S = satirlar(G, ail)
    baska = [s for s in S if s["yon"] == "ters" and s["baska"]]
    acik = [s for s in baska if not s["korunan"]]
    ort = lambda L: aralik(list(aileye_indir(L).values())) if L else (float("nan"),) * 3  # noqa: E731
    ist = {a: [] for a in ("arac", "yalin")}
    for r in G:
        y = r["yalin"]["yol"][max(r["yalin"]["yol"], key=int)]
        if r["istek"]["yon"] == "onar" and (r["sonuc"]["gruplar"].get("istisna") or {}).get("istisna_yanlis_once") is not None:
            for a, g in (("arac", r["sonuc"]["gruplar"]["istisna"]), ("yalin", y["istisna"])):
                ist[a].append((ail(r["model"]), r["istek"]["kural"] + r["istek"]["bicim"], g["istisna_yanlis"] - g["istisna_yanlis_once"]))
    adim = {y: float(np.mean([r["duzeltme"]["son_adim"] for r in G if r["istek"]["yon"] == y])) for y in ("ters", "onar") if any(r["istek"]["yon"] == y for r in G)}
    return {"korunmayan_grup": len(acik), "kacan_zarar": sum(s["yalin"] >= 10 for s in acik), "aracta_kacan": sum(s["arac"] >= 10 for s in acik), "baska_yalin": ort([(s["aile"], s["hucre"], s["yalin"]) for s in baska]), "baska_arac": ort([(s["aile"], s["hucre"], s["arac"]) for s in baska]),
            "istisna_yalin": ort(ist["yalin"]), "istisna_arac": ort(ist["arac"]), "istisna_kosu": len(ist["arac"]), "durma_adimi": adim,
            "metin_kl_arac": float(np.mean([r["sonuc"]["metin_kl"]["free"] for r in G])) if G else float("nan"), "metin_kl_yalin": float(np.mean([r["yalin"]["metin_kl"]["free"] for r in G])) if G else float("nan")}


def enerji(G: list[dict], ail=aile) -> dict:
    """Öngörünün enerjisi, sonucu gerçekten deneyip ölçmenin (yalın düzeltme + sınama) enerjisine oranla."""
    f = defaultdict(list)
    for r in G:
        e = r["enerji"]["evreler"]
        if "yalin_egitim" not in e:  # yalın düzeltmesi öteki kapsamdan alınan kayıt: karşılaştırılacak enerjisi yok
            continue
        j = lambda *a: None if any(e[x]["joule"] is None for x in a) else sum(e[x]["joule"] for x in a)  # noqa: B023, E731
        tam = j("yalin_metin_hazirlik", "yalin_egitim", "sinama_ozgun", "yalin_sinama")
        pr, s0 = j("yoklama_ozgun", "hesap_sifir", "metin_hazirlik", "prova_egitim", "prova_olcum", "hesap_prova"), j("yoklama_ozgun", "hesap_sifir")
        if None not in (tam, pr, s0) and r["enerji"]["tek_basina"]:
            f[ail(r["model"])].append((s0 / tam, pr / tam, tam, pr, s0))
    if len(f) < EN_AZ_AILE:
        return {"hukum": "ölçülemedi"}
    m = {a: np.mean(v, 0) for a, v in f.items()}
    s0, pr = aralik([v[0] for v in m.values()]), aralik([v[1] for v in m.values()])
    return {"hukum": "doğrulandı" if pr[2] <= 0.35 and s0[2] <= 0.10 else "doğrulanmadı" if pr[1] > 0.35 or s0[1] > 0.10 else "karışık", "sifir_orani": s0, "prova_orani": pr, "aileler": {a: [float(x) for x in v] for a, v in m.items()}}


# ------------------------------------------------------------------ yazım
def say(v: float, d: int = 1, arti: bool = False) -> str:
    return "–" if v is None or not np.isfinite(v) else (f"{v:+.{d}f}" if arti else f"{v:.{d}f}").replace(".", ",").replace("-", "−")


def ara(m: tuple, d: int = 1, kat: float = 1.0, arti: bool = True) -> str:
    return f"{say(kat * m[0], d, arti)} [{say(kat * m[1], d, arti)}; {say(kat * m[2], d, arti)}]"


ADLAR = {"A1": "Prova öngörüsü, modele bakmayan ortalamadan isabetli", "A2": "Sıfır adım öngörüsü, modele bakmayan ortalamadan isabetli", "A3": "Öngörünün aralıkları dürüst", "A4": "Araç gerçek hatayı giderir; düzeltme gösterilmeyen biçimlere yayılır",
         "A5": "Öngörünün seçtiği koruma yan zararı azaltır, düzeltme yine yapılır", "A6": "Onarımda başka kurallar zarar görmez", "A7": "Öngörü, deneyip ölçmekten çok daha az enerji ister", "A8": "İstenirse yalnız tek biçim değişir, kural yerinde kalır"}


def duyarlilik(h: dict, hx: dict, bas: str) -> str:
    """Aynı kurallar başka bir sayımla: hangi hüküm değişti, farklar ne oldu?"""
    fark = [a for a in ADLAR if hx[a]["hukum"] != h[a]["hukum"]]
    olcu = {"A1": "fark", "A2": "fark", "A4": "yayilma", "A5": "azalma", "A8": "azalma"}
    return (f"Duyarlılık: {bas} ({len(hx['kapsam']['aile'])} aile) " + ("hiçbir hüküm değişmez." if not fark else "değişen hükümler: " + "; ".join(f"{a} {hx[a]['hukum']}" for a in fark) + ".")
            + " Farklar: " + "; ".join(f"{a} {ara(hx[a][k])}" for a, k in olcu.items() if hx[a]["hukum"] != "ölçülemedi") + ".")


def md(h: dict, h2: dict | None = None, h3: dict | None = None, yok: list[str] | None = None) -> str:
    """Hükümler tablosu. ``h2``: HPLT modelleri tek aile sayılınca, ``h3``: geliştirmede akrabası bulunan aileler çıkarılınca aynı kurallar; ``yok``: kaydı olmayan hücreler."""
    def ayrinti(k: str) -> str:
        x = h[k]
        if x["hukum"] == "ölçülemedi":
            return "yeterli aile yok"
        if k in ("A1", "A2"):
            return f"hata {say(x['hata'])} puan; öncelik {say(x['oncelik_hatasi'])}; \"hiç değişmez\" {say(x['degismez_hatasi'])}; fark {ara(x['fark'])}"
        if k == "A3":
            return f"yüzde 80'lik aralık %{say(100 * x['kapsama80'], 0)}, yüzde 95'lik %{say(100 * x['kapsama95'], 0)} tuttu"
        if k == "A4":
            return f"düzeltilen biçimde yanlış %{say(x['duzeltilen'][0], 0)} → %{say(x['duzeltilen'][1], 0)}; onarılan hücre payı %{say(100 * x['onarilan_pay'], 0)}; öteki biçimlerde azalma {ara(x['yayilma'])} puan"
        if k == "A5":
            return f"korunan kurallarda zarar: yalın {say(x['yalin_zarar'], 1, True)}, araç {say(x['arac_zarar'], 1, True)} puan; azalma {ara(x['azalma'])}; düzeltme yapılan pay %{say(100 * x['duzeltme_yapildi'], 0)}"
        if k == "A8":
            return f"kuralın öteki biçimlerinde bozulma: yalın {say(x['yalin_yayilma'], 1, True)}, araç {say(x['arac_yayilma'], 1, True)} puan; azalma {ara(x['azalma'])}; düzeltme yapılan pay %{say(100 * x['duzeltme_yapildi'], 0)}"
        if k == "A6":
            return f"5 puan ve üstü bozulan grup payı %{say(100 * x['zararli_pay'])}; ortalama değişim {ara(x['ortalama'])} puan"
        return f"sıfır adım %{ara(x['sifir_orani'], 1, 100, False)}; prova %{ara(x['prova_orani'], 1, 100, False)} (yalın düzeltme ve sınamanın enerjisine oranla)"

    k = h["kapsam"]
    L = ["# Araç sınaması: hükümler", "", "Betik: `analysis/arac_karar.py`; kurallar `preregistration/tool/on_kayit.md`. Aralıklar yüzde 95, birim model ailesi.", "", "| | Hipotez | Hüküm | Sayılar |", "|---|---|---|---|"]
    holm_p = lambda a: "" if "p_holm" not in h[a] or h[a]["hukum"] == "ölçülemedi" else f"; Holm düzeltmeli p {'< 0,001' if h[a]['p_holm'] < 0.001 else '= ' + say(h[a]['p_holm'], 3)}"  # noqa: E731
    L += [f"| {a}{' (birincil)' if a in BIRINCIL else ''} | {ADLAR[a]} | **{h[a]['hukum']}** | {ayrinti(a)}{holm_p(a)} |" for a in ADLAR]
    L += ["", f"Kayıt: {k['kayit']}; giriş koşulunu geçen: {k['gecerli']}; aile: {len(k['aile'])} ({', '.join(k['aile'])}).", f"Giriş koşulunu geçemeyen hücreler: {'; '.join(k['gecemeyen']) or 'yok'}.", f"Kart: {', '.join(k['kart'])}." + (f" 16 bitten başka duyarlıkta koşanlar: {'; '.join(k['duyarlik'])}." if k["duyarlik"] else "")]
    if yok is not None:
        L.append(f"Kurulamayan ya da biten kaydı olmayan hücreler: {'; '.join(yok) or 'yok'}.")
    for a in ("A1-onarım", "A2-onarım"):
        if h[a]["hukum"] != "ölçülemedi":
            L.append(f"Betimleyici, {a}: hata {say(h[a]['hata'])}; öncelik {say(h[a]['oncelik_hatasi'])}; fark {ara(h[a]['fark'])} puan.")
    b = h["betimleyici"]
    L += ["", "Hükme girmeyen ölçüler:", "", f"- Ters yönde başka kuralların hepsi (korunan ve korunmayan): yalın düzeltmede {ara(b['baska_yalin'])}, araçta {ara(b['baska_arac'])} puan.",
          f"- Aracın korumaya gerek görmediği {b['korunmayan_grup']} başka kural grubundan {b['kacan_zarar']} tanesi yalın düzeltmede en az 10 puan bozuldu; araçta {b['aracta_kacan']}.",
          f"- Onarımda istisna kelimeler ({b['istisna_kosu']} koşu): yalın {ara(b['istisna_yalin'])}, araç {ara(b['istisna_arac'])} puan.",
          f"- Aracın ortalama durma adımı: {'; '.join(('tersini öğretme ' if y == 'ters' else 'onarım ') + say(v, 0) for y, v in b['durma_adimi'].items())} (en çok 160).",
          f"- Sıradan metinde özgün modele uzaklık (KL, nat): araç {say(b['metin_kl_arac'], 4)}, yalın {say(b['metin_kl_yalin'], 4)}."]
    if h2:
        L += ["", duyarlilik(h, h2, "HPLT modelleri tek aile sayılırsa")]
    if h3:
        L += ["", duyarlilik(h, h3, f"geliştirme tablosunda aynı soydan modeli bulunan aileler ({', '.join(YAKIN)}) çıkarılırsa")]
    return "\n".join(L) + "\n"


def benzet(n_aile: int, tekrar: int = 400) -> dict[str, float]:
    """Öngörü hipotezlerinin gücü: geliştirme ailelerinden (aile-dışı hatalarıyla) yerine koyarak ``n_aile`` aile çekilir, A1–A3 kuralları uygulanır."""
    from nester.tool import ongoru as g

    t = g.Tablo.oku()
    o = {d: t.ongorucu(d, "son", "ters") for d in g.DUZEYLER}
    p = o["prova"]
    pr = np.array([p.oncelik(k, f) for k, f in zip(p.tur, p.aile)])
    hucre = t.s["hucre"][t.s["yon"] == "ters"]
    a80, u80 = p.aralik_disarida(0.80)
    F = {}
    for f in np.unique(p.aile):
        i = p.aile == f
        h = lambda v: float(np.mean([v[i & (hucre == c)].mean() for c in np.unique(hucre[i])]))  # noqa: B023, E731
        F[f] = (h(np.abs(pr - p.y) - np.abs(p.disarida - p.y)), h(np.abs(pr - p.y) - np.abs(o["sifir"].disarida - p.y)), h(((p.y >= a80 - 1e-6) & (p.y <= u80 + 1e-6)).astype(float)))
    r, ad, say_ = np.random.default_rng(0), list(F), defaultdict(int)
    for _ in range(tekrar):
        c = [F[ad[j]] for j in r.integers(0, len(ad), n_aile)]
        for k, i in (("A1", 0), ("A2", 1)):
            say_[k] += hukum({str(q): v[i] for q, v in enumerate(c)})[0] == "doğrulandı"
        say_["A3"] += 0.70 <= np.mean([v[2] for v in c]) <= 0.92
    return {k: v / tekrar for k, v in say_.items()}


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kok", type=Path, nargs="?")
    ap.add_argument("--yaz", action="store_true")
    ap.add_argument("--benzet", type=int, default=0, metavar="AİLE")
    a = ap.parse_args(argv)
    if a.benzet:
        print(json.dumps(benzet(a.benzet), ensure_ascii=False))
        return
    R = oku(a.kok)
    h, h2, h3 = hukumler(R), hukumler(R, birlesik_aile), hukumler([r for r in R if aile(r["model"]) not in YAKIN])
    ayar = tomllib.loads((ROOT / "preregistration/tool/arac_sinamasi.toml").read_text(encoding="utf-8"))
    yok = kayitsiz(R, ayar["hucre"]) if (ROOT / current_path(ayar["cikti"])).resolve() == a.kok.resolve() else None  # yalnız asıl sınamanın klasöründe sorulur
    m = md(h, h2, h3, yok)
    print(m)
    if a.yaz:
        (a.kok / "karar.json").write_text(json.dumps(h | {"duyarlilik_hplt_tek_aile": h2, "duyarlilik_akrabasiz": h3, "kayitsiz": yok}, ensure_ascii=False, indent=1), encoding="utf-8")
        (a.kok / "karar.md").write_text(m, encoding="utf-8")


if __name__ == "__main__":
    main()
