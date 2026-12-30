"""Kelime kurası: cam kürede dönen heceler; seçilenler düşer ve uydurma kelimeleri kurar."""
import numpy as np

from ortak import *

# Kilitli tohumun ürettiği sınama kelimelerinden dördü: Türkçe, İspanyolca, İngilizce, Macarca
KELIME = [("mo", "sum", "kayisi"), ("gi", "no", "va", "mor"), ("gem", "bet", "mavi"), ("ko", "lót", "nane")]


def kur(sure: float = 13.0, sec: float = 2.6, ara_: float = 1.05) -> Cekim:
    """``sec``: ilk hecenin düştüğü an."""
    c = Cekim("kura", sure, ornek=48, dunya=(0.010, 0.018, 0.052), dunya_guc=1.0, parilti=0.42, esik=0.95)
    c.studyo([((0.4, -0.8, 1), 0.45, "kemik", 1.3), ((-1, -0.3, 0.4), 0.4, "mavi", 1.0), ((1, 0.2, 0.3), 0.3, "mor", 0.8)], 1.0)
    rs = np.random.default_rng(12)
    z = malzeme("zemin", (0.028, 0.046, 0.125), puruz=0.36, parlak=0.4)
    bpy.ops.mesh.primitive_plane_add(size=120)
    bpy.context.object.data.materials.append(z)
    ufuk(z, (0.010, 0.018, 0.052), 8.0, 13.0)
    renkler = [("kayisi", (1.0, 0.34, 0.045)), ("nane", (0.05, 0.70, 0.52)), ("mor", (0.36, 0.22, 0.95)), ("mavi", (0.10, 0.38, 1.0)), ("altin", (1.0, 0.55, 0.10))]
    tm = {a: malzeme(f"top_{a}", r, puruz=0.22, parlak=0.5, kat=0.8) for a, r in renkler}
    ym = malzeme("hece", (0.98, 0.98, 1.0), puruz=0.4, guc=0.35)
    O, R_ = Vector((0, 0, 4.55)), 1.86

    def top(hece, renk, r=0.40):
        k = c.bos()
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=r)
        o = bpy.context.object
        o.data.materials.append(tm[renk])
        yumusat(o)
        o.parent = k
        t = yazi(c, hece, 0.30 if len(hece) < 3 else 0.25, ym, kalin=0.02, pahli=0.004, konum=(0, -r * 0.985, 0), ust=k)
        t.rotation_euler = (math.pi / 2, 0, 0)
        return k

    def dolan(i, hiz=1.0):
        """Kürenin içinde dönüp duran yol."""
        f = rs.uniform(0, 2 * math.pi, 6)
        w = rs.uniform(0.9, 1.9, 3) * hiz * rs.choice([-1, 1])
        q = rs.uniform(0.45, 1.0)
        return lambda t: Vector((math.sin(w[0] * t * 1.9 + f[0]) * 0.95 + 0.25 * math.sin(3.1 * t + f[3]), math.cos(w[0] * t * 1.9 + f[0]) * 0.8 + 0.25 * math.sin(2.7 * t + f[4]), math.sin(w[1] * t * 1.7 + f[1]) * 1.0)).normalized() * (R_ - 0.45) * q
    y_ = [(0, (-2.2, -8.8, 5.4)), (sec, (-0.8, -10.2, 4.5)), (sec + 3, (0.0, -13.0, 3.7)), (sure, (0.7, -14.2, 3.5))]  # kamera

    def bak(yer):
        """Topun yazısı kameraya dönük kalsın."""
        def don(t):
            p, k = yer(t), yol(y_, t)
            x, y, z = k[0] - p[0], k[1] - p[1], k[2] - p[2]
            return (-math.atan2(z, math.hypot(x, y)), 0.0, math.atan2(y, x) + math.pi / 2)
        return don
    dolgu = ["ma", "ke", "lur", "pi", "so", "ner", "gi", "ta", "vel", "ku", "zem", "ro", "li", "dun", "fe", "ba", "cho", "mi"]
    for i, h in enumerate(dolgu):
        k, g = top(h, renkler[i % 5][0], 0.34), dolan(i)
        ic = lambda t, g=g: tuple(O + g(t))  # noqa: E731
        c.sur(k, konum=ic, donus=bak(ic))
    n, x0 = 0, -4.75
    for s, (*kel, renk) in enumerate(KELIME):
        for j, h in enumerate(kel):
            k, g = top(h, renk), dolan(100 + n)
            t0, hx = sec + n * ara_ * 0.62, x0 + j * 0.80
            agiz = O + Vector((0, 0, -R_ - 0.15))

            def yer(t, g=g, t0=t0, hx=hx):
                a = O + g(t)
                if t < t0 - 0.45:
                    return tuple(a)
                if t < t0:
                    return tuple(a.lerp(agiz, yumusak(ara(t, t0 - 0.45, t0))))
                u = t - t0
                d = 0.62
                if u < d:  # düşer
                    p = ara(u, 0, d)
                    return (agiz.x, agiz.y - 1.1 * p, agiz.z + (0.40 - agiz.z) * p * p)
                v = yumusak(ara(u, d, d + 0.75))
                return (agiz.x + (hx - agiz.x) * v, -1.1 - 1.1 * v, 0.40 + 0.34 * math.exp(-(u - d) * 5) * abs(math.sin((u - d) * 11)))
            c.sur(k, konum=yer, donus=bak(yer))
            c.olaylar.append(["top", round(t0 + 0.62, 3), s])
            n += 1
        c.iz(f"kelime{s}", (x0 + (len(kel) - 1) * 0.40, -2.6, 0.0))
        x0 += len(kel) * 0.80 + 0.72
    # --- cam küre, halka, ağız
    m = bpy.data.materials.new("cam")
    m.use_nodes = True
    m.surface_render_method = "BLENDED"
    N, L = m.node_tree.nodes, m.node_tree.links
    N.clear()
    g, t, x, o_, f = (N.new(q) for q in ("ShaderNodeBsdfGlossy", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeOutputMaterial", "ShaderNodeLayerWeight"))
    g.inputs["Roughness"].default_value, f.inputs["Blend"].default_value = 0.03, 0.5
    t.inputs["Color"].default_value = (0.90, 0.95, 1.0, 1)
    e, p = N.new("ShaderNodeEmission"), N.new("ShaderNodeAddShader")  # kenarda hafif mavi ışık: cam kararmasın
    e.inputs["Color"].default_value, e.inputs["Strength"].default_value = (0.05, 0.13, 0.42, 1), 1.0
    L.new(g.outputs[0], p.inputs[0])
    L.new(e.outputs[0], p.inputs[1])
    L.new((D(m, f.outputs["Facing"]) ** 4.5 * 0.8 + 0.03).kirp().y, x.inputs[0])
    m.use_backface_culling = True
    L.new(t.outputs[0], x.inputs[1])
    L.new(p.outputs[0], x.inputs[2])
    L.new(x.outputs[0], o_.inputs["Surface"])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, radius=R_, location=O)
    q = bpy.context.object
    q.data.materials.append(m)
    q.visible_shadow = False
    yumusat(q)
    pir = malzeme("pirinc", (0.86, 0.55, 0.20), metal=1.0, puruz=0.2)
    for r, z_, kal in ((0.62, -R_ + 0.10, 0.075), (0.50, -R_ - 0.12, 0.06)):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=kal, major_segments=96, minor_segments=24, location=O + Vector((0, 0, z_)))
        bpy.context.object.data.materials.append(pir)
        yumusat(bpy.context.object)
    for s in (-1, 1):
        boru(c, [(s * (0.62 + 1.7 * p + 0.35 * math.sin(p * math.pi)), 0.35, O.z - R_ + 0.05 - (O.z - R_ + 0.05) * p ** 1.3) for p in np.linspace(0, 1, 24)], 0.055, pir, cozunur=5)
    boru(c, [(0.0, 0.5 + 1.6 * p, O.z - R_ + 0.1 - (O.z - R_ + 0.1) * p ** 1.3) for p in np.linspace(0, 1, 24)], 0.055, pir, cozunur=5)
    c.isik((-5, -8, 9), (0, 0, 3), (4, 4), 1500, "kemik")
    c.isik((7, 3, 6), (0, 0, 3), (2, 5), 750, "mavi", yansi=0.15)
    c.isik((0, -8, 1.5), (0, -2, 0.4), (10, 1), 260, "krem")
    c.kamera(38, 5.0)
    b_ = [(0, (0, 0, 4.7)), (sec, (0, 0, 3.7)), (sec + 3, (0, -0.4, 2.5)), (sure, (0, -0.6, 2.35))]
    c.cek(lambda t: yol(y_, t), lambda t: yol(b_, t))
    c.deger(c.k.data.dof, lambda t: abs(yol(y_, t)[1]) - 1.6 * yumusak(ara(t, sec, sec + 3)), "focus_distance")
    return c
