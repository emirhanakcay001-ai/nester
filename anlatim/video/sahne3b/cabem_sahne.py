"""Çabem sahnesi: biri gelir, tanışır; ikincisi gelir; "-lar" tutunamaz, "-ler" yerine oturur."""
import numpy as np

from cabem import KAPAK, cabem, kirp
from ortak import *


def zipla(t: float, a: float, sure: float = 0.62, yuk: float = 0.9) -> tuple[float, float]:
    """(yükseklik, esneme): çök – sıçra – in – yaylan. Esneme 1'den büyükse uzar, küçükse basılır."""
    x = (t - a) / sure
    if x < -0.28:
        return 0.0, 1.0
    if x < 0:
        return 0.0, 1 - 0.20 * math.sin((x + 0.28) / 0.28 * math.pi / 2)
    if x <= 1:
        return yuk * 4 * x * (1 - x), 1 + 0.16 * abs(1 - 2 * x) ** 1.5 - 0.30 * max(0, 0.08 - x) / 0.08
    y = (x - 1) * sure
    return 0.0, 1 - 0.24 * math.exp(-y * 6.5) * math.cos(y * 19)


def bakis(c: Cekim, k: dict, hedef, kok) -> None:
    """Gözler hedef(t) noktasına döner (sınırlı)."""
    for i, b in enumerate(k["goz"]):
        s = -1 if i == 0 else 1

        def don(t, s=s):
            p, a = Vector(kok(t)), Vector(hedef(t))
            e = a - p
            yan, dik = math.atan2(e.x, -e.y), math.atan2(e.z - 1.36, math.hypot(e.x, e.y))
            return (max(-0.42, min(0.42, dik)) * -1.0, 0, max(-0.55, min(0.55, yan * 0.9)) - math.radians(20 * s) * 0.86)
        c.sur(b, donus=don)


def kur(sure: float = 23.0, gel: float = 0.7, ad: float = 2.6, ikinci: float = 9.0, ler: float = 11.4, lar: float = 13.0, kural: float = 17.5) -> Cekim:
    """Anlar: gelişi, adının belirmesi, ikincinin gelişi, "-ler"in oturması, "-lar"ın düşmesi, kuralın vurgulanması."""
    c = Cekim("cabem", sure, ornek=48, dunya=(0.013, 0.024, 0.070), dunya_guc=1.0, parilti=0.38, esik=0.95)
    a, b = cabem(c, "kayisi", 1), cabem(c, "nane", 2)
    b["kok"].scale = (0.86,) * 3
    z = malzeme("zemin", (0.030, 0.050, 0.135), puruz=0.42, parlak=0.4)
    bpy.ops.mesh.primitive_plane_add(size=120)
    bpy.context.object.data.materials.append(z)
    ufuk(z, (0.013, 0.024, 0.070), 7.0, 10.5)
    # --- hareketler
    ka = lambda t: yol([(gel - 0.62, (-5.6, 0.9, 0)), (gel, (-3.0, 0.4, 0)), (gel + 0.62, (-0.9, 0.0, 0)), (ikinci - 0.5, (-0.9, 0, 0)), (ikinci + 0.4, (-1.75, 0, 0)), (sure, (-1.75, 0, 0))], t)  # noqa: E731
    kb = lambda t: yol([(ikinci - 0.7, (6.2, 1.5, 0)), (ikinci, (3.4, 0.8, 0)), (ikinci + 0.65, (1.55, 0.2, 0)), (sure, (1.55, 0.2, 0))], t)  # noqa: E731
    za = [(gel - 0.62, 0.62, 0.9), (gel, 0.62, 0.75), (ikinci - 0.3, 0.5, 0.18), (ler + 0.15, 0.55, 0.7), (kural + 0.2, 0.55, 0.55), (kural + 0.95, 0.5, 0.4)]
    zb = [(ikinci - 0.7, 0.65, 0.95), (ikinci, 0.65, 0.8), (ler + 0.30, 0.55, 0.75), (kural + 0.45, 0.55, 0.6), (kural + 1.15, 0.5, 0.4)]

    def ust(t, L):
        for s, u, y in reversed(L):
            if t >= s - 0.28 * u:
                return zipla(t, s, u, y)
        return 0.0, 1.0
    nefes = lambda t, f: 0.014 * math.sin(t * 2.3 + f)  # noqa: E731
    for k, yer, L, f, o, saga in ((a, ka, za, 0.0, 1.0, 1), (b, kb, zb, 1.7, 0.86, -1)):
        c.sur(k["kok"], konum=lambda t, yer=yer, L=L: (yer(t)[0], yer(t)[1], ust(t, L)[0]), donus=lambda t, saga=saga, L=L, f=f: (0, 0.035 * math.sin(t * 1.15 + f), math.radians((10 if L is za else -12) * yumusak(ara(t, ikinci + 0.5, ikinci + 1.2)) * saga * (1 if L is za else -1) * 1.0)))
        c.sur(k["govde"], olcek=lambda t, L=L, f=f: (lambda e: (1 / math.sqrt(e), 1 / math.sqrt(e), e))(ust(t, L)[1] + nefes(t, f)))
        for i, q in enumerate(k["anten"]):
            c.sur(q, donus=lambda t, L=L, i=i, f=f: (0.10 * math.sin(t * 3.1 + i) + (1 - ust(t - 0.07, L)[1]) * 1.6, (0.06 * math.sin(t * 2.3 + f)) * (1 if i else -1), 0))
        kr = [x + (0.4 if L is zb else 0) for x in (1.9, 4.7, 7.6, ikinci + 1.35, ler + 1.5, lar + 1.4, kural - 1.0, kural + 2.4)]
        for q in k["kapak"]:
            c.sur(q, donus=lambda t, kr=kr: (math.radians(KAPAK + (118) * kirp(t, kr) + 14 * yumusak(ara(t, ad + 2.3, ad + 2.7)) * (1 - yumusak(ara(t, ad + 4.6, ad + 5.0)))), 0, 0))
        for i, q in enumerate(k["kol"]):
            s = -1 if i == 0 else 1
            sal = (lambda t, s=s: (yumusak(ara(t, ad - 0.9, ad - 0.5)) * (1 - yumusak(ara(t, ad + 1.2, ad + 1.7))) if s > 0 else 0)) if L is za else (lambda t, s=s: (yumusak(ara(t, ikinci + 0.9, ikinci + 1.2)) * (1 - yumusak(ara(t, ikinci + 2.0, ikinci + 2.4))) if s < 0 else 0))
            sev = lambda t, L=L: max(yumusak(ara(t, x, x + 0.15)) * (1 - yumusak(ara(t, x + 0.5, x + 0.8))) for x in ((ler + 0.15), (kural + 0.2), (kural + 0.95)))  # noqa: E731,B023
            c.sur(q, donus=lambda t, s=s, sal=sal, sev=sev: (0, -s * (math.radians(24) + 2.15 * sal(t) + 0.30 * math.sin(t * 13) * sal(t) + 1.5 * sev(t) + 0.04 * math.sin(t * 2)), 0))
    kam = (0.0, -12.5, 2.2)
    oteki = lambda t, y: tuple(x + d for x, d in zip(y(t), (0, 0, 1.4)))  # noqa: E731
    har = lambda t: (0.6, -1.4, 0.5)  # noqa: E731
    bakis(c, a, lambda t: karis(karis(kam, oteki(t, kb), yumusak(ara(t, ikinci - 0.6, ikinci - 0.3))), har(t), yumusak(ara(t, ler - 0.9, ler - 0.6)) * (1 - yumusak(ara(t, kural - 0.6, kural - 0.3)))) if t < kural - 0.3 else kam, ka)
    bakis(c, b, lambda t: karis(karis(oteki(t, ka), kam, yumusak(ara(t, ikinci + 1.6, ikinci + 1.9))), har(t), yumusak(ara(t, ler - 0.9, ler - 0.6)) * (1 - yumusak(ara(t, kural - 0.6, kural - 0.3)))) if t < kural - 0.3 else kam, kb)
    # --- yerdeki büyük harfler
    hm = malzeme("harf", (0.92, 0.93, 0.98), puruz=0.28, parlak=0.5, kat=0.6)
    em = malzeme("ler", (0.02, 0.62, 0.45), puruz=0.28, parlak=0.5, kat=0.6, isima="nane")
    km = malzeme("lar", (0.75, 0.07, 0.04), puruz=0.28, parlak=0.5, kat=0.6, isima="mercan")
    c.deger(bsdf(em).inputs["Emission Strength"], lambda t: 0.10 + 2.6 * math.exp(-((t - ler - 0.05) / 0.35) ** 2) + 0.8 * yumusak(ara(t, kural, kural + 0.3)) * (0.75 + 0.25 * math.sin(t * 5)))
    bpy.context.view_layer.update()
    koy, x, b_ = c.bos((0, -2.05, 0)), 0.0, 1.05
    gen = []
    for h in "ÇABEM":
        o = yazi(c, h, b_, hm, kalin=0.13, pahli=0.03, ust=koy)
        bpy.context.view_layer.update()
        gen.append((o, o.dimensions.x))
    top = sum(g for _, g in gen) + 0.085 * 4
    kay = lambda t: 0.78 * yumusak(ara(t, ikinci + 0.4, ikinci + 1.2))  # noqa: E731
    x = -top / 2
    for i, (o, g) in enumerate(gen):
        mx = x + g / 2
        x += g + 0.085
        t0 = ad + 0.09 * i
        c.sur(o, konum=lambda t, mx=mx, t0=t0: (mx - kay(t), 0, 0.42 + 4.2 * (1 - cik(ara(t, t0 - 0.45, t0))) + 0.26 * math.exp(-max(0, t - t0) * 6) * abs(math.sin(max(0, t - t0) * 12)) * (t > t0)),
              donus=lambda t, t0=t0: (math.pi / 2 + 0.5 * (1 - ara(t, t0 - 0.4, t0)), 0, 0))
    sag = top / 2 + 0.10
    for metin, mat, t0, tut in (("LER", em, ler, True), ("LAR", km, lar, False)):
        o = yazi(c, metin, b_, mat, kalin=0.13, pahli=0.03, hiza="LEFT", ust=koy, aralik=1.13)

        def yer_(t, t0=t0, tut=tut):
            ix, iz = sag - kay(t), 0.42
            if tut:
                g = cik(ara(t, t0 - 0.55, t0))
                it = yumusak(ara(t, lar - 0.12, lar + 0.0)) * (1 - yumusak(ara(t, lar + 0.0, lar + 0.35)))
                return (ix + 5.2 * (1 - g) + 0.05 * it, 0, iz + 1.1 * math.sin(math.pi * g) * (1 - g) + 0.10 * math.exp(-max(0, t - t0) * 7) * math.sin(max(0, t - t0) * 24) * (t > t0))
            if t < t0:  # "-lar" yukarıdan gelir, "-ler"e çarpar
                g = gir(ara(t, t0 - 0.7, t0))
                return (ix + 2.8 - 1.6 * g, 0, iz + 3.4 * (1 - g) + 0.75)
            u = t - t0  # sıçrayıp yuvarlanarak gider
            return (ix + 1.2 + 3.3 * u, -0.55 * u, max(0.40, iz + 0.75 + 2.5 * u - 6.2 * u * u) if u < 1.0 else 0.40)
        c.sur(o, konum=yer_, donus=(lambda t: (math.pi / 2, 0, 0)) if tut else (lambda t, t0=t0: (math.pi / 2, 0.25 * ara(t, t0 - 0.7, t0) + min(5.2, max(0, t - t0) * 4.6), 0)))
    c.isik((-5, -7, 7.5), (0, 0, 1), (4, 4), 1250, "kemik")
    c.isik((6.5, 4, 5), (0, 0, 1.2), (2, 4), 900, "mavi", yansi=0.0)
    c.isik((-5, 5, 4), (0, 0, 1.4), (2, 3), 480, "mor", yansi=0.0)
    c.isik((1, -9, 2.0), (0, 0, 1), (5, 1.6), 300, "krem")
    c.kamera(52, 4.0)
    y_ = [(0, (1.2, -10.2, 2.3)), (gel + 1.2, (0.3, -9.0, 1.9)), (ad + 0.5, (0.0, -8.7, 1.75)), (ikinci - 0.6, (-0.3, -8.2, 1.6)), (ikinci + 1.0, (0.2, -11.0, 2.2)), (ler, (0.4, -10.6, 2.0)), (lar + 1.2, (0.7, -10.9, 2.1)), (kural - 0.2, (1.2, -16.0, 2.5)), (sure, (1.3, -16.5, 2.6))]
    b_ = [(0, (-0.7, 0, 1.2)), (gel + 1.2, (-0.7, 0, 1.05)), (ad + 0.5, (-0.35, 0, 0.98)), (ikinci - 0.6, (-0.35, 0, 1.02)), (ikinci + 1.0, (0.1, 0, 1.0)), (ler, (0.25, 0, 0.95)), (lar + 1.2, (0.35, 0, 0.98)), (kural - 0.2, (1.5, 0, 1.35)), (sure, (1.6, 0, 1.4))]
    c.cek(lambda t: yol(y_, t), lambda t: yol(b_, t))
    c.deger(c.k.data.dof, lambda t: abs(yol(y_, t)[1] + 1.2), "focus_distance")
    return c
