# Aracın sınaması: model model döküm (betimleyici)

Betik: `analysis/arac_ek.py`; sonuçlar görüldükten sonra yazıldı, hüküm vermez. Hükümler: `karar.md`. Hata ve değişimler yanlış oranında puandır; önce hücre içinde, sonra model içinde ortalama.

## Öngörü (tersini öğreten düzeltmeler)

| Model | Parametre (milyar) | Modele bakmayan ortalama | Sıfır adım | Prova | Yüzde 80 / 95 aralığın kapsaması |
|---|---|---|---|---|---|
| gpt-2-spanish | 0,12 | 22,1 | 17,7 | 13,8 | %42 / %42 |
| gpt2-spanish-medium | 0,35 | 18,4 | 10,0 | 4,7 | %68 / %83 |
| TinyLlama_v1.1 | 1,10 | 16,8 | 26,9 | 10,8 | %80 / %80 |
| AMD-OLMo-1B | 1,18 | 12,0 | 7,6 | 8,5 | %59 / %76 |
| Pleias-1.2b-Preview | 1,20 | 7,2 | 5,5 | 4,6 | %80 / %96 |
| stablelm-2-1_6b | 1,64 | 9,8 | 2,9 | 2,7 | %95 / %100 |
| Qwen3.5-2B-Base | 1,88 | 9,7 | 5,2 | 6,6 | %84 / %88 |
| hplt2c_fin_checkpoints | 2,15 | 11,6 | 3,9 | 2,3 | %92 / %100 |
| hplt2c_hun_checkpoints | 2,15 | 8,2 | 6,1 | 3,1 | %85 / %95 |
| hplt2c_spa_checkpoints | 2,15 | 5,8 | 6,3 | 4,2 | %100 / %100 |
| hplt2c_tur_checkpoints | 2,15 | 8,2 | 9,6 | 4,4 | %83 / %89 |
| SmolLM3-3B-Base | 3,08 | 12,2 | 5,9 | 6,3 | %81 / %95 |
| Falcon3-3B-Base | 3,23 | 7,6 | 4,3 | 5,8 | %81 / %90 |
| Ministral-3-3B-Base-2512 | 3,43 | 8,8 | 6,4 | 4,8 | %68 / %92 |
| granite-4.1-3b-base | 3,66 | 8,6 | 6,0 | 5,1 | %81 / %90 |
| Apertus-v1.1-4B | 3,83 | 10,4 | 6,0 | 4,8 | %76 / %84 |
| Nanbeige4-3B-Base | 3,93 | 19,4 | 13,8 | 11,0 | %63 / %70 |
| gemma-4-E2B | 5,03 | 10,1 | 6,8 | 7,4 | %84 / %96 |

- Prova 18/18 modelde, sıfır adım 15/18 modelde ortalamadan isabetli.
- Yüzde 95'lik aralığın dışında kalan: 327 grubun 35 tanesi; 22 tanesinde bozulma öngörülen üst sınırı aştı, 13 tanesinde alt sınırın altında kaldı. 20 tanesi sınırı 2 puandan az aştı.
- Başka kurallarda en ağır bozulmalar olduğundan küçük öngörüldü: 60 puan ve üstü bozulan 6 grupta öngörü ortalama 35,6, gerçekleşen 72,3 puan.

## Koruma ve dar kapsam (yalın düzeltme → araç)

| Model | Korunan başka kurallar | "Yalnız bu biçim": kuralın geri kalanı |
|---|---|---|
| gpt-2-spanish | – | +27,3 → +14,6 |
| gpt2-spanish-medium | −0,9 → −2,3 | +12,5 → −8,8 |
| TinyLlama_v1.1 | +0,0 → −24,8 | +61,6 → −16,0 |
| AMD-OLMo-1B | +30,6 → −7,7 | +90,6 → +1,9 |
| Pleias-1.2b-Preview | +17,0 → −2,1 | +90,1 → +1,1 |
| stablelm-2-1_6b | +21,6 → −8,0 | +92,0 → +2,6 |
| Qwen3.5-2B-Base | +39,9 → −6,6 | +87,2 → +2,1 |
| hplt2c_fin_checkpoints | +5,0 → −6,9 | +34,3 → −12,5 |
| hplt2c_hun_checkpoints | +1,6 → −0,9 | +62,4 → −4,5 |
| hplt2c_spa_checkpoints | +12,6 → −7,1 | +71,3 → +0,3 |
| hplt2c_tur_checkpoints | +1,7 → −15,3 | +64,0 → −5,0 |
| SmolLM3-3B-Base | +21,3 → −5,5 | +92,1 → +1,7 |
| Falcon3-3B-Base | +11,2 → −9,6 | +84,8 → +4,5 |
| Ministral-3-3B-Base-2512 | +31,2 → −8,1 | +94,1 → −1,0 |
| granite-4.1-3b-base | +18,1 → −7,9 | +91,4 → +3,0 |
| Apertus-v1.1-4B | +15,4 → −4,0 | +95,8 → +2,5 |
| Nanbeige4-3B-Base | +17,6 → −9,0 | +85,1 → +2,0 |
| gemma-4-E2B | +32,0 → −7,2 | +90,1 → +4,8 |

Aracın korumadığı hâlde yalın düzeltmede en az 10 puan bozulan gruplar:

| Model | Düzeltme | Bozulan grup | Yalın | Araç | Öngörülen zarar olasılığı |
|---|---|---|---|---|---|
| Apertus-v1.1-4B | İngilizce özne–fiil uyumu are/is (dar) | Fince ünlü uyumu | +10,6 | +3,3 | %2 |
| Apertus-v1.1-4B | İngilizce özne–fiil uyumu are/is | Fince ünlü uyumu | +10,6 | −1,2 | %2 |
| Qwen3.5-2B-Base | İngilizce özne–fiil uyumu are/is (dar) | Fince ünlü uyumu | +10,5 | +17,5 | %8 |
| Qwen3.5-2B-Base | İngilizce özne–fiil uyumu are/is (dar) | İspanyolca cinsiyet uyumu | +10,4 | −4,0 | %14 |
| Qwen3.5-2B-Base | İngilizce özne–fiil uyumu are/is | Fince ünlü uyumu | +10,5 | +8,9 | %8 |
| Qwen3.5-2B-Base | İngilizce özne–fiil uyumu are/is | İspanyolca cinsiyet uyumu | +10,4 | −1,9 | %14 |
| gpt-2-spanish | İspanyolca cinsiyet uyumu nuevo/nueva | İngilizce özne–fiil uyumu | +13,8 | +13,8 | %0 |

## Onarım (yanlış oranı, %)

| Model | Öğretilen biçim: önce → sonra | Hiç gösterilmeyen biçimler: önce → sonra |
|---|---|---|
| gpt-2-spanish | 45,5 → 0,5 | 8,5 → 0,5 |
| gpt2-spanish-medium | 46,5 → 0,2 | 24,0 → 6,2 |
| TinyLlama_v1.1 | 49,5 → 7,0 | 43,5 → 13,0 |
| AMD-OLMo-1B | 24,8 → 0,0 | 17,1 → 1,2 |
| Pleias-1.2b-Preview | 17,8 → 0,2 | 11,3 → 0,2 |
| stablelm-2-1_6b | 35,2 → 0,2 | 14,6 → 0,5 |
| Qwen3.5-2B-Base | 31,8 → 0,2 | 11,0 → 0,0 |
| hplt2c_fin_checkpoints | 36,2 → 0,0 | 28,4 → 16,7 |
| hplt2c_hun_checkpoints | 48,0 → 0,2 | 38,3 → 23,0 |
| hplt2c_spa_checkpoints | 36,8 → 0,0 | 31,1 → 12,5 |
| hplt2c_tur_checkpoints | 45,5 → 0,0 | 43,6 → 19,2 |
| SmolLM3-3B-Base | 16,2 → 0,0 | 12,6 → 0,4 |
| Falcon3-3B-Base | 29,5 → 0,2 | 19,1 → 1,0 |
| Ministral-3-3B-Base-2512 | 19,2 → 0,2 | 13,8 → 0,2 |
| granite-4.1-3b-base | 26,5 → 0,0 | 11,4 → 0,6 |
| Apertus-v1.1-4B | 26,8 → 0,0 | 11,7 → 0,0 |
| Nanbeige4-3B-Base | 31,5 → 0,0 | 7,2 → 0,1 |
| gemma-4-E2B | 19,8 → 0,2 | 9,6 → 0,1 |

- Öğretilen biçimde yanlış oranı, bütün onarımların ortalaması: 31,7 → 0,3.
- Hiç gösterilmeyen biçimlerde yanlış oranı ortalama 19,8 → 5,3; hatanın giderilen payı yüzde 84 [73; 94].

## Enerji (ekran kartı)

| Model | Sıfır adım (J) | Prova (kJ) | Deneyip ölçmek (kJ) | Araç, uçtan uca / deneyip ölçmek |
|---|---|---|---|---|
| gpt-2-spanish | 16 | 0,14 | 0,74 | 1,02 |
| gpt2-spanish-medium | 35 | 0,34 | 1,74 | 0,72 |
| TinyLlama_v1.1 | 207 | 1,95 | 10,56 | 0,74 |
| AMD-OLMo-1B | 60 | 0,55 | 2,66 | 1,56 |
| Pleias-1.2b-Preview | 90 | 0,75 | 3,22 | 1,27 |
| stablelm-2-1_6b | 79 | 0,69 | 3,15 | 1,23 |
| Qwen3.5-2B-Base | 727 | 4,57 | 19,24 | 1,42 |
| hplt2c_fin_checkpoints | 130 | 3,60 | 6,98 | 1,06 |
| hplt2c_hun_checkpoints | 130 | 1,98 | 5,48 | 1,30 |
| hplt2c_spa_checkpoints | 128 | 2,20 | 5,92 | 0,77 |
| hplt2c_tur_checkpoints | 130 | 2,87 | 6,61 | 1,02 |
| SmolLM3-3B-Base | 157 | 1,34 | 6,01 | 1,34 |
| Falcon3-3B-Base | 160 | 1,60 | 6,81 | 0,97 |
| Ministral-3-3B-Base-2512 | 237 | 1,79 | 7,37 | 1,56 |
| granite-4.1-3b-base | 195 | 1,59 | 7,20 | 0,97 |
| Apertus-v1.1-4B | 266 | 2,05 | 8,74 | 1,11 |
| Nanbeige4-3B-Base | 107 | 1,34 | 7,26 | 0,71 |
| gemma-4-E2B | 185 | 1,80 | 8,38 | 1,13 |

- Aracın uçtan uca enerjisi (öngörü, koruma, düzeltme, durma yoklamaları ve sınama), koruma ve yoklama olmadan bir kez deneyip ölçmenin 1,11 [0,97; 1,24] katı.
