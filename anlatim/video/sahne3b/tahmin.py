"""Kesmeden önce görmek: ışık perdesi masayı tarar; sağlam kural nane, devrilmeye yakın olan mercan ışıkla çizilir. Sonra hava tahmini: birine güneş, ötekine fırtına."""
import numpy as np

from masa import *
from ortak import *

TR = [("-lar", "-ler"), ("-dan", "-den"), ("-da", "-de"), ("-la", "-le"), ("-ca", "-ce")]
HU = [("-ban", "-ben"), ("-nak", "-nek"), ("-ra", "-re"), ("-ba", "-be"), ("-tól", "-től")]
EN = [("are", "is"), ("were", "was"), ("have", "has"), ("do", "does")]


def isiklar(c: Cekim) -> None:
    c.studyo([((0.3, -1, 0.9), 0.5, "kemik", 0.9), ((-1, -0.4, 0.5), 0.4, "mavi", 0.8), ((1, -0.6, 0.3), 0.35, "mor", 0.6)], 1.0)
    c.isik((1, -8, 8), (3, 0, 1), (9, 4), 1700, "kemik")
    c.isik((13, -8, 8), (12, 0, 1), (8, 4), 1400, "kemik")
    c.isik((-7, -1, 5), (2, 0, 1), (2, 4), 420, "mavi")


def bulut(c: Cekim, yer, olcek=1.0, renk=(0.62, 0.68, 0.82)):
    """Yumuşak, tombul bulut."""
    rs, m = np.random.default_rng(5), malzeme("bulut", renk, puruz=0.95, parlak=0.1, sss=0.4)
    k = c.bos(yer)
    k.scale = (olcek,) * 3
    for x, y, z, r in ((0, 0, 0, 0.80), (-0.85, 0.05, -0.12, 0.60), (0.88, 0.0, -0.10, 0.63), (-0.42, 0.1, 0.42, 0.58), (0.42, 0.05, 0.48, 0.62), (-1.38, 0, -0.30, 0.38), (1.42, 0, -0.30, 0.40), (0.1, -0.35, -0.1, 0.55)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=28, radius=r)
        o = bpy.context.object
        o.data.materials.append(m)
        yumusat(o)
        o.parent, o.location, o.scale = k, (x, y, z), (1.05, 0.9, 0.86)
    return k, m


def simsek(c: Cekim, ust, anlar):
    """Zikzak ışık ve çaktığı anda çevreye düşen parıltı."""
    m = isiyan("simsek")
    g = lambda t: max((math.exp(-max(0, t - a) * 9) * (0.6 + 0.4 * math.sin((t - a) * 90)) for a in anlar if t >= a), default=0.0)  # noqa: E731
    bagla(m, renkkar(m, [(1.0, (1.0, 0.86, 0.45))]), saat(c, m, lambda t: 40 * g(t)))
    K = [(0.10, 0, 0), (-0.32, 0, -0.62), (-0.04, 0, -0.56), (-0.30, 0, -1.25), (0.34, 0, -0.42), (0.06, 0, -0.46), (0.36, 0, 0)]
    o = c.ekle(ag("simsek", [(x, -0.06, z) for x, _, z in K] + [(x, 0.06, z) for x, _, z in K], [tuple(range(7)), tuple(range(13, 6, -1))] + [(i, (i + 1) % 7, (i + 1) % 7 + 7, i + 7) for i in range(7)], m), "simsek", (0, -0.1, -0.45), ust)
    c.sur(o, olcek=lambda t: 1.0 if g(t) > 0.02 else 0.0001)
    p = c.isik((0, -0.3, -1.0), guc=0, renk=(1.0, 0.9, 0.6), tur="POINT")
    p.parent = ust
    p.location = (0, -0.5, -0.9)
    c.deger(p.data, lambda t: 900 * g(t), "energy")


def gunes(c: Cekim, yer):
    m = isiyan("gunes")
    bagla(m, renkkar(m, [(5.5, (1.0, 0.62, 0.16))]))
    k = c.bos(yer)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=0.52)
    o = bpy.context.object
    o.data.materials.append(m)
    yumusat(o)
    o.parent = k
    d = c.bos(ust=k)
    for i in range(12):
        a = i * math.pi / 6
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=1)
        q = bpy.context.object
        q.data.materials.append(m)
        q.parent, q.location, q.rotation_euler, q.scale = d, (0.86 * math.cos(a), 0, 0.86 * math.sin(a)), (0, -a, 0), (0.17 if i % 2 else 0.11, 0.045, 0.045)
    c.sur(d, donus=lambda t: (0, t * 0.5, 0))
    p = c.isik((0, 0, 0), guc=260, renk=(1.0, 0.7, 0.3), tur="POINT")
    p.parent, p.location = k, (0, -0.8, -0.4)
    return k


def tara(sure: float = 17.0, bas: float = 4.0, bit: float = 9.0, hay: float = 10.5) -> Cekim:
    """Tarama: perde ``bas``–``bit`` arasında geçer; ``hay`` anında hayalet devrilme başlar."""
    c = Cekim("tara", sure, ornek=48, dunya=(0.006, 0.011, 0.03), dunya_guc=1.0, parilti=0.6, esik=0.85)
    tr, hu, en = Taslar(c, TR, (0, 0), "kayisi"), Taslar(c, HU, (9.0, 0), "nane"), Taslar(c, EN, (4.9, 3.3), "mavi")
    masa(c, -3.4, 17, -2.8, 5.4)
    isiklar(c)
    X = lambda t: -2.5 + 19.0 * yumusak(ara(t, bas, bit))  # noqa: E731
    m = bpy.data.materials.new("perde")
    m.use_nodes = True
    m.surface_render_method = "BLENDED"
    N, L = m.node_tree.nodes, m.node_tree.links
    N.clear()
    e, s_, x, o_, k = (N.new(q) for q in ("ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeOutputMaterial", "ShaderNodeTexCoord"))
    _, y, z = ayir(m, k.outputs["Object"])
    tt = saat(c, m)
    izg = ((y * 9.0).kesir() - 0.5).can(0.07) * 0.5 + ((z * 9.0 - tt * 1.2).kesir() - 0.5).can(0.07) * 0.5
    ken = 1.0 - ((0.5 - y.mutlak()).enaz(0.5 - z.mutlak())).basamak(0.0, 0.018)
    ac = saat(c, m, lambda t: yumusak(ara(t, bas - 0.5, bas + 0.1)) * (1 - yumusak(ara(t, bit - 0.2, bit + 0.4))))
    L.new(renkkar(m, [(1.0, "mavi"), (ken, "buz")]), e.inputs["Color"])
    e.inputs["Strength"].default_value = 3.2
    L.new(((izg * 0.5 + ken + 0.06) * ac).kirp().y, x.inputs[0])
    for a, b in ((s_, 1), (e, 2)):
        L.new(a.outputs[0], x.inputs[b])
    L.new(x.outputs[0], o_.inputs["Surface"])
    p = c.ekle(ag("perde", [(0, -0.5, -0.5), (0, 0.5, -0.5), (0, 0.5, 0.5), (0, -0.5, 0.5)], [(0, 1, 2, 3)], m), "perde")
    p.scale, p.visible_shadow = (1, 7.6, 3.5), False
    c.sur(p, konum=lambda t: (X(t), 1.2, 1.76))
    i = c.isik((0, 0, 0), guc=0, renk="mavi", tur="POINT")
    c.sur(i, konum=lambda t: (X(t), -1.4, 1.6))
    c.deger(i.data, lambda t: 420 * yumusak(ara(t, bas - 0.5, bas)) * (1 - yumusak(ara(t, bit - 0.3, bit + 0.2))), "energy")
    # taranan taşın kenar ışığı: sağlam (nane) ya da devrilmeye yakın (mercan)
    for sira, renk in ((tr, "kayisi"), (hu, "mercan"), (en, "nane")):
        for j, kk in enumerate(sira.kok):
            xk = kk.location.x
            gt = next(t / 60 for t in range(int(bas * 60), int(bit * 60) + 60) if X(t / 60) > xk)
            mk = isiyan(f"kenar_{renk}_{j}_{sira.yer}")
            bagla(mk, renkkar(mk, [(1.0, renk)]), saat(c, mk, lambda t, gt=gt: (9 * math.exp(-max(0, t - gt) * 2.2) + 1.5) * (t > gt) * (1 - yumusak(ara(t, hay - 1.2, hay - 0.4)))))
            hw, z1 = GEN / 2 + 0.03, YUK + 0.03
            for a, b in (((0, -hw, 0.02), (0, -hw, z1)), ((0, hw, 0.02), (0, hw, z1)), ((0, -hw, z1), (0, hw, z1))):
                for dx in (0.02, -KAL - 0.02):
                    q = boru(c, [(a[0] + dx, a[1], a[2]), (b[0] + dx, b[1], b[2])], 0.013, mk, kk)
                    c.sur(q, olcek=lambda t, gt=gt: 1.0 if gt < t < hay - 0.4 else 0.0001)
    hayalet(c, hu, hay, None)
    for ad, p in (("tr", (2 * ARALIK, 0, YUK + 0.3)), ("en", (4.9 + 1.5 * ARALIK, 3.3, YUK + 0.3)), ("hu", (9.0 + 2 * ARALIK, 0, YUK + 0.3))):
        c.iz(ad, p)
    c.kamera(34, 8)
    y_ = [(0, (-6.4, -9.4, 5.2)), (bas, (-4.6, -9.6, 4.4)), (bit, (4.0, -11.4, 4.6)), (hay + 0.4, (5.0, -8.6, 3.2)), (sure, (5.8, -7.8, 3.0))]
    b_ = [(0, (3.4, 0.8, 0.4)), (bas, (3.8, 0.8, 0.7)), (bit, (8.0, 0.6, 0.8)), (hay + 0.4, (10.8, 0, 0.9)), (sure, (11.2, 0, 0.9))]
    c.cek(lambda t: yol(y_, t), lambda t: yol(b_, t))
    c.deger(c.k.data.dof, lambda t: (Vector(yol(y_, t)) - Vector(yol(b_, t))).length, "focus_distance")
    return c


def hava(sure: float = 11.0, gun: float = 1.6, firt: float = 4.2) -> Cekim:
    """Hava tahmini: İngilizce sayı uyumunun üstünde güneş, Macarca ünlü uyumunun üstünde fırtına."""
    c = Cekim("hava", sure, ornek=48, dunya=(0.006, 0.011, 0.03), dunya_guc=1.0, parilti=0.5, esik=0.9)
    en, hu = Taslar(c, EN, (0, 0.3), "mavi", bak=0.8), Taslar(c, HU, (7.2, 0), "nane", bak=0.8)
    masa(c, -3.4, 15, -2.8, 5.4)
    isiklar(c)
    g = gunes(c, (1.8, 0.6, 3.9))
    c.sur(g, konum=lambda t: (1.8, 0.6, 3.75 + 3.2 * (1 - yay(ara(t, gun - 0.6, gun + 0.4), 1.2)) + 0.05 * math.sin(t * 1.6)))
    b, m = bulut(c, (9.6, 0, 3.8), 1.12)
    c.deger(bsdf(m).inputs["Base Color"], lambda t: (*karis((0.62, 0.68, 0.82), (0.17, 0.19, 0.27), yumusak(ara(t, firt - 0.2, firt + 1.2))), 1))
    c.sur(b, konum=lambda t: (9.6 + 7.5 * (1 - cik(ara(t, firt - 1.4, firt))), 0, 3.95 + 0.05 * math.sin(t * 1.3 + 1)))
    simsek(c, b, [firt + 0.55, firt + 0.78, firt + 2.0, firt + 3.7, firt + 3.86])
    hu.salla(firt + 0.6, 0.045)
    yag = isiyan("yagmur")
    bagla(yag, renkkar(yag, [(1.1, "mavi")]), saat(c, yag, lambda t: yumusak(ara(t, firt + 0.3, firt + 1.0))))
    rs = np.random.default_rng(2)
    for i in range(90):
        x, y, f, v = rs.uniform(-1.6, 1.6), rs.uniform(-0.6, 0.6), rs.random(), rs.uniform(1.5, 2.1)
        q = boru(c, [(0, 0, 0), (0, 0, 0.16)], 0.007, yag)
        c.sur(q, konum=lambda t, x=x, y=y, f=f, v=v: (9.6 + x, y, 3.2 - 3.2 * ((t * v + f) % 1.0)), olcek=lambda t: 1.0 if t > firt + 0.3 else 0.0001)
    for ad, x, n in (("en", 0.0, 1.5), ("hu", 7.2, 2.0)):
        c.iz(ad, (x + n * ARALIK + KAL, 0.2, -0.1))
        c.iz(ad + "_ust", (x + n * ARALIK + KAL, 0.2, YUK + 0.2))
    c.olaylar += [["simsek", round(firt + d, 3), 0] for d in (0.55, 0.78, 2.0, 3.7, 3.86)]
    c.kamera(36, 7)
    y_ = [(0, (-0.6, -8.4, 3.0)), (gun + 1.0, (0.2, -9.0, 3.0)), (firt, (4.6, -16.4, 3.2)), (sure, (5.2, -16.0, 3.0))]
    b_ = [(0, (1.9, 0.4, 2.2)), (gun + 1.0, (2.1, 0.4, 2.55)), (firt, (5.9, 0, 1.15)), (sure, (6.0, 0, 1.15))]
    c.cek(lambda t: yol(y_, t), lambda t: yol(b_, t))
    c.deger(c.k.data.dof, lambda t: (Vector(yol(y_, t)) - Vector(yol(b_, t))).length, "focus_distance")
    return c
