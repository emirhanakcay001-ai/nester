"""K13'ün başlık sayıları tek sayfada (geliştirme; keşif).  python analysis/k13_ozet.py results/dev   →  <kök>/k13_ozet.md, k13_ozet.json

Beş soru: öngörü ne kadar isabetli; koruma zararı ne kadar azaltıyor; "yalnız bu biçim" denince kural yerinde kalıyor mu; tek biçimi onarmak kuralı ne kadar
onarıyor; korunan istisnalar öteki istisnaları da kurtarıyor mu? Karşılaştırmalar eşlidir: aynı model, aynı kelimeler, aynı tohum; yalnız tarif değişir.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]

import doz  # noqa: E402
from k13_koruma import hucre, zararli  # noqa: E402
from k13_onarim import ozyukleme  # noqa: E402

SECILEN = "tek4z"  # aracın koruma tarifi (nester/tool/akis.py::KORUMALI ile aynı ayarlar)
KORUMA = ("k13_exceptions_excluded", "k13_protection2", "k13_protection_mac")  # istisnasiz: aracın son hâli; havuzda istisna kelime yok
ONARIM = ("k13_repair2", "k13_repair_rule", "k13_repair")  # istisna koruması kapalı; aynı hücre birden çok klasörde ise ilk klasörünki alınır
ISTISNA = ("k13_exceptions2", "k13_exceptions")  # istisna listesinin yarısı da korunanlara katıldı
n_ = lambda v, d=1, arti=True: "–" if v is None or not np.isfinite(v) else (f"{v:+.{d}f}" if arti else f"{v:.{d}f}").replace(".", ",").replace("-", "−")  # noqa: E731


def topla(kok: Path, klasorler, yon: str) -> dict[tuple, dict[str, dict]]:
    """(model, kural, biçim) → tarif → özet."""
    out: dict[tuple, dict[str, dict]] = {}
    for k in klasorler:
        for p in sorted((kok / k).glob("*/*.json")):
            if p.with_suffix(".npz").exists() and (h := hucre(p)) and h["yon"] == yon:
                out.setdefault((h["model"], h["kural"], h["bicim"]), {}).setdefault(h["tarif"], h)
    return out


def ort(v: list[float], a: list[str]) -> dict:
    """Aile kümeli ortalama ve aralık."""
    m = [(x, f) for x, f in zip(v, a) if x is not None and np.isfinite(x)]
    if len({f for _, f in m}) < 2:
        return {"ort": float(np.mean([x for x, _ in m])) if m else None, "alt": None, "ust": None, "hucre": len(m), "aile": len({f for _, f in m})}
    o, al, us = ozyukleme([x for x, _ in m], [f for _, f in m])
    return {"ort": o, "alt": al, "ust": us, "hucre": len(m), "aile": len({f for _, f in m})}


def yaz(o: dict, d: int = 1, kat: float = 1.0) -> str:
    a = "" if o["alt"] is None else f" [{n_(kat * o['alt'], d)}; {n_(kat * o['ust'], d)}]"
    return f"{n_(None if o['ort'] is None else kat * o['ort'], d)}{a} ({o['hucre']} hücre, {o['aile']} aile)"


def koruma(kok: Path) -> tuple[list[str], dict]:
    H = {k: v for k, v in topla(kok, KORUMA, "ters").items() if {"yalin", SECILEN} <= set(v)}
    L, S = ["| Model | Düzeltilen | En çok bozulan başka kural | Korumasız | Korumalı | Başka kurallar, ortalama: korumasız → korumalı | Düzeltilen biçimde J: korumasız → korumalı |", "|---|---|---|---|---|---|---|"], []
    for (m, k, b), v in sorted(H.items()):
        y, t = v["yalin"], v[SECILEN]
        z = zararli(y)
        en = max(z, key=lambda n: y["gruplar"][n]["yol"][-1])
        g = lambda h, n: h["gruplar"][n]["yol"][-1]  # noqa: E731
        r = {"aile": doz.family(m), "en_yalin": g(y, en), "en_koruma": g(t, en), "en_kotu_koruma": max(g(t, n) for n in z), "ort_yalin": float(np.mean([g(y, n) for n in z])), "ort_koruma": float(np.mean([g(t, n) for n in z])), "j_yalin": y["dokunulan_j"][160], "j_koruma": t["dokunulan_j"][160],
             "yolda_yalin": max(max(y["gruplar"][n]["yol"]) for n in z), "yolda_koruma": max(max(t["gruplar"][n]["yol"]) for n in z)}
        S.append(r)
        L.append(f"| {m} | {k}[{b}] | {en} | {n_(r['en_yalin'])} | {n_(r['en_koruma'])} | {n_(r['ort_yalin'])} → {n_(r['ort_koruma'])} | {n_(r['j_yalin'], 2)} → {n_(r['j_koruma'], 2)} |")
    a = [s["aile"] for s in S]
    return L, {k: ort([s[k] for s in S], a) for k in ("en_yalin", "en_koruma", "en_kotu_koruma", "ort_yalin", "ort_koruma", "yolda_yalin", "yolda_koruma", "j_yalin", "j_koruma")} if S else {}


def kapsam(kok: Path) -> tuple[list[str], dict]:
    D = {k: v for k, v in topla(kok, ("k13_scope",), "ters").items() if SECILEN in v}
    G = topla(kok, (*KORUMA, "k13_protection", "k13_scope"), "ters")
    L, S = ["| Model | Düzeltilen | Kuralın öteki biçimleri: korumasız → yalnız bu biçim | Gerçek kelimeler | Düzeltilen biçimde J |", "|---|---|---|---|---|"], []
    for k, v in sorted(D.items()):
        y, t = G.get(k, {}).get("yalin"), v[SECILEN]
        if y is None:
            continue
        g = lambda h, n: h["gruplar"][n]["yol"][-1]  # noqa: E731
        S.append({"aile": doz.family(k[0]), "yalin": g(y, "kardes"), "dar": g(t, "kardes"), "j": t["dokunulan_j"][160]})
        L.append(f"| {k[0]} | {k[1]}[{k[2]}] | {n_(g(y, 'kardes'))} → {n_(g(t, 'kardes'))} | {n_(g(y, 'gercek'))} → {n_(g(t, 'gercek'))} | {n_(t['dokunulan_j'][160], 2)} |")
    a = [s["aile"] for s in S]
    return L, {k: ort([s[k] for s in S], a) for k in ("yalin", "dar", "j")} if S else {}


def _onar_satir(m: str, h: dict) -> dict:
    """Bir onarım hücresinin tek tarifteki sayıları."""
    g, z = h["gruplar"], zararli(h)
    i, kr, son = g.get("istisna", {}), g.get("korunan-istisna", {}), [g[n]["yol"][-1] for n in z]
    fark = lambda x: x["istisna_son"] - x["istisna_once"] if x.get("istisna_once") is not None else None  # noqa: E731
    return {"aile": doz.family(m), "kardes_once": g["kardes"]["once"], "kardes": g["kardes"]["yol"][-1], "giderilen": -g["kardes"]["yol"][-1] / g["kardes"]["once"] if g["kardes"]["once"] >= 3 else None, "gercek_once": g["gercek"]["once"], "gercek": g["gercek"]["yol"][-1],
            "istisna": fark(i), "istisna_once": i.get("istisna_once"), "korunan": fark(kr), "baska": float(np.mean(son)) if son else None, "zararli": sum(x >= 5 for x in son), "grup": len(son), "j": h["dokunulan_j"][160], "tohum": h["tohum"]}


def onarim(kok: Path) -> tuple[list[str], dict]:
    """Gerçek hataların onarımı: korumasız, korumalı (aracın hâli) ve ayrıca istisna listesiyle."""
    A, B = topla(kok, ONARIM, "onar"), topla(kok, ISTISNA, "onar")
    hepsi = {k: {"yalin": (A.get(k, {}) | {}).get("yalin") or B.get(k, {}).get("yalin"), "korumali": A.get(k, {}).get(SECILEN), "liste": B.get(k, {}).get(SECILEN)} for k in {*A, *B}}
    L = ["| Model | Düzeltilen | Tarif (tohum) | Düzeltilen J | Öteki biçimler % | Gerçek kelimeler % | İstisnalar: hiç görülmeyen (puan) | İstisnalar: listede (puan) | Başka kurallar, ortalama (puan) | ≥5 puan bozulan başka grup |", "|---|---|---|---|---|---|---|---|---|---|"]
    S: dict[str, list[dict]] = {}
    ad = {"yalin": "korumasız", "korumali": "korumalı", "liste": "korumalı + istisna listesi"}
    for k, v in sorted(hepsi.items()):
        if v["yalin"] is None:
            continue
        for t in ad:
            if v[t] is None:
                continue
            r = _onar_satir(k[0], v[t])
            S.setdefault(t, []).append(r)
            for es in ("korumali", "liste"):  # eşli karşılaştırma: yalnız o tarifle de koşan hücreler
                if v[es] is not None and t in ("yalin", es):
                    S.setdefault(f"{t}|{es}", []).append(r)
            o_ = lambda a_, b_: f"{n_(r[a_], 0, False)} → {n_(r[a_] + r[b_], 0, False)}"  # noqa: B023, E731
            L.append(f"| {k[0]} | {k[1]}[{k[2]}] | {ad[t]} ({r['tohum']}) | {n_(r['j'], 2)} | {o_('kardes_once', 'kardes')} | {o_('gercek_once', 'gercek')} | {n_(r['istisna'], 0)} | {n_(r['korunan'], 0) if t == 'liste' else '–'} | {n_(r['baska'])} | {r['zararli']}/{r['grup']} |")
    out = {}
    for t, R in S.items():
        a = [r["aile"] for r in R]
        out[t] = {k: ort([r[k] for r in R], a) for k in ("kardes", "giderilen", "gercek", "istisna", "korunan", "baska")} | {"zararli": sum(r["zararli"] for r in R), "grup": sum(r["grup"] for r in R)}
    return L, out


def liste_etkisi(kok: Path) -> tuple[list[str], list[dict]]:
    """Havuza istisna listesi katmak, listede olmayan istisnalara ne yapıyor? Aynı hücre, aynı tohum; tek fark liste."""
    cift = [(kok / "k13_protection2", kok / "k13_exceptions_excluded"), (kok / "k13_exceptions2", kok / "k13_repair_rule"), (kok / "k13_exceptions", kok / "k13_repair2")]
    L, S = ["| Model | Düzeltilen | Tohum | İstisna grubu (hiç görülmeyen kelimeler) | Korumasız | Koruma, listesiz | Koruma + liste |", "|---|---|---|---|---|---|---|"], []
    for var, yok in cift:
        for p in sorted((yok / "single4z").glob("*.json")):
            q, y = var / "single4z" / p.name, next((x / "plain" / p.name for x in (var, yok, kok / "k13_repair2", kok / "k13_protection2") if (x / "plain" / p.name).exists()), None)
            if not q.exists() or y is None:
                continue
            h = {t: json.loads(f.read_text()) for t, f in (("yalin", y), ("yok", p), ("var", q))}
            Z = {t: np.load(f.with_suffix(".npz")) for t, f in (("yalin", y), ("yok", p), ("var", q))}
            for s in sorted(set.intersection(*[set(x["seeds"]) for x in h.values()]), key=int):
                for g in [n for n in h["yok"]["panels"] if n.startswith("istisna") and n in h["var"]["panels"] and n in h["yalin"]["panels"]]:
                    e = {}
                    for t in h:
                        P = h[t]["panels"][g]
                        yy, m = np.array(P["y"], bool), np.array(P["istisna"], bool)
                        w = lambda S: 100 * float(((S > 0) != yy[:, None])[m].mean())  # noqa: B023, E731
                        e[t], once = w(Z[t][f"s{s}|t160|{g}"]) - w(Z[t][f"base|{g}"]), w(Z[t][f"base|{g}"])
                    if once <= 50:
                        S.append({"model": h["yok"]["model"].split("/")[-1], "aile": doz.family(h["yok"]["model"]), "hucre": f"{h['yok']['task']}[{h['yok']['dokun']}] {h['yok']['yon']}", "grup": g, "tohum": int(s), **e})
                        L.append(f"| {S[-1]['model']} | {S[-1]['hucre']} | {s} | {g} | {n_(e['yalin'], 0)} | {n_(e['yok'], 0)} | {n_(e['var'], 0)} |")
    return L, S


def main() -> None:
    kok = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "results" / "dev")
    kl, ks = koruma(kok)
    al, as_ = kapsam(kok)
    ol, os_ = onarim(kok)
    ll, ls = liste_etkisi(kok)
    L = ["# K13 özeti: aracın geliştirme koşuları", "", "Betik: `analysis/k13_ozet.py`. Hepsi keşiftir. Değişimler yanlış oranında puan; aralıklar aile kümeli yüzde 95. Öngörünün sınaması ayrı sayfadadır: `k13_forecast/sina.md`, `k13_forecast/secim.md`.", "", "## 1. Koruma: başka kurallara sızma", ""]
    if ks:
        L += [f"- En çok bozulan başka kural, sonda: korumasız {yaz(ks['en_yalin'])}; aynı kural korumalı düzeltmede {yaz(ks['en_koruma'])}.", f"- Korumalı düzeltmede en kötü grup, sonda: {yaz(ks['en_kotu_koruma'])}.", f"- Başka kuralların ortalaması, sonda: korumasız {yaz(ks['ort_yalin'])}; korumalı {yaz(ks['ort_koruma'])}.",
              f"- Yol boyunca en kötü an: korumasız {yaz(ks['yolda_yalin'])}; korumalı {yaz(ks['yolda_koruma'])}.", f"- Düzeltilen biçimde J: korumasız {yaz(ks['j_yalin'], 2)}; korumalı {yaz(ks['j_koruma'], 2)}.", "", *kl]
    L += ["", "## 2. Kapsam: \"yalnız bu biçim değişsin\"", ""]
    if as_:
        L += [f"- Kuralın öteki biçimleri, sonda: korumasız {yaz(as_['yalin'])}; dar kapsamda {yaz(as_['dar'])}. Düzeltilen biçimde J: {yaz(as_['j'], 2)}.", "", *al]
    L += ["", "## 3. Onarım: modelin gerçek hataları", ""]
    for t, ad in (("yalin", "Korumasız, bütün hücreler"), ("yalin|korumali", "Korumasız, korumalısı da koşan hücreler"), ("korumali|korumali", "Korumalı, aynı hücreler")):
        if t in os_:
            o = os_[t]
            L.append(f"- **{ad}.** Hiç gösterilmeyen biçimler: {yaz(o['kardes'])}; giderilen hata payı %{yaz(o['giderilen'], 0, 100)}; gerçek kelimeler {yaz(o['gercek'])}; başka kurallar {yaz(o['baska'])}, en az 5 puan bozulan grup {o['zararli']}/{o['grup']}; hiç görülmeyen istisnalar {yaz(o['istisna'])}.")
    L += ["", *ol, "", "## 4. İstisna listesini korumak", "", "Listenin yarısı korunanlara katıldı, öteki yarısı yalnız ölçüldü. Aynı hücre, aynı tohum; tek fark liste. Gruplar kısadır (7–12 kelime).", ""]
    if ls:
        gm = lambda k: float(np.mean([s[k] for s in ls]))  # noqa: E731
        L += [f"- Listede olmayan istisnalarda ortalama değişim ({len(ls)} karşılaştırma): korumasız {n_(gm('yalin'))}, listesiz koruma {n_(gm('yok'))}, listeyle {n_(gm('var'))} puan." + (f" Listedekilerde, listeyle: {yaz(os_['liste|liste']['korunan'])}." if "liste|liste" in os_ and os_["liste|liste"]["korunan"]["hucre"] else "")]
        kural = lambda s: s["grup"][8:] or s["hucre"].split("[")[0]  # noqa: E731 — istisnaların ait olduğu kural
        for k in sorted({kural(s) for s in ls}):
            Q = [s for s in ls if kural(s) == k]
            L.append(f"  - {k} ({len(Q)}): korumasız {n_(float(np.mean([s['yalin'] for s in Q])))}, listesiz {n_(float(np.mean([s['yok'] for s in Q])))}, listeyle {n_(float(np.mean([s['var'] for s in Q])))}.")
        L += ["", *ll]
    m = "\n".join(L) + "\n"
    (kok / "k13_ozet.md").write_text(m, encoding="utf-8")
    (kok / "k13_ozet.json").write_text(json.dumps({"koruma": ks, "kapsam": as_, "onarim": os_, "liste": ls}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(m)


if __name__ == "__main__":
    main()
