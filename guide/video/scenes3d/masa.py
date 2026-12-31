"""Domino masası: kelime ikilisi taşıyan taşlar, devrilme fiziği, masa ve masanın altındaki kökler."""
import numpy as np

from ortak import *

GEN, YUK, KAL = 1.02, 2.0, 0.26  # taşın eni (y), yüksekliği (z), kalınlığı (x)
ARALIK = 1.12


def devril(n: int, bas: float, sure: float, hiz: float = 0.9, yer: float = 7.0, aralik: float = ARALIK) -> np.ndarray:
    """Zincirleme devrilme: her taş alt ön kenarında döner, düşerken sıradakini iter. Dönen: [kare][taş] açı (radyan)."""
    dt, kare = 1 / (KARE * 40), int(sure * KARE) + 3
    th, w, x = np.zeros(n), np.zeros(n), np.arange(n) * aralik + KAL
    out, esik = np.zeros((kare, n)), math.atan(KAL / YUK)

    def ucum(i, a):  # taş i'nin üst ön köşesi
        return x[i] + YUK * math.sin(a), YUK * math.cos(a)

    def uzaklik(i, a, b):  # o köşenin, sıradaki taşın arka yüzüne uzaklığı (eksi: içine girmiş)
        cx, cz = ucum(i, a)
        ax, az = x[i + 1] - KAL * math.cos(b), KAL * math.sin(b)
        return -((cx - ax) * math.cos(b) - (cz - az) * math.sin(b))
    for k in range(kare * 40):
        t = k * dt
        if t >= bas:
            if w[0] == 0 and th[0] == 0:
                w[0] = hiz
            for i in range(n):
                if w[i] or th[i]:
                    w[i] += yer * math.sin(th[i] - esik * 0.15) * dt
                    th[i] += w[i] * dt
                    if th[i] >= math.pi / 2:
                        th[i], w[i] = math.pi / 2, 0.0
            for i in range(n - 1):
                if uzaklik(i, th[i], th[i + 1]) < 0:
                    lo, hi = th[i + 1], math.pi / 2
                    if uzaklik(i, th[i], hi) < 0:  # sıradaki yere yatmış: üstüne yaslanır
                        a, b = 0.0, th[i]
                        for _ in range(30):
                            m = (a + b) / 2
                            a, b = (m, b) if uzaklik(i, m, th[i + 1]) >= 0 else (a, m)
                        th[i], w[i] = a, 0.0
                        continue
                    for _ in range(30):
                        m = (lo + hi) / 2
                        lo, hi = (lo, m) if uzaklik(i, th[i], m) >= 0 else (m, hi)
                    w[i + 1] = max(w[i + 1], min(6.0, (hi - th[i + 1]) / dt * 0.5), w[i] * 0.92)
                    th[i + 1], w[i] = hi, w[i] * 0.985
        if k % 40 == 0:
            out[k // 40] = th
    return out


MUREKKEP = {"mavi": (0.012, 0.085, 0.50), "mor": (0.14, 0.03, 0.52), "nane": (0.0, 0.20, 0.15), "kayisi": (0.60, 0.13, 0.005), "altin": (0.42, 0.20, 0.0)}  # taşın üstündeki yazı


class Taslar:
    """Bir sıra domino. ``renk``: yazının rengi; devrilen taşın yazısı mercana döner."""

    def __init__(self, c: Cekim, ikili: list[tuple[str, str]], yer=(0.0, 0.0), renk="mavi", aralik: float = ARALIK, yon: float = 1.0, boy: float = 0.40, bak: float = 0.0, ters_arka: bool = False):
        self.c, self.n, self.aralik, self.yer = c, len(ikili), aralik, yer
        self.kok, self.donen, self.isik = [], [], []
        fildisi = bpy.data.materials.get("fildisi") or malzeme("fildisi", (0.90, 0.89, 0.85), puruz=0.30, parlak=0.45, kat=0.4)
        for i, (a, b) in enumerate(ikili):
            k = c.bos((yer[0] + i * aralik * yon + KAL * yon, yer[1], 0))
            if bak:  # taşlar kameraya doğru çevrili durur
                k.rotation_euler = (0, 0, bak)
                k = c.bos(ust=k)
            if yon < 0:
                k.rotation_euler = (0, 0, math.pi)
            bpy.ops.mesh.primitive_cube_add(size=1)
            o = bpy.context.object
            for v in o.data.vertices:
                v.co = (v.co.x * KAL, v.co.y * GEN, v.co.z * YUK)
            o.data.materials.append(fildisi)
            pah(o, 0.055, 5)
            yumusat(o)
            o.parent, o.location = k, (-KAL / 2, 0, YUK / 2)
            m = malzeme(f"yazi_{yer}_{i}", MUREKKEP[renk], puruz=0.5)
            for yuz, don in ((-KAL / 2 - 0.004, -math.pi / 2), (KAL / 2 + 0.004, math.pi / 2)):
                for metin, z in ((b, 0.5), (a, -0.5)) if ters_arka and yuz > 0 else ((a, 0.5), (b, -0.5)):
                    en = max(len(metin), 3)
                    t = yazi(c, metin, min(boy, 0.92 / (0.56 * en)), m, kalin=0.004, pahli=0.0, konum=(yuz, 0, z * YUK / 2), ust=o)
                    t.rotation_euler = (math.pi / 2, 0, don)
                bpy.ops.mesh.primitive_cube_add(size=1)
                q = bpy.context.object
                q.scale, q.parent, q.location = (0.012, GEN * 0.74, 0.022), o, (yuz, 0, 0)
                q.data.materials.append(m)
            self.kok.append(k)
            self.donen.append(k)
            self.isik.append((m, renk))
        self.boya(lambda i, t: 0.0)

    def boya(self, f) -> None:
        """f(i, t): 0 sakin (dilin rengi), 1 bozuk (mercan)."""
        for i, (m, renk) in enumerate(self.isik):
            b, a0, a1, m0, m1 = bsdf(m), RENK[renk], RENK["mercan"], MUREKKEP[renk], (0.55, 0.02, 0.01)
            for k in range(-1, self.c.s.frame_end + 2, 2):
                x = f(i, k / KARE)
                b.inputs["Emission Color"].default_value = (*karis(a0, a1, x), 1)
                b.inputs["Emission Strength"].default_value = 0.05 + 2.6 * x
                b.inputs["Base Color"].default_value = (*karis(m0, m1, x), 1)
                b.inputs["Base Color"].keyframe_insert("default_value", frame=k)
                b.inputs["Emission Color"].keyframe_insert("default_value", frame=k)
                b.inputs["Emission Strength"].keyframe_insert("default_value", frame=k)

    def devir(self, bas: float, **kw) -> np.ndarray:
        """Sırayı devirir; açıları döndürür."""
        A = devril(self.n, bas, self.c.sure + 0.2, aralik=self.aralik, **kw)
        for i, k in enumerate(self.donen):
            z = k.rotation_euler.z
            for f in range(len(A)):
                k.rotation_euler = (0, float(A[f, i]), z)
                if f < 2 or abs(A[f, i] - A[f - 1, i]) > 1e-6 or (f + 1 < len(A) and abs(A[f + 1, i] - A[f, i]) > 1e-6):
                    k.keyframe_insert("rotation_euler", frame=f)
        bas_ = [next((f for f in range(len(A)) if A[f, i] > 0.06), 10**6) / KARE for i in range(self.n)]
        self.boya(lambda i, t: yumusak(ara(t, bas_[i], bas_[i] + 0.5)))
        self.c.olaylar += [["tas", round(t, 3), round(self.yer[0] + i * self.aralik, 2)] for i, t in enumerate(bas_) if i and t < self.c.sure]
        yere = next((f for f in range(len(A)) if A[f, -1] > 1.45), None)
        if yere and yere / KARE < self.c.sure:
            self.c.olaylar.append(["yere", round(yere / KARE, 3), round(self.yer[0] + self.n * self.aralik, 2)])
        return A

    def salla(self, bas: float, genlik: float = 0.07) -> None:
        """Devrilmeden sallanır."""
        for i, k in enumerate(self.donen):
            z, g = k.rotation_euler.z, genlik * (0.7 + 0.5 * random.random())
            f = lambda t, i=i, g=g: g * math.exp(-max(0, t - bas - 0.13 * i) * 1.1) * math.sin(max(0, t - bas - 0.13 * i) * 9.5)  # noqa: E731
            self.c.sur(k, donus=lambda t, f=f, z=z: (0, f(t), z))


def masa(c: Cekim, x0: float, x1: float, y0: float = -2.6, y1: float = 4.6):
    """Koyu, ince, yuvarlak kenarlı masa; üstü mat ayna gibi."""
    m = malzeme("masa", (0.012, 0.020, 0.052), puruz=0.22, parlak=0.5, kat=0.3)
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, -0.16))
    o = bpy.context.object
    for v in o.data.vertices:
        v.co = (v.co.x * (x1 - x0), v.co.y * (y1 - y0), v.co.z * 0.32)
    o.data.materials.append(m)
    pah(o, 0.12, 5)
    yumusat(o)
    return o


def kokler(c: Cekim, a: list[tuple], b: list[tuple], nabiz: list[tuple[float, float]], derin: float = 3.4, renk="mavi", hedef="mercan", tohum: int = 3, kisik: float = 0.05, belir: float | None = None):
    """Masanın altından, a noktalarını b noktalarına bağlayan kökler. ``nabiz``: (başlama anı, süre) — ışık a'dan b'ye akar. ``belir``: köklerin görünmeye başladığı an."""
    rs = np.random.default_rng(tohum)
    ax, bx = np.array(a), np.array(b)
    orta = (ax.mean(0) + bx.mean(0)) / 2 + np.array([0, 0.3, -derin])
    g1, g2 = karis(tuple(ax.mean(0)), tuple(orta), 0.42), karis(tuple(bx.mean(0)), tuple(orta), 0.42)
    g1, g2 = (g1[0], g1[1], -derin * 0.62), (g2[0], g2[1], -derin * 0.62)
    A, B, U0, U1, K = [], [], [], [], []

    def dal(n, u0, u1, k0, k1, titre):
        """Yumuşak, hafif titrek bir kök; u: baştan sona yolun payı."""
        N = 34
        e = np.cumsum(rs.normal(size=(N + 13, 3)) * titre * 2.4, 0)
        e = np.stack([np.convolve(e[:, j], np.hanning(13) / np.hanning(13).sum(), "valid") for j in range(3)], 1)  # yumuşak kıvrım
        e -= np.linspace(0, 1, N + 1)[:, None] * e[-1]
        p = [np.array(yol([(i / (len(n) - 1), tuple(q)) for i, q in enumerate(n)], t / N)) + e[t] for t in range(N + 1)]
        for q in p:
            q[2] = min(q[2], -0.34)  # masanın üstüne çıkmasın
        for i in range(N):
            A.append(p[i])
            B.append(p[i + 1])
            U0.append(u0 + (u1 - u0) * i / N)
            U1.append(u0 + (u1 - u0) * (i + 1) / N)
            K.append(k0 + (k1 - k0) * i / N)
    for p in ax:
        for q in range(2):
            dal([p, p + np.array([rs.normal() * 0.3, rs.normal() * 0.25, -0.9]), np.array(g1) + rs.normal(size=3) * 0.12], 0.0, 0.36, 0.024, 0.055, 0.022)
    for q in range(7):
        s = rs.normal(size=3) * np.array([0.3, 0.45, 0.25])
        dal([np.array(g1) + s * 0.12, orta + s * 1.9, np.array(g2) + s * 0.12], 0.36, 0.64, 0.055, 0.055, 0.035)
    for p in bx:
        for q in range(2):
            dal([np.array(g2) + rs.normal(size=3) * 0.12, p + np.array([rs.normal() * 0.3, rs.normal() * 0.25, -0.9]), p], 0.64, 1.0, 0.055, 0.024, 0.022)
    for q in range(26):  # hiçbir yere varmayan ince kılcallar
        i = rs.integers(len(A))
        p = A[i]
        dal([p, p + rs.normal(size=3) * 0.5 + np.array([0, 0, -0.2]), p + rs.normal(size=3) * 0.9 + np.array([0, 0, -0.9])], U0[i], U0[i] + 0.12, 0.014, 0.003, 0.012)
    for g in (g1, g2):  # dalların birleştiği boğum
        for q in range(9):
            y = rs.normal(size=3)
            y /= np.linalg.norm(y)
            A.append(np.array(g) - y * 0.17)
            B.append(np.array(g) + y * 0.17)
            v = 0.36 if g is g1 else 0.64
            U0.append(v), U1.append(v), K.append(0.105)
    m = isiyan(f"kok_{tohum}")
    u = nitelik(m, "yol")
    isik = None
    for bas, sure in nabiz:
        t = saat(c, m, lambda t, bas=bas, sure=sure: ara(t, bas, bas + sure) * 1.35 - 0.12)
        n = (u - t).can(0.06) + (1.0 - (u - t).basamak(-0.02, 0.0)) * 0.13
        isik = n if isik is None else isik + n
    isik = isik * (1.0 - u.basamak(0.99, 1.03) * 0.8)  # uçtaki kılcallar parlamasın
    ku = u.basamak(0.42, 0.66)
    f = m.node_tree.nodes.new("ShaderNodeLayerWeight")  # kenara doğru kararır: boru yuvarlak görünür
    f.inputs["Blend"].default_value = 0.35
    yuz = ((1.0 - D(m, f.outputs["Facing"])) ** 1.6 * 1.25 + 0.06)
    bagla(m, renkkar(m, [((1.0 - ku) * (isik * 9.0 + kisik) * yuz, renk), (ku * (isik * 9.0 + kisik) * yuz, hedef), (isik * isik * isik * yuz * 9.0, "buz")]))
    # u niteliği uçtan uca sürsün diye her çubuğun iki ucuna kendi değeri yazılır
    o = baglar(c, A, B, K, m, kose=6)
    yolu = np.concatenate([np.repeat(np.array(U0)[:, None], 6, 1), np.repeat(np.array(U1)[:, None], 6, 1)], 1).ravel()
    o.data.attributes.new("yol", "FLOAT", "POINT").data.foreach_set("value", yolu.astype(np.float32))
    if belir is not None:  # masanın içinden aşağı doğru uzarlar
        c.sur(o, olcek=lambda t: (1.0, 1.0, 0.02 + 0.98 * yumusak(ara(t, belir, belir + 1.8))))
    return o


def hayalet(c: Cekim, sira: Taslar, bas: float, sil: float | None = None, renk="mavi", **kw):
    """Taşların henüz olmamış devrilmesi: saydam, ışıklı kopyalar."""
    A = devril(sira.n, bas, c.sure + 0.2, aralik=sira.aralik, **kw)
    m = bpy.data.materials.new("hayalet")
    m.use_nodes = True
    m.surface_render_method = "BLENDED"
    N, L = m.node_tree.nodes, m.node_tree.links
    N.clear()
    e, t, x, o, f = (N.new(n) for n in ("ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeOutputMaterial", "ShaderNodeLayerWeight"))
    f.inputs["Blend"].default_value = 0.25
    e.inputs["Color"].default_value = (*RENK[renk], 1)
    g = saat(c, m, lambda t: yumusak(ara(t, bas - 0.6, bas)) * (1 - (yumusak(ara(t, sil, sil + 0.6)) if sil else 0)))
    kenar = D(m, f.outputs["Facing"])
    L.new((kenar * kenar * 2.6 + 0.35).y, e.inputs["Strength"])
    L.new((g * (kenar * 0.75 + 0.16)).kirp().y, x.inputs[0])
    L.new(t.outputs[0], x.inputs[1])
    L.new(e.outputs[0], x.inputs[2])
    L.new(x.outputs[0], o.inputs["Surface"])
    for i in range(sira.n):
        k = c.bos(sira.kok[i].location)
        bpy.ops.mesh.primitive_cube_add(size=1)
        q = bpy.context.object
        for v in q.data.vertices:
            v.co = (v.co.x * KAL * 1.03, v.co.y * GEN * 1.03, v.co.z * YUK * 1.01)
        q.data.materials.append(m)
        pah(q, 0.055, 4)
        yumusat(q)
        q.visible_shadow = False
        q.parent, q.location = k, (-KAL / 2, 0, YUK / 2)
        for fr in range(len(A)):
            k.rotation_euler = (0, float(A[fr, i]), 0)
            k.keyframe_insert("rotation_euler", frame=fr)
    return A


def kubbe(c: Cekim, orta, yaricap, bas: float, carpma: list[float] = (), renk="nane"):
    """Enerji kalkanı: altıgen dokulu saydam kubbe; ``bas`` anında alttan yukarı örülür, ``carpma`` anlarında dalgalanır."""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6, radius=1)
    o = bpy.context.object
    import bmesh
    b = bmesh.new()
    b.from_mesh(o.data)
    bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.z < -0.02], context="VERTS")
    b.to_mesh(o.data)
    b.free()
    yumusat(o)
    o.location, o.scale, o.visible_shadow = orta, yaricap, False
    m = bpy.data.materials.new("kubbe")
    m.use_nodes = True
    m.surface_render_method = "BLENDED"
    N, L = m.node_tree.nodes, m.node_tree.links
    N.clear()
    e, t, x, c_, f, k, v = (N.new(n) for n in ("ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeOutputMaterial", "ShaderNodeLayerWeight", "ShaderNodeTexCoord", "ShaderNodeTexVoronoi"))
    f.inputs["Blend"].default_value = 0.42
    v.feature, v.inputs["Scale"].default_value, v.inputs["Randomness"].default_value = "DISTANCE_TO_EDGE", 5.2, 0.12
    L.new(k.outputs["Object"], v.inputs["Vector"])
    ax, _, z = ayir(m, k.outputs["Object"])
    q = saat(c, m, lambda t: 1.25 * yumusak(ara(t, bas, bas + 1.1)) - 0.12)
    orul, cephe = 1.0 - (z - q).basamak(-0.05, 0.0), (z - q).can(0.05)
    cizgi = 1.0 - D(m, v.outputs["Distance"]).basamak(0.0, 0.035)
    kenar = D(m, f.outputs["Facing"])
    guc = kenar * kenar * 0.8 + cizgi * 0.42 + 0.03
    for a in carpma:
        r = saat(c, m, lambda t, a=a: 2.4 * max(0.0, t - a) if t > a else -5.0)
        s = saat(c, m, lambda t, a=a: math.exp(-max(0.0, t - a) * 2.0) if t > a else 0.0)
        guc = guc + ((ax + 1.0) - r).can(0.16) * s * (cizgi * 3.0 + 0.8)
    guc = guc * orul + cephe * 2.2
    L.new(renkkar(m, [(1.0, renk), (cephe * 0.8, "buz")]), e.inputs["Color"])
    L.new((guc * 2.4 + 0.2).y, e.inputs["Strength"])
    L.new((guc * 0.75).kirp().y, x.inputs[0])
    L.new(t.outputs[0], x.inputs[1])
    L.new(e.outputs[0], x.inputs[2])
    L.new(x.outputs[0], c_.inputs["Surface"])
    o.data.materials.append(m)
    return o
