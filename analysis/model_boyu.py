"""Modellerin yayımlanan parametre sayısı: tablolarda ve görsellerde gösterilen boy.

Sınama takımının oturum kaydındaki ``n_params``, bellekteki bütün ağırlıkları sayar. 16 bitlik oturumlarda çıkış katmanı 32 bite kopyalandığı için
(``nester/model.py``), giriş ve çıkış matrisi ortak olan modellerde bu matris iki kez sayılmış olur (ör. gpt2: 124 yerine 163 milyon). Gösterimde
kayıttaki sayı yerine buradaki tablo kullanılır; kayıtlar değiştirilmez. Tablo, ``modeller/`` altındaki ağırlık dosyalarından sayılarak doğrulandı.
"""
from __future__ import annotations

PUBLISHED = {
    "gpt2": 124_439_808, "turkish-gpt2": 124_439_808, "gpt2-finnish": 124_439_808, "gpt2-small-spanish": 124_439_808, "text-generation-news-gpt2-small-hungarian": 111_186_432,
    "gpt2-medium": 354_823_168, "turkish-gpt2-medium": 354_823_168, "PULI-GPT-2": 354_609_152, "gpt2-large": 774_030_080, "turkish-gpt2-large": 774_030_080,
    "SmolLM2-360M": 361_821_120, "SmolLM2-1.7B": 1_711_376_384, "Qwen3-0.6B-Base": 596_049_920, "Qwen3-1.7B-Base": 1_720_574_976,
    "mGPT": 1_417_596_928, "OLMo-2-0425-1B": 1_484_916_736, "Phi-4-mini-instruct": 3_836_021_760,
}


def published(model: str, recorded: float | None = None) -> int:
    """``model``: kuruluş adı olmadan. Tabloda olmayan modelde kayıttaki sayı (``recorded``) döner."""
    return PUBLISHED.get(model, int(recorded or 0))
