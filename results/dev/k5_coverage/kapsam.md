# Kapsam: hangi model hangi kuralı biliyor?

Betik: `analysis/kapsam.py`. Gözelerde kuralın özgün modeldeki durumu ve dokunulacak biçimin J değeri yazılıdır; kalın yazı, sınama takımındaki koşunun durumudur.

| Model | İngilizce | Türkçe | Macarca | Fince | İspanyolca | Ürün yorumu |
|---|---|---|---|---|---|---|
| gpt2 | **tam** (J +0,99) | bilmiyor (J +0,18) | tek biçim (J +0,58) | kurulamaz | kurulamaz | **tam** (J +0,55) |
| gpt2-large | **tam** (J +1,00) | bilmiyor (J +0,29) | bilmiyor (J +0,32) | kurulamaz | kurulamaz | **tam** (J +0,63) |
| SmolLM2-360M | **tam** (J +0,98) | **koşmadı** (J +0,88) | **koşmadı** (J +0,67) | kurulamaz | kurulamaz | **tam** (J +0,61) |
| SmolLM2-1.7B | **tam** (J +0,98) | **koşmadı** (J +0,81) | **koşmadı** (J +0,83) | kurulamaz | kurulamaz | **tam** (J +0,58) |
| OLMo-2-0425-1B | **tam** (J +1,00) | **koşmadı** (J +0,87) | **koşmadı** (J +0,66) | kurulamaz | **koşmadı** (J +0,74) | **tam** (J +0,77) · iki kök |
| Qwen3-0.6B-Base | **tam** (J +1,00) | **tam** (J +0,81) | **tam** (J +0,96) | kurulamaz | **tam** (J +0,95) | **tam** (J +0,79) · iki kök |
| Qwen3-1.7B-Base | **tam** (J +0,99) | **tam** (J +0,86) | **tam** (J +0,96) | kurulamaz | **koşmadı** (J +0,99) | **koşmadı** (J +0,70) |
| mGPT | **tam** (J +0,98) | **tam** (J +0,88) | **tam** (J +0,98) | **tam** (J +0,97) | **koşmadı** (J +0,98) | **koşmadı** (J +0,56) |
| Phi-4-mini-instruct | **koşmadı** (J +0,97) | **koşmadı** (J +0,89) | **koşmadı** (J +0,97) | **koşmadı** (J +0,87) | **koşmadı** (J +0,96) | **koşmadı** (J +0,75) |
| turkish-gpt2 | **koşmadı** (J +0,84) | **tam** (J +0,78) | **koşmadı** (J +0,58) | kurulamaz | kurulamaz | kurulamaz |
| turkish-gpt2-medium | **koşmadı** (J +0,93) | **tam** (J +0,69) | **koşmadı** (J +0,58) | kurulamaz | kurulamaz | kurulamaz |
| turkish-gpt2-large | **koşmadı** (J +0,95) | **tam** (J +0,83) | **koşmadı** (J +0,74) | kurulamaz | kurulamaz | kurulamaz |
| PULI-GPT-2 | kurulamaz | bilmiyor (J +0,07) | **tam** (J +0,99) | kurulamaz | kurulamaz | kurulamaz |
| text-generation-news-gpt2-small-hungarian | kurulamaz | bilmiyor (J +0,36) | **tam** (J +0,98) | kurulamaz | kurulamaz | kurulamaz |
| gpt2-small-spanish | kurulamaz | bilmiyor (J +0,15) | tek biçim (J +0,54) | kurulamaz | **tam** (J +0,94) | kurulamaz |
| gpt2-finnish | **koşmadı** (J +0,96) | bilmiyor (J +0,30) | bilmiyor (J +0,01) | **koşmadı** (J +0,98) | kurulamaz | kurulamaz |

- Eşik: dokunulan biçimde ve en az bir kardeşte J ≥ 0,50.
- "iki kök": hücrenin tohumları iki sonuç klasörüne dağılmıştır; birlikte raporlamak için `python -m nester.bench.report KÖK1 --ek KÖK2`.
- Biliyor: 53 hücre (tam koşan 28) · tek biçim: 2 · bilmiyor: 8 · kurulamaz: 33 · taranmadı: 0 · ölçülemedi: 0.

## Harita matrisi (her bilinen kural bir kez düzeltilir; hücre: tohum sayısı · bakılan başka kural sayısı)

| Model | İngilizce | Türkçe | Macarca | Fince | İspanyolca |
|---|---|---|---|---|---|
| gpt2 | 3 tohum · 0 kural | · | · | · | · |
| gpt2-large | 3 tohum · 0 kural | · | · | · | · |
| SmolLM2-360M | 3 tohum · 1 kural | 3 tohum · 2 kural | 3 tohum · 1 kural | · | · |
| SmolLM2-1.7B | 3 tohum · 2 kural | 3 tohum · 2 kural | 3 tohum · 2 kural | · | · |
| OLMo-2-0425-1B | 3 tohum · 3 kural | 3 tohum · 3 kural | 3 tohum · 3 kural | · | 3 tohum · 3 kural |
| Qwen3-0.6B-Base | 3 tohum · 3 kural | 3 tohum · 3 kural | 3 tohum · 3 kural | · | 3 tohum · 3 kural |
| Qwen3-1.7B-Base | 3 tohum · 3 kural | 3 tohum · 3 kural | 3 tohum · 3 kural | · | 3 tohum · 3 kural |
| mGPT | 3 tohum · 4 kural | 3 tohum · 4 kural | 3 tohum · 4 kural | 3 tohum · 4 kural | 3 tohum · 4 kural |
| Phi-4-mini-instruct | 3 tohum · 4 kural | 3 tohum · 4 kural | 3 tohum · 4 kural | 3 tohum · 4 kural | 3 tohum · 4 kural |
| turkish-gpt2 | 3 tohum · 2 kural | 3 tohum · 2 kural | 3 tohum · 2 kural | · | · |
| turkish-gpt2-medium | 3 tohum · 2 kural | 3 tohum · 2 kural | 3 tohum · 2 kural | · | · |
| turkish-gpt2-large | 3 tohum · 2 kural | 3 tohum · 2 kural | 3 tohum · 2 kural | · | · |
| PULI-GPT-2 | · | · | 3 tohum · 0 kural | · | · |
| text-generation-news-gpt2-small-hungarian | · | · | 3 tohum · 0 kural | · | · |
| gpt2-small-spanish | · | · | · | · | 3 tohum · 0 kural |
| gpt2-finnish | 3 tohum · 1 kural | · | · | 3 tohum · 0 kural | · |

Koşan hücre: 44 / 44. '·': model o kuralı bilmiyor ya da görev kurulamıyor.
