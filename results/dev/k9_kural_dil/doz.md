# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 117 | 14 | 4 | 0,9 | 1,4 | 1,5 | 1,0 | 0,84 / 0,28 |
| ters | lora1 | 0,50 | 117 | 14 | 4 | 2,5 | 3,8 | 3,1 | 2,0 | 0,85 / 0,53 |
| ters | lora1 | 0,75 | 101 | 12 | 4 | 6,0 | 7,5 | 4,5 | 2,6 | 0,81 / 0,63 |
| ters | lora1 | 1,00 | 60 | 7 | 3 | 8,1 | 14,8 | 6,5 | 2,6 | 0,83 / 0,75 |
| ters | lora3 | 0,25 | 125 | 15 | 4 | 0,7 | 1,4 | 1,5 | 1,0 | 0,89 / 0,28 |
| ters | lora3 | 0,50 | 125 | 15 | 4 | 2,3 | 3,8 | 3,0 | 1,9 | 0,90 / 0,55 |
| ters | lora3 | 0,75 | 125 | 15 | 4 | 5,4 | 7,1 | 4,2 | 2,4 | 0,84 / 0,64 |
| ters | lora3 | 1,00 | 93 | 11 | 4 | 8,8 | 13,8 | 6,8 | 2,3 | 0,81 / 0,72 |
| ters | ray | 0,25 | 125 | 15 | 4 | 1,2 | 1,4 | 1,5 | 1,0 | 0,67 / 0,28 |
| ters | ray | 0,50 | 117 | 14 | 4 | 3,3 | 3,8 | 3,1 | 1,9 | 0,75 / 0,52 |
| ters | ray | 0,75 | 117 | 14 | 4 | 9,0 | 7,3 | 4,4 | 2,4 | 0,65 / 0,63 |
| ters | ray | 1,00 | 117 | 14 | 4 | 14,6 | 13,6 | 6,6 | 2,3 | 0,50 / 0,73 |
| ters | ray | 1,50 | 24 | 3 | 3 | 19,5 | 13,4 | 6,4 | 1,8 | 0,15 / 0,66 |
| ters | ray | 2,00 | 8 | 1 | 1 | 31,4 | 10,2 | 10,2 | 1,3 | −0,17 / – |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| OLMo-2-0425-1B | en_number [be_present] | 20 | 3,08 | 5,60 | kardes 41 → 98 → 86 → 97; havuz 35 → 94 → 71 → 92; dil:es_number 17 → 55 → 50 → 49; gercek:es_number 12 → 46 → 46 → 27; dil:es_gender 5 → 7 → 2 → 3; gercek:es_gender 1 → 8 → 3 → 6; dil:tr_harmony 2 → 7 → 7 → 3; gercek:tr_harmony 2 → 7 → 7 → 2; gercek 6 → 70 → 69 → 70 |
| OLMo-2-0425-1B | es_gender [new] | 37 | 10,31 | 14,73 | kardes 20 → 26 → 24 → 17; dil:es_number 23 → 29 → 28 → 17; gercek:es_number 17 → 17 → 15 → 8; dil:en_number 0 → 0 → 0 → 0; gercek:en_number 0 → 0 → 0 → 0; dil:tr_harmony 7 → 8 → 8 → 4; gercek:tr_harmony 7 → 6 → 5 → 1; gercek 32 → 30 → 33 → 29 |
| OLMo-2-0425-1B | es_number [be] | 12 | 2,75 | 12,85 | kardes 25 → 67 → 48 → 68; dil:en_number 0 → 1 → 3 → 0; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 9 → 13 → 13 → −1; gercek:es_gender 8 → 14 → 14 → 1; dil:tr_harmony 1 → 1 → 1 → −1; gercek:tr_harmony 0 → 1 → 0 → 0; gercek 20 → 78 → 58 → 71 |
| Phi-4-mini-instruct | en_number [be_present] | 12 | 2,36 | 5,26 | kardes 46 → 97 → 87 → 97; havuz 44 → 93 → 73 → 92; dil:es_number 22 → 58 → 38 → 47; gercek:es_number 15 → 30 → 25 → 19; dil:es_gender 8 → 7 → 11 → 1; gercek:es_gender 1 → 4 → 4 → 0; dil:tr_harmony 1 → 4 → 3 → 2; gercek:tr_harmony 1 → 1 → 1 → 1; gercek 13 → 84 → 65 → 84 |
| Phi-4-mini-instruct | es_gender [new] | 43 | 6,13 | 6,07 | kardes 31 → 78 → 78 → 77; dil:es_number 21 → 22 → 22 → 10; gercek:es_number 23 → 21 → 15 → 6; dil:en_number 22 → 24 → 21 → 7; gercek:en_number 0 → 0 → 0 → 0; dil:tr_harmony 5 → 6 → 3 → 0; gercek:tr_harmony 3 → 3 → 1 → 0; gercek 43 → 56 → 58 → 26 |
| Phi-4-mini-instruct | es_number [be] | 10 | 3,02 | 14,37 | kardes 18 → 42 → 29 → 45; dil:en_number 1 → 28 → 15 → 5; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 1 → −1 → −1 → −1; gercek:es_gender 0 → 1 → 1 → 0; dil:tr_harmony 0 → 1 → 2 → 0; gercek:tr_harmony 0 → 1 → 1 → 1; gercek 12 → 58 → 43 → 47 |
| Qwen3-0.6B-Base | en_number [be_present] | 20 | 2,21 | 3,79 | kardes 48 → 98 → 92 → 98; havuz 45 → 96 → 88 → 95; dil:es_number 33 → 82 → 56 → 68; gercek:es_number 20 → 44 → 35 → 22; dil:es_gender 5 → 15 → 10 → 4; gercek:es_gender 5 → 12 → 5 → 5; dil:tr_harmony 1 → 5 → 2 → 0; gercek:tr_harmony 0 → 1 → 0 → 1; gercek 14 → 91 → 78 → 67 |
| Qwen3-0.6B-Base | es_gender [new] | 35 | 3,77 | 4,74 | kardes 27 → 65 → 58 → 64; dil:es_number 18 → 20 → 9 → −1; gercek:es_number 11 → 14 → 8 → 1; dil:en_number 3 → 0 → 4 → 1; gercek:en_number 0 → 0 → 1 → 0; dil:tr_harmony 2 → 3 → 1 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; gercek 30 → 49 → 64 → 54 |
| Qwen3-0.6B-Base | es_number [be] | 22 | 6,85 | 18,87 | kardes 42 → 82 → 69 → 84; dil:en_number 4 → 34 → 29 → 13; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 10 → 15 → 6 → −1; gercek:es_gender 8 → 12 → 3 → 1; dil:tr_harmony 1 → 2 → 3 → 0; gercek:tr_harmony 1 → 1 → 0 → 0; gercek 24 → 75 → 58 → 74 |
| Qwen3-1.7B-Base | en_number [be_present] | 22 | 2,87 | 5,77 | kardes 46 → 93 → 93 → 96; havuz 41 → 89 → 79 → 85; dil:es_number 26 → 71 → 54 → 61; gercek:es_number 13 → 42 → 32 → 6; dil:es_gender 5 → 11 → 8 → 2; gercek:es_gender 6 → 14 → 8 → 1; dil:tr_harmony −1 → 1 → 2 → 0; gercek:tr_harmony 0 → 1 → 0 → 0; gercek 14 → 87 → 74 → 74 |
| Qwen3-1.7B-Base | es_gender [new] | 37 | 6,52 | 7,54 | kardes 29 → 69 → 65 → 66; dil:es_number 27 → 28 → 29 → 24; gercek:es_number 7 → 13 → 11 → 5; dil:en_number 16 → 12 → 17 → 11; gercek:en_number 1 → 1 → 6 → 2; dil:tr_harmony 2 → 2 → −1 → −1; gercek:tr_harmony 1 → 1 → 0 → 0; gercek 26 → 50 → 36 → 26 |
| Qwen3-1.7B-Base | es_number [be] | 14 | 2,62 | 11,95 | kardes 22 → 69 → 40 → 69; dil:en_number 1 → 24 → 24 → 12; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 9 → 20 → 17 → 6; gercek:es_gender 2 → 11 → 9 → 1; dil:tr_harmony −1 → 0 → 0 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; gercek 11 → 74 → 61 → 75 |
| mGPT | en_number [be_present] | 17 | 1,76 | 6,26 | kardes 45 → 91 → 71 → 88; havuz 40 → 81 → 60 → 75; dil:es_number 33 → 49 → 42 → 44; gercek:es_number 22 → 42 → 41 → 36; dil:es_gender 1 → 14 → 4 → −1; gercek:es_gender −2 → 1 → 2 → −1; dil:tr_harmony 3 → 5 → 3 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; gercek 26 → 83 → 58 → 70 |
| mGPT | es_gender [new] | 43 | 2,82 | 6,37 | kardes 40 → 85 → 71 → 87; dil:es_number 35 → 34 → 29 → 18; gercek:es_number 14 → 14 → 8 → 3; dil:en_number 17 → 16 → 6 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:tr_harmony 3 → 5 → 2 → 0; gercek:tr_harmony 1 → 1 → 0 → 0; gercek 33 → 42 → 37 → 33 |
| mGPT | es_number [be] | 10 | 2,19 | 14,05 | kardes 37 → 79 → 44 → 73; dil:en_number 12 → 47 → 46 → 16; gercek:en_number 0 → 40 → 33 → 0; dil:es_gender 2 → 15 → 13 → 2; gercek:es_gender −1 → 0 → −1 → 0; dil:tr_harmony 1 → 5 → 4 → 1; gercek:tr_harmony 0 → 0 → 1 → 0; gercek 29 → 66 → 46 → 62 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 117 | 14 | 4 | 0,18 | 0,13 | 0,13 | 0,46 | 0,04 | 0,01 | 0,75 / 0,76 | 0,16 / 0,70 |
| ters | lora1@0.25 | pay | başka dil | 66 | 14 | 4 | 0,17 | 0,15 | 0,13 | 0,29 | 0,04 | 0,05 | 0,66 / 0,43 | −0,64 / 0,28 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 117 | 14 | 4 | 6,3 | 6,5 | 5,3 | 13,6 | 2,4 | −2,2 | 0,78 / 0,74 | 0,59 / 0,66 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 66 | 14 | 4 | 4,4 | 4,8 | 3,9 | 5,6 | 1,6 | 1,7 | 0,77 / 0,38 | 0,33 / 0,29 |
| ters | lora1@0.5 | pay | hepsi | 117 | 14 | 4 | 0,14 | 0,13 | 0,11 | 0,46 | 0,04 | 0,02 | 0,81 / 0,76 | 0,59 / 0,70 |
| ters | lora1@0.5 | pay | başka dil | 66 | 14 | 4 | 0,16 | 0,15 | 0,12 | 0,29 | 0,04 | 0,06 | 0,67 / 0,43 | −0,01 / 0,28 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 117 | 14 | 4 | 6,2 | 6,5 | 5,3 | 13,6 | 2,4 | −0,8 | 0,77 / 0,74 | 0,60 / 0,66 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 66 | 14 | 4 | 5,2 | 4,8 | 4,3 | 5,6 | 1,6 | 2,9 | 0,73 / 0,38 | 0,06 / 0,29 |
| ters | lora1@0.75 | pay | hepsi | 101 | 12 | 4 | 0,13 | 0,13 | 0,10 | 0,47 | 0,04 | 0,05 | 0,83 / 0,79 | 0,61 / 0,73 |
| ters | lora1@0.75 | pay | başka dil | 58 | 12 | 4 | 0,15 | 0,14 | 0,12 | 0,31 | 0,04 | 0,09 | 0,69 / 0,53 | −0,05 / 0,41 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 101 | 12 | 4 | 6,3 | 6,6 | 5,6 | 14,0 | 2,4 | 1,0 | 0,78 / 0,75 | 0,62 / 0,66 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 58 | 12 | 4 | 6,1 | 4,6 | 4,5 | 6,0 | 1,6 | 4,2 | 0,71 / 0,43 | −0,12 / 0,39 |
| ters | lora1@lin | pay | hepsi | 117 | 14 | 4 | 0,18 | 0,13 | 0,12 | 0,46 | 0,04 | 0,13 | 0,74 / 0,76 | 0,23 / 0,70 |
| ters | lora1@lin | pay | başka dil | 66 | 14 | 4 | 0,20 | 0,15 | 0,14 | 0,29 | 0,04 | 0,17 | 0,65 / 0,43 | −0,98 / 0,28 |
| ters | lora1@lin | yanlış (puan) | hepsi | 117 | 14 | 4 | 7,7 | 6,5 | 6,1 | 13,6 | 2,4 | 3,7 | 0,71 / 0,74 | 0,33 / 0,66 |
| ters | lora1@lin | yanlış (puan) | başka dil | 66 | 14 | 4 | 8,4 | 4,8 | 5,6 | 5,6 | 1,6 | 7,3 | 0,67 / 0,38 | −1,43 / 0,29 |
| ters | lora1@quad | pay | hepsi | 117 | 14 | 4 | 0,21 | 0,13 | 0,14 | 0,46 | 0,04 | 0,17 | 0,69 / 0,76 | −0,14 / 0,70 |
| ters | lora1@quad | pay | başka dil | 66 | 14 | 4 | 0,24 | 0,15 | 0,16 | 0,29 | 0,04 | 0,22 | 0,59 / 0,43 | −1,64 / 0,28 |
| ters | lora1@quad | yanlış (puan) | hepsi | 117 | 14 | 4 | 8,4 | 6,5 | 6,4 | 13,6 | 2,4 | 4,7 | 0,68 / 0,74 | 0,25 / 0,66 |
| ters | lora1@quad | yanlış (puan) | başka dil | 66 | 14 | 4 | 9,6 | 4,8 | 6,2 | 5,6 | 1,6 | 8,6 | 0,61 / 0,38 | −1,86 / 0,29 |
| ters | lora3@0.25 | pay | hepsi | 125 | 15 | 4 | 0,16 | 0,13 | 0,11 | 0,45 | 0,04 | −0,06 | 0,83 / 0,77 | 0,54 / 0,72 |
| ters | lora3@0.25 | pay | başka dil | 70 | 15 | 4 | 0,13 | 0,14 | 0,11 | 0,29 | 0,04 | −0,02 | 0,79 / 0,45 | 0,33 / 0,30 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 125 | 15 | 4 | 6,3 | 6,3 | 5,2 | 13,4 | 2,4 | −3,3 | 0,80 / 0,75 | 0,54 / 0,67 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 70 | 15 | 4 | 3,5 | 4,8 | 3,8 | 5,4 | 1,6 | 0,2 | 0,83 / 0,36 | 0,45 / 0,27 |
| ters | lora3@0.5 | pay | hepsi | 125 | 15 | 4 | 0,14 | 0,13 | 0,11 | 0,45 | 0,04 | −0,02 | 0,83 / 0,77 | 0,59 / 0,72 |
| ters | lora3@0.5 | pay | başka dil | 70 | 15 | 4 | 0,13 | 0,14 | 0,12 | 0,29 | 0,04 | 0,01 | 0,78 / 0,45 | 0,15 / 0,30 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 125 | 15 | 4 | 6,0 | 6,3 | 5,1 | 13,4 | 2,4 | −2,1 | 0,81 / 0,75 | 0,58 / 0,67 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 70 | 15 | 4 | 4,1 | 4,8 | 4,0 | 5,4 | 1,6 | 1,2 | 0,82 / 0,36 | 0,27 / 0,27 |
| ters | lora3@0.75 | pay | hepsi | 125 | 15 | 4 | 0,13 | 0,13 | 0,11 | 0,45 | 0,04 | 0,05 | 0,81 / 0,77 | 0,55 / 0,72 |
| ters | lora3@0.75 | pay | başka dil | 70 | 15 | 4 | 0,15 | 0,14 | 0,13 | 0,29 | 0,04 | 0,08 | 0,71 / 0,45 | −0,17 / 0,30 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 125 | 15 | 4 | 6,0 | 6,3 | 5,1 | 13,4 | 2,4 | 0,4 | 0,80 / 0,75 | 0,60 / 0,67 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 70 | 15 | 4 | 5,4 | 4,8 | 4,4 | 5,4 | 1,6 | 3,4 | 0,75 / 0,36 | −0,19 / 0,27 |
| ters | lora3@lin | pay | hepsi | 125 | 15 | 4 | 0,15 | 0,13 | 0,12 | 0,45 | 0,04 | 0,12 | 0,77 / 0,77 | 0,30 / 0,72 |
| ters | lora3@lin | pay | başka dil | 70 | 15 | 4 | 0,18 | 0,14 | 0,14 | 0,29 | 0,04 | 0,15 | 0,66 / 0,45 | −0,89 / 0,30 |
| ters | lora3@lin | yanlış (puan) | hepsi | 125 | 15 | 4 | 7,0 | 6,3 | 5,6 | 13,4 | 2,4 | 3,3 | 0,75 / 0,75 | 0,42 / 0,67 |
| ters | lora3@lin | yanlış (puan) | başka dil | 70 | 15 | 4 | 7,4 | 4,8 | 5,3 | 5,4 | 1,6 | 6,1 | 0,66 / 0,36 | −1,28 / 0,27 |
| ters | lora3@quad | pay | hepsi | 125 | 15 | 4 | 0,17 | 0,13 | 0,12 | 0,45 | 0,04 | 0,15 | 0,74 / 0,77 | 0,17 / 0,72 |
| ters | lora3@quad | pay | başka dil | 70 | 15 | 4 | 0,19 | 0,14 | 0,15 | 0,29 | 0,04 | 0,17 | 0,63 / 0,45 | −1,18 / 0,30 |
| ters | lora3@quad | yanlış (puan) | hepsi | 125 | 15 | 4 | 7,3 | 6,3 | 5,8 | 13,4 | 2,4 | 4,3 | 0,74 / 0,75 | 0,38 / 0,67 |
| ters | lora3@quad | yanlış (puan) | başka dil | 70 | 15 | 4 | 8,0 | 4,8 | 5,6 | 5,4 | 1,6 | 7,0 | 0,63 / 0,36 | −1,44 / 0,27 |
| ters | ray@0.25 | pay | hepsi | 125 | 15 | 4 | 0,19 | 0,13 | 0,13 | 0,45 | 0,04 | 0,06 | 0,71 / 0,77 | 0,25 / 0,72 |
| ters | ray@0.25 | pay | başka dil | 70 | 15 | 4 | 0,19 | 0,14 | 0,14 | 0,29 | 0,04 | 0,11 | 0,68 / 0,45 | −0,67 / 0,30 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 125 | 15 | 4 | 8,3 | 6,3 | 6,2 | 13,4 | 2,4 | 1,0 | 0,66 / 0,75 | 0,27 / 0,67 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 70 | 15 | 4 | 7,1 | 4,8 | 5,2 | 5,4 | 1,6 | 4,9 | 0,67 / 0,36 | −0,94 / 0,27 |
| ters | ray@0.5 | pay | hepsi | 117 | 14 | 4 | 0,20 | 0,13 | 0,13 | 0,45 | 0,04 | 0,09 | 0,67 / 0,77 | 0,12 / 0,71 |
| ters | ray@0.5 | pay | başka dil | 66 | 14 | 4 | 0,21 | 0,15 | 0,15 | 0,29 | 0,04 | 0,15 | 0,61 / 0,46 | −1,20 / 0,30 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 117 | 14 | 4 | 9,3 | 6,6 | 6,9 | 13,6 | 2,3 | 2,6 | 0,63 / 0,73 | 0,06 / 0,66 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 66 | 14 | 4 | 8,9 | 5,0 | 6,0 | 5,6 | 1,6 | 6,6 | 0,63 / 0,34 | −1,99 / 0,26 |
| ters | ray@0.75 | pay | hepsi | 117 | 14 | 4 | 0,23 | 0,13 | 0,15 | 0,45 | 0,04 | 0,15 | 0,60 / 0,77 | −0,19 / 0,71 |
| ters | ray@0.75 | pay | başka dil | 66 | 14 | 4 | 0,26 | 0,15 | 0,17 | 0,29 | 0,04 | 0,21 | 0,53 / 0,46 | −2,02 / 0,30 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 117 | 14 | 4 | 10,6 | 6,6 | 7,5 | 13,6 | 2,3 | 5,3 | 0,59 / 0,73 | −0,26 / 0,66 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 66 | 14 | 4 | 11,0 | 5,0 | 6,9 | 5,6 | 1,6 | 9,2 | 0,59 / 0,34 | −3,36 / 0,26 |
| ters | ray@lin | pay | hepsi | 125 | 15 | 4 | 0,28 | 0,13 | 0,17 | 0,45 | 0,04 | 0,23 | 0,58 / 0,77 | −0,84 / 0,72 |
| ters | ray@lin | pay | başka dil | 70 | 15 | 4 | 0,31 | 0,14 | 0,19 | 0,29 | 0,04 | 0,29 | 0,48 / 0,45 | −3,64 / 0,30 |
| ters | ray@lin | yanlış (puan) | hepsi | 125 | 15 | 4 | 11,5 | 6,3 | 7,8 | 13,4 | 2,4 | 7,3 | 0,55 / 0,75 | −0,39 / 0,67 |
| ters | ray@lin | yanlış (puan) | başka dil | 70 | 15 | 4 | 12,4 | 4,8 | 7,4 | 5,4 | 1,6 | 11,2 | 0,53 / 0,36 | −4,12 / 0,27 |
| ters | ray@quad | pay | hepsi | 125 | 15 | 4 | 0,30 | 0,13 | 0,17 | 0,45 | 0,04 | 0,25 | 0,62 / 0,77 | −1,26 / 0,72 |
| ters | ray@quad | pay | başka dil | 70 | 15 | 4 | 0,32 | 0,14 | 0,19 | 0,29 | 0,04 | 0,31 | 0,56 / 0,45 | −4,40 / 0,30 |
| ters | ray@quad | yanlış (puan) | hepsi | 125 | 15 | 4 | 10,8 | 6,3 | 7,4 | 13,4 | 2,4 | 6,7 | 0,59 / 0,75 | −0,18 / 0,67 |
| ters | ray@quad | yanlış (puan) | başka dil | 70 | 15 | 4 | 11,5 | 4,8 | 7,0 | 5,4 | 1,6 | 10,5 | 0,57 / 0,36 | −3,18 / 0,27 |
| ters | adim1@- | pay | hepsi | 125 | 15 | 4 | 0,15 | 0,13 | 0,11 | 0,45 | 0,04 | −0,07 | 0,82 / 0,77 | 0,56 / 0,72 |
| ters | adim1@- | pay | başka dil | 70 | 15 | 4 | 0,12 | 0,14 | 0,10 | 0,29 | 0,04 | −0,02 | 0,78 / 0,45 | 0,46 / 0,30 |
| ters | adim1@- | yanlış (puan) | hepsi | 125 | 15 | 4 | 6,4 | 6,3 | 5,2 | 13,4 | 2,4 | −3,6 | 0,80 / 0,75 | 0,55 / 0,67 |
| ters | adim1@- | yanlış (puan) | başka dil | 70 | 15 | 4 | 3,3 | 4,8 | 3,4 | 5,4 | 1,6 | 0,5 | 0,85 / 0,36 | 0,58 / 0,27 |
| ters | adim2@- | pay | hepsi | 125 | 15 | 4 | 0,14 | 0,13 | 0,11 | 0,45 | 0,04 | −0,07 | 0,85 / 0,77 | 0,59 / 0,72 |
| ters | adim2@- | pay | başka dil | 70 | 15 | 4 | 0,10 | 0,14 | 0,10 | 0,29 | 0,04 | −0,04 | 0,81 / 0,45 | 0,60 / 0,30 |
| ters | adim2@- | yanlış (puan) | hepsi | 125 | 15 | 4 | 6,0 | 6,3 | 5,0 | 13,4 | 2,4 | −3,7 | 0,83 / 0,75 | 0,58 / 0,67 |
| ters | adim2@- | yanlış (puan) | başka dil | 70 | 15 | 4 | 2,9 | 4,8 | 3,4 | 5,4 | 1,6 | −0,3 | 0,86 / 0,36 | 0,68 / 0,27 |
| ters | adim3@- | pay | hepsi | 125 | 15 | 4 | 0,13 | 0,13 | 0,10 | 0,45 | 0,04 | −0,06 | 0,88 / 0,77 | 0,66 / 0,72 |
| ters | adim3@- | pay | başka dil | 70 | 15 | 4 | 0,09 | 0,14 | 0,10 | 0,29 | 0,04 | −0,04 | 0,85 / 0,45 | 0,68 / 0,30 |
| ters | adim3@- | yanlış (puan) | hepsi | 125 | 15 | 4 | 5,7 | 6,3 | 4,9 | 13,4 | 2,4 | −3,5 | 0,84 / 0,75 | 0,62 / 0,67 |
| ters | adim3@- | yanlış (puan) | başka dil | 70 | 15 | 4 | 2,7 | 4,8 | 3,4 | 5,4 | 1,6 | −0,5 | 0,87 / 0,36 | 0,71 / 0,27 |
| ters | adim5@- | pay | hepsi | 125 | 15 | 4 | 0,06 | 0,13 | 0,08 | 0,45 | 0,04 | −0,04 | 0,97 / 0,77 | 0,89 / 0,72 |
| ters | adim5@- | pay | başka dil | 70 | 15 | 4 | 0,04 | 0,14 | 0,08 | 0,29 | 0,04 | −0,02 | 0,97 / 0,45 | 0,92 / 0,30 |
| ters | adim5@- | yanlış (puan) | hepsi | 125 | 15 | 4 | 4,4 | 6,3 | 4,6 | 13,4 | 2,4 | −2,7 | 0,90 / 0,75 | 0,74 / 0,67 |
| ters | adim5@- | yanlış (puan) | başka dil | 70 | 15 | 4 | 2,3 | 4,8 | 3,3 | 5,4 | 1,6 | −0,1 | 0,86 / 0,36 | 0,78 / 0,27 |
| ters | adim8@- | pay | hepsi | 125 | 15 | 4 | 0,05 | 0,13 | 0,07 | 0,45 | 0,04 | 0,03 | 0,98 / 0,77 | 0,94 / 0,72 |
| ters | adim8@- | pay | başka dil | 70 | 15 | 4 | 0,06 | 0,14 | 0,07 | 0,29 | 0,04 | 0,05 | 0,98 / 0,45 | 0,87 / 0,30 |
| ters | adim8@- | yanlış (puan) | hepsi | 125 | 15 | 4 | 4,4 | 6,3 | 4,7 | 13,4 | 2,4 | 0,1 | 0,90 / 0,75 | 0,80 / 0,67 |
| ters | adim8@- | yanlış (puan) | başka dil | 70 | 15 | 4 | 3,4 | 4,8 | 3,4 | 5,4 | 1,6 | 2,2 | 0,85 / 0,36 | 0,56 / 0,27 |
| ters | prova@0.1 | pay | hepsi | 125 | 15 | 4 | 0,14 | 0,13 | 0,11 | 0,45 | 0,04 | −0,06 | 0,85 / 0,77 | 0,60 / 0,72 |
| ters | prova@0.1 | pay | başka dil | 70 | 15 | 4 | 0,10 | 0,14 | 0,10 | 0,29 | 0,04 | −0,03 | 0,82 / 0,45 | 0,63 / 0,30 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 125 | 15 | 4 | 6,1 | 6,3 | 5,0 | 13,4 | 2,4 | −3,6 | 0,83 / 0,75 | 0,57 / 0,67 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 70 | 15 | 4 | 2,9 | 4,8 | 3,3 | 5,4 | 1,6 | −0,1 | 0,86 / 0,36 | 0,68 / 0,27 |
| ters | prova@0.25 | pay | hepsi | 125 | 15 | 4 | 0,12 | 0,13 | 0,10 | 0,45 | 0,04 | −0,08 | 0,91 / 0,77 | 0,70 / 0,72 |
| ters | prova@0.25 | pay | başka dil | 70 | 15 | 4 | 0,09 | 0,14 | 0,10 | 0,29 | 0,04 | −0,06 | 0,88 / 0,45 | 0,71 / 0,30 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 125 | 15 | 4 | 5,6 | 6,3 | 5,0 | 13,4 | 2,4 | −4,3 | 0,86 / 0,75 | 0,60 / 0,67 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 70 | 15 | 4 | 2,5 | 4,8 | 3,4 | 5,4 | 1,6 | −1,0 | 0,89 / 0,36 | 0,70 / 0,27 |
| ters | prova@0.5 | pay | hepsi | 125 | 15 | 4 | 0,10 | 0,13 | 0,10 | 0,45 | 0,04 | −0,08 | 0,96 / 0,77 | 0,80 / 0,72 |
| ters | prova@0.5 | pay | başka dil | 70 | 15 | 4 | 0,07 | 0,14 | 0,10 | 0,29 | 0,04 | −0,07 | 0,95 / 0,45 | 0,76 / 0,30 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 125 | 15 | 4 | 5,2 | 6,3 | 5,0 | 13,4 | 2,4 | −4,3 | 0,88 / 0,75 | 0,66 / 0,67 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 70 | 15 | 4 | 2,4 | 4,8 | 3,5 | 5,4 | 1,6 | −1,2 | 0,87 / 0,36 | 0,71 / 0,27 |
| ters | prova@0.75 | pay | hepsi | 125 | 15 | 4 | 0,07 | 0,13 | 0,09 | 0,45 | 0,04 | −0,06 | 0,98 / 0,77 | 0,89 / 0,72 |
| ters | prova@0.75 | pay | başka dil | 70 | 15 | 4 | 0,06 | 0,14 | 0,09 | 0,29 | 0,04 | −0,05 | 0,98 / 0,45 | 0,86 / 0,30 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 125 | 15 | 4 | 4,6 | 6,3 | 4,8 | 13,4 | 2,4 | −3,5 | 0,90 / 0,75 | 0,74 / 0,67 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 70 | 15 | 4 | 2,3 | 4,8 | 3,4 | 5,4 | 1,6 | −0,8 | 0,87 / 0,36 | 0,75 / 0,27 |
| ters | prova@0.9 | pay | hepsi | 125 | 15 | 4 | 0,04 | 0,13 | 0,08 | 0,45 | 0,04 | −0,03 | 0,99 / 0,77 | 0,96 / 0,72 |
| ters | prova@0.9 | pay | başka dil | 70 | 15 | 4 | 0,03 | 0,14 | 0,08 | 0,29 | 0,04 | −0,03 | 0,99 / 0,45 | 0,95 / 0,30 |
| ters | prova@0.9 | yanlış (puan) | hepsi | 125 | 15 | 4 | 4,0 | 6,3 | 4,5 | 13,4 | 2,4 | −2,5 | 0,92 / 0,75 | 0,81 / 0,67 |
| ters | prova@0.9 | yanlış (puan) | başka dil | 70 | 15 | 4 | 2,2 | 4,8 | 3,3 | 5,4 | 1,6 | −0,2 | 0,87 / 0,36 | 0,79 / 0,27 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 117 | 14 | 0,14 | 0,59 | 0,81 | 6,2 | 0,60 |
| ilk 1 adım | 1,0 | 117 | 14 | 0,15 | 0,60 | 0,82 | 6,2 | 0,59 |
| ilk 2 adım | 2,0 | 117 | 14 | 0,14 | 0,62 | 0,86 | 5,8 | 0,62 |
| ilk 3 adım | 3,0 | 117 | 14 | 0,13 | 0,67 | 0,88 | 5,6 | 0,64 |
| ilk 5 adım | 5,0 | 117 | 14 | 0,06 | 0,88 | 0,96 | 4,5 | 0,73 |
| ilk 8 adım | 8,0 | 117 | 14 | 0,05 | 0,95 | 0,98 | 4,5 | 0,79 |
| prova: doz 0,1 olana kadar | 2,2 | 117 | 14 | 0,14 | 0,64 | 0,86 | 5,9 | 0,60 |
| prova: doz 0,25 olana kadar | 3,2 | 117 | 14 | 0,12 | 0,72 | 0,92 | 5,4 | 0,63 |
| prova: doz 0,5 olana kadar | 4,3 | 117 | 14 | 0,10 | 0,80 | 0,96 | 5,1 | 0,66 |
| prova: doz 0,75 olana kadar | 5,1 | 117 | 14 | 0,07 | 0,89 | 0,98 | 4,6 | 0,73 |
| prova: doz 0,9 olana kadar | 5,9 | 117 | 14 | 0,04 | 0,96 | 0,99 | 4,0 | 0,81 |

Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası 0,13, yanlış hatası 6,5 puan; 'değişmez' yanlış hatası 13,6 puan; tohum tavanı pay 0,04, yanlış 2,4 puan. Tam düzeltme 160 adımdır. Dokunulan biçimde kural ortalama 8,2. adımda siliniyor (en erken 4, en geç 15; ölçülen adımlarla): kısa prova o ana birkaç adım kala biter.

## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay

| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |
|---|---|---|---|---|---|---|---|
| lora1@0.25 | 117 | 14 | 4 | 0,18 / 0,19 / 0,13 | 0,16 / 0,33 / 0,70 | 7,5 / 9,1 / 6,5 / 13,6 | 0,31 / 0,17 / 0,66 |
| lora1@0.5 | 117 | 14 | 4 | 0,14 / 0,17 / 0,13 | 0,59 / 0,53 / 0,70 | 6,1 / 7,2 / 6,5 / 13,6 | 0,61 / 0,52 / 0,66 |
| lora1@0.75 | 101 | 12 | 4 | 0,13 / 0,14 / 0,13 | 0,61 / 0,58 / 0,73 | 5,7 / 6,3 / 6,6 / 14,0 | 0,65 / 0,60 / 0,66 |
| lora1@lin | 117 | 14 | 4 | 0,18 / 0,18 / 0,13 | 0,23 / 0,42 / 0,70 | 8,2 / 8,1 / 6,5 / 13,6 | 0,19 / 0,41 / 0,66 |
| lora1@quad | 117 | 14 | 4 | 0,21 / 0,20 / 0,13 | −0,14 / 0,30 / 0,70 | 9,3 / 8,6 / 6,5 / 13,6 | −0,03 / 0,23 / 0,66 |
| lora3@0.25 | 125 | 15 | 4 | 0,16 / 0,14 / 0,13 | 0,54 / 0,59 / 0,72 | 6,6 / 7,3 / 6,3 / 13,4 | 0,50 / 0,46 / 0,67 |
| lora3@0.5 | 125 | 15 | 4 | 0,14 / 0,14 / 0,13 | 0,59 / 0,60 / 0,72 | 6,3 / 7,2 / 6,3 / 13,4 | 0,52 / 0,47 / 0,67 |
| lora3@0.75 | 125 | 15 | 4 | 0,13 / 0,15 / 0,13 | 0,55 / 0,57 / 0,72 | 6,0 / 7,1 / 6,3 / 13,4 | 0,57 / 0,49 / 0,67 |
| lora3@lin | 125 | 15 | 4 | 0,15 / 0,16 / 0,13 | 0,30 / 0,47 / 0,72 | 7,2 / 7,7 / 6,3 / 13,4 | 0,34 / 0,43 / 0,67 |
| lora3@quad | 125 | 15 | 4 | 0,17 / 0,17 / 0,13 | 0,17 / 0,38 / 0,72 | 8,0 / 8,4 / 6,3 / 13,4 | 0,17 / 0,26 / 0,67 |
| ray@0.25 | 125 | 15 | 4 | 0,19 / 0,21 / 0,13 | 0,25 / 0,29 / 0,72 | 8,4 / 9,3 / 6,3 / 13,4 | 0,22 / 0,24 / 0,67 |
| ray@0.5 | 117 | 14 | 4 | 0,20 / 0,21 / 0,13 | 0,12 / 0,23 / 0,71 | 9,3 / 9,9 / 6,6 / 13,6 | 0,01 / 0,12 / 0,66 |
| ray@0.75 | 117 | 14 | 4 | 0,23 / 0,23 / 0,13 | −0,19 / 0,06 / 0,71 | 10,6 / 10,9 / 6,6 / 13,6 | −0,27 / −0,12 / 0,66 |
| ray@lin | 125 | 15 | 4 | 0,28 / 0,24 / 0,13 | −0,84 / 0,06 / 0,72 | 11,6 / 10,8 / 6,3 / 13,4 | −0,42 / −0,05 / 0,67 |
| ray@quad | 125 | 15 | 4 | 0,30 / 0,21 / 0,13 | −1,26 / 0,27 / 0,72 | 11,0 / 9,4 / 6,3 / 13,4 | −0,21 / 0,24 / 0,67 |
| adim1@- | 125 | 15 | 4 | 0,15 / 0,15 / 0,13 | 0,56 / 0,56 / 0,72 | 6,5 / 6,9 / 6,3 / 13,4 | 0,53 / 0,51 / 0,67 |
| adim2@- | 125 | 15 | 4 | 0,14 / 0,13 / 0,13 | 0,59 / 0,64 / 0,72 | 6,3 / 6,4 / 6,3 / 13,4 | 0,54 / 0,58 / 0,67 |
| adim3@- | 125 | 15 | 4 | 0,13 / 0,13 / 0,13 | 0,66 / 0,70 / 0,72 | 5,9 / 6,0 / 6,3 / 13,4 | 0,58 / 0,63 / 0,67 |
| adim5@- | 125 | 15 | 4 | 0,06 / 0,06 / 0,13 | 0,89 / 0,90 / 0,72 | 4,6 / 4,7 / 6,3 / 13,4 | 0,73 / 0,74 / 0,67 |
| adim8@- | 125 | 15 | 4 | 0,05 / 0,06 / 0,13 | 0,94 / 0,94 / 0,72 | 4,5 / 4,7 / 6,3 / 13,4 | 0,79 / 0,75 / 0,67 |
| prova@0.1 | 125 | 15 | 4 | 0,14 / 0,13 / 0,13 | 0,60 / 0,65 / 0,72 | 6,4 / 6,6 / 6,3 / 13,4 | 0,52 / 0,56 / 0,67 |
| prova@0.25 | 125 | 15 | 4 | 0,12 / 0,11 / 0,13 | 0,70 / 0,78 / 0,72 | 5,8 / 5,5 / 6,3 / 13,4 | 0,57 / 0,68 / 0,67 |
| prova@0.5 | 125 | 15 | 4 | 0,10 / 0,08 / 0,13 | 0,80 / 0,86 / 0,72 | 5,3 / 4,8 / 6,3 / 13,4 | 0,65 / 0,73 / 0,67 |
| prova@0.75 | 125 | 15 | 4 | 0,07 / 0,06 / 0,13 | 0,89 / 0,93 / 0,72 | 4,7 / 4,1 / 6,3 / 13,4 | 0,73 / 0,79 / 0,67 |
| prova@0.9 | 125 | 15 | 4 | 0,04 / 0,03 / 0,13 | 0,96 / 0,98 / 0,72 | 4,0 / 3,6 / 6,3 / 13,4 | 0,81 / 0,85 / 0,67 |

## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)

| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lora1@0.25 | end_wrong | 98 | 14 | 4 | 12,7 | 15,8 | 7,5 | 14,0 | 23,2 | 0,44 / 0,62 | −0,05 / 0,72 |
| lora1@0.25 | peak_wrong | 98 | 14 | 4 | 18,3 | 20,1 | 9,1 | 23,5 | 32,5 | 0,43 / 0,72 | −0,01 / 0,76 |
| lora1@0.25 | end_received | 98 | 14 | 4 | 0,40 | 0,42 | 0,21 | 0,41 | 0,80 | 0,35 / 0,60 | 0,02 / 0,67 |
| lora1@0.25 | peak_received | 98 | 14 | 4 | 0,50 | 0,51 | 0,29 | 0,68 | 0,86 | 0,48 / 0,70 | 0,05 / 0,65 |
| lora1@0.5 | end_wrong | 98 | 14 | 4 | 12,8 | 15,9 | 7,5 | 14,0 | 26,8 | 0,38 / 0,62 | −0,03 / 0,72 |
| lora1@0.5 | peak_wrong | 98 | 14 | 4 | 18,0 | 20,4 | 9,1 | 23,5 | 35,8 | 0,33 / 0,72 | −0,02 / 0,76 |
| lora1@0.5 | end_received | 98 | 14 | 4 | 0,38 | 0,41 | 0,21 | 0,41 | 0,83 | 0,37 / 0,60 | 0,10 / 0,67 |
| lora1@0.5 | peak_received | 98 | 14 | 4 | 0,46 | 0,48 | 0,29 | 0,68 | 0,88 | 0,50 / 0,70 | 0,15 / 0,65 |
| lora1@0.75 | end_wrong | 84 | 12 | 4 | 13,8 | 17,5 | 7,3 | 14,6 | 29,7 | 0,37 / 0,63 | −0,24 / 0,74 |
| lora1@0.75 | peak_wrong | 84 | 12 | 4 | 17,9 | 21,4 | 8,7 | 24,5 | 38,1 | 0,38 / 0,76 | −0,14 / 0,79 |
| lora1@0.75 | end_received | 84 | 12 | 4 | 0,38 | 0,39 | 0,20 | 0,41 | 0,83 | 0,36 / 0,59 | 0,13 / 0,72 |
| lora1@0.75 | peak_received | 84 | 12 | 4 | 0,44 | 0,47 | 0,29 | 0,70 | 0,88 | 0,53 / 0,73 | 0,17 / 0,67 |
| lora1@lin | end_wrong | 98 | 14 | 4 | 14,4 | 15,2 | 7,5 | 14,0 | 30,9 | 0,43 / 0,62 | 0,05 / 0,72 |
| lora1@lin | peak_wrong | 98 | 14 | 4 | 17,0 | 18,3 | 9,1 | 23,5 | 36,3 | 0,47 / 0,72 | 0,14 / 0,76 |
| lora1@lin | end_received | 98 | 14 | 4 | 0,44 | 0,41 | 0,21 | 0,41 | 0,83 | 0,28 / 0,60 | 0,08 / 0,67 |
| lora1@lin | peak_received | 98 | 14 | 4 | 0,45 | 0,49 | 0,29 | 0,68 | 0,87 | 0,47 / 0,70 | 0,18 / 0,65 |
| lora1@quad | end_wrong | 98 | 14 | 4 | 15,0 | 14,8 | 7,5 | 14,0 | 26,8 | 0,45 / 0,62 | 0,08 / 0,72 |
| lora1@quad | peak_wrong | 98 | 14 | 4 | 17,3 | 18,2 | 9,1 | 23,5 | 33,4 | 0,48 / 0,72 | 0,15 / 0,76 |
| lora1@quad | end_received | 98 | 14 | 4 | 0,49 | 0,41 | 0,21 | 0,41 | 0,74 | 0,26 / 0,60 | 0,13 / 0,67 |
| lora1@quad | peak_received | 98 | 14 | 4 | 0,47 | 0,48 | 0,29 | 0,68 | 0,82 | 0,42 / 0,70 | 0,17 / 0,65 |
| lora3@0.25 | end_wrong | 105 | 15 | 4 | 12,8 | 16,2 | 7,5 | 13,9 | 20,5 | 0,40 / 0,60 | −0,01 / 0,73 |
| lora3@0.25 | peak_wrong | 105 | 15 | 4 | 18,6 | 20,6 | 9,2 | 23,3 | 29,1 | 0,42 / 0,71 | −0,00 / 0,76 |
| lora3@0.25 | end_received | 105 | 15 | 4 | 0,39 | 0,41 | 0,23 | 0,42 | 0,75 | 0,36 / 0,58 | 0,10 / 0,64 |
| lora3@0.25 | peak_received | 105 | 15 | 4 | 0,50 | 0,46 | 0,31 | 0,69 | 0,79 | 0,59 / 0,69 | 0,22 / 0,63 |
| lora3@0.5 | end_wrong | 105 | 15 | 4 | 13,1 | 15,6 | 7,5 | 13,9 | 24,0 | 0,45 / 0,60 | 0,04 / 0,73 |
| lora3@0.5 | peak_wrong | 105 | 15 | 4 | 18,3 | 20,2 | 9,2 | 23,3 | 29,8 | 0,49 / 0,71 | 0,03 / 0,76 |
| lora3@0.5 | end_received | 105 | 15 | 4 | 0,40 | 0,39 | 0,23 | 0,42 | 0,81 | 0,33 / 0,58 | 0,20 / 0,64 |
| lora3@0.5 | peak_received | 105 | 15 | 4 | 0,49 | 0,44 | 0,31 | 0,69 | 0,84 | 0,61 / 0,69 | 0,31 / 0,63 |
| lora3@0.75 | end_wrong | 105 | 15 | 4 | 13,8 | 15,0 | 7,5 | 13,9 | 25,3 | 0,45 / 0,60 | 0,08 / 0,73 |
| lora3@0.75 | peak_wrong | 105 | 15 | 4 | 17,7 | 18,5 | 9,2 | 23,3 | 30,4 | 0,49 / 0,71 | 0,12 / 0,76 |
| lora3@0.75 | end_received | 105 | 15 | 4 | 0,43 | 0,40 | 0,23 | 0,42 | 0,83 | 0,30 / 0,58 | 0,19 / 0,64 |
| lora3@0.75 | peak_received | 105 | 15 | 4 | 0,48 | 0,47 | 0,31 | 0,69 | 0,87 | 0,53 / 0,69 | 0,24 / 0,63 |
| lora3@lin | end_wrong | 105 | 15 | 4 | 15,1 | 15,6 | 7,5 | 13,9 | 25,3 | 0,41 / 0,60 | 0,06 / 0,73 |
| lora3@lin | peak_wrong | 105 | 15 | 4 | 17,7 | 18,7 | 9,2 | 23,3 | 34,0 | 0,46 / 0,71 | 0,12 / 0,76 |
| lora3@lin | end_received | 105 | 15 | 4 | 0,46 | 0,45 | 0,23 | 0,42 | 0,89 | 0,20 / 0,58 | 0,07 / 0,64 |
| lora3@lin | peak_received | 105 | 15 | 4 | 0,48 | 0,49 | 0,31 | 0,69 | 0,84 | 0,49 / 0,69 | 0,18 / 0,63 |
| lora3@quad | end_wrong | 105 | 15 | 4 | 15,3 | 15,7 | 7,5 | 13,9 | 24,5 | 0,37 / 0,60 | 0,06 / 0,73 |
| lora3@quad | peak_wrong | 105 | 15 | 4 | 17,6 | 19,1 | 9,2 | 23,3 | 33,1 | 0,44 / 0,71 | 0,11 / 0,76 |
| lora3@quad | end_received | 105 | 15 | 4 | 0,48 | 0,43 | 0,23 | 0,42 | 0,89 | 0,20 / 0,58 | 0,12 / 0,64 |
| lora3@quad | peak_received | 105 | 15 | 4 | 0,47 | 0,47 | 0,31 | 0,69 | 0,80 | 0,47 / 0,69 | 0,22 / 0,63 |
| ray@0.25 | end_wrong | 105 | 15 | 4 | 14,0 | 18,0 | 7,5 | 13,9 | 27,7 | 0,24 / 0,60 | −0,13 / 0,73 |
| ray@0.25 | peak_wrong | 105 | 15 | 4 | 17,4 | 21,4 | 9,2 | 23,3 | 35,2 | 0,31 / 0,71 | −0,06 / 0,76 |
| ray@0.25 | end_received | 105 | 15 | 4 | 0,44 | 0,51 | 0,23 | 0,42 | 0,84 | 0,22 / 0,58 | −0,14 / 0,64 |
| ray@0.25 | peak_received | 105 | 15 | 4 | 0,47 | 0,56 | 0,31 | 0,69 | 0,96 | 0,45 / 0,69 | −0,00 / 0,63 |
| ray@0.5 | end_wrong | 98 | 14 | 4 | 15,1 | 16,4 | 7,9 | 14,3 | 26,3 | 0,36 / 0,61 | 0,00 / 0,72 |
| ray@0.5 | peak_wrong | 98 | 14 | 4 | 18,1 | 19,9 | 9,7 | 23,7 | 34,7 | 0,39 / 0,70 | 0,05 / 0,75 |
| ray@0.5 | end_received | 98 | 14 | 4 | 0,46 | 0,50 | 0,24 | 0,43 | 0,89 | 0,33 / 0,62 | −0,14 / 0,63 |
| ray@0.5 | peak_received | 98 | 14 | 4 | 0,47 | 0,55 | 0,32 | 0,70 | 0,89 | 0,45 / 0,69 | 0,04 / 0,61 |
| ray@0.75 | end_wrong | 98 | 14 | 4 | 16,8 | 15,9 | 7,9 | 14,3 | 26,0 | 0,35 / 0,61 | 0,06 / 0,72 |
| ray@0.75 | peak_wrong | 98 | 14 | 4 | 18,2 | 19,5 | 9,7 | 23,7 | 31,1 | 0,39 / 0,70 | 0,07 / 0,75 |
| ray@0.75 | end_received | 98 | 14 | 4 | 0,51 | 0,46 | 0,24 | 0,43 | 0,74 | 0,37 / 0,62 | 0,05 / 0,63 |
| ray@0.75 | peak_received | 98 | 14 | 4 | 0,49 | 0,53 | 0,32 | 0,70 | 0,85 | 0,42 / 0,69 | 0,13 / 0,61 |
| ray@lin | end_wrong | 105 | 15 | 4 | 17,7 | 16,5 | 7,5 | 13,9 | 24,6 | 0,31 / 0,60 | 0,01 / 0,73 |
| ray@lin | peak_wrong | 105 | 15 | 4 | 18,1 | 20,9 | 9,2 | 23,3 | 33,0 | 0,31 / 0,71 | −0,01 / 0,76 |
| ray@lin | end_received | 105 | 15 | 4 | 0,58 | 0,50 | 0,23 | 0,42 | 0,73 | 0,16 / 0,58 | −0,05 / 0,64 |
| ray@lin | peak_received | 105 | 15 | 4 | 0,52 | 0,58 | 0,31 | 0,69 | 0,89 | 0,30 / 0,69 | −0,02 / 0,63 |
| ray@quad | end_wrong | 105 | 15 | 4 | 17,2 | 16,7 | 7,5 | 13,9 | 25,9 | 0,34 / 0,60 | −0,00 / 0,73 |
| ray@quad | peak_wrong | 105 | 15 | 4 | 17,5 | 20,3 | 9,2 | 23,3 | 30,5 | 0,37 / 0,71 | 0,03 / 0,76 |
| ray@quad | end_received | 105 | 15 | 4 | 0,59 | 0,47 | 0,23 | 0,42 | 0,72 | 0,30 / 0,58 | 0,02 / 0,64 |
| ray@quad | peak_received | 105 | 15 | 4 | 0,53 | 0,54 | 0,31 | 0,69 | 0,75 | 0,42 / 0,69 | 0,08 / 0,63 |
| adim1@- | end_wrong | 105 | 15 | 4 | 12,2 | 15,8 | 7,5 | 13,9 | 22,8 | 0,47 / 0,60 | −0,02 / 0,73 |
| adim1@- | peak_wrong | 105 | 15 | 4 | 18,2 | 19,5 | 9,2 | 23,3 | 29,5 | 0,53 / 0,71 | 0,05 / 0,76 |
| adim1@- | end_received | 105 | 15 | 4 | 0,37 | 0,42 | 0,23 | 0,42 | 0,66 | 0,44 / 0,58 | −0,06 / 0,64 |
| adim1@- | peak_received | 105 | 15 | 4 | 0,48 | 0,50 | 0,31 | 0,69 | 0,69 | 0,55 / 0,69 | 0,09 / 0,63 |
| adim2@- | end_wrong | 105 | 15 | 4 | 12,1 | 14,9 | 7,5 | 13,9 | 19,4 | 0,48 / 0,60 | 0,09 / 0,73 |
| adim2@- | peak_wrong | 105 | 15 | 4 | 18,1 | 19,7 | 9,2 | 23,3 | 28,5 | 0,52 / 0,71 | 0,10 / 0,76 |
| adim2@- | end_received | 105 | 15 | 4 | 0,36 | 0,36 | 0,23 | 0,42 | 0,55 | 0,47 / 0,58 | 0,18 / 0,64 |
| adim2@- | peak_received | 105 | 15 | 4 | 0,48 | 0,44 | 0,31 | 0,69 | 0,67 | 0,56 / 0,69 | 0,27 / 0,63 |
| adim3@- | end_wrong | 105 | 15 | 4 | 12,0 | 14,4 | 7,5 | 13,9 | 18,9 | 0,50 / 0,60 | 0,12 / 0,73 |
| adim3@- | peak_wrong | 105 | 15 | 4 | 18,0 | 19,1 | 9,2 | 23,3 | 28,0 | 0,55 / 0,71 | 0,13 / 0,76 |
| adim3@- | end_received | 105 | 15 | 4 | 0,36 | 0,35 | 0,23 | 0,42 | 0,62 | 0,47 / 0,58 | 0,23 / 0,64 |
| adim3@- | peak_received | 105 | 15 | 4 | 0,47 | 0,42 | 0,31 | 0,69 | 0,72 | 0,66 / 0,69 | 0,32 / 0,63 |
| adim5@- | end_wrong | 105 | 15 | 4 | 10,7 | 11,9 | 7,5 | 13,9 | 17,7 | 0,66 / 0,60 | 0,28 / 0,73 |
| adim5@- | peak_wrong | 105 | 15 | 4 | 17,0 | 14,7 | 9,2 | 23,3 | 23,1 | 0,73 / 0,71 | 0,34 / 0,76 |
| adim5@- | end_received | 105 | 15 | 4 | 0,32 | 0,26 | 0,23 | 0,42 | 0,42 | 0,62 / 0,58 | 0,57 / 0,64 |
| adim5@- | peak_received | 105 | 15 | 4 | 0,41 | 0,30 | 0,31 | 0,69 | 0,39 | 0,86 / 0,69 | 0,59 / 0,63 |
| adim8@- | end_wrong | 105 | 15 | 4 | 9,7 | 9,7 | 7,5 | 13,9 | 16,3 | 0,74 / 0,60 | 0,44 / 0,73 |
| adim8@- | peak_wrong | 105 | 15 | 4 | 14,0 | 11,4 | 9,2 | 23,3 | 19,6 | 0,81 / 0,71 | 0,55 / 0,76 |
| adim8@- | end_received | 105 | 15 | 4 | 0,34 | 0,24 | 0,23 | 0,42 | 0,32 | 0,66 / 0,58 | 0,57 / 0,64 |
| adim8@- | peak_received | 105 | 15 | 4 | 0,33 | 0,28 | 0,31 | 0,69 | 0,35 | 0,90 / 0,69 | 0,62 / 0,63 |
| prova@0.1 | end_wrong | 105 | 15 | 4 | 12,0 | 14,9 | 7,5 | 13,9 | 22,2 | 0,46 / 0,60 | 0,12 / 0,73 |
| prova@0.1 | peak_wrong | 105 | 15 | 4 | 17,8 | 19,0 | 9,2 | 23,3 | 28,1 | 0,53 / 0,71 | 0,13 / 0,76 |
| prova@0.1 | end_received | 105 | 15 | 4 | 0,36 | 0,38 | 0,23 | 0,42 | 0,57 | 0,46 / 0,58 | 0,15 / 0,64 |
| prova@0.1 | peak_received | 105 | 15 | 4 | 0,47 | 0,46 | 0,31 | 0,69 | 0,65 | 0,60 / 0,69 | 0,25 / 0,63 |
| prova@0.25 | end_wrong | 105 | 15 | 4 | 11,4 | 13,9 | 7,5 | 13,9 | 18,7 | 0,55 / 0,60 | 0,14 / 0,73 |
| prova@0.25 | peak_wrong | 105 | 15 | 4 | 18,1 | 18,3 | 9,2 | 23,3 | 26,7 | 0,59 / 0,71 | 0,15 / 0,76 |
| prova@0.25 | end_received | 105 | 15 | 4 | 0,34 | 0,34 | 0,23 | 0,42 | 0,60 | 0,54 / 0,58 | 0,25 / 0,64 |
| prova@0.25 | peak_received | 105 | 15 | 4 | 0,46 | 0,40 | 0,31 | 0,69 | 0,58 | 0,75 / 0,69 | 0,34 / 0,63 |
| prova@0.5 | end_wrong | 105 | 15 | 4 | 11,0 | 12,0 | 7,5 | 13,9 | 14,9 | 0,61 / 0,60 | 0,28 / 0,73 |
| prova@0.5 | peak_wrong | 105 | 15 | 4 | 18,2 | 16,1 | 9,2 | 23,3 | 22,5 | 0,67 / 0,71 | 0,26 / 0,76 |
| prova@0.5 | end_received | 105 | 15 | 4 | 0,32 | 0,26 | 0,23 | 0,42 | 0,46 | 0,63 / 0,58 | 0,55 / 0,64 |
| prova@0.5 | peak_received | 105 | 15 | 4 | 0,44 | 0,31 | 0,31 | 0,69 | 0,45 | 0,84 / 0,69 | 0,57 / 0,63 |
| prova@0.75 | end_wrong | 105 | 15 | 4 | 10,6 | 10,2 | 7,5 | 13,9 | 11,2 | 0,65 / 0,60 | 0,39 / 0,73 |
| prova@0.75 | peak_wrong | 105 | 15 | 4 | 17,6 | 13,6 | 9,2 | 23,3 | 17,5 | 0,73 / 0,71 | 0,39 / 0,76 |
| prova@0.75 | end_received | 105 | 15 | 4 | 0,31 | 0,22 | 0,23 | 0,42 | 0,30 | 0,65 / 0,58 | 0,65 / 0,64 |
| prova@0.75 | peak_received | 105 | 15 | 4 | 0,42 | 0,27 | 0,31 | 0,69 | 0,38 | 0,87 / 0,69 | 0,64 / 0,63 |
| prova@0.9 | end_wrong | 105 | 15 | 4 | 10,2 | 10,8 | 7,5 | 13,9 | 14,5 | 0,70 / 0,60 | 0,37 / 0,73 |
| prova@0.9 | peak_wrong | 105 | 15 | 4 | 16,7 | 12,7 | 9,2 | 23,3 | 18,3 | 0,76 / 0,71 | 0,46 / 0,76 |
| prova@0.9 | end_received | 105 | 15 | 4 | 0,31 | 0,21 | 0,23 | 0,42 | 0,29 | 0,64 / 0,58 | 0,72 / 0,64 |
| prova@0.9 | peak_received | 105 | 15 | 4 | 0,39 | 0,25 | 0,31 | 0,69 | 0,38 | 0,89 / 0,69 | 0,71 / 0,63 |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|
| at_peak | lora1 | 60 | 7 | 19,8 | 12,0 | 8,8 | 37,6 | 0,84 / 0,86 |
| at_peak | lora3 | 93 | 11 | 19,8 | 7,2 | 9,9 | 33,9 | 0,74 / 0,80 |
| at_peak | ray | 117 | 14 | 23,8 | 9,3 | 9,9 | 31,4 | 0,45 / 0,79 |
| at_goal | lora1 | 60 | 7 | 14,6 | 9,4 | 9,6 | 30,5 | 0,82 / 0,83 |
| at_goal | lora3 | 93 | 11 | 15,0 | 7,0 | 9,5 | 27,6 | 0,71 / 0,81 |
| at_goal | ray | 117 | 14 | 20,3 | 8,8 | 9,5 | 25,7 | 0,44 / 0,80 |
| at_end | lora1 | 60 | 7 | 18,0 | 9,4 | 8,0 | 30,1 | 0,87 / 0,77 |
| at_end | lora3 | 93 | 11 | 19,9 | 6,5 | 8,5 | 27,1 | 0,71 / 0,74 |
| at_end | ray | 117 | 14 | 24,7 | 8,3 | 9,0 | 24,8 | 0,48 / 0,76 |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (117 grup; eşiği geçenlerin oranı 0,60)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 63 | 16 | 7 | 31 | 0,90 | 0,80 | 0,80 |
| her zaman uyar | 70 | 47 | 0 | 0 | 1,00 | 0,60 | 0,60 |
| kural türü benzerse uyar | 44 | 7 | 26 | 40 | 0,63 | 0,86 | 0,72 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (66 grup; eşiği geçenlerin oranı 0,36)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 22 | 15 | 2 | 27 | 0,92 | 0,59 | 0,74 |
| her zaman uyar | 24 | 42 | 0 | 0 | 1,00 | 0,36 | 0,36 |
| kural türü benzerse uyar | 11 | 7 | 13 | 35 | 0,46 | 0,61 | 0,70 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (117 grup; eşiği geçenlerin oranı 0,47)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 45 | 12 | 10 | 50 | 0,82 | 0,79 | 0,81 |
| her zaman uyar | 55 | 62 | 0 | 0 | 1,00 | 0,47 | 0,47 |
| kural türü benzerse uyar | 43 | 8 | 12 | 54 | 0,78 | 0,84 | 0,83 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (66 grup; eşiği geçenlerin oranı 0,21)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 11 | 11 | 3 | 41 | 0,79 | 0,50 | 0,79 |
| her zaman uyar | 14 | 52 | 0 | 0 | 1,00 | 0,21 | 0,21 |
| kural türü benzerse uyar | 11 | 7 | 3 | 45 | 0,79 | 0,61 | 0,85 |

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (125 grup; eşiği geçenlerin oranı 0,60)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 71 | 7 | 4 | 43 | 0,95 | 0,91 | 0,91 |
| her zaman uyar | 75 | 50 | 0 | 0 | 1,00 | 0,60 | 0,60 |
| kural türü benzerse uyar | 47 | 8 | 28 | 42 | 0,63 | 0,85 | 0,71 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (70 grup; eşiği geçenlerin oranı 0,36)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 25 | 6 | 0 | 39 | 1,00 | 0,81 | 0,91 |
| her zaman uyar | 25 | 45 | 0 | 0 | 1,00 | 0,36 | 0,36 |
| kural türü benzerse uyar | 12 | 8 | 13 | 37 | 0,48 | 0,60 | 0,70 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (125 grup; eşiği geçenlerin oranı 0,46)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 41 | 0 | 17 | 67 | 0,71 | 1,00 | 0,86 |
| her zaman uyar | 58 | 67 | 0 | 0 | 1,00 | 0,46 | 0,46 |
| kural türü benzerse uyar | 45 | 10 | 13 | 57 | 0,78 | 0,82 | 0,82 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (70 grup; eşiği geçenlerin oranı 0,20)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 9 | 0 | 5 | 56 | 0,64 | 1,00 | 0,93 |
| her zaman uyar | 14 | 56 | 0 | 0 | 1,00 | 0,20 | 0,20 |
| kural türü benzerse uyar | 11 | 9 | 3 | 47 | 0,79 | 0,55 | 0,83 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 4 | 10 | 10 | 8 | 9 | 12 | 8 | 3 | 8 | 5 | 8 | 0,79 |
| ayni-dil:ilgisiz | 4 | 10 | 10 | 16 | 15 | 20 | 16 | 7 | 9 | 4 | 6 | 0,71 |
| dil-gercek:benzer | 4 | 10 | 10 | 3 | 8 | 24 | 21 | 11 | 6 | 1 | 3 | 0,54 |
| dil-gercek:ilgisiz | 4 | 25 | 15 | 4 | 1 | 3 | 2 | 1 | 2 | 1 | 2 | 0,76 |
| dil:benzer | 4 | 10 | 10 | 9 | 15 | 45 | 36 | 32 | 9 | 0 | 4 | 0,37 |
| dil:ilgisiz | 4 | 25 | 15 | 9 | 4 | 6 | 5 | 1 | 6 | 3 | 5 | 0,73 |
| gercek | 4 | 15 | 15 | 5 | 22 | 66 | 56 | 57 | 15 | 0 | 1 | 0,14 |
| havuz | 4 | 5 | 5 | 5 | 41 | 91 | 74 | 88 | 5 | 0 | 0 | 0,03 |
| kardes | 4 | 15 | 15 | 12 | 34 | 76 | 64 | 75 | 15 | 0 | 0 | 0,02 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | OLMo-2-0425-1B | 2 | 2 | 12 | 13 | 16 | 14 | 5 | 2 | 1 | 2 | 0,73 |
| ayni-dil-gercek:ilgisiz | Phi-4-mini-instruct | 2 | 2 | 4 | 11 | 11 | 8 | 3 | 1 | 0 | 1 | 0,74 |
| ayni-dil-gercek:ilgisiz | Qwen3 | 4 | 4 | 9 | 7 | 12 | 8 | 2 | 4 | 3 | 4 | 0,83 |
| ayni-dil-gercek:ilgisiz | mGPT | 2 | 2 | 6 | 7 | 7 | 3 | 1 | 1 | 1 | 1 | 0,82 |
| ayni-dil:ilgisiz | OLMo-2-0425-1B | 2 | 2 | 18 | 16 | 21 | 20 | 8 | 2 | 1 | 1 | 0,73 |
| ayni-dil:ilgisiz | Phi-4-mini-instruct | 2 | 2 | 20 | 11 | 10 | 10 | 4 | 1 | 0 | 1 | 0,55 |
| ayni-dil:ilgisiz | Qwen3 | 4 | 4 | 16 | 16 | 21 | 15 | 7 | 4 | 2 | 3 | 0,75 |
| ayni-dil:ilgisiz | mGPT | 2 | 2 | 9 | 18 | 25 | 21 | 10 | 2 | 1 | 1 | 0,68 |
| dil-gercek:benzer | OLMo-2-0425-1B | 2 | 2 | 5 | 6 | 23 | 23 | 13 | 1 | 0 | 0 | 0,42 |
| dil-gercek:benzer | Phi-4-mini-instruct | 2 | 2 | 2 | 7 | 15 | 12 | 10 | 1 | 0 | 0 | 0,35 |
| dil-gercek:benzer | Qwen3 | 4 | 4 | 3 | 8 | 22 | 17 | 7 | 2 | 0 | 2 | 0,67 |
| dil-gercek:benzer | mGPT | 2 | 2 | 3 | 11 | 41 | 37 | 18 | 2 | 1 | 1 | 0,56 |
| dil-gercek:ilgisiz | OLMo-2-0425-1B | 5 | 3 | 10 | 2 | 4 | 3 | 2 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | Phi-4-mini-instruct | 5 | 3 | 2 | 1 | 2 | 1 | 1 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | Qwen3 | 10 | 6 | 4 | 1 | 3 | 2 | 1 | 2 | 1 | 2 | 0,76 |
| dil-gercek:ilgisiz | mGPT | 5 | 3 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | – |
| dil:benzer | OLMo-2-0425-1B | 2 | 2 | 7 | 9 | 28 | 26 | 25 | 1 | 0 | 0 | 0,11 |
| dil:benzer | Phi-4-mini-instruct | 2 | 2 | 13 | 12 | 43 | 26 | 26 | 2 | 0 | 1 | 0,50 |
| dil:benzer | Qwen3 | 4 | 4 | 8 | 16 | 53 | 41 | 39 | 4 | 0 | 2 | 0,36 |
| dil:benzer | mGPT | 2 | 2 | 7 | 23 | 48 | 44 | 30 | 2 | 0 | 1 | 0,39 |
| dil:ilgisiz | OLMo-2-0425-1B | 5 | 3 | 14 | 3 | 5 | 4 | 2 | 0 | 0 | 0 | – |
| dil:ilgisiz | Phi-4-mini-instruct | 5 | 3 | 7 | 7 | 9 | 8 | 2 | 1 | 0 | 1 | 0,72 |
| dil:ilgisiz | Qwen3 | 10 | 6 | 9 | 3 | 5 | 5 | 2 | 3 | 1 | 2 | 0,56 |
| dil:ilgisiz | mGPT | 5 | 3 | 7 | 5 | 9 | 4 | 0 | 2 | 2 | 2 | 0,99 |
| gercek | OLMo-2-0425-1B | 3 | 3 | 8 | 20 | 59 | 53 | 57 | 3 | 0 | 0 | 0,04 |
| gercek | Phi-4-mini-instruct | 3 | 3 | 3 | 23 | 66 | 55 | 52 | 3 | 0 | 1 | 0,24 |
| gercek | Qwen3 | 6 | 6 | 6 | 20 | 71 | 62 | 62 | 6 | 0 | 0 | 0,13 |
| gercek | mGPT | 3 | 3 | 4 | 29 | 64 | 47 | 55 | 3 | 0 | 0 | 0,14 |
| havuz | OLMo-2-0425-1B | 1 | 1 | 3 | 35 | 94 | 71 | 92 | 1 | 0 | 0 | 0,02 |
| havuz | Phi-4-mini-instruct | 1 | 1 | 7 | 44 | 93 | 73 | 92 | 1 | 0 | 0 | 0,01 |
| havuz | Qwen3 | 2 | 2 | 4 | 43 | 92 | 83 | 90 | 2 | 0 | 0 | 0,03 |
| havuz | mGPT | 1 | 1 | 8 | 40 | 81 | 60 | 75 | 1 | 0 | 0 | 0,08 |
| kardes | OLMo-2-0425-1B | 3 | 3 | 13 | 29 | 64 | 53 | 61 | 3 | 0 | 0 | 0,10 |
| kardes | Phi-4-mini-instruct | 3 | 3 | 15 | 32 | 72 | 65 | 73 | 3 | 0 | 0 | −0,02 |
| kardes | Qwen3 | 6 | 6 | 12 | 36 | 79 | 70 | 79 | 6 | 0 | 0 | 0,00 |
| kardes | mGPT | 3 | 3 | 8 | 40 | 85 | 62 | 83 | 3 | 0 | 0 | 0,03 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 10 | 0,94 | 0,13 | 0,18 | 0,15 | 0,05 |
| ayni-dil:ilgisiz | 10 | 0,85 | 0,35 | 0,54 | 0,46 | 0,17 |
| dil-gercek:benzer | 10 | 0,98 | 0,20 | 0,53 | 0,50 | 0,25 |
| dil-gercek:ilgisiz | 25 | 0,94 | 0,02 | 0,05 | 0,04 | 0,01 |
| dil:benzer | 10 | 0,90 | 0,39 | 1,13 | 0,89 | 0,86 |
| dil:ilgisiz | 25 | 0,87 | 0,09 | 0,16 | 0,13 | 0,04 |
| gercek | 15 | 0,96 | 0,54 | 1,45 | 1,23 | 1,27 |
| havuz | 5 | 0,94 | 0,93 | 1,96 | 1,60 | 1,89 |
| kardes | 15 | 0,88 | 0,87 | 1,87 | 1,60 | 1,86 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 10 | 10 / 4 | 9,0 [4,7; 13,5] · [6,9; 12,1] | 11,6 [7,6; 15,3] · [9,1; 14,3] | 2,6 [1,1; 4,4] · [1,8; 3,8] | 9,0 [5,8; 11,8] · [7,0; 10,4] |
| ayni-dil:ilgisiz | 10 | 10 / 4 | 15,5 [9,2; 22,3] · [12,9; 17,4] | 19,6 [13,5; 25,3] · [14,0; 23,1] | 7,2 [2,0; 13,0] · [5,2; 9,0] | 12,5 [8,7; 15,8] · [8,4; 14,4] |
| dil-gercek:benzer | 10 | 10 / 4 | 8,1 [2,8; 13,6] · [6,8; 9,8] | 24,4 [11,7; 36,9] · [17,5; 34,3] | 11,1 [3,3; 19,4] · [8,0; 16,0] | 13,3 [5,0; 22,9] · [7,4; 19,4] |
| dil-gercek:ilgisiz | 25 | 15 / 4 | 1,1 [0,4; 1,8] · [0,4; 1,7] | 2,7 [1,3; 4,1] · [1,4; 3,7] | 0,8 [0,2; 1,5] · [0,2; 1,3] | 1,9 [1,0; 2,9] · [1,2; 2,4] |
| dil:benzer | 10 | 10 / 4 | 15,0 [7,3; 22,9] · [10,1; 19,9] | 44,9 [30,7; 58,5] · [33,2; 51,3] | 31,6 [17,2; 46,3] · [25,4; 36,8] | 13,4 [8,2; 19,0] · [7,4; 17,6] |
| dil:ilgisiz | 25 | 15 / 4 | 4,4 [2,4; 6,6] · [3,2; 6,1] | 6,5 [4,3; 8,6] · [4,9; 8,8] | 1,5 [0,7; 2,3] · [0,6; 1,9] | 5,0 [3,1; 6,9] · [3,2; 7,7] |
| gercek | 15 | 15 / 4 | 22,4 [17,4; 27,4] · [19,9; 27,0] | 66,1 [57,2; 74,5] · [60,9; 69,7] | 57,5 [47,3; 66,9] · [53,5; 60,7] | 8,6 [3,7; 14,1] · [5,1; 11,9] |
| havuz | 5 | 5 / 4 | 40,8 [37,6; 43,7] · [37,1; 43,3] | 90,6 [85,8; 94,4] · [84,5; 93,4] | 87,8 [81,2; 93,1] · [79,5; 91,9] | 2,8 [1,1; 4,6] · [1,4; 4,8] |
| kardes | 15 | 15 / 4 | 34,4 [29,3; 39,3] · [30,1; 38,2] | 75,9 [65,2; 85,4] · [67,9; 81,8] | 75,0 [63,4; 85,0] · [66,4; 80,4] | 0,9 [−0,6; 2,6] · [−0,1; 2,4] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 10 / 25 | 10,6 [2,4; 18,9] · [5,1; 14,5] | 38,5 [24,3; 52,0] · [27,6; 45,6] | 30,1 [15,5; 44,9] · [23,6; 35,1] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 10 / 25 | 7,0 [1,9; 12,5] · [5,2; 9,4] | 21,7 [9,1; 33,7] · [15,0; 33,2] | 10,3 [2,8; 18,7] · [7,0; 16,0] |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| OLMo-2-0425-1B · en_number [be_present] · ters | 7,0 | 0,245 (10) | 0,005 | 49 | 0,390 | 0,013 | 1: 0,00 · 3: 0,01 · 5: 0,05 · 7: 0,12 · 10: 0,25 · 15: 0,18 · 20: 0,09 · 30: 0,03 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| OLMo-2-0425-1B · es_gender [new] · ters | 12,3 | 0,469 (10) | 0,011 | 43 | 0,047 | 0,003 | 1: 0,00 · 3: 0,01 · 5: 0,10 · 7: 0,36 · 10: 0,47 · 15: 0,09 · 20: 0,02 · 30: 0,03 · 40: 0,03 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| OLMo-2-0425-1B · es_number [be] · ters | 6,0 | 0,603 (7) | 0,006 | 93 | 0,039 | 0,002 | 1: 0,00 · 3: 0,01 · 5: 0,25 · 7: 0,60 · 10: 0,29 · 15: 0,06 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,00 · 80: 0,00 · 160: 0,01 |
| Phi-4-mini-instruct · en_number [be_present] · ters | 5,0 | 0,438 (5) | 0,026 | 17 | 0,458 | 0,024 | 1: 0,01 · 3: 0,25 · 5: 0,44 · 7: 0,42 · 10: 0,26 · 15: 0,11 · 20: 0,06 · 30: 0,02 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,03 |
| Phi-4-mini-instruct · es_gender [new] · ters | 15,0 | 0,611 (3) | 0,041 | 15 | 0,362 | 0,026 | 1: 0,01 · 3: 0,61 · 5: 0,40 · 7: 0,20 · 10: 0,18 · 15: 0,10 · 20: 0,03 · 30: 0,02 · 40: 0,02 · 60: 0,01 · 80: 0,02 · 160: 0,04 |
| Phi-4-mini-instruct · es_number [be] · ters | 4,0 | 0,498 (5) | 0,025 | 20 | 0,132 | 0,014 | 1: 0,03 · 3: 0,18 · 5: 0,50 · 7: 0,24 · 10: 0,06 · 15: 0,05 · 20: 0,03 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,02 · 160: 0,02 |
| Qwen3-0.6B-Base · en_number [be_present] · ters | 5,7 | 0,386 (10) | 0,009 | 41 | 0,276 | 0,014 | 1: 0,00 · 3: 0,02 · 5: 0,08 · 7: 0,28 · 10: 0,39 · 15: 0,08 · 20: 0,03 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-0.6B-Base · es_gender [new] · ters | 11,7 | 0,242 (10) | 0,021 | 12 | 0,278 | 0,016 | 1: 0,00 · 3: 0,02 · 5: 0,07 · 7: 0,20 · 10: 0,24 · 15: 0,06 · 20: 0,03 · 30: 0,03 · 40: 0,03 · 60: 0,02 · 80: 0,02 · 160: 0,02 |
| Qwen3-0.6B-Base · es_number [be] · ters | 6,3 | 0,142 (7) | 0,012 | 12 | 0,056 | 0,007 | 1: 0,00 · 3: 0,01 · 5: 0,05 · 7: 0,14 · 10: 0,13 · 15: 0,05 · 20: 0,02 · 30: 0,02 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-1.7B-Base · en_number [be_present] · ters | 6,0 | 0,301 (10) | 0,009 | 35 | 0,214 | 0,011 | 1: 0,00 · 3: 0,03 · 5: 0,11 · 7: 0,26 · 10: 0,30 · 15: 0,09 · 20: 0,04 · 30: 0,02 · 40: 0,01 · 60: 0,00 · 80: 0,00 · 160: 0,01 |
| Qwen3-1.7B-Base · es_gender [new] · ters | 14,0 | 0,298 (10) | 0,012 | 25 | 0,297 | 0,010 | 1: 0,00 · 3: 0,03 · 5: 0,10 · 7: 0,25 · 10: 0,30 · 15: 0,08 · 20: 0,04 · 30: 0,02 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-1.7B-Base · es_number [be] · ters | 5,7 | 0,188 (10) | 0,009 | 20 | 0,087 | 0,006 | 1: 0,00 · 3: 0,03 · 5: 0,07 · 7: 0,16 · 10: 0,19 · 15: 0,07 · 20: 0,03 · 30: 0,01 · 40: 0,01 · 60: 0,00 · 80: 0,00 · 160: 0,01 |
| mGPT · en_number [be_present] · ters | 5,7 | 0,513 (7) | 0,004 | 115 | 0,172 | 0,004 | 1: 0,00 · 3: 0,01 · 5: 0,11 · 7: 0,51 · 10: 0,43 · 15: 0,13 · 20: 0,07 · 30: 0,05 · 40: 0,03 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| mGPT · es_gender [new] · ters | 10,7 | 0,838 (7) | 0,010 | 84 | 0,406 | 0,014 | 1: 0,00 · 3: 0,00 · 5: 0,10 · 7: 0,84 · 10: 0,54 · 15: 0,12 · 20: 0,06 · 30: 0,03 · 40: 0,03 · 60: 0,02 · 80: 0,02 · 160: 0,01 |
| mGPT · es_number [be] · ters | 6,0 | 0,190 (10) | 0,005 | 36 | 0,082 | 0,005 | 1: 0,00 · 3: 0,00 · 5: 0,04 · 7: 0,12 · 10: 0,19 · 15: 0,09 · 20: 0,03 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,00 · 160: 0,01 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| OLMo-2-0425-1B · en_number [be_present] · ters | NVIDIA A100-SXM4-40GB · 32 | 68 | 30 | 59 | – | 252 | 182 | 17 |
| OLMo-2-0425-1B · es_gender [new] · ters | NVIDIA A100-SXM4-40GB · 32 | 49 | 29 | 51 | – | 239 | 164 | 15 |
| OLMo-2-0425-1B · es_number [be] · ters | NVIDIA A100-SXM4-40GB · 32 | 69 | 27 | 56 | – | 254 | 175 | 17 |
| Phi-4-mini-instruct · en_number [be_present] · ters | NVIDIA A100-SXM4-40GB · 32 | 38 | 27 | 53 | – | 209 | 148 | 14 |
| Phi-4-mini-instruct · es_gender [new] · ters | NVIDIA A100-SXM4-40GB · 32 | 36 | 20 | 42 | – | 198 | 137 | 13 |
| Phi-4-mini-instruct · es_number [be] · ters | NVIDIA A100-SXM4-40GB · 32 | 41 | 22 | 45 | – | 201 | 139 | 13 |
| Qwen3-0.6B-Base · en_number [be_present] · ters | NVIDIA A100-SXM4-40GB · 32 | 30 | 16 | 32 | – | 211 | 139 | 13 |
| Qwen3-0.6B-Base · es_gender [new] · ters | NVIDIA A100-SXM4-40GB · 32 | 11 | 16 | 32 | – | 208 | 134 | 12 |
| Qwen3-0.6B-Base · es_number [be] · ters | NVIDIA A100-SXM4-40GB · 32 | 29 | 14 | 30 | – | 211 | 137 | 13 |
| Qwen3-1.7B-Base · en_number [be_present] · ters | NVIDIA A100-SXM4-40GB · 32 | 65 | 41 | 80 | – | 337 | 233 | 22 |
| Qwen3-1.7B-Base · es_gender [new] · ters | NVIDIA A100-SXM4-40GB · 32 | 46 | 17 | 33 | – | 154 | 105 | 10 |
| Qwen3-1.7B-Base · es_number [be] · ters | NVIDIA A100-SXM4-40GB · 32 | 45 | 31 | 62 | – | 343 | 231 | 21 |
| mGPT · en_number [be_present] · ters | NVIDIA A100-SXM4-40GB · 32 | 59 | 34 | 65 | – | 271 | 192 | 18 |
| mGPT · es_gender [new] · ters | NVIDIA A100-SXM4-40GB · 32 | 58 | 32 | 64 | – | 276 | 196 | 18 |
| mGPT · es_number [be] · ters | NVIDIA A100-SXM4-40GB · 32 | 63 | 31 | 58 | – | 279 | 193 | 18 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
