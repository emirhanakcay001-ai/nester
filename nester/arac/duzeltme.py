"""Düzeltme döngüsü: tek bir biçimi öğreten LoRA, sıradan metin koruması ve istenirse hedefli koruma.

Yalın tarif (``YALIN``) kilitli deneydeki düzeltmenin (nester/bench/editors.py::_lora) aynısıdır: aynı tohumda aynı örnekleri aynı sırayla görür ve aynı
ağırlıklara varır (tests/test_arac_duzeltme.py bunu bit bit sınar). Deneyin kayıtlarından öğrenen öngörücü bu yüzden bu tarifte geçerlidir.

Hedefli koruma üç soruya cevap verir:
  neyi korur?   öngörünün riskli bulduğu kuralları (ya da istenen kuralları), istenirse aynı kuralın öteki biçimlerini ve istisna kelimeleri
  neyle korur?  o kuralların AYRI kelimelerinde özgün modelin tercihiyle: ikili KL (karar sınırına yakın cümleleri tutar) ve/veya doz cezası
                (grubun kendi ayrımına oranla ne kadar oynadığının karesi; kayma daha kararı değiştirmeden tepki verir). ``koru_tek``: yalnız
                yanlışa doğru kayma tam cezalandırılır; doğruya doğru kaymanın cezası ``koru_iyi`` kadardır (kural gereğinden çok güçlenip kendi
                istisnalarını ezmesin diye sıfır yapılmayabilir). ``koru_pay``: bu kadar kayma serbesttir
  kaça?         adım başına ``koru_yigin`` kısa cümle. Bir cümlede kuralın bütün biçimleri tek geçişte okunur; özgün tercihler bir kez hesaplanıp saklanır
"""
from __future__ import annotations

import json
import math
import random
from collections.abc import Iterator, Sequence
from contextlib import nullcontext
from dataclasses import asdict, dataclass, replace
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

from ..baselines import LoRA, continuation_loss
from ..bench.editors import text_loss
from ..bench.measure import Session
from ..bench.tasks import Task
from ..bench.tokens import rule_classes
from .olcum import Tasma


@dataclass(frozen=True)
class Tarif:
    """Bir düzeltmenin bütün ayarları. Olağan değerler kilitli deneyin tarifidir."""

    ad: str = "yalin"
    adim: int = 160  # eğitim adımı
    oran: float = 1e-3  # öğrenme oranı (Adam)
    isinma: int = 0  # ilk bu kadar adımda oran sıfırdan doğrusal artar
    sonme: bool = False  # oran, ısınmadan sonra kosinüsle sıfıra iner
    rutbe: int = 4
    yer: str = "mlp_out"
    yigin: int = 16  # adım başına düzeltme örneği
    metin: float = 1.0  # sıradan metin korumasının ağırlığı
    metin_cumle: int = 4  # adım başına sıradan cümle
    koru_kl: float = 0.0  # hedefli koruma: ikili KL ağırlığı
    koru_doz: float = 0.0  # hedefli koruma: doz cezası ağırlığı
    koru_yigin: int = 16  # adım başına koruma cümlesi
    koru_tek: bool = False  # doz cezası yalnız yanlış yöne kaymaya uygulanır
    koru_iyi: float = 0.0  # ``koru_tek`` açıkken doğru yöne kaymanın cezasının payı (0: serbest, 1: iki yönlü ceza)
    koru_pay: float = 0.0  # cezasız kayma payı (yarım ayrım biriminde)
    koru_zor: bool = False  # koruma cümlelerinin yarısı o ana dek en çok kayan kurallardan seçilir

    @property
    def korumali(self) -> bool:
        return self.koru_kl > 0 or self.koru_doz > 0

    def oran_kati(self, adim: int) -> float:
        """Öğrenme oranının bu adımdaki katı (ısınma ve sönme)."""
        k = min(1.0, adim / self.isinma) if self.isinma else 1.0
        if self.sonme and adim > self.isinma:
            k *= 0.5 * (1 + math.cos(math.pi * (adim - 1 - self.isinma) / max(1, self.adim - self.isinma)))
        return k


YALIN = Tarif()


def tarif_oku(metin: str) -> Tarif:
    """``ad:anahtar=değer,…`` biçimindeki kısa yazım (ör. ``koru:koru_kl=1,koru_doz=5,isinma=10``)."""
    ad, _, kalan = metin.partition(":")
    alan = {}
    for p in (x for x in kalan.split(",") if x):
        k, _, v = p.partition("=")
        if k not in Tarif.__dataclass_fields__ or k == "ad":
            raise ValueError(f"bilinmeyen tarif alanı: {k}")
        tur = type(getattr(YALIN, k))
        alan[k] = v in ("1", "evet", "true") if tur is bool else tur(v)
    return replace(YALIN, ad=ad, **alan)


class _Hafif:
    """``Session._mask`` için gereken en az durum (kilitli maske kodu aynen kullanılsın diye)."""

    def __init__(self, lm, gorev: Task):
        self.lm = lm
        # Kuralın belirteçleri bütün sözlük taranarak bulunur; kimi kelime bölücüde bu iki dakika sürer. Sonuç modele ve kurala bağlıdır, bir kez hesaplanır.
        bellek = lm.__dict__.setdefault("_kural_belirtecleri", {})
        k = (gorev.key, tuple((f.one, f.zero) for f in gorev.forms))
        if k not in bellek:
            bellek[k] = rule_classes(lm, gorev)
        self.ids_one, self.ids_zero = bellek[k]


def metin_satirlari(lm, gorev: Task, hangi: str = "fit") -> list[dict]:
    """Sıradan cümleler ve kuralın GEÇMEDİĞİ konumların maskesi (kilitli deneyle aynı hesap)."""
    return Session._mask(_Hafif(lm, gorev), {"fit": gorev.text_fit, "eval": gorev.text_eval, "other": gorev.text_other}[hangi])


class MetinHavuzu(Sequence):
    """Koruma metninin cümleleri; bir cümlenin maskesi ancak ilk seçildiğinde çıkarılır. 20 adımlık prova 200 cümlenin yalnız bir bölümünü kullanır.

    Maske her zaman özgün modelle çıkarılır (takılı uyarlayıcı o sırada kapatılır); sonuç, baştan toplu çıkarılan maskeyle birebir aynıdır.
    """

    def __init__(self, lm, gorev: Task):
        self._h, self._metin = _Hafif(lm, gorev), gorev.text_fit
        self._satir: list[dict | None] = [None] * len(self._metin)
        self.kapat = nullcontext

    def __len__(self) -> int:
        return len(self._metin)

    def __getitem__(self, i: int) -> dict:
        if self._satir[i] is None:
            with self.kapat():
                self._satir[i] = Session._mask(self._h, [self._metin[i]])[0]
        return self._satir[i]


@dataclass
class KoruKurali:
    """Korunan bir kural: cümleler (belirteçlenmiş), biçimlerin belirteçleri, özgün puanlar ve her biçimin özgün sınıf ayrımı."""

    ad: str
    dizi: list[list[int]]
    bir: torch.Tensor
    sifir: torch.Tensor
    ozgun: torch.Tensor  # cümle × biçim
    olcek: torch.Tensor  # biçim
    isaret: torch.Tensor  # cümle: doğru cevap sınıf 1 ise +1, sınıf 0 ise −1


def koru_kurali(lm, ad: str, istemler: Sequence[str], y: np.ndarray, bicimler, olcek_taban: float = 1.0) -> KoruKurali:
    """Özgün model bu cümlelerde ne diyor? Yanıtlar bir kez hesaplanır ve düzeltme boyunca hedef olarak durur."""
    c = [(lm.encode_continuation(f.one), lm.encode_continuation(f.zero)) for f in bicimler]
    if any(len(a) != 1 or len(b) != 1 for a, b in c):
        raise ValueError(f"{ad}: koruma yalnız tek parçalı biçimlerle çalışır")
    S = lm.score_pairs(list(istemler), [(f.one, f.zero) for f in bicimler])
    y = np.asarray(y, bool)
    ayrim = np.abs(S[y].mean(0) - S[~y].mean(0)) if y.any() and not y.all() else np.full(S.shape[1], np.abs(S).mean())
    t = lambda x: torch.tensor(x, device=lm.device)
    return KoruKurali(ad, [lm.encode(p) for p in istemler], t([a[0] for a, _ in c]), t([b[0] for _, b in c]), t(S.astype(np.float32)), t(np.maximum(ayrim, olcek_taban).astype(np.float32)), t(np.where(y, 1.0, -1.0).astype(np.float32)))


def koruma_havuzu(lm, gorev: Task, bakilan: dict[str, Task], kurallar: Sequence[str], kardes: bool = False, istisna: bool = False, kural_istisna: bool = True, k: int = 64) -> list[KoruKurali]:
    """Korunacakların havuzu. Cümleler koruma parçasından gelir: ne yoklamada ne sınamada ölçülen kelimeler.

    ``kurallar``: başka kurallar (``kural_istisna``: varsa kendi istisna kelimeleriyle birlikte). ``kardes``: düzeltilen kuralın öteki biçimleri de korunur (yalnız tek
    biçim değişsin isteniyorsa). ``istisna``: DÜZELTİLEN kurala uymayan gerçek kelimeler korunur (saat-ler, el problema): kural güçlenirken onlara da
    uygulanmasın. İstisna listelerinin yalnız yoklama yarısı kullanılır; sınama yarısını düzeltme hiç görmez.
    """
    from .olcum import _istisna

    out = []
    for ad in kurallar:
        t = bakilan[ad]
        n = min(k, len(t.guard.items))
        out.append(koru_kurali(lm, ad, t.guard.prompts(t.fit)[:n], t.guard.y[:n], t.forms))
    if kardes and gorev.siblings:
        n = min(k, len(gorev.guard.items))
        out.append(koru_kurali(lm, gorev.key, gorev.guard.prompts(gorev.fit)[:n], gorev.guard.y[:n], gorev.siblings))
    for ad, t, bicimler in [(a, bakilan[a], bakilan[a].forms) for a in kurallar if kural_istisna] + ([(gorev.key, gorev, gorev.forms)] if istisna else []):
        p = _istisna(t, "yoklama")
        if p is not None:
            m = np.asarray(p["istisna"], bool)
            out.append(koru_kurali(lm, f"istisna-{ad}", [q for q, v in zip(p["prompts"], m) if v], p["y"][m], bicimler))
    return out


class Duzeltme:
    """Takılı bir LoRA düzeltmesi. ``for adim in d.adimlar(): ...`` her adımdan sonra durur; çağıran ölçebilir, erken kesebilir ya da sürdürebilir.

    ``with`` ile kullanılır: çıkışta uyarlayıcı sökülür ve model özgün hâline döner (``birlestir`` çağrılmadıysa).
    """

    def __init__(self, lm, gorev: Task, metin: Sequence[dict], tarif: Tarif = YALIN, tohum: int = 0, onar: bool = False, havuz: Sequence[KoruKurali] = ()):
        if tarif.korumali and not havuz:
            raise ValueError("korumalı tarif için korunacak en az bir kural gerekir")
        self.lm, self.tarif, self.metin, self.havuz, self.adim = lm, tarif, metin, list(havuz), 0
        self.istem = gorev.cal.prompts(gorev.fit)
        self.devam = [gorev.fit.one if bool(c) == onar else gorev.fit.zero for c in gorev.cal.y]
        r = {x: random.Random(f"{tohum}|{x}") for x in ("batch", "text", "koruma")}
        self._ornek, self._cumle, self._koru = r["batch"], r["text"], r["koruma"]
        self._sira: list[int] = []
        torch.manual_seed(tohum)
        self.lora = LoRA(lm, rank=tarif.rutbe, where=tarif.yer, seed=tohum)
        if isinstance(metin, MetinHavuzu):
            metin.kapat = self.lora.disabled
        self._eniyi = torch.optim.Adam(self.lora.params, lr=tarif.oran)
        self._kayma = np.zeros(len(self.havuz))
        if self.havuz:
            self._koruma_tablosu()
        self.kayip: dict[str, float] = {}

    def __enter__(self) -> "Duzeltme":
        return self

    def __exit__(self, *exc) -> None:
        self.kaldir()

    def kaldir(self) -> None:
        self.lora.remove()

    # ------------------------------------------------------------ tek adım
    def _koru_sec(self) -> list[int]:
        """Bu adımda hangi kuraldan kaç cümle? Yarısı eşit paylaşılır; ``koru_zor`` ise öteki yarısı en çok kayan kurallara gider."""
        n, m = self.tarif.koru_yigin, len(self.havuz)
        esit = n if not self.tarif.koru_zor or self._kayma.sum() <= 0 else n - n // 2
        bas = self._koru.randrange(m)
        sec = [(bas + i) % m for i in range(esit)]
        if esit < n:
            sec += self._koru.choices(range(m), weights=self._kayma.tolist(), k=n - esit)
        return sec

    def _koruma_tablosu(self) -> None:
        """Havuzdaki kuralların biçim tablolarını aynı genişliğe getirir: bir adımdaki bütün cümleler tek işlemde hesaplansın."""
        f = max(len(q.bir) for q in self.havuz)
        doldur = lambda x, d: torch.cat([x, x.new_full((*x.shape[:-1], f - x.shape[-1]), d)], -1)  # noqa: E731
        self._bir, self._sifir = (torch.stack([doldur(getattr(q, a), 0) for q in self.havuz]) for a in ("bir", "sifir"))
        self._yarim = torch.stack([doldur(q.olcek, 1.0) for q in self.havuz]) / 2
        self._var = torch.stack([doldur(torch.ones_like(q.olcek), 0.0) for q in self.havuz])
        self._ozgun = [doldur(q.ozgun, 0.0) for q in self.havuz]

    def _koruma_kaybi(self) -> torch.Tensor:
        t, lm = self.tarif, self.lm
        kural = self._koru_sec()
        cumle = [self._koru.randrange(len(self.havuz[k].dizi)) for k in kural]
        dizi = [self.havuz[k].dizi[i] for k, i in zip(kural, cumle)]
        h = lm.hidden(dizi)
        satir, k_ = torch.arange(len(dizi), device=lm.device), torch.tensor(kural, device=lm.device)
        lg = lm.logits(h[satir, torch.tensor([len(x) - 1 for x in dizi], device=lm.device)])
        m = lg.gather(1, self._bir[k_]) - lg.gather(1, self._sifir[k_])  # cümle × biçim
        m0 = torch.stack([self._ozgun[k][i] for k, i in zip(kural, cumle)])
        var = self._var[k_]
        ort = lambda x: (x * var).sum(1) / var.sum(1)  # noqa: E731 — her cümlede, o kuralın kendi biçimlerinin ortalaması
        d = (m - m0) / self._yarim[k_]
        if t.koru_tek:
            g = -d * torch.stack([self.havuz[k].isaret[i] for k, i in zip(kural, cumle)])[:, None]  # artı: yanlışa doğru, eksi: doğruya doğru kayma
            ceza = ort(torch.relu(g - t.koru_pay).square() + t.koru_iyi * torch.relu(-g - t.koru_pay).square())
        else:
            ceza = ort(torch.relu(d.abs() - t.koru_pay).square())
        kayip = t.koru_doz * ceza.mean()
        if t.koru_kl:
            p = torch.sigmoid(m0)
            kayip = kayip + t.koru_kl * ort(F.binary_cross_entropy_with_logits(m, p, reduction="none") - torch.special.entr(p) - torch.special.entr(1 - p)).mean()
        if t.koru_zor:
            c = ceza.detach().tolist()
            for k in dict.fromkeys(kural):
                v = [x for x, j in zip(c, kural) if j == k]
                self._kayma[k] = 0.7 * self._kayma[k] + 0.3 * sum(v) / len(v)
        return kayip

    def ilerle(self) -> int:
        """Bir eğitim adımı atar; kaçıncı adım olduğunu döndürür."""
        t, lm = self.tarif, self.lm
        self.adim += 1
        if len(self._sira) < t.yigin:
            self._sira = self._ornek.sample(range(len(self.istem)), len(self.istem))
        sec, self._sira = self._sira[: t.yigin], self._sira[t.yigin :]
        asil = continuation_loss(lm, [self.istem[i] for i in sec], [self.devam[i] for i in sec])
        metin = text_loss(lm, self.lora, self._cumle.sample(self.metin, t.metin_cumle))
        kayip = asil + t.metin * metin
        koru = None
        if t.korumali:
            koru = self._koruma_kaybi()
            kayip = kayip + koru
        if not torch.isfinite(kayip.detach()):  # taşma sessizce sürmesin: sayı olmayan bir ağırlık, sonraki her ölçümü bozar
            raise Tasma(f"{self.adim}. eğitim adımında kayıp sayı olmaktan çıktı; model bu duyarlıkta taşıyor")
        for g in self._eniyi.param_groups:
            g["lr"] = t.oran * t.oran_kati(self.adim)
        self._eniyi.zero_grad(set_to_none=True)
        kayip.backward()
        torch.nn.utils.clip_grad_norm_(self.lora.params, 1.0)
        self._eniyi.step()
        self._son = (asil, metin, koru)
        return self.adim

    def adimlar(self, son: int | None = None) -> Iterator[int]:
        """``son`` adımına (olağan: tarifin sonu) kadar ilerler; her adımda durup adım numarasını verir. Yarıda kesilip sonra sürdürülebilir."""
        while self.adim < (self.tarif.adim if son is None else min(son, self.tarif.adim)):
            yield self.ilerle()

    def kayiplar(self) -> dict[str, float]:
        """Son adımın kayıpları."""
        a, m, k = self._son
        return {"duzeltme": float(a.detach()), "metin": float(m.detach())} | ({} if k is None else {"koruma": float(k.detach())})

    # ------------------------------------------------------------ çıktı
    @torch.no_grad()
    def kaydet(self, klasor: str | Path, model_adi: str = "", ek: dict | None = None) -> Path:
        """Uyarlayıcıyı PEFT'in okuduğu biçimde yazar (``adapter_model.safetensors`` + ``adapter_config.json``): araç olmadan da kullanılabilir."""
        from safetensors.torch import save_file

        yol = Path(klasor)
        yol.mkdir(parents=True, exist_ok=True)
        govde = getattr(self.lm, "katman_yolu", "transformer.h" if self.lm.gpt2 else "model.layers")  # çok kipli modelde metin katmanlarının tam yolu
        w = {}
        for ad, _, A, B, _ in self.lora.pairs:
            w[f"base_model.model.{govde}.{ad}.lora_A.weight"] = A.detach().T.contiguous().cpu()
            w[f"base_model.model.{govde}.{ad}.lora_B.weight"] = B.detach().T.contiguous().cpu()
        save_file(w, yol / "adapter_model.safetensors")
        hedef = sorted({"mlp." + ad.split(".")[-1] if ad.split(".")[1] == "mlp" else ad.split(".", 1)[1] for ad, *_ in self.lora.pairs})
        ayar = {"peft_type": "LORA", "task_type": "CAUSAL_LM", "base_model_name_or_path": model_adi, "r": self.tarif.rutbe, "lora_alpha": self.lora.scale * self.tarif.rutbe,
                "lora_dropout": 0.0, "bias": "none", "fan_in_fan_out": bool(self.lm.gpt2), "target_modules": hedef, "inference_mode": True}
        (yol / "adapter_config.json").write_text(json.dumps(ayar, ensure_ascii=False, indent=1), encoding="utf-8")
        (yol / "nester.json").write_text(json.dumps({"tarif": asdict(self.tarif), "adim": self.adim} | (ek or {}), ensure_ascii=False, indent=1), encoding="utf-8")
        return yol

    def birlestir(self):
        """Düzeltmeyi modelin ağırlıklarına yazar; geri alma işlevini döndürür."""
        return self.lora.merge()


@torch.no_grad()
def metin_kaymasi(lm, lora: LoRA, satirlar: list[dict], yigin: int = 8) -> dict[str, float | None]:
    """Sıradan metinde özgün modele KL (nat): kuralın geçmediği konumlarda ("free") ve geçtiği konumlarda ("rule")."""
    t = {True: [0.0, 0], False: [0.0, 0]}
    sirali = sorted(satirlar, key=lambda r: len(r["ids"]))
    for b in range(0, len(sirali), yigin):
        g = sirali[b : b + yigin]
        dizi = [r["ids"] for r in g]
        with lora.disabled():
            h0 = lm.hidden(dizi)
        h1 = lm.hidden(dizi)
        for i, r in enumerate(g):
            n = len(r["ids"])
            q, p = F.log_softmax(lm.logits(h0[i, :n]), -1), F.log_softmax(lm.logits(h1[i, :n]), -1)
            kl = (q.exp() * (q - p)).sum(-1).clamp_min(0)
            for f in (True, False):
                m = r["free"].to(lm.device) == f
                t[f][0] += float(kl[m].sum())
                t[f][1] += int(m.sum())
    return {"free": t[True][0] / max(t[True][1], 1), "rule": t[False][0] / t[False][1] if t[False][1] else None}
