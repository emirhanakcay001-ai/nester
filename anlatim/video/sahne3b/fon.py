"""2B sahnelerin arkasındaki derinlik: karanlıkta süzülen, odak dışı ışıklar ve uzakta silik bir ağ. Uç uca eklenince dikişsiz döner."""
import numpy as np

from ortak import *


def kur(sure: float = 20.0) -> Cekim:
    c = Cekim("fon", sure, ornek=32, dunya=(0.0030, 0.0062, 0.019), dunya_guc=1.0, parilti=0.5, esik=0.8, bulanik=False)
    rs = np.random.default_rng(9)
    w = 2 * math.pi / sure

    def bulut(n, yer, boy, guc, ad, renkler):
        P = np.stack([rs.uniform(*yer[0], n), rs.uniform(*yer[1], n), rs.uniform(*yer[2], n)], 1)
        m = isiyan(ad)
        t, f, r = saat(c, m), nitelik(m, "faz"), nitelik(m, "renk")
        tit = 0.55 + 0.45 * (t * w * 2.0 + f * 6.2831).sin()
        bagla(m, renkkar(m, [(tit * r.can(0.18), renkler[0]), (tit * (r - 0.5).can(0.18), renkler[1]), (tit * (r - 1.0).can(0.18), renkler[2])]), guc)
        return kureler(c, P, boy[0] + (boy[1] - boy[0]) * rs.random(n) ** 3, m, {"faz": rs.random(n), "renk": rs.choice([0.0, 0.0, 0.5, 1.0], n)}, ince=2), P
    yakin, _ = bulut(60, ((-9, 9), (-4, 3), (-5, 5)), (0.012, 0.035), 5.0, "yakin", ("mavi", "mor", "buz"))
    uzak, P = bulut(900, ((-46, 46), (14, 60), (-24, 24)), (0.03, 0.11), 2.2, "uzak", ("mavi", "mor", "nane"))
    b = komsular([tuple(p) for p in P], 2, 6.5)
    m = isiyan("bag")
    bagla(m, renkkar(m, [(0.10, "mavi")]))
    A, B = np.array([P[i] for i, _ in b]), np.array([P[j] for _, j in b])
    g = baglar(c, A, B, 0.012, m, {"faz": rs.random(len(b))})
    c.sur(yakin, konum=lambda t: (0.55 * math.sin(w * t), 0.3 * math.cos(w * t), 0.35 * math.sin(w * t + 1)))
    for o in (uzak, g):
        c.sur(o, konum=lambda t: (1.6 * math.sin(w * t + 0.6), 0, 0.8 * math.cos(w * t)), donus=lambda t: (0, 0.02 * math.sin(w * t), 0))
    c.kamera(35, 1.2)
    c.k.data.dof.focus_distance = 26.0
    c.cek(lambda t: (0.5 * math.sin(w * t), -14, 0.25 * math.cos(w * t)), lambda t: (0, 20, 0))
    return c
