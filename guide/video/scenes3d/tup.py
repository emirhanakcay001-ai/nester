"""Deney tüpü: içine ek ve sözcük biçimleri düşer, sıvı ışır. Dilbilgisi bu araştırmanın deney tüpüdür."""
import numpy as np

from ortak import *

BICIM = [("-lar", "kayisi"), ("-ler", "kayisi"), ("are", "mavi"), ("is", "mavi"), ("-ban", "nane"), ("-ben", "nane"), ("son", "mor"), ("es", "mor"), ("-issa", "altin"), ("-issä", "altin"), ("nuevo", "mor"), ("nueva", "mor")]
R0, ALT, UST, SIVI = 0.92, 0.55, 5.6, 3.55  # yarıçap, dip, ağız, sıvının yüksekliği


def cam(ad: str, renk, guc: float, kenar: float = 4.0, taban: float = 0.03):
    """Kenarı parlayan ince cam."""
    m = bpy.data.materials.new(ad)
    m.use_nodes = True
    m.surface_render_method, m.use_backface_culling = "BLENDED", True
    N, L = m.node_tree.nodes, m.node_tree.links
    N.clear()
    g, t, x, o, f, e, p = (N.new(q) for q in ("ShaderNodeBsdfGlossy", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeOutputMaterial", "ShaderNodeLayerWeight", "ShaderNodeEmission", "ShaderNodeAddShader"))
    g.inputs["Roughness"].default_value, f.inputs["Blend"].default_value = 0.03, 0.5
    e.inputs["Color"].default_value, e.inputs["Strength"].default_value = (*renk, 1), guc
    L.new(g.outputs[0], p.inputs[0])
    L.new(e.outputs[0], p.inputs[1])
    L.new((D(m, f.outputs["Facing"]) ** kenar * 0.85 + taban).kirp().y, x.inputs[0])
    L.new(t.outputs[0], x.inputs[1])
    L.new(p.outputs[0], x.inputs[2])
    L.new(x.outputs[0], o.inputs["Surface"])
    return m


def donel(c: Cekim, ad: str, kesit, mat, kose: int = 96):
    """Kesiti (yarıçap, yükseklik) z ekseninde döndürür."""
    K, Y, n = [], [], len(kesit)
    for i in range(kose):
        a = 2 * math.pi * i / kose
        K += [(r * math.cos(a), r * math.sin(a), z) for r, z in kesit]
    for i in range(kose):
        for j in range(n - 1):
            p, q = i * n + j, ((i + 1) % kose) * n + j
            Y.append((p, q, q + 1, p + 1))
    o = c.ekle(ag(ad, K, Y, mat), ad)
    yumusat(o)
    return o


def kur(sure: float = 9.5, dol: float = 5.7) -> Cekim:
    """``dol``: sıvının ışıdığı an."""
    c = Cekim("tup", sure, ornek=48, dunya=(0.010, 0.018, 0.052), dunya_guc=1.0, parilti=0.5, esik=0.95)
    c.studyo([((0.4, -0.8, 1), 0.45, "kemik", 1.3), ((-1, -0.3, 0.4), 0.4, "mavi", 1.0), ((1, 0.2, 0.3), 0.3, "mor", 0.8)], 1.0)
    rs = np.random.default_rng(4)
    z = malzeme("zemin", (0.028, 0.046, 0.125), puruz=0.30, parlak=0.4)
    bpy.ops.mesh.primitive_plane_add(size=120)
    bpy.context.object.data.materials.append(z)
    ufuk(z, (0.010, 0.018, 0.052), 8.0, 13.0)
    yay_ = [(R0 * math.sin(a), ALT + R0 - R0 * math.cos(a)) for a in np.linspace(0.0, math.pi / 2, 20)]
    q = donel(c, "tup", yay_ + [(R0, z_) for z_ in np.linspace(ALT + R0 + 0.1, UST - 0.12, 30)] + [(R0 + 0.05, UST - 0.05), (R0 + 0.13, UST), (R0 + 0.12, UST + 0.05)], cam("cam", (0.05, 0.14, 0.42), 1.0, 3.6))
    q.visible_shadow = False
    pir = malzeme("pirinc", (0.86, 0.55, 0.20), metal=1.0, puruz=0.2)
    # --- sıvı: aşağıdan yukarı renklenen, ışıyan gövde
    r1 = R0 - 0.07
    siv = bpy.data.materials.new("sivi")
    siv.use_nodes = True
    siv.surface_render_method, siv.use_backface_culling = "BLENDED", True
    N, L = siv.node_tree.nodes, siv.node_tree.links
    N.clear()
    e, s_, x, o_, k = (N.new(q_) for q_ in ("ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeOutputMaterial", "ShaderNodeNewGeometry"))
    f = N.new("ShaderNodeLayerWeight")
    f.inputs["Blend"].default_value = 0.4
    _, _, h = ayir(siv, k.outputs["Position"])
    ac = saat(c, siv, lambda t: yumusak(ara(t, dol, dol + 1.4)))
    yk = ((h - ALT) * (1 / (SIVI - ALT))).kirp()
    yz = (h - SIVI).can(0.035)
    L.new(renkkar(siv, [((1.0 - yk) * (0.16 + ac * 0.9), "mavi"), (yk * (0.14 + ac * 0.8), "nane"), (yz * (0.4 + ac * 1.2), "buz")]), e.inputs["Color"])
    e.inputs["Strength"].default_value = 1.0
    L.new((0.20 + ac * 0.16 + D(siv, f.outputs["Facing"]) ** 2.5 * 0.35 + yz * 0.4).kirp().y, x.inputs[0])
    L.new(s_.outputs[0], x.inputs[1])
    L.new(e.outputs[0], x.inputs[2])
    L.new(x.outputs[0], o_.inputs["Surface"])
    q = donel(c, "sivi", [(r1 * math.sin(a), ALT + R0 - r1 * math.cos(a)) for a in np.linspace(0.0, math.pi / 2, 20)] + [(r1, z_) for z_ in np.linspace(ALT + R0 + 0.05, SIVI, 20)] + [(r1 * p, SIVI) for p in np.linspace(0.97, 0.0, 8)], siv)
    q.visible_shadow = False
    p = c.isik((0, 0, 2.0), guc=0, renk="nane", tur="POINT", yansi=0.4)
    p.data.shadow_soft_size = 0.8
    c.deger(p.data, lambda t: 25 + 330 * yumusak(ara(t, dol, dol + 1.4)), "energy")
    # --- biçimler: ağızdan düşer, sıvıda yavaşlar, salınarak durur
    for i, (s, renk) in enumerate(BICIM):
        m = malzeme(f"bicim_{i}", renk, puruz=0.35, guc=0.9)
        o = yazi(c, s, 0.40 if len(s) < 5 else 0.31, m, kalin=0.04, pahli=0.004, aralik=1.12)
        t0, son_ = 0.25 + i * 0.36, ALT + 0.56 + i * 0.232
        hx, f0 = (-0.33 if i % 2 == 0 else 0.33) * (0.9 if i > 1 else 0.72), rs.uniform(0, 6)

        def yer(t, t0=t0, son_=son_, hx=hx, f0=f0):
            u = t - t0
            if u < 0:
                return (hx * 0.4, 0, 12.0)
            d, ust = 0.62, 9.5
            if u < d:
                return (hx * 0.4, 0, ust - (ust - SIVI) * (u / d) ** 2)
            v = 1 - math.exp(-(u - d) * 2.4)
            return (hx * (0.4 + 0.6 * v) + 0.05 * math.sin(t * 1.3 + f0), 0.12 * math.sin(t * 0.9 + f0), SIVI + (son_ - SIVI) * v + 0.05 * math.sin(t * 1.5 + f0))
        c.sur(o, konum=yer, donus=lambda t, f0=f0, t0=t0: (math.pi / 2, 0.22 * math.sin(t * 1.1 + f0) + 1.6 * math.exp(-max(0, t - t0) * 1.8), 0.25 * math.sin(t * 0.8 + f0)))
    kab = isiyan("kabarcik")
    bagla(kab, renkkar(kab, [(1.0, "buz")]), saat(c, kab, lambda t: 0.5 + 1.6 * yumusak(ara(t, dol, dol + 1.0))))
    for i in range(46):
        a, r, f0, v, b_ = rs.uniform(0, 6.28), r1 * 0.85 * math.sqrt(rs.random()), rs.random(), rs.uniform(0.16, 0.34), rs.uniform(0.012, 0.034)
        q = kureler(c, [(0, 0, 0)], b_, kab, ince=2)
        c.sur(q, konum=lambda t, a=a, r=r, f0=f0, v=v: (r * math.cos(a) + 0.03 * math.sin(t * 4 + f0 * 9), r * math.sin(a), ALT + 0.35 + (SIVI - ALT - 0.38) * ((t * v + f0) % 1.0)))
    # --- pirinç ayak
    for z_, rr, kal in ((4.55, R0 + 0.10, 0.075), (0.09, 1.75, 0.09)):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=kal, major_segments=128, minor_segments=28, location=(0, 0, z_))
        bpy.context.object.data.materials.append(pir)
        yumusat(bpy.context.object)
    for i in range(3):
        a = math.pi / 2 + i * 2 * math.pi / 3 + 0.25
        boru(c, [((R0 + 0.15 + (1.75 - R0 - 0.15) * p + 0.30 * math.sin(p * math.pi)) * math.cos(a), (R0 + 0.15 + (1.75 - R0 - 0.15) * p + 0.30 * math.sin(p * math.pi)) * math.sin(a), 4.55 - 4.46 * p) for p in np.linspace(0, 1, 26)], 0.055, pir, cozunur=6)
    c.isik((-5, -8, 9), (0, 0, 3), (4, 4), 1300, "kemik", yansi=0.0)
    c.isik((7, 3, 6), (0, 0, 3), (2, 5), 750, "mavi", yansi=0.15)
    c.isik((0, -8, 1.5), (0, -2, 0.4), (10, 1), 180, "krem", yansi=0.0)
    c.kamera(44, 5.0)
    y_ = [(0, (-2.6, -11.5, 6.4)), (dol * 0.55, (-0.9, -10.6, 4.0)), (dol + 0.8, (0.5, -8.8, 3.1)), (sure, (1.1, -8.4, 3.0))]
    b_ = [(0, (0.6, 0, 4.2)), (dol * 0.55, (1.1, 0, 3.0)), (dol + 0.8, (1.75, 0, 2.6)), (sure, (1.85, 0, 2.55))]
    c.cek(lambda t: yol(y_, t), lambda t: yol(b_, t))
    c.deger(c.k.data.dof, lambda t: Vector(yol(y_, t)).length - 1.4, "focus_distance")
    return c
