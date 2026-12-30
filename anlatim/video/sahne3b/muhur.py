"""Mühür: ön kayıt sayfası masada; mum damlar, damga iner, kalkınca geriye mühür kalır. Sayfadaki satırlar gerçek ön kayıttandır."""
import numpy as np

from ortak import *

KAGIT = Path(__file__).with_name("kagit.png")  # kagit.py yazar


def halka(c: Cekim, noktalar, mat, dilim: int = 96, ust=None):
    """(yarıçap, yükseklik) kesitinden dönel gövde."""
    K, Y, n = [], [], len(noktalar)
    for i in range(dilim):
        a = 2 * math.pi * i / dilim
        K += [(r * math.cos(a), r * math.sin(a), z) for r, z in noktalar]
    for i in range(dilim):
        j = (i + 1) % dilim
        Y += [(i * n + k, j * n + k, j * n + k + 1, i * n + k + 1) for k in range(n - 1)]
    o = c.ekle(ag("donel", K, Y, mat), "donel", ust=ust)
    yumusat(o)
    return o


def kur(sure: float = 9.0, bas: float = 3.4, damla: float = 1.6) -> Cekim:
    """``damla``: mumun döküldüğü, ``bas``: damganın değdiği an."""
    c = Cekim("muhur", sure, ornek=56, dunya=(0.006, 0.010, 0.026), dunya_guc=1.0, parilti=0.4, esik=1.0)
    c.studyo([((0.5, -0.6, 1), 0.5, "kemik", 1.2), ((-1, 0.4, 0.5), 0.45, "mavi", 1.1), ((1, 0.8, 0.3), 0.3, "altin", 0.9)], 1.0)
    rs = np.random.default_rng(3)
    z = malzeme("masa", (0.016, 0.022, 0.050), puruz=0.35, parlak=0.4)
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -0.01))
    bpy.context.object.data.materials.append(z)
    # --- kâğıt: hafif kıvrık, üstünde gerçek ön kayıt
    N, M, W, H = 60, 80, 6.0, 8.4
    K = [((i / N - 0.5) * W, (j / M - 0.5) * H, 0.015 + 0.20 * max(0, (abs(i / N - 0.5) - 0.36) * 2 + (abs(j / M - 0.5) - 0.38) * 1.8) ** 2) for j in range(M + 1) for i in range(N + 1)]
    Y = [(j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(M) for i in range(N)]
    km = malzeme("kagit", (0.92, 0.89, 0.80), puruz=0.8, parlak=0.15)
    kg = c.ekle(ag("kagit", K, Y, km), "kagit")
    uv = kg.data.uv_layers.new(name="uv")
    for lp in kg.data.loops:
        v = kg.data.vertices[lp.vertex_index].co
        uv.data[lp.index].uv = (v.x / W + 0.5, v.y / H + 0.5)
    yumusat(kg)
    if KAGIT.is_file():
        t = km.node_tree.nodes.new("ShaderNodeTexImage")
        t.image = bpy.data.images.load(str(KAGIT))
        km.node_tree.links.new(t.outputs["Color"], bsdf(km).inputs["Base Color"])
    kg.rotation_euler = (0, 0, math.radians(-7))
    yer = Vector((1.35, -2.55, 0.03))
    # --- mum: önce damla, sonra mühür
    mum = malzeme("mum", (0.40, 0.012, 0.012), puruz=0.20, parlak=0.6, sss=0.25, kat=0.7)
    kok = c.bos(tuple(yer))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=1)
    b = bpy.context.object
    for v in b.data.vertices:
        a = math.atan2(v.co.y, v.co.x)
        r = 1 + 0.07 * math.sin(3 * a + 1) + 0.05 * math.sin(5 * a + 2.2) + 0.03 * math.sin(8 * a)
        v.co = (v.co.x * 0.98 * r, v.co.y * 0.98 * r, max(0, v.co.z) * 0.36)
    b.data.materials.append(mum)
    yumusat(b)
    b.parent = kok
    dam = lambda t: yumusak(ara(t, damla, damla + 1.0))  # noqa: E731
    c.sur(b, olcek=lambda t: (max(0.001, 0.86 * dam(t)),) * 2 + (max(0.001, dam(t) * (1.0 if t < bas else max(0.05, 1 - (t - bas) / 0.10))),))
    # mühür: kenarı taşmış, ortası çukur, içinde kabartma N
    K, Y, n, L = [], [], 160, []
    kes = [(0.0, 0.10), (0.60, 0.10), (0.64, 0.12), (0.67, 0.20), (0.74, 0.265), (0.86, 0.255), (0.98, 0.17), (1.05, 0.05), (1.06, 0.0)]
    for i in range(n):
        a = 2 * math.pi * i / n
        d = 0.10 * math.sin(3 * a + 1) + 0.07 * math.sin(5 * a + 2.2) + 0.045 * math.sin(9 * a + 0.6)
        for r, h in kes:
            k = max(0, (r - 0.70) / 0.36)
            K.append((r * (1 + d * k) * math.cos(a), r * (1 + d * k) * math.sin(a), h * (1 + 0.35 * d * k)))
    for i in range(n):
        j = (i + 1) % n
        Y += [(i * len(kes) + k, j * len(kes) + k, j * len(kes) + k + 1, i * len(kes) + k + 1) for k in range(len(kes) - 1)]
    s = c.ekle(ag("muhur", K, Y, mum), "muhur", ust=kok)
    yumusat(s)
    h = yazi(c, "N", 0.86, mum, kalin=0.035, pahli=0.018, konum=(0, -0.02, 0.10), ust=kok)
    hal = halka(c, [(0.53, 0.10), (0.535, 0.13), (0.565, 0.13), (0.57, 0.10)], mum, ust=kok)
    for o in (s, h, hal):
        c.sur(o, olcek=lambda t: 0.80 + 0.20 * cik(ara(t, bas - 0.05, bas + 0.16)) if t >= bas - 0.05 else 0.0001)
    # --- damga: pirinç baş, ahşap sap
    pir = malzeme("pirinc", (0.86, 0.55, 0.20), metal=1.0, puruz=0.22)
    ah = malzeme("ahsap", (0.16, 0.05, 0.02), puruz=0.25, parlak=0.5, kat=0.8)
    d = c.bos()
    halka(c, [(0.0, 0.0), (0.58, 0.0), (0.62, 0.03), (0.62, 0.34), (0.56, 0.42), (0.36, 0.56), (0.30, 0.74), (0.34, 0.80), (0.30, 0.86)], pir, ust=d)
    halka(c, [(0.29, 0.84), (0.33, 0.95), (0.44, 1.35), (0.47, 1.75), (0.40, 2.20), (0.30, 2.55), (0.31, 2.72), (0.44, 2.98), (0.47, 3.22), (0.36, 3.46), (0.0, 3.56)], ah, ust=d)

    def el(t):
        iner, kalk = gir(ara(t, bas - 1.25, bas)), yumusak(ara(t, bas + 0.75, bas + 2.1))
        return (yer.x + 1.5 * (1 - yumusak(ara(t, bas - 1.9, bas - 0.6))) + 2.4 * kalk, yer.y - 0.6 * kalk, yer.z + 0.10 + 5.6 * (1 - iner) + 5.6 * kalk ** 1.5)
    c.sur(d, konum=el, donus=lambda t: (0, math.radians(10 * (1 - yumusak(ara(t, bas - 1.6, bas - 0.4))) + 16 * yumusak(ara(t, bas + 0.8, bas + 2.1))), 0))
    # --- ışık halkası: damga değince
    m = isiyan("halka")
    g = saat(c, m, lambda t: 7 * math.exp(-(t - bas) * 3.2) if t >= bas else 0)
    bagla(m, renkkar(m, [(1.0, "altin")]), g)
    q = halka(c, [(1.0, 0.03), (1.03, 0.045), (1.06, 0.03)], m, ust=kok)
    c.sur(q, olcek=lambda t: 0.9 + 3.6 * cik(ara(t, bas, bas + 1.3)) if bas <= t < bas + 1.2 else 0.0001)
    c.isik((-3, -6, 8), (0, -1, 0), (4, 3), 900, "krem")
    c.isik((6, 3, 5), (1, -1, 0), (1.5, 5), 420, "mavi")
    c.isik((1.2, -7, 1.6), (1.3, -2.5, 0.2), (3, 0.6), 130, "altin")
    c.kamera(44, 3.2)
    y_ = [(0, (-2.6, -9.6, 6.6)), (bas - 0.6, (0.2, -8.4, 3.7)), (bas + 1.2, (0.6, -7.6, 3.2)), (sure, (1.1, -6.6, 3.3))]
    b_ = [(0, (-0.1, 0.4, 0)), (bas - 0.6, (1.0, -2.2, 0.4)), (bas + 1.2, (1.3, -2.5, 0.2)), (sure, (1.35, -2.5, 0.05))]
    c.cek(lambda t: yol(y_, t), lambda t: yol(b_, t))
    c.deger(c.k.data.dof, lambda t: (Vector(yol(y_, t)) - (Vector((0, 0.5, 0)) if t < bas - 2 else yer)).length if not bas - 2 <= t <= bas - 0.8 else karis((Vector(yol(y_, t)) - Vector((0, 0.5, 0))).length, (Vector(yol(y_, t)) - yer).length, yumusak(ara(t, bas - 2, bas - 0.8))), "focus_distance")
    return c
