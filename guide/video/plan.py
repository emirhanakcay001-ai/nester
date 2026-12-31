"""Filmin zaman planı: satırların ve kelimelerin anları, sahnelerin sınırları, geçişler ve 3B çekimlerin içindeki anlar. Hepsi seslendirmenin süresinden hesaplanır.

  python guide/video/plan.py             →  zaman.json
  python guide/video/plan.py --dil en    →  zaman_en.json: aynı sahneler ve satır başları, İngilizce okuyuşun sözleri ve kelime anları
"""
from __future__ import annotations

import json
import re
import sys
import wave
from pathlib import Path

B = Path(__file__).resolve().parent
sys.path.insert(0, str(B))
from metin import BOLUM, METIN  # noqa: E402

KARE, ON = 30, 2.0  # ilk satırdan önceki sessizlik (sn)
GECIS = {"kesik": 0.8, "erime": 0.6}  # geçiş türleri ve süreleri: bölüm başlarında neşter kesiği, aralarda erime
ARA = {"p4": 2.2, "a4": 2.1, "b3": 1.9, "c7": 1.9, "d4": 1.8, "e5": 2.0, "f9": 2.0, "g6": 1.9, "h7": 2.0, "i8": 2.0, "j3": 2.0, "k5": 2.4}  # bölüm sonlarında geçiş payı


def sade(s: str) -> str:
    return re.sub(r"[^a-zçğıöşüâîû0-9]", "", s.replace("I", "ı").replace("İ", "i").lower())


def sure(klasor: str, k: str) -> float | None:
    """Satırın okunuş süresi: ses dosyasından; dosya yoksa (depoya konmaz) seslendirmenin raporundan."""
    p, r = B / klasor / f"{k}.wav", B / klasor / "rapor.json"
    if p.is_file():
        with wave.open(str(p)) as w:
            return w.getnframes() / w.getframerate()
    return json.loads(r.read_text(encoding="utf-8")).get(k, {}).get("sure") if r.is_file() else None


def sureler() -> dict[str, float]:
    return {k: sure("voice", k) or len(m.split()) / 2.15 + 0.35 for k, m, _, _ in METIN}  # hiç ses yokken tahmin


def satirlar() -> dict[str, dict]:
    d, t, S = sureler(), ON, {}
    p = B / "voice/kelimeler.json"
    kel = json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}
    for k, m, _, ara in METIN:
        W = kel.get(k)
        if not W:  # kelimeler uzunluklarına göre dağıtılır
            ks = m.split()
            top, x, W = sum(len(w) + 2 for w in ks), 0.0, []
            for w in ks:
                g = (len(w) + 2) / top * d[k]
                W.append([w, x, x + g])
                x += g
        S[k] = {"bas": round(t, 3), "bit": round(t + d[k], 3), "metin": m, "kelime": [[w, round(t + a, 3), round(t + b, 3)] for w, a, b in W]}
        t += d[k] + max(ara, ARA.get(k, 0))
    return S


def plan() -> dict:
    S = satirlar()

    def soz(k: str, w: str, sira: int = 0) -> float:
        """k satırında w ile başlayan kelimenin söylendiği an."""
        L = [a for x, a, _ in S[k]["kelime"] if sade(x).startswith(sade(w))]
        if len(L) <= sira:
            raise SystemExit(f"{k}: '{w}' yok: {[x for x, _, _ in S[k]['kelime']]}")
        return L[sira]
    a, b = (lambda k: S[k]["bas"]), (lambda k: S[k]["bit"])
    son = b("l3") + 10.5
    K: list[dict] = []

    def kes(ad: str, bas: float, gecis: str = "erime", modul: str | None = None, /, **an) -> None:
        """Bir sahne: bir öncekinin bittiği yerde başlar. ``modul`` varsa 3B çekimdir; ``an``: çekimin içindeki anlar (film saatiyle)."""
        K.append({"ad": ad, "bas": round(bas * KARE) / KARE, "gecis": gecis, "modul": modul, "an": an})

    def bol(onceki: str, sonraki: str) -> float:
        """Bölüm sınırı: iki satırın arasındaki sessizliğin ilk yarısı; bölüm adı sessizlikte okunur."""
        return b(onceki) + 0.42 * (a(sonraki) - b(onceki))
    kes("yazim", 0.0)
    kes("acilis", b("p1") + 0.35, "erime", "acilis:kur", dokun=soz("p2", "dokunuş") + 0.10)
    kes("ucus", bol("p4", "a1"), "kesik", "ucus:kur", sayi=soz("a1", "sayılar"))
    kes("gergin", a("a3") - 0.45, "erime", "gergin:kur", cek=soz("a3", "bir", 1) - 0.1, birak=soz("a4", "oynatırsın") + 0.5)
    kes("soru", bol("a4", "b1"), "kesik")
    kes("tup", a("b3") - 0.35, "erime", "tup:kur", dol=soz("b3", "dilbilgisi") - 0.2)
    kes("cabem", bol("b3", "c1"), "kesik", "cabem_sahne:kur", gel=a("c1") - 0.1, ad=soz("c1", "çabem"), ikinci=soz("c3", "tane") - 0.1, ler=soz("c3", "çabemler") + 0.25, lar=soz("c3", "çabemlar") + 0.25, kural=soz("c4", "kuralı"))
    kes("kelimeler", a("c5") - 0.4)
    kes("diller", a("c6") - 0.4)
    kes("olcu", a("c7") - 0.45)
    kes("hedef", bol("c7", "d1"), "kesik")
    kes("muhur", a("d2") - 0.35, "erime", "muhur:kur", damla=soz("d2", "sonra") - 0.9, bas=soz("d2", "mühürlendi") + 0.15)
    kes("kura", a("d3") - 0.35, "erime", "kura:kur", sec=soz("d3", "mühürden") + 0.2)
    kes("kural", bol("d4", "e1"), "kesik", "domino:kural", yak=soz("e1", "yalnız"), bas=soz("e3", "devrildi") - 0.1)
    kes("onbes", a("e4") - 0.4)
    kes("egri", a("e5") - 0.45)
    kes("sizma", bol("e5", "f1"), "kesik", "domino:sizma", bas=soz("f2", "devrildi") - 0.15, alta=a("f4") - 0.2)
    kes("turkce", a("f5") - 0.45, "erime", "domino:turkce", bas=soz("f5", "birinin"), bas2=soz("f5", "öteki"))
    kes("dortlu", a("f6") - 0.45)
    kes("yon", a("f9") - 0.4)
    kes("rontgen", bol("f9", "g1"), "kesik")
    kes("tara", a("g2") - 0.6, "erime", "tahmin:tara", bas=soz("g2", "modele"), bit=b("g2") + 0.1, hay=a("g3") + 1.2)
    kes("hava", a("g4") - 0.45, "erime", "tahmin:hava", gun=soz("g4", "şurası") + 0.1, firt=soz("g4", "fırtına") - 0.3)
    kes("prova", a("g6") - 0.45)
    kes("kalkan", bol("g6", "h1"), "kesik", "domino:kalkan", or_=soz("h1", "kalkan") - 0.2, bas=a("h2") + 0.2, carp=soz("h2", "zararlı") + 0.3)
    kes("gemma", a("h3") - 0.5)
    kes("ayri", a("h7") - 0.45)
    kes("damga", bol("h7", "i1"), "kesik")
    kes("modeller", a("i2") - 0.4)
    kes("isabet", a("i3") - 0.45)
    kes("onarim", a("i4") - 0.45)
    kes("koruma", a("i5") - 0.45)
    kes("tekil", a("i6") - 0.45, "erime", "domino:tekil", don=soz("i6", "değişti") - 0.6, kal=soz("i6", "yerinde"), hay=soz("i6", "kendi"))
    kes("karne", a("i7") - 0.45)
    kes("capraz", a("i8") - 0.4)
    kes("enerji", bol("i8", "j1"), "kesik")
    kes("sinir", bol("j3", "k1"), "kesik")
    kes("acik", a("k5") - 0.45)
    kes("kapanis", bol("k5", "l1"), "kesik", "kapanis:kur", don=a("l3") - 1.3, ziplama=b("l3") + 0.25)
    C = []
    for i, s in enumerate(K):
        s["bit"] = K[i + 1]["bas"] if i + 1 < len(K) else round(son * KARE) / KARE
        if s["bit"] - s["bas"] < 1.5:
            raise SystemExit(f"{s['ad']} çok kısa: {s['bit'] - s['bas']:.2f} sn")
        modul, an = s.pop("modul"), s.pop("an")
        s["uc"] = bool(modul)
        if modul:  # çekim, iki ucundaki geçişleri de kapsar
            g0 = GECIS[s["gecis"]] / 2 if i else 0
            g1 = GECIS[K[i + 1]["gecis"]] / 2 if i + 1 < len(K) else 0
            t0, t1 = round((s["bas"] - g0) * KARE), round((s["bit"] + g1) * KARE)
            C.append({"ad": s["ad"], "modul": modul, "bas": round(t0 / KARE, 4), "bit": round(t1 / KARE, 4), "kare": t1 - t0, "an": {k: round(v - t0 / KARE, 3) for k, v in an.items()}})
    ilk: dict[str, str] = {}
    for k in S:
        ilk.setdefault(k[0], k)
    bolum = []
    for h, k in ilk.items():
        p = max((s for s in K if s["bas"] <= S[k]["bas"]), key=lambda s: s["bas"])
        bolum.append([h, BOLUM[h], p["bas"], S[k]["bas"]])
    return {"kare": KARE, "sure": round(son * KARE) / KARE, "gecis": GECIS, "satir": S, "kesit": K, "cekim": C, "bolum": bolum}


def baska_dil(dil: str) -> dict:
    """Aynı görüntülerin başka dildeki planı. Sahneler, çekimler ve satır başları Türkçe filmdekidir; sözler, bitişler ve kelime anları o dilin sesinden gelir."""
    P, M = plan(), __import__(f"metin_{dil}").METIN
    p = B / f"voice_{dil}/kelimeler.json"
    kel = json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}
    A = list(P["satir"])
    if [k for k, *_ in M] != A:
        raise SystemExit("satırlar tutmuyor")
    for i, (k, m, _, _) in enumerate(M):
        s = P["satir"][k]
        yer = (P["satir"][A[i + 1]]["bas"] if i + 1 < len(A) else s["bit"] + 3) - s["bas"]
        d = sure(f"voice_{dil}", k) or min(len(m.split()) / 2.45 + 0.2, yer - 0.3)  # hiç ses yokken tahmin
        if d > yer - 0.1:
            raise SystemExit(f"{k} yerine sığmıyor: {d:.2f} / {yer:.2f} sn")
        W = kel.get(k)
        if not W:
            ks, x, W = m.split(), 0.0, []
            top = sum(len(v) + 2 for v in ks)
            for v in ks:
                W.append([v, x, x + (len(v) + 2) / top * d])
                x = W[-1][2]
        P["satir"][k] = {"bas": s["bas"], "bit": round(s["bas"] + d, 3), "metin": m, "kelime": [[v, round(s["bas"] + a, 3), round(s["bas"] + b, 3)] for v, a, b in W]}
    return P


if __name__ == "__main__":
    if "--dil" in sys.argv:
        dil = sys.argv[sys.argv.index("--dil") + 1]
        (B / f"zaman_{dil}.json").write_text(json.dumps(baska_dil(dil), ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"yazıldı: zaman_{dil}.json")
        sys.exit()
    p = plan()
    (B / "zaman.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"film {p['sure'] / 60:.2f} dk, {len(p['kesit'])} sahne; 3B çekim {len(p['cekim'])} adet, {sum(c['kare'] for c in p['cekim'])} kare")
    if "-v" in sys.argv:
        for s in p["kesit"]:
            c = next((c for c in p["cekim"] if c["ad"] == s["ad"]), None)
            print(f"  {s['ad']:10s} {s['bas']:7.1f} → {s['bit']:7.1f} ({s['bit'] - s['bas']:4.1f} sn) {s['gecis']:6s} {'3B ' + str(c['an']) if c else ''}")
