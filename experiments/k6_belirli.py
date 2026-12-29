"""Tekrarlanabilirlik denemesi: sınama takımı koşucusunu "belirli" (deterministik) kipte çalıştırır.

Soru: aynı kod, aynı tohum ve aynı donanımda eğitimli bir iş iki kez koşulunca sayılar birebir aynı çıkıyor mu?
Grafik işlemcide bazı işlemler olağan kipte sıra garantisi vermez; bu betik PyTorch'un belirli kipini açar ve koşucuyu
hiç değiştirmeden çağırır (``nester/`` altındaki kod ve kod özeti aynı kalır).

Kullanım (koşucunun bütün argümanları aynen geçer):
  CUBLAS_WORKSPACE_CONFIG=:4096:8 python experiments/k6_belirli.py [--kati] --models M --tasks T --editors lora --seeds 0 --out KLASÖR
Karşılaştırma: python analysis/esdeger.py <hücre a> <hücre b> <çıktı.json>
"""
from __future__ import annotations

import runpy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def enable(strict: bool = False) -> None:
    """Belirli kip. ``strict`` değilse belirli sürümü olmayan işlemde yalnız uyarı verilir; birleşik dikkat çekirdekleri o zaman
    belirli olmayan yollarını kullanmayı sürdürür (PyTorch 2.14 belgesi, "CUDA Scaled Dot Product Attention"; 25.12.2026'da ölçüldü).
    ``strict`` ise belirli sürümü olmayan işlem hata verir ve dikkat çekirdeklerinin geri yayılımı belirli sürüme geçer."""
    import torch

    torch.use_deterministic_algorithms(True, warn_only=not strict)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False


def main(argv: list[str] | None = None) -> None:
    args = list(sys.argv[1:] if argv is None else argv)
    strict = "--kati" in args  # katı kip: belirli olmayan işlem kalırsa koşu hata verir
    enable(strict)
    sys.argv = ["nester.bench.run", *(a for a in args if a != "--kati")]
    runpy.run_module("nester.bench.run", run_name="__main__")


if __name__ == "__main__":
    main()
