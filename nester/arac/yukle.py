"""Model yükleme: duyarlık seçimi ve çıkış katmanı ayarı.

Ekran kartında gövde 16 bitte çalışır (kart destekliyorsa bfloat16, yoksa float16); karar veren çıkış katmanı ve uyarlayıcılar her zaman 32 bittedir.
16 bit daha az enerji ister ve bu projede sonucu değiştirmedi (docs/arastirma_notlari/K7_doz_yanit.md, 7g). Kimi model 16 bitte taşar (puanlarda sayı olmayan
değer çıkar); bu durumda model kendiliğinden 32 bite alınır. Mac'te ve işlemcide 32 bit kullanılır.

Sarmalayıcı (``nester/model.py``) çıkış katmanını doğrudan çağırır; kimi mimarinin o katmandan önce ya da sonra yaptığı işlem burada katmana katılır:
  * Granite çıkış puanlarını sabit bir sayıya böler (``logits_scaling``): bölme ağırlığa işlenir.
  * Gemma puanları yumuşak bir tavana bastırır (``final_logit_softcapping``): çıkış katmanı bu işlemi de yapan bir katmanla değiştirilir.
Görüntü ya da ses de okuyan modellerin (Gemma 4, Ministral 3, Qwen3.5) yalnız metin kısmı kullanılır; öteki kısımlar karta hiç alınmaz.
"""
from __future__ import annotations

import gc

import torch

from ..model import LM, deterministic_from_env, pick_device

DENEME = ("The books that I bought", "Creo que su libro", "Bana göre kelime")  # taşma denetimi: bu cümlelerin son belirtecinde bütün puanlar sonlu olmalı


def _onalti() -> list[str]:
    """Karttaki 16 bit türleri, deneme sırasıyla. Eski kartlarda (ör. T4) float16 hızlıdır; taşan modelde bfloat16 yazılımla çalıştırılır."""
    try:
        dogrudan = torch.cuda.is_bf16_supported(including_emulation=False)
    except TypeError:  # eski PyTorch: bu seçenek yok
        dogrudan = torch.cuda.is_bf16_supported()
    return ["b16"] if dogrudan else ["f16", "b16"]


UST = {"16": "b16", "b16": "32"}  # model bir duyarlıkta taşarsa denenecek bir sonraki
TURLER = {"32": torch.float32, "f16": torch.float16, "b16": torch.bfloat16}


class _TavanliKafa(torch.nn.Linear):
    """Puanları yumuşak bir tavana bastıran çıkış katmanı: c · tanh(puan / c)."""

    def __init__(self, agirlik: torch.Tensor, tavan: float) -> None:
        super().__init__(agirlik.shape[1], agirlik.shape[0], bias=False, device="meta")
        self.weight = torch.nn.Parameter(agirlik.detach().float().clone(), requires_grad=False)
        self.tavan = tavan

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.tavan * torch.tanh(super().forward(x) / self.tavan)


class _MetinModeli(torch.nn.Module):
    """Çok kipli bir modelin metin kısmı, sarmalayıcının beklediği düzende: ``model`` (katmanlar), ``lm_head``, ``config``."""

    def __init__(self, tam: torch.nn.Module) -> None:
        super().__init__()
        self.model, self.lm_head, self.config = tam.model.language_model, tam.lm_head, tam.config.get_text_config()


def _ac(ad: str, tur: torch.dtype) -> torch.nn.Module:
    """Modeli açar; yalnız metinle açılamayan çok kipli modeller kendi sınıflarıyla açılır."""
    from transformers import AutoModelForCausalLM

    try:
        return AutoModelForCausalLM.from_pretrained(ad, dtype=tur)
    except ValueError as e:
        if "Unrecognized configuration class" not in str(e):
            raise
        from transformers import AutoModelForImageTextToText

        return AutoModelForImageTextToText.from_pretrained(ad, dtype=tur)


def _hazirla(tam: torch.nn.Module, aygit: str) -> tuple[torch.nn.Module, str]:
    """Metin kısmını karta alır, çıkış katmanını tamamlar. Dönen: (sarmalanacak model, katmanların tam modeldeki yolu).

    Modelin kendi çıkış katmanı ``tam.ozgun_kafa`` olarak saklanır: düzeltilmiş model diske onunla yazılır (nester/arac/__main__.py)."""
    cok_kipli = hasattr(getattr(tam, "model", None), "language_model")
    m = _MetinModeli(tam) if cok_kipli else tam
    m = m.to(aygit)
    object.__setattr__(tam, "ozgun_kafa", tam.lm_head)
    bol, tavan = (float(getattr(m.config, a, None) or 0.0) for a in ("logits_scaling", "final_logit_softcapping"))
    if tavan:
        m.lm_head = _TavanliKafa(m.lm_head.weight, tavan)
    elif bol not in (0.0, 1.0):
        w = m.lm_head.weight.detach().float() / bol
        m.lm_head = torch.nn.Linear(w.shape[1], w.shape[0], bias=False, device="meta")
        m.lm_head.weight = torch.nn.Parameter(w, requires_grad=False)
    return m, "model.language_model.layers" if cok_kipli else "transformer.h" if hasattr(m, "transformer") else "model.layers"


def _sonlu(lm: LM) -> bool:
    with torch.no_grad():
        return all(bool(torch.isfinite(lm.logits(lm.hidden([lm.encode(c)])[0])).all()) for c in DENEME)


def bellegi_bosalt() -> None:
    """Bırakılmış modelin belleğini geri verir (yeni model açılmadan önce)."""
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()


def toplu_boy() -> int:
    """Bir ileri geçişte kaç belirteç: kartın belleğine göre (büyük kartta büyük yığın daha az zaman ve enerji ister)."""
    if not torch.cuda.is_available():
        return 6000
    return 16000 if torch.cuda.get_device_properties(0).total_memory > 30e9 else 5000


def yukle(ad: str, duyarlik: str = "oto", aygit: str | None = None, toplu: int | None = None) -> LM:
    """``duyarlik``: "32", "16", "b16" (bfloat16) ya da "oto" (ekran kartında 16, değilse 32). ``toplu``: bir ileri geçişteki en çok belirteç (olağan: ``toplu_boy``)."""
    from transformers import AutoTokenizer

    if duyarlik not in ("oto", "32", "16", "b16"):
        raise ValueError("duyarlik: oto, 32, 16 ya da b16")
    deterministic_from_env()
    aygit = aygit or pick_device()
    kart = aygit.startswith("cuda")
    sira = [duyarlik] if duyarlik in ("32", "b16") else ["32"] if duyarlik == "oto" and not kart else (_onalti() if kart else ["b16"]) + ([] if duyarlik == "16" else ["32"])
    tok = AutoTokenizer.from_pretrained(ad)
    if tok.pad_token_id is None and tok.eos_token_id is None:  # dolgu belirteci dikkat maskesiyle zaten kapalıdır; hangisi olduğu sonucu etkilemez
        tok.pad_token = tok.convert_ids_to_tokens(0)
    for bit in sira:
        tam = _ac(ad, TURLER[bit])
        m, yol = _hazirla(tam, aygit)
        n = sum(p.numel() for p in m.parameters())  # sarmalayıcı çıkış katmanını ayırınca bağlı ağırlık iki kez sayılırdı
        lm = LM(m, tok, aygit, max_batch_tokens=toplu or toplu_boy())
        if bit == sira[-1] or _sonlu(lm):
            break
        print(f"{ad}: {bit} türünde taştı, sıradaki deneniyor", flush=True)
        del lm, m, tam
        bellegi_bosalt()
    lm.n_parametre, lm.duyarlik, lm.katman_yolu, lm.tam_model = n, "16" if bit == "f16" else bit, yol, tam
    return lm
