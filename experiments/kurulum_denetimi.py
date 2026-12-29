"""Kurulum denetimi: bu bilgisayar (ya da Colab) projeyi çalıştırmaya hazır mı?

Ne yapar
 1. Kitaplık sürümlerini ve kullanılacak aygıtı (GPU / Apple GPU / işlemci) yazar.
 2. Küçük Türkçe modeli yükler (ilk çalıştırmada yaklaşık 0,5 GB indirir).
 3. Sekiz gerçek kelimede modelin çoğul ekini doğru seçip seçmediğine bakar; doğru cevabı
    projenin kendi kural kodu (nester.phonology) verir.
 4. GPU varsa anlık gücü ve enerji sayacını okumayı dener.

Sonuç dosyası yazmaz; yalnız ekrana rapor verir.
Kullanım: python experiments/kurulum_denetimi.py [MODEL]
"""
from __future__ import annotations

import platform
import sys
import time

import torch
import transformers
from transformers import AutoModelForCausalLM, AutoTokenizer

from nester import phonology as ph

MODEL = sys.argv[1] if len(sys.argv) > 1 else "ytu-ce-cosmos/turkish-gpt2"
WORDS = ["kitap", "okul", "çocuk", "yol", "ev", "göz", "şehir", "gül"]


def pick_device() -> str:
    """Kullanılacak aygıt: ekran kartı, Mac grafik işlemcisi ya da işlemci."""
    if torch.cuda.is_available():
        return "cuda"
    if torch.backends.mps.is_available():
        return "mps"
    return "cpu"


def main() -> int:
    dev = pick_device()
    print(f"python {platform.python_version()} | torch {torch.__version__} | transformers {transformers.__version__}")
    print(f"aygıt: {dev}" + (f" ({torch.cuda.get_device_name(0)})" if dev == "cuda" else ""))

    t0 = time.time()
    tok = AutoTokenizer.from_pretrained(MODEL)
    model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=torch.float32).to(dev).eval()
    n_par = sum(p.numel() for p in model.parameters())
    print(f"model: {MODEL} | {n_par / 1e6:.0f} milyon parametre | yükleme {time.time() - t0:.1f} sn")

    cands = ph.candidates("plural")  # ["lar", "ler"]
    ids = [tok.convert_tokens_to_ids(c) for c in cands]
    if any(i is None or i == tok.unk_token_id for i in ids):
        print("UYARI: çoğul eki adayları bu modelde tek belirteç değil; denetim atlandı.")
        return 0
    right = 0
    with torch.no_grad():
        for w in WORDS:
            enc = tok("Bütün " + w, return_tensors="pt").to(dev)
            logits = model(**enc).logits[0, -1].float().cpu()
            choice = cands[int(torch.tensor([logits[i] for i in ids]).argmax())]
            expected = ph.resolve("lAr", w)
            right += choice == expected
            print(f"  {w:8s} beklenen -{expected}  model -{choice}  {'✓' if choice == expected else '✗'}")
    print(f"doğru ek: {right}/{len(WORDS)}")

    if dev == "cuda":
        try:
            import pynvml

            pynvml.nvmlInit()
            h = pynvml.nvmlDeviceGetHandleByIndex(0)
            print(f"anlık güç: {pynvml.nvmlDeviceGetPowerUsage(h) / 1000:.1f} W")
            try:
                print(f"enerji sayacı: {pynvml.nvmlDeviceGetTotalEnergyConsumption(h) / 1000:.0f} J (sayaç var)")
            except pynvml.NVMLError as e:
                print(f"enerji sayacı yok ({e}); güç örneklemesi kullanılacak")
        except Exception as e:  # noqa: BLE001
            print(f"güç okunamadı: {e}")
    else:
        print("enerji ölçümü: bu aygıtta yapılmaz; joule Colab GPU'sunda ölçülür.")

    ok = right >= len(WORDS) - 1
    print("SONUÇ:", "kurulum hazır" if ok else "model beklenenden farklı davrandı; kurulumu ve model sürümünü denetle")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
