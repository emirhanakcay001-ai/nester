"""Açılış: neşter karanlıkta tek bir ışığa dokunur, dalga yayılır, altından koca bir ağ çıkar; uzakta bir küme kızarır."""
import numpy as np

from nester import nester
from ortak import *


def kur(sure: float = 23.0, dokun: float = 2.6) -> Cekim:
    """``dokun``: neşterin ışığa değdiği an (sn)."""
    c = Cekim("acilis", sure, ornek=40, dunya=(0.0035, 0.006, 0.016), dunya_guc=1.0, parilti=0.5, esik=0.9, boy=0.6)
    # Şeritler kameranın arkasındadır: neşterde yansır, yerde görünmez
    c.studyo([((0.35, -1, 0.75), 0.30, "kemik", 1.25), ((1, -0.75, 0.2), 0.34, "mavi", 1.5), ((-0.9, -0.8, 0.25), 0.26, "mor", 0.8), ((0.1, -1, -0.35), 0.2, "buz", 0.5)], 1.0)
    rs = np.random.default_rng(7)
    # --- ağ: ortadan uzaklaştıkça seyrelen düğümler, hafif tepeler
    P = [(0.0, 0.0, 0.0)]
    izgara: dict = {(0, 0): [P[0]]}
    for _ in range(26000):  # yer kalmayınca durur
        if len(P) >= 5200:
            break
        r, a = 0.9 + 46 * rs.random() ** 0.72, rs.uniform(-0.35, math.pi + 0.35)
        p, en = (r * math.cos(a), r * math.sin(a) - 2.5 * (r > 6)), 0.36 + 0.0125 * r
        h = (int(p[0] // 1.6), int(p[1] // 1.6))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > en * en for i in (-1, 0, 1) for j in (-1, 0, 1) for q in izgara.get((h[0] + i, h[1] + j), ())):
            q = (*p, 0.35 * math.sin(p[0] * 0.23 + 1.3) * math.cos(p[1] * 0.19) * min(1, r / 9) + 0.05 * rs.normal() * min(1, r / 4))
            P.append(q)
            izgara.setdefault(h, []).append(q)
    P = np.array(P)
    kume = np.array([[7.4, 15.5], [-9.5, 20.0]])
    tip = np.clip(1.25 - np.min([np.hypot(P[:, 0] - k[0], P[:, 1] - k[1]) / g for k, g in zip(kume, (2.7, 2.2))], 0), 0, 1) ** 0.6
    boy = np.where(np.arange(len(P)) == 0, 0.0, 0.030 + 0.03 * rs.random(len(P)) ** 3 + 0.0011 * np.hypot(P[:, 0], P[:, 1]))
    ana = (rs.random(len(P)) < 0.045) & (np.hypot(P[:, 0], P[:, 1]) > 3)  # arada bir büyük, parlak düğüm
    boy = np.where(ana, boy * 1.9, boy)

    def dalga(m, x, y):
        """Dalga cephesi, arkasındaki yerleşik ışık ve geçilmiş bölge."""
        t = saat(c, m, lambda t: max(0.0, t - dokun))
        d = (x * x + y * y) ** 0.5
        cephe = 1.9 * t + 0.62 * t * t
        f = d - cephe
        return t, d, f.can(0.35 + 0.05 * d), 1.0 - f.basamak(-1.6, 0.0)

    m = isiyan("dugum")
    n = m.node_tree.nodes.new("ShaderNodeAttribute")
    n.attribute_name = "merkez"
    x, y, _ = ayir(m, n.outputs["Vector"])
    faz, kirmizi, ana_ = nitelik(m, "faz"), nitelik(m, "tip"), nitelik(m, "ana")
    t, d, tepe, gecti = dalga(m, x, y)
    titre = 0.75 + 0.25 * (t * 2.2 + faz * 40.0).sin()
    oyna = 0.62 + 0.38 * (t * 7.0 + faz * 60.0).sin()
    bagla(m, renkkar(m, [(tepe * 9.0 + gecti * titre * (0.45 + ana_ * 1.3 + faz * 0.45) * (1.0 - kirmizi) + 0.012, "mavi"), (tepe * 5.0 + gecti * ana_ * (1.0 - kirmizi) * 0.5, "buz"), (gecti * faz.basamak(0.72, 0.95) * (1.0 - kirmizi) * 0.55, "mor"), (gecti * kirmizi * oyna * 5.0, "mercan")]))
    kureler(c, P[1:], boy[1:], m, {"faz": rs.random(len(P) - 1), "tip": tip[1:], "ana": ana[1:].astype(float)}, ince=2)
    # --- bağlar
    b = komsular([(p[0], p[1], p[2]) for p in P], 3, 3.2)
    A, B = np.array([P[i] for i, _ in b]), np.array([P[j] for _, j in b])
    m = isiyan("bag")
    g = m.node_tree.nodes.new("ShaderNodeNewGeometry")
    x, y, _ = ayir(m, g.outputs["Position"])
    t, d, tepe, gecti = dalga(m, x, y)
    kirmizi = nitelik(m, "tip")
    akan = ((nitelik(m, "u") * 0.6 - t * nitelik(m, "hiz") + nitelik(m, "faz") * 9.0).kesir() - 0.5).can(0.055) * gecti  # bağ boyunca akan ışık
    bagla(m, renkkar(m, [(tepe * 2.6 + (gecti * 0.10 + akan * 1.5) * (1.0 - kirmizi) + 0.002, "mavi"), (akan * (1.0 - kirmizi) * 1.2, "buz"), (gecti * kirmizi * (0.5 + akan), "mercan")]))
    baglar(c, A, B, 0.0065 + 0.00028 * np.hypot(A[:, 0], A[:, 1]), m, {"tip": np.minimum([tip[i] for i, _ in b], [tip[j] for _, j in b]), "faz": rs.random(len(b)), "hiz": 0.10 + 0.22 * rs.random(len(b))})
    # --- dokunulan ışık
    m = isiyan("soz")
    v = saat(c, m, lambda t: 5.5 + 1.2 * math.sin(t * 5) if t < dokun else 5 + 60 * math.exp(-(t - dokun) * 2.6))
    k = saat(c, m, lambda t: 1 - yumusak(ara(t, dokun - 0.02, dokun + 0.22)))
    bagla(m, renkkar(m, [(k, "mercan"), (1.0 - k, "buz")]), v)
    kureler(c, [(0, 0, 0)], 0.11, m, ince=4)
    # --- ayna gibi koyu zemin
    z = malzeme("zemin", (0.006, 0.009, 0.02), puruz=0.2, parlak=0.45)
    bpy.ops.mesh.primitive_plane_add(size=240, location=(0, 40, -0.42))
    bpy.context.object.data.materials.append(z)
    i = c.isik((0, 0, 0.5), guc=0, renk="buz", tur="POINT")
    i.data.shadow_soft_size = 0.3
    c.deger(i.data, lambda t: (10 if t < dokun else 10 + 420 * math.exp(-(t - dokun) * 2.2)), "energy")
    c.isik((-3, -6, 6), (3, 0, 2), (4, 0.6), 60, "kemik")
    c.isik((9, -5, 4), (4, 0, 2), (0.8, 5), 90, "mavi")
    # neşteri karanlıktan çıkaran ışıklar: biri sap boyunca kayar, öteki arkadan kenarı çizer; dokunuştan sonra söner
    sonra = lambda t: 1 - yumusak(ara(t, dokun + 0.8, dokun + 2.4))  # noqa: E731
    k1 = c.isik((0, 0, 0), (0, 0, 0), (0.5, 5.0), 0, "kemik", yansi=1.4)
    c.sur(k1, konum=lambda t: yol([(0.0, (15.0, -7.0, 9.5)), (dokun * 0.75, (2.5, -7.5, 4.5)), (dokun + 2, (0.5, -7.5, 4.0))], t))
    c.deger(k1.data, lambda t: 1500 * sonra(t), "energy")
    k2 = c.isik((7.0, 14.0, 15.0), (6.0, 2.5, 5.0), (12.0, 1.6), 0, "mavi", yansi=1.3)
    c.deger(k2.data, lambda t: 5200 * sonra(t), "energy")
    k3 = c.isik((-4.0, -5.0, 1.2), (3.0, 0, 2.2), (1.2, 4.0), 0, "mor", yansi=1.0)
    c.deger(k3.data, lambda t: 260 * sonra(t), "energy")
    # --- neşter: iner, değer, kalkar
    n = nester(c)
    n.rotation_mode = "XYZ"

    def el(t):
        iner = yumusak(ara(t, 0.0, dokun))
        kalkar = gir(ara(t, dokun + 0.55, dokun + 2.9))
        u = 1 - iner
        return (0.9 * u + 7 * kalkar, -0.25 * u - 1.0 * kalkar, 0.115 + 1.5 * u - 0.03 * math.exp(-((t - dokun - 0.1) / 0.16) ** 2) + 9 * kalkar)
    c.sur(n, konum=el, donus=lambda t: (math.radians(-58 + 5 * yumusak(ara(t, 0, dokun))), math.radians(-37 + 6 * (1 - yumusak(ara(t, 0, dokun))) - 14 * gir(ara(t, dokun + 0.5, dokun + 2.8))), math.radians(27)), son=dokun + 3.2)
    # --- kamera: yakın plandan ağın üstüne
    c.iz("soz", (0, 0, 0.11))
    for i, p in enumerate(kume):
        c.iz(f"kume{i + 1}", (float(p[0]), float(p[1]), 0.6))
    c.kamera(42, 2.2)
    son = sure
    yer = [(0.0, (1.4, -13.5, 4.4)), (1.1, (0.2, -8.2, 2.4)), (dokun, (-0.55, -3.05, 0.62)), (dokun + 1.5, (-0.25, -3.6, 1.0)), (dokun + 4.6, (0.6, -8.6, 5.4)), (dokun + 8.0, (1.6, -12.4, 9.6)), (son, (3.6, -13.6, 11.0))]
    bak = [(0.0, (6.6, 0.6, 5.0)), (1.1, (2.4, 0.2, 2.0)), (dokun, (0.28, 0.0, 0.2)), (dokun + 1.5, (0.1, 0.4, 0.15)), (dokun + 4.6, (0.6, 5.2, 0.0)), (dokun + 8.0, (0.9, 9.0, 0.0)), (son, (0.4, 9.8, 0.0))]
    c.cek(lambda t: yol(yer, t), lambda t: yol(bak, t))
    c.deger(c.k.data.dof, lambda t: (Vector(yol(yer, t)) - Vector((0, 0, 0) if t < dokun + 1.5 else karis((0, 0, 0), yol(bak, t), yumusak(ara(t, dokun + 1.5, dokun + 4))))).length, "focus_distance")
    c.deger(c.k.data.dof, lambda t: 2.0 + 9 * yumusak(ara(t, dokun + 1, dokun + 5)), "aperture_fstop")
    return c
