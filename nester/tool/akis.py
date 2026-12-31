"""Akış: teşhis → öngörü → karar → düzeltme → doğrulama.

Sıra önemlidir ve kayda geçer: öngörü ve karar, düzeltme başlamadan önce diske yazılır. Üç ayrı kelime kümesi kullanılır: düzeltmenin gördüğü kelimeler,
öngörünün ve durma kararının baktığı "yoklama" kelimeleri, sonucun ölçüldüğü "sinama" kelimeleri. Sınama kelimelerine sonuç ölçülene dek bakılmaz.

Karar kuralı (sabitler aşağıda):
  * Bir kuralın herhangi bir grubunda ZARAR puandan çok bozulma olasılığı RISK'i aşıyorsa o kural korunur. Koruma ucuzdur, kaçırılan zarar pahalıdır; eşik bu yüzden düşüktür.
  * İstisna kelimeler (saat-ler, el problema) ancak istenirse korunur. Listeyi korumak listedekileri kurtarıyor; listede olmayanlara etkisi ise kurala göre
    değişti: ünlü uyumunda onlara da yaradı, İspanyolca cinsiyette onları bozdu (results/dev/k13_ozet.md, bölüm 4). Araç istisnaları her durumda ölçer ve raporlar.
  * Riskli kural yoksa düzeltme, provanın kaldığı yerden sürer: prova boşa gitmez.
  * Düzeltme, biçim art arda iki yoklamada öğrenilmiş göründükten, izlenen hiçbir grup bozuk kalmadıktan ve (geniş kapsamda) öteki biçimlerdeki iyileşme durduktan
    sonra durur; en geç tarifin son adımında biter.
"""
from __future__ import annotations

import datetime as dt
import json
from collections.abc import Sequence
from dataclasses import asdict, dataclass, replace
from pathlib import Path

import numpy as np

from . import SURUM, olcum as o, ongoru as og
from .duzeltme import YALIN, Duzeltme, MetinHavuzu, Tarif, koruma_havuzu, metin_kaymasi, metin_satirlari
from .enerji import Sayac, topla

ZARAR, RISK = 5.0, 0.20  # "bozulma" sayılan artış (puan) ve korumayı açan olasılık
KORUMALI = Tarif(ad="korumali", koru_doz=4.0, koru_tek=True, koru_zor=True)  # seçimin dayanağı: results/dev/k13_protection2/koruma.md
DURMA = (40, 60, 80, 100, 120, 140, 160)  # durma kararı için yoklama yapılan adımlar
OGRENDI, TASMA = 95.0, 1.0  # düzeltilen biçimde istenen isabet (%; onarımda doğru, tersini öğretmede ters cevap oranı); izlenen gruplarda izin verilen artış (puan)


@dataclass(frozen=True)
class Istek:
    """Kullanıcının istediği düzeltme."""

    kural: str
    bicim: str = ""  # boşsa kuralın olağan biçimi
    yon: str = "onar"  # onar: doğrusunu öğret; ters: tersini öğret (dayanıklılık denemesi)
    kapsam: str = "kural"  # düzeltme nereye yayılsın: bütün kural mı, yalnız bu biçim mi?
    koru: str = "oto"  # oto: öngörünün riskli bulduğu kurallar; hepsi; yok; ya da + ile kural adları
    istisna: bool = False  # onarımda düzeltilen kuralın, korunan kurallarda o kuralların bilinen istisna kelimeleri de korunsun
    kelime: str = "arac-v1"
    tohum: int = 0
    prova: bool = True
    durma: bool = True

    def __post_init__(self):
        for ad, izin in (("yon", ("onar", "ters")), ("kapsam", ("kural", "bicim"))):
            if getattr(self, ad) not in izin:
                raise ValueError(f"{ad}: {', '.join(izin)}")

    @property
    def isaret(self) -> float:
        return 1.0 if self.yon == "onar" else -1.0


def simdi() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


class Oturum:
    """Bir model ile bir isteğin ortak durumu: görevler, gruplar, özgün puanlar, enerji sayacı."""

    def __init__(self, lm, istek: Istek, bakilan: Sequence[str] = o.KURALLAR, tablo: og.Tablo | None = None, sayac: Sayac | None = None, n_sinama: int = 200):
        self.lm, self.istek, self.sayac = lm, istek, sayac or Sayac(lm)
        self.tablo = tablo or og.Tablo.oku()
        with self.sayac("hazirlik"):
            self.tablo.hazirla(istek.yon)  # öngörücü bir kez kurulur; modele bağlı değildir
            self.gorev = o.gorev_yukle(lm, istek.kural, istek.kelime, istek.bicim, n_sinama)
            self.bakilan = o.bakilan_yukle(lm, [k for k in bakilan if k != istek.kural], istek.kelime, n_sinama=n_sinama)
            self.PY = o.paneller(lm, self.gorev, self.bakilan, "yoklama", ilgisiz=False)
        with self.sayac("yoklama_ozgun"):
            self.BY = o.puanla(lm, self.PY)
        self._metin = None
        # Modelin bilmediği kural (yoklamada J < 0,5) ne korunabilir ne bozulabilir: bundan sonra ölçülmez, boşuna enerji harcanmaz
        z = self.ozet(self.BY, self.BY, self.PY)
        self.bilinen = [k for k in self.bakilan if z[f"dil:{k}"]["j"] >= 0.5]
        self.bilinmeyen = [k for k in self.bakilan if k not in self.bilinen]
        at = lambda ad: (ad.partition(":")[2] or ad.partition("-")[2]) in self.bilinmeyen  # noqa: E731
        self.PY, self.BY = ({n: v for n, v in x.items() if not at(n)} for x in (self.PY, self.BY))
        self.duzeltme: Duzeltme | None = None
        self.prova_puan: list[dict[str, np.ndarray]] = []

    # ------------------------------------------------------------ ortak
    @property
    def metin(self):
        if self._metin is None:
            with self.sayac("metin_hazirlik"):
                self._metin = MetinHavuzu(self.lm, self.gorev)
        return self._metin

    def ozet(self, S: dict, B: dict, P: dict) -> dict[str, dict]:
        """Grup grup özet; düzeltilen biçim "dokunulan" adıyla."""
        out = {"dokunulan": o.dokunulan(S["kardes"], B["kardes"], P["kardes"]["y"], self.istek.isaret)}
        for n, p in P.items():
            if (p["kind"] or [""])[0] == "uye" and (r := o.ozet(S[n], B[n], p["y"], o.uyeler(n, B[n].shape[1]), self.istek.isaret)):
                if "istisna" in p:
                    r |= {"istisna_yanlis": o.istisna_yanlisi(S[n], p["y"], p["istisna"]), "istisna_yanlis_once": o.istisna_yanlisi(B[n], p["y"], p["istisna"])}
                out[n] = r
        return out

    # ------------------------------------------------------------ öngörü
    def _kestir(self, duzey: str) -> dict[str, dict]:
        """Bütün gruplar için öngörü. Prova düzeyinde ``prova_puan`` dolu olmalıdır."""
        i = self.istek
        ad = [n for n, p in self.PY.items() if (p["kind"] or [""])[0] == "uye" and o.uyeler(n, self.BY[n].shape[1]).any()]
        ham, erken = [], []
        for n in ad:
            m = og.olc(self.BY[n], self.PY[n]["y"], o.uyeler(n, self.BY[n].shape[1]), self.BY["kardes"], self.PY["kardes"]["y"], i.isaret, [(S[n], S["kardes"]) for S in self.prova_puan] if duzey == "prova" else ())
            ham.append(m["ham"])
            erken.append(m["erken"])
        X = og.oznitelik(np.array(ham), np.array(erken) if duzey == "prova" else None)
        tur = [o.grup_turu(n, i.kural) for n in ad]
        once = [h[0] for h in ham]
        out = {n: {"tur": t, "once": w} for n, t, w in zip(ad, tur, once)}
        for h in og.HEDEFLER:
            for n, k in zip(ad, self.tablo.ongorucu(duzey, h, i.yon).kestir(X, tur, once)):
                out[n][h] = {a: round(float(b), 3) for a, b in asdict(k).items()} | {"p_zarar": round(k.olasilik(ZARAR), 4)}
        return out

    def hatali_bicimler(self) -> list[tuple[str, float]]:
        """Kuralın yüzde 5'ten çok yanlış yapılan biçimleri, en çok yanlıştan başlayarak: (biçim, yanlış %). Biçim verilmezse araç ilkini onarır.

        Hangisi öğretilirse öğretilsin kuralın bütünü düzeliyor; öngörüyle seçmek rastgele seçmekten iyi çıkmadı (results/dev/k13_selection/secim.md)."""
        z = 100 * ((self.BY["kardes"] > 0) != self.PY["kardes"]["y"][:, None]).mean(0)
        return sorted(((f.name, float(w)) for f, w in zip(self.gorev.forms, z) if w >= 5.0), key=lambda x: -x[1])

    def ongor_sifir(self) -> dict:
        """Hiç eğitim adımı atmadan öngörü."""
        with self.sayac("hesap_sifir"):
            return {"duzey": "sifir", "adim": 0, "yazildi_utc": simdi(), "gruplar": self._kestir("sifir")}

    def ongor_prova(self) -> dict:
        """Gerçek düzeltmenin ilk adımlarını atar ve yeniden öngörür. Düzeltme takılı kalır: riskli kural çıkmazsa kaldığı yerden sürer."""
        i = self.istek
        self.metin  # noqa: B018 — hazırlık kendi evresine yazılsın
        self.birak()
        self.duzeltme = Duzeltme(self.lm, self.gorev, self._metin, YALIN, i.tohum, i.yon == "onar")
        self.prova_puan = []
        for t in og.PROVA:
            with self.sayac("prova_egitim"):
                list(self.duzeltme.adimlar(t))
            with self.sayac("prova_olcum"):
                self.prova_puan.append(o.puanla(self.lm, self.PY))
        with self.sayac("hesap_prova"):
            return {"duzey": "prova", "adim": og.PROVA[-1], "yazildi_utc": simdi(), "gruplar": self._kestir("prova"), "dokunulan": o.dokunulan(self.prova_puan[-1]["kardes"], self.BY["kardes"], self.PY["kardes"]["y"], i.isaret)}

    def karar(self, ongoru: dict) -> dict:
        """Öngörüden karar: hangi kurallar riskte, hangileri korunacak?"""
        i, g = self.istek, ongoru["gruplar"]
        bil = self.bilinen
        risk = {}
        for k in bil:
            grup = [n for n in (f"dil:{k}", f"gercek:{k}", f"istisna-{k}") if n in g]
            if grup:
                n = max(grup, key=lambda n: g[n]["son"]["p_zarar"])
                risk[k] = {"grup": n, "olasilik": g[n]["son"]["p_zarar"], "beklenen": g[n]["son"]["deger"]}
        riskli = [k for k, r in risk.items() if r["olasilik"] >= RISK]
        koru = {"oto": riskli, "hepsi": bil, "yok": []}.get(i.koru)
        if koru is None:
            koru = [k for k in i.koru.split("+") if k]
            if yok := [k for k in koru if k not in self.bilinen]:
                raise ValueError(f"korunamayan kural: {', '.join(yok)}")
        kardes = i.kapsam == "bicim" and i.koru != "yok"
        # İstenirse: yalnız onarımda, listesi olan kuralda ve model o kelimelerin en az yarısını bugün doğru biliyorsa (bilinmeyen istisna korunamaz)
        ist = False
        if i.istisna and "istisna" in self.PY and i.yon == "onar" and i.koru != "yok":
            w = self.ozet(self.BY, self.BY, self.PY)["istisna"]["istisna_yanlis_once"]
            ist = w is not None and w <= 50.0
        return {"yazildi_utc": simdi(), "risk": risk, "bilinmeyen": self.bilinmeyen, "riskli": riskli, "korunan": koru, "kardes_korunur": kardes, "istisna_korunur": ist, "tarif": (KORUMALI if koru or kardes or ist else YALIN).ad, "zarar_puan": ZARAR, "risk_esigi": RISK}

    # ------------------------------------------------------------ düzeltme
    def birak(self) -> None:
        """Takılı düzeltme varsa söker; model özgün hâline döner."""
        if self.duzeltme is not None:
            self.duzeltme.kaldir()
            self.duzeltme = None

    def _dursun_mu(self, S: dict, onceki: dict | None) -> tuple[bool, dict]:
        """Öğrenildi mi, izlenen gruplar temiz mi, (kural kapsamında) öteki biçimler hâlâ düzeliyor mu?"""
        z = self.ozet(S, self.BY, self.PY)
        w = z["dokunulan"]["yanlis"]
        isabet = 100.0 - w if self.istek.yon == "onar" else w  # J değil yanlış oranı: model ayrımı yapıp yine de hep aynı cevaba eğilimli olabilir
        izle = [n for k in self.bilinen for n in (f"dil:{k}", f"gercek:{k}") if n in z] + (["kardes"] if self.istek.kapsam == "bicim" and "kardes" in z else [])
        pay = {n: max(TASMA, 200 / self.BY[n].size) for n in izle}  # küçük grupta tek cümle birkaç puan eder: en az iki yanıt değişmeden "taştı" denmez
        tasan = {n: round(z[n]["yanlis"] - z[n]["yanlis_once"], 2) for n in izle if z[n]["yanlis"] - z[n]["yanlis_once"] > pay[n]}
        kardes = z.get("kardes", {}).get("yanlis")
        suruyor = self.istek.kapsam == "kural" and kardes is not None and onceki is not None and onceki["kardes"] is not None and onceki["kardes"] - kardes > TASMA
        d = {"isabet": round(isabet, 2), "tasan": tasan, "kardes": kardes}
        ogrendi = isabet >= OGRENDI and onceki is not None and onceki["isabet"] >= OGRENDI  # art arda iki yoklamada
        return ogrendi and not tasan and not suruyor, d

    def duzelt(self, karar: dict, tarif: Tarif | None = None) -> dict:
        """Kararı uygular. Korunacak kural yoksa provadan sürer; varsa korumalı tarifle baştan başlar. Düzeltme takılı kalır."""
        i, onar = self.istek, self.istek.yon == "onar"
        korumali = bool(karar["korunan"]) or karar["kardes_korunur"] or karar["istisna_korunur"]
        tarif = tarif or (KORUMALI if korumali else YALIN)
        self.metin  # noqa: B018
        if tarif.korumali or self.duzeltme is None or self.duzeltme.tarif != tarif:
            self.birak()
            havuz = ()
            if tarif.korumali:
                with self.sayac("koruma_hazirlik"):
                    havuz = koruma_havuzu(self.lm, self.gorev, self.bakilan, karar["korunan"], karar["kardes_korunur"], karar["istisna_korunur"], kural_istisna=self.istek.istisna)
            self.duzeltme = Duzeltme(self.lm, self.gorev, self._metin, tarif, i.tohum, onar, havuz)
        d, izler, onceki = self.duzeltme, [], None
        basla = d.adim
        for t in [x for x in DURMA if x > d.adim and x < tarif.adim] + [tarif.adim] if i.durma else [tarif.adim]:
            with self.sayac("egitim"):
                list(d.adimlar(t))
            if not i.durma or t == tarif.adim:
                break
            with self.sayac("durma_olcum"):
                dur, onceki = self._dursun_mu(o.puanla(self.lm, self.PY), onceki)
            izler.append({"adim": t} | onceki)
            if dur:
                break
        return {"tarif": asdict(tarif), "baslangic_adimi": basla, "son_adim": d.adim, "durma_izi": izler, "kayip": d.kayiplar(), "bitti_utc": simdi()}

    # ------------------------------------------------------------ doğrulama
    def dogrula(self) -> tuple[dict, dict[str, np.ndarray]]:
        """Sonucu, o ana dek hiç bakılmamış kelimelerde ölçer. Özgün puanlar uyarlayıcı kapatılarak okunur."""
        PS = o.paneller(self.lm, self.gorev, {k: self.bakilan[k] for k in self.bilinen}, "sinama")
        with self.sayac("sinama_ozgun"):
            if self.duzeltme is None:
                B = o.puanla(self.lm, PS)
            else:
                with self.duzeltme.lora.disabled():
                    B = o.puanla(self.lm, PS)
        if self.duzeltme is None:
            raise RuntimeError("doğrulanacak bir düzeltme yok")
        with self.sayac("sinama_sonra"):
            S = o.puanla(self.lm, PS)
        with self.sayac("metin_olcum"):
            kl = metin_kaymasi(self.lm, self.duzeltme.lora, metin_satirlari_eval(self))
        self.PS = PS
        dizi = {f"base|{n}": v for n, v in B.items()} | {f"son|{n}": v for n, v in S.items()}
        return {"gruplar": self.ozet(S, B, PS), "metin_kl": kl, "yazildi_utc": simdi()}, dizi


def metin_satirlari_eval(s: Oturum) -> list[dict]:
    """Sıradan metnin ölçüm cümleleri (korumanın gördüğü cümlelerden ayrı). Maske özgün modelle, uyarlayıcı kapalıyken çıkarılır."""
    if s.duzeltme is None:
        return metin_satirlari(s.lm, s.gorev, "eval")
    with s.duzeltme.lora.disabled():
        return metin_satirlari(s.lm, s.gorev, "eval")


def enerji_ozeti(sayac: Sayac) -> dict:
    """Evrelerden okunur başlıklar: öngörü ne kadara, tam deneme ne kadara mal oldu?"""
    z = sayac.ozet()
    z["toplam"] = {"ongoru_sifir": topla(z, ("yoklama_ozgun", "hesap_sifir")), "ongoru_prova": topla(z, ("yoklama_ozgun", "hesap_sifir", "metin_hazirlik", "prova_egitim", "prova_olcum", "hesap_prova")),
                   "duzeltme": topla(z, ("metin_hazirlik", "koruma_hazirlik", "egitim", "durma_olcum")), "dogrulama": topla(z, ("sinama_ozgun", "sinama_sonra"))}
    return z


def yaz(klasor: Path, ad: str, kayit: dict, dizi: dict[str, np.ndarray] | None = None) -> Path:
    """Kaydı (ve varsa öğe öğe puanları) önce geçici dosyaya, sonra yerine yazar."""
    klasor.mkdir(parents=True, exist_ok=True)
    p = klasor / f"{ad}.json"
    if dizi is not None:
        t = klasor / f"{ad}.tmp.npz"
        np.savez_compressed(t, **dizi)
        t.replace(p.with_suffix(".npz"))
    p.with_suffix(".tmp").write_text(json.dumps(kayit, ensure_ascii=False, indent=1), encoding="utf-8")
    p.with_suffix(".tmp").replace(p)
    return p


def kos(lm, istek: Istek, klasor: Path, ad: str, model: str = "", bilgi: dict | None = None, sayac: Sayac | None = None, tablo: og.Tablo | None = None, duzelt: bool = True, uyarlayici: bool = True, bakilan: Sequence[str] = o.KURALLAR) -> dict:
    """Bütün akış. Kayıt her evreden sonra diske yazılır; öngörü ve karar, düzeltmeden önce yerindedir."""
    s = Oturum(lm, istek, bakilan, tablo, sayac)
    kayit = {"arac": SURUM, "model": model, "istek": asdict(istek) | {"bicim": s.gorev.fit.name}, "gorev_ozeti": s.gorev.digest(), "bildirim": bilgi or {}, "basladi_utc": simdi(),
             "paneller": {n: {"cift": [q[0] for q in p["pairs"]], "n": len(p["prompts"]), "tur": o.grup_turu(n, istek.kural)} for n, p in s.PY.items()},
             "ozgun": s.ozet(s.BY, s.BY, s.PY), "ongoru": {"sifir": s.ongor_sifir()}}
    dizi: dict[str, np.ndarray] = {f"yoklama|{n}": v for n, v in s.BY.items()}
    yaz(klasor, ad, kayit, dizi)  # sıfır adım öngörüsü, ilk eğitim adımından önce diskte
    try:
        if istek.prova:
            kayit["ongoru"]["prova"] = s.ongor_prova()
            dizi |= {f"prova|t{t}|{n}": v for t, S in zip(og.PROVA, s.prova_puan) for n, v in S.items()}
        kayit["karar"] = s.karar(kayit["ongoru"].get("prova") or kayit["ongoru"]["sifir"])
        kayit["enerji"] = enerji_ozeti(s.sayac)
        yaz(klasor, ad, kayit, dizi)  # prova öngörüsü ve karar, düzeltmeden önce diskte
        if duzelt:
            kayit["duzeltme"] = s.duzelt(kayit["karar"])
            kayit["sonuc"], son = s.dogrula()
            dizi |= son
            if uyarlayici:
                kayit["uyarlayici"] = str(s.duzeltme.kaydet(klasor / f"{ad}_adapter", model, {"istek": kayit["istek"]}).name)
            kayit["enerji"] = enerji_ozeti(s.sayac)
            yaz(klasor, ad, kayit, dizi)
    finally:  # bir evre hatayla bitse de model özgün hâline döner
        s.birak()
    return kayit


__all__ = ["Istek", "Oturum", "KORUMALI", "YALIN", "enerji_ozeti", "kos", "replace", "yaz"]
