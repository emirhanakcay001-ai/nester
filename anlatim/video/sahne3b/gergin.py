"""Gergin ağ: bir düğüm çekilir, uzaktakiler de kımıldar; bırakılınca dalga bütün ağı dolaşır."""
import numpy as np

from ortak import *


def kur(sure: float = 15.0, cek: float = 2.2, birak: float = 7.4) -> Cekim:
    c = Cekim("gergin", sure, ornek=40, dunya=(0.004, 0.008, 0.024), dunya_guc=1.0, parilti=0.55, esik=0.85, boy=0.6)
    G, Y, ar = 58, 40, 0.62
    P = np.array([((i - G / 2 + 0.5 * (j % 2)) * ar, (j - Y / 2) * ar * 0.866, 0.0) for j in range(Y) for i in range(G)], np.float64)
    ix = lambda i, j: j * G + i  # noqa: E731
    b = [(ix(i, j), ix(i + 1, j)) for j in range(Y) for i in range(G - 1)] + [(ix(i, j), ix(i + d, j + 1)) for j in range(Y - 1) for i in range(G) for d in ((0, 1) if j % 2 else (-1, 0)) if 0 <= i + d < G]
    b = np.array(b)
    h0 = int(np.argmin(np.hypot(P[:, 0] - 0.4, P[:, 1] + 1.4)))
    uz = np.hypot(P[:, 0] - P[h0, 0], P[:, 1] - P[h0, 1])
    kenar = np.clip(np.minimum(np.minimum(P[:, 0].max() - P[:, 0], P[:, 0] - P[:, 0].min()), np.minimum(P[:, 1].max() - P[:, 1], P[:, 1] - P[:, 1].min())) / 2.2, 0, 1)

    def yuks(t: float) -> np.ndarray:
        """Çekilen düğüm yükselir; bırakılınca halkalar yayılır ve söner."""
        e = 3.1 * yumusak(ara(t, cek, cek + 1.7)) + 0.16 * math.sin(max(0, t - cek - 1.7) * 2.0) * (t < birak)
        if t < birak:
            gec = np.clip((t - cek) * 7.5 - uz, 0, 1) if t > cek else np.zeros_like(uz)
            return e * (0.36 * np.exp(-uz / 0.75) + 0.64 * np.exp(-uz / 4.6)) * (0.25 + 0.75 * gec) * kenar
        s = t - birak
        ilk = 3.1 * (0.36 * np.exp(-uz / 0.75) + 0.64 * np.exp(-uz / 4.6))
        halka = 1.15 * np.exp(-((uz - 6.0 * s) / 1.5) ** 2) * math.exp(-s * 0.42) * np.cos((uz - 6.0 * s) * 1.7)
        return (ilk * math.exp(-s * 1.6) * math.cos(s * 7.2) + halka * min(1, s * 3)) * kenar
    m = isiyan("dugum")
    k = nitelik(m, "kim")
    o = nitelik(m, "oz")
    bagla(m, renkkar(m, [(0.42 - k * 0.2, "mavi"), (k * 1.25, "kayisi"), (k * 0.35, "altin"), (o * 7.0, "buz")]))
    dug = kureler(c, P, np.where(np.arange(len(P)) == h0, 0.15, 0.062), m, {"kim": np.zeros(len(P)), "oz": (np.arange(len(P)) == h0).astype(float)}, ince=2)
    m = isiyan("bag")
    k = nitelik(m, "kim")
    bagla(m, renkkar(m, [(0.085, "mavi"), (k * 0.42, "kayisi"), (k * 0.10, "altin")]))
    cub = baglar(c, P[b[:, 0]], P[b[:, 1]], 0.0135, m, {"kim": np.zeros(len(b))})
    D0 = np.empty(len(dug.data.vertices) * 3, np.float32)
    dug.data.vertices.foreach_get("co", D0)
    D0, nd = D0.reshape(-1, 3), len(dug.data.vertices) // len(P)
    C0 = np.empty(len(cub.data.vertices) * 3, np.float32)
    cub.data.vertices.foreach_get("co", C0)
    C0 = C0.reshape(-1, 3)
    ip = yazi_ipi(c, m)

    def kare(t: float) -> None:
        z = yuks(t)
        hiz = np.abs(z - yuks(t - 0.05)) / 0.05
        kim = np.clip(np.abs(z) * 0.42 + hiz * 0.30, 0, 1.3)
        v = D0.copy()
        v[:, 2] += np.repeat(z, nd)
        dug.data.vertices.foreach_set("co", v.ravel())
        dug.data.attributes["kim"].data.foreach_set("value", np.repeat(kim, nd).astype(np.float32))
        v = C0.reshape(len(b), 8, 3).copy()
        v[:, :4, 2] += z[b[:, 0], None]
        v[:, 4:, 2] += z[b[:, 1], None]
        cub.data.vertices.foreach_set("co", v.reshape(-1, 3).ravel())
        cub.data.attributes["kim"].data.foreach_set("value", np.repeat((kim[b[:, 0]] + kim[b[:, 1]]) / 2, 8).astype(np.float32))
        dug.data.update()
        cub.data.update()
        ip.location, ip.scale = (P[h0, 0], P[h0, 1], z[h0] + 0.1), (1, 1, 1 if cek - 0.3 < t < birak else 0.0001)
    c.her_kare.append(kare)
    c.iz("cekilen", lambda t: (P[h0, 0], P[h0, 1], float(yuks(t)[h0]) + 0.1))
    for ad, x, y in (("uzak1", -4.4, 1.0), ("uzak2", 5.2, 2.2)):
        h = int(np.argmin(np.hypot(P[:, 0] - x, P[:, 1] - y)))
        c.iz(ad, lambda t, h=h: (P[h, 0], P[h, 1], float(yuks(t)[h]) + 0.05))
    c.kamera(34, 4.0)
    yer = [(0, (-5.6, -11.5, 4.9)), (cek + 1.8, (-3.6, -10.4, 3.7)), (birak, (-0.6, -10.6, 3.6)), (birak + 3, (2.4, -12.4, 6.0)), (sure, (4.2, -13.6, 7.4))]
    bak = [(0, (0, 0.6, -0.2)), (cek + 1.8, (0.3, 0.2, 0.9)), (birak, (0.3, 0.2, 0.8)), (birak + 3, (0.2, 1.4, 0.0)), (sure, (0, 1.9, 0))]
    c.cek(lambda t: yol(yer, t), lambda t: yol(bak, t))
    c.deger(c.k.data.dof, lambda t: (Vector(yol(yer, t)) - Vector((P[h0, 0], P[h0, 1], 1))).length, "focus_distance")
    return c


def yazi_ipi(c: Cekim, _):
    """Düğümü yukarı çeken ışık ipi."""
    m = isiyan("ip")
    bagla(m, renkkar(m, [(5.0, "buz")]))
    return boru(c, [(0, 0, 0), (0, 0, 16)], 0.018, m)
