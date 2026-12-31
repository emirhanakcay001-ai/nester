"""Öngörü: düzeltmeden önce, düzeltmenin sonucunu söyle.

Ne öngörülür?  Her grup için yanlış oranındaki değişim (puan): düzeltmenin sonunda ("son") ve yol boyunca en kötü anda ("enkotu").
Neye bakılır?  İki düzey:
  sifir   Hiç eğitim adımı atılmaz. Yalnız özgün modelin puanları okunur: grup şu an ne kadar yanlış yapıyor, iki sınıf birbirinden ne kadar ayrı, grubun
          puanları kendi ayrımının yarısı ya da tamamı kadar itilirse kaç cümle yanlışa döner ("kırılganlık")?
  prova   Gerçek düzeltmenin ilk adımları atılır (PROVA) ve aynı gruplar yeniden okunur: ne kadar oynadılar, düzeltilen biçim nereye vardı?
Nasıl?  Daha önce sonuna kadar izlenmiş düzeltmelerin tablosundan (``ongoru_tablosu.npz``) bir Gauss süreci kurulur. Ayarlar sabittir ve az sayıdadır:
  ölçeklerini kendisi bulan daha karmaşık sürüm, görmediği model ailelerinde daha iyi çıkmadı (results/dev/k13_forecast/secim.md). Hesap, etkinin işaretli
  karekökünde yapılır: büyük etkilerin hatası da büyüktür; karekökte hata payı etkinin boyundan bağımsız hâle gelir, geri çevrilince küçük etkide dar,
  büyük etkide geniş bir aralık verir.
Ne kadar güvenilir?  Hata payı, her model ailesi sırayla dışarıda bırakılarak ölçülen gerçek hatalardan gelir; aralıklar da onlarla ayarlanır.

Tabloyu üreten betik (analysis/k13_ongoru.py) ile araç AYNI ``olc`` işlevini kullanır; öznitelikler iki yerde ayrı ayrı hesaplanmaz.
"""
from __future__ import annotations

import json
from collections.abc import Sequence
from dataclasses import dataclass
from math import erf, sqrt
from pathlib import Path

import numpy as np

from .olcum import ayrim, orta

PROVA = (10, 20)  # provada ölçülen adımlar; prova son adımda biter
HEDEFLER = ("son", "enkotu")
DUZEYLER = ("sifir", "prova")
OLCEK, TUR_PAYI, GURULTU = 1.0, 0.3, 0.2  # çekirdeğin genişliği, tür ortalamasının ağırlığı, gürültü (standartlaştırılmış birimde); sabittir
TABLO = Path(__file__).with_name("ongoru_tablosu.npz")
HAM = ("yanlis", "j", "kirilgan_yarim", "kirilgan_tam", "netlik", "ayrim", "d_yanlis", "d_j")  # sıfır düzeyinin ham sütunları (d_: düzeltilen biçim)
ERKEN = ("yanlis", "j", "pay", "d_doz", "d_j")  # her prova ölçümünde okunanlar


# ------------------------------------------------------------------ ham ölçümler (tablo ve araç için ortak)
def _an(S: np.ndarray, B: np.ndarray, y: np.ndarray, uye: np.ndarray, yon: float) -> tuple[float, float, float]:
    """Yanlış oranı (%), J ve alınan pay (kendi ayrımına oranla, düzeltme yönünde)."""
    t, b, s = orta(B, y), ayrim(B, y), ayrim(S, y)
    q = S > t
    return (100 * float(((S > 0) != y[:, None])[:, uye].mean()), float((q[y].mean(0) - q[~y].mean(0))[uye].mean()), float((yon * (s - b) / np.maximum(np.abs(b), 0.3))[uye].mean()))


def _itilmis(B: np.ndarray, y: np.ndarray, uye: np.ndarray, r: float) -> float:
    """Her sınıfın ortalaması orta noktaya ``r`` oranında yaklaştırılsa yanlış oranı ne olur (%)? r = 1: iki sınıf üst üste biner."""
    m1, m0 = B[y].mean(0), B[~y].mean(0)
    o = (m1 + m0) / 2
    return 100 * float((((np.where(y[:, None], B - r * (m1 - o), B - r * (m0 - o))) > 0) != y[:, None])[:, uye].mean())


def olc(B: np.ndarray, y: np.ndarray, uye: np.ndarray, Bd: np.ndarray, yd: np.ndarray, yon: float, prova: Sequence[tuple[np.ndarray, np.ndarray]] = ()) -> dict:
    """Bir grubun ham ölçümleri. ``B``: grubun özgün puanları (cümle × çift); ``Bd``, ``yd``: düzeltilen kuralın grubu (ilk çift düzeltilen biçimdir).
    ``prova``: her prova ölçümü için (grubun puanları, düzeltilen kuralın puanları)."""
    B, Bd, y, yd = np.asarray(B, float), np.asarray(Bd, float), np.asarray(y, bool), np.asarray(yd, bool)
    ilk = np.arange(Bd.shape[1]) == 0
    w, j, _ = _an(B, B, y, uye, yon)
    dw, dj, _ = _an(Bd, Bd, yd, ilk, yon)
    ay, ss = ayrim(B, y)[uye], np.sqrt((B[y].var(0) + B[~y].var(0)) / 2)[uye]
    ham = [w, j, _itilmis(B, y, uye, 0.5), _itilmis(B, y, uye, 1.0), float((ay / np.maximum(ss, 1e-6)).mean()), float(np.abs(ay).mean()), dw, dj]
    erken = []
    for S, Sd in prova:
        a, b = _an(np.asarray(S, float), B, y, uye, yon), _an(np.asarray(Sd, float), Bd, yd, ilk, yon)
        erken.append([*a, b[2], b[1]])
    return {"ham": ham, "erken": erken}


def oznitelik(ham: np.ndarray, erken: np.ndarray | None = None) -> np.ndarray:
    """Ham ölçümlerden, birbirine yakın büyüklükte öznitelikler. Bölenler sabittir (veriden hesaplanmaz)."""
    h = np.atleast_2d(np.asarray(ham, float))
    w, j, ky, kt, net, ay, dw, dj = h.T
    X = [w / 20, j / 0.3, dj / 0.3, dw / 20, (kt - w) / 25, (ky - w) / 15, net / 3, np.log(ay + 0.5) / 0.7]
    if erken is not None:
        e = np.asarray(erken, float).reshape(len(h), -1, len(ERKEN))
        for i in range(e.shape[1]):
            ew, ej, pay, doz, _ = e[:, i].T
            X += [(ew - w) / 20, np.clip(pay, -2, 4) / 0.7, (ej - j) / 0.5, np.clip(doz, -1, 6)]
        X.append(e[:, -1, 4] / 0.7)
    return np.stack(X, 1)


# ------------------------------------------------------------------ Gauss süreci
def _kok(tur: str) -> str:
    """Birbirine yakın türler (uydurma ve gerçek kelime; kardeş ve havuz) ortak bir ortalamadan pay alır."""
    bas, _, son = tur.partition(":")
    bas = bas.replace("-gercek", "").replace("-istisna", "").replace("istisna", "kardes").replace("gercek", "kardes").replace("havuz", "kardes")
    return bas + (":" + son if son else "")


def cekirdek(X: np.ndarray, a: Sequence[str], Q: np.ndarray, b: Sequence[str]) -> np.ndarray:
    """Benzerlik: yakın ölçümler + aynı tür grup. Aynı türdeki yakın ölçümler iki kat sayılır."""
    k = sqrt(X.shape[1]) * OLCEK
    A, B = X / k, Q / k
    e = np.exp(-0.5 * np.maximum((A**2).sum(1)[:, None] + (B**2).sum(1)[None] - 2 * A @ B.T, 0))
    ayni = np.asarray(a)[:, None] == np.asarray(b)[None]
    kok = np.array([_kok(t) for t in a])[:, None] == np.array([_kok(t) for t in b])[None]
    return e * (1 + ayni) + TUR_PAYI * ayni + 0.5 * TUR_PAYI * kok


@dataclass
class Kestirim:
    """Bir grubun öngörüsü (puan). ``sapma``: hata payı ölçeği (aile dışarıda bırakılarak ölçülen hatalarla ayarlı)."""

    deger: float
    alt80: float
    ust80: float
    alt95: float
    ust95: float
    kok: float  # öngörü ve hata payı, işaretli karekök biriminde (olasılık hesabı için)
    sapma: float
    oncelik: float  # modele hiç bakmayan ortalama (aynı tür grupların ortalaması): karşılaştırma için

    def olasilik(self, esik: float) -> float:
        """Etkinin ``esik`` puanı aşma olasılığı."""
        return 0.5 * (1 - erf((float(kok(esik)) - self.kok) / (max(self.sapma, 1e-9) * sqrt(2))))


def kok(y):
    """İşaretli karekök: hesabın yapıldığı birim."""
    y = np.asarray(y, float)
    return np.sign(y) * np.sqrt(np.abs(y))


def kare(z):
    """``kok``un tersi."""
    z = np.asarray(z, float)
    return np.sign(z) * z**2


class Ongorucu:
    """Tek bir düzey, hedef, yön ve tarif için öngörücü."""

    def __init__(self, X: np.ndarray, tur: Sequence[str], hedef: np.ndarray, aile: Sequence[str], once: np.ndarray):
        self.X, self.tur, self.aile, self.y, self.once = np.asarray(X, float), list(tur), np.asarray(aile), np.asarray(hedef, float), np.asarray(once, float)
        if len(set(aile)) < 3:
            raise ValueError("öngörücü en az üç model ailesi ister")
        k = kok(self.y)
        self.ort, self.olcek = float(k.mean()), float(k.std()) or 1.0
        z = (k - self.ort) / self.olcek
        self.Ki = np.linalg.inv(cekirdek(self.X, self.tur, self.X, self.tur) + GURULTU * np.eye(len(z)))
        self.a = self.Ki @ z
        self.disarida_kok, self.sd = self._aile_disi(z)
        self.disarida = np.clip(kare(self.disarida_kok), -self.once, 100 - self.once)  # her satırın aile-dışı öngörüsü (puan)
        self.oran = np.abs(self.disarida_kok - k) / self.sd
        self.k80, self.k95 = self._nicelik(self.oran)

    @staticmethod
    def _nicelik(oran: np.ndarray) -> tuple[float, float]:
        """Ölçekli hataların yüzde 80 ve 95 nicelikleri: aralıkların genişliğini bunlar belirler (bölüşüm varsayımı yoktur)."""
        return float(np.quantile(oran, 0.80)), float(np.quantile(oran, 0.95))

    def _aile_disi(self, z: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Her satırın, KENDİ ailesinin bütün satırları çıkarılınca alacağı öngörü (kapalı biçim; süreç yeniden kurulmaz)."""
        p, v = np.zeros(len(z)), np.zeros(len(z))
        for f in np.unique(self.aile):
            i = np.where(self.aile == f)[0]
            M = np.linalg.inv(self.Ki[np.ix_(i, i)])
            p[i], v[i] = z[i] - M @ self.a[i], np.diag(M)
        return p * self.olcek + self.ort, np.sqrt(v) * self.olcek

    def aralik_disarida(self, duzey: float = 0.80) -> tuple[np.ndarray, np.ndarray]:
        """Her satırın aile-dışı aralığı; genişlik katsayısı da KENDİ ailesinin hataları çıkarılarak bulunur (kapsamanın dürüst sınaması için)."""
        k = np.array([np.quantile(self.oran[self.aile != f], duzey) for f in self.aile])
        ic = lambda z: np.clip(kare(z), -self.once, 100 - self.once)
        return ic(self.disarida_kok - k * self.sd), ic(self.disarida_kok + k * self.sd)

    def oncelik(self, tur: str, haric: str | None = None) -> float:
        """Aynı tür grupların ortalama etkisi (``haric`` ailesi dışında). Tür tabloda yoksa bütün satırların ortalaması."""
        m = np.array([t == tur for t in self.tur]) & (self.aile != haric if haric else True)
        g = self.aile != haric if haric else np.ones(len(self.y), bool)
        return float(self.y[m].mean() if m.any() else self.y[g].mean())

    def kestir(self, X: np.ndarray, tur: Sequence[str], once: Sequence[float]) -> list[Kestirim]:
        X = np.atleast_2d(np.asarray(X, float))
        k = cekirdek(X, tur, self.X, self.tur)
        oz = 2 + 1.5 * TUR_PAYI + GURULTU
        v = np.maximum(oz - np.einsum("ij,jk,ik->i", k, self.Ki, k), GURULTU)
        m, sd = k @ self.a * self.olcek + self.ort, np.sqrt(v) * self.olcek
        out = []
        for d, e, t, w in zip(m, sd, tur, once):
            kes = lambda x: float(np.clip(kare(x), -w, 100 - w))
            out.append(Kestirim(kes(d), kes(d - self.k80 * e), kes(d + self.k80 * e), kes(d - self.k95 * e), kes(d + self.k95 * e), float(d), float(self.k80 * e / 1.2816), self.oncelik(t)))
        return out


# ------------------------------------------------------------------ tablo
class Tablo:
    """Geçmiş düzeltmelerin tablosu: her satır bir hücrenin bir tohumunda bir gruptur."""

    def __init__(self, sutun: dict[str, np.ndarray], bilgi: dict | None = None):
        self.s, self.bilgi = {k: np.asarray(v) for k, v in sutun.items()}, bilgi or {}
        self._kurulu: dict[tuple, Ongorucu] = {}

    def __len__(self) -> int:
        return len(self.s["aile"])

    @classmethod
    def oku(cls, yol: Path = TABLO) -> "Tablo":
        with np.load(yol, allow_pickle=False) as z:
            s = {k: z[k] for k in z.files if k != "bilgi"}
            return cls(s, json.loads(str(z["bilgi"])) if "bilgi" in z.files else {})

    def yaz(self, yol: Path = TABLO) -> None:
        np.savez_compressed(yol, bilgi=json.dumps(self.bilgi, ensure_ascii=False), **self.s)

    def sec(self, m: np.ndarray) -> "Tablo":
        return Tablo({k: v[m] for k, v in self.s.items()}, self.bilgi)

    def hazirla(self, yon: str) -> None:
        """Bir yönün bütün öngörücülerini kurar (bellekte kalırlar)."""
        for d in DUZEYLER:
            for h in HEDEFLER:
                self.ongorucu(d, h, yon)

    def ongorucu(self, duzey: str, hedef: str, yon: str = "ters", tarif: str = "yalin") -> Ongorucu:
        """Bu soru için kurulmuş öngörücü (aynı tablo nesnesinde bir kez kurulur)."""
        a = (duzey, hedef, yon, tarif)
        if a not in self._kurulu:
            self._kurulu[a] = self._kur(*a)
        return self._kurulu[a]

    def _kur(self, duzey: str, hedef: str, yon: str, tarif: str) -> Ongorucu:
        if duzey not in DUZEYLER or hedef not in HEDEFLER:
            raise ValueError(f"duzey: {DUZEYLER}; hedef: {HEDEFLER}")
        t = self.sec((self.s["yon"] == yon) & (self.s["tarif"] == tarif))
        if not len(t):
            raise ValueError(f"tabloda bu yön ve tarif için satır yok: {yon}, {tarif}")
        X = oznitelik(t.s["ham"], t.s["erken"] if duzey == "prova" else None)
        return Ongorucu(X, t.s["tur"].tolist(), t.s[hedef], t.s["aile"].tolist(), t.s["once"])
