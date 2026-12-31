"""Çabem: uydurma kelimenin tüylü kahramanı. Gövde, tüy, gözler, göz kapakları, boynuzcuklar, ayaklar, kollar."""
import numpy as np

from ortak import *


KAPAK = -84  # göz kapağının açık duruşu (derece); 0 yarı kapalı


def tuy(o, sayi: int, boy: float, mat, dagil: float = 0.35, kivir: float = 0.25, tohum: int = 1, egil=(0, 0, -0.25)):
    """Yüzeye kısa tüy eker (tek parça ince üçgen şeritler: her motorda aynı görünür, hızlıdır)."""
    rs, m = np.random.default_rng(tohum), o.data
    m.calc_loop_triangles()
    V = np.array([v.co for v in m.vertices])
    N = np.array([v.normal for v in m.vertices])
    U = np.array([t.vertices for t in m.loop_triangles])
    al = np.linalg.norm(np.cross(V[U[:, 1]] - V[U[:, 0]], V[U[:, 2]] - V[U[:, 0]]), axis=1)
    k = rs.choice(len(U), sayi, p=al / al.sum())
    b = rs.dirichlet((1, 1, 1), sayi)
    kok = (V[U[k]] * b[:, :, None]).sum(1)
    nor = (N[U[k]] * b[:, :, None]).sum(1)
    nor /= np.linalg.norm(nor, axis=1, keepdims=True)
    yon = nor + rs.normal(size=(sayi, 3)) * dagil + np.array(egil)
    yon /= np.linalg.norm(yon, axis=1, keepdims=True)
    uz = boy * (0.6 + 0.6 * rs.random(sayi))[:, None]
    yan = np.cross(yon, rs.normal(size=(sayi, 3)))
    yan /= np.linalg.norm(yan, axis=1, keepdims=True)
    kal = 0.0066 * boy / 0.2 * (0.7 + 0.6 * rs.random(sayi))[:, None]
    kv = np.cross(nor, rs.normal(size=(sayi, 3))) * kivir * uz + np.array([0, 0, -0.18]) * uz
    p0, p1, p2 = kok - nor * 0.02, kok + yon * uz * 0.55 + kv * 0.3, kok + yon * uz + kv
    K = np.stack([p0 - yan * kal, p0 + yan * kal, p1 - yan * kal * 0.75, p1 + yan * kal * 0.75, p2], 1).reshape(-1, 3)
    i = np.arange(sayi)[:, None] * 5
    Y = np.concatenate([i + [0, 1, 3], i + [0, 3, 2], i + [2, 3, 4]], 0)
    me = bpy.data.meshes.new("tuy")
    me.from_pydata(K.tolist(), [], Y.tolist())
    me.attributes.new("uc", "FLOAT", "POINT").data.foreach_set("value", np.tile([0, 0, 0.55, 0.55, 1.0], sayi).astype(np.float32))
    me.attributes.new("ton", "FLOAT", "POINT").data.foreach_set("value", np.repeat(rs.random(sayi), 5).astype(np.float32))
    me.normals_split_custom_set_from_vertices(np.repeat(nor, 5, 0).tolist())  # ışık tüye değil gövdeye göre düşer: yumuşak görünür
    me.materials.append(mat)
    t = bpy.data.objects.new("tuy", me)
    bpy.context.scene.collection.objects.link(t)
    t.parent = o
    return t


def tuy_rengi(ad: str, koyu, orta, acik):
    m = malzeme(ad, orta, puruz=0.75, parlak=0.25, sss=0.0)
    N, L = m.node_tree.nodes, m.node_tree.links
    uc, ton = nitelik(m, "uc"), nitelik(m, "ton")
    k = uc.basamak(0.0, 0.9)
    r = renkkar(m, [((1.0 - k), koyu), (k * (0.35 + ton * 0.35), orta), (k * (0.65 - ton * 0.35), acik)])
    L.new(r, bsdf(m).inputs["Base Color"])
    L.new(r, bsdf(m).inputs["Emission Color"])  # tüylerin arasında kalan ışık
    bsdf(m).inputs["Emission Strength"].default_value = 0.16
    return m


def cabem(c: Cekim, renk: str = "kayisi", tohum: int = 1, tuy_sayi: int = 170000):
    """Dönen: parçaları adıyla taşıyan sözlük. Kök yerdedir (ayak tabanı z = 0)."""
    P = {"kayisi": ((0.90, 0.17, 0.02), (1.0, 0.34, 0.045), (1.0, 0.60, 0.19)), "nane": ((0.02, 0.40, 0.34), (0.08, 0.76, 0.60), (0.50, 1.0, 0.82)), "mor": ((0.22, 0.11, 0.66), (0.42, 0.27, 0.96), (0.76, 0.66, 1.0))}[renk]
    kok = c.bos()
    gov = c.bos((0, 0, 0), kok)  # esneme buradan
    T = tuy_rengi(f"tuy_{renk}_{tohum}", *P)
    ten = malzeme(f"ten_{renk}_{tohum}", P[1], puruz=0.6, parlak=0.3)
    # gövde: armut gibi, altı dolgun
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=40, radius=1)
    b = bpy.context.object
    for v in b.data.vertices:
        z = v.co.z
        g = 1.0 + 0.10 * (1 - z) * 0.5 - 0.07 * max(0, z) ** 2
        v.co = (v.co.x * g, v.co.y * g * 0.96, z * 0.98)
    b.data.materials.append(ten)
    yumusat(b)
    b.data.update()
    b.parent, b.location = gov, (0, 0, 1.10)
    tuy(b, tuy_sayi, 0.19, T, dagil=0.30, kivir=0.30, tohum=tohum)
    # yüz: gözler gövdeye yarı gömülü
    ak = malzeme(f"goz_{renk}_{tohum}", (0.93, 0.95, 0.98), puruz=0.08, parlak=0.8, kat=1.0)
    bebek = malzeme(f"bebek_{renk}_{tohum}", (0.004, 0.005, 0.009), puruz=0.04, parlak=1.0, kat=1.0)
    iris = malzeme(f"iris_{renk}_{tohum}", (0.03, 0.10, 0.22) if renk != "nane" else (0.20, 0.09, 0.02), puruz=0.1, guc=0.12)
    parla = malzeme(f"parla_{renk}_{tohum}", "kemik", guc=6)
    gozler, kapaklar = [], []
    for s in (-1, 1):
        g = c.bos((0.37 * s, -0.83, 1.36), gov)
        g.rotation_euler = (math.radians(4), 0, math.radians(20 * s))
        def kure(r, mat, konum=(0, 0, 0), ust=g, olcek=(1, 1, 1)):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=r)
            o = bpy.context.object
            o.data.materials.append(mat)
            yumusat(o)
            o.parent, o.location, o.scale = ust, konum, olcek
            return o
        kure(0.305, ak)
        bakis = c.bos(ust=g)
        kure(0.215, iris, (0, -0.176, 0), bakis, (1, 0.70, 1))
        kure(0.160, bebek, (0, -0.226, 0), bakis, (1, 0.70, 1))
        kure(0.040, parla, (0.060, -0.318, 0.078), g)
        kure(0.017, parla, (-0.062, -0.318, -0.066), g)
        # kapak: gözün üstünü örten yarım küre, x ekseninde döner
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=0.325)
        k = bpy.context.object
        import bmesh
        bm = bmesh.new()
        bm.from_mesh(k.data)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.004], context="VERTS")
        bm.to_mesh(k.data)
        bm.free()
        k.data.materials.append(ten)
        yumusat(k)
        k.parent = g
        k.rotation_euler = (math.radians(KAPAK), 0, 0)
        gozler.append(bakis)
        kapaklar.append(k)
    agiz = boru(c, [(0.20 * math.cos(a), -1.165 + 0.05 * math.cos(a) ** 2, 0.99 + 0.13 * math.sin(a)) for a in np.linspace(math.pi * 1.10, math.pi * 1.90, 20)], 0.026, malzeme(f"agiz_{renk}_{tohum}", (0.10, 0.02, 0.02), puruz=0.4), gov)
    # boynuzcuklar: ucu ışıyan iki küçük anten
    isi = malzeme(f"uc_{renk}_{tohum}", "altin", guc=5)
    antenler = []
    for s in (-1, 1):
        a = c.bos((0.30 * s, -0.04, 1.98), gov)
        boru(c, [(0.10 * s * t * t, 0.02 * t, 0.42 * t) for t in np.linspace(0, 1, 12)], 0.032, ten, a)
        u = kure(0.085, isi, (0.10 * s, 0.02, 0.45), a)
        antenler.append(a)
    # ayaklar ve kollar
    ayak, kol = [], []
    for s in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=0.27)
        f = bpy.context.object
        f.data.materials.append(ten)
        yumusat(f)
        f.parent, f.location, f.scale = kok, (0.42 * s, -0.22, 0.12), (1.0, 1.35, 0.52)
        ayak.append(f)
        k = c.bos((0.93 * s, -0.26, 1.02), gov)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=0.17)
        o = bpy.context.object
        o.data.materials.append(ten)
        for v in o.data.vertices:
            v.co.z *= 1.9
        yumusat(o)
        o.data.update()
        o.parent, o.location = k, (0.05 * s, 0, -0.26)
        tuy(o, tuy_sayi // 14, 0.12, T, tohum=tohum + 5 + s)
        k.rotation_euler = (0, math.radians(-24 * s), 0)
        kol.append(k)
    return {"kok": kok, "govde": gov, "goz": gozler, "kapak": kapaklar, "anten": antenler, "ayak": ayak, "kol": kol, "agiz": agiz}


def kirp(t: float, anlar) -> float:
    """Göz kırpma: 0 açık, 1 kapalı."""
    return max((math.exp(-((t - a) / 0.055) ** 2) for a in anlar), default=0.0)
