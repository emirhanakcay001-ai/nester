"""Modelin içinde uçuş: üç boyutlu ağ, bağlarda akan üç renk (aynı yolları paylaşan bilgiler), aralarda yüzen sayılar."""
import numpy as np

from ortak import *


def kur(sure: float = 14.0, sayi: float = 3.0) -> Cekim:
    """``sayi``: sayıların ışıdığı an."""
    c = Cekim("ucus", sure, ornek=40, dunya=(0.003, 0.006, 0.018), dunya_guc=1.0, parilti=0.6, esik=0.85, boy=0.62)
    rs, boy = np.random.default_rng(4), 74.0
    P: list = []
    izgara: dict = {}
    for _ in range(26000):
        if len(P) >= 3600:
            break
        r, a, y = 13.5 * rs.random() ** 0.55, rs.uniform(0, 2 * math.pi), rs.uniform(-6, boy)
        p = np.array([r * math.cos(a) * 1.35, y, r * math.sin(a)])
        if np.hypot(p[0] - 1.1 * math.sin(y * 0.10), p[2] - 0.8 * math.cos(y * 0.083)) < 0.85:  # kameranın yolu açık kalsın
            continue
        h = tuple((p // 1.1).astype(int))
        if all(np.sum((p - q) ** 2) > 0.82 for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1) for q in izgara.get((h[0] + i, h[1] + j, h[2] + k), ())):
            P.append(p)
            izgara.setdefault(h, []).append(p)
    P = np.array(P)
    ana = rs.random(len(P)) < 0.05
    m = isiyan("dugum")
    t, faz, a_ = saat(c, m), nitelik(m, "faz"), nitelik(m, "ana")
    tit = (0.7 + 0.3 * (t * 1.7 + faz * 40.0).sin()) * sis(m, 13.0) * 1.7
    bagla(m, renkkar(m, [(tit * (0.35 + faz * 0.5 + a_ * 1.4), "mavi"), (tit * a_ * 1.2, "buz"), (tit * faz.basamak(0.75, 0.95) * 0.8, "mor"), (tit * (1.0 - faz.basamak(0.05, 0.14)) * 1.1, "altin")]))
    kureler(c, P, np.where(ana, 0.13, 0.045 + 0.04 * rs.random(len(P)) ** 2), m, {"faz": rs.random(len(P)), "ana": ana.astype(float)}, ince=2)
    b = komsular([tuple(p) for p in P], 3, 2.6)
    A, B = np.array([P[i] for i, _ in b]), np.array([P[j] for _, j in b])
    m = isiyan("bag")
    t, u = saat(c, m), nitelik(m, "u")
    ak = [((u * 0.5 - t * nitelik(m, f"h{i}") + nitelik(m, f"f{i}")).kesir() - 0.5).can(0.05) for i in range(3)]
    s_ = sis(m, 11.0)
    bagla(m, renkkar(m, [(s_ * 0.06, "mavi"), (ak[0] * s_ * 3.6, "mavi"), (ak[1] * s_ * 3.2, "altin"), (ak[2] * s_ * 3.2, "mor")]))
    baglar(c, A, B, 0.0085, m, {f"h{i}": 0.12 + 0.3 * rs.random(len(b)) for i in range(3)} | {f"f{i}": rs.random(len(b)) for i in range(3)})
    # --- yüzen sayılar
    m = isiyan("sayi")
    g = saat(c, m, lambda t: 0.25 + 2.3 * yumusak(ara(t, sayi - 0.3, sayi + 0.9)) - 1.3 * yumusak(ara(t, sayi + 3.2, sayi + 5.5)))
    bagla(m, renkkar(m, [(1.0, "buz")]), g * sis(m, 12.0) * 1.8)
    for i in range(210):
        y = rs.uniform(2, boy * 0.85)
        r, a = rs.uniform(1.3, 5.2), rs.uniform(0, 2 * math.pi)
        s = f"{rs.normal() * 0.09:+.4f}".replace("-", "−").replace(".", ",")
        o = yazi(c, s, 0.16 + 0.1 * rs.random(), m, kalin=0.0, pahli=0.0, konum=(1.1 * math.sin(y * 0.10) + r * math.cos(a) * 1.3, y, 0.8 * math.cos(y * 0.083) + r * math.sin(a)))
        o.rotation_euler = (math.pi / 2, 0, 0)
    c.kamera(24, 3.2)
    son = boy - 21.0  # kamera çekimin sonunda da ağın içindedir; önünde hep görünecek düğüm kalır
    ivme = max(0.0, (son + 4.0 - 2.45 * sure) / sure**2)
    hiz = lambda t: -4.0 + min(2.45, (son + 4.0) / sure) * t + ivme * t * t  # noqa: E731
    yer = lambda y: (1.1 * math.sin(y * 0.10), y, 0.8 * math.cos(y * 0.083))  # noqa: E731
    c.cek(lambda t: yer(hiz(t)), lambda t: tuple(a + b for a, b in zip(yer(hiz(t) + 7), (0, 0, 0))), egim=lambda t: 0.10 * math.sin(t * 0.45))
    c.k.data.dof.focus_distance = 6.5
    return c
