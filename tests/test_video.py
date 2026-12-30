"""Tanıtım filmi: anlatımda söylenen sayılar kayıtlardan okunan ``veri.json`` ile aynı mı, plan tutarlı mı, her sahnenin çizimi var mı?"""
import json
import re
import sys
from pathlib import Path

import pytest

V = Path(__file__).resolve().parents[1] / "anlatim/video"
sys.path.insert(0, str(V))

import metin  # noqa: E402
import metin_en  # noqa: E402
import plan  # noqa: E402
import seslendir  # noqa: E402

M = {k: m for k, m, _, _ in metin.METIN}
D = json.loads((V / "veri.json").read_text(encoding="utf-8"))


def okunus(x: float, n: int = 0) -> str:
    """Sayının metindeki okunuşu: 6.2 → altı virgül iki; 11.5 → on bir buçuk."""
    t, _, o = f"{abs(round(x, n)):.{n}f}".partition(".")
    return " ".join(seslendir.duz(f"{t},{o}" if n else t))


def soylenir(satir: str, *sayilar: str) -> None:
    s = " ".join(seslendir.duz(M[satir]))
    for x in sayilar:
        assert re.search(rf"\b{x}", s), f"{satir}: '{x}' geçmiyor: {M[satir]}"


def test_deney_sayilari():
    d = D["deney"]
    assert len(d["d1"]) == 15 and all(v >= d["d1_esik"] for _, v in d["d1"])
    soylenir("e4", "on beş", okunus(d["goz"]["aynı|aynı"][0]))
    en_es = [u for _, u, _ in d["d5"]]
    soylenir("f3", "dört", okunus(min(en_es)), okunus(max(en_es)))
    assert all(u > v for _, u, v in d["d5"])  # f9: tersinden hep daha güçlü
    soylenir("f7", okunus(d["goz"]["aynı|başka"][0]), okunus(d["goz"]["başka|aynı"][0]))
    soylenir("f8", okunus(d["goz"]["başka|başka"][0]), "karışık")
    assert dict(D["hukum"])["D7"] == "karışık" and d["d7"][3:] == [6, 21]


def test_arac_sayilari():
    a, o = D["arac"], D["ongoru"]["grup"]["hu_harmony"]
    soylenir("h4", okunus(o["prova"][0]))
    assert 48 < o["yalin"] < 50 and o["yalin"] > o["prova"][0]  # "elli puana yakın"; boyunu küçük söylemişti
    soylenir("h6", okunus(o["arac"]))
    assert o["arac"] < 0 and D["ongoru"]["ogretilen"]["arac"] > 95  # Türkçedeki değişiklik yine yapıldı
    soylenir("i2", okunus(len(a["aile"])), okunus(a["kayit"]))
    soylenir("i3", okunus(a["a1"][0], 1), okunus(a["a1"][1], 1), okunus(len(a["aile"])))
    assert all(a["hata"]["prova"][k] < a["hata"]["oncelik"][k] for k in a["aile"])
    soylenir("i4", okunus(a["a4"][0]), okunus(a["a4_gosterilmeyen"][0]), okunus(a["a4_gosterilmeyen"][1]))
    assert a["a4"][1] < 1
    soylenir("i5", okunus(a["a5"][0]), okunus(a["a5"][1]))
    assert a["a5"][1] < 0 and abs(a["a8"][1]) < 1
    h = [x for k, x in D["hukum"] if k.startswith("A")]
    assert (h.count("doğrulandı"), h.count("doğrulanmadı")) == (7, 1)
    soylenir("i7", "sekiz", "yedisi", "yüzde doksan beş", okunus(a["a3"][1]), "seksen sekiz")
    soylenir("i8", okunus(len(D["capraz"])))


def test_enerji_ve_sinirlar():
    a = D["arac"]
    assert round(100 / a["a7"][0]) == 40 and round(100 / a["a7"][1]) == 4 and 1 < a["uctan_uca"] < 1.2
    soylenir("j2", "kırkta biri", "dörtte biri")
    assert max(D["parametre"].values()) < 5e9
    soylenir("k2", "altı", "en çok beş milyar", "tek bir")
    assert len(D["kelime"]) == 6
    soylenir("c6", "beş dilde altı kural")
    npz = V.parents[1] / "nester/arac/ongoru_tablosu.npz"
    np = pytest.importorskip("numpy")
    with np.load(npz, allow_pickle=False) as t:
        assert len(set(t["hucre"].tolist())) == len(D["gecmis"]) == 123 and len(set(t["aile"].tolist())) == 13
    soylenir("g3", "yüz yirmi üç")


def test_metin_duzgun():
    assert len(M) == len(metin.METIN) and {k[0] for k in M} == set(metin.BOLUM)
    for k, m, soylenen, ara in metin.METIN:
        assert ara >= 0 and not re.search(r"\s\s", m), k
        assert soylenen is None or len(soylenen.split()) == len(m.split()), k  # kelime anları tek tek eşlenir
        assert not re.search(r"\d{2,}", soylenen or m), k  # sayılar okunduğu gibi yazılır


def test_her_sahnenin_cizimi_var():
    ad = set(re.findall(r'kes\("(\w+)"', (V / "plan.py").read_text(encoding="utf-8")))
    js = "\n".join(p.read_text(encoding="utf-8") for p in sorted((V / "film").glob("sahneler*.js")))
    assert ad == set(re.findall(r"^sahne\('(\w+)'", js, re.M))
    # sahnelerin aradığı her kelime, metnin o satırında geçer
    for k, w, n in re.findall(r"W\('(\w\d)', '([^']+)'(?:, (\d))?\)", js):
        L = [x for x in M[k].split() if plan.sade(x).startswith(plan.sade(w))]
        assert len(L) > int(n or 0), f"{k}: '{w}'"


def test_plan_tutarli():
    p = plan.plan()
    S, K, C = list(p["satir"].values()), p["kesit"], p["cekim"]
    assert all(a["bit"] < b["bas"] for a, b in zip(S, S[1:]))
    assert all(a["bit"] == b["bas"] for a, b in zip(K, K[1:])) and K[0]["bas"] == 0 and K[-1]["bit"] == p["sure"]
    assert all(0 <= x <= c["kare"] / p["kare"] for c in C for x in c["an"].values())
    for s in S:
        assert " ".join(w for w, _, _ in s["kelime"]) == s["metin"]
        assert all(s["bas"] - 0.01 <= a <= b <= s["bit"] + 0.3 for _, a, b in s["kelime"])


def test_altyazi():
    import birlestir

    p = plan.plan()
    s = birlestir.altyazi(p)
    yazi = " ".join(x for x in s.splitlines() if x and "-->" not in x and not x.isdigit())
    assert yazi == " ".join(M.values())
    an = [[sum(float(v) * k for v, k in zip(t.replace(",", ".").split(":"), (3600, 60, 1))) for t in x.split(" --> ")] for x in s.splitlines() if "-->" in x]
    assert all(a < b for a, b in an) and all(p1[1] <= p2[0] for p1, p2 in zip(an, an[1:]))
    assert max(len(x) for x in s.splitlines() if "-->" not in x) <= 46


# ------------------------------------------------------------------ İngilizce sürüm
ME = {k: m for k, m, _, _ in metin_en.METIN}
SOZ = json.loads((V / "film/soz_en.json").read_text(encoding="utf-8"))


def said(satir: str, *parca) -> None:
    s = " ".join(seslendir.duz_en(ME[satir]))
    for x in parca:
        x = " ".join(seslendir.duz_en(x if isinstance(x, str) else seslendir.number(round(abs(x)))))
        assert x in s, f"{satir}: '{x}' geçmiyor: {ME[satir]}"


def test_ingilizce_sayilar():
    d, a, o = D["deney"], D["arac"], D["ongoru"]["grup"]["hu_harmony"]
    en_es = [u for _, u, _ in d["d5"]]
    said("c6", "six rules in five languages")
    said("e4", 15, d["goz"]["aynı|aynı"][0])
    said("f3", "four models", min(en_es), max(en_es))
    said("f7", d["goz"]["aynı|başka"][0], d["goz"]["başka|aynı"][0])
    said("f8", d["goz"]["başka|başka"][0], "mixed")
    said("g3", len(D["gecmis"]))
    said("h4", o["prova"][0])
    said("h6", o["arac"])
    said("i2", len(a["aile"]), a["kayit"])
    said("i3", f"{a['a1'][0]:.1f}", f"{a['a1'][1]:.1f}", len(a["aile"]))
    said("i4", a["a4"][0], a["a4_gosterilmeyen"][0], a["a4_gosterilmeyen"][1])
    said("i5", a["a5"][0], a["a5"][1])
    said("i7", "seven of eight", 95, a["a3"][1], 88)
    said("i8", seslendir.number(len(D["capraz"])).removeprefix("one "))  # "the hundred and twenty numbers"
    said("j2", "one fortieth", "one quarter")
    said("k2", "six", "up to five billion", "one method")


def test_ingilizce_metin_ve_sozluk():
    assert [k for k, *_ in metin_en.METIN] == [k for k, *_ in metin.METIN] and set(metin_en.BOLUM) == set(metin.BOLUM)
    for k, m, soylenen, _ in metin_en.METIN:
        assert soylenen is None or len(soylenen.split()) == len(m.split()), k
        assert not re.search(r"\d{2,}|[ğışİĞ]", m), k
    js = "\n".join(p.read_text(encoding="utf-8") for p in sorted((V / "film").glob("sahneler*.js")))
    aranan = {f"{k} {w}{'#' + n if n and n != '0' else ''}" for k, w, n in re.findall(r"W\('(\w\d)', '([^']+)'(?:, (\d))?\)", js)}
    assert not aranan - set(SOZ["an"])
    yalin = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())  # noqa: E731
    for k, w in SOZ["an"].items():
        w, _, n = w.partition("#")
        assert len([x for x in ME[k.split()[0]].split() if yalin(x).startswith(w)]) > int(n or 0), f"{k}: '{w}'"
    izinli = {"NEŞTER", "Çabem", "Emirhan Akçay"}  # özel adlar
    assert not [y for y in SOZ["yazi"].values() if re.search(r"[ğışĞİŞçÇ]", y) and y not in izinli and not re.fullmatch(r"[aıoueiöü ]+", y)]


def test_ingilizce_plan():
    tr, en = plan.plan(), plan.baska_dil("en")
    assert tr["kesit"] == en["kesit"] and tr["cekim"] == en["cekim"] and tr["sure"] == en["sure"]
    S = list(en["satir"].values())
    assert [s["bas"] for s in S] == [s["bas"] for s in tr["satir"].values()] and all(a["bit"] < b["bas"] for a, b in zip(S, S[1:]))
    assert all(" ".join(w for w, _, _ in s["kelime"]) == s["metin"] for s in S)
