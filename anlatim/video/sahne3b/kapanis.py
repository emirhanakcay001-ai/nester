"""Kapanış: çabemler, geceyi andıran ağın önünde durur; ağ sakin ve ışıklıdır. Dönüp el sallarlar."""
import numpy as np

from cabem import KAPAK, cabem, kirp
from cabem_sahne import bakis, zipla
from ortak import *


def kur(sure: float = 25.0, don: float = 13.0, ziplama: float = 15.0) -> Cekim:
    """``don``: kameraya döndükleri, ``ziplama``: sevindikleri an."""
    c = Cekim("kapanis", sure, ornek=48, dunya=(0.004, 0.008, 0.022), dunya_guc=1.0, parilti=0.6, esik=0.85, boy=0.62)
    rs = np.random.default_rng(21)
    P: list = []
    izgara: dict = {}
    for _ in range(30000):
        if len(P) >= 4600:
            break
        r, a = 4.5 + 58 * rs.random() ** 0.7, rs.uniform(0.02, math.pi - 0.02)
        p, en = (r * math.cos(a), r * math.sin(a) + 2.0), 0.42 + 0.0125 * r
        h = (int(p[0] // 1.7), int(p[1] // 1.7))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > en * en for i in (-1, 0, 1) for j in (-1, 0, 1) for q in izgara.get((h[0] + i, h[1] + j), ())):
            q = (*p, 0.10 + 2.6 * (max(0, r - 12) / 46) ** 1.6 * (0.6 + 0.4 * math.sin(p[0] * 0.13 + 1)) + 0.05 * rs.normal())
            P.append(q)
            izgara.setdefault(h, []).append(q)
    P = np.array(P)
    uz = np.hypot(P[:, 0], P[:, 1])
    ana = rs.random(len(P)) < 0.06
    m = isiyan("dugum")
    n = m.node_tree.nodes.new("ShaderNodeAttribute")
    n.attribute_name = "merkez"
    x, y, _ = ayir(m, n.outputs["Vector"])
    t, faz, a_ = saat(c, m), nitelik(m, "faz"), nitelik(m, "ana")
    d = (x * x + y * y) ** 0.5
    tit = 0.72 + 0.28 * (t * 1.6 + faz * 40.0).sin()
    dal = ((d * 0.045 - t * 0.16).kesir() - 0.5).can(0.06)  # ufka doğru giden sakin dalgalar
    bagla(m, renkkar(m, [(tit * (0.26 + faz * 0.34 + a_ * 1.2) + dal * 2.2, "mavi"), (tit * a_ * 0.5 + dal * 1.0, "buz"), (tit * faz.basamak(0.70, 0.92) * 0.9, "mor"), (tit * (1.0 - faz.basamak(0.06, 0.2)) * 0.9, "nane")]))
    kureler(c, P, np.where(ana, 1.9, 1.0) * (0.032 + 0.028 * rs.random(len(P)) ** 3 + 0.0012 * uz), m, {"faz": rs.random(len(P)), "ana": ana.astype(float)}, ince=2)
    b = komsular([tuple(p) for p in P], 3, 3.4)
    A, B = np.array([P[i] for i, _ in b]), np.array([P[j] for _, j in b])
    m = isiyan("bag")
    t = saat(c, m)
    ak = ((nitelik(m, "u") * 0.6 - t * nitelik(m, "hiz") + nitelik(m, "faz") * 9.0).kesir() - 0.5).can(0.05)
    bagla(m, renkkar(m, [(0.09 + ak * 1.5, "mavi"), (ak * 1.0, "buz")]))
    baglar(c, A, B, 0.006 + 0.0003 * np.hypot(A[:, 0], A[:, 1]), m, {"faz": rs.random(len(b)), "hiz": 0.10 + 0.2 * rs.random(len(b))})
    z = malzeme("zemin", (0.010, 0.018, 0.050), puruz=0.24, parlak=0.45)
    bpy.ops.mesh.primitive_plane_add(size=300)
    bpy.context.object.data.materials.append(z)
    # --- iki dost
    a, q = cabem(c, "kayisi", 1), cabem(c, "nane", 2)
    q["kok"].scale = (0.86,) * 3
    for k, yer, f, buyuk, bas in ((a, (-1.15, 0, 0), 0.0, 1, 0.0), (q, (1.25, 0.15, 0), 1.6, 0.86, 0.22)):
        L = [(ziplama + bas, 0.56, 0.6), (ziplama + bas + 0.72, 0.5, 0.42)]

        def ust(t, L=L):
            for s, u, h in reversed(L):
                if t >= s - 0.28 * u:
                    return zipla(t, s, u, h)
            return 0.0, 1.0
        yonu = lambda t, bas=bas, k=k: math.pi * (1 - yumusak(ara(t, don + bas, don + bas + 0.9))) * (1 if k is a else -1) + math.radians(8 if k is a else -10) * yumusak(ara(t, don + 0.6, don + 1.4))  # noqa: E731
        c.sur(k["kok"], konum=lambda t, yer=yer, ust=ust: (yer[0], yer[1], ust(t)[0] + 0.16 * math.sin(math.pi * ara(t, don + bas, don + bas + 0.45)) ** 2), donus=lambda t, yonu=yonu, f=f: (0, 0.03 * math.sin(t * 1.1 + f), yonu(t)))
        c.sur(k["govde"], olcek=lambda t, ust=ust, f=f: (lambda e: (1 / math.sqrt(e), 1 / math.sqrt(e), e))(ust(t)[1] + 0.014 * math.sin(t * 2.2 + f)))
        for i, e in enumerate(k["anten"]):
            c.sur(e, donus=lambda t, i=i, f=f: (0.10 * math.sin(t * 2.6 + i + f), 0.05 * math.sin(t * 2.1 + f) * (1 if i else -1), 0))
        for e in k["kapak"]:
            c.sur(e, donus=lambda t, f=f: (math.radians(KAPAK + 118 * kirp(t, [don + 1.5 + f * 0.2, don + 4.1, don + 7.0 + f * 0.3, don + 9.3])), 0, 0))
        for i, e in enumerate(k["kol"]):
            s = -1 if i == 0 else 1
            sal = lambda t, s=s, k=k: yumusak(ara(t, ziplama + 1.6, ziplama + 2.0)) * (1 - yumusak(ara(t, ziplama + 6.5, ziplama + 7.0))) if s == (1 if k is a else -1) else 0.0  # noqa: E731
            sev = lambda t, bas=bas: max(yumusak(ara(t, w + bas, w + bas + 0.15)) * (1 - yumusak(ara(t, w + bas + 0.5, w + bas + 0.8))) for w in (ziplama, ziplama + 0.72))  # noqa: E731
            c.sur(e, donus=lambda t, s=s, sal=sal, sev=sev: (0, -s * (math.radians(24) + 2.15 * sal(t) + 0.32 * math.sin(t * 9) * sal(t) + 1.5 * sev(t) + 0.03 * math.sin(t * 2)), 0))
        bakis(c, k, lambda t: (0, -14, 2.4), lambda t, yer=yer: yer)
    # --- ışık: arkadan ağın mavisi, önden dönünce sıcak
    c.isik((0, 7, 3.2), (0, 0, 1.2), (8, 2), 900, "mavi", yansi=0.0)
    c.isik((-6, 3, 4), (0, 0, 1.4), (2, 3), 380, "mor", yansi=0.0)
    c.isik((6, 3, 4), (0, 0, 1.2), (2, 3), 320, "nane", yansi=0.0)
    o = c.isik((-3, -8, 6), (0, 0, 1), (5, 4), 0, "krem", yansi=0.25)
    c.deger(o.data, lambda t: 60 + 1050 * yumusak(ara(t, don - 0.4, don + 1.6)), "energy")
    c.kamera(40, 3.6)
    y_ = [(0, (-0.4, -15.5, 4.8)), (don * 0.6, (0.1, -11.6, 2.9)), (don + 1, (0.2, -12.4, 2.3)), (sure, (0.0, -13.0, 2.5))]
    b_ = [(0, (0.0, 5.0, 2.6)), (don * 0.6, (0.0, 1.6, 1.9)), (don + 1, (0.05, 0.0, 2.75)), (sure, (0.0, 0.0, 2.85))]
    c.cek(lambda t: yol(y_, t), lambda t: yol(b_, t))
    c.deger(c.k.data.dof, lambda t: abs(yol(y_, t)[1]) - 0.8, "focus_distance")
    c.deger(c.k.data.dof, lambda t: 6.0 - 2.6 * yumusak(ara(t, don * 0.5, don)), "aperture_fstop")
    return c
