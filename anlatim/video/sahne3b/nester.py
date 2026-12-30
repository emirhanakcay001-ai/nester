"""Neşterin kendisi: çelik sap, bileme yüzü olan bıçak, sapta kabartma ad. Ucu (0, 0, 0)'da, sapı +X yönünde."""
from ortak import *


def fircali(ad: str, renk, puruz: float):
    """Uzunlamasına fırçalanmış çelik: yansıma tek renk kalmaz, sap boyunca akar."""
    m = malzeme(ad, renk, metal=1.0, puruz=puruz)
    N, L = m.node_tree.nodes, m.node_tree.links
    k, h, g, b = N.new("ShaderNodeTexCoord"), N.new("ShaderNodeMapping"), N.new("ShaderNodeTexNoise"), N.new("ShaderNodeBump")
    h.inputs["Scale"].default_value = (1.2, 60, 60)
    g.inputs["Scale"].default_value, g.inputs["Detail"].default_value = 3.0, 6.0
    b.inputs["Strength"].default_value, b.inputs["Distance"].default_value = 0.10, 0.02
    L.new(k.outputs["Object"], h.inputs[0])
    L.new(h.outputs[0], g.inputs["Vector"])
    L.new(g.outputs["Fac"], b.inputs["Height"])
    L.new(b.outputs[0], bsdf(m).inputs["Normal"])
    r = D(m, g.outputs["Fac"]) * 0.22 + (puruz - 0.09)
    L.new(r.y, bsdf(m).inputs["Roughness"])
    return m


def nester(c: Cekim, ust=None):
    kok = c.bos(ust=ust)
    celik = fircali("celik", "celik", 0.24)
    mat = fircali("mat celik", (0.32, 0.35, 0.41), 0.36)
    # --- bıçak: sırt düz, ağız uca doğru incelir
    dis = [(0.0, 0.0), (1.5, -0.10), (3.7, -0.12), (4.55, -0.06), (4.55, 0.62), (3.5, 0.70), (2.3, 0.62)]  # (x, z): uç, ağız boyunca, dip, sırt
    ic = [(0.34, 0.09), (1.55, 0.09), (3.7, 0.10), (4.55, 0.10), (4.55, 0.62), (3.5, 0.70), (2.35, 0.60)]
    K, Y, n = [], [], len(dis)
    for y in (-0.028, 0.028):
        K += [(x, y, z) for x, z in ic]
    K += [(x, 0.0, z) for x, z in dis]  # keskin kenar: iki yüzün ortasında
    Y += [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
    for i in range(n):
        j = (i + 1) % n
        Y += [(i, j, 2 * n + j, 2 * n + i), (n + j, n + i, 2 * n + i, 2 * n + j)]
    b = c.ekle(ag("bicak", K, Y, celik), "bicak", ust=kok)
    b.modifiers.new("pah", "BEVEL").width = 0.004
    # --- sap: beli ince, ortası dolgun
    prof = [(4.1, 0.20), (4.9, 0.30), (5.6, 0.40), (6.6, 0.47), (8.0, 0.44), (10.5, 0.38), (13.2, 0.35), (14.6, 0.31), (14.95, 0.18)]
    N = 40
    xs = [prof[0][0] + (prof[-1][0] - prof[0][0]) * i / (N - 1) for i in range(N)]

    def yk(x):
        return yol([(p, (h,)) for p, h in prof], x)[0]
    K, Y = [], []
    for y in (-0.17, 0.17):
        K += [(x, y, 0.27 + yk(x)) for x in xs] + [(x, y, 0.27 - yk(x)) for x in reversed(xs)]
    m = 2 * N
    Y += [tuple(range(m))[::-1], tuple(range(m, 2 * m))] + [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m)]
    s = c.ekle(ag("sap", K, Y, mat), "sap", ust=kok)
    pah(s, 0.07, 4)
    for i in range(9):  # tutamak çentikleri
        x = 5.55 + i * 0.19
        for y in (-1, 1):
            bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.045, depth=0.52)
            o = bpy.context.object
            o.data.materials.append(celik)
            yumusat(o)
            o.parent, o.location = kok, (x, 0.165 * y, 0.27)
    for y, d in ((-0.172, 0), (0.172, math.pi)):
        t = yazi(c, "NEŞTER", 0.44, celik, kalin=0.012, pahli=0.004, konum=(10.6, y, 0.25), ust=kok)
        t.rotation_euler = (math.pi / 2, 0, d)
    return kok
