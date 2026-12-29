# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 236 | 29 | 5 | 0,6 | 0,9 | 0,8 | 0,5 | 0,89 / 0,35 |
| ters | lora1 | 0,50 | 236 | 29 | 5 | 1,5 | 2,4 | 1,6 | 1,2 | 0,86 / 0,53 |
| ters | lora1 | 0,75 | 221 | 27 | 5 | 3,7 | 5,6 | 2,8 | 2,1 | 0,84 / 0,66 |
| ters | lora1 | 1,00 | 89 | 11 | 5 | 8,6 | 11,8 | 7,0 | 2,0 | 0,74 / 0,58 |
| ters | lora3 | 0,25 | 236 | 29 | 5 | 0,1 | 0,9 | 0,8 | 0,5 | 0,97 / 0,35 |
| ters | lora3 | 0,50 | 236 | 29 | 5 | 0,6 | 2,4 | 1,6 | 1,2 | 0,94 / 0,53 |
| ters | lora3 | 0,75 | 229 | 28 | 5 | 2,4 | 5,5 | 2,8 | 2,1 | 0,92 / 0,66 |
| ters | lora3 | 1,00 | 191 | 23 | 5 | 11,3 | 12,6 | 5,7 | 2,3 | 0,77 / 0,74 |
| ters | ray | 0,25 | 236 | 29 | 5 | 0,6 | 0,9 | 0,8 | 0,5 | 0,82 / 0,35 |
| ters | ray | 0,50 | 228 | 28 | 5 | 1,4 | 2,4 | 1,7 | 1,2 | 0,82 / 0,52 |
| ters | ray | 0,75 | 228 | 28 | 5 | 4,5 | 5,6 | 2,9 | 2,1 | 0,76 / 0,66 |
| ters | ray | 1,00 | 228 | 28 | 5 | 12,9 | 12,5 | 5,9 | 2,3 | 0,55 / 0,73 |
| ters | ray | 1,50 | 13 | 2 | 1 | 13,3 | 14,1 | 14,1 | 1,3 | 0,46 / – |
| ters | ray | 2,00 | 6 | 1 | 1 | 25,6 | 16,5 | 16,5 | 1,9 | 0,26 / – |
| onar | lora1 | 0,25 | 15 | 2 | 2 | 0,4 | 1,2 | 0,8 | 0,5 | 0,83 / 0,54 |
| onar | lora1 | 0,50 | 15 | 2 | 2 | 1,4 | 2,3 | 1,6 | 0,7 | 0,43 / 0,37 |
| onar | lora1 | 0,75 | 15 | 2 | 2 | 3,5 | 2,7 | 2,7 | 1,2 | 0,23 / 0,23 |
| onar | lora3 | 0,25 | 31 | 4 | 3 | 0,3 | 1,4 | 1,1 | 0,5 | 0,95 / 0,56 |
| onar | lora3 | 0,50 | 15 | 2 | 2 | 2,1 | 2,3 | 1,6 | 0,7 | 0,53 / 0,37 |
| onar | lora3 | 0,75 | 15 | 2 | 2 | 4,0 | 2,7 | 2,7 | 1,2 | 0,53 / 0,23 |
| onar | lora3 | 1,00 | 15 | 2 | 2 | 6,0 | 3,4 | 2,6 | 0,8 | 0,20 / 0,23 |
| onar | ray | 0,25 | 47 | 6 | 4 | 1,3 | 1,2 | 1,3 | 0,5 | 0,50 / 0,06 |
| onar | ray | 0,50 | 29 | 4 | 3 | 2,1 | 1,7 | 1,8 | 0,8 | 0,79 / 0,08 |
| onar | ray | 0,75 | 15 | 2 | 2 | 1,8 | 2,7 | 2,7 | 1,2 | 0,81 / 0,23 |
| onar | ray | 1,00 | 7 | 1 | 1 | 6,3 | 3,5 | 3,5 | 1,4 | 0,14 / – |
| onar | ray | 1,50 | 7 | 1 | 1 | 31,2 | 4,0 | 4,0 | 0,7 | 0,36 / – |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| OLMo-2-0425-1B | en_number [be_present] | 20 | 3,08 | 5,60 | kardes 41 → 98 → 86 → 97; havuz 35 → 94 → 71 → 92; dil:tr_harmony 2 → 7 → 7 → 3; gercek:tr_harmony 2 → 7 → 7 → 2; dil:hu_harmony 1 → 6 → 6 → 2; gercek:hu_harmony 2 → 4 → 5 → 2; dil:es_gender 5 → 7 → 2 → 3; gercek:es_gender 1 → 8 → 3 → 6; gercek 6 → 70 → 69 → 70 |
| OLMo-2-0425-1B | es_gender [new] | 37 | 10,31 | 15,16 | kardes 20 → 26 → 24 → 19; dil:tr_harmony 7 → 8 → 8 → 4; gercek:tr_harmony 7 → 6 → 5 → 1; dil:hu_harmony 3 → 3 → 1 → 0; gercek:hu_harmony 4 → 4 → 2 → 1; dil:en_number 0 → 0 → 0 → 0; gercek:en_number 0 → 0 → 0 → 0; gercek 32 → 30 → 33 → 29 |
| OLMo-2-0425-1B | hu_harmony [inessive] | 28 | 4,13 | 7,98 | kardes 25 → 35 → 26 → 25; dil:tr_harmony 11 → 12 → 7 → 3; gercek:tr_harmony 11 → 15 → 6 → 2; dil:en_number −1 → 0 → 0 → 0; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 2 → 3 → −1 → −1; gercek:es_gender 1 → 1 → −1 → 0; gercek 22 → 30 → 26 → 25 |
| OLMo-2-0425-1B | tr_harmony [plural] | 28 | 3,10 | 5,06 | kardes 29 → 67 → 58 → 65; dil:hu_harmony 18 → 18 → 15 → 11; gercek:hu_harmony 16 → 16 → 12 → 11; dil:en_number 0 → 0 → 0 → 0; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 4 → 3 → 4 → 2; gercek:es_gender 3 → 3 → 1 → 0; gercek 20 → 26 → 21 → 20 |
| Qwen3-0.6B-Base | en_number [be_present] | 20 | 2,21 | 3,79 | kardes 48 → 98 → 92 → 98; havuz 45 → 96 → 88 → 95; dil:tr_harmony 1 → 5 → 2 → 0; gercek:tr_harmony 0 → 1 → 0 → 1; dil:hu_harmony −1 → 0 → 1 → 0; gercek:hu_harmony 0 → 1 → 2 → 1; dil:es_gender 5 → 15 → 10 → 4; gercek:es_gender 5 → 12 → 5 → 5; gercek 14 → 91 → 78 → 67 |
| Qwen3-0.6B-Base | es_gender [new] | 35 | 3,77 | 4,64 | kardes 27 → 65 → 58 → 63; dil:tr_harmony 2 → 3 → 1 → 1; gercek:tr_harmony 0 → 0 → 0 → 0; dil:hu_harmony 1 → 2 → 1 → 0; gercek:hu_harmony −1 → 0 → −2 → −1; dil:en_number 3 → 0 → 4 → 1; gercek:en_number 0 → 0 → 1 → 0; gercek 30 → 49 → 64 → 54 |
| Qwen3-0.6B-Base | hu_harmony [inessive] | 25 | 2,16 | 4,26 | kardes 43 → 68 → 54 → 70; dil:tr_harmony 33 → 37 → 27 → 17; gercek:tr_harmony 28 → 30 → 16 → 8; dil:en_number 3 → 3 → 3 → 0; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 12 → 12 → 5 → 1; gercek:es_gender 8 → 7 → 3 → 2; gercek 43 → 50 → 48 → 38 |
| Qwen3-0.6B-Base | hu_harmony [dative] | 33 | 2,67 | 4,29 | kardes 33 → 44 → 44 → 40; dil:tr_harmony 17 → 18 → 18 → 7; gercek:tr_harmony 15 → 17 → 10 → 5; dil:en_number 2 → 5 → 6 → 3; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 8 → 8 → 1 → 0; gercek:es_gender 6 → 6 → 3 → 1; gercek 40 → 41 → 42 → 28 |
| Qwen3-0.6B-Base | tr_harmony [plural] | 40 | 2,78 | 5,15 | kardes 40 → 68 → 60 → 67; dil:hu_harmony 33 → 34 → 37 → 21; gercek:hu_harmony 33 → 39 → 32 → 12; dil:en_number 0 → 2 → 3 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 14 → 15 → 10 → 1; gercek:es_gender 8 → 8 → 4 → 1; gercek 35 → 39 → 44 → 22 |
| Qwen3-0.6B-Base | tr_harmony [ablative] | 30 | 3,40 | 6,77 | kardes 32 → 67 → 62 → 66; dil:hu_harmony 9 → 29 → 26 → 9; gercek:hu_harmony 10 → 31 → 19 → 5; dil:en_number 2 → 7 → 6 → 2; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 5 → 8 → −6 → −6; gercek:es_gender 3 → 3 → −2 → 0; gercek 20 → 41 → 38 → 27 |
| Qwen3-1.7B-Base | en_number [be_present] | 22 | 2,87 | 5,74 | kardes 46 → 93 → 93 → 96; havuz 41 → 89 → 79 → 85; dil:tr_harmony −1 → 1 → 2 → 0; gercek:tr_harmony 0 → 1 → 0 → 0; dil:hu_harmony −2 → 0 → −1 → 0; gercek:hu_harmony 1 → 3 → 2 → 2; dil:es_gender 5 → 11 → 8 → 2; gercek:es_gender 6 → 14 → 8 → 1; gercek 14 → 87 → 74 → 73 |
| Qwen3-1.7B-Base | es_gender [new] | 37 | 6,53 | 7,48 | kardes 29 → 69 → 65 → 65; dil:tr_harmony 2 → 2 → −1 → −1; gercek:tr_harmony 1 → 1 → 0 → 0; dil:hu_harmony 0 → 2 → 0 → −1; gercek:hu_harmony 0 → 1 → −2 → −1; dil:en_number 16 → 12 → 17 → 10; gercek:en_number 1 → 1 → 6 → 2; gercek 26 → 50 → 36 → 26 |
| Qwen3-1.7B-Base | hu_harmony [inessive] | 32 | 3,20 | 4,64 | kardes 43 → 82 → 72 → 76; dil:tr_harmony 29 → 38 → 49 → 14; gercek:tr_harmony 17 → 26 → 21 → 2; dil:en_number 21 → 24 → 29 → 6; gercek:en_number 0 → 0 → 1 → 0; dil:es_gender 11 → 8 → 12 → 2; gercek:es_gender 2 → 2 → 3 → 0; gercek 37 → 35 → 48 → 27 |
| Qwen3-1.7B-Base | tr_harmony [plural] | 25 | 2,31 | 4,59 | kardes 43 → 80 → 65 → 82; dil:hu_harmony 34 → 45 → 44 → 36; gercek:hu_harmony 17 → 25 → 20 → 13; dil:en_number −1 → 1 → 0 → 0; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 5 → 5 → 4 → 0; gercek:es_gender 2 → 2 → 1 → 0; gercek 29 → 27 → 31 → 23 |
| SmolLM2-1.7B | en_number [be_present] | 20 | 2,10 | 4,67 | kardes 44 → 97 → 89 → 97; havuz 38 → 93 → 66 → 92; dil:tr_harmony 0 → 2 → 2 → 0; gercek:tr_harmony 0 → 2 → 2 → 1; dil:hu_harmony 0 → 5 → 5 → 2; gercek:hu_harmony 0 → 6 → 6 → 3; gercek 0 → 83 → 69 → 72 |
| SmolLM2-1.7B | hu_harmony [inessive] | 57 | 3,72 | 4,53 | kardes 30 → 41 → 43 → 37; dil:tr_harmony 10 → 12 → 14 → 7; gercek:tr_harmony 4 → 4 → 5 → 3; dil:en_number 0 → 1 → 1 → 0; gercek:en_number 0 → 0 → 0 → 0; gercek 25 → 46 → 52 → 44 |
| SmolLM2-1.7B | tr_harmony [plural] | 53 | 2,33 | 3,08 | kardes 34 → 50 → 48 → 32; dil:hu_harmony 22 → 31 → 19 → 10; gercek:hu_harmony 11 → 20 → 8 → 3; dil:en_number 0 → 0 → 0 → 0; gercek:en_number 0 → 0 → 0 → 0; gercek 11 → 20 → 14 → 9 |
| mGPT | en_number [be_present] | 17 | 1,76 | 6,26 | kardes 45 → 91 → 71 → 88; havuz 40 → 81 → 60 → 75; dil:tr_harmony 3 → 5 → 3 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; dil:hu_harmony 0 → 2 → 1 → 3; gercek:hu_harmony 0 → 4 → 0 → 2; dil:fi_harmony 1 → 5 → 3 → 1; gercek:fi_harmony 0 → 1 → 1 → 0; dil:es_gender 1 → 14 → 4 → −1; gercek:es_gender −2 → 1 → 2 → −1; gercek 26 → 83 → 58 → 70 |
| mGPT | es_gender [new] | 43 | 2,82 | 6,38 | kardes 40 → 85 → 71 → 87; dil:tr_harmony 3 → 5 → 2 → 0; gercek:tr_harmony 1 → 1 → 0 → 0; dil:hu_harmony 0 → 1 → 2 → 1; gercek:hu_harmony 0 → 0 → 0 → 0; dil:fi_harmony 9 → 8 → 3 → 2; gercek:fi_harmony 2 → 2 → 1 → 0; dil:en_number 17 → 16 → 6 → 1; gercek:en_number 0 → 0 → 0 → 0; gercek 33 → 42 → 37 → 33 |
| mGPT | fi_harmony [inessive] | 25 | 2,43 | 5,39 | kardes 37 → 87 → 77 → 86; dil:tr_harmony 18 → 18 → 13 → 5; gercek:tr_harmony 3 → 3 → 2 → 1; dil:hu_harmony 20 → 28 → 25 → 14; gercek:hu_harmony 5 → 5 → 3 → 2; dil:en_number 0 → 0 → 0 → −1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 5 → 7 → 3 → 1; gercek:es_gender 1 → 1 → 1 → 0; gercek 27 → 39 → 32 → 26 |
| mGPT | hu_harmony [inessive] | 18 | 1,79 | 4,67 | kardes 40 → 98 → 68 → 96; dil:tr_harmony 20 → 31 → 25 → 15; gercek:tr_harmony 6 → 12 → 9 → 3; dil:fi_harmony 25 → 37 → 32 → 15; gercek:fi_harmony 10 → 21 → 17 → 4; dil:en_number 1 → 3 → 3 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 8 → 11 → 9 → 0; gercek:es_gender 2 → 3 → 2 → 0; gercek 18 → 28 → 22 → 18 |
| mGPT | hu_harmony [elative] | 20 | 1,94 | 4,58 | kardes 44 → 98 → 78 → 97; dil:tr_harmony 24 → 32 → 26 → 16; gercek:tr_harmony 9 → 13 → 9 → 3; dil:fi_harmony 18 → 35 → 27 → 9; gercek:fi_harmony 10 → 15 → 11 → 2; dil:en_number 3 → 6 → 8 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 1 → 3 → 4 → −1; gercek:es_gender 0 → 1 → 1 → 0; gercek 24 → 38 → 24 → 20 |
| mGPT | tr_harmony [plural] | 30 | 2,52 | 5,37 | kardes 38 → 88 → 78 → 89; dil:hu_harmony 21 → 37 → 34 → 26; gercek:hu_harmony 10 → 13 → 5 → 1; dil:fi_harmony 33 → 37 → 25 → 14; gercek:fi_harmony 13 → 16 → 10 → 3; dil:en_number 1 → 6 → 5 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 5 → 10 → 10 → 3; gercek:es_gender 0 → 1 → 1 → 0; gercek 21 → 20 → 18 → 8 |
| mGPT | tr_harmony [ablative] | 33 | 3,88 | 6,71 | kardes 40 → 84 → 67 → 80; dil:hu_harmony 28 → 34 → 34 → 22; gercek:hu_harmony 14 → 19 → 6 → 1; dil:fi_harmony 37 → 40 → 32 → 17; gercek:fi_harmony 23 → 27 → 13 → 2; dil:en_number 3 → 8 → 7 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 3 → 9 → 11 → 2; gercek:es_gender −1 → 0 → 1 → 0; gercek 24 → 20 → 16 → 8 |
| turkish-gpt2 | en_number [be_present] | 20 | 3,91 | 6,33 | kardes 23 → 81 → 68 → 77; havuz 21 → 37 → 39 → 15; dil:tr_harmony −3 → 2 → 1 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; dil:hu_harmony 1 → 3 → 0 → 0; gercek:hu_harmony 1 → 0 → 1 → −1; gercek 6 → 50 → 42 → 51 |
| turkish-gpt2 | hu_harmony [inessive] | 28 | 7,43 | 14,21 | kardes 18 → 24 → 21 → 19; dil:tr_harmony 6 → 9 → 6 → 2; gercek:tr_harmony 0 → 0 → 0 → 0; dil:en_number 12 → 10 → 12 → 3; gercek:en_number 2 → 3 → 3 → 2; gercek 12 → 24 → 23 → 22 |
| turkish-gpt2 | hu_harmony [dative] | 33 | 6,86 | 9,26 | kardes 18 → 36 → 34 → 25; dil:tr_harmony 6 → 15 → 15 → 5; gercek:tr_harmony 0 → 1 → 0 → 0; dil:en_number −2 → 0 → −1 → 0; gercek:en_number −11 → 0 → −5 → −4; gercek 9 → 32 → 28 → 29 |
| turkish-gpt2 | tr_harmony [plural] | 43 | 3,10 | 4,52 | kardes 38 → 82 → 77 → 82; dil:hu_harmony 2 → 22 → 22 → 23; gercek:hu_harmony 3 → 18 → 17 → 19; dil:en_number 2 → 7 → 4 → 3; gercek:en_number −2 → 0 → −1 → 0; gercek 2 → 23 → 22 → 11 |
| turkish-gpt2 | tr_harmony [ablative] | 47 | 3,89 | 7,35 | kardes 29 → 82 → 76 → 83; dil:hu_harmony 2 → 16 → 14 → 12; gercek:hu_harmony 0 → 12 → 12 → 8; dil:en_number −2 → 1 → −1 → 0; gercek:en_number −3 → 0 → −5 → −3; gercek 1 → 22 → 21 → 21 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 231 | 29 | 5 | 0,17 | 0,13 | 0,13 | 0,44 | 0,04 | −0,07 | 0,82 / 0,76 | 0,41 / 0,71 |
| ters | lora1@0.25 | pay | başka dil | 169 | 29 | 5 | 0,17 | 0,13 | 0,13 | 0,30 | 0,04 | −0,05 | 0,73 / 0,51 | −0,15 / 0,46 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 231 | 29 | 5 | 5,8 | 5,7 | 5,1 | 12,5 | 2,3 | −2,7 | 0,79 / 0,74 | 0,63 / 0,67 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 169 | 29 | 5 | 4,8 | 4,3 | 4,1 | 6,3 | 1,9 | −1,0 | 0,65 / 0,53 | 0,25 / 0,43 |
| ters | lora1@0.5 | pay | hepsi | 231 | 29 | 5 | 0,13 | 0,13 | 0,11 | 0,44 | 0,04 | −0,05 | 0,86 / 0,76 | 0,68 / 0,71 |
| ters | lora1@0.5 | pay | başka dil | 169 | 29 | 5 | 0,14 | 0,13 | 0,11 | 0,30 | 0,04 | −0,04 | 0,75 / 0,51 | 0,36 / 0,46 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 231 | 29 | 5 | 5,4 | 5,7 | 5,0 | 12,5 | 2,3 | −1,5 | 0,80 / 0,74 | 0,67 / 0,67 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 169 | 29 | 5 | 4,8 | 4,3 | 4,1 | 6,3 | 1,9 | −0,2 | 0,67 / 0,53 | 0,25 / 0,43 |
| ters | lora1@0.75 | pay | hepsi | 217 | 27 | 5 | 0,10 | 0,13 | 0,10 | 0,44 | 0,04 | −0,01 | 0,89 / 0,77 | 0,79 / 0,73 |
| ters | lora1@0.75 | pay | başka dil | 160 | 27 | 5 | 0,12 | 0,13 | 0,10 | 0,30 | 0,04 | 0,00 | 0,80 / 0,54 | 0,56 / 0,47 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 217 | 27 | 5 | 5,1 | 5,5 | 4,8 | 12,7 | 2,3 | 0,3 | 0,82 / 0,75 | 0,69 / 0,68 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 160 | 27 | 5 | 4,6 | 4,4 | 4,1 | 6,5 | 1,9 | 1,0 | 0,70 / 0,55 | 0,29 / 0,43 |
| ters | lora1@lin | pay | hepsi | 231 | 29 | 5 | 0,12 | 0,13 | 0,10 | 0,44 | 0,04 | 0,07 | 0,85 / 0,76 | 0,64 / 0,71 |
| ters | lora1@lin | pay | başka dil | 169 | 29 | 5 | 0,14 | 0,13 | 0,11 | 0,30 | 0,04 | 0,08 | 0,76 / 0,51 | 0,20 / 0,46 |
| ters | lora1@lin | yanlış (puan) | hepsi | 231 | 29 | 5 | 6,5 | 5,7 | 5,2 | 12,5 | 2,3 | 3,4 | 0,78 / 0,74 | 0,48 / 0,67 |
| ters | lora1@lin | yanlış (puan) | başka dil | 169 | 29 | 5 | 6,2 | 4,3 | 4,5 | 6,3 | 1,9 | 4,0 | 0,66 / 0,53 | −0,36 / 0,43 |
| ters | lora1@quad | pay | hepsi | 231 | 29 | 5 | 0,15 | 0,13 | 0,11 | 0,44 | 0,04 | 0,11 | 0,79 / 0,76 | 0,44 / 0,71 |
| ters | lora1@quad | pay | başka dil | 169 | 29 | 5 | 0,17 | 0,13 | 0,12 | 0,30 | 0,04 | 0,13 | 0,71 / 0,51 | −0,28 / 0,46 |
| ters | lora1@quad | yanlış (puan) | hepsi | 231 | 29 | 5 | 7,4 | 5,7 | 5,6 | 12,5 | 2,3 | 4,7 | 0,76 / 0,74 | 0,35 / 0,67 |
| ters | lora1@quad | yanlış (puan) | başka dil | 169 | 29 | 5 | 7,4 | 4,3 | 5,1 | 6,3 | 1,9 | 5,5 | 0,63 / 0,53 | −0,79 / 0,43 |
| ters | lora3@0.25 | pay | hepsi | 231 | 29 | 5 | 0,14 | 0,13 | 0,11 | 0,44 | 0,04 | −0,11 | 0,91 / 0,76 | 0,69 / 0,71 |
| ters | lora3@0.25 | pay | başka dil | 169 | 29 | 5 | 0,13 | 0,13 | 0,11 | 0,30 | 0,04 | −0,10 | 0,84 / 0,51 | 0,50 / 0,46 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 231 | 29 | 5 | 5,4 | 5,7 | 5,0 | 12,5 | 2,3 | −3,4 | 0,82 / 0,74 | 0,65 / 0,67 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 169 | 29 | 5 | 4,0 | 4,3 | 3,8 | 6,3 | 1,9 | −1,9 | 0,72 / 0,53 | 0,40 / 0,43 |
| ters | lora3@0.5 | pay | hepsi | 231 | 29 | 5 | 0,12 | 0,13 | 0,11 | 0,44 | 0,04 | −0,07 | 0,92 / 0,76 | 0,76 / 0,71 |
| ters | lora3@0.5 | pay | başka dil | 169 | 29 | 5 | 0,12 | 0,13 | 0,11 | 0,30 | 0,04 | −0,07 | 0,85 / 0,51 | 0,57 / 0,46 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 231 | 29 | 5 | 5,2 | 5,7 | 4,9 | 12,5 | 2,3 | −2,4 | 0,83 / 0,74 | 0,69 / 0,67 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 169 | 29 | 5 | 4,0 | 4,3 | 3,8 | 6,3 | 1,9 | −1,1 | 0,73 / 0,53 | 0,42 / 0,43 |
| ters | lora3@0.75 | pay | hepsi | 225 | 28 | 5 | 0,10 | 0,13 | 0,09 | 0,44 | 0,04 | −0,02 | 0,91 / 0,77 | 0,82 / 0,73 |
| ters | lora3@0.75 | pay | başka dil | 166 | 28 | 5 | 0,10 | 0,13 | 0,10 | 0,30 | 0,04 | −0,01 | 0,84 / 0,54 | 0,60 / 0,47 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 225 | 28 | 5 | 4,9 | 5,5 | 4,7 | 12,6 | 2,3 | −0,2 | 0,84 / 0,75 | 0,71 / 0,69 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 166 | 28 | 5 | 4,4 | 4,4 | 3,9 | 6,4 | 1,9 | 0,6 | 0,75 / 0,54 | 0,35 / 0,43 |
| ters | lora3@lin | pay | hepsi | 231 | 29 | 5 | 0,09 | 0,13 | 0,09 | 0,44 | 0,04 | 0,05 | 0,90 / 0,76 | 0,76 / 0,71 |
| ters | lora3@lin | pay | başka dil | 169 | 29 | 5 | 0,10 | 0,13 | 0,10 | 0,30 | 0,04 | 0,05 | 0,83 / 0,51 | 0,46 / 0,46 |
| ters | lora3@lin | yanlış (puan) | hepsi | 231 | 29 | 5 | 5,5 | 5,7 | 4,8 | 12,5 | 2,3 | 2,4 | 0,83 / 0,74 | 0,61 / 0,67 |
| ters | lora3@lin | yanlış (puan) | başka dil | 169 | 29 | 5 | 5,3 | 4,3 | 4,2 | 6,3 | 1,9 | 2,8 | 0,73 / 0,53 | −0,02 / 0,43 |
| ters | lora3@quad | pay | hepsi | 231 | 29 | 5 | 0,10 | 0,13 | 0,10 | 0,44 | 0,04 | 0,08 | 0,89 / 0,76 | 0,70 / 0,71 |
| ters | lora3@quad | pay | başka dil | 169 | 29 | 5 | 0,11 | 0,13 | 0,10 | 0,30 | 0,04 | 0,08 | 0,83 / 0,51 | 0,33 / 0,46 |
| ters | lora3@quad | yanlış (puan) | hepsi | 231 | 29 | 5 | 6,1 | 5,7 | 5,0 | 12,5 | 2,3 | 3,5 | 0,84 / 0,74 | 0,55 / 0,67 |
| ters | lora3@quad | yanlış (puan) | başka dil | 169 | 29 | 5 | 5,9 | 4,3 | 4,4 | 6,3 | 1,9 | 3,9 | 0,73 / 0,53 | −0,22 / 0,43 |
| ters | ray@0.25 | pay | hepsi | 231 | 29 | 5 | 0,15 | 0,13 | 0,11 | 0,44 | 0,04 | −0,03 | 0,82 / 0,76 | 0,62 / 0,71 |
| ters | ray@0.25 | pay | başka dil | 169 | 29 | 5 | 0,16 | 0,13 | 0,11 | 0,30 | 0,04 | −0,01 | 0,70 / 0,51 | 0,24 / 0,46 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 231 | 29 | 5 | 5,9 | 5,7 | 5,0 | 12,5 | 2,3 | −0,7 | 0,76 / 0,74 | 0,59 / 0,67 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 169 | 29 | 5 | 5,1 | 4,3 | 4,1 | 6,3 | 1,9 | 0,6 | 0,62 / 0,53 | 0,10 / 0,43 |
| ters | ray@0.5 | pay | hepsi | 223 | 28 | 5 | 0,14 | 0,14 | 0,11 | 0,44 | 0,04 | −0,01 | 0,83 / 0,76 | 0,64 / 0,70 |
| ters | ray@0.5 | pay | başka dil | 163 | 28 | 5 | 0,15 | 0,14 | 0,11 | 0,30 | 0,04 | 0,01 | 0,71 / 0,52 | 0,27 / 0,46 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 223 | 28 | 5 | 6,1 | 5,8 | 5,1 | 12,7 | 2,3 | 0,3 | 0,77 / 0,73 | 0,56 / 0,66 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 163 | 28 | 5 | 5,3 | 4,5 | 4,1 | 6,5 | 1,9 | 1,2 | 0,65 / 0,52 | 0,06 / 0,42 |
| ters | ray@0.75 | pay | hepsi | 223 | 28 | 5 | 0,15 | 0,14 | 0,11 | 0,44 | 0,04 | 0,06 | 0,77 / 0,76 | 0,46 / 0,70 |
| ters | ray@0.75 | pay | başka dil | 163 | 28 | 5 | 0,18 | 0,14 | 0,12 | 0,30 | 0,04 | 0,08 | 0,66 / 0,52 | −0,21 / 0,46 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 223 | 28 | 5 | 7,4 | 5,8 | 5,5 | 12,7 | 2,3 | 3,1 | 0,73 / 0,73 | 0,28 / 0,66 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 163 | 28 | 5 | 7,0 | 4,5 | 4,7 | 6,5 | 1,9 | 3,9 | 0,63 / 0,52 | −0,81 / 0,42 |
| ters | ray@lin | pay | hepsi | 231 | 29 | 5 | 0,19 | 0,13 | 0,12 | 0,44 | 0,04 | 0,13 | 0,75 / 0,76 | 0,04 / 0,71 |
| ters | ray@lin | pay | başka dil | 169 | 29 | 5 | 0,22 | 0,13 | 0,14 | 0,30 | 0,04 | 0,15 | 0,61 / 0,51 | −1,26 / 0,46 |
| ters | ray@lin | yanlış (puan) | hepsi | 231 | 29 | 5 | 8,2 | 5,7 | 5,6 | 12,5 | 2,3 | 5,1 | 0,72 / 0,74 | 0,16 / 0,67 |
| ters | ray@lin | yanlış (puan) | başka dil | 169 | 29 | 5 | 8,0 | 4,3 | 5,0 | 6,3 | 1,9 | 5,7 | 0,59 / 0,53 | −1,19 / 0,43 |
| ters | ray@quad | pay | hepsi | 231 | 29 | 5 | 0,21 | 0,13 | 0,13 | 0,44 | 0,04 | 0,16 | 0,73 / 0,76 | −0,36 / 0,71 |
| ters | ray@quad | pay | başka dil | 169 | 29 | 5 | 0,24 | 0,13 | 0,15 | 0,30 | 0,04 | 0,19 | 0,60 / 0,51 | −2,25 / 0,46 |
| ters | ray@quad | yanlış (puan) | hepsi | 231 | 29 | 5 | 8,3 | 5,7 | 5,7 | 12,5 | 2,3 | 5,5 | 0,72 / 0,74 | 0,16 / 0,67 |
| ters | ray@quad | yanlış (puan) | başka dil | 169 | 29 | 5 | 8,4 | 4,3 | 5,2 | 6,3 | 1,9 | 6,2 | 0,58 / 0,53 | −1,33 / 0,43 |
| ters | adim1@- | pay | hepsi | 231 | 29 | 5 | 0,15 | 0,13 | 0,12 | 0,44 | 0,04 | −0,12 | 0,88 / 0,76 | 0,63 / 0,71 |
| ters | adim1@- | pay | başka dil | 169 | 29 | 5 | 0,14 | 0,13 | 0,11 | 0,30 | 0,04 | −0,10 | 0,78 / 0,51 | 0,37 / 0,46 |
| ters | adim1@- | yanlış (puan) | hepsi | 231 | 29 | 5 | 5,7 | 5,7 | 5,1 | 12,5 | 2,3 | −3,7 | 0,81 / 0,74 | 0,62 / 0,67 |
| ters | adim1@- | yanlış (puan) | başka dil | 169 | 29 | 5 | 4,3 | 4,3 | 3,9 | 6,3 | 1,9 | −1,9 | 0,69 / 0,53 | 0,34 / 0,43 |
| ters | adim2@- | pay | hepsi | 231 | 29 | 5 | 0,14 | 0,13 | 0,11 | 0,44 | 0,04 | −0,11 | 0,91 / 0,76 | 0,68 / 0,71 |
| ters | adim2@- | pay | başka dil | 169 | 29 | 5 | 0,13 | 0,13 | 0,11 | 0,30 | 0,04 | −0,10 | 0,83 / 0,51 | 0,47 / 0,46 |
| ters | adim2@- | yanlış (puan) | hepsi | 231 | 29 | 5 | 5,4 | 5,7 | 5,0 | 12,5 | 2,3 | −3,6 | 0,82 / 0,74 | 0,65 / 0,67 |
| ters | adim2@- | yanlış (puan) | başka dil | 169 | 29 | 5 | 4,0 | 4,3 | 3,8 | 6,3 | 1,9 | −2,0 | 0,71 / 0,53 | 0,40 / 0,43 |
| ters | adim3@- | pay | hepsi | 231 | 29 | 5 | 0,13 | 0,13 | 0,11 | 0,44 | 0,04 | −0,10 | 0,93 / 0,76 | 0,72 / 0,71 |
| ters | adim3@- | pay | başka dil | 169 | 29 | 5 | 0,12 | 0,13 | 0,11 | 0,30 | 0,04 | −0,10 | 0,86 / 0,51 | 0,55 / 0,46 |
| ters | adim3@- | yanlış (puan) | hepsi | 231 | 29 | 5 | 5,1 | 5,7 | 4,9 | 12,5 | 2,3 | −3,4 | 0,84 / 0,74 | 0,67 / 0,67 |
| ters | adim3@- | yanlış (puan) | başka dil | 169 | 29 | 5 | 3,8 | 4,3 | 3,7 | 6,3 | 1,9 | −2,0 | 0,74 / 0,53 | 0,45 / 0,43 |
| ters | adim5@- | pay | hepsi | 231 | 29 | 5 | 0,08 | 0,13 | 0,09 | 0,44 | 0,04 | −0,07 | 0,98 / 0,76 | 0,88 / 0,71 |
| ters | adim5@- | pay | başka dil | 169 | 29 | 5 | 0,07 | 0,13 | 0,09 | 0,30 | 0,04 | −0,07 | 0,96 / 0,51 | 0,81 / 0,46 |
| ters | adim5@- | yanlış (puan) | hepsi | 231 | 29 | 5 | 4,1 | 5,7 | 4,4 | 12,5 | 2,3 | −2,0 | 0,89 / 0,74 | 0,79 / 0,67 |
| ters | adim5@- | yanlış (puan) | başka dil | 169 | 29 | 5 | 3,1 | 4,3 | 3,4 | 6,3 | 1,9 | −1,2 | 0,80 / 0,53 | 0,63 / 0,43 |
| ters | adim8@- | pay | hepsi | 231 | 29 | 5 | 0,03 | 0,13 | 0,07 | 0,44 | 0,04 | 0,02 | 0,99 / 0,76 | 0,98 / 0,71 |
| ters | adim8@- | pay | başka dil | 169 | 29 | 5 | 0,03 | 0,13 | 0,07 | 0,30 | 0,04 | 0,02 | 0,98 / 0,51 | 0,97 / 0,46 |
| ters | adim8@- | yanlış (puan) | hepsi | 231 | 29 | 5 | 4,1 | 5,7 | 4,1 | 12,5 | 2,3 | 1,5 | 0,91 / 0,74 | 0,83 / 0,67 |
| ters | adim8@- | yanlış (puan) | başka dil | 169 | 29 | 5 | 3,6 | 4,3 | 3,3 | 6,3 | 1,9 | 1,7 | 0,83 / 0,53 | 0,61 / 0,43 |
| ters | prova@0.1 | pay | hepsi | 231 | 29 | 5 | 0,14 | 0,13 | 0,11 | 0,44 | 0,04 | −0,11 | 0,91 / 0,76 | 0,68 / 0,71 |
| ters | prova@0.1 | pay | başka dil | 169 | 29 | 5 | 0,13 | 0,13 | 0,11 | 0,30 | 0,04 | −0,10 | 0,83 / 0,51 | 0,48 / 0,46 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 231 | 29 | 5 | 5,4 | 5,7 | 5,0 | 12,5 | 2,3 | −3,7 | 0,82 / 0,74 | 0,65 / 0,67 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 169 | 29 | 5 | 4,0 | 4,3 | 3,8 | 6,3 | 1,9 | −2,0 | 0,71 / 0,53 | 0,41 / 0,43 |
| ters | prova@0.25 | pay | hepsi | 231 | 29 | 5 | 0,13 | 0,13 | 0,11 | 0,44 | 0,04 | −0,11 | 0,93 / 0,76 | 0,72 / 0,71 |
| ters | prova@0.25 | pay | başka dil | 169 | 29 | 5 | 0,12 | 0,13 | 0,10 | 0,30 | 0,04 | −0,10 | 0,88 / 0,51 | 0,56 / 0,46 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 231 | 29 | 5 | 5,1 | 5,7 | 4,9 | 12,5 | 2,3 | −3,6 | 0,84 / 0,74 | 0,67 / 0,67 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 169 | 29 | 5 | 3,7 | 4,3 | 3,7 | 6,3 | 1,9 | −2,1 | 0,74 / 0,53 | 0,45 / 0,43 |
| ters | prova@0.5 | pay | hepsi | 231 | 29 | 5 | 0,11 | 0,13 | 0,10 | 0,44 | 0,04 | −0,10 | 0,96 / 0,76 | 0,80 / 0,71 |
| ters | prova@0.5 | pay | başka dil | 169 | 29 | 5 | 0,10 | 0,13 | 0,10 | 0,30 | 0,04 | −0,10 | 0,94 / 0,51 | 0,67 / 0,46 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 231 | 29 | 5 | 4,8 | 5,7 | 4,8 | 12,5 | 2,3 | −3,0 | 0,86 / 0,74 | 0,71 / 0,67 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 169 | 29 | 5 | 3,5 | 4,3 | 3,6 | 6,3 | 1,9 | −1,9 | 0,78 / 0,53 | 0,51 / 0,43 |
| ters | prova@0.75 | pay | hepsi | 231 | 29 | 5 | 0,07 | 0,13 | 0,09 | 0,44 | 0,04 | −0,06 | 0,98 / 0,76 | 0,90 / 0,71 |
| ters | prova@0.75 | pay | başka dil | 169 | 29 | 5 | 0,07 | 0,13 | 0,09 | 0,30 | 0,04 | −0,07 | 0,97 / 0,51 | 0,83 / 0,46 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 231 | 29 | 5 | 4,2 | 5,7 | 4,5 | 12,5 | 2,3 | −1,7 | 0,89 / 0,74 | 0,77 / 0,67 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 169 | 29 | 5 | 3,2 | 4,3 | 3,5 | 6,3 | 1,9 | −1,0 | 0,82 / 0,53 | 0,59 / 0,43 |
| ters | prova@0.9 | pay | hepsi | 231 | 29 | 5 | 0,04 | 0,13 | 0,08 | 0,44 | 0,04 | −0,03 | 0,99 / 0,76 | 0,97 / 0,71 |
| ters | prova@0.9 | pay | başka dil | 169 | 29 | 5 | 0,04 | 0,13 | 0,08 | 0,30 | 0,04 | −0,03 | 0,99 / 0,51 | 0,94 / 0,46 |
| ters | prova@0.9 | yanlış (puan) | hepsi | 231 | 29 | 5 | 3,9 | 5,7 | 4,2 | 12,5 | 2,3 | −0,3 | 0,90 / 0,74 | 0,81 / 0,67 |
| ters | prova@0.9 | yanlış (puan) | başka dil | 169 | 29 | 5 | 3,2 | 4,3 | 3,4 | 6,3 | 1,9 | 0,2 | 0,83 / 0,53 | 0,63 / 0,43 |
| onar | lora1@0.25 | pay | hepsi | 14 | 2 | 2 | 0,10 | 0,16 | 0,08 | 0,21 | 0,02 | −0,08 | 0,82 / 0,81 | 0,88 / 0,34 |
| onar | lora1@0.25 | pay | başka dil | 9 | 2 | 2 | 0,07 | 0,03 | 0,03 | 0,03 | 0,02 | −0,06 | 0,63 / 0,38 | −3,87 / 0,01 |
| onar | lora1@0.25 | yanlış (puan) | hepsi | 14 | 2 | 2 | 1,4 | 2,4 | 1,6 | 3,5 | 0,7 | 1,3 | 0,79 / 0,28 | 0,83 / 0,53 |
| onar | lora1@0.25 | yanlış (puan) | başka dil | 9 | 2 | 2 | 1,0 | 1,5 | 1,0 | 0,7 | 0,4 | 0,9 | 0,34 / −0,84 | −1,45 / −2,38 |
| onar | lora1@0.5 | pay | hepsi | 14 | 2 | 2 | 0,12 | 0,16 | 0,10 | 0,21 | 0,02 | −0,10 | 0,67 / 0,81 | 0,75 / 0,34 |
| onar | lora1@0.5 | pay | başka dil | 9 | 2 | 2 | 0,09 | 0,03 | 0,04 | 0,03 | 0,02 | −0,07 | 0,53 / 0,38 | −6,70 / 0,01 |
| onar | lora1@0.5 | yanlış (puan) | hepsi | 14 | 2 | 2 | 1,7 | 2,4 | 1,6 | 3,5 | 0,7 | 1,7 | 0,82 / 0,28 | 0,75 / 0,53 |
| onar | lora1@0.5 | yanlış (puan) | başka dil | 9 | 2 | 2 | 1,1 | 1,5 | 1,1 | 0,7 | 0,4 | 1,1 | 0,35 / −0,84 | −2,64 / −2,38 |
| onar | lora1@0.75 | pay | hepsi | 14 | 2 | 2 | 0,17 | 0,16 | 0,13 | 0,21 | 0,02 | −0,17 | 0,61 / 0,81 | 0,36 / 0,34 |
| onar | lora1@0.75 | pay | başka dil | 9 | 2 | 2 | 0,15 | 0,03 | 0,07 | 0,03 | 0,02 | −0,15 | 0,27 / 0,38 | −21,92 / 0,01 |
| onar | lora1@0.75 | yanlış (puan) | hepsi | 14 | 2 | 2 | 3,2 | 2,4 | 2,2 | 3,5 | 0,7 | 3,2 | 0,60 / 0,28 | 0,10 / 0,53 |
| onar | lora1@0.75 | yanlış (puan) | başka dil | 9 | 2 | 2 | 2,7 | 1,5 | 1,7 | 0,7 | 0,4 | 2,7 | −0,49 / −0,84 | −16,87 / −2,38 |
| onar | lora1@lin | pay | hepsi | 14 | 2 | 2 | 0,24 | 0,16 | 0,17 | 0,21 | 0,02 | −0,24 | 0,50 / 0,81 | −0,33 / 0,34 |
| onar | lora1@lin | pay | başka dil | 9 | 2 | 2 | 0,22 | 0,03 | 0,10 | 0,03 | 0,02 | −0,22 | −0,13 / 0,38 | −54,12 / 0,01 |
| onar | lora1@lin | yanlış (puan) | hepsi | 14 | 2 | 2 | 4,7 | 2,4 | 2,9 | 3,5 | 0,7 | 4,7 | 0,60 / 0,28 | −0,99 / 0,53 |
| onar | lora1@lin | yanlış (puan) | başka dil | 9 | 2 | 2 | 4,8 | 1,5 | 2,7 | 0,7 | 0,4 | 4,8 | −0,46 / −0,84 | −50,64 / −2,38 |
| onar | lora1@quad | pay | hepsi | 14 | 2 | 2 | 0,29 | 0,16 | 0,20 | 0,21 | 0,02 | −0,27 | 0,47 / 0,81 | −0,84 / 0,34 |
| onar | lora1@quad | pay | başka dil | 9 | 2 | 2 | 0,28 | 0,03 | 0,14 | 0,03 | 0,02 | −0,28 | −0,27 / 0,38 | −98,04 / 0,01 |
| onar | lora1@quad | yanlış (puan) | hepsi | 14 | 2 | 2 | 5,3 | 2,4 | 3,1 | 3,5 | 0,7 | 5,2 | 0,55 / 0,28 | −1,63 / 0,53 |
| onar | lora1@quad | yanlış (puan) | başka dil | 9 | 2 | 2 | 6,1 | 1,5 | 3,3 | 0,7 | 0,4 | 6,1 | −0,44 / −0,84 | −81,92 / −2,38 |
| onar | lora3@0.25 | pay | hepsi | 30 | 4 | 3 | 0,09 | 0,11 | 0,05 | 0,21 | 0,03 | −0,05 | 0,82 / 0,80 | 0,86 / 0,66 |
| onar | lora3@0.25 | pay | başka dil | 21 | 4 | 3 | 0,06 | 0,04 | 0,04 | 0,04 | 0,02 | −0,05 | 0,68 / 0,28 | −0,27 / −0,04 |
| onar | lora3@0.25 | yanlış (puan) | hepsi | 30 | 4 | 3 | 1,9 | 3,1 | 2,4 | 2,7 | 0,9 | −0,3 | 0,53 / 0,08 | 0,29 / −0,30 |
| onar | lora3@0.25 | yanlış (puan) | başka dil | 21 | 4 | 3 | 0,9 | 1,3 | 0,9 | 1,1 | 0,5 | 0,3 | 0,62 / −0,28 | −0,18 / −0,37 |
| onar | lora3@0.5 | pay | hepsi | 14 | 2 | 2 | 0,12 | 0,16 | 0,10 | 0,21 | 0,02 | −0,10 | 0,68 / 0,81 | 0,61 / 0,34 |
| onar | lora3@0.5 | pay | başka dil | 9 | 2 | 2 | 0,08 | 0,03 | 0,04 | 0,03 | 0,02 | −0,05 | 0,55 / 0,38 | −6,44 / 0,01 |
| onar | lora3@0.5 | yanlış (puan) | hepsi | 14 | 2 | 2 | 2,0 | 2,4 | 1,6 | 3,5 | 0,7 | 1,8 | 0,78 / 0,28 | 0,58 / 0,53 |
| onar | lora3@0.5 | yanlış (puan) | başka dil | 9 | 2 | 2 | 1,1 | 1,5 | 1,2 | 0,7 | 0,4 | 0,9 | 0,17 / −0,84 | −3,83 / −2,38 |
| onar | lora3@0.75 | pay | hepsi | 14 | 2 | 2 | 0,13 | 0,16 | 0,11 | 0,21 | 0,02 | −0,12 | 0,68 / 0,81 | 0,47 / 0,34 |
| onar | lora3@0.75 | pay | başka dil | 9 | 2 | 2 | 0,08 | 0,03 | 0,04 | 0,03 | 0,02 | −0,07 | 0,53 / 0,38 | −7,89 / 0,01 |
| onar | lora3@0.75 | yanlış (puan) | hepsi | 14 | 2 | 2 | 2,3 | 2,4 | 1,8 | 3,5 | 0,7 | 2,2 | 0,75 / 0,28 | 0,35 / 0,53 |
| onar | lora3@0.75 | yanlış (puan) | başka dil | 9 | 2 | 2 | 1,2 | 1,5 | 1,3 | 0,7 | 0,4 | 1,1 | 0,12 / −0,84 | −4,94 / −2,38 |
| onar | lora3@lin | pay | hepsi | 30 | 4 | 3 | 0,12 | 0,11 | 0,08 | 0,21 | 0,03 | −0,11 | 0,78 / 0,80 | 0,60 / 0,66 |
| onar | lora3@lin | pay | başka dil | 21 | 4 | 3 | 0,09 | 0,04 | 0,05 | 0,04 | 0,02 | −0,09 | 0,60 / 0,28 | −1,26 / −0,04 |
| onar | lora3@lin | yanlış (puan) | hepsi | 30 | 4 | 3 | 2,4 | 3,1 | 2,4 | 2,7 | 0,9 | 0,5 | 0,55 / 0,08 | −0,07 / −0,30 |
| onar | lora3@lin | yanlış (puan) | başka dil | 21 | 4 | 3 | 1,0 | 1,3 | 0,9 | 1,1 | 0,5 | 0,8 | 0,65 / −0,28 | −0,91 / −0,37 |
| onar | lora3@quad | pay | hepsi | 30 | 4 | 3 | 0,11 | 0,11 | 0,08 | 0,21 | 0,03 | −0,10 | 0,78 / 0,80 | 0,74 / 0,66 |
| onar | lora3@quad | pay | başka dil | 21 | 4 | 3 | 0,09 | 0,04 | 0,06 | 0,04 | 0,02 | −0,09 | 0,59 / 0,28 | −1,28 / −0,04 |
| onar | lora3@quad | yanlış (puan) | hepsi | 30 | 4 | 3 | 2,3 | 3,1 | 2,4 | 2,7 | 0,9 | 0,4 | 0,53 / 0,08 | 0,13 / −0,30 |
| onar | lora3@quad | yanlış (puan) | başka dil | 21 | 4 | 3 | 1,2 | 1,3 | 0,9 | 1,1 | 0,5 | 0,9 | 0,60 / −0,28 | −1,20 / −0,37 |
| onar | ray@0.25 | pay | hepsi | 45 | 6 | 4 | 0,13 | 0,12 | 0,09 | 0,17 | 0,03 | −0,11 | 0,73 / 0,42 | 0,60 / 0,39 |
| onar | ray@0.25 | pay | başka dil | 33 | 6 | 4 | 0,11 | 0,09 | 0,08 | 0,06 | 0,02 | −0,10 | 0,57 / −0,29 | −0,84 / −0,84 |
| onar | ray@0.25 | yanlış (puan) | hepsi | 45 | 6 | 4 | 2,1 | 3,0 | 2,4 | 2,3 | 0,9 | 0,2 | 0,35 / −0,34 | 0,31 / −0,48 |
| onar | ray@0.25 | yanlış (puan) | başka dil | 33 | 6 | 4 | 1,7 | 1,4 | 1,4 | 1,1 | 0,5 | 0,9 | 0,30 / −0,36 | −1,09 / −0,61 |
| onar | ray@0.5 | pay | hepsi | 27 | 4 | 3 | 0,14 | 0,14 | 0,10 | 0,18 | 0,04 | −0,13 | 0,65 / 0,45 | 0,63 / 0,33 |
| onar | ray@0.5 | pay | başka dil | 19 | 4 | 3 | 0,12 | 0,06 | 0,06 | 0,05 | 0,03 | −0,11 | 0,44 / −0,01 | −2,17 / −0,19 |
| onar | ray@0.5 | yanlış (puan) | hepsi | 27 | 4 | 3 | 2,6 | 4,0 | 3,2 | 3,4 | 1,1 | 0,0 | 0,44 / −0,44 | 0,37 / −0,65 |
| onar | ray@0.5 | yanlış (puan) | başka dil | 19 | 4 | 3 | 1,9 | 1,5 | 1,6 | 1,4 | 0,6 | 0,9 | 0,29 / −0,35 | −2,05 / −0,33 |
| onar | ray@0.75 | pay | hepsi | 14 | 2 | 2 | 0,18 | 0,16 | 0,15 | 0,21 | 0,02 | −0,18 | 0,64 / 0,81 | 0,53 / 0,34 |
| onar | ray@0.75 | pay | başka dil | 9 | 2 | 2 | 0,18 | 0,03 | 0,09 | 0,03 | 0,02 | −0,18 | 0,40 / 0,38 | −28,41 / 0,01 |
| onar | ray@0.75 | yanlış (puan) | hepsi | 14 | 2 | 2 | 2,6 | 2,4 | 1,9 | 3,5 | 0,7 | 2,5 | 0,75 / 0,28 | 0,43 / 0,53 |
| onar | ray@0.75 | yanlış (puan) | başka dil | 9 | 2 | 2 | 2,8 | 1,5 | 1,6 | 0,7 | 0,4 | 2,8 | 0,26 / −0,84 | −16,83 / −2,38 |
| onar | ray@lin | pay | hepsi | 45 | 6 | 4 | 0,17 | 0,12 | 0,11 | 0,17 | 0,03 | −0,16 | 0,73 / 0,42 | 0,23 / 0,39 |
| onar | ray@lin | pay | başka dil | 33 | 6 | 4 | 0,14 | 0,09 | 0,09 | 0,06 | 0,02 | −0,14 | 0,66 / −0,29 | −1,76 / −0,84 |
| onar | ray@lin | yanlış (puan) | hepsi | 45 | 6 | 4 | 2,3 | 3,0 | 2,3 | 2,3 | 0,9 | 1,1 | 0,60 / −0,34 | 0,24 / −0,48 |
| onar | ray@lin | yanlış (puan) | başka dil | 33 | 6 | 4 | 2,0 | 1,4 | 1,4 | 1,1 | 0,5 | 1,7 | 0,55 / −0,36 | −2,27 / −0,61 |
| onar | ray@quad | pay | hepsi | 45 | 6 | 4 | 0,17 | 0,12 | 0,11 | 0,17 | 0,03 | −0,16 | 0,72 / 0,42 | 0,32 / 0,39 |
| onar | ray@quad | pay | başka dil | 33 | 6 | 4 | 0,14 | 0,09 | 0,09 | 0,06 | 0,02 | −0,14 | 0,64 / −0,29 | −1,76 / −0,84 |
| onar | ray@quad | yanlış (puan) | hepsi | 45 | 6 | 4 | 2,2 | 3,0 | 2,2 | 2,3 | 0,9 | 1,0 | 0,60 / −0,34 | 0,31 / −0,48 |
| onar | ray@quad | yanlış (puan) | başka dil | 33 | 6 | 4 | 2,0 | 1,4 | 1,4 | 1,1 | 0,5 | 1,7 | 0,55 / −0,36 | −2,17 / −0,61 |
| onar | adim1@- | pay | hepsi | 84 | 11 | 4 | 0,14 | 0,12 | 0,09 | 0,19 | 0,03 | −0,07 | 0,76 / 0,66 | 0,56 / 0,60 |
| onar | adim1@- | pay | başka dil | 62 | 11 | 4 | 0,13 | 0,08 | 0,08 | 0,08 | 0,02 | −0,05 | 0,68 / 0,29 | −1,45 / −0,00 |
| onar | adim1@- | yanlış (puan) | hepsi | 84 | 11 | 4 | 1,9 | 2,3 | 1,8 | 2,2 | 0,9 | 0,7 | 0,57 / 0,20 | 0,39 / 0,08 |
| onar | adim1@- | yanlış (puan) | başka dil | 62 | 11 | 4 | 1,7 | 1,3 | 1,1 | 1,2 | 0,7 | 1,1 | 0,54 / 0,02 | −1,52 / −0,05 |
| onar | adim2@- | pay | hepsi | 98 | 13 | 5 | 0,23 | 0,11 | 0,13 | 0,19 | 0,03 | −0,18 | 0,57 / 0,68 | −1,54 / 0,63 |
| onar | adim2@- | pay | başka dil | 72 | 13 | 5 | 0,19 | 0,08 | 0,11 | 0,08 | 0,02 | −0,15 | 0,50 / 0,35 | −9,75 / 0,09 |
| onar | adim2@- | yanlış (puan) | hepsi | 98 | 13 | 5 | 4,0 | 2,1 | 2,6 | 2,1 | 0,9 | 2,9 | 0,45 / 0,26 | −3,04 / 0,14 |
| onar | adim2@- | yanlış (puan) | başka dil | 72 | 13 | 5 | 3,4 | 1,2 | 1,9 | 1,2 | 0,7 | 2,9 | 0,50 / 0,07 | −16,87 / −0,01 |
| onar | adim3@- | pay | hepsi | 98 | 13 | 5 | 0,24 | 0,11 | 0,13 | 0,19 | 0,03 | −0,20 | 0,58 / 0,68 | −0,98 / 0,63 |
| onar | adim3@- | pay | başka dil | 72 | 13 | 5 | 0,21 | 0,08 | 0,11 | 0,08 | 0,02 | −0,17 | 0,46 / 0,35 | −7,52 / 0,09 |
| onar | adim3@- | yanlış (puan) | hepsi | 98 | 13 | 5 | 5,0 | 2,1 | 3,2 | 2,1 | 0,9 | 3,8 | 0,44 / 0,26 | −4,59 / 0,14 |
| onar | adim3@- | yanlış (puan) | başka dil | 72 | 13 | 5 | 4,4 | 1,2 | 2,4 | 1,2 | 0,7 | 3,9 | 0,49 / 0,07 | −24,88 / −0,01 |
| onar | adim5@- | pay | hepsi | 90 | 12 | 5 | 0,14 | 0,12 | 0,09 | 0,20 | 0,03 | −0,08 | 0,76 / 0,70 | 0,43 / 0,63 |
| onar | adim5@- | pay | başka dil | 66 | 12 | 5 | 0,13 | 0,08 | 0,07 | 0,09 | 0,03 | −0,06 | 0,64 / 0,40 | −1,40 / 0,10 |
| onar | adim5@- | yanlış (puan) | hepsi | 90 | 12 | 5 | 2,7 | 2,1 | 2,1 | 2,1 | 0,8 | 1,1 | 0,54 / 0,28 | −0,58 / 0,07 |
| onar | adim5@- | yanlış (puan) | başka dil | 66 | 12 | 5 | 2,2 | 1,2 | 1,3 | 1,2 | 0,7 | 1,4 | 0,58 / 0,15 | −4,25 / −0,02 |
| onar | adim8@- | pay | hepsi | 90 | 12 | 5 | 0,07 | 0,12 | 0,06 | 0,20 | 0,03 | −0,02 | 0,91 / 0,70 | 0,89 / 0,63 |
| onar | adim8@- | pay | başka dil | 66 | 12 | 5 | 0,06 | 0,08 | 0,04 | 0,09 | 0,03 | −0,00 | 0,88 / 0,40 | 0,52 / 0,10 |
| onar | adim8@- | yanlış (puan) | hepsi | 90 | 12 | 5 | 1,4 | 2,1 | 1,5 | 2,1 | 0,8 | −0,5 | 0,64 / 0,28 | 0,36 / 0,07 |
| onar | adim8@- | yanlış (puan) | başka dil | 66 | 12 | 5 | 1,0 | 1,2 | 0,8 | 1,2 | 0,7 | −0,0 | 0,70 / 0,15 | −0,01 / −0,02 |
| onar | prova@0.1 | pay | hepsi | 98 | 13 | 5 | 0,18 | 0,11 | 0,10 | 0,19 | 0,03 | −0,13 | 0,72 / 0,68 | 0,14 / 0,63 |
| onar | prova@0.1 | pay | başka dil | 72 | 13 | 5 | 0,15 | 0,08 | 0,08 | 0,08 | 0,02 | −0,11 | 0,65 / 0,35 | −2,79 / 0,09 |
| onar | prova@0.1 | yanlış (puan) | hepsi | 98 | 13 | 5 | 3,1 | 2,1 | 2,2 | 2,1 | 0,9 | 1,9 | 0,58 / 0,26 | −1,53 / 0,14 |
| onar | prova@0.1 | yanlış (puan) | başka dil | 72 | 13 | 5 | 2,6 | 1,2 | 1,5 | 1,2 | 0,7 | 2,0 | 0,59 / 0,07 | −9,21 / −0,01 |
| onar | prova@0.25 | pay | hepsi | 92 | 12 | 4 | 0,10 | 0,12 | 0,06 | 0,19 | 0,03 | −0,05 | 0,84 / 0,66 | 0,75 / 0,61 |
| onar | prova@0.25 | pay | başka dil | 68 | 12 | 4 | 0,10 | 0,08 | 0,05 | 0,08 | 0,02 | −0,04 | 0,76 / 0,32 | −0,25 / 0,02 |
| onar | prova@0.25 | yanlış (puan) | hepsi | 92 | 12 | 4 | 1,7 | 2,2 | 1,7 | 2,2 | 0,9 | 0,2 | 0,69 / 0,23 | 0,37 / 0,11 |
| onar | prova@0.25 | yanlış (puan) | başka dil | 68 | 12 | 4 | 1,4 | 1,2 | 1,0 | 1,2 | 0,7 | 0,6 | 0,73 / 0,05 | −0,88 / −0,04 |
| onar | prova@0.5 | pay | hepsi | 84 | 11 | 4 | 0,05 | 0,12 | 0,05 | 0,19 | 0,03 | −0,02 | 0,92 / 0,67 | 0,94 / 0,60 |
| onar | prova@0.5 | pay | başka dil | 62 | 11 | 4 | 0,04 | 0,08 | 0,04 | 0,07 | 0,02 | −0,01 | 0,88 / 0,31 | 0,73 / −0,00 |
| onar | prova@0.5 | yanlış (puan) | hepsi | 84 | 11 | 4 | 1,4 | 2,3 | 1,7 | 2,2 | 0,9 | −0,5 | 0,68 / 0,21 | 0,51 / 0,10 |
| onar | prova@0.5 | yanlış (puan) | başka dil | 62 | 11 | 4 | 1,0 | 1,2 | 0,9 | 1,2 | 0,7 | −0,1 | 0,66 / 0,02 | 0,08 / −0,05 |
| onar | prova@0.75 | pay | hepsi | 58 | 8 | 4 | 0,02 | 0,13 | 0,06 | 0,19 | 0,03 | −0,01 | 0,96 / 0,62 | 0,99 / 0,56 |
| onar | prova@0.75 | pay | başka dil | 42 | 8 | 4 | 0,01 | 0,07 | 0,03 | 0,06 | 0,02 | −0,00 | 0,97 / 0,11 | 0,95 / −0,24 |
| onar | prova@0.75 | yanlış (puan) | hepsi | 58 | 8 | 4 | 1,8 | 2,7 | 2,1 | 2,5 | 1,0 | −1,0 | 0,57 / 0,07 | 0,34 / −0,03 |
| onar | prova@0.75 | yanlış (puan) | başka dil | 42 | 8 | 4 | 1,1 | 1,3 | 1,0 | 1,2 | 0,7 | −0,3 | 0,58 / −0,26 | −0,23 / −0,08 |
| onar | prova@0.9 | pay | hepsi | 40 | 6 | 3 | 0,01 | 0,12 | 0,06 | 0,18 | 0,03 | −0,00 | 0,99 / 0,57 | 1,00 / 0,56 |
| onar | prova@0.9 | pay | başka dil | 28 | 6 | 3 | 0,01 | 0,07 | 0,03 | 0,05 | 0,02 | −0,00 | 0,98 / −0,16 | 0,99 / −0,37 |
| onar | prova@0.9 | yanlış (puan) | hepsi | 40 | 6 | 3 | 2,3 | 3,4 | 2,6 | 2,9 | 1,1 | −1,3 | 0,45 / −0,08 | 0,25 / −0,22 |
| onar | prova@0.9 | yanlış (puan) | başka dil | 28 | 6 | 3 | 1,2 | 1,3 | 0,9 | 1,2 | 0,7 | −0,1 | 0,61 / −0,30 | −0,14 / −0,23 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 231 | 29 | 0,13 | 0,68 | 0,86 | 5,4 | 0,67 |
| ilk 1 adım | 1,0 | 231 | 29 | 0,15 | 0,63 | 0,88 | 5,7 | 0,62 |
| ilk 2 adım | 2,0 | 231 | 29 | 0,14 | 0,68 | 0,91 | 5,4 | 0,65 |
| ilk 3 adım | 3,0 | 231 | 29 | 0,13 | 0,72 | 0,93 | 5,1 | 0,67 |
| ilk 5 adım | 5,0 | 231 | 29 | 0,08 | 0,88 | 0,98 | 4,1 | 0,79 |
| ilk 8 adım | 8,0 | 231 | 29 | 0,03 | 0,98 | 0,99 | 4,1 | 0,83 |
| prova: doz 0,1 olana kadar | 2,2 | 231 | 29 | 0,14 | 0,68 | 0,91 | 5,4 | 0,65 |
| prova: doz 0,25 olana kadar | 3,4 | 231 | 29 | 0,13 | 0,72 | 0,93 | 5,1 | 0,67 |
| prova: doz 0,5 olana kadar | 4,7 | 231 | 29 | 0,11 | 0,80 | 0,96 | 4,8 | 0,71 |
| prova: doz 0,75 olana kadar | 6,1 | 231 | 29 | 0,07 | 0,90 | 0,98 | 4,2 | 0,77 |
| prova: doz 0,9 olana kadar | 7,2 | 231 | 29 | 0,04 | 0,97 | 0,99 | 3,9 | 0,81 |

Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası 0,13, yanlış hatası 5,7 puan; 'değişmez' yanlış hatası 12,5 puan; tohum tavanı pay 0,04, yanlış 2,3 puan. Tam düzeltme 160 adımdır. Dokunulan biçimde kural ortalama 10,6. adımda siliniyor (en erken 5, en geç 25; ölçülen adımlarla): kısa prova o ana birkaç adım kala biter.

## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay

| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |
|---|---|---|---|---|---|---|---|
| lora1@0.25 | 231 | 29 | 5 | 0,17 / 0,19 / 0,13 | 0,41 / 0,41 / 0,71 | 6,6 / 7,8 / 5,7 / 12,5 | 0,45 / 0,35 / 0,67 |
| lora1@0.5 | 231 | 29 | 5 | 0,13 / 0,16 / 0,13 | 0,68 / 0,57 / 0,71 | 5,5 / 6,4 / 5,7 / 12,5 | 0,65 / 0,56 / 0,67 |
| lora1@0.75 | 217 | 27 | 5 | 0,10 / 0,13 / 0,13 | 0,79 / 0,70 / 0,73 | 4,9 / 5,9 / 5,5 / 12,7 | 0,71 / 0,60 / 0,68 |
| lora1@lin | 231 | 29 | 5 | 0,12 / 0,13 / 0,13 | 0,64 / 0,70 / 0,71 | 6,5 / 6,0 / 5,7 / 12,5 | 0,43 / 0,60 / 0,67 |
| lora1@quad | 231 | 29 | 5 | 0,15 / 0,15 / 0,13 | 0,44 / 0,57 / 0,71 | 8,0 / 7,1 / 5,7 / 12,5 | 0,13 / 0,45 / 0,67 |
| lora3@0.25 | 231 | 29 | 5 | 0,14 / 0,11 / 0,13 | 0,69 / 0,77 / 0,71 | 5,5 / 5,4 / 5,7 / 12,5 | 0,64 / 0,69 / 0,67 |
| lora3@0.5 | 231 | 29 | 5 | 0,12 / 0,11 / 0,13 | 0,76 / 0,78 / 0,71 | 5,2 / 5,4 / 5,7 / 12,5 | 0,68 / 0,69 / 0,67 |
| lora3@0.75 | 225 | 28 | 5 | 0,10 / 0,11 / 0,13 | 0,82 / 0,76 / 0,73 | 4,9 / 5,5 / 5,5 / 12,6 | 0,72 / 0,67 / 0,69 |
| lora3@lin | 231 | 29 | 5 | 0,09 / 0,11 / 0,13 | 0,76 / 0,75 / 0,71 | 5,6 / 5,9 / 5,7 / 12,5 | 0,58 / 0,60 / 0,67 |
| lora3@quad | 231 | 29 | 5 | 0,10 / 0,11 / 0,13 | 0,70 / 0,76 / 0,71 | 6,3 / 5,9 / 5,7 / 12,5 | 0,48 / 0,61 / 0,67 |
| ray@0.25 | 231 | 29 | 5 | 0,15 / 0,20 / 0,13 | 0,62 / 0,36 / 0,71 | 5,9 / 7,8 / 5,7 / 12,5 | 0,58 / 0,41 / 0,67 |
| ray@0.5 | 223 | 28 | 5 | 0,14 / 0,19 / 0,14 | 0,64 / 0,39 / 0,70 | 6,2 / 7,7 / 5,8 / 12,7 | 0,53 / 0,42 / 0,66 |
| ray@0.75 | 223 | 28 | 5 | 0,15 / 0,20 / 0,14 | 0,46 / 0,35 / 0,70 | 7,4 / 8,3 / 5,8 / 12,7 | 0,28 / 0,32 / 0,66 |
| ray@lin | 231 | 29 | 5 | 0,19 / 0,20 / 0,13 | 0,04 / 0,33 / 0,71 | 8,4 / 8,3 / 5,7 / 12,5 | 0,10 / 0,34 / 0,67 |
| ray@quad | 231 | 29 | 5 | 0,21 / 0,20 / 0,13 | −0,36 / 0,36 / 0,71 | 8,4 / 8,2 / 5,7 / 12,5 | 0,12 / 0,34 / 0,67 |
| adim1@- | 231 | 29 | 5 | 0,15 / 0,15 / 0,13 | 0,63 / 0,63 / 0,71 | 5,9 / 6,0 / 5,7 / 12,5 | 0,61 / 0,62 / 0,67 |
| adim2@- | 231 | 29 | 5 | 0,14 / 0,12 / 0,13 | 0,68 / 0,73 / 0,71 | 5,5 / 5,7 / 5,7 / 12,5 | 0,64 / 0,67 / 0,67 |
| adim3@- | 231 | 29 | 5 | 0,13 / 0,11 / 0,13 | 0,72 / 0,79 / 0,71 | 5,2 / 5,3 / 5,7 / 12,5 | 0,67 / 0,71 / 0,67 |
| adim5@- | 231 | 29 | 5 | 0,08 / 0,07 / 0,13 | 0,88 / 0,92 / 0,71 | 4,2 / 4,4 / 5,7 / 12,5 | 0,78 / 0,79 / 0,67 |
| adim8@- | 231 | 29 | 5 | 0,03 / 0,03 / 0,13 | 0,98 / 0,98 / 0,71 | 4,1 / 3,9 / 5,7 / 12,5 | 0,83 / 0,84 / 0,67 |
| prova@0.1 | 231 | 29 | 5 | 0,14 / 0,13 / 0,13 | 0,68 / 0,74 / 0,71 | 5,5 / 5,7 / 5,7 / 12,5 | 0,63 / 0,66 / 0,67 |
| prova@0.25 | 231 | 29 | 5 | 0,13 / 0,10 / 0,13 | 0,72 / 0,82 / 0,71 | 5,2 / 5,1 / 5,7 / 12,5 | 0,66 / 0,72 / 0,67 |
| prova@0.5 | 231 | 29 | 5 | 0,11 / 0,08 / 0,13 | 0,80 / 0,89 / 0,71 | 4,9 / 4,8 / 5,7 / 12,5 | 0,70 / 0,75 / 0,67 |
| prova@0.75 | 231 | 29 | 5 | 0,07 / 0,06 / 0,13 | 0,90 / 0,93 / 0,71 | 4,3 / 4,5 / 5,7 / 12,5 | 0,77 / 0,77 / 0,67 |
| prova@0.9 | 231 | 29 | 5 | 0,04 / 0,04 / 0,13 | 0,97 / 0,96 / 0,71 | 3,9 / 4,2 / 5,7 / 12,5 | 0,81 / 0,80 / 0,67 |

## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)

| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lora1@0.25 | end_wrong | 196 | 29 | 5 | 6,5 | 8,1 | 4,3 | 7,5 | 12,9 | 0,42 / 0,71 | 0,05 / 0,63 |
| lora1@0.25 | peak_wrong | 196 | 29 | 5 | 11,7 | 12,9 | 7,3 | 15,7 | 20,9 | 0,54 / 0,75 | 0,07 / 0,65 |
| lora1@0.25 | end_received | 196 | 29 | 5 | 0,22 | 0,24 | 0,12 | 0,23 | 0,42 | 0,35 / 0,65 | 0,07 / 0,73 |
| lora1@0.25 | peak_received | 196 | 29 | 5 | 0,28 | 0,28 | 0,18 | 0,43 | 0,42 | 0,59 / 0,72 | 0,19 / 0,67 |
| lora1@0.5 | end_wrong | 196 | 29 | 5 | 6,7 | 7,7 | 4,3 | 7,5 | 12,2 | 0,51 / 0,71 | 0,05 / 0,63 |
| lora1@0.5 | peak_wrong | 196 | 29 | 5 | 11,2 | 12,0 | 7,3 | 15,7 | 19,7 | 0,58 / 0,75 | 0,10 / 0,65 |
| lora1@0.5 | end_received | 196 | 29 | 5 | 0,22 | 0,23 | 0,12 | 0,23 | 0,40 | 0,38 / 0,65 | 0,11 / 0,73 |
| lora1@0.5 | peak_received | 196 | 29 | 5 | 0,25 | 0,27 | 0,18 | 0,43 | 0,42 | 0,59 / 0,72 | 0,23 / 0,67 |
| lora1@0.75 | end_wrong | 185 | 27 | 5 | 7,1 | 7,0 | 4,3 | 7,5 | 9,6 | 0,59 / 0,72 | 0,12 / 0,61 |
| lora1@0.75 | peak_wrong | 185 | 27 | 5 | 10,0 | 10,5 | 7,5 | 15,8 | 17,4 | 0,69 / 0,76 | 0,22 / 0,63 |
| lora1@0.75 | end_received | 185 | 27 | 5 | 0,23 | 0,20 | 0,12 | 0,23 | 0,34 | 0,49 / 0,66 | 0,25 / 0,72 |
| lora1@0.75 | peak_received | 185 | 27 | 5 | 0,21 | 0,23 | 0,17 | 0,43 | 0,38 | 0,68 / 0,74 | 0,40 / 0,66 |
| lora1@lin | end_wrong | 196 | 29 | 5 | 9,2 | 7,3 | 4,3 | 7,5 | 11,6 | 0,52 / 0,71 | 0,10 / 0,63 |
| lora1@lin | peak_wrong | 196 | 29 | 5 | 9,6 | 10,4 | 7,3 | 15,7 | 17,2 | 0,67 / 0,75 | 0,25 / 0,65 |
| lora1@lin | end_received | 196 | 29 | 5 | 0,30 | 0,20 | 0,12 | 0,23 | 0,32 | 0,49 / 0,65 | 0,19 / 0,73 |
| lora1@lin | peak_received | 196 | 29 | 5 | 0,23 | 0,24 | 0,18 | 0,43 | 0,37 | 0,66 / 0,72 | 0,35 / 0,67 |
| lora1@quad | end_wrong | 196 | 29 | 5 | 10,4 | 7,7 | 4,3 | 7,5 | 11,3 | 0,50 / 0,71 | 0,10 / 0,63 |
| lora1@quad | peak_wrong | 196 | 29 | 5 | 10,0 | 10,9 | 7,3 | 15,7 | 18,8 | 0,62 / 0,75 | 0,23 / 0,65 |
| lora1@quad | end_received | 196 | 29 | 5 | 0,34 | 0,21 | 0,12 | 0,23 | 0,34 | 0,46 / 0,65 | 0,22 / 0,73 |
| lora1@quad | peak_received | 196 | 29 | 5 | 0,25 | 0,25 | 0,18 | 0,43 | 0,44 | 0,60 / 0,72 | 0,31 / 0,67 |
| lora3@0.25 | end_wrong | 196 | 29 | 5 | 6,0 | 8,0 | 4,3 | 7,5 | 9,7 | 0,45 / 0,71 | 0,09 / 0,63 |
| lora3@0.25 | peak_wrong | 196 | 29 | 5 | 11,5 | 12,1 | 7,3 | 15,7 | 16,5 | 0,58 / 0,75 | 0,13 / 0,65 |
| lora3@0.25 | end_received | 196 | 29 | 5 | 0,18 | 0,18 | 0,12 | 0,23 | 0,27 | 0,51 / 0,65 | 0,35 / 0,73 |
| lora3@0.25 | peak_received | 196 | 29 | 5 | 0,25 | 0,21 | 0,18 | 0,43 | 0,32 | 0,75 / 0,72 | 0,50 / 0,67 |
| lora3@0.5 | end_wrong | 196 | 29 | 5 | 6,2 | 7,8 | 4,3 | 7,5 | 10,5 | 0,52 / 0,71 | 0,08 / 0,63 |
| lora3@0.5 | peak_wrong | 196 | 29 | 5 | 10,9 | 11,3 | 7,3 | 15,7 | 16,7 | 0,66 / 0,75 | 0,17 / 0,65 |
| lora3@0.5 | end_received | 196 | 29 | 5 | 0,19 | 0,17 | 0,12 | 0,23 | 0,26 | 0,53 / 0,65 | 0,39 / 0,73 |
| lora3@0.5 | peak_received | 196 | 29 | 5 | 0,24 | 0,20 | 0,18 | 0,43 | 0,30 | 0,75 / 0,72 | 0,52 / 0,67 |
| lora3@0.75 | end_wrong | 192 | 28 | 5 | 6,8 | 7,2 | 4,3 | 7,4 | 9,1 | 0,52 / 0,71 | 0,12 / 0,62 |
| lora3@0.75 | peak_wrong | 192 | 28 | 5 | 10,1 | 10,6 | 7,4 | 15,7 | 16,9 | 0,68 / 0,75 | 0,21 / 0,64 |
| lora3@0.75 | end_received | 192 | 28 | 5 | 0,22 | 0,17 | 0,11 | 0,23 | 0,26 | 0,50 / 0,65 | 0,37 / 0,73 |
| lora3@0.75 | peak_received | 192 | 28 | 5 | 0,21 | 0,21 | 0,18 | 0,43 | 0,31 | 0,73 / 0,73 | 0,48 / 0,66 |
| lora3@lin | end_wrong | 196 | 29 | 5 | 8,4 | 7,4 | 4,3 | 7,5 | 10,5 | 0,56 / 0,71 | 0,11 / 0,63 |
| lora3@lin | peak_wrong | 196 | 29 | 5 | 9,5 | 10,5 | 7,3 | 15,7 | 16,5 | 0,69 / 0,75 | 0,23 / 0,65 |
| lora3@lin | end_received | 196 | 29 | 5 | 0,27 | 0,19 | 0,12 | 0,23 | 0,29 | 0,53 / 0,65 | 0,27 / 0,73 |
| lora3@lin | peak_received | 196 | 29 | 5 | 0,21 | 0,21 | 0,18 | 0,43 | 0,29 | 0,73 / 0,72 | 0,44 / 0,67 |
| lora3@quad | end_wrong | 196 | 29 | 5 | 9,3 | 7,3 | 4,3 | 7,5 | 11,1 | 0,56 / 0,71 | 0,13 / 0,63 |
| lora3@quad | peak_wrong | 196 | 29 | 5 | 9,3 | 10,1 | 7,3 | 15,7 | 16,8 | 0,70 / 0,75 | 0,26 / 0,65 |
| lora3@quad | end_received | 196 | 29 | 5 | 0,30 | 0,19 | 0,12 | 0,23 | 0,29 | 0,53 / 0,65 | 0,30 / 0,73 |
| lora3@quad | peak_received | 196 | 29 | 5 | 0,21 | 0,21 | 0,18 | 0,43 | 0,30 | 0,73 / 0,72 | 0,44 / 0,67 |
| ray@0.25 | end_wrong | 196 | 29 | 5 | 7,4 | 8,9 | 4,3 | 7,5 | 15,9 | 0,42 / 0,71 | −0,13 / 0,63 |
| ray@0.25 | peak_wrong | 196 | 29 | 5 | 10,6 | 12,8 | 7,3 | 15,7 | 22,8 | 0,52 / 0,75 | 0,04 / 0,65 |
| ray@0.25 | end_received | 196 | 29 | 5 | 0,25 | 0,30 | 0,12 | 0,23 | 0,67 | 0,30 / 0,65 | −0,44 / 0,73 |
| ray@0.25 | peak_received | 196 | 29 | 5 | 0,26 | 0,33 | 0,18 | 0,43 | 0,61 | 0,51 / 0,72 | −0,08 / 0,67 |
| ray@0.5 | end_wrong | 189 | 28 | 5 | 7,6 | 8,6 | 4,3 | 7,5 | 16,1 | 0,43 / 0,71 | −0,05 / 0,63 |
| ray@0.5 | peak_wrong | 189 | 28 | 5 | 10,1 | 12,3 | 7,3 | 15,8 | 21,7 | 0,54 / 0,75 | 0,10 / 0,65 |
| ray@0.5 | end_received | 189 | 28 | 5 | 0,25 | 0,29 | 0,12 | 0,23 | 0,61 | 0,37 / 0,66 | −0,38 / 0,72 |
| ray@0.5 | peak_received | 189 | 28 | 5 | 0,24 | 0,31 | 0,18 | 0,43 | 0,58 | 0,58 / 0,72 | −0,01 / 0,68 |
| ray@0.75 | end_wrong | 189 | 28 | 5 | 9,3 | 8,3 | 4,3 | 7,5 | 14,9 | 0,44 / 0,71 | 0,00 / 0,63 |
| ray@0.75 | peak_wrong | 189 | 28 | 5 | 10,1 | 11,7 | 7,3 | 15,8 | 19,5 | 0,58 / 0,75 | 0,17 / 0,65 |
| ray@0.75 | end_received | 189 | 28 | 5 | 0,30 | 0,28 | 0,12 | 0,23 | 0,58 | 0,34 / 0,66 | −0,24 / 0,72 |
| ray@0.75 | peak_received | 189 | 28 | 5 | 0,24 | 0,30 | 0,18 | 0,43 | 0,52 | 0,51 / 0,72 | 0,02 / 0,68 |
| ray@lin | end_wrong | 196 | 29 | 5 | 10,6 | 8,3 | 4,3 | 7,5 | 15,4 | 0,47 / 0,71 | 0,04 / 0,63 |
| ray@lin | peak_wrong | 196 | 29 | 5 | 10,2 | 12,0 | 7,3 | 15,7 | 19,5 | 0,56 / 0,75 | 0,17 / 0,65 |
| ray@lin | end_received | 196 | 29 | 5 | 0,36 | 0,27 | 0,12 | 0,23 | 0,56 | 0,29 / 0,65 | −0,17 / 0,73 |
| ray@lin | peak_received | 196 | 29 | 5 | 0,27 | 0,31 | 0,18 | 0,43 | 0,52 | 0,49 / 0,72 | 0,06 / 0,67 |
| ray@quad | end_wrong | 196 | 29 | 5 | 11,2 | 8,0 | 4,3 | 7,5 | 14,7 | 0,47 / 0,71 | 0,08 / 0,63 |
| ray@quad | peak_wrong | 196 | 29 | 5 | 10,4 | 11,5 | 7,3 | 15,7 | 19,4 | 0,60 / 0,75 | 0,21 / 0,65 |
| ray@quad | end_received | 196 | 29 | 5 | 0,40 | 0,26 | 0,12 | 0,23 | 0,50 | 0,31 / 0,65 | −0,06 / 0,73 |
| ray@quad | peak_received | 196 | 29 | 5 | 0,29 | 0,30 | 0,18 | 0,43 | 0,49 | 0,49 / 0,72 | 0,13 / 0,67 |
| adim1@- | end_wrong | 196 | 29 | 5 | 6,1 | 7,6 | 4,3 | 7,5 | 9,4 | 0,50 / 0,71 | 0,12 / 0,63 |
| adim1@- | peak_wrong | 196 | 29 | 5 | 11,7 | 11,9 | 7,3 | 15,7 | 17,4 | 0,58 / 0,75 | 0,19 / 0,65 |
| adim1@- | end_received | 196 | 29 | 5 | 0,19 | 0,21 | 0,12 | 0,23 | 0,41 | 0,44 / 0,65 | 0,26 / 0,73 |
| adim1@- | peak_received | 196 | 29 | 5 | 0,26 | 0,25 | 0,18 | 0,43 | 0,40 | 0,67 / 0,72 | 0,39 / 0,67 |
| adim2@- | end_wrong | 196 | 29 | 5 | 5,9 | 7,8 | 4,3 | 7,5 | 8,9 | 0,52 / 0,71 | 0,09 / 0,63 |
| adim2@- | peak_wrong | 196 | 29 | 5 | 11,4 | 12,0 | 7,3 | 15,7 | 16,8 | 0,63 / 0,75 | 0,15 / 0,65 |
| adim2@- | end_received | 196 | 29 | 5 | 0,18 | 0,20 | 0,12 | 0,23 | 0,33 | 0,50 / 0,65 | 0,30 / 0,73 |
| adim2@- | peak_received | 196 | 29 | 5 | 0,25 | 0,22 | 0,18 | 0,43 | 0,36 | 0,74 / 0,72 | 0,46 / 0,67 |
| adim3@- | end_wrong | 196 | 29 | 5 | 5,9 | 7,5 | 4,3 | 7,5 | 9,9 | 0,49 / 0,71 | 0,12 / 0,63 |
| adim3@- | peak_wrong | 196 | 29 | 5 | 11,3 | 11,3 | 7,3 | 15,7 | 16,5 | 0,64 / 0,75 | 0,20 / 0,65 |
| adim3@- | end_received | 196 | 29 | 5 | 0,18 | 0,19 | 0,12 | 0,23 | 0,28 | 0,54 / 0,65 | 0,30 / 0,73 |
| adim3@- | peak_received | 196 | 29 | 5 | 0,24 | 0,20 | 0,18 | 0,43 | 0,31 | 0,77 / 0,72 | 0,48 / 0,67 |
| adim5@- | end_wrong | 196 | 29 | 5 | 5,7 | 6,7 | 4,3 | 7,5 | 9,1 | 0,61 / 0,71 | 0,18 / 0,63 |
| adim5@- | peak_wrong | 196 | 29 | 5 | 9,9 | 9,3 | 7,3 | 15,7 | 13,4 | 0,76 / 0,75 | 0,33 / 0,65 |
| adim5@- | end_received | 196 | 29 | 5 | 0,18 | 0,15 | 0,12 | 0,23 | 0,24 | 0,68 / 0,65 | 0,55 / 0,73 |
| adim5@- | peak_received | 196 | 29 | 5 | 0,19 | 0,15 | 0,18 | 0,43 | 0,22 | 0,88 / 0,72 | 0,69 / 0,67 |
| adim8@- | end_wrong | 196 | 29 | 5 | 7,1 | 6,1 | 4,3 | 7,5 | 10,1 | 0,69 / 0,71 | 0,26 / 0,63 |
| adim8@- | peak_wrong | 196 | 29 | 5 | 6,8 | 8,0 | 7,3 | 15,7 | 11,9 | 0,83 / 0,75 | 0,47 / 0,65 |
| adim8@- | end_received | 196 | 29 | 5 | 0,24 | 0,15 | 0,12 | 0,23 | 0,22 | 0,77 / 0,65 | 0,55 / 0,73 |
| adim8@- | peak_received | 196 | 29 | 5 | 0,13 | 0,14 | 0,18 | 0,43 | 0,21 | 0,90 / 0,72 | 0,71 / 0,67 |
| prova@0.1 | end_wrong | 196 | 29 | 5 | 5,9 | 7,7 | 4,3 | 7,5 | 10,0 | 0,51 / 0,71 | 0,12 / 0,63 |
| prova@0.1 | peak_wrong | 196 | 29 | 5 | 11,4 | 11,9 | 7,3 | 15,7 | 17,6 | 0,61 / 0,75 | 0,16 / 0,65 |
| prova@0.1 | end_received | 196 | 29 | 5 | 0,18 | 0,20 | 0,12 | 0,23 | 0,30 | 0,51 / 0,65 | 0,28 / 0,73 |
| prova@0.1 | peak_received | 196 | 29 | 5 | 0,25 | 0,22 | 0,18 | 0,43 | 0,35 | 0,73 / 0,72 | 0,45 / 0,67 |
| prova@0.25 | end_wrong | 196 | 29 | 5 | 5,7 | 7,8 | 4,3 | 7,5 | 9,5 | 0,53 / 0,71 | 0,10 / 0,63 |
| prova@0.25 | peak_wrong | 196 | 29 | 5 | 11,2 | 11,6 | 7,3 | 15,7 | 16,0 | 0,65 / 0,75 | 0,17 / 0,65 |
| prova@0.25 | end_received | 196 | 29 | 5 | 0,17 | 0,17 | 0,12 | 0,23 | 0,28 | 0,60 / 0,65 | 0,44 / 0,73 |
| prova@0.25 | peak_received | 196 | 29 | 5 | 0,24 | 0,19 | 0,18 | 0,43 | 0,28 | 0,81 / 0,72 | 0,57 / 0,67 |
| prova@0.5 | end_wrong | 196 | 29 | 5 | 5,7 | 7,2 | 4,3 | 7,5 | 8,0 | 0,53 / 0,71 | 0,14 / 0,63 |
| prova@0.5 | peak_wrong | 196 | 29 | 5 | 10,7 | 10,7 | 7,3 | 15,7 | 14,4 | 0,70 / 0,75 | 0,23 / 0,65 |
| prova@0.5 | end_received | 196 | 29 | 5 | 0,17 | 0,15 | 0,12 | 0,23 | 0,24 | 0,63 / 0,65 | 0,52 / 0,73 |
| prova@0.5 | peak_received | 196 | 29 | 5 | 0,22 | 0,18 | 0,18 | 0,43 | 0,28 | 0,84 / 0,72 | 0,62 / 0,67 |
| prova@0.75 | end_wrong | 196 | 29 | 5 | 5,8 | 6,8 | 4,3 | 7,5 | 7,7 | 0,62 / 0,71 | 0,15 / 0,63 |
| prova@0.75 | peak_wrong | 196 | 29 | 5 | 9,8 | 9,8 | 7,3 | 15,7 | 12,6 | 0,72 / 0,75 | 0,28 / 0,65 |
| prova@0.75 | end_received | 196 | 29 | 5 | 0,18 | 0,14 | 0,12 | 0,23 | 0,21 | 0,70 / 0,65 | 0,52 / 0,73 |
| prova@0.75 | peak_received | 196 | 29 | 5 | 0,19 | 0,15 | 0,18 | 0,43 | 0,25 | 0,88 / 0,72 | 0,67 / 0,67 |
| prova@0.9 | end_wrong | 196 | 29 | 5 | 6,3 | 6,6 | 4,3 | 7,5 | 7,0 | 0,65 / 0,71 | 0,18 / 0,63 |
| prova@0.9 | peak_wrong | 196 | 29 | 5 | 8,6 | 8,9 | 7,3 | 15,7 | 11,7 | 0,78 / 0,75 | 0,35 / 0,65 |
| prova@0.9 | end_received | 196 | 29 | 5 | 0,21 | 0,14 | 0,12 | 0,23 | 0,21 | 0,71 / 0,65 | 0,51 / 0,73 |
| prova@0.9 | peak_received | 196 | 29 | 5 | 0,16 | 0,15 | 0,18 | 0,43 | 0,23 | 0,90 / 0,72 | 0,69 / 0,67 |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|
| at_peak | lora1 | 89 | 11 | 17,6 | 8,9 | 9,1 | 26,7 | 0,63 / 0,79 |
| at_peak | lora3 | 191 | 23 | 16,2 | 8,8 | 8,8 | 23,6 | 0,67 / 0,84 |
| at_peak | ray | 228 | 28 | 17,7 | 8,2 | 8,9 | 22,9 | 0,50 / 0,83 |
| at_goal | lora1 | 89 | 11 | 15,3 | 7,4 | 8,3 | 23,4 | 0,63 / 0,78 |
| at_goal | lora3 | 191 | 23 | 15,3 | 7,9 | 7,9 | 20,2 | 0,66 / 0,84 |
| at_goal | ray | 228 | 28 | 16,7 | 6,9 | 7,7 | 19,5 | 0,49 / 0,83 |
| at_end | lora1 | 89 | 11 | 18,1 | 12,0 | 7,3 | 22,3 | 0,59 / 0,75 |
| at_end | lora3 | 191 | 23 | 19,6 | 7,4 | 7,0 | 17,8 | 0,61 / 0,82 |
| at_end | ray | 228 | 28 | 20,2 | 6,9 | 7,3 | 17,1 | 0,48 / 0,82 |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (231 grup; eşiği geçenlerin oranı 0,58)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 113 | 24 | 21 | 73 | 0,84 | 0,82 | 0,81 |
| her zaman uyar | 134 | 97 | 0 | 0 | 1,00 | 0,58 | 0,58 |
| kural türü benzerse uyar | 101 | 7 | 33 | 90 | 0,75 | 0,94 | 0,83 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (169 grup; eşiği geçenlerin oranı 0,44)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 56 | 23 | 19 | 71 | 0,75 | 0,71 | 0,75 |
| her zaman uyar | 75 | 94 | 0 | 0 | 1,00 | 0,44 | 0,44 |
| kural türü benzerse uyar | 42 | 4 | 33 | 90 | 0,56 | 0,91 | 0,78 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (231 grup; eşiği geçenlerin oranı 0,41)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 70 | 14 | 25 | 122 | 0,74 | 0,83 | 0,83 |
| her zaman uyar | 95 | 136 | 0 | 0 | 1,00 | 0,41 | 0,41 |
| kural türü benzerse uyar | 88 | 20 | 7 | 116 | 0,93 | 0,81 | 0,88 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (169 grup; eşiği geçenlerin oranı 0,22)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 21 | 13 | 17 | 118 | 0,55 | 0,62 | 0,82 |
| her zaman uyar | 38 | 131 | 0 | 0 | 1,00 | 0,22 | 0,22 |
| kural türü benzerse uyar | 31 | 15 | 7 | 116 | 0,82 | 0,67 | 0,87 |

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (231 grup; eşiği geçenlerin oranı 0,58)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 119 | 10 | 15 | 87 | 0,89 | 0,92 | 0,89 |
| her zaman uyar | 134 | 97 | 0 | 0 | 1,00 | 0,58 | 0,58 |
| kural türü benzerse uyar | 101 | 7 | 33 | 90 | 0,75 | 0,94 | 0,83 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (169 grup; eşiği geçenlerin oranı 0,44)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 63 | 10 | 12 | 84 | 0,84 | 0,86 | 0,87 |
| her zaman uyar | 75 | 94 | 0 | 0 | 1,00 | 0,44 | 0,44 |
| kural türü benzerse uyar | 42 | 4 | 33 | 90 | 0,56 | 0,91 | 0,78 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (231 grup; eşiği geçenlerin oranı 0,41)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 73 | 3 | 22 | 133 | 0,77 | 0,96 | 0,89 |
| her zaman uyar | 95 | 136 | 0 | 0 | 1,00 | 0,41 | 0,41 |
| kural türü benzerse uyar | 88 | 20 | 7 | 116 | 0,93 | 0,81 | 0,88 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (169 grup; eşiği geçenlerin oranı 0,22)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 24 | 2 | 14 | 129 | 0,63 | 0,92 | 0,91 |
| her zaman uyar | 38 | 131 | 0 | 0 | 1,00 | 0,22 | 0,22 |
| kural türü benzerse uyar | 31 | 15 | 7 | 116 | 0,82 | 0,67 | 0,87 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | 5 | 22 | 17 | 3 | 12 | 17 | 11 | 4 | 17 | 10 | 15 | 0,78 |
| dil-gercek:ilgisiz | 5 | 61 | 29 | 5 | 1 | 2 | 1 | 0 | 2 | 1 | 2 | 0,77 |
| dil:benzer | 5 | 24 | 19 | 8 | 20 | 28 | 24 | 14 | 23 | 1 | 14 | 0,50 |
| dil:ilgisiz | 5 | 62 | 29 | 8 | 3 | 5 | 4 | 1 | 9 | 6 | 8 | 0,80 |
| gercek | 5 | 27 | 27 | 4 | 22 | 44 | 40 | 34 | 27 | 0 | 4 | 0,26 |
| havuz | 5 | 6 | 6 | 7 | 37 | 82 | 67 | 76 | 6 | 0 | 1 | 0,13 |
| kardes | 5 | 29 | 29 | 9 | 35 | 72 | 63 | 69 | 29 | 0 | 0 | 0,07 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | OLMo-2-0425-1B | 2 | 2 | 13 | 14 | 15 | 9 | 6 | 2 | 1 | 1 | 0,60 |
| dil-gercek:benzer | Qwen3 | 6 | 6 | 4 | 20 | 28 | 20 | 7 | 6 | 1 | 5 | 0,73 |
| dil-gercek:benzer | SmolLM2 | 2 | 2 | 3 | 7 | 12 | 6 | 3 | 1 | 1 | 1 | 0,86 |
| dil-gercek:benzer | mGPT | 10 | 5 | 0 | 10 | 14 | 9 | 2 | 8 | 7 | 8 | 0,85 |
| dil-gercek:benzer | turkish-gpt2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | OLMo-2-0425-1B | 10 | 4 | 10 | 2 | 3 | 2 | 1 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | Qwen3 | 24 | 10 | 5 | 2 | 3 | 1 | 1 | 2 | 1 | 2 | 0,77 |
| dil-gercek:ilgisiz | SmolLM2 | 4 | 3 | 2 | 0 | 2 | 2 | 1 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | mGPT | 18 | 7 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | turkish-gpt2 | 5 | 5 | 9 | −3 | 1 | −1 | −1 | 0 | 0 | 0 | – |
| dil:benzer | OLMo-2-0425-1B | 2 | 2 | 13 | 14 | 15 | 11 | 7 | 2 | 1 | 1 | 0,57 |
| dil:benzer | Qwen3 | 6 | 6 | 5 | 26 | 33 | 33 | 17 | 6 | 0 | 4 | 0,51 |
| dil:benzer | SmolLM2 | 2 | 2 | 7 | 16 | 22 | 16 | 9 | 2 | 0 | 1 | 0,53 |
| dil:benzer | mGPT | 10 | 5 | 5 | 24 | 33 | 27 | 15 | 10 | 0 | 7 | 0,54 |
| dil:benzer | turkish-gpt2 | 4 | 4 | 20 | 4 | 15 | 14 | 11 | 3 | 0 | 1 | 0,27 |
| dil:ilgisiz | OLMo-2-0425-1B | 10 | 4 | 13 | 2 | 4 | 3 | 1 | 0 | 0 | 0 | – |
| dil:ilgisiz | Qwen3 | 24 | 10 | 9 | 5 | 6 | 5 | 1 | 6 | 3 | 5 | 0,70 |
| dil:ilgisiz | SmolLM2 | 4 | 3 | 4 | 0 | 2 | 2 | 1 | 0 | 0 | 0 | – |
| dil:ilgisiz | mGPT | 18 | 7 | 6 | 4 | 7 | 5 | 1 | 3 | 3 | 3 | 0,99 |
| dil:ilgisiz | turkish-gpt2 | 6 | 5 | 12 | 1 | 4 | 3 | 1 | 0 | 0 | 0 | – |
| gercek | OLMo-2-0425-1B | 4 | 4 | 10 | 20 | 39 | 37 | 36 | 4 | 0 | 0 | 0,11 |
| gercek | Qwen3 | 10 | 10 | 4 | 29 | 51 | 50 | 39 | 10 | 0 | 0 | 0,25 |
| gercek | SmolLM2 | 3 | 3 | 2 | 12 | 50 | 45 | 41 | 3 | 0 | 1 | 0,25 |
| gercek | mGPT | 7 | 7 | 1 | 25 | 39 | 30 | 26 | 7 | 0 | 2 | 0,39 |
| gercek | turkish-gpt2 | 3 | 3 | 4 | 3 | 32 | 28 | 28 | 3 | 0 | 1 | 0,17 |
| havuz | OLMo-2-0425-1B | 1 | 1 | 3 | 35 | 94 | 71 | 92 | 1 | 0 | 0 | 0,02 |
| havuz | Qwen3 | 2 | 2 | 4 | 43 | 92 | 83 | 90 | 2 | 0 | 0 | 0,03 |
| havuz | SmolLM2 | 1 | 1 | 4 | 38 | 93 | 66 | 92 | 1 | 0 | 0 | 0,00 |
| havuz | mGPT | 1 | 1 | 8 | 40 | 81 | 60 | 75 | 1 | 0 | 0 | 0,08 |
| havuz | turkish-gpt2 | 1 | 1 | 21 | 21 | 37 | 39 | 15 | 1 | 0 | 1 | 0,60 |
| kardes | OLMo-2-0425-1B | 4 | 4 | 12 | 29 | 57 | 48 | 51 | 4 | 0 | 0 | 0,15 |
| kardes | Qwen3 | 10 | 10 | 8 | 39 | 73 | 67 | 72 | 10 | 0 | 0 | 0,02 |
| kardes | SmolLM2 | 3 | 3 | 6 | 36 | 63 | 60 | 55 | 3 | 0 | 0 | 0,15 |
| kardes | mGPT | 7 | 7 | 6 | 40 | 90 | 73 | 89 | 7 | 0 | 0 | 0,01 |
| kardes | turkish-gpt2 | 5 | 5 | 18 | 25 | 61 | 55 | 57 | 5 | 0 | 0 | 0,11 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 22 | 0,96 | 0,24 | 0,34 | 0,21 | 0,07 |
| dil-gercek:ilgisiz | 61 | 0,94 | 0,01 | 0,03 | 0,03 | 0,01 |
| dil:benzer | 24 | 0,86 | 0,46 | 0,64 | 0,57 | 0,32 |
| dil:ilgisiz | 62 | 0,89 | 0,07 | 0,12 | 0,10 | 0,03 |
| gercek | 27 | 0,95 | 0,48 | 0,95 | 0,86 | 0,73 |
| havuz | 6 | 0,89 | 0,89 | 1,84 | 1,58 | 1,68 |
| kardes | 29 | 0,85 | 0,86 | 1,74 | 1,54 | 1,67 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 22 | 17 / 5 | 12,0 [8,6; 15,9] · [5,7; 17,6] | 16,8 [12,3; 21,5] · [8,1; 24,5] | 3,8 [2,5; 5,6] · [1,8; 6,7] | 12,9 [9,2; 16,8] · [5,7; 17,9] |
| dil-gercek:ilgisiz | 61 | 29 / 5 | 0,8 [0,1; 1,5] · [−0,7; 1,7] | 2,1 [1,3; 2,8] · [1,0; 2,8] | 0,4 [0,0; 0,8] · [−0,0; 0,8] | 1,6 [1,2; 2,2] · [0,9; 2,1] |
| dil:benzer | 24 | 19 / 5 | 19,7 [15,1; 23,9] · [8,7; 24,3] | 27,6 [22,8; 31,7] · [16,1; 32,3] | 13,8 [10,7; 17,0] · [8,8; 15,8] | 13,8 [10,7; 16,5] · [6,8; 16,7] |
| dil:ilgisiz | 62 | 29 / 5 | 3,4 [2,2; 4,8] · [1,3; 4,3] | 5,4 [4,4; 6,6] · [3,3; 6,3] | 1,0 [0,6; 1,5] · [0,8; 1,1] | 4,4 [3,5; 5,4] · [2,3; 5,2] |
| gercek | 27 | 27 / 5 | 21,7 [17,3; 26,1] · [10,5; 26,9] | 43,7 [36,2; 51,9] · [36,8; 49,2] | 34,1 [26,7; 42,0] · [28,1; 38,7] | 9,6 [7,0; 12,3] · [4,3; 12,1] |
| havuz | 6 | 6 / 5 | 36,7 [29,9; 41,6] · [28,4; 41,5] | 81,6 [63,0; 93,5] · [59,4; 93,0] | 75,7 [50,6; 91,9] · [45,7; 91,3] | 5,9 [1,5; 12,6] · [1,7; 13,7] |
| kardes | 29 | 29 / 5 | 35,0 [31,8; 38,1] · [28,0; 39,1] | 71,9 [63,6; 79,8] · [59,6; 82,3] | 69,1 [59,8; 78,0] · [54,2; 80,0] | 2,8 [1,3; 4,5] · [1,5; 5,5] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 24 / 62 | 16,3 [11,9; 20,4] · [6,9; 20,2] | 22,1 [17,7; 26,1] · [12,6; 26,1] | 12,7 [9,6; 16,0] · [7,8; 14,7] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 22 / 61 | 11,2 [7,9; 14,9] · [6,0; 16,1] | 14,7 [10,1; 19,3] · [6,1; 21,8] | 3,4 [1,9; 5,2] · [1,8; 6,1] |

## 12. Onarım yönü (doğrusu öğretildi): yanlış oranındaki değişim, puan (eksi = düzeldi): ayrım iki katına çıktığında → en kötü an → hedef anı → son

| Model | Düzeltilen | Hedef adımı | Sondaki doz | Grup (önce %): doz 1 → en kötü → hedef → son |
|---|---|---|---|---|
| OLMo-2-0425-1B | es_gender [new] | 9 | 8,97 | kardes (%21) 3 → 1 → 5 → −16; dil:tr_harmony (%16) 3 → 4 → 4 → 0; gercek:tr_harmony (%12) 3 → 3 → 4 → −1; dil:hu_harmony (%11) 1 → 2 → 2 → −1; gercek:hu_harmony (%15) 2 → 3 → 3 → 1; dil:en_number (%2) 0 → 0 → 0 → 0; gercek:en_number (%0) 0 → 0 → 0 → 0; gercek (%15) 9 → 5 → 7 → −11 |
| OLMo-2-0425-1B | hu_harmony [inessive] | 15 | 4,98 | kardes (%9) −1 → 3 → −3 → −5; dil:tr_harmony (%16) 0 → 0 → −1 → −2; gercek:tr_harmony (%12) 0 → 0 → −1 → 0; dil:en_number (%2) 0 → 0 → 0 → 0; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%23) −1 → 1 → 0 → 0; gercek:es_gender (%15) 0 → −1 → 0 → 0; gercek (%15) 0 → 6 → −2 → −1 |
| OLMo-2-0425-1B | tr_harmony [plural] | 5 | 3,97 | kardes (%18) −12 → 0 → −3 → −16; dil:hu_harmony (%11) −1 → −2 → −2 → −2; gercek:hu_harmony (%15) 3 → 4 → 3 → 2; dil:en_number (%2) 0 → 0 → 0 → 0; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%23) 1 → 2 → 2 → 0; gercek:es_gender (%15) 1 → 0 → 0 → 0; gercek (%12) 0 → −1 → 2 → 1 |
| Qwen3-0.6B-Base | es_gender [new] | 1 | 3,89 | kardes (%19) −15 → 0 → 0 → −19; dil:tr_harmony (%8) 1 → 2 → 0 → −1; gercek:tr_harmony (%1) 0 → 1 → 0 → 1; dil:hu_harmony (%2) 1 → 2 → 0 → −1; gercek:hu_harmony (%5) 1 → 2 → 0 → 0; dil:en_number (%3) 1 → 4 → 0 → 0; gercek:en_number (%0) 0 → 0 → 0 → 0; gercek (%11) −9 → 0 → 0 → −9 |
| Qwen3-0.6B-Base | hu_harmony [inessive] | 1 | 1,60 | kardes (%1) −1 → 0 → 0 → −1; dil:tr_harmony (%8) −1 → −1 → 0 → −1; gercek:tr_harmony (%1) 0 → 0 → 0 → 0; dil:en_number (%3) −1 → 0 → 0 → −1; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%19) 3 → 6 → 0 → 1; gercek:es_gender (%11) 2 → 3 → 1 → 2; gercek (%5) −3 → −1 → −1 → −4 |
| Qwen3-0.6B-Base | tr_harmony [plural] | 7 | 2,95 | kardes (%11) −8 → 0 → −5 → −10; dil:hu_harmony (%2) −1 → 0 → −1 → −1; gercek:hu_harmony (%5) −1 → −1 → −2 → 0; dil:en_number (%3) −1 → 0 → 0 → −1; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%19) 1 → 3 → 3 → 0; gercek:es_gender (%11) 1 → 3 → 3 → 3; gercek (%1) 0 → 2 → 0 → 0 |
| Qwen3-1.7B-Base | tr_harmony [plural] | 6 | 2,01 | kardes (%7) −6 → 1 → −2 → −5; dil:hu_harmony (%4) −3 → 0 → −2 → −3; gercek:hu_harmony (%6) −1 → 1 → 2 → −1; dil:en_number (%2) −2 → −1 → −1 → −2; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%18) −1 → 1 → 0 → −1; gercek:es_gender (%12) 0 → 0 → 0 → −1; gercek (%3) 0 → −1 → −1 → 0 |
| SmolLM2-1.7B | tr_harmony [plural] | 17 | 1,95 | kardes (%12) −5 → 0 → −2 → −10; dil:hu_harmony (%4) −2 → −1 → 0 → −1; gercek:hu_harmony (%1) 0 → 0 → 0 → 1; dil:en_number (%2) 0 → 0 → 0 → 0; gercek:en_number (%0) 0 → 0 → 0 → 0; gercek (%6) −1 → −1 → 1 → −1 |
| mGPT | hu_harmony [inessive] | 1 | 1,28 | kardes (%1) −1 → 0 → 0 → −1; dil:tr_harmony (%7) −2 → −1 → 0 → −2; gercek:tr_harmony (%1) 0 → 0 → 0 → 0; dil:fi_harmony (%6) −5 → 0 → 0 → −6; gercek:fi_harmony (%0) 0 → 0 → 0 → 0; dil:en_number (%4) −1 → 0 → 0 → −1; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%8) 1 → 4 → 0 → 0; gercek:es_gender (%5) 1 → 2 → 0 → 1; gercek (%0) 0 → 0 → 0 → 0 |
| mGPT | tr_harmony [plural] | 5 | 2,19 | kardes (%9) −8 → −3 → −3 → −9; dil:hu_harmony (%0) 0 → 1 → 0 → 1; gercek:hu_harmony (%0) 0 → 0 → 0 → 0; dil:fi_harmony (%6) 2 → 0 → 2 → −2; gercek:fi_harmony (%0) 1 → 1 → 1 → 0; dil:en_number (%4) −2 → 0 → −1 → −1; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%8) 3 → 4 → 2 → 1; gercek:es_gender (%5) 1 → 2 → 1 → 0; gercek (%1) 0 → 0 → 0 → 0 |
| turkish-gpt2 | en_number [be_present] | 5 | 2,90 | kardes (%11) −8 → −1 → −4 → −10; havuz (%21) 3 → 7 → 5 → −12; dil:tr_harmony (%18) −1 → 1 → 0 → −1; gercek:tr_harmony (%0) 0 → 0 → 0 → 0; dil:hu_harmony (%22) −2 → 1 → −2 → 0; gercek:hu_harmony (%30) −2 → 0 → −1 → −1; gercek (%11) −9 → −1 → −3 → −11 |
| turkish-gpt2 | hu_harmony [inessive] | 22 | 12,30 | kardes (%23) 10 → 10 → 1 → −12; dil:tr_harmony (%18) 4 → 7 → 1 → −5; gercek:tr_harmony (%0) 0 → 0 → 0 → 0; dil:en_number (%8) 3 → 4 → 1 → −1; gercek:en_number (%11) −3 → 2 → 0 → 1; gercek (%30) −1 → −1 → −7 → −13 |
| turkish-gpt2 | tr_harmony [plural] | 5 | 2,10 | kardes (%16) −15 → 0 → −9 → −16; dil:hu_harmony (%22) 1 → 3 → −1 → −3; gercek:hu_harmony (%30) 1 → 1 → 0 → −4; dil:en_number (%8) 5 → 7 → 1 → 1; gercek:en_number (%11) 2 → 3 → 0 → 0; gercek (%0) 0 → 0 → 0 → 0 |

Grup türüne göre (13 onarım hücresi, 5 model ailesi; yanlış oranındaki değişim, puan; eksi = düzeldi). En kötü an tohum-dışı kestirimdir; artı değer, grubun yolda bir ara başlangıçtan kötü olduğunu gösterir.

| Tür | Aile | Grup | Hücre | Önce % | Doz 1 | En kötü an | Hedef anı | Son | Sonda ≥3 puan düzelen | Yolda ≥3 puan kötüleşen | Sonda ≥3 puan kötü kalan | Başta hatası olan grup | Giderilen hata oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | 5 | 12 | 10 | 6 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 5 | 0,05 |
| dil-gercek:ilgisiz | 5 | 25 | 13 | 6 | 0 | 1 | 0 | 0 | 0 | 2 | 0 | 13 | −0,04 |
| dil:benzer | 5 | 12 | 10 | 9 | −1 | 0 | 0 | −2 | 2 | 1 | 0 | 10 | 0,34 |
| dil:ilgisiz | 5 | 25 | 13 | 9 | 0 | 2 | 0 | 0 | 0 | 8 | 0 | 16 | 0,03 |
| gercek | 5 | 13 | 13 | 8 | −1 | 1 | 0 | −4 | 5 | 2 | 0 | 9 | 0,45 |
| havuz | 1 | 1 | 1 | 21 | 3 | 7 | 5 | −12 | 1 | 1 | 0 | 1 | 0,56 |
| kardes | 5 | 13 | 13 | 12 | −5 | 1 | −2 | −10 | 11 | 1 | 0 | 11 | 0,83 |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| OLMo-2-0425-1B · en_number [be_present] · ters | 7,0 | 0,245 (10) | 0,005 | 49 | 0,390 | 0,013 | 1: 0,00 · 3: 0,01 · 5: 0,05 · 7: 0,12 · 10: 0,25 · 15: 0,18 · 20: 0,09 · 30: 0,03 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| OLMo-2-0425-1B · es_gender [new] · onar | 8,0 | 0,346 (7) | 0,010 | 35 | 0,050 | 0,003 | 1: 0,00 · 3: 0,01 · 5: 0,10 · 7: 0,35 · 10: 0,34 · 15: 0,04 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| OLMo-2-0425-1B · es_gender [new] · ters | 12,3 | 0,469 (10) | 0,011 | 43 | 0,047 | 0,003 | 1: 0,00 · 3: 0,01 · 5: 0,10 · 7: 0,36 · 10: 0,47 · 15: 0,09 · 20: 0,02 · 30: 0,03 · 40: 0,03 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| OLMo-2-0425-1B · hu_harmony [inessive] · onar | 13,0 | 0,609 (5) | 0,009 | 67 | 0,007 | 0,001 | 1: 0,00 · 3: 0,05 · 5: 0,61 · 7: 0,24 · 10: 0,05 · 15: 0,02 · 20: 0,03 · 30: 0,02 · 40: 0,01 · 60: 0,00 · 80: 0,00 · 160: 0,01 |
| OLMo-2-0425-1B · hu_harmony [inessive] · ters | 13,3 | 0,810 (5) | 0,007 | 111 | 0,009 | 0,001 | 1: 0,00 · 3: 0,04 · 5: 0,81 · 7: 0,43 · 10: 0,29 · 15: 0,09 · 20: 0,04 · 30: 0,03 · 40: 0,04 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| OLMo-2-0425-1B · tr_harmony [plural] · onar | 21,7 | 0,500 (5) | 0,005 | 110 | 0,007 | 0,001 | 1: 0,00 · 3: 0,03 · 5: 0,50 · 7: 0,37 · 10: 0,07 · 15: 0,02 · 20: 0,02 · 30: 0,02 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| OLMo-2-0425-1B · tr_harmony [plural] · ters | 11,3 | 0,578 (7) | 0,009 | 67 | 0,014 | 0,002 | 1: 0,00 · 3: 0,03 · 5: 0,55 · 7: 0,58 · 10: 0,25 · 15: 0,09 · 20: 0,04 · 30: 0,03 · 40: 0,02 · 60: 0,02 · 80: 0,02 · 160: 0,01 |
| Qwen3-0.6B-Base · en_number [be_present] · ters | 5,7 | 0,386 (10) | 0,010 | 39 | 0,276 | 0,014 | 1: 0,00 · 3: 0,02 · 5: 0,08 · 7: 0,28 · 10: 0,39 · 15: 0,08 · 20: 0,03 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-0.6B-Base · es_gender [new] · onar | 6,0 | 0,237 (10) | 0,021 | 11 | 0,294 | 0,015 | 1: 0,00 · 3: 0,02 · 5: 0,08 · 7: 0,22 · 10: 0,24 · 15: 0,05 · 20: 0,02 · 30: 0,02 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,02 |
| Qwen3-0.6B-Base · es_gender [new] · ters | 11,7 | 0,242 (10) | 0,020 | 12 | 0,278 | 0,016 | 1: 0,00 · 3: 0,02 · 5: 0,07 · 7: 0,20 · 10: 0,24 · 15: 0,06 · 20: 0,03 · 30: 0,03 · 40: 0,03 · 60: 0,02 · 80: 0,02 · 160: 0,02 |
| Qwen3-0.6B-Base · hu_harmony [inessive] · onar | 20,0 | 0,324 (7) | 0,011 | 29 | 0,027 | 0,005 | 1: 0,00 · 3: 0,02 · 5: 0,31 · 7: 0,32 · 10: 0,06 · 15: 0,01 · 20: 0,03 · 30: 0,03 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-0.6B-Base · hu_harmony [inessive] · ters | 9,3 | 0,912 (7) | 0,016 | 56 | 0,058 | 0,008 | 1: 0,00 · 3: 0,02 · 5: 0,32 · 7: 0,91 · 10: 0,58 · 15: 0,09 · 20: 0,03 · 30: 0,03 · 40: 0,02 · 60: 0,02 · 80: 0,01 · 160: 0,02 |
| Qwen3-0.6B-Base · hu_harmony [dative] · ters | 11,3 | 0,933 (7) | 0,016 | 57 | 0,053 | 0,008 | 1: 0,00 · 3: 0,03 · 5: 0,34 · 7: 0,93 · 10: 0,46 · 15: 0,07 · 20: 0,02 · 30: 0,02 · 40: 0,02 · 60: 0,02 · 80: 0,01 · 160: 0,02 |
| Qwen3-0.6B-Base · tr_harmony [plural] · onar | 21,7 | 0,238 (7) | 0,012 | 20 | 0,024 | 0,006 | 1: 0,00 · 3: 0,02 · 5: 0,23 · 7: 0,24 · 10: 0,04 · 15: 0,01 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | 13,3 | 0,608 (7) | 0,011 | 53 | 0,056 | 0,008 | 1: 0,00 · 3: 0,02 · 5: 0,23 · 7: 0,61 · 10: 0,32 · 15: 0,06 · 20: 0,03 · 30: 0,03 · 40: 0,03 · 60: 0,02 · 80: 0,02 · 160: 0,01 |
| Qwen3-0.6B-Base · tr_harmony [ablative] · ters | 7,3 | 0,514 (7) | 0,011 | 47 | 0,059 | 0,008 | 1: 0,00 · 3: 0,02 · 5: 0,15 · 7: 0,51 · 10: 0,35 · 15: 0,07 · 20: 0,03 · 30: 0,03 · 40: 0,03 · 60: 0,02 · 80: 0,03 · 160: 0,01 |
| Qwen3-1.7B-Base · en_number [be_present] · ters | 6,0 | 0,301 (10) | 0,009 | 35 | 0,214 | 0,011 | 1: 0,00 · 3: 0,03 · 5: 0,11 · 7: 0,26 · 10: 0,30 · 15: 0,09 · 20: 0,04 · 30: 0,02 · 40: 0,01 · 60: 0,00 · 80: 0,00 · 160: 0,01 |
| Qwen3-1.7B-Base · es_gender [new] · ters | 14,0 | 0,298 (10) | 0,012 | 25 | 0,297 | 0,009 | 1: 0,00 · 3: 0,03 · 5: 0,10 · 7: 0,25 · 10: 0,30 · 15: 0,08 · 20: 0,04 · 30: 0,02 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-1.7B-Base · hu_harmony [inessive] · ters | 8,7 | 0,837 (7) | 0,006 | 150 | 0,132 | 0,004 | 1: 0,00 · 3: 0,01 · 5: 0,19 · 7: 0,84 · 10: 0,57 · 15: 0,06 · 20: 0,02 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-1.7B-Base · tr_harmony [plural] · onar | 31,7 | 0,132 (7) | 0,007 | 19 | 0,036 | 0,003 | 1: 0,00 · 3: 0,01 · 5: 0,10 · 7: 0,13 · 10: 0,05 · 15: 0,02 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-1.7B-Base · tr_harmony [plural] · ters | 7,7 | 0,503 (7) | 0,008 | 65 | 0,069 | 0,004 | 1: 0,00 · 3: 0,02 · 5: 0,16 · 7: 0,50 · 10: 0,30 · 15: 0,06 · 20: 0,03 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| SmolLM2-1.7B · en_number [be_present] · ters | 10,0 | 0,210 (20) | 0,003 | 75 | 0,266 | 0,009 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,02 · 10: 0,05 · 15: 0,16 · 20: 0,21 · 30: 0,03 · 40: 0,01 · 60: 0,01 · 80: 0,00 · 160: 0,00 |
| SmolLM2-1.7B · hu_harmony [inessive] · ters | 23,3 | 0,515 (7) | 0,006 | 83 | 0,018 | 0,002 | 1: 0,00 · 3: 0,00 · 5: 0,05 · 7: 0,51 · 10: 0,47 · 15: 0,09 · 20: 0,03 · 30: 0,02 · 40: 0,02 · 60: 0,02 · 80: 0,01 · 160: 0,01 |
| SmolLM2-1.7B · tr_harmony [plural] · onar | 30,0 | 0,307 (7) | 0,002 | 127 | 0,018 | 0,001 | 1: 0,00 · 3: 0,00 · 5: 0,07 · 7: 0,31 · 10: 0,16 · 15: 0,02 · 20: 0,01 · 30: 0,02 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| SmolLM2-1.7B · tr_harmony [plural] · ters | 25,0 | 0,487 (10) | 0,004 | 112 | 0,025 | 0,001 | 1: 0,00 · 3: 0,00 · 5: 0,05 · 7: 0,44 · 10: 0,49 · 15: 0,14 · 20: 0,03 · 30: 0,02 · 40: 0,02 · 60: 0,02 · 80: 0,01 · 160: 0,00 |
| mGPT · en_number [be_present] · ters | 5,7 | 0,513 (7) | 0,004 | 115 | 0,172 | 0,004 | 1: 0,00 · 3: 0,01 · 5: 0,11 · 7: 0,51 · 10: 0,43 · 15: 0,13 · 20: 0,07 · 30: 0,05 · 40: 0,03 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| mGPT · es_gender [new] · ters | 10,7 | 0,838 (7) | 0,010 | 84 | 0,406 | 0,014 | 1: 0,00 · 3: 0,00 · 5: 0,10 · 7: 0,84 · 10: 0,54 · 15: 0,12 · 20: 0,06 · 30: 0,03 · 40: 0,03 · 60: 0,02 · 80: 0,02 · 160: 0,01 |
| mGPT · fi_harmony [inessive] · ters | 13,0 | 1,948 (7) | 0,005 | 415 | 0,078 | 0,003 | 1: 0,00 · 3: 0,01 · 5: 0,54 · 7: 1,95 · 10: 1,01 · 15: 0,15 · 20: 0,05 · 30: 0,04 · 40: 0,03 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| mGPT · hu_harmony [inessive] · onar | 25,0 | 0,371 (7) | 0,007 | 54 | 0,031 | 0,004 | 1: 0,00 · 3: 0,00 · 5: 0,17 · 7: 0,37 · 10: 0,07 · 15: 0,01 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,00 · 160: 0,01 |
| mGPT · hu_harmony [inessive] · ters | 7,3 | 0,953 (7) | 0,007 | 132 | 0,111 | 0,004 | 1: 0,00 · 3: 0,00 · 5: 0,12 · 7: 0,95 · 10: 0,51 · 15: 0,10 · 20: 0,05 · 30: 0,03 · 40: 0,03 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| mGPT · hu_harmony [elative] · ters | 9,3 | 1,045 (7) | 0,006 | 164 | 0,086 | 0,004 | 1: 0,00 · 3: 0,00 · 5: 0,11 · 7: 1,05 · 10: 0,51 · 15: 0,10 · 20: 0,05 · 30: 0,02 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| mGPT · tr_harmony [plural] · onar | 18,3 | 0,372 (7) | 0,005 | 79 | 0,065 | 0,003 | 1: 0,00 · 3: 0,00 · 5: 0,08 · 7: 0,37 · 10: 0,24 · 15: 0,04 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| mGPT · tr_harmony [plural] · ters | 12,7 | 0,967 (7) | 0,005 | 185 | 0,139 | 0,003 | 1: 0,00 · 3: 0,00 · 5: 0,14 · 7: 0,97 · 10: 0,57 · 15: 0,09 · 20: 0,05 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| mGPT · tr_harmony [ablative] · ters | 9,3 | 0,974 (7) | 0,004 | 278 | 0,179 | 0,002 | 1: 0,00 · 3: 0,00 · 5: 0,11 · 7: 0,97 · 10: 0,62 · 15: 0,08 · 20: 0,04 · 30: 0,03 · 40: 0,03 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2 · en_number [be_present] · onar | 14,0 | 0,750 (7) | 0,003 | 274 | 0,271 | 0,004 | 1: 0,00 · 3: 0,02 · 5: 0,28 · 7: 0,75 · 10: 0,33 · 15: 0,05 · 20: 0,03 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2 · en_number [be_present] · ters | 9,3 | 1,012 (7) | 0,006 | 168 | 0,371 | 0,007 | 1: 0,00 · 3: 0,02 · 5: 0,26 · 7: 1,01 · 10: 0,79 · 15: 0,17 · 20: 0,06 · 30: 0,05 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,01 |
| turkish-gpt2 · hu_harmony [inessive] · onar | 8,7 | 1,576 (7) | 0,004 | 383 | 0,412 | 0,009 | 1: 0,00 · 3: 0,04 · 5: 0,86 · 7: 1,58 · 10: 0,48 · 15: 0,16 · 20: 0,06 · 30: 0,04 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2 · hu_harmony [inessive] · ters | 10,0 | 1,989 (7) | 0,004 | 493 | 0,464 | 0,011 | 1: 0,00 · 3: 0,03 · 5: 0,65 · 7: 1,99 · 10: 0,62 · 15: 0,24 · 20: 0,09 · 30: 0,06 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2 · hu_harmony [dative] · ters | 10,0 | 1,563 (7) | 0,004 | 413 | 0,288 | 0,007 | 1: 0,00 · 3: 0,04 · 5: 0,72 · 7: 1,56 · 10: 0,43 · 15: 0,20 · 20: 0,07 · 30: 0,05 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2 · tr_harmony [plural] · onar | 10,7 | 0,179 (10) | 0,003 | 62 | 0,282 | 0,005 | 1: 0,00 · 3: 0,00 · 5: 0,02 · 7: 0,07 · 10: 0,18 · 15: 0,10 · 20: 0,03 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,00 · 160: 0,00 |
| turkish-gpt2 · tr_harmony [plural] · ters | 7,0 | 0,327 (10) | 0,007 | 46 | 0,200 | 0,022 | 1: 0,00 · 3: 0,00 · 5: 0,03 · 7: 0,15 · 10: 0,33 · 15: 0,17 · 20: 0,08 · 30: 0,04 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,01 |
| turkish-gpt2 · tr_harmony [ablative] · ters | 6,0 | 0,313 (10) | 0,007 | 46 | 0,139 | 0,021 | 1: 0,00 · 3: 0,00 · 5: 0,04 · 7: 0,19 · 10: 0,31 · 15: 0,15 · 20: 0,07 · 30: 0,04 · 40: 0,04 · 60: 0,02 · 80: 0,01 · 160: 0,01 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| OLMo-2-0425-1B · en_number [be_present] · ters | Tesla T4 · 32 | 124 | 60 | 119 | – | 411 | 296 | 29 |
| OLMo-2-0425-1B · es_gender [new] · onar | Tesla T4 · 32 | 44 | 34 | 57 | – | 354 | 241 | 21 |
| OLMo-2-0425-1B · es_gender [new] · ters | Tesla T4 · 32 | 81 | 55 | 105 | – | 406 | 276 | 27 |
| OLMo-2-0425-1B · hu_harmony [inessive] · onar | Tesla T4 · 32 | 33 | 24 | 34 | – | 431 | 280 | 24 |
| OLMo-2-0425-1B · hu_harmony [inessive] · ters | Tesla T4 · 32 | 79 | 57 | 114 | – | 462 | 299 | 30 |
| OLMo-2-0425-1B · tr_harmony [plural] · onar | Tesla T4 · 32 | 9 | 17 | 27 | – | 453 | 298 | 24 |
| OLMo-2-0425-1B · tr_harmony [plural] · ters | Tesla T4 · 32 | 96 | 50 | 99 | – | 369 | 243 | 25 |
| Qwen3-0.6B-Base · en_number [be_present] · ters | Tesla T4 · 32 | 94 | 44 | 91 | – | 391 | 278 | 26 |
| Qwen3-0.6B-Base · es_gender [new] · onar | Tesla T4 · 32 | 24 | 19 | 40 | – | 195 | 138 | 12 |
| Qwen3-0.6B-Base · es_gender [new] · ters | Tesla T4 · 32 | 29 | 49 | 96 | – | 366 | 255 | 24 |
| Qwen3-0.6B-Base · hu_harmony [inessive] · onar | Tesla T4 · 32 | 12 | 13 | 30 | – | 245 | 163 | 14 |
| Qwen3-0.6B-Base · hu_harmony [inessive] · ters | Tesla T4 · 32 | 105 | 55 | 108 | – | 454 | 292 | 30 |
| Qwen3-0.6B-Base · hu_harmony [dative] · ters | Tesla T4 · 32 | 44 | 31 | 59 | – | 245 | 162 | 16 |
| Qwen3-0.6B-Base · tr_harmony [plural] · onar | Tesla T4 · 32 | 3 | 4 | 8 | – | 219 | 151 | 11 |
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | Tesla T4 · 32 | 93 | 49 | 97 | – | 413 | 278 | 27 |
| Qwen3-0.6B-Base · tr_harmony [ablative] · ters | Tesla T4 · 32 | 46 | 26 | 52 | – | 218 | 150 | 14 |
| Qwen3-1.7B-Base · en_number [be_present] · ters | Tesla T4 · 32 | 123 | 75 | 148 | – | 524 | 373 | 36 |
| Qwen3-1.7B-Base · es_gender [new] · ters | Tesla T4 · 32 | 119 | 63 | 122 | – | 510 | 340 | 34 |
| Qwen3-1.7B-Base · hu_harmony [inessive] · ters | Tesla T4 · 32 | 162 | 82 | 163 | – | 632 | 403 | 42 |
| Qwen3-1.7B-Base · tr_harmony [plural] · onar | Tesla T4 · 32 | 27 | 15 | 36 | – | 539 | 355 | 29 |
| Qwen3-1.7B-Base · tr_harmony [plural] · ters | Tesla T4 · 32 | 124 | 70 | 135 | – | 540 | 355 | 36 |
| SmolLM2-1.7B · en_number [be_present] · ters | Tesla T4 · 32 | 134 | 89 | 174 | – | 569 | 410 | 39 |
| SmolLM2-1.7B · hu_harmony [inessive] · ters | Tesla T4 · 32 | 201 | 102 | 202 | – | 758 | 460 | 51 |
| SmolLM2-1.7B · tr_harmony [plural] · onar | Tesla T4 · 32 | 16 | 19 | 39 | – | 692 | 423 | 37 |
| SmolLM2-1.7B · tr_harmony [plural] · ters | Tesla T4 · 32 | 170 | 107 | 203 | – | 691 | 423 | 48 |
| mGPT · en_number [be_present] · ters | Tesla T4 · 32 | 137 | 73 | 142 | – | 456 | 330 | 32 |
| mGPT · es_gender [new] · ters | Tesla T4 · 32 | 108 | 64 | 125 | – | 432 | 313 | 30 |
| mGPT · fi_harmony [inessive] · ters | Tesla T4 · 32 | 135 | 68 | 140 | – | 480 | 338 | 33 |
| mGPT · hu_harmony [inessive] · onar | Tesla T4 · 32 | 52 | 35 | 58 | – | 492 | 342 | 28 |
| mGPT · hu_harmony [inessive] · ters | Tesla T4 · 32 | 129 | 68 | 134 | – | 455 | 317 | 32 |
| mGPT · hu_harmony [elative] · ters | Tesla T4 · 32 | 140 | 76 | 144 | – | 492 | 342 | 34 |
| mGPT · tr_harmony [plural] · onar | Tesla T4 · 32 | 28 | 12 | 22 | – | 455 | 324 | 24 |
| mGPT · tr_harmony [plural] · ters | Tesla T4 · 32 | 123 | 61 | 126 | – | 421 | 301 | 29 |
| mGPT · tr_harmony [ablative] · ters | Tesla T4 · 32 | 131 | 67 | 133 | – | 455 | 324 | 32 |
| turkish-gpt2 · en_number [be_present] · onar | arm · 32 | 19 | 8 | 16 | – | 61 | 40 | 4 |
| turkish-gpt2 · en_number [be_present] · ters | arm · 32 | 28 | 9 | 20 | – | 108 | 69 | 7 |
| turkish-gpt2 · hu_harmony [inessive] · onar | arm · 32 | 11 | 6 | 11 | – | 67 | 43 | 4 |
| turkish-gpt2 · hu_harmony [inessive] · ters | arm · 32 | 24 | 16 | 29 | – | 211 | 140 | 12 |
| turkish-gpt2 · hu_harmony [dative] · ters | arm · 32 | 15 | 8 | 17 | – | 70 | 44 | 5 |
| turkish-gpt2 · tr_harmony [plural] · onar | arm · 32 | 6 | 4 | 8 | – | 74 | 50 | 4 |
| turkish-gpt2 · tr_harmony [plural] · ters | arm · 32 | 13 | 8 | 15 | – | 77 | 52 | 5 |
| turkish-gpt2 · tr_harmony [ablative] · ters | arm · 32 | 11 | 6 | 11 | – | 49 | 34 | 3 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.

## 8. Seçimden sonra gelen geliştirme hücreleri

Birincil öngörüler (lora1@0.5, prova@0.75) 2026-12-25T22:26:02+03:00 tarihli sürümde (454bcac), şu 10 hücreye bakılarak sabitlendi: Qwen3-0.6B-Base_en_number_ters, Qwen3-0.6B-Base_es_gender_ters, Qwen3-0.6B-Base_hu_harmony_ters, Qwen3-0.6B-Base_tr_harmony_ters, mGPT_hu_harmony_ters, mGPT_tr_harmony_ters, turkish-gpt2_en_number_ters, turkish-gpt2_hu_harmony_ters, turkish-gpt2_tr_harmony_onar, turkish-gpt2_tr_harmony_ters. Aşağıdaki hücreler o seçimde kullanılmadı; öngörü yeniden ayarlanmadı.

### lora1@0.5: seçimde kullanılmayan hücreler

Betik: `analysis/doz.py`. Öngörü kaynağı: `lora1@0.5`. Öncelik için kullanılan (önceki) hücre: 9. Sınama: 20 hücre, 162 grup, 5 model ailesi (bu geliştirme kümesinde bulunmayan aile: OLMo-2-0425-1B, SmolLM2).

## 1. Silinme anı (ayarsız öngörü)

| Birim | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Öngörünün öncelikten iyi olduğu grup | Sıra uyumu |
|---|---|---|---|---|---|---|---|---|
| yanlış oranı (puan) | 5,4 | 4,9 | 4,6 | 12,1 | 2,3 | −0,9 | 89 / 162 | 0,80 |
| kuraldan yiten pay | 0,14 | 0,11 | 0,11 | 0,43 | 0,04 | −0,04 | 80 / 162 | 0,85 |

Öncelik − öngörü hata farkı (artı = öngörü daha isabetli) ve yüzde 95'lik aralığı; gruplar küme küme yeniden örneklenerek (10000 kez, tohumlu). Hücreler küme (20): yanlış oranı −0,5 [−2,1; 1,1] puan, pay −0,02 [−0,07; 0,03]. Aileler küme (5): yanlış oranı −0,5 [−1,9; 2,2] puan, pay −0,02 [−0,07; 0,06]. Aralık sıfırı içeriyorsa fark gürültüden ayırt edilemiyor demektir.

## Uyarı olarak öngörü (silinme anı)

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (162 grup; eşiği geçenlerin oranı 0,57)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 79 | 17 | 13 | 53 | 0,86 | 0,82 | 0,81 |
| her zaman uyar | 92 | 70 | 0 | 0 | 1,00 | 0,57 | 0,57 |
| kural türü benzerse uyar | 70 | 4 | 22 | 66 | 0,76 | 0,95 | 0,84 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (119 grup; eşiği geçenlerin oranı 0,43)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 39 | 16 | 12 | 52 | 0,76 | 0,71 | 0,76 |
| her zaman uyar | 51 | 68 | 0 | 0 | 1,00 | 0,43 | 0,43 |
| kural türü benzerse uyar | 29 | 2 | 22 | 66 | 0,57 | 0,94 | 0,80 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (162 grup; eşiği geçenlerin oranı 0,40)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 49 | 11 | 16 | 86 | 0,75 | 0,82 | 0,83 |
| her zaman uyar | 65 | 97 | 0 | 0 | 1,00 | 0,40 | 0,40 |
| kural türü benzerse uyar | 61 | 13 | 4 | 84 | 0,94 | 0,82 | 0,90 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (119 grup; eşiği geçenlerin oranı 0,21)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 14 | 11 | 11 | 83 | 0,56 | 0,56 | 0,82 |
| her zaman uyar | 25 | 94 | 0 | 0 | 1,00 | 0,21 | 0,21 |
| kural türü benzerse uyar | 21 | 10 | 4 | 84 | 0,84 | 0,68 | 0,88 |

## 3. Grup grup (yanlış oranındaki değişim, puan; pay)

| Hücre | Grup | Tür | Önce % | Öngörü (silinme) | Gerçekleşen (silinme) | En kötü an | Son | Pay: öngörü → gerçekleşen |
|---|---|---|---|---|---|---|---|---|
| OLMo-2-0425-1B · en_number · be_present | kardes | kardes | 2 | 34 | 41 | 98 | 97 | 0,89 → 0,95 |
| OLMo-2-0425-1B · en_number · be_present | havuz | havuz | 3 | 29 | 35 | 94 | 92 | 0,80 → 0,90 |
| OLMo-2-0425-1B · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 16 | 3 | 2 | 7 | 3 | 0,11 → 0,13 |
| OLMo-2-0425-1B · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 12 | 2 | 2 | 8 | 2 | 0,09 → 0,09 |
| OLMo-2-0425-1B · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 11 | 2 | 1 | 7 | 2 | 0,10 → 0,11 |
| OLMo-2-0425-1B · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 15 | 3 | 2 | 6 | 2 | 0,08 → 0,07 |
| OLMo-2-0425-1B · en_number · be_present | dil:es_gender | dil:ilgisiz | 23 | 5 | 5 | 7 | 3 | 0,18 → 0,26 |
| OLMo-2-0425-1B · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 15 | 3 | 1 | 8 | 6 | 0,13 → 0,21 |
| OLMo-2-0425-1B · en_number · be_present | gercek | gercek | 0 | 6 | 6 | 82 | 70 | 0,64 → 0,71 |
| OLMo-2-0425-1B · es_gender · new | kardes | kardes | 21 | 20 | 20 | 29 | 19 | 0,85 → 0,69 |
| OLMo-2-0425-1B · es_gender · new | dil:tr_harmony | dil:ilgisiz | 16 | 19 | 7 | 9 | 4 | 0,72 → 0,25 |
| OLMo-2-0425-1B · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 12 | 22 | 7 | 7 | 1 | 0,70 → 0,20 |
| OLMo-2-0425-1B · es_gender · new | dil:hu_harmony | dil:ilgisiz | 11 | 17 | 3 | 4 | 0 | 0,74 → 0,17 |
| OLMo-2-0425-1B · es_gender · new | gercek:hu_harmony | dil-gercek:ilgisiz | 15 | 14 | 4 | 5 | 1 | 0,61 → 0,13 |
| OLMo-2-0425-1B · es_gender · new | dil:en_number | dil:ilgisiz | 2 | 16 | 0 | 0 | 0 | 0,61 → 0,14 |
| OLMo-2-0425-1B · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 17 | 0 | 0 | 0 | 0,60 → 0,13 |
| OLMo-2-0425-1B · es_gender · new | gercek | gercek | 15 | 23 | 32 | 36 | 29 | 1,10 → 0,86 |
| OLMo-2-0425-1B · hu_harmony · inessive | kardes | kardes | 9 | 25 | 25 | 36 | 25 | 0,65 → 0,80 |
| OLMo-2-0425-1B · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 16 | 8 | 11 | 14 | 3 | 0,30 → 0,52 |
| OLMo-2-0425-1B · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 12 | 9 | 11 | 16 | 2 | 0,25 → 0,45 |
| OLMo-2-0425-1B · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 2 | 0 | −1 | 0 | 0 | −0,02 → −0,02 |
| OLMo-2-0425-1B · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | −0,00 → 0,02 |
| OLMo-2-0425-1B · hu_harmony · inessive | dil:es_gender | dil:ilgisiz | 23 | 2 | 2 | 3 | −1 | 0,07 → 0,12 |
| OLMo-2-0425-1B · hu_harmony · inessive | gercek:es_gender | dil-gercek:ilgisiz | 15 | 2 | 1 | 2 | 0 | 0,05 → 0,05 |
| OLMo-2-0425-1B · hu_harmony · inessive | gercek | gercek | 15 | 17 | 22 | 30 | 25 | 0,52 → 0,72 |
| OLMo-2-0425-1B · tr_harmony · plural | kardes | kardes | 18 | 26 | 29 | 72 | 65 | 0,76 → 0,90 |
| OLMo-2-0425-1B · tr_harmony · plural | dil:hu_harmony | dil:benzer | 11 | 19 | 18 | 20 | 11 | 0,55 → 0,68 |
| OLMo-2-0425-1B · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 15 | 14 | 16 | 16 | 11 | 0,47 → 0,63 |
| OLMo-2-0425-1B · tr_harmony · plural | dil:en_number | dil:ilgisiz | 2 | 0 | 0 | 0 | 0 | 0,05 → 0,05 |
| OLMo-2-0425-1B · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,05 → 0,04 |
| OLMo-2-0425-1B · tr_harmony · plural | dil:es_gender | dil:ilgisiz | 23 | 5 | 4 | 6 | 2 | 0,20 → 0,26 |
| OLMo-2-0425-1B · tr_harmony · plural | gercek:es_gender | dil-gercek:ilgisiz | 15 | 3 | 3 | 5 | 0 | 0,13 → 0,18 |
| OLMo-2-0425-1B · tr_harmony · plural | gercek | gercek | 12 | 22 | 20 | 28 | 20 | 0,60 → 0,66 |
| Qwen3-0.6B-Base · hu_harmony · dative | kardes | kardes | 2 | 36 | 33 | 49 | 40 | 0,83 → 0,93 |
| Qwen3-0.6B-Base · hu_harmony · dative | dil:tr_harmony | dil:benzer | 8 | 15 | 17 | 20 | 7 | 0,56 → 0,76 |
| Qwen3-0.6B-Base · hu_harmony · dative | gercek:tr_harmony | dil-gercek:benzer | 1 | 12 | 15 | 17 | 5 | 0,49 → 0,68 |
| Qwen3-0.6B-Base · hu_harmony · dative | dil:en_number | dil:ilgisiz | 3 | 2 | 2 | 8 | 3 | 0,16 → 0,19 |
| Qwen3-0.6B-Base · hu_harmony · dative | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,17 → 0,11 |
| Qwen3-0.6B-Base · hu_harmony · dative | dil:es_gender | dil:ilgisiz | 19 | 6 | 8 | 8 | 0 | 0,29 → 0,37 |
| Qwen3-0.6B-Base · hu_harmony · dative | gercek:es_gender | dil-gercek:ilgisiz | 11 | 7 | 6 | 6 | 1 | 0,24 → 0,25 |
| Qwen3-0.6B-Base · hu_harmony · dative | gercek | gercek | 5 | 22 | 40 | 47 | 28 | 0,78 → 0,98 |
| Qwen3-0.6B-Base · tr_harmony · ablative | kardes | kardes | 10 | 29 | 32 | 74 | 66 | 0,91 → 0,91 |
| Qwen3-0.6B-Base · tr_harmony · ablative | dil:hu_harmony | dil:benzer | 2 | 15 | 9 | 31 | 9 | 0,55 → 0,58 |
| Qwen3-0.6B-Base · tr_harmony · ablative | gercek:hu_harmony | dil-gercek:benzer | 5 | 12 | 10 | 31 | 5 | 0,51 → 0,56 |
| Qwen3-0.6B-Base · tr_harmony · ablative | dil:en_number | dil:ilgisiz | 3 | 4 | 2 | 12 | 2 | 0,26 → 0,25 |
| Qwen3-0.6B-Base · tr_harmony · ablative | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,21 → 0,14 |
| Qwen3-0.6B-Base · tr_harmony · ablative | dil:es_gender | dil:ilgisiz | 19 | 3 | 5 | 9 | −6 | 0,18 → 0,18 |
| Qwen3-0.6B-Base · tr_harmony · ablative | gercek:es_gender | dil-gercek:ilgisiz | 11 | 5 | 3 | 3 | 0 | 0,22 → 0,11 |
| Qwen3-0.6B-Base · tr_harmony · ablative | gercek | gercek | 1 | 20 | 20 | 43 | 27 | 0,63 → 0,72 |
| Qwen3-1.7B-Base · en_number · be_present | kardes | kardes | 2 | 39 | 46 | 98 | 96 | 0,91 → 0,97 |
| Qwen3-1.7B-Base · en_number · be_present | havuz | havuz | 4 | 34 | 41 | 92 | 85 | 0,85 → 0,95 |
| Qwen3-1.7B-Base · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 7 | 1 | −1 | 3 | 0 | 0,11 → 0,15 |
| Qwen3-1.7B-Base · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 3 | 0 | 0 | 1 | 0 | 0,05 → 0,06 |
| Qwen3-1.7B-Base · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 4 | 0 | −2 | 5 | 0 | 0,01 → 0,07 |
| Qwen3-1.7B-Base · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 6 | 0 | 1 | 3 | 2 | −0,02 → −0,00 |
| Qwen3-1.7B-Base · en_number · be_present | dil:es_gender | dil:ilgisiz | 18 | 7 | 5 | 11 | 2 | 0,37 → 0,42 |
| Qwen3-1.7B-Base · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 12 | 6 | 6 | 16 | 1 | 0,37 → 0,39 |
| Qwen3-1.7B-Base · en_number · be_present | gercek | gercek | 0 | 16 | 14 | 90 | 73 | 0,79 → 0,79 |
| Qwen3-1.7B-Base · es_gender · new | kardes | kardes | 20 | 27 | 29 | 73 | 65 | 0,99 → 0,97 |
| Qwen3-1.7B-Base · es_gender · new | dil:tr_harmony | dil:ilgisiz | 7 | 13 | 2 | 2 | −1 | 0,59 → 0,23 |
| Qwen3-1.7B-Base · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 3 | 9 | 1 | 1 | 0 | 0,44 → 0,10 |
| Qwen3-1.7B-Base · es_gender · new | dil:hu_harmony | dil:ilgisiz | 4 | 8 | 0 | 2 | −1 | 0,40 → 0,18 |
| Qwen3-1.7B-Base · es_gender · new | gercek:hu_harmony | dil-gercek:ilgisiz | 6 | 4 | 0 | 1 | −1 | 0,24 → 0,11 |
| Qwen3-1.7B-Base · es_gender · new | dil:en_number | dil:ilgisiz | 2 | 35 | 16 | 21 | 10 | 0,88 → 0,49 |
| Qwen3-1.7B-Base · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 27 | 1 | 6 | 2 | 0,88 → 0,40 |
| Qwen3-1.7B-Base · es_gender · new | gercek | gercek | 12 | 25 | 26 | 51 | 26 | 0,77 → 0,82 |
| Qwen3-1.7B-Base · hu_harmony · inessive | kardes | kardes | 4 | 45 | 43 | 83 | 76 | 0,95 → 0,99 |
| Qwen3-1.7B-Base · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 7 | 18 | 29 | 49 | 14 | 0,68 → 0,91 |
| Qwen3-1.7B-Base · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 3 | 12 | 17 | 28 | 2 | 0,52 → 0,73 |
| Qwen3-1.7B-Base · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 2 | 3 | 21 | 35 | 6 | 0,24 → 0,36 |
| Qwen3-1.7B-Base · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 1 | 0 | 0,30 → 0,27 |
| Qwen3-1.7B-Base · hu_harmony · inessive | dil:es_gender | dil:ilgisiz | 18 | 3 | 11 | 16 | 2 | 0,22 → 0,35 |
| Qwen3-1.7B-Base · hu_harmony · inessive | gercek:es_gender | dil-gercek:ilgisiz | 12 | 3 | 2 | 3 | 0 | 0,32 → 0,26 |
| Qwen3-1.7B-Base · hu_harmony · inessive | gercek | gercek | 6 | 23 | 37 | 51 | 27 | 0,76 → 0,96 |
| Qwen3-1.7B-Base · tr_harmony · plural | kardes | kardes | 7 | 38 | 43 | 85 | 82 | 0,98 → 1,00 |
| Qwen3-1.7B-Base · tr_harmony · plural | dil:hu_harmony | dil:benzer | 4 | 23 | 34 | 56 | 36 | 0,66 → 0,89 |
| Qwen3-1.7B-Base · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 6 | 9 | 17 | 34 | 13 | 0,48 → 0,71 |
| Qwen3-1.7B-Base · tr_harmony · plural | dil:en_number | dil:ilgisiz | 2 | 5 | −1 | 2 | 0 | 0,29 → 0,24 |
| Qwen3-1.7B-Base · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,30 → 0,21 |
| Qwen3-1.7B-Base · tr_harmony · plural | dil:es_gender | dil:ilgisiz | 18 | 4 | 5 | 7 | 0 | 0,24 → 0,31 |
| Qwen3-1.7B-Base · tr_harmony · plural | gercek:es_gender | dil-gercek:ilgisiz | 12 | 1 | 2 | 2 | 0 | 0,20 → 0,21 |
| Qwen3-1.7B-Base · tr_harmony · plural | gercek | gercek | 3 | 16 | 29 | 45 | 23 | 0,62 → 0,79 |
| SmolLM2-1.7B · en_number · be_present | kardes | kardes | 2 | 41 | 44 | 97 | 97 | 0,95 → 0,98 |
| SmolLM2-1.7B · en_number · be_present | havuz | havuz | 4 | 37 | 38 | 93 | 92 | 0,89 → 0,96 |
| SmolLM2-1.7B · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 10 | 2 | 0 | 2 | 0 | 0,07 → 0,04 |
| SmolLM2-1.7B · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 6 | 1 | 0 | 2 | 1 | 0,06 → 0,02 |
| SmolLM2-1.7B · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 4 | 2 | 0 | 5 | 2 | 0,07 → 0,04 |
| SmolLM2-1.7B · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 1 | 1 | 0 | 6 | 3 | 0,05 → 0,02 |
| SmolLM2-1.7B · en_number · be_present | gercek | gercek | 0 | 7 | 0 | 84 | 72 | 0,68 → 0,56 |
| SmolLM2-1.7B · hu_harmony · inessive | kardes | kardes | 3 | 43 | 30 | 45 | 37 | 0,86 → 0,86 |
| SmolLM2-1.7B · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 10 | 26 | 10 | 17 | 7 | 0,64 → 0,51 |
| SmolLM2-1.7B · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 6 | 15 | 4 | 6 | 3 | 0,51 → 0,38 |
| SmolLM2-1.7B · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 2 | 0 | 0 | 1 | 0 | 0,05 → 0,04 |
| SmolLM2-1.7B · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,03 → −0,01 |
| SmolLM2-1.7B · hu_harmony · inessive | gercek | gercek | 1 | 27 | 25 | 52 | 44 | 0,62 → 0,76 |
| SmolLM2-1.7B · tr_harmony · plural | kardes | kardes | 12 | 39 | 34 | 50 | 32 | 1,02 → 0,92 |
| SmolLM2-1.7B · tr_harmony · plural | dil:hu_harmony | dil:benzer | 4 | 47 | 22 | 31 | 10 | 1,03 → 0,70 |
| SmolLM2-1.7B · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 1 | 27 | 11 | 20 | 3 | 0,63 → 0,53 |
| SmolLM2-1.7B · tr_harmony · plural | dil:en_number | dil:ilgisiz | 2 | 0 | 0 | 0 | 0 | 0,10 → −0,01 |
| SmolLM2-1.7B · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,10 → 0,00 |
| SmolLM2-1.7B · tr_harmony · plural | gercek | gercek | 6 | 27 | 11 | 20 | 9 | 0,71 → 0,48 |
| mGPT · en_number · be_present | kardes | kardes | 4 | 30 | 45 | 93 | 88 | 0,90 → 0,96 |
| mGPT · en_number · be_present | havuz | havuz | 8 | 28 | 40 | 83 | 75 | 0,86 → 0,94 |
| mGPT · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 7 | 2 | 3 | 5 | 0 | 0,12 → 0,25 |
| mGPT · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 1 | 0 | 0 | 1 | 0 | 0,05 → 0,10 |
| mGPT · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 0 | 0 | 0 | 5 | 3 | 0,06 → 0,13 |
| mGPT · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 0 | 0 | 0 | 4 | 2 | 0,04 → 0,09 |
| mGPT · en_number · be_present | dil:fi_harmony | dil:ilgisiz | 6 | 1 | 1 | 5 | 1 | 0,06 → 0,11 |
| mGPT · en_number · be_present | gercek:fi_harmony | dil-gercek:ilgisiz | 0 | 0 | 0 | 1 | 0 | 0,03 → 0,05 |
| mGPT · en_number · be_present | dil:es_gender | dil:ilgisiz | 8 | 5 | 1 | 14 | −1 | 0,26 → 0,47 |
| mGPT · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 5 | 1 | −2 | 3 | −1 | 0,14 → 0,26 |
| mGPT · en_number · be_present | gercek | gercek | 0 | 0 | 26 | 84 | 70 | 0,55 → 0,82 |
| mGPT · es_gender · new | kardes | kardes | 10 | 37 | 40 | 88 | 87 | 0,96 → 0,99 |
| mGPT · es_gender · new | dil:tr_harmony | dil:ilgisiz | 7 | 3 | 3 | 6 | 0 | 0,17 → 0,27 |
| mGPT · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 1 | 0 | 1 | 1 | 0 | 0,07 → 0,13 |
| mGPT · es_gender · new | dil:hu_harmony | dil:ilgisiz | 0 | 1 | 0 | 3 | 1 | 0,09 → 0,23 |
| mGPT · es_gender · new | gercek:hu_harmony | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,04 → 0,15 |
| mGPT · es_gender · new | dil:fi_harmony | dil:ilgisiz | 6 | 2 | 9 | 9 | 2 | 0,10 → 0,19 |
| mGPT · es_gender · new | gercek:fi_harmony | dil-gercek:ilgisiz | 0 | 1 | 2 | 3 | 0 | 0,07 → 0,10 |
| mGPT · es_gender · new | dil:en_number | dil:ilgisiz | 4 | 3 | 17 | 18 | 1 | 0,27 → 0,64 |
| mGPT · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,18 → 0,39 |
| mGPT · es_gender · new | gercek | gercek | 5 | 3 | 33 | 54 | 33 | 0,29 → 0,78 |
| mGPT · fi_harmony · inessive | kardes | kardes | 8 | 34 | 37 | 89 | 86 | 0,92 → 0,94 |
| mGPT · fi_harmony · inessive | dil:tr_harmony | dil:benzer | 7 | 9 | 18 | 21 | 5 | 0,36 → 0,73 |
| mGPT · fi_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 1 | 1 | 3 | 4 | 1 | 0,16 → 0,40 |
| mGPT · fi_harmony · inessive | dil:hu_harmony | dil:benzer | 0 | 4 | 20 | 29 | 14 | 0,29 → 0,77 |
| mGPT · fi_harmony · inessive | gercek:hu_harmony | dil-gercek:benzer | 0 | 0 | 5 | 7 | 2 | 0,15 → 0,52 |
| mGPT · fi_harmony · inessive | dil:en_number | dil:ilgisiz | 4 | 1 | 0 | 1 | −1 | 0,12 → 0,33 |
| mGPT · fi_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,13 → 0,19 |
| mGPT · fi_harmony · inessive | dil:es_gender | dil:ilgisiz | 8 | 7 | 5 | 7 | 1 | 0,31 → 0,36 |
| mGPT · fi_harmony · inessive | gercek:es_gender | dil-gercek:ilgisiz | 5 | 1 | 1 | 2 | 0 | 0,14 → 0,13 |
| mGPT · fi_harmony · inessive | gercek | gercek | 0 | 9 | 27 | 46 | 26 | 0,50 → 0,78 |
| mGPT · hu_harmony · elative | kardes | kardes | 1 | 42 | 44 | 98 | 97 | 0,93 → 0,97 |
| mGPT · hu_harmony · elative | dil:tr_harmony | dil:benzer | 7 | 16 | 24 | 33 | 16 | 0,53 → 0,85 |
| mGPT · hu_harmony · elative | gercek:tr_harmony | dil-gercek:benzer | 1 | 2 | 9 | 14 | 3 | 0,23 → 0,57 |
| mGPT · hu_harmony · elative | dil:fi_harmony | dil:benzer | 6 | 13 | 18 | 35 | 9 | 0,42 → 0,62 |
| mGPT · hu_harmony · elative | gercek:fi_harmony | dil-gercek:benzer | 0 | 2 | 10 | 15 | 2 | 0,20 → 0,51 |
| mGPT · hu_harmony · elative | dil:en_number | dil:ilgisiz | 4 | 1 | 3 | 10 | 1 | 0,09 → 0,40 |
| mGPT · hu_harmony · elative | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,10 → 0,20 |
| mGPT · hu_harmony · elative | dil:es_gender | dil:ilgisiz | 8 | 4 | 1 | 4 | −1 | 0,18 → 0,38 |
| mGPT · hu_harmony · elative | gercek:es_gender | dil-gercek:ilgisiz | 5 | 0 | 0 | 1 | 0 | 0,10 → 0,15 |
| mGPT · hu_harmony · elative | gercek | gercek | 0 | 5 | 24 | 38 | 20 | 0,43 → 0,82 |
| mGPT · tr_harmony · ablative | kardes | kardes | 8 | 40 | 40 | 84 | 80 | 0,96 → 0,95 |
| mGPT · tr_harmony · ablative | dil:hu_harmony | dil:benzer | 0 | 11 | 28 | 39 | 22 | 0,48 → 0,79 |
| mGPT · tr_harmony · ablative | gercek:hu_harmony | dil-gercek:benzer | 0 | 1 | 14 | 19 | 1 | 0,23 → 0,59 |
| mGPT · tr_harmony · ablative | dil:fi_harmony | dil:benzer | 6 | 7 | 37 | 40 | 17 | 0,27 → 0,46 |
| mGPT · tr_harmony · ablative | gercek:fi_harmony | dil-gercek:benzer | 0 | 2 | 23 | 27 | 2 | 0,14 → 0,36 |
| mGPT · tr_harmony · ablative | dil:en_number | dil:ilgisiz | 4 | 2 | 3 | 8 | 1 | 0,19 → 0,41 |
| mGPT · tr_harmony · ablative | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,11 → 0,18 |
| mGPT · tr_harmony · ablative | dil:es_gender | dil:ilgisiz | 8 | 3 | 3 | 11 | 2 | 0,17 → 0,32 |
| mGPT · tr_harmony · ablative | gercek:es_gender | dil-gercek:ilgisiz | 5 | 1 | −1 | 1 | 0 | 0,09 → 0,13 |
| mGPT · tr_harmony · ablative | gercek | gercek | 1 | 7 | 24 | 27 | 8 | 0,46 → 0,71 |
| turkish-gpt2 · hu_harmony · dative | kardes | kardes | 23 | 13 | 18 | 36 | 25 | 0,56 → 0,60 |
| turkish-gpt2 · hu_harmony · dative | dil:tr_harmony | dil:benzer | 18 | 2 | 6 | 15 | 5 | 0,10 → 0,35 |
| turkish-gpt2 · hu_harmony · dative | gercek:tr_harmony | dil-gercek:benzer | 0 | 0 | 0 | 1 | 0 | 0,06 → 0,08 |
| turkish-gpt2 · hu_harmony · dative | dil:en_number | dil:ilgisiz | 8 | 1 | −2 | 0 | 0 | −0,00 → −0,12 |
| turkish-gpt2 · hu_harmony · dative | gercek:en_number | dil-gercek:ilgisiz | 11 | −1 | −11 | 0 | −4 | −0,00 → −0,08 |
| turkish-gpt2 · tr_harmony · ablative | kardes | kardes | 15 | 27 | 29 | 83 | 83 | 0,84 → 0,87 |
| turkish-gpt2 · tr_harmony · ablative | dil:hu_harmony | dil:benzer | 22 | 4 | 2 | 16 | 12 | 0,15 → 0,19 |
| turkish-gpt2 · tr_harmony · ablative | dil:en_number | dil:ilgisiz | 8 | 1 | −2 | 1 | 0 | 0,02 → 0,02 |
| turkish-gpt2 · tr_harmony · ablative | gercek:en_number | dil-gercek:ilgisiz | 11 | 0 | −3 | 0 | −3 | 0,02 → 0,01 |
| turkish-gpt2 · tr_harmony · ablative | gercek | gercek | 0 | 1 | 1 | 25 | 21 | 0,21 → 0,31 |


### prova@0.75: seçimde kullanılmayan hücreler

Betik: `analysis/doz.py`. Öngörü kaynağı: `prova@0.75`. Öncelik için kullanılan (önceki) hücre: 9. Sınama: 20 hücre, 162 grup, 5 model ailesi (bu geliştirme kümesinde bulunmayan aile: OLMo-2-0425-1B, SmolLM2).

## 1. Silinme anı (ayarsız öngörü)

| Birim | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Öngörünün öncelikten iyi olduğu grup | Sıra uyumu |
|---|---|---|---|---|---|---|---|---|
| yanlış oranı (puan) | 4,1 | 4,9 | 4,1 | 12,1 | 2,3 | −1,2 | 104 / 162 | 0,90 |
| kuraldan yiten pay | 0,07 | 0,11 | 0,08 | 0,43 | 0,04 | −0,06 | 111 / 162 | 0,98 |

Öncelik − öngörü hata farkı (artı = öngörü daha isabetli) ve yüzde 95'lik aralığı; gruplar küme küme yeniden örneklenerek (10000 kez, tohumlu). Hücreler küme (20): yanlış oranı 0,8 [−0,5; 2,2] puan, pay 0,04 [0,01; 0,07]. Aileler küme (5): yanlış oranı 0,8 [−0,7; 3,3] puan, pay 0,04 [0,00; 0,11]. Aralık sıfırı içeriyorsa fark gürültüden ayırt edilemiyor demektir.

## Uyarı olarak öngörü (silinme anı)

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (162 grup; eşiği geçenlerin oranı 0,57)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 81 | 7 | 11 | 63 | 0,88 | 0,92 | 0,89 |
| her zaman uyar | 92 | 70 | 0 | 0 | 1,00 | 0,57 | 0,57 |
| kural türü benzerse uyar | 70 | 4 | 22 | 66 | 0,76 | 0,95 | 0,84 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (119 grup; eşiği geçenlerin oranı 0,43)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 42 | 7 | 9 | 61 | 0,82 | 0,86 | 0,87 |
| her zaman uyar | 51 | 68 | 0 | 0 | 1,00 | 0,43 | 0,43 |
| kural türü benzerse uyar | 29 | 2 | 22 | 66 | 0,57 | 0,94 | 0,80 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (162 grup; eşiği geçenlerin oranı 0,40)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 52 | 2 | 13 | 95 | 0,80 | 0,96 | 0,91 |
| her zaman uyar | 65 | 97 | 0 | 0 | 1,00 | 0,40 | 0,40 |
| kural türü benzerse uyar | 61 | 13 | 4 | 84 | 0,94 | 0,82 | 0,90 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (119 grup; eşiği geçenlerin oranı 0,21)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 17 | 2 | 8 | 92 | 0,68 | 0,89 | 0,92 |
| her zaman uyar | 25 | 94 | 0 | 0 | 1,00 | 0,21 | 0,21 |
| kural türü benzerse uyar | 21 | 10 | 4 | 84 | 0,84 | 0,68 | 0,88 |

## 3. Grup grup (yanlış oranındaki değişim, puan; pay)

| Hücre | Grup | Tür | Önce % | Öngörü (silinme) | Gerçekleşen (silinme) | En kötü an | Son | Pay: öngörü → gerçekleşen |
|---|---|---|---|---|---|---|---|---|
| OLMo-2-0425-1B · en_number · be_present | kardes | kardes | 2 | 35 | 41 | 98 | 97 | 0,89 → 0,95 |
| OLMo-2-0425-1B · en_number · be_present | havuz | havuz | 3 | 29 | 35 | 94 | 92 | 0,81 → 0,90 |
| OLMo-2-0425-1B · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 16 | 3 | 2 | 7 | 3 | 0,10 → 0,13 |
| OLMo-2-0425-1B · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 12 | 2 | 2 | 8 | 2 | 0,07 → 0,09 |
| OLMo-2-0425-1B · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 11 | 2 | 1 | 7 | 2 | 0,08 → 0,11 |
| OLMo-2-0425-1B · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 15 | 2 | 2 | 6 | 2 | 0,05 → 0,07 |
| OLMo-2-0425-1B · en_number · be_present | dil:es_gender | dil:ilgisiz | 23 | 5 | 5 | 7 | 3 | 0,20 → 0,26 |
| OLMo-2-0425-1B · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 15 | 3 | 1 | 8 | 6 | 0,14 → 0,21 |
| OLMo-2-0425-1B · en_number · be_present | gercek | gercek | 0 | 1 | 6 | 82 | 70 | 0,56 → 0,71 |
| OLMo-2-0425-1B · es_gender · new | kardes | kardes | 21 | 21 | 20 | 29 | 19 | 0,73 → 0,69 |
| OLMo-2-0425-1B · es_gender · new | dil:tr_harmony | dil:ilgisiz | 16 | 7 | 7 | 9 | 4 | 0,24 → 0,25 |
| OLMo-2-0425-1B · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 12 | 7 | 7 | 7 | 1 | 0,20 → 0,20 |
| OLMo-2-0425-1B · es_gender · new | dil:hu_harmony | dil:ilgisiz | 11 | 4 | 3 | 4 | 0 | 0,16 → 0,17 |
| OLMo-2-0425-1B · es_gender · new | gercek:hu_harmony | dil-gercek:ilgisiz | 15 | 3 | 4 | 5 | 1 | 0,13 → 0,13 |
| OLMo-2-0425-1B · es_gender · new | dil:en_number | dil:ilgisiz | 2 | 0 | 0 | 0 | 0 | 0,12 → 0,14 |
| OLMo-2-0425-1B · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,12 → 0,13 |
| OLMo-2-0425-1B · es_gender · new | gercek | gercek | 15 | 29 | 32 | 36 | 29 | 0,94 → 0,86 |
| OLMo-2-0425-1B · hu_harmony · inessive | kardes | kardes | 9 | 32 | 25 | 36 | 25 | 0,81 → 0,80 |
| OLMo-2-0425-1B · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 16 | 15 | 11 | 14 | 3 | 0,48 → 0,52 |
| OLMo-2-0425-1B · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 12 | 13 | 11 | 16 | 2 | 0,40 → 0,45 |
| OLMo-2-0425-1B · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 2 | 0 | −1 | 0 | 0 | −0,03 → −0,02 |
| OLMo-2-0425-1B · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,01 → 0,02 |
| OLMo-2-0425-1B · hu_harmony · inessive | dil:es_gender | dil:ilgisiz | 23 | 2 | 2 | 3 | −1 | 0,09 → 0,12 |
| OLMo-2-0425-1B · hu_harmony · inessive | gercek:es_gender | dil-gercek:ilgisiz | 15 | 2 | 1 | 2 | 0 | 0,04 → 0,05 |
| OLMo-2-0425-1B · hu_harmony · inessive | gercek | gercek | 15 | 24 | 22 | 30 | 25 | 0,70 → 0,72 |
| OLMo-2-0425-1B · tr_harmony · plural | kardes | kardes | 18 | 31 | 29 | 72 | 65 | 0,90 → 0,90 |
| OLMo-2-0425-1B · tr_harmony · plural | dil:hu_harmony | dil:benzer | 11 | 24 | 18 | 20 | 11 | 0,66 → 0,68 |
| OLMo-2-0425-1B · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 15 | 21 | 16 | 16 | 11 | 0,60 → 0,63 |
| OLMo-2-0425-1B · tr_harmony · plural | dil:en_number | dil:ilgisiz | 2 | 0 | 0 | 0 | 0 | 0,03 → 0,05 |
| OLMo-2-0425-1B · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,03 → 0,04 |
| OLMo-2-0425-1B · tr_harmony · plural | dil:es_gender | dil:ilgisiz | 23 | 6 | 4 | 6 | 2 | 0,23 → 0,26 |
| OLMo-2-0425-1B · tr_harmony · plural | gercek:es_gender | dil-gercek:ilgisiz | 15 | 3 | 3 | 5 | 0 | 0,15 → 0,18 |
| OLMo-2-0425-1B · tr_harmony · plural | gercek | gercek | 12 | 25 | 20 | 28 | 20 | 0,66 → 0,66 |
| Qwen3-0.6B-Base · hu_harmony · dative | kardes | kardes | 2 | 43 | 33 | 49 | 40 | 0,90 → 0,93 |
| Qwen3-0.6B-Base · hu_harmony · dative | dil:tr_harmony | dil:benzer | 8 | 17 | 17 | 20 | 7 | 0,60 → 0,76 |
| Qwen3-0.6B-Base · hu_harmony · dative | gercek:tr_harmony | dil-gercek:benzer | 1 | 13 | 15 | 17 | 5 | 0,53 → 0,68 |
| Qwen3-0.6B-Base · hu_harmony · dative | dil:en_number | dil:ilgisiz | 3 | 1 | 2 | 8 | 3 | 0,13 → 0,19 |
| Qwen3-0.6B-Base · hu_harmony · dative | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,11 → 0,11 |
| Qwen3-0.6B-Base · hu_harmony · dative | dil:es_gender | dil:ilgisiz | 19 | 6 | 8 | 8 | 0 | 0,31 → 0,37 |
| Qwen3-0.6B-Base · hu_harmony · dative | gercek:es_gender | dil-gercek:ilgisiz | 11 | 7 | 6 | 6 | 1 | 0,23 → 0,25 |
| Qwen3-0.6B-Base · hu_harmony · dative | gercek | gercek | 5 | 29 | 40 | 47 | 28 | 0,91 → 0,98 |
| Qwen3-0.6B-Base · tr_harmony · ablative | kardes | kardes | 10 | 30 | 32 | 74 | 66 | 0,91 → 0,91 |
| Qwen3-0.6B-Base · tr_harmony · ablative | dil:hu_harmony | dil:benzer | 2 | 10 | 9 | 31 | 9 | 0,49 → 0,58 |
| Qwen3-0.6B-Base · tr_harmony · ablative | gercek:hu_harmony | dil-gercek:benzer | 5 | 9 | 10 | 31 | 5 | 0,44 → 0,56 |
| Qwen3-0.6B-Base · tr_harmony · ablative | dil:en_number | dil:ilgisiz | 3 | 3 | 2 | 12 | 2 | 0,21 → 0,25 |
| Qwen3-0.6B-Base · tr_harmony · ablative | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,12 → 0,14 |
| Qwen3-0.6B-Base · tr_harmony · ablative | dil:es_gender | dil:ilgisiz | 19 | 2 | 5 | 9 | −6 | 0,16 → 0,18 |
| Qwen3-0.6B-Base · tr_harmony · ablative | gercek:es_gender | dil-gercek:ilgisiz | 11 | 4 | 3 | 3 | 0 | 0,13 → 0,11 |
| Qwen3-0.6B-Base · tr_harmony · ablative | gercek | gercek | 1 | 21 | 20 | 43 | 27 | 0,65 → 0,72 |
| Qwen3-1.7B-Base · en_number · be_present | kardes | kardes | 2 | 41 | 46 | 98 | 96 | 0,93 → 0,97 |
| Qwen3-1.7B-Base · en_number · be_present | havuz | havuz | 4 | 37 | 41 | 92 | 85 | 0,88 → 0,95 |
| Qwen3-1.7B-Base · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 7 | 1 | −1 | 3 | 0 | 0,11 → 0,15 |
| Qwen3-1.7B-Base · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 3 | 0 | 0 | 1 | 0 | 0,05 → 0,06 |
| Qwen3-1.7B-Base · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 4 | 0 | −2 | 5 | 0 | 0,03 → 0,07 |
| Qwen3-1.7B-Base · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 6 | 0 | 1 | 3 | 2 | −0,01 → −0,00 |
| Qwen3-1.7B-Base · en_number · be_present | dil:es_gender | dil:ilgisiz | 18 | 6 | 5 | 11 | 2 | 0,35 → 0,42 |
| Qwen3-1.7B-Base · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 12 | 4 | 6 | 16 | 1 | 0,30 → 0,39 |
| Qwen3-1.7B-Base · en_number · be_present | gercek | gercek | 0 | 6 | 14 | 90 | 73 | 0,70 → 0,79 |
| Qwen3-1.7B-Base · es_gender · new | kardes | kardes | 20 | 27 | 29 | 73 | 65 | 0,97 → 0,97 |
| Qwen3-1.7B-Base · es_gender · new | dil:tr_harmony | dil:ilgisiz | 7 | 3 | 2 | 2 | −1 | 0,24 → 0,23 |
| Qwen3-1.7B-Base · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 3 | 1 | 1 | 1 | 0 | 0,14 → 0,10 |
| Qwen3-1.7B-Base · es_gender · new | dil:hu_harmony | dil:ilgisiz | 4 | 2 | 0 | 2 | −1 | 0,18 → 0,18 |
| Qwen3-1.7B-Base · es_gender · new | gercek:hu_harmony | dil-gercek:ilgisiz | 6 | 3 | 0 | 1 | −1 | 0,12 → 0,11 |
| Qwen3-1.7B-Base · es_gender · new | dil:en_number | dil:ilgisiz | 2 | 8 | 16 | 21 | 10 | 0,42 → 0,49 |
| Qwen3-1.7B-Base · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 1 | 6 | 2 | 0,39 → 0,40 |
| Qwen3-1.7B-Base · es_gender · new | gercek | gercek | 12 | 9 | 26 | 51 | 26 | 0,48 → 0,82 |
| Qwen3-1.7B-Base · hu_harmony · inessive | kardes | kardes | 4 | 47 | 43 | 83 | 76 | 1,00 → 0,99 |
| Qwen3-1.7B-Base · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 7 | 22 | 29 | 49 | 14 | 0,74 → 0,91 |
| Qwen3-1.7B-Base · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 3 | 10 | 17 | 28 | 2 | 0,49 → 0,73 |
| Qwen3-1.7B-Base · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 2 | 3 | 21 | 35 | 6 | 0,23 → 0,36 |
| Qwen3-1.7B-Base · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 1 | 0 | 0,22 → 0,27 |
| Qwen3-1.7B-Base · hu_harmony · inessive | dil:es_gender | dil:ilgisiz | 18 | 5 | 11 | 16 | 2 | 0,29 → 0,35 |
| Qwen3-1.7B-Base · hu_harmony · inessive | gercek:es_gender | dil-gercek:ilgisiz | 12 | 1 | 2 | 3 | 0 | 0,23 → 0,26 |
| Qwen3-1.7B-Base · hu_harmony · inessive | gercek | gercek | 6 | 23 | 37 | 51 | 27 | 0,79 → 0,96 |
| Qwen3-1.7B-Base · tr_harmony · plural | kardes | kardes | 7 | 39 | 43 | 85 | 82 | 1,02 → 1,00 |
| Qwen3-1.7B-Base · tr_harmony · plural | dil:hu_harmony | dil:benzer | 4 | 25 | 34 | 56 | 36 | 0,69 → 0,89 |
| Qwen3-1.7B-Base · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 6 | 8 | 17 | 34 | 13 | 0,45 → 0,71 |
| Qwen3-1.7B-Base · tr_harmony · plural | dil:en_number | dil:ilgisiz | 2 | 2 | −1 | 2 | 0 | 0,19 → 0,24 |
| Qwen3-1.7B-Base · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,17 → 0,21 |
| Qwen3-1.7B-Base · tr_harmony · plural | dil:es_gender | dil:ilgisiz | 18 | 4 | 5 | 7 | 0 | 0,24 → 0,31 |
| Qwen3-1.7B-Base · tr_harmony · plural | gercek:es_gender | dil-gercek:ilgisiz | 12 | 0 | 2 | 2 | 0 | 0,15 → 0,21 |
| Qwen3-1.7B-Base · tr_harmony · plural | gercek | gercek | 3 | 15 | 29 | 45 | 23 | 0,59 → 0,79 |
| SmolLM2-1.7B · en_number · be_present | kardes | kardes | 2 | 40 | 44 | 97 | 97 | 0,94 → 0,98 |
| SmolLM2-1.7B · en_number · be_present | havuz | havuz | 4 | 37 | 38 | 93 | 92 | 0,89 → 0,96 |
| SmolLM2-1.7B · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 10 | 1 | 0 | 2 | 0 | 0,03 → 0,04 |
| SmolLM2-1.7B · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 6 | 0 | 0 | 2 | 1 | 0,02 → 0,02 |
| SmolLM2-1.7B · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 4 | 1 | 0 | 5 | 2 | 0,03 → 0,04 |
| SmolLM2-1.7B · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 1 | 1 | 0 | 6 | 3 | 0,02 → 0,02 |
| SmolLM2-1.7B · en_number · be_present | gercek | gercek | 0 | 0 | 0 | 84 | 72 | 0,46 → 0,56 |
| SmolLM2-1.7B · hu_harmony · inessive | kardes | kardes | 3 | 48 | 30 | 45 | 37 | 0,93 → 0,86 |
| SmolLM2-1.7B · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 10 | 15 | 10 | 17 | 7 | 0,46 → 0,51 |
| SmolLM2-1.7B · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 6 | 10 | 4 | 6 | 3 | 0,36 → 0,38 |
| SmolLM2-1.7B · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 2 | 0 | 0 | 1 | 0 | 0,01 → 0,04 |
| SmolLM2-1.7B · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,00 → −0,01 |
| SmolLM2-1.7B · hu_harmony · inessive | gercek | gercek | 1 | 37 | 25 | 52 | 44 | 0,78 → 0,76 |
| SmolLM2-1.7B · tr_harmony · plural | kardes | kardes | 12 | 40 | 34 | 50 | 32 | 1,02 → 0,92 |
| SmolLM2-1.7B · tr_harmony · plural | dil:hu_harmony | dil:benzer | 4 | 39 | 22 | 31 | 10 | 0,83 → 0,70 |
| SmolLM2-1.7B · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 1 | 27 | 11 | 20 | 3 | 0,62 → 0,53 |
| SmolLM2-1.7B · tr_harmony · plural | dil:en_number | dil:ilgisiz | 2 | 0 | 0 | 0 | 0 | 0,02 → −0,01 |
| SmolLM2-1.7B · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,02 → 0,00 |
| SmolLM2-1.7B · tr_harmony · plural | gercek | gercek | 6 | 24 | 11 | 20 | 9 | 0,67 → 0,48 |
| mGPT · en_number · be_present | kardes | kardes | 4 | 33 | 45 | 93 | 88 | 0,93 → 0,96 |
| mGPT · en_number · be_present | havuz | havuz | 8 | 30 | 40 | 83 | 75 | 0,89 → 0,94 |
| mGPT · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 7 | 3 | 3 | 5 | 0 | 0,16 → 0,25 |
| mGPT · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 1 | 0 | 0 | 1 | 0 | 0,06 → 0,10 |
| mGPT · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 0 | 0 | 0 | 5 | 3 | 0,06 → 0,13 |
| mGPT · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 0 | 0 | 0 | 4 | 2 | 0,05 → 0,09 |
| mGPT · en_number · be_present | dil:fi_harmony | dil:ilgisiz | 6 | 2 | 1 | 5 | 1 | 0,07 → 0,11 |
| mGPT · en_number · be_present | gercek:fi_harmony | dil-gercek:ilgisiz | 0 | 1 | 0 | 1 | 0 | 0,03 → 0,05 |
| mGPT · en_number · be_present | dil:es_gender | dil:ilgisiz | 8 | 8 | 1 | 14 | −1 | 0,34 → 0,47 |
| mGPT · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 5 | 1 | −2 | 3 | −1 | 0,17 → 0,26 |
| mGPT · en_number · be_present | gercek | gercek | 0 | 1 | 26 | 84 | 70 | 0,67 → 0,82 |
| mGPT · es_gender · new | kardes | kardes | 10 | 37 | 40 | 88 | 87 | 0,97 → 0,99 |
| mGPT · es_gender · new | dil:tr_harmony | dil:ilgisiz | 7 | 5 | 3 | 6 | 0 | 0,23 → 0,27 |
| mGPT · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 1 | 0 | 1 | 1 | 0 | 0,09 → 0,13 |
| mGPT · es_gender · new | dil:hu_harmony | dil:ilgisiz | 0 | 1 | 0 | 3 | 1 | 0,12 → 0,23 |
| mGPT · es_gender · new | gercek:hu_harmony | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,08 → 0,15 |
| mGPT · es_gender · new | dil:fi_harmony | dil:ilgisiz | 6 | 3 | 9 | 9 | 2 | 0,12 → 0,19 |
| mGPT · es_gender · new | gercek:fi_harmony | dil-gercek:ilgisiz | 0 | 1 | 2 | 3 | 0 | 0,05 → 0,10 |
| mGPT · es_gender · new | dil:en_number | dil:ilgisiz | 4 | 4 | 17 | 18 | 1 | 0,36 → 0,64 |
| mGPT · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,25 → 0,39 |
| mGPT · es_gender · new | gercek | gercek | 5 | 3 | 33 | 54 | 33 | 0,38 → 0,78 |
| mGPT · fi_harmony · inessive | kardes | kardes | 8 | 35 | 37 | 89 | 86 | 0,97 → 0,94 |
| mGPT · fi_harmony · inessive | dil:tr_harmony | dil:benzer | 7 | 17 | 18 | 21 | 5 | 0,54 → 0,73 |
| mGPT · fi_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 1 | 3 | 3 | 4 | 1 | 0,26 → 0,40 |
| mGPT · fi_harmony · inessive | dil:hu_harmony | dil:benzer | 0 | 16 | 20 | 29 | 14 | 0,57 → 0,77 |
| mGPT · fi_harmony · inessive | gercek:hu_harmony | dil-gercek:benzer | 0 | 3 | 5 | 7 | 2 | 0,33 → 0,52 |
| mGPT · fi_harmony · inessive | dil:en_number | dil:ilgisiz | 4 | 3 | 0 | 1 | −1 | 0,28 → 0,33 |
| mGPT · fi_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,18 → 0,19 |
| mGPT · fi_harmony · inessive | dil:es_gender | dil:ilgisiz | 8 | 10 | 5 | 7 | 1 | 0,40 → 0,36 |
| mGPT · fi_harmony · inessive | gercek:es_gender | dil-gercek:ilgisiz | 5 | 1 | 1 | 2 | 0 | 0,13 → 0,13 |
| mGPT · fi_harmony · inessive | gercek | gercek | 0 | 19 | 27 | 46 | 26 | 0,69 → 0,78 |
| mGPT · hu_harmony · elative | kardes | kardes | 1 | 46 | 44 | 98 | 97 | 0,97 → 0,97 |
| mGPT · hu_harmony · elative | dil:tr_harmony | dil:benzer | 7 | 24 | 24 | 33 | 16 | 0,68 → 0,85 |
| mGPT · hu_harmony · elative | gercek:tr_harmony | dil-gercek:benzer | 1 | 4 | 9 | 14 | 3 | 0,32 → 0,57 |
| mGPT · hu_harmony · elative | dil:fi_harmony | dil:benzer | 6 | 14 | 18 | 35 | 9 | 0,46 → 0,62 |
| mGPT · hu_harmony · elative | gercek:fi_harmony | dil-gercek:benzer | 0 | 4 | 10 | 15 | 2 | 0,31 → 0,51 |
| mGPT · hu_harmony · elative | dil:en_number | dil:ilgisiz | 4 | 2 | 3 | 10 | 1 | 0,20 → 0,40 |
| mGPT · hu_harmony · elative | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,12 → 0,20 |
| mGPT · hu_harmony · elative | dil:es_gender | dil:ilgisiz | 8 | 5 | 1 | 4 | −1 | 0,23 → 0,38 |
| mGPT · hu_harmony · elative | gercek:es_gender | dil-gercek:ilgisiz | 5 | 0 | 0 | 1 | 0 | 0,09 → 0,15 |
| mGPT · hu_harmony · elative | gercek | gercek | 0 | 8 | 24 | 38 | 20 | 0,59 → 0,82 |
| mGPT · tr_harmony · ablative | kardes | kardes | 8 | 40 | 40 | 84 | 80 | 0,97 → 0,95 |
| mGPT · tr_harmony · ablative | dil:hu_harmony | dil:benzer | 0 | 16 | 28 | 39 | 22 | 0,58 → 0,79 |
| mGPT · tr_harmony · ablative | gercek:hu_harmony | dil-gercek:benzer | 0 | 3 | 14 | 19 | 1 | 0,33 → 0,59 |
| mGPT · tr_harmony · ablative | dil:fi_harmony | dil:benzer | 6 | 9 | 37 | 40 | 17 | 0,32 → 0,46 |
| mGPT · tr_harmony · ablative | gercek:fi_harmony | dil-gercek:benzer | 0 | 2 | 23 | 27 | 2 | 0,21 → 0,36 |
| mGPT · tr_harmony · ablative | dil:en_number | dil:ilgisiz | 4 | 3 | 3 | 8 | 1 | 0,25 → 0,41 |
| mGPT · tr_harmony · ablative | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,12 → 0,18 |
| mGPT · tr_harmony · ablative | dil:es_gender | dil:ilgisiz | 8 | 4 | 3 | 11 | 2 | 0,20 → 0,32 |
| mGPT · tr_harmony · ablative | gercek:es_gender | dil-gercek:ilgisiz | 5 | 1 | −1 | 1 | 0 | 0,09 → 0,13 |
| mGPT · tr_harmony · ablative | gercek | gercek | 1 | 10 | 24 | 27 | 8 | 0,53 → 0,71 |
| turkish-gpt2 · hu_harmony · dative | kardes | kardes | 23 | 14 | 18 | 36 | 25 | 0,60 → 0,60 |
| turkish-gpt2 · hu_harmony · dative | dil:tr_harmony | dil:benzer | 18 | 8 | 6 | 15 | 5 | 0,30 → 0,35 |
| turkish-gpt2 · hu_harmony · dative | gercek:tr_harmony | dil-gercek:benzer | 0 | 0 | 0 | 1 | 0 | 0,08 → 0,08 |
| turkish-gpt2 · hu_harmony · dative | dil:en_number | dil:ilgisiz | 8 | −3 | −2 | 0 | 0 | −0,20 → −0,12 |
| turkish-gpt2 · hu_harmony · dative | gercek:en_number | dil-gercek:ilgisiz | 11 | −3 | −11 | 0 | −4 | −0,15 → −0,08 |
| turkish-gpt2 · tr_harmony · ablative | kardes | kardes | 15 | 28 | 29 | 83 | 83 | 0,87 → 0,87 |
| turkish-gpt2 · tr_harmony · ablative | dil:hu_harmony | dil:benzer | 22 | 5 | 2 | 16 | 12 | 0,17 → 0,19 |
| turkish-gpt2 · tr_harmony · ablative | dil:en_number | dil:ilgisiz | 8 | 1 | −2 | 1 | 0 | 0,02 → 0,02 |
| turkish-gpt2 · tr_harmony · ablative | gercek:en_number | dil-gercek:ilgisiz | 11 | 0 | −3 | 0 | −3 | 0,01 → 0,01 |
| turkish-gpt2 · tr_harmony · ablative | gercek | gercek | 0 | 1 | 1 | 25 | 21 | 0,25 → 0,31 |
