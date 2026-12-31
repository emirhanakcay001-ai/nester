# Kapsam: hangi model hangi kuralı biliyor?

Betik: `analysis/kapsam.py`. Gözelerde kuralın özgün modeldeki durumu ve dokunulacak biçimin J değeri yazılıdır; kalın yazı, sınama takımındaki koşunun durumudur.

| Model | İngilizce | Türkçe | Macarca | Fince | İspanyolca | İspanyolca (sayı) | Ürün yorumu |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | **tam** (J +1,00) | **tam** (J +0,81) | **tam** (J +0,96) | kurulamaz | **tam** (J +0,95) | **koşmadı** (J +0,87) | **tam** (J +0,79) · iki kök |
| mGPT | **tam** (J +0,98) | **tam** (J +0,88) | **tam** (J +0,98) | **tam** (J +0,97) | **koşmadı** (J +0,98) | **koşmadı** (J +0,89) | **koşmadı** (J +0,56) |
| OLMo-2-0425-1B | **tam** (J +1,00) | **koşmadı** (J +0,87) | **koşmadı** (J +0,66) | kurulamaz | **koşmadı** (J +0,74) | **koşmadı** (J +0,80) | **tam** (J +0,77) · iki kök |
| Qwen3-1.7B-Base | **tam** (J +0,99) | **tam** (J +0,86) | **tam** (J +0,96) | kurulamaz | **koşmadı** (J +0,99) | **koşmadı** (J +0,90) | **koşmadı** (J +0,70) |
| Phi-4-mini-instruct | **koşmadı** (J +0,97) | **koşmadı** (J +0,89) | **koşmadı** (J +0,97) | **koşmadı** (J +0,87) | **koşmadı** (J +0,96) | **koşmadı** (J +0,86) | **koşmadı** (J +0,75) |

- Eşik: dokunulan biçimde ve en az bir kardeşte J ≥ 0,50.
- "iki kök": hücrenin tohumları iki sonuç klasörüne dağılmıştır; birlikte raporlamak için `python -m nester.bench.report KÖK1 --ek KÖK2`.
- Biliyor: 32 hücre (tam koşan 14) · tek biçim: 0 · bilmiyor: 0 · kurulamaz: 3 · taranmadı: 0 · ölçülemedi: 0.
