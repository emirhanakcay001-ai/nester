"""Filmin müziği ve ses efektleri: hepsi burada, sıfırdan üretilir (örnek ses, kayıt ya da hazır müzik yok). Sonra anlatımla karıştırılır.

  python guide/video/muzik.py            →  renders/muzik.wav, renders/efekt.wav, renders/karisim.wav
  python guide/video/muzik.py --deney    →  yalnız ilk 60 saniye
  python guide/video/muzik.py --dil en   →  renders/karisim_en.wav: aynı müzik, İngilizce anlatım; efektler o dilin kelimelerine oturur

Bütün anlar zaman.json ve 3B çekimlerin iz.json dosyalarından gelir; seslendirme değişirse müzik de efektler de kendiliğinden kayar.
"""
from __future__ import annotations

import json
import sys
import wave
from pathlib import Path

import numpy as np
from scipy import signal

B = Path(__file__).resolve().parent
SCENES = json.loads((B / "scene_paths.json").read_text(encoding="utf-8"))
SR = 48000
RS = np.random.default_rng(2027)
DIL = sys.argv[sys.argv.index("--dil") + 1] if "--dil" in sys.argv else ""
EK = f"_{DIL}" if DIL else ""


# ------------------------------------------------------------------ araçlar
def zar(n: int, a: float, d: float, s: float = 0.0, r: float = 0.05) -> np.ndarray:
    """Zarf: a saniyede yükselir, d saniyede s düzeyine üstel iner, sonunda r saniyede söner."""
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * (s + (1 - s) * np.exp(-np.maximum(0, t - a) / max(d, 1e-4)))
    k = min(n, int(r * SR))
    e[n - k:] *= np.linspace(1, 0, k) ** 1.5
    return e


def frek(n: float) -> float:
    return 440.0 * 2 ** ((n - 69) / 12)


def suz(x: np.ndarray, tur: str, f, derece: int = 2) -> np.ndarray:
    f = np.asarray(f, float) / (SR / 2)
    return signal.sosfilt(signal.butter(derece, np.clip(f, 1e-4, 0.98), tur, output="sos"), x, axis=0)


def gurultu(n: int) -> np.ndarray:
    return RS.standard_normal(n)


def yanki(sure: float, sonme: float, parlak: float = 5200, once: float = 0.018) -> np.ndarray:
    """Yapay salon: üstel sönen, tizleri daha çabuk ölen iki kanallı gürültü."""
    n = int(sure * SR)
    t = np.arange(n) / SR
    x = RS.standard_normal((n, 2)) * np.exp(-t / sonme)[:, None]
    ince = suz(x, "low", parlak) * np.exp(-t / (sonme * 1.6))[:, None]
    x = 0.35 * x * np.exp(-t / (sonme * 0.35))[:, None] + ince
    x = np.vstack([np.zeros((int(once * SR), 2)), x])
    return x / np.sqrt((x**2).sum(0))


def sar(x: np.ndarray, h: np.ndarray) -> np.ndarray:
    return np.stack([signal.oaconvolve(x[:, k], h[:, k])[: len(x)] for k in (0, 1)], 1)


class Iz:
    """Üstüne ses konulan iki kanallı şerit."""

    def __init__(self, sure: float):
        self.x = np.zeros((int(sure * SR) + SR * 6, 2), np.float32)

    def koy(self, t: float, s: np.ndarray, guc: float = 1.0, yan: float = 0.0) -> None:
        i = int(t * SR)
        if i < 0:
            s, i = s[-i:], 0
        s = s[: max(0, len(self.x) - i)]
        if s.ndim == 1:
            a = (yan + 1) * np.pi / 4
            s = np.stack([s * np.cos(a), s * np.sin(a)], 1) * 1.2
        self.x[i : i + len(s)] += (s * guc).astype(np.float32)


# ------------------------------------------------------------------ çalgılar
def ped(notalar, sure: float, parlak: float = 1300, a: float = 1.6, r: float = 2.4) -> np.ndarray:
    """Geniş, sıcak yaylı-benzeri katman: hafifçe akordu kaçık testere dişleri, yavaş açılan süzgeç."""
    n = int((sure + r) * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2))
    for m in notalar:
        f = frek(m)
        for k in range(5):
            d = 1 + (k - 2) * 0.0021 + RS.normal() * 0.0004
            tit = 1 + 0.0011 * np.sin(2 * np.pi * (0.13 + 0.05 * k) * t + RS.uniform(0, 6))
            faz = np.cumsum(f * d * tit) / SR + RS.random()
            ust = min(14, int(0.42 * SR / f))
            s = sum(np.sin(2 * np.pi * h * faz) / h**1.35 for h in range(1, max(2, min(ust, int(parlak * 3 / f) + 2))))
            y = (k - 2) / 2 * 0.8
            out += np.stack([s * np.cos((y + 1) * np.pi / 4), s * np.sin((y + 1) * np.pi / 4)], 1)
    out = suz(out, "low", parlak)
    e = np.minimum(1, t / a) ** 1.4 * np.minimum(1, np.maximum(0, (n / SR - t) / r)) ** 1.4
    return out * e[:, None] * 0.05 / np.sqrt(len(notalar))


def bas_(m: float, sure: float, a: float = 0.5, r: float = 1.2) -> np.ndarray:
    n = int((sure + r) * SR)
    t = np.arange(n) / SR
    f = frek(m)
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t + 0.4) + 0.10 * np.sin(6 * np.pi * f * t)
    return np.tanh(s * 0.9) * np.minimum(1, t / a) * np.minimum(1, np.maximum(0, (n / SR - t) / r)) * 0.42


def piyano(m: float, guc: float = 0.6, sure: float = 3.8) -> np.ndarray:
    """Keçeli piyano: hafif gergin telin üst sesleri, yumuşak tokmak, uzun sönüm."""
    n = int(sure * SR)
    t = np.arange(n) / SR
    f, s = frek(m), np.zeros(n)
    for h in range(1, 13):
        g = h * f * np.sqrt(1 + 0.00035 * h * h)
        if g > 9000:
            break
        a = np.exp(-(h - 1) * (0.62 - 0.30 * guc)) * (1.0 if h != 7 else 0.4)
        for d in (-0.35, 0.35):
            s += a * np.sin(2 * np.pi * (g + d * 0.5) * t + RS.uniform(0, 0.4)) * np.exp(-t * (0.55 + 0.42 * h * (f / 260) ** 0.4))
    vur = suz(gurultu(int(0.03 * SR)), "band", (180, 1600)) * np.linspace(1, 0, int(0.03 * SR)) ** 2 * 0.35
    s[: len(vur)] += vur
    return s * np.minimum(1, t / 0.006) * zar(n, 0.002, 99, 1, 0.5) * guc * 0.16


def can(m: float, sure: float = 3.0, sert: float = 1.0) -> np.ndarray:
    """Cam çan: frekans kiplemesi."""
    n = int(sure * SR)
    t = np.arange(n) / SR
    f = frek(m)
    k = np.sin(2 * np.pi * f * 3.51 * t) * 1.7 * sert * np.exp(-t * 5)
    return (np.sin(2 * np.pi * f * t + k) + 0.4 * np.sin(2 * np.pi * f * 2.004 * t + k * 0.5)) * np.exp(-t * 2.0 / sure * 1.8) * np.minimum(1, t / 0.003) * zar(n, 0.001, 99, 1, 0.3) * 0.12


def tel(m: float, guc: float = 0.6, sure: float = 1.1, sert: float = 0.5) -> np.ndarray:
    """Kısa, tıkız tel (Karplus–Strong)."""
    f = frek(m)
    p, n = SR / f, int(sure * SR)
    k = int(p)
    x = suz(gurultu(k), "low", 1500 + 5000 * sert)
    u = np.zeros(n)
    u[:k] = x / (np.abs(x).max() + 1e-9)
    a = np.zeros(k + 2)
    b = 0.5 * 0.994
    a[0], a[k], a[k + 1] = 1, -b, -b
    y = signal.lfilter([1.0], a, u)
    return y * zar(n, 0.002, 0.32, 0.0, 0.2) * guc * 0.33


def tokmak(guc: float = 0.6, f0: float = 52, f1: float = 118, sure: float = 0.55) -> np.ndarray:
    """Yumuşak kalp atışı davulu."""
    n = int(sure * SR)
    t = np.arange(n) / SR
    f = f0 + (f1 - f0) * np.exp(-t * 34)
    return np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 1.5) * np.exp(-t * 8.5) * np.minimum(1, t / 0.003) * guc * 0.7


# ------------------------------------------------------------------ efektler
def ucus(sure: float = 1.0, alt: float = 250, ust: float = 5200, tepe: float = 0.55, guc: float = 0.5) -> np.ndarray:
    """Hava yaran geçiş sesi: bandı açılıp kapanan gürültü, soldan sağa."""
    n = int(sure * SR)
    t = np.linspace(0, 1, n)
    e = np.where(t < tepe, (t / tepe) ** 2.2, ((1 - t) / (1 - tepe)) ** 1.6)
    x, out, par = gurultu(n), np.zeros(n), 26
    merkez = np.exp(np.interp(t, [0, tepe, 1], np.log([alt, ust, alt * 1.6])))
    for i, m in enumerate(np.geomspace(alt * 0.7, ust * 1.3, par)):
        w = np.exp(-((np.log(merkez) - np.log(m)) / 0.42) ** 2)
        out += suz(x, "band", (m * 0.88, m * 1.14), 1) * w
    out = out / (np.abs(out).max() + 1e-9) * e * guc
    y = np.interp(t, [0, 1], [-0.7, 0.7])
    return np.stack([out * np.cos((y + 1) * np.pi / 4), out * np.sin((y + 1) * np.pi / 4)], 1)


def celik(sure: float = 1.6, f: float = 2350, guc: float = 0.3) -> np.ndarray:
    """Bileylenmiş çeliğin ince tınısı."""
    n = int(sure * SR)
    t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * f * k * t + RS.uniform(0, 6)) * np.exp(-t * d) for k, a, d in ((1, 1, 3.2), (1.483, 0.6, 4.4), (2.17, 0.5, 6), (2.93, 0.35, 8), (3.71, 0.2, 11)))
    h = suz(gurultu(n), "high", 5200) * np.exp(-t * 26) * 0.8
    return (s * 0.3 + h) * np.minimum(1, t / 0.002) * guc


def gum(sure: float = 2.6, guc: float = 0.8, f: float = 44) -> np.ndarray:
    """Derin sinema vuruşu."""
    n = int(sure * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * np.cumsum(f * (1 + 1.5 * np.exp(-t * 16))) / SR) * np.exp(-t * 2.1)
    k = suz(gurultu(n), "low", 420) * np.exp(-t * 7) * 0.9
    return np.tanh((s * 1.4 + k) * 1.1) * np.minimum(1, t / 0.004) * guc * 0.6


def tas_(guc: float = 0.5, tiz: float = 1.0) -> np.ndarray:
    """Domino taşı: porselen gibi kısa, tok bir tık."""
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * f * tiz * (1 + RS.normal() * 0.01) * t) * np.exp(-t * d) for f, a, d in ((1180, 1, 60), (2130, 0.8, 85), (3420, 0.55, 120), (420, 0.7, 48)))
    return (s + suz(gurultu(n), "high", 2500) * np.exp(-t * 260) * 0.9) * np.minimum(1, t / 0.0006) * guc * 0.32


def damla(f: float = 900, guc: float = 0.4, sure: float = 0.22) -> np.ndarray:
    n = int(sure * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.1 * t / sure)) / SR) * np.exp(-t * 20) * np.minimum(1, t / 0.003) * guc * 0.5


def pit(f: float = 520, guc: float = 0.35, sure: float = 0.16, yay: float = 0.6) -> np.ndarray:
    """Yumuşak 'pıt': harf konması, zıplama."""
    n = int(sure * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(f * (1 - yay * np.minimum(1, t / sure))) / SR) * np.exp(-t * 26) * np.minimum(1, t / 0.002) * guc


def tik(guc: float = 0.2, f: float = 3200) -> np.ndarray:
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * 0.6 + suz(gurultu(n), "high", 3000) * 0.5) * np.exp(-t * 260) * guc


def tus(guc: float = 0.2) -> np.ndarray:
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    return (suz(gurultu(n), "band", (900, 4200)) * np.exp(-t * 130) + np.sin(2 * np.pi * RS.uniform(170, 230) * t) * np.exp(-t * 90) * 0.7) * guc


def gok(sure: float = 3.6, guc: float = 0.5) -> np.ndarray:
    """Gök gürültüsü."""
    n = int(sure * SR)
    t = np.arange(n) / SR
    m = np.interp(t, np.linspace(0, sure, 34), np.clip(RS.normal(0.6, 0.4, 34), 0.08, 1.5) * np.exp(-np.linspace(0, 4.2, 34)))
    return (suz(gurultu(n), "low", 150, 2) * 3.4 + suz(gurultu(n), "band", (150, 700)) * np.exp(-t * 4) * 0.9) * m * np.minimum(1, t / 0.02) * guc


def yagmur(sure: float, guc: float = 0.1) -> np.ndarray:
    n = int(sure * SR)
    x = np.stack([suz(gurultu(n), "band", (1400, 9000)) for _ in (0, 1)], 1)
    e = np.minimum(1, np.arange(n) / SR / 0.8) * np.minimum(1, (n - np.arange(n)) / SR / 0.9)
    return x * e[:, None] * guc


def yukselis(sure: float, guc: float = 0.3, f0: float = 180, f1: float = 720) -> np.ndarray:
    """Gerilim: yükselen, titreyen ses."""
    n = int(sure * SR)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / sure)
    s = sum(np.sin(2 * np.pi * np.cumsum(f * d) / SR) for d in (0.997, 1.0, 1.004, 1.5))
    return suz(s, "low", 2600) * (t / sure) ** 1.8 * np.minimum(1, (sure - t) / 0.05) * guc * 0.16


def kalkan_(guc: float = 0.5) -> np.ndarray:
    """Kalkanın örülmesi: açılan beşli, üstünde ince parıltı."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * np.cumsum(f * (1 + 0.5 * np.exp(-t * 5) * -1 + 0.0)) / SR) for f, a in ((196, 1), (294, 0.8), (392, 0.6), (784, 0.25)))
    return s * np.minimum(1, t / 0.12) * np.exp(-t * 1.5) * guc * 0.16


# ------------------------------------------------------------------ beste
# Bölümlerin akorları (re minör / fa majör çevresinde): (bas, üst sesler), her akor 8 vuruş
Rem, Sib, Fa, Do, Solm, Lam = (38, (50, 57, 62, 65)), (34, (50, 58, 62, 65)), (41, (53, 57, 60, 65)), (36, (52, 55, 60, 64)), (43, (50, 55, 58, 62)), (45, (52, 57, 60, 64))
Sib7, Fa9, Rem9 = (34, (53, 57, 62, 65)), (41, (55, 57, 60, 64)), (38, (52, 57, 60, 65))
BESTE = {  # bölüm: (akorlar, parlaklık, katmanlar)
    "p": ([Rem9, Sib7, Fa9, Do], 900, {"ped", "bas", "can"}),
    "a": ([Rem9, Sib7, Fa, Do], 1300, {"ped", "bas", "tel", "can"}),
    "b": ([Sib7, Fa9, Solm, Lam], 1100, {"ped", "bas", "piyano"}),
    "c": ([Fa, Do, Sib, Fa9], 1700, {"ped", "bas", "tel", "piyano", "oyun"}),
    "d": ([Rem, Solm, Sib, Lam], 1000, {"ped", "bas", "tel", "nabiz"}),
    "e": ([Rem, Sib, Solm, Lam], 1200, {"ped", "bas", "tel", "nabiz"}),
    "f": ([Rem9, Solm, Sib7, Lam], 950, {"ped", "bas", "can", "nabiz"}),
    "g": ([Sib7, Fa9, Do, Rem9], 1400, {"ped", "bas", "tel", "can"}),
    "h": ([Fa, Do, Rem, Sib], 1700, {"ped", "bas", "tel", "nabiz", "piyano"}),
    "i": ([Rem, Fa, Do, Sib], 1600, {"ped", "bas", "tel", "nabiz", "piyano"}),
    "j": ([Sib7, Do, Rem9, Fa9], 1300, {"ped", "bas", "tel"}),
    "k": ([Solm, Rem9, Sib7, Lam], 850, {"ped", "bas", "piyano"}),
    "l": ([Fa, Do, Rem9, Sib7, Fa9, Do, Fa], 1900, {"ped", "bas", "piyano", "can", "tel"}),
}
VURUS = 60 / 76  # sn


def muzik(Z: dict) -> np.ndarray:
    m, kuru, son = Iz(Z["sure"]), Iz(Z["sure"]), Z["sure"]
    bolum = Z["bolum"]
    for i, (h, _, t0, _) in enumerate(bolum):
        t1 = bolum[i + 1][2] if i + 1 < len(bolum) else son
        akor, parlak, kat = BESTE[h]
        n = max(1, round((t1 - t0) / (8 * VURUS)))
        ad = (t1 - t0) / n  # akorlar bölüme tam sığsın
        v = ad / 8
        for j in range(n):
            t, (b, ust) = t0 + j * ad, akor[j % len(akor)]
            sonuncu = h == "l" and j == n - 1
            if sonuncu:
                b, ust = 41, (53, 57, 60, 65, 69)
            yuk = 0.75 + 0.25 * np.sin(np.pi * (j + 0.5) / n)
            m.koy(t - 0.5, ped(ust, ad + (1.5 if sonuncu else 0.4), parlak), 1.05 * yuk)
            if parlak > 1250:
                m.koy(t - 0.3, ped([ust[-1] + 12], ad, parlak * 1.5, 2.4), 0.34 * yuk)
            kuru.koy(t, bas_(b - (12 if b > 40 else 0) + 12, ad - 0.3), 0.27 * yuk)
            if "tel" in kat:
                D = [0, 2, 1, 3, 2, 1, 3, 2] if h != "c" else [0, 2, 3, 2, 1, 3, 2, 3]
                for k in range(16):
                    if h in "agj" and k % 2:
                        continue
                    u = ust[D[k % 8]] + (12 if k % 4 == 3 else 0) + 12
                    m.koy(t + k * v / 2 + RS.normal() * 0.004, tel(u, 0.5 + 0.18 * (k % 4 == 0) + RS.normal() * 0.05, 1.0, 0.35 + 0.25 * (parlak > 1500)), 0.30 * yuk, 0.45 * np.sin(k * 1.9 + j))
            if "piyano" in kat:
                for k, d in ((0, 3), (2.5, 2), (4, 3), (5, 1), (6.5, 2)) if j % 2 == 0 else ((0, 2), (3, 3), (4.5, 1), (6, 2)):
                    m.koy(t + k * v + RS.normal() * 0.008, piyano(ust[d] + (12 if h in "cil" else 0), 0.62 + RS.normal() * 0.06), 0.62 * yuk, -0.2 + 0.1 * d)
            if "can" in kat:
                for k in (1.5, 5.5) if j % 2 == 0 else (3.5,):
                    m.koy(t + k * v, can(ust[RS.integers(1, 4)] + 24, 3.4, 0.8), 0.22 * yuk, RS.uniform(-0.6, 0.6))
            if "nabiz" in kat:
                for k in range(0, 8, 2):
                    kuru.koy(t + k * v, tokmak(0.55), 0.36 * yuk)
                    kuru.koy(t + k * v + 0.27, tokmak(0.30, 48, 88), 0.30 * yuk)
            if "oyun" in kat:
                for k in range(8):
                    kuru.koy(t + (k + 0.5) * v, tik(0.10, 5200), 0.55, 0.3 * (-1) ** k)
    x = m.x + 0.55 * sar(m.x, yanki(4.2, 1.15)) + kuru.x + 0.10 * sar(kuru.x, yanki(2.0, 0.5))
    # ilk karanlıkta tek bir uzak ses; bölümler arasında kısa nefes
    e = np.interp(np.arange(len(x)) / SR, [0, 1.8, son - 5.0, son - 0.3, son + 9], [0.0, 1, 1, 0.0, 0])
    return x * e[:, None]


# Hazır parçalar varsa (renders/music/<parça>.flac) sentez yerine onlar kullanılır: parça → başladığı bölüm
PARCA = [("giris", "p"), ("merak", "b"), ("gerilim", "d"), ("umut", "g"), ("sinav", "i"), ("sinir", "k"), ("final", "l")]


def sureler(Z: dict) -> dict[str, float]:
    """Her parçanın doldurması gereken süre (geçiş payıyla)."""
    bas = {h: t for h, _, t, _ in Z["bolum"]}
    t = [bas[h] for _, h in PARCA] + [Z["sure"]]
    return {ad: round(t[i + 1] - t[i] + 3.0, 1) for i, (ad, _) in enumerate(PARCA)}


OLCU = {"giris": 72, "merak": 96, "gerilim": 90, "umut": 92, "sinav": 100, "sinir": 66, "final": 80}  # dakikadaki vuruş


def duzey(x: np.ndarray, pencere: float) -> np.ndarray:
    """0,1 saniyelik adımlarla kısa süreli düzey (dB), ``pencere`` saniyelik yumuşatmayla."""
    h = SR // 10
    g = (x[: len(x) // h * h].reshape(-1, h * x.shape[1]) ** 2).mean(1) + 1e-9
    k = np.hanning(max(3, int(pencere * 10) | 1))
    return 10 * np.log10(np.convolve(np.pad(g, len(k) // 2, mode="edge"), k / k.sum(), "valid"))


def dengele(x: np.ndarray, oran: float = 0.72) -> np.ndarray:
    """Parçanın kendi içindeki uzun iniş çıkışları yumuşatır: sözün altında ne kaybolur ne öne çıkar. Bitişteki sönüm olduğu gibi kalır."""
    e = duzey(x, 4.0)
    ust = np.quantile(e, 0.75)
    g = np.clip(oran * (ust - e), -5.0, 15.0)
    son = np.flatnonzero(e > ust - 26)[-1] if (e > ust - 26).any() else len(e)
    g[son:] = g[max(0, son - 10)] if son > 10 else 0.0  # sönen bitiş yükseltilmez
    g = np.convolve(np.pad(g, 10, mode="edge"), np.hanning(21) / np.hanning(21).sum(), "valid")
    return x * 10 ** (np.interp(np.arange(len(x)), (np.arange(len(g)) + 0.5) * (SR // 10), g) / 20)[:, None].astype(np.float32)


def uzat(x: np.ndarray, gerek: int, vurus: float) -> np.ndarray:
    """Parçanın duyulan kısmı gerekenden kısaysa ortasından tam ölçüler yinelenir; doğal bitişi korunur, ek yeri dalga biçimine göre seçilir."""
    e = duzey(x, 0.6)
    duyulan = int((np.flatnonzero(e > np.quantile(e, 0.75) - 20)[-1] + 1) * SR / 10)
    eksik = gerek - int(0.6 * SR) - duyulan
    if eksik <= SR // 2:
        return x[max(0, -eksik) :] if eksik < -SR else x
    bar = 240.0 / vurus * SR
    k, gec = int(np.ceil(eksik / bar)), int(1.6 * SR)
    m, iyi = x.mean(1), None
    for orta in np.arange(0.45, 0.80, 0.05):  # ek yeri: iki yanı birbirine en çok benzeyen an
        a = int(duyulan * orta)
        if a + gec > len(x) or a - (k + 0.5) * bar < 0:
            continue
        hedef = m[a : a + gec]
        for kay in range(int(k * bar * 0.985), int(k * bar * 1.015), 48):
            b = m[a - kay : a - kay + gec : 8]
            r = float((hedef[::8] * b).sum() / np.sqrt((hedef[::8] ** 2).sum() * (b**2).sum() + 1e-9))
            if iyi is None or r > iyi[0]:
                iyi = (r, a, kay)
    if iyi is None:
        return x
    _, a, kay = iyi
    w = np.sin(np.linspace(0, np.pi / 2, gec))[:, None].astype(np.float32)
    orta = x[a : a + gec] * np.sqrt(1 - w**2) + x[a - kay : a - kay + gec] * w
    y = np.concatenate([x[:a], orta, x[a - kay + gec :]])
    fazla = duyulan + kay - (gerek - int(0.6 * SR))
    return y[max(0, fazla) :]


def parcali(Z: dict) -> np.ndarray | None:
    import soundfile as sf

    D = B / "renders/music"
    if not all((D / f"{ad}.flac").is_file() for ad, _ in PARCA):
        return None
    import pyloudnorm

    m, bas = Iz(Z["sure"]), {h: t for h, _, t, _ in Z["bolum"]}
    for i, (ad, h) in enumerate(PARCA):
        x, sr = sf.read(D / f"{ad}.flac", dtype="float32", always_2d=True)
        if sr != SR:
            x = signal.resample_poly(x, SR, sr, axis=0)
        x = np.repeat(x, 2, 1) if x.shape[1] == 1 else x[:, :2]
        t0 = bas[h]
        t1 = bas[PARCA[i + 1][1]] if i + 1 < len(PARCA) else Z["sure"]
        on, arka = (0.0 if i == 0 else 0.9), (1.4 if i + 1 < len(PARCA) else 0.0)  # bir sonraki parçaya geçiş payı
        n = int((t1 - t0 + on + arka) * SR)
        x = dengele(uzat(x, n, OLCU[ad]))
        x = x[: min(len(x), n)].copy()
        x *= 10 ** ((-20.0 - pyloudnorm.Meter(SR).integrated_loudness(x)) / 20)
        a, b = int((0.6 if i == 0 else 1.3) * SR), int((1.9 if i + 1 < len(PARCA) else 2.6) * SR)
        x[:a] *= np.sin(np.linspace(0, np.pi / 2, a))[:, None].astype(np.float32)
        x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b))[:, None].astype(np.float32)
        m.koy(t0 - on, x)
    return m.x


def efekt(Z: dict, iz: dict) -> np.ndarray:
    s, S = Iz(Z["sure"]), Z["satir"]
    C = {c["ad"]: c for c in Z["cekim"]}
    K = {k["ad"]: k for k in Z["kesit"]}

    def an(c, k):
        return C[c]["bas"] + C[c]["an"][k]

    SOZ = json.loads((B / f"film/soz{EK}.json").read_text(encoding="utf-8"))["an"] if DIL else {}

    def soz(k, w, n=0):
        import plan
        if DIL:  # efektin beklediği kelimenin o dildeki karşılığı
            w, _, n = SOZ[f"{k} {w}{f'#{n}' if n else ''}"].partition("#")
            n = int(n or 0)
        return [a for x, a, _ in S[k]["kelime"] if plan.sade(x).startswith(plan.sade(w))][n]
    for k in Z["kesit"][1:]:
        if k["gecis"] == "kesik":
            s.koy(k["bas"] - 0.42, celik(1.5, 2600, 0.20), 0.8, -0.3)
            s.koy(k["bas"] - 0.40, ucus(1.05, 220, 5600, 0.5, 0.30))
            s.koy(k["bas"] - 0.02, gum(2.4, 0.42, 41))
        else:
            s.koy(k["bas"] - 0.55, ucus(1.1, 300, 2100, 0.5, 0.055))
    # giriş: yazan model, hata, dokunuş
    for i in range(27):
        s.koy(0.7 + i * 0.105, tus(0.16 + 0.05 * RS.random()), 0.8, RS.uniform(-0.25, 0.25))
    h = soz("p1", "hata")
    s.koy(h - 0.05, pit(210, 0.34, 0.5, 0.25))
    s.koy(h + 0.10, pit(158, 0.30, 0.6, 0.2))
    d = an("acilis", "dokun")
    s.koy(d - 1.9, yukselis(1.9, 0.30, 120, 520))
    s.koy(d, celik(2.6, 1860, 0.42))
    s.koy(d, gum(3.6, 0.95, 38))
    s.koy(d + 0.05, ucus(3.4, 160, 3600, 0.16, 0.34))
    for i in range(26):
        s.koy(d + 0.25 + i * 0.16 + RS.random() * 0.1, can(RS.choice([74, 77, 81, 84, 86, 89]), 1.8, 0.7), 0.10 * np.exp(-i * 0.07), RS.uniform(-0.9, 0.9))
    b = S["p4"]["bas"] - 0.12
    s.koy(b - 0.02, celik(2.2, 2900, 0.34), 1, -0.4)
    s.koy(b + 0.02, ucus(0.9, 400, 7200, 0.42, 0.26))
    s.koy(b + 0.22, gum(3.0, 0.75, 41))
    for w, n in (("ölçen", 74), ("önceden", 77), ("durduran", 81)):
        s.koy(soz("p4", w), can(n, 2.2, 0.9), 0.55)
    # sayılar, ağ
    a = soz("a1", "yüz") - 0.1
    for i in range(44):
        s.koy(a + i * 0.042, tik(0.07, 2600 + 900 * RS.random()), 1, RS.uniform(-0.5, 0.5))
    s.koy(an("gergin", "cek"), yukselis(1.8, 0.42, 90, 300))
    r = an("gergin", "birak")
    s.koy(r, tel(33, 1.0, 2.6, 0.9), 1.5)
    s.koy(r, gum(2.8, 0.7, 36))
    s.koy(r + 0.05, ucus(2.8, 140, 1900, 0.18, 0.26))
    for w, n in (("yalnız", 62), ("arkasındaki", 69), ("yoksa", 74)):
        s.koy(soz("b2", w), can(n, 2.0, 0.6), 0.5)
    # deney tüpü: damlalar ve ışıyan sıvı
    for i in range(12):
        s.koy(C["tup"]["bas"] + 0.25 + i * 0.36 + 0.62, damla(620 + 70 * (i % 5), 0.24), 1, 0.3 * (-1) ** i)
    s.koy(an("tup", "dol"), kalkan_(0.5))
    # çabem
    t = an("cabem", "gel")
    for i in range(3):
        s.koy(t + 0.15 + i * 0.42, pit(330 + 60 * i, 0.34, 0.24, -0.7), 1, -0.4 + 0.2 * i)
    for i in range(5):
        s.koy(an("cabem", "ad") + 0.05 + i * 0.09, pit(430 + 45 * i, 0.32, 0.18, 0.5), 1, -0.3 + 0.15 * i)
    t = an("cabem", "ikinci")
    for i in range(3):
        s.koy(t + i * 0.38, pit(470 + 70 * i, 0.32, 0.22, -0.7), 1, 0.6 - 0.15 * i)
    t = an("cabem", "ler")
    s.koy(t, tas_(0.6, 0.7))
    for i, n in enumerate((77, 81, 84)):
        s.koy(t + 0.04 + i * 0.07, can(n, 1.6, 0.7), 0.42, 0.2)
    t = an("cabem", "lar")
    s.koy(t, pit(190, 0.55, 0.42, 0.5), 1, 0.2)
    s.koy(t + 0.05, gum(0.9, 0.30, 70))
    for i in range(3):
        s.koy(t + 0.55 + i * 0.24, tas_(0.34 * 0.7**i, 0.55), 1, 0.4 + 0.1 * i)
    # yüz cümle
    t = soz("c7", "değişimi") - 1.4
    for i in range(42):
        s.koy(t + 1.15 * (i / 42) ** 0.8, tik(0.09, 1500 + 22 * i), 1, RS.uniform(-0.5, 0.1))
    # ok ve hedef
    v = soz("d1", "sonucu") - 0.35
    s.koy(v - 0.12, ucus(0.46, 700, 5200, 0.7, 0.36))
    s.koy(v + 0.28, tas_(0.9, 0.38))
    s.koy(v + 0.28, gum(0.7, 0.45, 75))
    c = soz("d1", "beklentisini") - 0.2
    for i in range(4):
        s.koy(c + i * 0.32, ucus(0.6, 900, 2600, 0.5, 0.08), 0.9)
    # mühür
    s.koy(an("muhur", "damla") + 0.1, damla(240, 0.5, 0.4))
    t = an("muhur", "bas")
    s.koy(t, gum(1.9, 0.95, 52))
    s.koy(t, tas_(0.6, 0.35))
    # kura
    t = C["kura"]["bas"]
    for i in range(90):
        s.koy(t + 0.1 + i * 0.14 + RS.random() * 0.06, tas_(0.05 + 0.05 * RS.random(), RS.uniform(0.5, 0.9)), 1, RS.uniform(-0.3, 0.3))
    for i, o in enumerate(iz["kura"]["olay"]):
        s.koy(t + o[1], tas_(0.55, 0.55 + 0.03 * i), 1, -0.6 + 0.4 * o[2])
        s.koy(t + o[1], can(65 + (0, 4, 7, 9, 12, 14, 16, 19, 21)[i % 9], 1.4, 0.5), 0.22, -0.6 + 0.4 * o[2])
    # taşlar: her çarpma anı devrilme hesabından
    for ad, g in (("kural", 1.0), ("sizma", 1.0), ("turkce", 0.9), ("kalkan", 0.9)):
        L = [o for o in iz[ad]["olay"] if o[0] in ("tas", "yere") and o[1] > 0.05]
        for o in L:
            y = float(np.clip((o[2] - 6) / 12, -0.7, 0.7))
            s.koy(C[ad]["bas"] + o[1], tas_(0.58 * g, 1.0 + RS.normal() * 0.04) if o[0] == "tas" else tas_(0.7 * g, 0.5), 1, y)
            if o[0] == "yere":
                s.koy(C[ad]["bas"] + o[1], gum(1.6, 0.42 * g, 58), 1, y)
    s.koy(an("kural", "bas") - 0.08, celik(1.4, 2350, 0.24))
    t = an("sizma", "alta")
    s.koy(t - 0.2, ucus(2.4, 90, 700, 0.5, 0.36))
    for t in (an("sizma", "alta") + 0.5, an("sizma", "alta") + 3.3, an("turkce", "bas") + 0.7, an("kalkan", "carp") - 1.5):
        s.koy(t, yukselis(1.9, 0.20, 160, 640))
        for i in range(12):
            s.koy(t + i * 0.16, can(RS.choice([62, 65, 69, 74]) + 12, 1.0, 1.1), 0.12, -0.8 + 1.6 * i / 11)
    # dört kare, yön
    for w, k, n in (("aynı", "f7", 69), ("başka", "f7", 64), ("ilgisiz", "f8", 62)):
        s.koy(soz(k, w) - 0.05, can(n, 1.8, 0.6), 0.42)
    for i in range(4):
        s.koy(soz("f9", "ingilizceden") + i * 0.16, ucus(0.8, 400, 3000, 0.6, 0.12))
    # röntgen ışığı ve tarama
    t = K["rontgen"]["bas"] + 0.7
    for i in (0, 0.13, 0.3, 0.42):
        s.koy(t + i, tik(0.35, 1100))
    n = int(6.5 * SR)
    u = np.arange(n) / SR
    s.koy(t + 0.4, sum(np.sin(2 * np.pi * f * u) * a for f, a in ((100, 1), (200, 0.6), (300, 0.3))) * np.minimum(1, u / 0.3) * np.minimum(1, (6.5 - u) / 1.5) * 0.016)
    a, b = an("tara", "bas"), an("tara", "bit")
    n = int((b - a + 0.6) * SR)
    u = np.arange(n) / SR
    s.koy(a - 0.2, (np.sin(2 * np.pi * np.cumsum(330 + 90 * np.sin(u * 2.1)) / SR) * 0.5 + np.sin(2 * np.pi * np.cumsum(660 + 180 * np.sin(u * 2.1)) / SR) * 0.3) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * u)) * np.minimum(1, u / 0.5) * np.minimum(1, (n / SR - u) / 0.5) * 0.055)
    for w, m in (("sağlam", 81), ("devrilmeye", 61)):
        s.koy(soz("g2", w), can(m, 2.0, 0.8), 0.55)
    # hava
    s.koy(an("hava", "gun") - 0.4, kalkan_(0.34))
    for i, m in enumerate((77, 81, 84, 89)):
        s.koy(an("hava", "gun") + i * 0.09, can(m, 2.0, 0.6), 0.36, -0.5)
    f = an("hava", "firt")
    s.koy(f + 0.3, yagmur(C["hava"]["bit"] - f - 0.2, 0.05))
    for o in iz["hava"]["olay"]:
        s.koy(C["hava"]["bas"] + o[1], tik(0.20, 1700), 1, 0.4)
    for g, q in ((0.62, 0.62), (2.1, 0.40), (3.85, 0.36)):
        s.koy(f + g, gok(3.4, q), 1, 0.35)
    # kalkan
    s.koy(an("kalkan", "or_"), kalkan_(0.95))
    s.koy(an("kalkan", "or_"), ucus(1.6, 260, 4200, 0.35, 0.22))
    for g in (0, 1.9):
        t = an("kalkan", "carp") + g
        s.koy(t, gum(1.8, 0.55 - 0.2 * bool(g), 62), 1, 0.4)
        for m in (74, 81, 86):
            s.koy(t, can(m, 2.4, 1.2), 0.30, 0.4)
    # sınav: damga, sayaçlar, işaretler
    s.koy(soz("h5", "elli") - 0.3, pit(170, 0.5, 0.4, 0.3))
    s.koy(soz("h6", "bozulmadı") - 0.3, can(81, 2.2, 0.7), 0.6)
    t = soz("i1", "zaman")
    s.koy(t, gum(1.4, 0.8, 60))
    s.koy(t, tas_(0.8, 0.4))
    a = S["i2"]["bas"]
    for i in range(18):
        s.koy(a + 0.1 + i * 0.075, pit(380 + 18 * i, 0.16, 0.12, 0.3), 1, -0.6 + 0.24 * (i % 6))
    t = soz("i2", "seksen") - 0.2
    for i in range(89):
        s.koy(t + i * 0.013, tik(0.055, 2200 + 14 * i), 1, RS.uniform(-0.7, 0.7))
    t = soz("i3", "araç")
    for i in range(18):
        s.koy(t - 0.1 + i * 0.06, tik(0.14, 2400 + 60 * i), 1, 0.1)
    s.koy(soz("i4", "sıfıra") - 0.2, can(77, 2.2, 0.6), 0.55)
    s.koy(soz("i5", "düzeldi") - 0.2, can(81, 2.2, 0.6), 0.55)
    t = an("tekil", "don")
    s.koy(t - 0.05, celik(1.6, 2350, 0.26))
    s.koy(t + 0.1, ucus(1.1, 500, 3400, 0.45, 0.16))
    s.koy(t + 1.45, tas_(0.6, 0.7))
    for i in range(5):
        s.koy(an("tekil", "kal") + i * 0.12, can((69, 72, 74, 77, 81)[i], 1.6, 0.7), 0.34, -0.2 + 0.2 * i)
    a = S["i7"]["bas"] + 0.25
    for i in range(8):
        if i != 2:
            s.koy(a + i * 0.13, tik(0.26, 2500 + 90 * i), 1, 0.4 * (-1) ** i)
    s.koy(soz("i7", "biri") - 0.2, pit(150, 0.55, 0.5, 0.25))
    a = soz("i8", "yeniden") - 0.5
    for i in range(120):
        s.koy(a + i * 0.013, tik(0.05, 3000 + 8 * i), 1, -0.5 + (i % 15) / 15)
    s.koy(soz("i8", "tek") - 0.2, can(81, 2.4, 0.6), 0.6)
    # enerji: dolan gözler
    for w, k, n, sure in (("denemektir", "j1", 40, 1.2), ("kırkta", "j2", 1, 0.3), ("dörtte", "j2", 10, 1.1), ("tek", "j3", 44, 1.2)):
        t = soz(k, w) - (0.8 if k == "j1" else 0.3)
        for i in range(n):
            s.koy(t + sure * (i / max(1, n)) ** 1.2, tik(0.13, 900 + 34 * i), 1, -0.3 + 0.6 * i / 44)
    # kapanış: iki dost döner, sevinir
    t = an("kapanis", "don")
    s.koy(t, ucus(1.0, 300, 1600, 0.5, 0.10))
    t = an("kapanis", "ziplama")
    for i, (g, f_) in enumerate(((0, 340), (0.22, 440), (0.72, 370), (0.94, 480))):
        s.koy(t + g, pit(f_, 0.30, 0.24, -0.8), 1, -0.3 if i % 2 == 0 else 0.3)
    b = S["l3"]["bas"] - 0.1
    s.koy(b, celik(2.4, 2900, 0.30), 1, -0.4)
    s.koy(b + 0.2, gum(3.4, 0.7, 41))
    for i, m in enumerate((77, 81, 84, 89, 93)):
        s.koy(S["l3"]["bit"] + 0.2 + i * 0.13, can(m, 3.2, 0.5), 0.36, -0.5 + 0.25 * i)
    return s.x + 0.22 * sar(s.x, yanki(2.6, 0.62))


# ------------------------------------------------------------------ karışım
def oku(p: Path) -> np.ndarray:
    with wave.open(str(p)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        if w.getframerate() != SR or w.getnchannels() != 1:
            raise SystemExit(f"{p.name}: 48 kHz tek kanal bekleniyordu")
    return x


def yaz(p: Path, x: np.ndarray) -> None:
    with wave.open(str(p), "wb") as w:
        w.setnchannels(x.shape[1])
        w.setsampwidth(3)
        w.setframerate(SR)
        y = np.clip(x, -1, 1)
        i = (y * 8388607).astype(np.int32)
        w.writeframes(np.ascontiguousarray(i.reshape(-1, 1)).view(np.uint8).reshape(-1, 4)[:, :3].tobytes())


def zarf(x: np.ndarray, hizli: float = 0.03, yavas: float = 0.45) -> np.ndarray:
    """Konuşmanın kısık/açık izi (10 ms adımlı), sonra örnek hızına açılır."""
    h = SR // 100
    e = np.sqrt((x[: len(x) // h * h].reshape(-1, h) ** 2).mean(1) + 1e-12)
    y, k = np.zeros_like(e), 0.0
    a, b = np.exp(-0.01 / hizli), np.exp(-0.01 / yavas)
    for i, v in enumerate(e):
        k = a * k + (1 - a) * v if v > k else b * k + (1 - b) * v
        y[i] = k
    return np.interp(np.arange(len(x)) / h, np.arange(len(y)), y)


def main() -> None:
    import pyloudnorm

    Z = json.loads((B / f"zaman{EK}.json").read_text(encoding="utf-8"))
    iz = {c["ad"]: json.loads((B / "renders/3d" / SCENES[c["ad"]] / "iz.json").read_text(encoding="utf-8")) for c in Z["cekim"]}
    n = int(Z["sure"] * SR)
    son = int(60 * SR) if "--deney" in sys.argv else n
    (B / "renders").mkdir(exist_ok=True)
    o = pyloudnorm.Meter(SR)
    m = parcali(Z)
    m, e = (muzik(Z) if m is None else m)[:n], efekt(Z, iz)[:n]
    m *= 10 ** ((-23.0 - o.integrated_loudness(m)) / 20)
    s = np.zeros(n, np.float32)
    for k, v in Z["satir"].items():
        p = B / f"voice{EK}" / f"{k}.wav"
        if p.is_file():
            x = oku(p)
            i = int(v["bas"] * SR)
            s[i : i + len(x)] += x[: n - i]
    if np.abs(s).max() > 0:
        s = suz(s, "high", 70) * 1.0
        s *= 10 ** ((-16.5 - o.integrated_loudness(s)) / 20)
        # konuşurken müzik 8,5 dB, efektler 4 dB geri çekilir
        z = np.clip(zarf(s) / 0.05, 0, 1)
        m *= (10 ** (-8.5 * z / 20))[:, None].astype(np.float32)
        e *= (10 ** (-4.0 * z / 20))[:, None].astype(np.float32)
    e *= 0.55
    ses2 = np.stack([s, s], 1)
    oda = sar(ses2, yanki(0.9, 0.16, 4200, 0.008)) * 0.045 if np.abs(s).max() > 0 else 0.0  # konuşmaya çok hafif oda
    x = ses2 + oda + m + e
    x *= 10 ** ((-16.0 - o.integrated_loudness(x)) / 20)
    # tepe sınırlayıcı: −1 dBFS
    tavan, h = 10 ** (-1.2 / 20), int(0.004 * SR)
    tepe = np.abs(x).max(1)
    tut = np.maximum(1.0, signal.oaconvolve(np.maximum(1.0, np.array(tepe / tavan)) - 1.0, np.hanning(2 * h) / np.hanning(2 * h).sum(), "same") + 1.0)
    ust = np.maximum.reduceat(np.maximum(1.0, tepe / tavan), np.arange(0, len(tepe), h))
    ust = np.maximum(ust, np.maximum(np.roll(ust, 1), np.roll(ust, -1)))
    kaz = np.interp(np.arange(len(tepe)), np.arange(len(ust)) * h + h / 2, ust)
    x = x / np.maximum(tut, kaz)[:, None]
    for ad, y in (("muzik", m), ("efekt", e), ("karisim", x)):
        yaz(B / "renders" / f"{ad}{EK}.wav", y[:son])
    print(f"karışım {len(x) / SR:.1f} sn; bütünleşik ses düzeyi {o.integrated_loudness(x):.1f} LUFS, tepe {20 * np.log10(np.abs(x).max()):.1f} dBFS; müzik {o.integrated_loudness(m):.1f}, efekt {o.integrated_loudness(e):.1f} LUFS")


if __name__ == "__main__":
    sys.path.insert(0, str(B))
    if "--sureler" in sys.argv:
        print(json.dumps(sureler(json.loads((B / "zaman.json").read_text(encoding="utf-8")))))
    else:
        main()
