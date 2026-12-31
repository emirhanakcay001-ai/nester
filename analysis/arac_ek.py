"""Aracın sınamasının model model dökümü. Betimleyicidir: hükümler ``analysis/arac_karar.py`` çıktısındadır; buradaki hiçbir sayı hüküm değiştirmez.

  python analysis/arac_ek.py results/tool-evaluation --yaz     →  ek.md, ek.json

Sonuçlar görüldükten sonra yazıldı. Hükümlerin baktığı satırları (aynı giriş koşulu, aynı gruplar) model model açar; ayrıca üç soruya bakar: öngörü kaç modelde
ortalamayı geçti, aralıklar nerede dar kaldı, aracın uçtan uca enerjisi yalın düzeltmeye göre ne kadar?
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]

import arac_karar as K  # noqa: E402

from nester.tool.rapor import KURAL, bicim_adi, grup_adi  # noqa: E402

say, ara = K.say, K.ara
ONGORU = ("yoklama_ozgun", "hesap_sifir", "metin_hazirlik", "prova_egitim", "prova_olcum", "hesap_prova")
DUZELTME = ("koruma_hazirlik", "egitim", "durma_olcum")


def ort(S: list[dict], f) -> dict[str, float]:
    """Model → ortalama (önce hücre içinde, sonra model içinde)."""
    return K.aileye_indir([(s["aile"], s["hucre"], float(f(s))) for s in S])


def dokum(R: list[dict]) -> dict:
    """Bütün betimleyici sayılar."""
    G = [r for r in R if K.gecerli(r)]
    S = K.satirlar(G, lambda m: m.split("/")[-1])
    ters = [s for s in S if s["yon"] == "ters" and s["kapsam"] == "kural"]
    kor, dar = [s for s in S if s["yon"] == "ters" and s["korunan"]], [s for s in S if s["kapsam"] == "bicim" and not s["baska"]]
    on = [r for r in G if r["istek"]["yon"] == "onar"]
    deg = lambda n, k: K.aileye_indir([(r["model"].split("/")[-1], r["istek"]["kural"] + r["istek"]["bicim"], r["sonuc"]["gruplar"][n][k]) for r in on if n in r["sonuc"]["gruplar"]])  # noqa: E731
    e = {k: ort(ters, lambda s, k=k: abs(s[k] - s["yalin"])) for k in ("oncelik", "sifir", "prova")}
    kap = {k: ort(ters, lambda s, k=k: s[f"alt{k}"] - 1e-6 <= s["yalin"] <= s[f"ust{k}"] + 1e-6) for k in ("80", "95")}
    en = {}
    for r in G:
        v = r["enerji"]["evreler"]
        if "yalin_egitim" in v and all(x["joule"] is not None for x in v.values()):
            j = lambda ad: sum(v[a]["joule"] for a in ad if a in v)  # noqa: B023, E731
            tam = j(("yalin_metin_hazirlik", "yalin_egitim", "sinama_ozgun", "yalin_sinama"))
            en.setdefault(r["model"].split("/")[-1], []).append((j(("yoklama_ozgun", "hesap_sifir")), j(ONGORU), tam, (j(ONGORU) + j(DUZELTME) + j(("sinama_ozgun", "sinama_sonra"))) / tam))
    en = {m: np.mean(x, 0).tolist() for m, x in en.items()}
    oo, os_, do, ds = deg("kardes", "yanlis_once"), deg("kardes", "yanlis"), deg("dokunulan", "yanlis_once"), deg("dokunulan", "yanlis")
    n = {r["model"].split("/")[-1]: r["bildirim"].get("n_params", 0) for r in G}
    M = sorted(n, key=n.get)
    y, a = ort(kor, lambda s: s["yalin"]), ort(kor, lambda s: s["arac"])
    yd, ad = ort(dar, lambda s: s["yalin"]), ort(dar, lambda s: s["arac"])
    kacan = [{"model": s["hucre"].split("|")[0], "duzeltme": f"{KURAL[s['hucre'].split('|')[1]]} {bicim_adi(*s['hucre'].split('|')[1:3])}" + (" (dar)" if s["kapsam"] == "bicim" else ""), "grup": grup_adi(s["hucre"].split("|")[1], s["grup"]), "yalin": s["yalin"], "arac": s["arac"], "olasilik": s["p_zarar"]}
             for s in S if s["yon"] == "ters" and s["baska"] and not s["korunan"] and s["yalin"] >= 10]
    ust, alt = [s["yalin"] - s["ust95"] for s in ters if s["yalin"] > s["ust95"] + 1e-6], [s["alt95"] - s["yalin"] for s in ters if s["yalin"] < s["alt95"] - 1e-6]
    return {"aralik_disi": {"grup": len(ters), "ustte": len(ust), "altta": len(alt), "iki_puandan_az": sum(x < 2 for x in ust + alt)}, "modeller": [{"model": m, "parametre": n[m], **{f"hata_{k}": e[k].get(m) for k in e}, "kapsama80": kap["80"].get(m), "kapsama95": kap["95"].get(m), "koruma_yalin": y.get(m), "koruma_arac": a.get(m), "dar_yalin": yd.get(m), "dar_arac": ad.get(m),
                          "onarim_once": do.get(m), "onarim_sonra": ds.get(m), "gosterilmeyen_once": oo.get(m), "gosterilmeyen_sonra": os_.get(m), **dict(zip(("sifir_joule", "prova_joule", "deneme_joule", "arac_orani"), en.get(m, [None] * 4)))} for m in M],
            "prova_iyi": sum(e["prova"][m] < e["oncelik"][m] for m in e["prova"]), "sifir_iyi": sum(e["sifir"][m] < e["oncelik"][m] for m in e["sifir"]), "model": len(e["prova"]),
            "ogretilen": K.hukumler(R)["A4"].get("duzeltilen"), "gosterilmeyen": [float(np.mean(list(oo.values()))), float(np.mean(list(os_.values())))], "giderilen_pay": K.aralik([1 - os_[m] / oo[m] for m in oo]), "arac_orani": K.aralik([v[3] for v in en.values()]),
            "sifir_joule": [min(v[0] for v in en.values()), max(v[0] for v in en.values())], "deneme_joule": [min(v[2] for v in en.values()), max(v[2] for v in en.values())], "kacan": kacan,
            "yuksek": {"sinir": 60.0, "adet": sum(s["yalin"] >= 60 for s in ters if s["baska"]), "ongoru": float(np.mean([s["prova"] for s in ters if s["baska"] and s["yalin"] >= 60])) if any(s["yalin"] >= 60 for s in ters if s["baska"]) else None,
                       "gercek": float(np.mean([s["yalin"] for s in ters if s["baska"] and s["yalin"] >= 60])) if any(s["yalin"] >= 60 for s in ters if s["baska"]) else None}}


def md(d: dict) -> str:
    s = lambda v, k=1, a=False: "–" if v is None else say(v, k, a)  # noqa: E731
    L = ["# Aracın sınaması: model model döküm (betimleyici)", "", "Betik: `analysis/arac_ek.py`; sonuçlar görüldükten sonra yazıldı, hüküm vermez. Hükümler: `karar.md`. Hata ve değişimler yanlış oranında puandır; önce hücre içinde, sonra model içinde ortalama.", "",
         "## Öngörü (tersini öğreten düzeltmeler)", "", "| Model | Parametre (milyar) | Modele bakmayan ortalama | Sıfır adım | Prova | Yüzde 80 / 95 aralığın kapsaması |", "|---|---|---|---|---|---|"]
    L += [f"| {m['model']} | {s(m['parametre'] / 1e9, 2)} | {s(m['hata_oncelik'])} | {s(m['hata_sifir'])} | {s(m['hata_prova'])} | %{s(100 * m['kapsama80'], 0)} / %{s(100 * m['kapsama95'], 0)} |" for m in d["modeller"] if m["hata_prova"] is not None]
    h, dis = d["yuksek"], d["aralik_disi"]
    L += ["", f"- Prova {d['prova_iyi']}/{d['model']} modelde, sıfır adım {d['sifir_iyi']}/{d['model']} modelde ortalamadan isabetli."]
    L.append(f"- Yüzde 95'lik aralığın dışında kalan: {dis['grup']} grubun {dis['ustte'] + dis['altta']} tanesi; {dis['ustte']} tanesinde bozulma öngörülen üst sınırı aştı, {dis['altta']} tanesinde alt sınırın altında kaldı. {dis['iki_puandan_az']} tanesi sınırı 2 puandan az aştı.")
    if h["adet"]:
        L.append(f"- Başka kurallarda en ağır bozulmalar olduğundan küçük öngörüldü: {s(h['sinir'], 0)} puan ve üstü bozulan {h['adet']} grupta öngörü ortalama {s(h['ongoru'])}, gerçekleşen {s(h['gercek'])} puan.")
    L += ["", "## Koruma ve dar kapsam (yalın düzeltme → araç)", "", "| Model | Korunan başka kurallar | \"Yalnız bu biçim\": kuralın geri kalanı |", "|---|---|---|"]
    cift = lambda a, b, art=True: "–" if a is None or b is None else f"{s(a, 1, art)} → {s(b, 1, art)}"  # noqa: E731
    L += [f"| {m['model']} | {cift(m['koruma_yalin'], m['koruma_arac'])} | {cift(m['dar_yalin'], m['dar_arac'])} |" for m in d["modeller"]]
    L += ["", "Aracın korumadığı hâlde yalın düzeltmede en az 10 puan bozulan gruplar:", "", "| Model | Düzeltme | Bozulan grup | Yalın | Araç | Öngörülen zarar olasılığı |", "|---|---|---|---|---|---|"]
    L += [f"| {k['model']} | {k['duzeltme']} | {k['grup']} | {s(k['yalin'], 1, True)} | {s(k['arac'], 1, True)} | %{s(100 * k['olasilik'], 0)} |" for k in d["kacan"]] or ["| – | – | – | – | – | – |"]
    L += ["", "## Onarım (yanlış oranı, %)", "", "| Model | Öğretilen biçim: önce → sonra | Hiç gösterilmeyen biçimler: önce → sonra |", "|---|---|---|"]
    L += [f"| {m['model']} | {cift(m['onarim_once'], m['onarim_sonra'], False)} | {cift(m['gosterilmeyen_once'], m['gosterilmeyen_sonra'], False)} |" for m in d["modeller"]]
    if d["ogretilen"]:
        L += ["", f"- Öğretilen biçimde yanlış oranı, bütün onarımların ortalaması: {s(d['ogretilen'][0])} → {s(d['ogretilen'][1])}."]
    L += [f"- Hiç gösterilmeyen biçimlerde yanlış oranı ortalama {s(d['gosterilmeyen'][0])} → {s(d['gosterilmeyen'][1])}; hatanın giderilen payı yüzde {ara(d['giderilen_pay'], 0, 100, False)}."]
    L += ["", "## Enerji (ekran kartı)", "", "| Model | Sıfır adım (J) | Prova (kJ) | Deneyip ölçmek (kJ) | Araç, uçtan uca / deneyip ölçmek |", "|---|---|---|---|---|"]
    L += [f"| {m['model']} | {s(m['sifir_joule'], 0)} | {s(m['prova_joule'] / 1000, 2)} | {s(m['deneme_joule'] / 1000, 2)} | {s(m['arac_orani'], 2)} |" for m in d["modeller"] if m["sifir_joule"] is not None]
    L += ["", f"- Aracın uçtan uca enerjisi (öngörü, koruma, düzeltme, durma yoklamaları ve sınama), koruma ve yoklama olmadan bir kez deneyip ölçmenin {ara(d['arac_orani'], 2, 1, False)} katı."]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kok", type=Path)
    ap.add_argument("--yaz", action="store_true")
    a = ap.parse_args(argv)
    d = dokum(K.oku(a.kok))
    print(md(d))
    if a.yaz:
        (a.kok / "ek.md").write_text(md(d), encoding="utf-8")
        (a.kok / "ek.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
