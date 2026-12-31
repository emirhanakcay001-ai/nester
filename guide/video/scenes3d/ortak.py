"""3B sahnelerin ortak parçaları (Blender 5.3): ışık, malzeme, kamera, parıltı ve zamana bağlı hareket.

Her çekim zamanın işlevidir: ``c.sur(nesne, konum=lambda t: ...)`` hareketi kare kare işler; böylece hareket bulanıklığı da doğru çıkar.
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Quaternion, Vector

KARE = 30  # saniyedeki kare
YAZI = str(Path(__file__).resolve().parents[1] / "film/fonts/Manrope-ExtraBold.ttf")
R = dict(  # doğrusal renkler: (hex → doğrusal) aşağıda
    gece="070B18", lacivert="0D1734", mavi="4FA3FF", buz="CFE4FF", mercan="FF5A45", altin="FFC05A", nane="3FE0BE", mor="9A7BFF", kemik="EDF1FA", kayisi="FF9E4A", krem="FFE3BF", celik="C9D2E0", kursun="39425C", siyah="05070E")


def dogrusal(h: str) -> tuple[float, float, float]:
    v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v)


RENK = {k: dogrusal(v) for k, v in R.items()}


# ------------------------------------------------------------------ zaman
def ara(t: float, a: float, b: float) -> float:
    return max(0.0, min(1.0, (t - a) / (b - a))) if b > a else float(t >= b)


def yumusak(x: float) -> float:
    return x * x * x * (x * (6 * x - 15) + 10)


def gir(x: float) -> float:
    return x * x * x


def cik(x: float) -> float:
    return 1 - (1 - x) ** 3


def yay(x: float, sekme: float = 1.7) -> float:
    """Hedefi biraz aşıp yerine oturan geçiş."""
    return 1 + (sekme + 1) * (x - 1) ** 3 + sekme * (x - 1) ** 2


def karis(a, b, x: float):
    return a + (b - a) * x if isinstance(a, (int, float)) else tuple(p + (q - p) * x for p, q in zip(a, b))


def yol(noktalar: list[tuple[float, tuple]], t: float):
    """(zaman, değer) noktalarından geçen yumuşak yol (Catmull–Rom)."""
    if t <= noktalar[0][0]:
        return noktalar[0][1]
    if t >= noktalar[-1][0]:
        return noktalar[-1][1]
    i = next(k for k in range(len(noktalar) - 1) if t <= noktalar[k + 1][0])
    p = [noktalar[max(0, min(len(noktalar) - 1, k))] for k in (i - 1, i, i + 1, i + 2)]
    x, h = (t - p[1][0]) / (p[2][0] - p[1][0]), p[2][0] - p[1][0]
    m = lambda a, b: tuple((q - r) / (b[0] - a[0]) * h if b[0] > a[0] else 0.0 for r, q in zip(a[1], b[1]))  # noqa: E731
    m1, m2 = m(p[0], p[2]), m(p[1], p[3])
    a, b, c, d = 2 * x**3 - 3 * x**2 + 1, x**3 - 2 * x**2 + x, -2 * x**3 + 3 * x**2, x**3 - x**2
    return tuple(a * p1 + b * u + c * p2 + d * w for p1, u, p2, w in zip(p[1][1], m1, p[2][1], m2))


# ------------------------------------------------------------------ sahne
class Cekim:
    """Tek çekim: temiz sahne, süre, hareketler ve çizim."""

    def __init__(self, ad: str, sure: float, motor: str = "EEVEE", ornek: int = 48, dunya=RENK["gece"], dunya_guc: float = 0.35, parilti: float = 0.55, esik: float = 1.0, boy: float = 0.62, bulanik: bool = True):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        random.seed(ad)
        self.ad, self.sure, self.s = ad, sure, bpy.context.scene
        self.her_kare = []  # f(t): kare çizilmeden önce çalışır (kare kare değişen ağlar)
        self.izler, self.olaylar = {}, []  # 2B etiketlerin yapışacağı noktalar; ses efektlerinin anları
        s = self.s
        s.render.fps, s.frame_start, s.frame_end = KARE, 0, max(0, round(sure * KARE) - 1)
        s.render.resolution_x, s.render.resolution_y = 1920, 1080
        s.render.image_settings.file_format, s.render.image_settings.color_mode = "PNG", "RGB"
        s.view_settings.view_transform = "AgX"
        try:
            s.view_settings.look = "AgX - Medium High Contrast"
        except TypeError:
            pass
        s.render.use_motion_blur, s.render.motion_blur_shutter = bulanik, 0.5
        if motor == "CYCLES":
            s.render.engine = "CYCLES"
            s.cycles.samples, s.cycles.use_denoising, s.cycles.use_adaptive_sampling, s.cycles.adaptive_threshold = ornek, True, True, 0.02
            s.cycles.max_bounces, s.cycles.transparent_max_bounces, s.cycles.device = 8, 12, "GPU"
            p = bpy.context.preferences.addons["cycles"].preferences
            for tur in ("OPTIX", "METAL", "CUDA"):
                try:
                    p.compute_device_type = tur
                    p.get_devices()
                    break
                except TypeError:
                    continue
            for d in p.devices:
                d.use = d.type != "CPU"
        else:
            s.render.engine = "BLENDER_EEVEE"
            s.eevee.taa_render_samples, s.eevee.use_raytracing = ornek, True
        w = s.world = bpy.data.worlds.new("dunya")
        w.use_nodes = True
        self.zemin = w.node_tree.nodes["Background"]
        self.zemin.inputs[0].default_value, self.zemin.inputs[1].default_value = (*dunya, 1), dunya_guc
        g = bpy.data.node_groups.new("birlestir", "CompositorNodeTree")
        g.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        k, p, c = g.nodes.new("CompositorNodeRLayers"), g.nodes.new("CompositorNodeGlare"), g.nodes.new("NodeGroupOutput")
        for n, v in (("Type", "Bloom"), ("Quality", "High"), ("Threshold", esik), ("Strength", parilti), ("Size", boy), ("Smoothness", 0.4)):
            p.inputs[n].default_value = v
        g.links.new(k.outputs["Image"], p.inputs["Image"])
        g.links.new(p.outputs["Image"], c.inputs[0])
        s.compositing_node_group, s.render.use_compositing = g, True
        self.parilti = p.inputs["Strength"]

    def studyo(self, serit: list[tuple[tuple, float, str | tuple, float]], guc: float = 1.0, gorunen=None):
        """Metalde yansıyacak stüdyo ışıkları: (yön, genişlik, renk, güç). Kamera onları görmez, koyu zemini görür."""
        w = self.s.world
        N, L = w.node_tree.nodes, w.node_tree.links
        y, k, c = N.new("ShaderNodeTexCoord"), N.new("ShaderNodeLightPath"), next(n for n in N if n.type == "OUTPUT_WORLD")
        top = None
        for yon, genis, renk, g in serit:
            d = N.new("ShaderNodeVectorMath")
            d.operation = "DOT_PRODUCT"
            L.new(y.outputs["Generated"], d.inputs[0])
            d.inputs[1].default_value = Vector(yon).normalized()
            r = N.new("ShaderNodeMapRange")
            r.interpolation_type = "SMOOTHERSTEP"
            L.new(d.outputs["Value"], r.inputs["Value"])
            r.inputs["From Min"].default_value, r.inputs["From Max"].default_value = math.cos(genis * 1.25), math.cos(genis * 0.75)
            v = N.new("ShaderNodeVectorMath")
            v.operation = "SCALE"
            v.inputs[0].default_value = tuple(x * g for x in (RENK[renk] if isinstance(renk, str) else renk))
            L.new(r.outputs[0], v.inputs["Scale"])
            if top is not None:
                t = N.new("ShaderNodeVectorMath")
                L.new(top, t.inputs[0])
                L.new(v.outputs[0], t.inputs[1])
                top = t.outputs[0]
            else:
                top = v.outputs[0]
        b, m = N.new("ShaderNodeBackground"), N.new("ShaderNodeMixShader")
        L.new(top, b.inputs[0])
        b.inputs[1].default_value = guc
        L.new(k.outputs["Is Camera Ray"], m.inputs[0])
        L.new(b.outputs[0], m.inputs[1])
        L.new(self.zemin.outputs[0], m.inputs[2])
        L.new(m.outputs[0], c.inputs["Surface"])
        return b.inputs[1]

    # -------------------------------------------------------------- nesneler
    def ekle(self, veri, ad: str = "n", konum=(0, 0, 0), ust=None):
        o = bpy.data.objects.new(ad, veri)
        o.location = konum
        self.s.collection.objects.link(o)
        if ust is not None:
            o.parent = ust
        return o

    def bos(self, konum=(0, 0, 0), ust=None):
        return self.ekle(None, "bos", konum, ust)

    def kamera(self, mm: float = 50, f: float | None = None, odak=None):
        d = bpy.data.cameras.new("kamera")
        d.lens, d.sensor_width, d.clip_end = mm, 36, 500
        self.k = self.s.camera = self.ekle(d, "kamera")
        self.k.rotation_mode = "QUATERNION"
        if f:
            d.dof.use_dof, d.dof.aperture_fstop = True, f
            if odak is not None:
                d.dof.focus_object = odak
        return self.k

    def cek(self, konum, hedef, egim=lambda t: 0.0):
        """Kamera hareketi: konum(t) ve bakılan nokta(t)."""
        def don(t):
            y = Vector(hedef(t)) - Vector(konum(t))
            return y.to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), egim(t))
        self.sur(self.k, konum=konum, dorduz=don)

    def isik(self, konum, hedef=(0, 0, 0), boy=(2, 2), guc: float = 200, renk="kemik", tur: str = "AREA", yansi: float = 1.0):
        d = bpy.data.lights.new("isik", tur)
        d.energy, d.color = guc, RENK[renk] if isinstance(renk, str) else renk
        if tur == "AREA":
            d.shape, d.size, d.size_y = "RECTANGLE", *boy
        d.specular_factor = yansi  # 0: yüzeyde leke bırakmaz, yalnız aydınlatır
        o = self.ekle(d, "isik", konum)
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = (Vector(hedef) - Vector(konum)).to_track_quat("-Z", "Y")
        return o

    # -------------------------------------------------------------- hareket
    def sur(self, o, konum=None, donus=None, dorduz=None, olcek=None, son: float | None = None):
        """Hareketi her karede işler. ``son``: bu andan sonrası değişmez."""
        for i in range(-1, min(self.s.frame_end, round(son * KARE) if son else 10**9) + 2):
            t = i / KARE
            if konum:
                o.location = konum(t)
                o.keyframe_insert("location", frame=i)
            if donus:
                o.rotation_euler = donus(t)
                o.keyframe_insert("rotation_euler", frame=i)
            if dorduz:
                q = dorduz(t)
                if i > -1 and q.dot(onceki) < 0:
                    q.negate()
                o.rotation_quaternion, onceki = q, q.copy()
                o.keyframe_insert("rotation_quaternion", frame=i)
            if olcek:
                v = olcek(t)
                o.scale = (v, v, v) if isinstance(v, (int, float)) else v
                o.keyframe_insert("scale", frame=i)

    def deger(self, yuva, f, alan: str = "default_value"):
        """Bir düğüm girişini ya da özelliği zamanla değiştirir."""
        for i in range(-1, self.s.frame_end + 2):
            setattr(yuva, alan, f(i / KARE))
            yuva.keyframe_insert(alan, frame=i)

    # -------------------------------------------------------------- çizim
    def iz(self, ad: str, f) -> None:
        """Ekrandaki yeri izlenecek nokta: (x, y, z) ya da konum(t)."""
        self.izler[ad] = f if callable(f) else (lambda t: f)

    def izle(self) -> dict:
        """Her izin kare kare ekran konumu (1920×1080 üzerinden, kameraya uzaklığıyla) ve olayların anları."""
        out, oran = {k: [] for k in self.izler}, self.k.data.lens / self.k.data.sensor_width * 1920
        for i in range(self.s.frame_end + 1):
            self.s.frame_set(i)
            M = self.k.matrix_world.inverted()
            for k, f in self.izler.items():
                p = M @ Vector(f(i / KARE))
                z = max(1e-3, -p.z)
                out[k].append([round(960 + p.x / z * oran, 1), round(540 - p.y / z * oran, 1), round(z, 2) if p.z < 0 else -1])
        return {"iz": out, "olay": sorted(self.olaylar, key=lambda o: o[1])}

    def ciz(self, hedef: Path, bas: int = 0, son: int | None = None, adim: int = 1, oran: int = 100, uzerine: bool = False) -> None:
        self.s.render.resolution_percentage = oran
        for i in range(bas, (self.s.frame_end if son is None else son) + 1, adim):
            p = Path(hedef) / f"{i:05d}.png"
            if p.exists() and not uzerine:
                continue
            self.s.frame_set(i)
            for f in self.her_kare:
                f(i / KARE)
            self.s.render.filepath = str(p.with_suffix(".tmp.png"))
            bpy.ops.render.render(write_still=True)
            p.with_suffix(".tmp.png").rename(p)


# ------------------------------------------------------------------ malzeme
def malzeme(ad: str, renk="kemik", guc: float = 0.0, metal: float = 0.0, puruz: float = 0.45, gecir: float = 0.0, isima=None, parlak: float = 0.5, saydam: float = 1.0, sss: float = 0.0, kat: float = 0.0):
    m = bpy.data.materials.new(ad)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    c = RENK[renk] if isinstance(renk, str) else renk
    for n, v in (("Base Color", (*c, 1)), ("Metallic", metal), ("Roughness", puruz), ("Transmission Weight", gecir), ("Specular IOR Level", parlak), ("Alpha", saydam), ("Subsurface Weight", sss), ("Coat Weight", kat),
                 ("Emission Color", (*(RENK[isima] if isinstance(isima, str) else isima or c), 1)), ("Emission Strength", guc)):
        b.inputs[n].default_value = v
    if sss:
        b.inputs["Subsurface Radius"].default_value, b.inputs["Subsurface Scale"].default_value = (1.0, 0.4, 0.25), 0.12
    m["bsdf"] = b.name
    return m


def bsdf(m):
    return m.node_tree.nodes[m["bsdf"]]


def yumusat(o) -> None:
    for p in o.data.polygons:
        p.use_smooth = True


def pah(o, genis: float = 0.03, parca: int = 3) -> None:
    b = o.modifiers.new("pah", "BEVEL")
    b.width, b.segments, b.limit_method = genis, parca, "ANGLE"
    o.modifiers.new("n", "WEIGHTED_NORMAL").keep_sharp = True


def ag(ad: str, koseler, yuzler, mat=None, kenar=()):
    m = bpy.data.meshes.new(ad)
    m.from_pydata(koseler, kenar, yuzler)
    m.update()
    if mat:
        m.materials.append(mat)
    return m


def boru(c: Cekim, noktalar, kalin: float, mat, ust=None, cozunur: int = 3):
    """Noktalardan geçen ince boru."""
    e = bpy.data.curves.new("boru", "CURVE")
    e.dimensions, e.bevel_depth, e.bevel_resolution = "3D", kalin, cozunur
    s = e.splines.new("POLY")
    s.points.add(len(noktalar) - 1)
    for p, n in zip(s.points, noktalar):
        p.co = (*n, 1)
    e.materials.append(mat)
    return c.ekle(e, "boru", ust=ust)


def yazi(c: Cekim, metin: str, boy: float, mat, kalin: float = 0.02, pahli: float = 0.004, hiza: str = "CENTER", konum=(0, 0, 0), ust=None, aralik: float = 1.0):
    e = bpy.data.curves.new("yazi", "FONT")
    e.body, e.size, e.extrude, e.bevel_depth, e.align_x, e.align_y = metin, boy, kalin, pahli, hiza, "CENTER"
    e.space_character = aralik
    if Path(YAZI).is_file():
        e.font = bpy.data.fonts.load(YAZI, check_existing=True)
    e.materials.append(mat)
    return c.ekle(e, "yazi", konum, ust)


# ------------------------------------------------------------------ malzemede hesap
class D:
    """Malzeme düğümlerinde işlem: ``(D(m, x) * 2 + 1).sin()`` yazılınca karşılığı olan düğümler kurulur."""

    def __init__(self, m, yuva):
        self.m, self.y = m, yuva

    def _is(self, ad, *b, sinirla=False):
        n = self.m.node_tree.nodes.new("ShaderNodeMath")
        n.operation, n.use_clamp = ad, sinirla
        for g, v in zip(n.inputs, (self, *b)):
            if isinstance(v, D):
                self.m.node_tree.links.new(v.y, g)
            else:
                g.default_value = v
        return D(self.m, n.outputs[0])

    def _ters(self, ad, a):
        n = self.m.node_tree.nodes.new("ShaderNodeMath")
        n.operation = ad
        n.inputs[0].default_value = a
        self.m.node_tree.links.new(self.y, n.inputs[1])
        return D(self.m, n.outputs[0])

    __add__ = __radd__ = lambda s, b: s._is("ADD", b)
    __mul__ = __rmul__ = lambda s, b: s._is("MULTIPLY", b)
    __sub__ = lambda s, b: s._is("SUBTRACT", b)
    __truediv__ = lambda s, b: s._is("DIVIDE", b)
    __rsub__ = lambda s, a: s._ters("SUBTRACT", a)
    __pow__ = lambda s, b: s._is("POWER", b)
    __neg__ = lambda s: s * -1.0
    sin = lambda s: s._is("SINE")
    mutlak = lambda s: s._is("ABSOLUTE")
    us = lambda s: s._is("EXPONENT")
    kesir = lambda s: s._is("FRACT")
    kirp = lambda s: s._is("ADD", 0.0, sinirla=True)
    enaz = lambda s, b: s._is("MINIMUM", b)
    encok = lambda s, b: s._is("MAXIMUM", b)

    def basamak(self, a, b):
        """a'dan b'ye yumuşakça 0 → 1."""
        x = ((self - a) / (b - a)).kirp()
        return x * x * (3.0 - 2.0 * x)

    def can(self, genis):
        """Sıfırın çevresinde tepe yapan eğri."""
        return (-(self / genis) * (self / genis)).us()


def saat(c: Cekim, m, f=lambda t: t) -> D:
    """Malzemenin içinde zamana bağlı bir sayı."""
    n = m.node_tree.nodes.new("ShaderNodeValue")
    c.deger(n.outputs[0], f)
    return D(m, n.outputs[0])


def nitelik(m, ad: str, ne: str = "Fac"):
    n = m.node_tree.nodes.new("ShaderNodeAttribute")
    n.attribute_name = ad
    return D(m, n.outputs[ne])


def sis(m, uzun: float) -> D:
    """Kameradan uzaklaştıkça sönen çarpan."""
    return (D(m, m.node_tree.nodes.new("ShaderNodeCameraData").outputs["View Distance"]) * (-1.0 / uzun)).us()


def ayir(m, yuva) -> tuple[D, D, D]:
    n = m.node_tree.nodes.new("ShaderNodeSeparateXYZ")
    m.node_tree.links.new(yuva.y if isinstance(yuva, D) else yuva, n.inputs[0])
    return tuple(D(m, o) for o in n.outputs)


def renkkar(m, parca: list[tuple[D | float, str | tuple]]):
    """Renkleri ağırlıklarıyla toplar → renk yuvası."""
    N, L, top = m.node_tree.nodes, m.node_tree.links, None
    for w, r in parca:
        n = N.new("ShaderNodeVectorMath")
        n.operation = "SCALE"
        n.inputs[0].default_value = RENK[r] if isinstance(r, str) else r
        if isinstance(w, D):
            L.new(w.y, n.inputs["Scale"])
        else:
            n.inputs["Scale"].default_value = w
        if top is None:
            top = n.outputs[0]
        else:
            t = N.new("ShaderNodeVectorMath")
            L.new(top, t.inputs[0])
            L.new(n.outputs[0], t.inputs[1])
            top = t.outputs[0]
    return top


def isiyan(ad: str):
    """Yalnız ışıyan malzeme; rengi ``bagla`` ile verilir."""
    m = bpy.data.materials.new(ad)
    m.use_nodes = True
    m.node_tree.nodes.clear()
    e, c = m.node_tree.nodes.new("ShaderNodeEmission"), m.node_tree.nodes.new("ShaderNodeOutputMaterial")
    m.node_tree.links.new(e.outputs[0], c.inputs["Surface"])
    m["isi"] = e.name
    return m


def ufuk(m, renk, uzun: float = 16.0, bas: float = 9.0) -> None:
    """Zemin uzakta arka plana karışır: ufuk çizgisi görünmez."""
    d = 1.0 - ((D(m, m.node_tree.nodes.new("ShaderNodeCameraData").outputs["View Distance"]) - bas).encok(0.0) * (-1.0 / uzun)).us()
    b, N, L = bsdf(m), m.node_tree.nodes, m.node_tree.links
    e, k, c = N.new("ShaderNodeEmission"), N.new("ShaderNodeMixShader"), next(n for n in N if n.type == "OUTPUT_MATERIAL")
    e.inputs["Color"].default_value = (*renk, 1)
    L.new(d.y, k.inputs[0])
    L.new(b.outputs[0], k.inputs[1])
    L.new(e.outputs[0], k.inputs[2])
    L.new(k.outputs[0], c.inputs["Surface"])


def bagla(m, renk_yuvasi, guc: float | D = 1.0) -> None:
    e = m.node_tree.nodes[m["isi"]]
    m.node_tree.links.new(renk_yuvasi, e.inputs["Color"])
    if isinstance(guc, D):
        m.node_tree.links.new(guc.y, e.inputs["Strength"])
    else:
        e.inputs["Strength"].default_value = guc


# ------------------------------------------------------------------ düğüm ağları (tek parça, hızlı)
def kureler(c: Cekim, merkez, yaricap, mat, nitelikler: dict | None = None, ince: int = 2):
    """Çok sayıda küçük küre tek ağ olarak. ``merkez`` niteliği her kürenin ortasını taşır."""
    import numpy as np

    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=ince, radius=1)
    o = bpy.context.object
    V = np.array([v.co for v in o.data.vertices], np.float32)
    F = np.array([p.vertices for p in o.data.polygons], np.int64)
    bpy.data.objects.remove(o, do_unlink=True)
    P, r = np.asarray(merkez, np.float32), np.broadcast_to(np.asarray(yaricap, np.float32), (len(merkez),))
    K = (P[:, None] + V[None] * r[:, None, None]).reshape(-1, 3)
    Y = (F[None] + np.arange(len(P))[:, None, None] * len(V)).reshape(-1, 3)
    return _ag(c, K, Y, mat, {"merkez": np.repeat(P, len(V), 0)} | {k: np.repeat(np.asarray(v, np.float32), len(V), 0) for k, v in (nitelikler or {}).items()}, True)


def baglar(c: Cekim, a, b, kalin, mat, nitelikler: dict | None = None, kose: int = 4):
    """Çok sayıda ince çubuk tek ağ olarak (a[i] → b[i])."""
    import numpy as np

    A, B = np.asarray(a, np.float32), np.asarray(b, np.float32)
    y = B - A
    y /= np.maximum(np.linalg.norm(y, axis=1, keepdims=True), 1e-9)
    u = np.cross(y, np.where(np.abs(y[:, 2:3]) < 0.9, [[0, 0, 1.0]], [[1.0, 0, 0]]))
    u /= np.linalg.norm(u, axis=1, keepdims=True)
    w, q = np.cross(y, u), np.arange(kose) * 2 * np.pi / kose
    h = (u[:, None] * np.cos(q)[None, :, None] + w[:, None] * np.sin(q)[None, :, None]) * np.broadcast_to(np.asarray(kalin, np.float32), (len(A),))[:, None, None]
    K = np.concatenate([A[:, None] + h, B[:, None] + h], 1).reshape(-1, 3)
    i = np.arange(kose)
    F = np.stack([i, (i + 1) % kose, (i + 1) % kose + kose, i + kose], 1)
    Y = (F[None] + np.arange(len(A))[:, None, None] * 2 * kose).reshape(-1, 4)
    u = np.tile(np.repeat([0.0, 1.0], kose), len(A))  # çubuk boyunca konum
    return _ag(c, K, Y, mat, {"u": u} | {k: np.repeat(np.asarray(v, np.float32), 2 * kose, 0) for k, v in (nitelikler or {}).items()}, True)


def _ag(c: Cekim, K, Y, mat, nit: dict, yumusak: bool):
    import numpy as np

    m, n = bpy.data.meshes.new("ag"), Y.shape[1]
    m.vertices.add(len(K))
    m.vertices.foreach_set("co", K.astype(np.float32).ravel())
    m.loops.add(Y.size)
    m.loops.foreach_set("vertex_index", Y.astype(np.int32).ravel())
    m.polygons.add(len(Y))
    m.polygons.foreach_set("loop_start", np.arange(len(Y), dtype=np.int32) * n)
    m.update(calc_edges=True)
    if yumusak:
        m.polygons.foreach_set("use_smooth", np.ones(len(Y), bool))
    for ad, v in nit.items():
        t = "FLOAT_VECTOR" if v.ndim == 2 else "FLOAT"
        m.attributes.new(ad, t, "POINT").data.foreach_set("vector" if v.ndim == 2 else "value", v.astype(np.float32).ravel())
    m.materials.append(mat)
    m.validate()
    return c.ekle(m, "ag")


def komsular(P, kac: int = 3, enuzak: float = 1e9):
    """En yakın komşularla bağlanan çiftler."""
    from mathutils import kdtree

    k = kdtree.KDTree(len(P))
    for i, p in enumerate(P):
        k.insert((*p, 0)[:3], i)
    k.balance()
    return sorted({(min(i, j), max(i, j)) for i, p in enumerate(P) for _, j, d in k.find_n((*p, 0)[:3], kac + 1) if j != i and d < enuzak})


__all__ = [n for n in dir() if not n.startswith("_")]
