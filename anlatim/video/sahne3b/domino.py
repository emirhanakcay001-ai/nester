"""Domino çekimleri: kural içinde yayılma, başka dile sızma, masanın altındaki kökler, Türkçe–Macarca, kalkan."""
from masa import *
from ortak import *
from tahmin import HU, TR, isiklar

EN = [("are", "is"), ("were", "was"), ("have", "has"), ("do", "does"), ("need", "needs"), ("seem", "seems")]
ESS = [("son", "es"), ("eran", "era"), ("tienen", "tiene"), ("están", "está"), ("van", "va"), ("pueden", "puede")]
ESC = [("nuevo", "nueva"), ("bueno", "buena"), ("alto", "alta"), ("bajo", "baja")]
X2 = 11.5  # ikinci dilin ilk taşı


def _sahne(ad: str, sure: float, parilti: float = 0.5) -> Cekim:
    return Cekim(ad, sure, ornek=48, dunya=(0.006, 0.011, 0.03), dunya_guc=1.0, parilti=parilti, esik=0.88)


def _alt(n: int, x0: float) -> list[tuple]:
    return [(x0 + i * ARALIK + KAL / 2, 0, -0.34) for i in range(n)]


def _kamera(c: Cekim, mm, f, y_, b_, odak=None) -> None:
    c.kamera(mm, f)
    c.cek(lambda t: yol(y_, t), lambda t: yol(b_, t))
    c.deger(c.k.data.dof, lambda t: (Vector(yol(y_, t)) - Vector(yol(odak or b_, t))).length, "focus_distance")


def kural(sure: float = 17.0, bas: float = 11.5, yak: float = 5.0) -> Cekim:
    """Tek biçim itilir, kuralın öteki biçimleri de devrilir. ``yak``: ilk taşa yaklaşılan an."""
    from nester import nester

    c = _sahne("kural", sure)
    en = Taslar(c, EN, (0, 0), "mavi")
    masa(c, -3.4, 19)
    isiklar(c)
    en.devir(bas)
    # neşterin ucu ilk taşa hafifçe dokunur
    n = nester(c)
    n.scale, n.rotation_mode = (0.55,) * 3, "XYZ"
    gel, git = (lambda t: 1 - yumusak(ara(t, bas - 2.6, bas - 0.2))), (lambda t: gir(ara(t, bas + 0.3, bas + 1.7)))
    c.sur(n, konum=lambda t: (-0.03 - 2.6 * gel(t) + 0.16 * yumusak(ara(t, bas - 0.05, bas + 0.16)) - 4.5 * git(t), -0.02 - 0.5 * gel(t), 1.60 + 1.5 * gel(t) + 4.0 * git(t)),
          donus=lambda t: (math.radians(8), math.radians(-24 - 5 * gel(t)), math.radians(197)))
    i = c.isik((-3.2, -5.2, 4.6), (-1.6, 0, 2.2), (3, 1.2), 0, "buz")
    c.deger(i.data, lambda t: 620 * yumusak(ara(t, bas - 3.0, bas - 1.6)) * (1 - yumusak(ara(t, bas + 0.8, bas + 1.8))), "energy")
    c.iz("ilk", (KAL / 2, 0, YUK + 0.12))
    c.iz("ilk_yuz", (0, 0, YUK / 2))
    c.iz("ote0", (ARALIK + KAL / 2, 0, YUK + 0.12))
    c.iz("ote1", (5 * ARALIK + KAL / 2, 0, YUK + 0.12))
    _kamera(c, 42, 4.0,
            [(0, (-6.4, -7.2, 2.9)), (yak, (-3.9, -4.1, 1.7)), (bas - 0.4, (-3.5, -5.0, 2.0)), (bas + 1.2, (0.0, -7.6, 2.7)), (bas + 2.6, (3.2, -9.4, 3.3)), (sure, (3.9, -9.9, 3.5))],
            [(0, (2.6, 0, 0.8)), (yak, (0.05, 0, 1.08)), (bas - 0.4, (0.45, 0, 1.1)), (bas + 1.2, (2.6, 0, 0.8)), (bas + 2.6, (4.3, 0, 0.6)), (sure, (4.6, 0, 0.6))],
            [(0, (0.4, 0, 1)), (yak, (0, 0, 1)), (bas - 0.4, (0, 0, 1)), (bas + 1.2, (2.6, 0, 0.8)), (sure, (4.6, 0, 0.6))])
    return c


def sizma(sure: float = 25.0, bas: float = 9.0, alta: float = 17.0) -> Cekim:
    """İspanyolca taşlara dokunan yok, yine de devrilirler; ``alta``: kameranın masanın altına indiği an."""
    c = _sahne("sizma", sure, 0.6)
    en, es, eg = Taslar(c, EN, (0, 0), "mavi"), Taslar(c, ESS, (X2, 0), "mor"), Taslar(c, ESC, (X2 + 1.0, 2.7), "mor")
    masa(c, -3.4, 21, -2.6, 4.8)
    isiklar(c)
    c.isik((16, -8, 8), (15, 0, 1), (8, 4), 1100, "kemik")
    en.devir(-3.2)  # önceki çekimden: yerdeler
    es.devir(bas)
    eg.salla(bas + 0.4, 0.055)
    kokler(c, _alt(6, 0), _alt(6, X2), [(alta + 0.5, 2.4), (alta + 3.3, 2.4)], renk="mavi", hedef="mercan", kisik=0.10, belir=alta - 0.5)
    c.isik((9, -5, -5), (9, 0, -2), (12, 2), 70, "mavi", yansi=0.0)
    for ad, p in (("en", (4.2 * ARALIK, 0, 0.75)), ("es", (X2 + 2.5 * ARALIK, 0, YUK + 0.25)), ("eg", (X2 + 1.0 + 1.5 * ARALIK, 2.7, YUK + 0.25)), ("en_yer", (2.5 * ARALIK, -0.9, 0)), ("es_yer", (X2 + 2.5 * ARALIK, -0.9, 0)), ("kok", (9.2, 0.3, -3.2))):
        c.iz(ad, p)
    _kamera(c, 36, 5.6,
            [(0, (3.0, -9.6, 3.2)), (bas - 3.4, (7.0, -10.4, 3.2)), (bas - 0.6, (9.0, -8.2, 2.7)), (bas + 2.6, (11.0, -9.6, 3.0)), (alta - 0.8, (10.6, -11.2, 2.6)), (alta + 1.8, (8.8, -12.4, -1.9)), (sure, (9.8, -11.6, -2.5))],
            [(0, (4.4, 0, 0.7)), (bas - 3.4, (9.4, 0, 0.8)), (bas - 0.6, (12.9, 0.3, 0.95)), (bas + 2.6, (14.4, 0.4, 0.7)), (alta - 0.8, (12.0, 0.2, 0.2)), (alta + 1.8, (8.9, 0, -1.4)), (sure, (9.1, 0, -1.7))])
    return c


def turkce(sure: float = 8.5, bas: float = 2.6, bas2: float = 5.0) -> Cekim:
    """Aynısı Türkçe ile Macarca arasında."""
    c = _sahne("turkce", sure, 0.6)
    tr, hu = Taslar(c, TR, (0, 0), "kayisi"), Taslar(c, HU, (8.6, 0), "nane")
    masa(c, -3.4, 16.5)
    isiklar(c)
    tr.devir(bas)
    hu.devir(bas2)
    kokler(c, _alt(5, 0), _alt(5, 8.6), [(bas + 0.7, bas2 - bas - 0.4)], renk="kayisi", hedef="nane", tohum=8, kisik=0.10)
    c.iz("tr", (2 * ARALIK, 0, YUK + 0.25))
    c.iz("hu", (8.6 + 2 * ARALIK, 0, YUK + 0.25))
    c.iz("kok", (6.8, 0.3, -3.2))
    _kamera(c, 32, 7, [(0, (-5.6, -8.2, 3.6)), (bas, (-4.2, -10.2, 2.7)), (bas2, (0.4, -13.2, 1.2)), (sure, (2.6, -13.0, 1.1))], [(0, (3.2, 0, 0.6)), (bas, (4.4, 0, 0.35)), (bas2, (7.0, 0, -0.2)), (sure, (7.6, 0, -0.2))])
    return c


def kalkan(sure: float = 12.0, or_: float = 2.4, bas: float = 5.0, carp: float = 7.6) -> Cekim:
    """Kalkan ``or_`` anında örülür; Türkçe taşlar ``bas`` anında devrilir; darbe ``carp`` anında kalkana varır, Macarca ayakta kalır."""
    c = _sahne("kalkan", sure, 0.62)
    tr, hu = Taslar(c, TR, (0, 0), "kayisi"), Taslar(c, HU, (9.0, 0), "nane")
    masa(c, -3.4, 17)
    isiklar(c)
    hayalet(c, hu, -4.0, or_ - 0.2)
    kubbe(c, (11.45, 0, 0), (3.9, 2.2, 3.1), or_, [carp, carp + 1.9])
    tr.devir(bas)
    hu.salla(carp + 0.1, 0.018)
    kokler(c, _alt(5, 0), _alt(5, 9.0), [(carp - 1.5, 1.6), (carp + 0.4, 1.6)], renk="kayisi", hedef="nane", tohum=8, kisik=0.10)
    c.iz("tr", (2 * ARALIK, 0, YUK + 0.25))
    c.iz("hu", (11.45, 0, 3.15))
    c.iz("hu_yer", (11.45, -2.3, 0))
    _kamera(c, 34, 8,
            [(0, (4.6, -8.6, 3.3)), (or_ + 1.0, (5.6, -10.0, 3.5)), (bas - 0.4, (3.4, -12.2, 2.4)), (carp - 0.4, (5.4, -12.8, 1.3)), (sure, (7.0, -11.6, 1.4))],
            [(0, (11.0, 0, 1.0)), (or_ + 1.0, (11.0, 0, 1.3)), (bas - 0.4, (6.4, 0, 0.7)), (carp - 0.4, (7.8, 0, 0.25)), (sure, (9.2, 0, 0.6))])
    return c


def tekil(sure: float = 12.6, don: float = 2.3, kal: float = 4.8, hay: float = 9.2) -> Cekim:
    """Yalnız tek biçim değişir: neşter ilk taşı çevirir, ötekiler yerinde kalır (``kal``: kenarları parlar). ``hay``: kendi hâline bırakılsaydı ne olurdu, hayalet olarak."""
    from nester import nester

    c = _sahne("tekil", sure, 0.55)
    ilk = Taslar(c, EN[:1], (0, 0), "mavi", ters_arka=True)
    kalan = Taslar(c, EN[1:], (ARALIK, 0), "mavi")
    masa(c, -3.4, 14)
    isiklar(c)
    ilk.boya(lambda i, t: yumusak(ara(t, don + 0.2, don + 1.0)))
    k = ilk.kok[0]
    k.location.x -= KAL / 2  # taş kendi ekseninde dönsün
    for o in k.children:
        o.location.x = 0
    c.sur(k, donus=lambda t: (0, 0, math.pi * yay(ara(t, don, don + 1.5), 0.7)), konum=lambda t: (KAL / 2 - 0.10 * math.sin(math.pi * ara(t, don, don + 1.3)), 0, 0.30 * math.sin(math.pi * yumusak(ara(t, don - 0.05, don + 1.35)))))
    n = nester(c)
    n.scale, n.rotation_mode = (0.55,) * 3, "XYZ"
    gel, git = (lambda t: 1 - yumusak(ara(t, don - 2.0, don - 0.1))), (lambda t: gir(ara(t, don + 0.5, don + 2.0)))
    c.sur(n, konum=lambda t: (-0.02 - 2.4 * gel(t) - 4.0 * git(t), -0.30 - 0.5 * gel(t), 1.62 + 1.4 * gel(t) + 4.0 * git(t) + 0.2 * math.sin(math.pi * ara(t, don, don + 0.9))), donus=lambda t: (math.radians(8), math.radians(-24 - 5 * gel(t)), math.radians(197)))
    i = c.isik((-3.2, -5.2, 4.6), (-1.6, 0, 2.2), (3, 1.2), 0, "buz")
    c.deger(i.data, lambda t: 620 * (1 - yumusak(ara(t, don + 1.0, don + 2.2))), "energy")
    for j, kk in enumerate(kalan.kok):  # yerinde kalanların kenarı
        m = isiyan(f"kalan_{j}")
        bagla(m, renkkar(m, [(1.0, "nane")]), saat(c, m, lambda t, j=j: 9 * math.exp(-max(0, t - kal - j * 0.12) * 1.6) * (t > kal + j * 0.12) + 1.6 * yumusak(ara(t, kal + j * 0.12, kal + j * 0.12 + 0.3))))
        hw, z1 = GEN / 2 + 0.03, YUK + 0.03
        for a, b in (((0, -hw, 0.02), (0, -hw, z1)), ((0, hw, 0.02), (0, hw, z1)), ((0, -hw, z1), (0, hw, z1))):
            for dx in (0.02, -KAL - 0.02):
                q = boru(c, [(a[0] + dx, a[1], a[2]), (b[0] + dx, b[1], b[2])], 0.013, m, kk)
                c.sur(q, olcek=lambda t, j=j: 1.0 if t > kal + j * 0.12 else 0.0001)
    hayalet(c, kalan, hay + 0.4, None)
    c.iz("ilk", (KAL / 2, 0, YUK + 0.15))
    c.iz("kalan0", (ARALIK + KAL / 2, 0, YUK + 0.15))
    c.iz("kalan1", (5 * ARALIK + KAL / 2, 0, YUK + 0.15))
    _kamera(c, 40, 5.0,
            [(0, (-4.6, -5.4, 2.2)), (don + 0.6, (-4.0, -5.0, 2.0)), (kal + 0.6, (-2.6, -8.2, 2.7)), (hay, (-1.6, -9.2, 3.0)), (sure, (0.6, -9.8, 3.1))],
            [(0, (0.6, 0, 1.0)), (don + 0.6, (0.5, 0, 1.05)), (kal + 0.6, (2.2, 0, 0.9)), (hay, (2.9, 0, 0.85)), (sure, (3.6, 0, 0.8))])
    return c
