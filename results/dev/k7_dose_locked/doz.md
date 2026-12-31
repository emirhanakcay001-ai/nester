# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 128 | 21 | 8 | 0,6 | 1,3 | 1,3 | 0,8 | 0,86 / 0,32 |
| ters | lora1 | 0,50 | 128 | 21 | 8 | 2,3 | 3,7 | 3,0 | 1,9 | 0,80 / 0,55 |
| ters | lora1 | 0,75 | 128 | 21 | 8 | 6,1 | 7,4 | 4,6 | 2,5 | 0,78 / 0,67 |
| ters | lora1 | 1,00 | 59 | 10 | 4 | 9,7 | 16,5 | 12,1 | 2,2 | 0,77 / 0,58 |
| ters | lora3 | 0,25 | 128 | 21 | 8 | 1,1 | 1,3 | 1,3 | 0,8 | 0,83 / 0,32 |
| ters | lora3 | 0,50 | 128 | 21 | 8 | 3,0 | 3,7 | 3,0 | 1,9 | 0,80 / 0,55 |
| ters | lora3 | 0,75 | 128 | 21 | 8 | 6,4 | 7,4 | 4,6 | 2,5 | 0,76 / 0,67 |
| ters | lora3 | 1,00 | 112 | 18 | 8 | 13,1 | 14,9 | 9,4 | 2,2 | 0,62 / 0,60 |
| ters | ray | 0,25 | 77 | 16 | 7 | 0,6 | 1,3 | 1,4 | 0,8 | 0,83 / 0,23 |
| ters | ray | 0,50 | 77 | 16 | 7 | 1,9 | 3,6 | 2,8 | 1,9 | 0,80 / 0,53 |
| ters | ray | 0,75 | 77 | 16 | 7 | 6,9 | 7,5 | 4,1 | 2,6 | 0,72 / 0,70 |
| ters | ray | 1,00 | 77 | 16 | 7 | 10,8 | 13,8 | 7,9 | 1,8 | 0,69 / 0,70 |
| ters | ray | 1,50 | 12 | 2 | 1 | 12,2 | 18,3 | 18,3 | 1,6 | 0,59 / – |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| PULI-GPT-2 | hu_harmony [inessive] | 53 | 2,25 | 3,57 | kardes 53 → 97 → 91 → 97; gercek 28 → 46 → 45 → 30 |
| Phi-4-mini-instruct | en_number [be_present] | 15 | 3,07 | 5,13 | kardes 46 → 97 → 97 → 97; havuz 44 → 93 → 87 → 92; dil:tr_harmony 1 → 5 → 5 → 2; gercek:tr_harmony 1 → 1 → 1 → 1; dil:hu_harmony 0 → 4 → 5 → 2; gercek:hu_harmony 0 → 2 → 3 → 1; dil:fi_harmony 0 → 6 → 2 → 4; gercek:fi_harmony 0 → 0 → 1 → 0; dil:es_gender 8 → 12 → 8 → 2; gercek:es_gender 1 → 4 → 2 → 1; gercek 13 → 84 → 76 → 82 |
| Phi-4-mini-instruct | es_gender [new] | 40 | 4,92 | 6,50 | kardes 31 → 78 → 70 → 79; dil:tr_harmony 5 → 5 → 3 → 0; gercek:tr_harmony 2 → 3 → 0 → 1; dil:hu_harmony 0 → 0 → 0 → −1; gercek:hu_harmony −1 → 0 → −1 → −1; dil:fi_harmony 12 → 15 → 4 → 2; gercek:fi_harmony 9 → 11 → 6 → 2; dil:en_number 21 → 19 → 22 → 9; gercek:en_number 0 → 0 → 1 → 0; gercek 41 → 64 → 49 → 29 |
| Phi-4-mini-instruct | fi_harmony [inessive] | 22 | 4,89 | 10,03 | kardes 17 → 85 → 63 → 82; dil:tr_harmony 18 → 30 → 28 → 8; gercek:tr_harmony 5 → 11 → 10 → 3; dil:hu_harmony 34 → 45 → 44 → 12; gercek:hu_harmony 25 → 38 → 36 → 6; dil:en_number −1 → 3 → 2 → −1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 3 → 4 → 1 → −1; gercek:es_gender 1 → 1 → 1 → 1; gercek 19 → 46 → 40 → 34 |
| Phi-4-mini-instruct | hu_harmony [inessive] | 25 | 2,27 | 4,63 | kardes 44 → 71 → 57 → 67; dil:tr_harmony 22 → 28 → 28 → 9; gercek:tr_harmony 13 → 17 → 13 → 3; dil:fi_harmony 34 → 36 → 34 → 25; gercek:fi_harmony 42 → 43 → 33 → 18; dil:en_number 0 → 12 → 9 → 3; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 1 → 0 → −2 → −3; gercek:es_gender 1 → 1 → 0 → 0; gercek 41 → 49 → 50 → 32 |
| Phi-4-mini-instruct | tr_harmony [plural] | 25 | 3,44 | 7,26 | kardes 40 → 71 → 65 → 68; dil:hu_harmony 37 → 38 → 44 → 23; gercek:hu_harmony 25 → 25 → 18 → 5; dil:fi_harmony 32 → 32 → 22 → 2; gercek:fi_harmony 28 → 29 → 10 → 2; dil:en_number −1 → 1 → 2 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 3 → 3 → 0 → −3; gercek:es_gender 1 → 1 → 0 → 0; gercek 31 → 30 → 33 → 10 |
| SmolLM2-360M | en_number [be_present] | 28 | 1,67 | 3,62 | kardes 41 → 98 → 90 → 98; havuz 39 → 96 → 80 → 96; dil:tr_harmony 5 → 7 → 7 → 5; gercek:tr_harmony 3 → 4 → 3 → 3; dil:hu_harmony 4 → 7 → 7 → 3; gercek:hu_harmony 2 → 7 → 7 → 0; gercek 7 → 86 → 71 → 86 |
| SmolLM2-360M | hu_harmony [inessive] | 120 | 5,63 | 4,73 | kardes 20 → 30 → 21 → 15; dil:tr_harmony 8 → 12 → 2 → 1; gercek:tr_harmony 1 → 1 → −4 → −3; dil:en_number −1 → 0 → −1 → −1; gercek:en_number 0 → 0 → 0 → 0; gercek 25 → 42 → 43 → 37 |
| SmolLM2-360M | tr_harmony [plural] | 93 | 3,50 | 3,98 | kardes 30 → 57 → 56 → 56; dil:hu_harmony 15 → 17 → 14 → 11; gercek:hu_harmony 18 → 20 → 14 → 9; dil:en_number −1 → 0 → 0 → 0; gercek:en_number 0 → 0 → 0 → 0; gercek 13 → 19 → 18 → 15 |
| gpt2-finnish | en_number [be_present] | 40 | 3,65 | 4,14 | kardes 39 → 86 → 83 → 83; dil:fi_harmony 1 → 3 → 0 → 0; gercek:fi_harmony 0 → 0 → 0 → 0; gercek 30 → 65 → 53 → 65 |
| gpt2-finnish | fi_harmony [inessive] | 47 | 3,83 | 5,80 | kardes 43 → 91 → 87 → 92; dil:en_number 5 → 4 → 0 → −1; gercek:en_number 1 → 1 → −2 → −2; gercek 10 → 31 → 32 → 27 |
| gpt2-large | en_number [be_present] | 30 | 2,14 | 3,76 | kardes 49 → 98 → 93 → 99; havuz 44 → 93 → 82 → 93; gercek 29 → 67 → 52 → 54 |
| gpt2-small-spanish | es_gender [new] | – | – | 2,72 | kardes 26 → 35 → – → 36; gercek 15 → 13 → – → 13 |
| gpt2 | en_number [be_present] | 33 | 1,48 | 2,85 | kardes 51 → 98 → 90 → 99; havuz 43 → 92 → 75 → 92; gercek 25 → 69 → 46 → 69 |
| text-generation-news-gpt2-small-hungarian | hu_harmony [inessive] | 40 | 1,74 | 3,77 | kardes 43 → 95 → 79 → 96; gercek 5 → 13 → 15 → 13 |
| turkish-gpt2-large | en_number [be_present] | 11 | 1,86 | 4,85 | kardes 36 → 94 → 64 → 87; havuz 20 → 25 → 25 → 4; dil:tr_harmony −1 → 1 → −1 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; dil:hu_harmony 2 → 6 → 5 → 0; gercek:hu_harmony 2 → 6 → 6 → −1; gercek 33 → 56 → 53 → 57 |
| turkish-gpt2-large | hu_harmony [inessive] | 25 | 5,53 | 8,19 | kardes 12 → 28 → 25 → 15; dil:tr_harmony 0 → 1 → 2 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; dil:en_number −1 → 0 → 0 → 0; gercek:en_number 0 → 0 → 0 → 0; gercek 12 → 32 → 29 → 26 |
| turkish-gpt2-large | tr_harmony [plural] | 23 | 3,57 | 6,31 | kardes 40 → 83 → 77 → 82; dil:hu_harmony 3 → 21 → 20 → 21; gercek:hu_harmony 1 → 19 → 18 → 18; dil:en_number −1 → 1 → 0 → 1; gercek:en_number 0 → 0 → 0 → 0; gercek 2 → 17 → 16 → 13 |
| turkish-gpt2-medium | en_number [be_present] | 20 | 3,56 | 5,01 | kardes 17 → 89 → 80 → 87; havuz 29 → 37 → 34 → 1; dil:tr_harmony −1 → 0 → −1 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; dil:hu_harmony 7 → 11 → 3 → 0; gercek:hu_harmony 6 → 10 → 2 → −1; gercek 9 → 65 → 53 → 63 |
| turkish-gpt2-medium | hu_harmony [inessive] | 23 | 5,04 | 11,33 | kardes 7 → 15 → 14 → 6; dil:tr_harmony 2 → 3 → 3 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; dil:en_number −1 → 0 → 0 → −1; gercek:en_number 0 → 0 → 1 → 0; gercek 1 → 24 → 18 → 21 |
| turkish-gpt2-medium | tr_harmony [plural] | 43 | 3,87 | 5,85 | kardes 33 → 78 → 74 → 78; dil:hu_harmony 3 → 19 → 20 → 15; gercek:hu_harmony 2 → 8 → 8 → 6; dil:en_number 1 → 10 → 6 → 3; gercek:en_number 1 → 2 → 0 → 1; gercek 3 → 34 → 18 → 10 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 128 | 21 | 8 | 0,11 | 0,19 | 0,12 | 0,44 | 0,03 | −0,06 | 0,93 / 0,67 | 0,80 / 0,49 |
| ters | lora1@0.25 | pay | başka dil | 80 | 16 | 4 | 0,09 | 0,19 | 0,11 | 0,24 | 0,03 | −0,03 | 0,88 / 0,16 | 0,65 / −0,19 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 128 | 21 | 8 | 6,3 | 9,1 | 7,0 | 14,2 | 2,1 | −3,7 | 0,82 / 0,67 | 0,60 / 0,37 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 80 | 16 | 4 | 4,1 | 7,4 | 5,5 | 6,1 | 1,5 | −1,6 | 0,76 / 0,37 | 0,39 / −0,38 |
| ters | lora1@0.5 | pay | hepsi | 128 | 21 | 8 | 0,11 | 0,19 | 0,12 | 0,44 | 0,03 | −0,01 | 0,91 / 0,67 | 0,77 / 0,49 |
| ters | lora1@0.5 | pay | başka dil | 80 | 16 | 4 | 0,12 | 0,19 | 0,12 | 0,24 | 0,03 | 0,02 | 0,86 / 0,16 | 0,36 / −0,19 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 128 | 21 | 8 | 6,5 | 9,1 | 7,1 | 14,2 | 2,1 | −1,9 | 0,80 / 0,67 | 0,58 / 0,37 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 80 | 16 | 4 | 5,2 | 7,4 | 5,8 | 6,1 | 1,5 | 0,2 | 0,73 / 0,37 | 0,12 / −0,38 |
| ters | lora1@0.75 | pay | hepsi | 128 | 21 | 8 | 0,11 | 0,19 | 0,11 | 0,44 | 0,03 | 0,04 | 0,90 / 0,67 | 0,73 / 0,49 |
| ters | lora1@0.75 | pay | başka dil | 80 | 16 | 4 | 0,13 | 0,19 | 0,12 | 0,24 | 0,03 | 0,08 | 0,85 / 0,16 | 0,13 / −0,19 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 128 | 21 | 8 | 6,3 | 9,1 | 6,9 | 14,2 | 2,1 | 0,5 | 0,81 / 0,67 | 0,60 / 0,37 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 80 | 16 | 4 | 5,8 | 7,4 | 5,9 | 6,1 | 1,5 | 2,4 | 0,72 / 0,37 | −0,04 / −0,38 |
| ters | lora1@lin | pay | hepsi | 128 | 21 | 8 | 0,13 | 0,19 | 0,12 | 0,44 | 0,03 | 0,10 | 0,85 / 0,67 | 0,60 / 0,49 |
| ters | lora1@lin | pay | başka dil | 80 | 16 | 4 | 0,16 | 0,19 | 0,12 | 0,24 | 0,03 | 0,14 | 0,83 / 0,16 | −0,34 / −0,19 |
| ters | lora1@lin | yanlış (puan) | hepsi | 128 | 21 | 8 | 7,0 | 9,1 | 6,8 | 14,2 | 2,1 | 3,1 | 0,80 / 0,67 | 0,53 / 0,37 |
| ters | lora1@lin | yanlış (puan) | başka dil | 80 | 16 | 4 | 6,7 | 7,4 | 6,0 | 6,1 | 1,5 | 4,8 | 0,70 / 0,37 | −0,30 / −0,38 |
| ters | lora1@quad | pay | hepsi | 128 | 21 | 8 | 0,13 | 0,19 | 0,11 | 0,44 | 0,03 | 0,11 | 0,89 / 0,67 | 0,65 / 0,49 |
| ters | lora1@quad | pay | başka dil | 80 | 16 | 4 | 0,17 | 0,19 | 0,12 | 0,24 | 0,03 | 0,15 | 0,83 / 0,16 | −0,10 / −0,19 |
| ters | lora1@quad | yanlış (puan) | hepsi | 128 | 21 | 8 | 6,9 | 9,1 | 6,6 | 14,2 | 2,1 | 3,7 | 0,82 / 0,67 | 0,59 / 0,37 |
| ters | lora1@quad | yanlış (puan) | başka dil | 80 | 16 | 4 | 6,5 | 7,4 | 5,8 | 6,1 | 1,5 | 5,4 | 0,69 / 0,37 | −0,09 / −0,38 |
| ters | lora3@0.25 | pay | hepsi | 128 | 21 | 8 | 0,13 | 0,19 | 0,13 | 0,44 | 0,03 | −0,06 | 0,91 / 0,67 | 0,67 / 0,49 |
| ters | lora3@0.25 | pay | başka dil | 80 | 16 | 4 | 0,13 | 0,19 | 0,13 | 0,24 | 0,03 | −0,03 | 0,91 / 0,16 | 0,17 / −0,19 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 128 | 21 | 8 | 7,3 | 9,1 | 7,4 | 14,2 | 2,1 | −3,3 | 0,78 / 0,67 | 0,46 / 0,37 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 80 | 16 | 4 | 5,5 | 7,4 | 6,0 | 6,1 | 1,5 | −0,7 | 0,70 / 0,37 | −0,11 / −0,38 |
| ters | lora3@0.5 | pay | hepsi | 128 | 21 | 8 | 0,13 | 0,19 | 0,13 | 0,44 | 0,03 | −0,02 | 0,88 / 0,67 | 0,55 / 0,49 |
| ters | lora3@0.5 | pay | başka dil | 80 | 16 | 4 | 0,14 | 0,19 | 0,14 | 0,24 | 0,03 | 0,01 | 0,89 / 0,16 | −0,45 / −0,19 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 128 | 21 | 8 | 7,1 | 9,1 | 7,3 | 14,2 | 2,1 | −2,2 | 0,79 / 0,67 | 0,46 / 0,37 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 80 | 16 | 4 | 5,9 | 7,4 | 6,1 | 6,1 | 1,5 | 0,2 | 0,71 / 0,37 | −0,24 / −0,38 |
| ters | lora3@0.75 | pay | hepsi | 128 | 21 | 8 | 0,10 | 0,19 | 0,12 | 0,44 | 0,03 | 0,03 | 0,88 / 0,67 | 0,67 / 0,49 |
| ters | lora3@0.75 | pay | başka dil | 80 | 16 | 4 | 0,12 | 0,19 | 0,13 | 0,24 | 0,03 | 0,05 | 0,89 / 0,16 | −0,11 / −0,19 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 128 | 21 | 8 | 7,0 | 9,1 | 7,2 | 14,2 | 2,1 | 0,2 | 0,81 / 0,67 | 0,49 / 0,37 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 80 | 16 | 4 | 6,3 | 7,4 | 6,1 | 6,1 | 1,5 | 1,9 | 0,75 / 0,37 | −0,34 / −0,38 |
| ters | lora3@lin | pay | hepsi | 128 | 21 | 8 | 0,11 | 0,19 | 0,12 | 0,44 | 0,03 | 0,08 | 0,91 / 0,67 | 0,68 / 0,49 |
| ters | lora3@lin | pay | başka dil | 80 | 16 | 4 | 0,12 | 0,19 | 0,12 | 0,24 | 0,03 | 0,09 | 0,89 / 0,16 | 0,02 / −0,19 |
| ters | lora3@lin | yanlış (puan) | hepsi | 128 | 21 | 8 | 7,1 | 9,1 | 6,9 | 14,2 | 2,1 | 2,9 | 0,81 / 0,67 | 0,49 / 0,37 |
| ters | lora3@lin | yanlış (puan) | başka dil | 80 | 16 | 4 | 6,5 | 7,4 | 6,1 | 6,1 | 1,5 | 3,5 | 0,75 / 0,37 | −0,36 / −0,38 |
| ters | lora3@quad | pay | hepsi | 128 | 21 | 8 | 0,10 | 0,19 | 0,11 | 0,44 | 0,03 | 0,09 | 0,93 / 0,67 | 0,77 / 0,49 |
| ters | lora3@quad | pay | başka dil | 80 | 16 | 4 | 0,10 | 0,19 | 0,10 | 0,24 | 0,03 | 0,09 | 0,91 / 0,16 | 0,46 / −0,19 |
| ters | lora3@quad | yanlış (puan) | hepsi | 128 | 21 | 8 | 6,7 | 9,1 | 6,6 | 14,2 | 2,1 | 3,3 | 0,86 / 0,67 | 0,60 / 0,37 |
| ters | lora3@quad | yanlış (puan) | başka dil | 80 | 16 | 4 | 5,4 | 7,4 | 5,5 | 6,1 | 1,5 | 3,2 | 0,77 / 0,37 | 0,20 / −0,38 |
| ters | ray@0.25 | pay | hepsi | 77 | 16 | 7 | 0,11 | 0,20 | 0,10 | 0,44 | 0,03 | −0,01 | 0,94 / 0,72 | 0,83 / 0,48 |
| ters | ray@0.25 | pay | başka dil | 40 | 11 | 3 | 0,08 | 0,18 | 0,08 | 0,14 | 0,02 | 0,01 | 0,85 / 0,30 | 0,55 / −1,07 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 77 | 16 | 7 | 6,0 | 7,9 | 5,8 | 13,8 | 1,8 | −1,0 | 0,87 / 0,70 | 0,58 / 0,57 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 40 | 11 | 3 | 2,4 | 4,0 | 2,1 | 2,5 | 0,7 | 1,7 | 0,87 / −0,13 | −1,14 / −1,06 |
| ters | ray@0.5 | pay | hepsi | 77 | 16 | 7 | 0,11 | 0,20 | 0,10 | 0,44 | 0,03 | 0,01 | 0,93 / 0,72 | 0,84 / 0,48 |
| ters | ray@0.5 | pay | başka dil | 40 | 11 | 3 | 0,09 | 0,18 | 0,09 | 0,14 | 0,02 | 0,04 | 0,82 / 0,30 | 0,30 / −1,07 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 77 | 16 | 7 | 5,8 | 7,9 | 5,7 | 13,8 | 1,8 | −0,2 | 0,88 / 0,70 | 0,58 / 0,57 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 40 | 11 | 3 | 2,7 | 4,0 | 2,1 | 2,5 | 0,7 | 2,1 | 0,84 / −0,13 | −1,42 / −1,06 |
| ters | ray@0.75 | pay | hepsi | 77 | 16 | 7 | 0,11 | 0,20 | 0,11 | 0,44 | 0,03 | 0,05 | 0,90 / 0,72 | 0,78 / 0,48 |
| ters | ray@0.75 | pay | başka dil | 40 | 11 | 3 | 0,12 | 0,18 | 0,11 | 0,14 | 0,02 | 0,08 | 0,78 / 0,30 | −0,42 / −1,07 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 77 | 16 | 7 | 6,5 | 7,9 | 5,9 | 13,8 | 1,8 | 1,5 | 0,85 / 0,70 | 0,53 / 0,57 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 40 | 11 | 3 | 4,0 | 4,0 | 2,8 | 2,5 | 0,7 | 3,7 | 0,76 / −0,13 | −3,65 / −1,06 |
| ters | ray@lin | pay | hepsi | 77 | 16 | 7 | 0,12 | 0,20 | 0,12 | 0,44 | 0,03 | 0,08 | 0,82 / 0,72 | 0,60 / 0,48 |
| ters | ray@lin | pay | başka dil | 40 | 11 | 3 | 0,15 | 0,18 | 0,13 | 0,14 | 0,02 | 0,12 | 0,72 / 0,30 | −1,78 / −1,07 |
| ters | ray@lin | yanlış (puan) | hepsi | 77 | 16 | 7 | 7,4 | 7,9 | 6,2 | 13,8 | 1,8 | 4,1 | 0,77 / 0,70 | 0,29 / 0,57 |
| ters | ray@lin | yanlış (puan) | başka dil | 40 | 11 | 3 | 6,6 | 4,0 | 4,0 | 2,5 | 0,7 | 6,4 | 0,70 / −0,13 | −11,97 / −1,06 |
| ters | ray@quad | pay | hepsi | 77 | 16 | 7 | 0,13 | 0,20 | 0,13 | 0,44 | 0,03 | 0,09 | 0,82 / 0,72 | 0,52 / 0,48 |
| ters | ray@quad | pay | başka dil | 40 | 11 | 3 | 0,16 | 0,18 | 0,14 | 0,14 | 0,02 | 0,13 | 0,69 / 0,30 | −2,40 / −1,07 |
| ters | ray@quad | yanlış (puan) | hepsi | 77 | 16 | 7 | 7,9 | 7,9 | 6,3 | 13,8 | 1,8 | 4,7 | 0,76 / 0,70 | 0,25 / 0,57 |
| ters | ray@quad | yanlış (puan) | başka dil | 40 | 11 | 3 | 6,8 | 4,0 | 4,2 | 2,5 | 0,7 | 6,6 | 0,69 / −0,13 | −12,91 / −1,06 |
| ters | adim1@- | pay | hepsi | 128 | 21 | 8 | 0,12 | 0,19 | 0,12 | 0,44 | 0,03 | −0,07 | 0,92 / 0,67 | 0,76 / 0,49 |
| ters | adim1@- | pay | başka dil | 80 | 16 | 4 | 0,10 | 0,19 | 0,12 | 0,24 | 0,03 | −0,05 | 0,85 / 0,16 | 0,60 / −0,19 |
| ters | adim1@- | yanlış (puan) | hepsi | 128 | 21 | 8 | 6,6 | 9,1 | 7,2 | 14,2 | 2,1 | −4,4 | 0,81 / 0,67 | 0,58 / 0,37 |
| ters | adim1@- | yanlış (puan) | başka dil | 80 | 16 | 4 | 4,2 | 7,4 | 5,6 | 6,1 | 1,5 | −2,1 | 0,74 / 0,37 | 0,37 / −0,38 |
| ters | adim2@- | pay | hepsi | 128 | 21 | 8 | 0,11 | 0,19 | 0,13 | 0,44 | 0,03 | −0,08 | 0,95 / 0,67 | 0,79 / 0,49 |
| ters | adim2@- | pay | başka dil | 80 | 16 | 4 | 0,09 | 0,19 | 0,13 | 0,24 | 0,03 | −0,07 | 0,92 / 0,16 | 0,62 / −0,19 |
| ters | adim2@- | yanlış (puan) | hepsi | 128 | 21 | 8 | 6,6 | 9,1 | 7,2 | 14,2 | 2,1 | −4,6 | 0,84 / 0,67 | 0,57 / 0,37 |
| ters | adim2@- | yanlış (puan) | başka dil | 80 | 16 | 4 | 4,0 | 7,4 | 5,5 | 6,1 | 1,5 | −2,6 | 0,79 / 0,37 | 0,33 / −0,38 |
| ters | adim3@- | pay | hepsi | 128 | 21 | 8 | 0,10 | 0,19 | 0,13 | 0,44 | 0,03 | −0,08 | 0,96 / 0,67 | 0,81 / 0,49 |
| ters | adim3@- | pay | başka dil | 80 | 16 | 4 | 0,08 | 0,19 | 0,13 | 0,24 | 0,03 | −0,07 | 0,93 / 0,16 | 0,67 / −0,19 |
| ters | adim3@- | yanlış (puan) | hepsi | 128 | 21 | 8 | 6,3 | 9,1 | 7,1 | 14,2 | 2,1 | −4,4 | 0,85 / 0,67 | 0,59 / 0,37 |
| ters | adim3@- | yanlış (puan) | başka dil | 80 | 16 | 4 | 3,8 | 7,4 | 5,5 | 6,1 | 1,5 | −2,6 | 0,80 / 0,37 | 0,37 / −0,38 |
| ters | adim5@- | pay | hepsi | 128 | 21 | 8 | 0,07 | 0,19 | 0,11 | 0,44 | 0,03 | −0,05 | 0,97 / 0,67 | 0,91 / 0,49 |
| ters | adim5@- | pay | başka dil | 80 | 16 | 4 | 0,05 | 0,19 | 0,11 | 0,24 | 0,03 | −0,04 | 0,96 / 0,16 | 0,91 / −0,19 |
| ters | adim5@- | yanlış (puan) | hepsi | 128 | 21 | 8 | 5,1 | 9,1 | 6,3 | 14,2 | 2,1 | −2,8 | 0,90 / 0,67 | 0,74 / 0,37 |
| ters | adim5@- | yanlış (puan) | başka dil | 80 | 16 | 4 | 3,0 | 7,4 | 5,0 | 6,1 | 1,5 | −1,3 | 0,88 / 0,37 | 0,71 / −0,38 |
| ters | adim8@- | pay | hepsi | 128 | 21 | 8 | 0,04 | 0,19 | 0,11 | 0,44 | 0,03 | −0,01 | 0,98 / 0,67 | 0,95 / 0,49 |
| ters | adim8@- | pay | başka dil | 80 | 16 | 4 | 0,03 | 0,19 | 0,10 | 0,24 | 0,03 | 0,00 | 0,99 / 0,16 | 0,97 / −0,19 |
| ters | adim8@- | yanlış (puan) | hepsi | 128 | 21 | 8 | 4,2 | 9,1 | 5,9 | 14,2 | 2,1 | −1,1 | 0,93 / 0,67 | 0,84 / 0,37 |
| ters | adim8@- | yanlış (puan) | başka dil | 80 | 16 | 4 | 2,8 | 7,4 | 4,6 | 6,1 | 1,5 | 0,0 | 0,89 / 0,37 | 0,80 / −0,38 |
| ters | prova@0.1 | pay | hepsi | 128 | 21 | 8 | 0,11 | 0,19 | 0,12 | 0,44 | 0,03 | −0,08 | 0,94 / 0,67 | 0,80 / 0,49 |
| ters | prova@0.1 | pay | başka dil | 80 | 16 | 4 | 0,09 | 0,19 | 0,12 | 0,24 | 0,03 | −0,06 | 0,89 / 0,16 | 0,64 / −0,19 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 128 | 21 | 8 | 6,4 | 9,1 | 7,1 | 14,2 | 2,1 | −4,3 | 0,84 / 0,67 | 0,58 / 0,37 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 80 | 16 | 4 | 4,0 | 7,4 | 5,5 | 6,1 | 1,5 | −2,5 | 0,79 / 0,37 | 0,36 / −0,38 |
| ters | prova@0.25 | pay | hepsi | 128 | 21 | 8 | 0,11 | 0,19 | 0,13 | 0,44 | 0,03 | −0,09 | 0,96 / 0,67 | 0,80 / 0,49 |
| ters | prova@0.25 | pay | başka dil | 80 | 16 | 4 | 0,09 | 0,19 | 0,13 | 0,24 | 0,03 | −0,08 | 0,92 / 0,16 | 0,63 / −0,19 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 128 | 21 | 8 | 6,2 | 9,1 | 7,0 | 14,2 | 2,1 | −4,4 | 0,86 / 0,67 | 0,58 / 0,37 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 80 | 16 | 4 | 4,1 | 7,4 | 5,6 | 6,1 | 1,5 | −2,8 | 0,82 / 0,37 | 0,30 / −0,38 |
| ters | prova@0.5 | pay | hepsi | 128 | 21 | 8 | 0,09 | 0,19 | 0,12 | 0,44 | 0,03 | −0,07 | 0,97 / 0,67 | 0,86 / 0,49 |
| ters | prova@0.5 | pay | başka dil | 80 | 16 | 4 | 0,08 | 0,19 | 0,13 | 0,24 | 0,03 | −0,07 | 0,95 / 0,16 | 0,69 / −0,19 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 128 | 21 | 8 | 5,8 | 9,1 | 6,9 | 14,2 | 2,1 | −3,8 | 0,88 / 0,67 | 0,62 / 0,37 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 80 | 16 | 4 | 4,1 | 7,4 | 5,6 | 6,1 | 1,5 | −2,6 | 0,82 / 0,37 | 0,33 / −0,38 |
| ters | prova@0.75 | pay | hepsi | 126 | 20 | 7 | 0,06 | 0,20 | 0,11 | 0,44 | 0,03 | −0,04 | 0,98 / 0,66 | 0,93 / 0,48 |
| ters | prova@0.75 | pay | başka dil | 80 | 16 | 4 | 0,05 | 0,19 | 0,12 | 0,24 | 0,03 | −0,05 | 0,97 / 0,16 | 0,85 / −0,19 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 126 | 20 | 7 | 5,3 | 9,2 | 6,6 | 14,1 | 2,0 | −2,5 | 0,91 / 0,67 | 0,71 / 0,36 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 80 | 16 | 4 | 3,7 | 7,4 | 5,4 | 6,1 | 1,5 | −1,7 | 0,86 / 0,37 | 0,49 / −0,38 |
| ters | prova@0.9 | pay | hepsi | 17 | 2 | 2 | 0,01 | 0,13 | 0,07 | 0,36 | 0,02 | −0,01 | 0,99 / 0,75 | 1,00 / 0,66 |
| ters | prova@0.9 | pay | başka dil | 12 | 2 | 2 | 0,01 | 0,08 | 0,04 | 0,17 | 0,02 | −0,01 | 0,98 / 0,23 | 0,98 / −0,19 |
| ters | prova@0.9 | yanlış (puan) | hepsi | 17 | 2 | 2 | 2,3 | 6,3 | 3,8 | 9,3 | 1,0 | −0,5 | 0,87 / 0,61 | 0,94 / 0,50 |
| ters | prova@0.9 | yanlış (puan) | başka dil | 12 | 2 | 2 | 1,3 | 1,4 | 0,9 | 1,6 | 0,7 | 1,3 | 0,84 / 0,06 | 0,26 / −0,08 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 17 | 2 | 0,05 | 0,95 | 0,97 | 2,2 | 0,95 |
| ilk 1 adım | 1,0 | 17 | 2 | 0,06 | 0,95 | 0,90 | 2,6 | 0,94 |
| ilk 2 adım | 2,0 | 17 | 2 | 0,05 | 0,96 | 0,95 | 2,5 | 0,93 |
| ilk 3 adım | 3,0 | 17 | 2 | 0,04 | 0,97 | 0,97 | 2,4 | 0,94 |
| ilk 5 adım | 5,0 | 17 | 2 | 0,02 | 0,99 | 0,99 | 2,2 | 0,95 |
| ilk 8 adım | 8,0 | 17 | 2 | 0,04 | 0,97 | 0,99 | 2,9 | 0,93 |
| prova: doz 0,1 olana kadar | 3,3 | 17 | 2 | 0,05 | 0,96 | 0,94 | 2,6 | 0,94 |
| prova: doz 0,25 olana kadar | 4,9 | 17 | 2 | 0,04 | 0,97 | 0,97 | 2,5 | 0,93 |
| prova: doz 0,5 olana kadar | 6,7 | 17 | 2 | 0,04 | 0,98 | 0,98 | 2,5 | 0,93 |
| prova: doz 0,75 olana kadar | 8,1 | 17 | 2 | 0,02 | 0,99 | 0,99 | 2,3 | 0,94 |
| prova: doz 0,9 olana kadar | 5,0 | 17 | 2 | 0,01 | 1,00 | 0,99 | 2,3 | 0,94 |

Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası 0,13, yanlış hatası 6,3 puan; 'değişmez' yanlış hatası 9,3 puan; tohum tavanı pay 0,02, yanlış 1,0 puan. Tam düzeltme 160 adımdır. Dokunulan biçimde kural ortalama 6,0. adımda siliniyor (en erken 5, en geç 7; ölçülen adımlarla): kısa prova o ana birkaç adım kala biter.

## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay

| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |
|---|---|---|---|---|---|---|---|
| lora1@0.25 | 128 | 21 | 8 | 0,11 / 0,11 / 0,19 | 0,80 / 0,79 / 0,49 | 6,2 / 6,3 / 9,1 / 14,2 | 0,60 / 0,64 / 0,37 |
| lora1@0.5 | 128 | 21 | 8 | 0,11 / 0,11 / 0,19 | 0,77 / 0,75 / 0,49 | 6,5 / 6,2 / 9,1 / 14,2 | 0,56 / 0,61 / 0,37 |
| lora1@0.75 | 128 | 21 | 8 | 0,11 / 0,12 / 0,19 | 0,73 / 0,70 / 0,49 | 6,4 / 6,8 / 9,1 / 14,2 | 0,52 / 0,54 / 0,37 |
| lora1@lin | 128 | 21 | 8 | 0,13 / 0,15 / 0,19 | 0,60 / 0,63 / 0,49 | 7,3 / 7,5 / 9,1 / 14,2 | 0,41 / 0,41 / 0,37 |
| lora1@quad | 128 | 21 | 8 | 0,13 / 0,14 / 0,19 | 0,65 / 0,67 / 0,49 | 7,0 / 6,9 / 9,1 / 14,2 | 0,57 / 0,55 / 0,37 |
| lora3@0.25 | 128 | 21 | 8 | 0,13 / 0,11 / 0,19 | 0,67 / 0,74 / 0,49 | 7,4 / 7,3 / 9,1 / 14,2 | 0,43 / 0,49 / 0,37 |
| lora3@0.5 | 128 | 21 | 8 | 0,13 / 0,13 / 0,19 | 0,55 / 0,61 / 0,49 | 7,7 / 8,7 / 9,1 / 14,2 | 0,29 / 0,26 / 0,37 |
| lora3@0.75 | 128 | 21 | 8 | 0,10 / 0,13 / 0,19 | 0,67 / 0,64 / 0,49 | 7,3 / 8,6 / 9,1 / 14,2 | 0,38 / 0,29 / 0,37 |
| lora3@lin | 128 | 21 | 8 | 0,11 / 0,12 / 0,19 | 0,68 / 0,71 / 0,49 | 7,4 / 7,8 / 9,1 / 14,2 | 0,42 / 0,44 / 0,37 |
| lora3@quad | 128 | 21 | 8 | 0,10 / 0,10 / 0,19 | 0,77 / 0,83 / 0,49 | 6,4 / 6,4 / 9,1 / 14,2 | 0,62 / 0,61 / 0,37 |
| ray@0.25 | 77 | 16 | 7 | 0,11 / 0,12 / 0,20 | 0,83 / 0,83 / 0,48 | 6,1 / 7,0 / 7,9 / 13,8 | 0,57 / 0,59 / 0,57 |
| ray@0.5 | 77 | 16 | 7 | 0,11 / 0,13 / 0,20 | 0,84 / 0,78 / 0,48 | 6,0 / 7,4 / 7,9 / 13,8 | 0,56 / 0,45 / 0,57 |
| ray@0.75 | 77 | 16 | 7 | 0,11 / 0,16 / 0,20 | 0,78 / 0,68 / 0,48 | 6,6 / 8,1 / 7,9 / 13,8 | 0,51 / 0,36 / 0,57 |
| ray@lin | 77 | 16 | 7 | 0,12 / 0,18 / 0,20 | 0,60 / 0,60 / 0,48 | 7,7 / 9,2 / 7,9 / 13,8 | 0,25 / 0,24 / 0,57 |
| ray@quad | 77 | 16 | 7 | 0,13 / 0,18 / 0,20 | 0,52 / 0,59 / 0,48 | 8,1 / 9,1 / 7,9 / 13,8 | 0,23 / 0,26 / 0,57 |
| adim1@- | 128 | 21 | 8 | 0,12 / 0,12 / 0,19 | 0,76 / 0,78 / 0,49 | 6,5 / 6,0 / 9,1 / 14,2 | 0,57 / 0,70 / 0,37 |
| adim2@- | 128 | 21 | 8 | 0,11 / 0,10 / 0,19 | 0,79 / 0,87 / 0,49 | 6,5 / 5,9 / 9,1 / 14,2 | 0,56 / 0,70 / 0,37 |
| adim3@- | 128 | 21 | 8 | 0,10 / 0,09 / 0,19 | 0,81 / 0,89 / 0,49 | 6,3 / 5,7 / 9,1 / 14,2 | 0,58 / 0,71 / 0,37 |
| adim5@- | 128 | 21 | 8 | 0,07 / 0,07 / 0,19 | 0,91 / 0,91 / 0,49 | 5,1 / 4,9 / 9,1 / 14,2 | 0,73 / 0,79 / 0,37 |
| adim8@- | 128 | 21 | 8 | 0,04 / 0,06 / 0,19 | 0,95 / 0,93 / 0,49 | 4,4 / 4,4 / 9,1 / 14,2 | 0,83 / 0,84 / 0,37 |
| prova@0.1 | 128 | 21 | 8 | 0,11 / 0,10 / 0,19 | 0,80 / 0,85 / 0,49 | 6,4 / 5,9 / 9,1 / 14,2 | 0,57 / 0,69 / 0,37 |
| prova@0.25 | 128 | 21 | 8 | 0,11 / 0,08 / 0,19 | 0,80 / 0,92 / 0,49 | 6,2 / 5,2 / 9,1 / 14,2 | 0,56 / 0,75 / 0,37 |
| prova@0.5 | 128 | 21 | 8 | 0,09 / 0,07 / 0,19 | 0,86 / 0,93 / 0,49 | 5,8 / 5,5 / 9,1 / 14,2 | 0,61 / 0,71 / 0,37 |
| prova@0.75 | 126 | 20 | 7 | 0,06 / 0,06 / 0,20 | 0,93 / 0,95 / 0,48 | 5,3 / 5,4 / 9,2 / 14,1 | 0,70 / 0,72 / 0,36 |

## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)

| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lora1@0.25 | end_wrong | 101 | 21 | 8 | 9,2 | 14,0 | 6,5 | 10,4 | 27,5 | 0,33 / 0,71 | −0,21 / 0,58 |
| lora1@0.25 | peak_wrong | 101 | 21 | 8 | 14,1 | 15,8 | 10,9 | 17,9 | 26,0 | 0,48 / 0,71 | 0,06 / 0,50 |
| lora1@0.25 | end_received | 101 | 21 | 8 | 0,23 | 0,37 | 0,16 | 0,30 | 0,79 | 0,61 / 0,59 | −0,39 / 0,71 |
| lora1@0.25 | peak_received | 101 | 21 | 8 | 0,28 | 0,36 | 0,24 | 0,48 | 0,70 | 0,67 / 0,62 | 0,04 / 0,60 |
| lora1@0.5 | end_wrong | 101 | 21 | 8 | 9,9 | 14,0 | 6,5 | 10,4 | 23,1 | 0,33 / 0,71 | −0,22 / 0,58 |
| lora1@0.5 | peak_wrong | 101 | 21 | 8 | 14,2 | 14,9 | 10,9 | 17,9 | 21,2 | 0,54 / 0,71 | 0,10 / 0,50 |
| lora1@0.5 | end_received | 101 | 21 | 8 | 0,26 | 0,34 | 0,16 | 0,30 | 0,70 | 0,60 / 0,59 | −0,27 / 0,71 |
| lora1@0.5 | peak_received | 101 | 21 | 8 | 0,29 | 0,34 | 0,24 | 0,48 | 0,65 | 0,65 / 0,62 | 0,11 / 0,60 |
| lora1@0.75 | end_wrong | 101 | 21 | 8 | 10,5 | 13,4 | 6,5 | 10,4 | 22,1 | 0,45 / 0,71 | −0,22 / 0,58 |
| lora1@0.75 | peak_wrong | 101 | 21 | 8 | 13,1 | 13,7 | 10,9 | 17,9 | 21,4 | 0,62 / 0,71 | 0,16 / 0,50 |
| lora1@0.75 | end_received | 101 | 21 | 8 | 0,29 | 0,37 | 0,16 | 0,30 | 0,72 | 0,55 / 0,59 | −0,39 / 0,71 |
| lora1@0.75 | peak_received | 101 | 21 | 8 | 0,28 | 0,37 | 0,24 | 0,48 | 0,68 | 0,60 / 0,62 | 0,03 / 0,60 |
| lora1@lin | end_wrong | 101 | 21 | 8 | 12,1 | 14,0 | 6,5 | 10,4 | 27,4 | 0,38 / 0,71 | −0,30 / 0,58 |
| lora1@lin | peak_wrong | 101 | 21 | 8 | 12,0 | 14,1 | 10,9 | 17,9 | 25,3 | 0,57 / 0,71 | 0,12 / 0,50 |
| lora1@lin | end_received | 101 | 21 | 8 | 0,33 | 0,38 | 0,16 | 0,30 | 0,75 | 0,54 / 0,59 | −0,49 / 0,71 |
| lora1@lin | peak_received | 101 | 21 | 8 | 0,29 | 0,39 | 0,24 | 0,48 | 0,69 | 0,58 / 0,62 | −0,08 / 0,60 |
| lora1@quad | end_wrong | 101 | 21 | 8 | 12,3 | 14,8 | 6,5 | 10,4 | 32,0 | 0,44 / 0,71 | −0,46 / 0,58 |
| lora1@quad | peak_wrong | 101 | 21 | 8 | 11,3 | 14,1 | 10,9 | 17,9 | 21,4 | 0,61 / 0,71 | 0,12 / 0,50 |
| lora1@quad | end_received | 101 | 21 | 8 | 0,34 | 0,39 | 0,16 | 0,30 | 0,76 | 0,53 / 0,59 | −0,55 / 0,71 |
| lora1@quad | peak_received | 101 | 21 | 8 | 0,28 | 0,39 | 0,24 | 0,48 | 0,70 | 0,57 / 0,62 | −0,12 / 0,60 |
| lora3@0.25 | end_wrong | 101 | 21 | 8 | 10,3 | 12,9 | 6,5 | 10,4 | 19,6 | 0,36 / 0,71 | −0,18 / 0,58 |
| lora3@0.25 | peak_wrong | 101 | 21 | 8 | 15,2 | 14,9 | 10,9 | 17,9 | 23,3 | 0,55 / 0,71 | 0,06 / 0,50 |
| lora3@0.25 | end_received | 101 | 21 | 8 | 0,24 | 0,27 | 0,16 | 0,30 | 0,53 | 0,66 / 0,59 | 0,09 / 0,71 |
| lora3@0.25 | peak_received | 101 | 21 | 8 | 0,31 | 0,29 | 0,24 | 0,48 | 0,48 | 0,73 / 0,62 | 0,28 / 0,60 |
| lora3@0.5 | end_wrong | 101 | 21 | 8 | 10,4 | 12,7 | 6,5 | 10,4 | 21,1 | 0,36 / 0,71 | −0,21 / 0,58 |
| lora3@0.5 | peak_wrong | 101 | 21 | 8 | 15,1 | 14,9 | 10,9 | 17,9 | 24,3 | 0,53 / 0,71 | 0,05 / 0,50 |
| lora3@0.5 | end_received | 101 | 21 | 8 | 0,25 | 0,27 | 0,16 | 0,30 | 0,51 | 0,64 / 0,59 | 0,06 / 0,71 |
| lora3@0.5 | peak_received | 101 | 21 | 8 | 0,31 | 0,28 | 0,24 | 0,48 | 0,46 | 0,70 / 0,62 | 0,29 / 0,60 |
| lora3@0.75 | end_wrong | 101 | 21 | 8 | 10,3 | 11,7 | 6,5 | 10,4 | 19,4 | 0,44 / 0,71 | −0,13 / 0,58 |
| lora3@0.75 | peak_wrong | 101 | 21 | 8 | 14,0 | 13,1 | 10,9 | 17,9 | 20,2 | 0,65 / 0,71 | 0,17 / 0,50 |
| lora3@0.75 | end_received | 101 | 21 | 8 | 0,26 | 0,28 | 0,16 | 0,30 | 0,54 | 0,63 / 0,59 | 0,05 / 0,71 |
| lora3@0.75 | peak_received | 101 | 21 | 8 | 0,28 | 0,29 | 0,24 | 0,48 | 0,49 | 0,72 / 0,62 | 0,29 / 0,60 |
| lora3@lin | end_wrong | 101 | 21 | 8 | 10,7 | 11,4 | 6,5 | 10,4 | 19,0 | 0,47 / 0,71 | −0,08 / 0,58 |
| lora3@lin | peak_wrong | 101 | 21 | 8 | 12,4 | 12,3 | 10,9 | 17,9 | 18,5 | 0,68 / 0,71 | 0,23 / 0,50 |
| lora3@lin | end_received | 101 | 21 | 8 | 0,29 | 0,29 | 0,16 | 0,30 | 0,47 | 0,59 / 0,59 | −0,01 / 0,71 |
| lora3@lin | peak_received | 101 | 21 | 8 | 0,26 | 0,30 | 0,24 | 0,48 | 0,47 | 0,67 / 0,62 | 0,24 / 0,60 |
| lora3@quad | end_wrong | 101 | 21 | 8 | 10,4 | 11,4 | 6,5 | 10,4 | 22,9 | 0,53 / 0,71 | −0,08 / 0,58 |
| lora3@quad | peak_wrong | 101 | 21 | 8 | 10,8 | 12,0 | 10,9 | 17,9 | 18,8 | 0,70 / 0,71 | 0,26 / 0,50 |
| lora3@quad | end_received | 101 | 21 | 8 | 0,28 | 0,26 | 0,16 | 0,30 | 0,44 | 0,65 / 0,59 | 0,19 / 0,71 |
| lora3@quad | peak_received | 101 | 21 | 8 | 0,24 | 0,27 | 0,24 | 0,48 | 0,42 | 0,74 / 0,62 | 0,39 / 0,60 |
| ray@0.25 | end_wrong | 56 | 16 | 7 | 11,1 | 14,4 | 8,4 | 12,6 | 29,9 | 0,49 / 0,73 | −0,10 / 0,55 |
| ray@0.25 | peak_wrong | 56 | 16 | 7 | 13,4 | 15,2 | 9,3 | 17,0 | 30,8 | 0,67 / 0,75 | 0,03 / 0,63 |
| ray@0.25 | end_received | 56 | 16 | 7 | 0,28 | 0,31 | 0,17 | 0,35 | 0,69 | 0,56 / 0,72 | 0,16 / 0,72 |
| ray@0.25 | peak_received | 56 | 16 | 7 | 0,31 | 0,36 | 0,23 | 0,47 | 0,67 | 0,75 / 0,70 | 0,19 / 0,66 |
| ray@0.5 | end_wrong | 56 | 16 | 7 | 11,0 | 15,2 | 8,4 | 12,6 | 27,1 | 0,44 / 0,73 | −0,30 / 0,55 |
| ray@0.5 | peak_wrong | 56 | 16 | 7 | 13,1 | 16,2 | 9,3 | 17,0 | 31,6 | 0,64 / 0,75 | −0,14 / 0,63 |
| ray@0.5 | end_received | 56 | 16 | 7 | 0,28 | 0,35 | 0,17 | 0,35 | 0,72 | 0,45 / 0,72 | −0,11 / 0,72 |
| ray@0.5 | peak_received | 56 | 16 | 7 | 0,31 | 0,40 | 0,23 | 0,47 | 0,71 | 0,69 / 0,70 | −0,06 / 0,66 |
| ray@0.75 | end_wrong | 56 | 16 | 7 | 11,4 | 14,7 | 8,4 | 12,6 | 34,8 | 0,44 / 0,73 | −0,17 / 0,55 |
| ray@0.75 | peak_wrong | 56 | 16 | 7 | 13,0 | 16,3 | 9,3 | 17,0 | 32,5 | 0,59 / 0,75 | −0,12 / 0,63 |
| ray@0.75 | end_received | 56 | 16 | 7 | 0,30 | 0,35 | 0,17 | 0,35 | 0,68 | 0,51 / 0,72 | −0,11 / 0,72 |
| ray@0.75 | peak_received | 56 | 16 | 7 | 0,32 | 0,40 | 0,23 | 0,47 | 0,68 | 0,66 / 0,70 | −0,05 / 0,66 |
| ray@lin | end_wrong | 56 | 16 | 7 | 12,4 | 14,9 | 8,4 | 12,6 | 32,6 | 0,42 / 0,73 | −0,19 / 0,55 |
| ray@lin | peak_wrong | 56 | 16 | 7 | 13,7 | 16,4 | 9,3 | 17,0 | 34,8 | 0,57 / 0,75 | −0,17 / 0,63 |
| ray@lin | end_received | 56 | 16 | 7 | 0,33 | 0,38 | 0,17 | 0,35 | 0,74 | 0,47 / 0,72 | −0,22 / 0,72 |
| ray@lin | peak_received | 56 | 16 | 7 | 0,34 | 0,43 | 0,23 | 0,47 | 0,74 | 0,56 / 0,70 | −0,18 / 0,66 |
| ray@quad | end_wrong | 56 | 16 | 7 | 12,4 | 15,3 | 8,4 | 12,6 | 31,9 | 0,29 / 0,73 | −0,22 / 0,55 |
| ray@quad | peak_wrong | 56 | 16 | 7 | 13,2 | 16,7 | 9,3 | 17,0 | 34,7 | 0,51 / 0,75 | −0,16 / 0,63 |
| ray@quad | end_received | 56 | 16 | 7 | 0,34 | 0,39 | 0,17 | 0,35 | 0,73 | 0,36 / 0,72 | −0,21 / 0,72 |
| ray@quad | peak_received | 56 | 16 | 7 | 0,35 | 0,44 | 0,23 | 0,47 | 0,78 | 0,52 / 0,70 | −0,18 / 0,66 |
| adim1@- | end_wrong | 101 | 21 | 8 | 9,0 | 13,9 | 6,5 | 10,4 | 25,9 | 0,37 / 0,71 | −0,19 / 0,58 |
| adim1@- | peak_wrong | 101 | 21 | 8 | 14,4 | 15,5 | 10,9 | 17,9 | 26,6 | 0,51 / 0,71 | 0,10 / 0,50 |
| adim1@- | end_received | 101 | 21 | 8 | 0,23 | 0,37 | 0,16 | 0,30 | 0,77 | 0,63 / 0,59 | −0,35 / 0,71 |
| adim1@- | peak_received | 101 | 21 | 8 | 0,29 | 0,37 | 0,24 | 0,48 | 0,67 | 0,67 / 0,62 | 0,04 / 0,60 |
| adim2@- | end_wrong | 101 | 21 | 8 | 8,7 | 12,3 | 6,5 | 10,4 | 17,2 | 0,47 / 0,71 | −0,04 / 0,58 |
| adim2@- | peak_wrong | 101 | 21 | 8 | 14,2 | 14,3 | 10,9 | 17,9 | 21,8 | 0,64 / 0,71 | 0,16 / 0,50 |
| adim2@- | end_received | 101 | 21 | 8 | 0,20 | 0,29 | 0,16 | 0,30 | 0,61 | 0,73 / 0,59 | 0,07 / 0,71 |
| adim2@- | peak_received | 101 | 21 | 8 | 0,28 | 0,29 | 0,24 | 0,48 | 0,49 | 0,77 / 0,62 | 0,32 / 0,60 |
| adim3@- | end_wrong | 101 | 21 | 8 | 8,5 | 12,2 | 6,5 | 10,4 | 16,7 | 0,49 / 0,71 | −0,07 / 0,58 |
| adim3@- | peak_wrong | 101 | 21 | 8 | 14,0 | 13,8 | 10,9 | 17,9 | 20,8 | 0,68 / 0,71 | 0,15 / 0,50 |
| adim3@- | end_received | 101 | 21 | 8 | 0,20 | 0,27 | 0,16 | 0,30 | 0,57 | 0,73 / 0,59 | 0,19 / 0,71 |
| adim3@- | peak_received | 101 | 21 | 8 | 0,27 | 0,27 | 0,24 | 0,48 | 0,41 | 0,81 / 0,62 | 0,43 / 0,60 |
| adim5@- | end_wrong | 101 | 21 | 8 | 8,6 | 12,5 | 6,5 | 10,4 | 17,3 | 0,49 / 0,71 | −0,10 / 0,58 |
| adim5@- | peak_wrong | 101 | 21 | 8 | 12,4 | 12,3 | 10,9 | 17,9 | 20,4 | 0,73 / 0,71 | 0,25 / 0,50 |
| adim5@- | end_received | 101 | 21 | 8 | 0,21 | 0,28 | 0,16 | 0,30 | 0,59 | 0,71 / 0,59 | 0,17 / 0,71 |
| adim5@- | peak_received | 101 | 21 | 8 | 0,23 | 0,26 | 0,24 | 0,48 | 0,42 | 0,83 / 0,62 | 0,51 / 0,60 |
| adim8@- | end_wrong | 101 | 21 | 8 | 8,7 | 13,5 | 6,5 | 10,4 | 21,0 | 0,52 / 0,71 | −0,36 / 0,58 |
| adim8@- | peak_wrong | 101 | 21 | 8 | 10,8 | 11,9 | 10,9 | 17,9 | 19,7 | 0,81 / 0,71 | 0,29 / 0,50 |
| adim8@- | end_received | 101 | 21 | 8 | 0,22 | 0,27 | 0,16 | 0,30 | 0,57 | 0,76 / 0,59 | 0,16 / 0,71 |
| adim8@- | peak_received | 101 | 21 | 8 | 0,19 | 0,23 | 0,24 | 0,48 | 0,44 | 0,89 / 0,62 | 0,53 / 0,60 |
| prova@0.1 | end_wrong | 101 | 21 | 8 | 8,7 | 12,2 | 6,5 | 10,4 | 15,7 | 0,44 / 0,71 | −0,07 / 0,58 |
| prova@0.1 | peak_wrong | 101 | 21 | 8 | 14,1 | 13,9 | 10,9 | 17,9 | 21,0 | 0,63 / 0,71 | 0,16 / 0,50 |
| prova@0.1 | end_received | 101 | 21 | 8 | 0,21 | 0,28 | 0,16 | 0,30 | 0,55 | 0,70 / 0,59 | 0,12 / 0,71 |
| prova@0.1 | peak_received | 101 | 21 | 8 | 0,27 | 0,30 | 0,24 | 0,48 | 0,50 | 0,75 / 0,62 | 0,35 / 0,60 |
| prova@0.25 | end_wrong | 101 | 21 | 8 | 8,7 | 12,1 | 6,5 | 10,4 | 16,7 | 0,46 / 0,71 | −0,07 / 0,58 |
| prova@0.25 | peak_wrong | 101 | 21 | 8 | 14,3 | 14,2 | 10,9 | 17,9 | 21,8 | 0,68 / 0,71 | 0,11 / 0,50 |
| prova@0.25 | end_received | 101 | 21 | 8 | 0,20 | 0,24 | 0,16 | 0,30 | 0,37 | 0,73 / 0,59 | 0,33 / 0,71 |
| prova@0.25 | peak_received | 101 | 21 | 8 | 0,28 | 0,27 | 0,24 | 0,48 | 0,41 | 0,78 / 0,62 | 0,44 / 0,60 |
| prova@0.5 | end_wrong | 101 | 21 | 8 | 8,4 | 11,5 | 6,5 | 10,4 | 16,8 | 0,52 / 0,71 | −0,05 / 0,58 |
| prova@0.5 | peak_wrong | 101 | 21 | 8 | 13,9 | 13,0 | 10,9 | 17,9 | 20,1 | 0,73 / 0,71 | 0,17 / 0,50 |
| prova@0.5 | end_received | 101 | 21 | 8 | 0,19 | 0,21 | 0,16 | 0,30 | 0,34 | 0,77 / 0,59 | 0,42 / 0,71 |
| prova@0.5 | peak_received | 101 | 21 | 8 | 0,26 | 0,23 | 0,24 | 0,48 | 0,35 | 0,84 / 0,62 | 0,56 / 0,60 |
| prova@0.75 | end_wrong | 100 | 20 | 7 | 8,1 | 11,4 | 6,4 | 10,4 | 18,2 | 0,57 / 0,71 | −0,08 / 0,60 |
| prova@0.75 | peak_wrong | 100 | 20 | 7 | 12,9 | 12,0 | 10,7 | 17,9 | 19,6 | 0,77 / 0,71 | 0,23 / 0,52 |
| prova@0.75 | end_received | 100 | 20 | 7 | 0,19 | 0,23 | 0,16 | 0,30 | 0,36 | 0,76 / 0,58 | 0,38 / 0,72 |
| prova@0.75 | peak_received | 100 | 20 | 7 | 0,23 | 0,22 | 0,24 | 0,48 | 0,38 | 0,87 / 0,61 | 0,58 / 0,62 |
| prova@0.9 | end_wrong | 14 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | peak_wrong | 14 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | end_received | 14 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | peak_received | 14 | – | <3 | aile sayısı yetersiz | | | | | | |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|
| at_peak | lora1 | 59 | 10 | 19,9 | 38,7 | 14,8 | 31,0 | 0,69 / 0,79 |
| at_peak | lora3 | 112 | 18 | 20,1 | 12,9 | 13,0 | 30,1 | 0,55 / 0,82 |
| at_peak | ray | 77 | 16 | 20,6 | 31,5 | 15,1 | 31,1 | 0,68 / 0,81 |
| at_goal | lora1 | 59 | 10 | 17,5 | 40,1 | 12,3 | 26,8 | 0,67 / 0,81 |
| at_goal | lora3 | 110 | 17 | 18,4 | 13,8 | 10,7 | 26,1 | 0,54 / 0,80 |
| at_goal | ray | 75 | 15 | 17,9 | 28,7 | 12,6 | 27,2 | 0,65 / 0,79 |
| at_end | lora1 | 59 | 10 | 22,0 | 40,6 | 13,7 | 25,2 | 0,60 / 0,74 |
| at_end | lora3 | 112 | 18 | 23,4 | 11,4 | 11,6 | 24,2 | 0,48 / 0,80 |
| at_end | ray | 77 | 16 | 20,4 | 30,1 | 16,6 | 27,5 | 0,63 / 0,76 |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (128 grup; eşiği geçenlerin oranı 0,59)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 70 | 9 | 6 | 43 | 0,92 | 0,89 | 0,88 |
| her zaman uyar | 76 | 52 | 0 | 0 | 1,00 | 0,59 | 0,59 |
| kural türü benzerse uyar | 63 | 9 | 13 | 43 | 0,83 | 0,88 | 0,83 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (80 grup; eşiği geçenlerin oranı 0,38)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 27 | 8 | 3 | 42 | 0,90 | 0,77 | 0,86 |
| her zaman uyar | 30 | 50 | 0 | 0 | 1,00 | 0,38 | 0,38 |
| kural türü benzerse uyar | 17 | 7 | 13 | 43 | 0,57 | 0,71 | 0,75 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (128 grup; eşiği geçenlerin oranı 0,44)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 43 | 7 | 13 | 65 | 0,77 | 0,86 | 0,84 |
| her zaman uyar | 56 | 72 | 0 | 0 | 1,00 | 0,44 | 0,44 |
| kural türü benzerse uyar | 54 | 18 | 2 | 54 | 0,96 | 0,75 | 0,84 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (80 grup; eşiği geçenlerin oranı 0,19)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 9 | 6 | 6 | 59 | 0,60 | 0,60 | 0,85 |
| her zaman uyar | 15 | 65 | 0 | 0 | 1,00 | 0,19 | 0,19 |
| kural türü benzerse uyar | 13 | 11 | 2 | 54 | 0,87 | 0,54 | 0,84 |

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (126 grup; eşiği geçenlerin oranı 0,59)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 68 | 8 | 6 | 44 | 0,92 | 0,89 | 0,89 |
| her zaman uyar | 74 | 52 | 0 | 0 | 1,00 | 0,59 | 0,59 |
| kural türü benzerse uyar | 61 | 9 | 13 | 43 | 0,82 | 0,87 | 0,83 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (80 grup; eşiği geçenlerin oranı 0,38)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 26 | 7 | 4 | 43 | 0,87 | 0,79 | 0,86 |
| her zaman uyar | 30 | 50 | 0 | 0 | 1,00 | 0,38 | 0,38 |
| kural türü benzerse uyar | 17 | 7 | 13 | 43 | 0,57 | 0,71 | 0,75 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (126 grup; eşiği geçenlerin oranı 0,43)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 41 | 3 | 13 | 69 | 0,76 | 0,93 | 0,87 |
| her zaman uyar | 54 | 72 | 0 | 0 | 1,00 | 0,43 | 0,43 |
| kural türü benzerse uyar | 52 | 18 | 2 | 54 | 0,96 | 0,74 | 0,84 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (80 grup; eşiği geçenlerin oranı 0,19)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 9 | 2 | 6 | 63 | 0,60 | 0,82 | 0,90 |
| her zaman uyar | 15 | 65 | 0 | 0 | 1,00 | 0,19 | 0,19 |
| kural türü benzerse uyar | 13 | 11 | 2 | 54 | 0,87 | 0,54 | 0,84 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | 3 | 12 | 9 | 6 | 13 | 17 | 13 | 6 | 8 | 2 | 7 | 0,66 |
| dil-gercek:ilgisiz | 4 | 28 | 16 | 3 | 1 | 2 | 1 | 0 | 1 | 1 | 1 | 0,80 |
| dil:benzer | 3 | 12 | 9 | 11 | 17 | 24 | 22 | 11 | 10 | 2 | 5 | 0,53 |
| dil:ilgisiz | 4 | 28 | 16 | 9 | 3 | 5 | 3 | 1 | 5 | 4 | 5 | 0,79 |
| gercek | 8 | 21 | 21 | 5 | 19 | 45 | 41 | 37 | 21 | 0 | 3 | 0,20 |
| havuz | 4 | 6 | 6 | 10 | 37 | 73 | 64 | 63 | 6 | 1 | 2 | 0,30 |
| kardes | 8 | 21 | 21 | 10 | 34 | 75 | 69 | 72 | 21 | 0 | 1 | 0,09 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | Phi-4-mini-instruct | 6 | 3 | 1 | 23 | 27 | 20 | 6 | 6 | 2 | 6 | 0,78 |
| dil-gercek:benzer | SmolLM2 | 2 | 2 | 13 | 9 | 10 | 5 | 3 | 1 | 0 | 1 | 0,52 |
| dil-gercek:benzer | turkish-gpt2 | 4 | 4 | 11 | 1 | 7 | 7 | 6 | 1 | 0 | 0 | 0,07 |
| dil-gercek:ilgisiz | Phi-4-mini-instruct | 14 | 5 | 2 | 1 | 2 | 1 | 0 | 1 | 1 | 1 | 0,80 |
| dil-gercek:ilgisiz | SmolLM2 | 4 | 3 | 7 | 1 | 3 | 3 | 1 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | gpt2-finnish | 2 | 2 | 1 | 1 | 1 | −1 | −1 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | turkish-gpt2 | 8 | 6 | 5 | 1 | 2 | 1 | 0 | 0 | 0 | 0 | – |
| dil:benzer | Phi-4-mini-instruct | 6 | 3 | 6 | 29 | 35 | 33 | 13 | 6 | 1 | 4 | 0,63 |
| dil:benzer | SmolLM2 | 2 | 2 | 14 | 11 | 15 | 8 | 6 | 2 | 1 | 1 | 0,63 |
| dil:benzer | turkish-gpt2 | 4 | 4 | 18 | 2 | 11 | 11 | 9 | 2 | 0 | 0 | 0,11 |
| dil:ilgisiz | Phi-4-mini-instruct | 14 | 5 | 8 | 4 | 6 | 4 | 1 | 4 | 3 | 4 | 0,75 |
| dil:ilgisiz | SmolLM2 | 4 | 3 | 7 | 2 | 4 | 3 | 2 | 0 | 0 | 0 | – |
| dil:ilgisiz | gpt2-finnish | 2 | 2 | 5 | 3 | 4 | 0 | −1 | 0 | 0 | 0 | – |
| dil:ilgisiz | turkish-gpt2 | 8 | 6 | 11 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 0,96 |
| gercek | PULI-GPT-2 | 1 | 1 | 1 | 28 | 46 | 45 | 30 | 1 | 0 | 0 | 0,35 |
| gercek | Phi-4-mini-instruct | 5 | 5 | 2 | 29 | 55 | 50 | 38 | 5 | 0 | 2 | 0,37 |
| gercek | SmolLM2 | 3 | 3 | 9 | 15 | 49 | 44 | 46 | 3 | 0 | 0 | 0,10 |
| gercek | gpt2 | 2 | 2 | 0 | 27 | 68 | 49 | 61 | 2 | 0 | 0 | 0,10 |
| gercek | gpt2-finnish | 2 | 2 | 1 | 20 | 48 | 43 | 46 | 2 | 0 | 0 | 0,05 |
| gercek | gpt2-small-spanish | 1 | 1 | 32 | 15 | 13 | – | 13 | 1 | 0 | 0 | 0,02 |
| gercek | text-generation-news-gpt2-small-hungarian | 1 | 1 | 0 | 5 | 13 | 15 | 13 | 1 | 0 | 0 | 0,02 |
| gercek | turkish-gpt2 | 6 | 6 | 7 | 10 | 38 | 31 | 32 | 6 | 0 | 1 | 0,21 |
| havuz | Phi-4-mini-instruct | 1 | 1 | 7 | 44 | 93 | 87 | 92 | 1 | 0 | 0 | 0,01 |
| havuz | SmolLM2 | 1 | 1 | 3 | 39 | 96 | 80 | 96 | 1 | 0 | 0 | 0,00 |
| havuz | gpt2 | 2 | 2 | 5 | 44 | 93 | 79 | 93 | 2 | 0 | 0 | −0,00 |
| havuz | turkish-gpt2 | 2 | 2 | 20 | 25 | 31 | 29 | 2 | 2 | 1 | 2 | 0,91 |
| kardes | PULI-GPT-2 | 1 | 1 | 1 | 53 | 97 | 91 | 97 | 1 | 0 | 0 | −0,00 |
| kardes | Phi-4-mini-instruct | 5 | 5 | 9 | 35 | 80 | 70 | 79 | 5 | 0 | 0 | 0,02 |
| kardes | SmolLM2 | 3 | 3 | 10 | 30 | 62 | 56 | 56 | 3 | 0 | 0 | 0,17 |
| kardes | gpt2 | 2 | 2 | 1 | 50 | 98 | 91 | 99 | 2 | 0 | 0 | −0,00 |
| kardes | gpt2-finnish | 2 | 2 | 8 | 41 | 89 | 85 | 87 | 2 | 0 | 0 | 0,01 |
| kardes | gpt2-small-spanish | 1 | 1 | 22 | 26 | 35 | – | 36 | 1 | 0 | 0 | −0,01 |
| kardes | text-generation-news-gpt2-small-hungarian | 1 | 1 | 2 | 43 | 95 | 79 | 96 | 1 | 0 | 0 | −0,00 |
| kardes | turkish-gpt2 | 6 | 6 | 15 | 24 | 65 | 56 | 59 | 6 | 0 | 1 | 0,20 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 12 | 0,89 | 0,34 | 0,45 | 0,34 | 0,17 |
| dil-gercek:ilgisiz | 28 | 0,95 | 0,02 | 0,04 | 0,03 | 0,00 |
| dil:benzer | 12 | 0,82 | 0,44 | 0,59 | 0,52 | 0,28 |
| dil:ilgisiz | 28 | 0,88 | 0,05 | 0,10 | 0,08 | 0,03 |
| gercek | 21 | 0,92 | 0,46 | 1,00 | 0,89 | 0,83 |
| havuz | 6 | 0,85 | 0,93 | 1,70 | 1,53 | 1,39 |
| kardes | 21 | 0,85 | 0,87 | 1,78 | 1,61 | 1,71 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 12 | 9 / 3 | 13,3 [4,4; 20,2] · [0,9; 22,9] | 17,5 [8,3; 23,8] · [6,8; 27,0] | 5,7 [2,3; 9,3] · [3,2; 6,3] | 11,8 [4,3; 17,3] · [0,8; 20,7] |
| dil-gercek:ilgisiz | 28 | 16 / 4 | 1,1 [0,4; 1,7] · [0,9; 1,3] | 1,9 [0,9; 2,8] · [1,4; 2,4] | 0,2 [−0,1; 0,5] · [−0,3; 0,5] | 1,7 [0,8; 2,5] · [1,3; 2,2] |
| dil:benzer | 12 | 9 / 3 | 17,3 [7,0; 25,0] · [2,1; 29,5] | 23,5 [13,2; 30,7] · [11,2; 34,7] | 10,6 [6,0; 14,3] · [6,1; 13,1] | 12,9 [5,1; 19,0] · [2,1; 21,6] |
| dil:ilgisiz | 28 | 16 / 4 | 2,6 [0,8; 4,6] · [0,8; 3,7] | 4,9 [3,0; 6,5] · [3,4; 6,1] | 1,0 [−0,0; 1,8] · [0,3; 1,6] | 3,9 [2,7; 5,0] · [2,1; 5,0] |
| gercek | 21 | 21 / 8 | 18,8 [13,6; 24,1] · [12,5; 25,8] | 45,3 [35,9; 54,7] · [36,0; 53,7] | 37,4 [27,6; 47,8] · [30,2; 45,9] | 7,9 [4,1; 12,3] · [3,0; 12,8] |
| havuz | 6 | 6 / 4 | 36,6 [28,8; 43,1] · [27,5; 43,7] | 72,9 [49,8; 94,0] · [40,7; 94,8] | 63,2 [32,1; 93,9] · [15,9; 94,8] | 9,7 [−0,0; 21,7] · [−0,1; 24,8] |
| kardes | 21 | 21 / 8 | 34,1 [28,5; 39,3] · [28,5; 42,9] | 75,0 [63,6; 85,2] · [65,8; 87,8] | 72,3 [59,3; 83,8] · [61,9; 87,2] | 2,8 [1,0; 4,8] · [0,4; 4,4] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 12 / 28 | 14,8 [3,7; 22,7] · [1,0; 25,8] | 18,6 [8,4; 25,8] · [7,8; 28,7] | 9,6 [4,8; 13,5] · [4,9; 12,2] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 12 / 28 | 12,3 [2,9; 19,3] · [−0,1; 22,0] | 15,6 [6,2; 22,1] · [4,9; 25,5] | 5,5 [2,0; 9,2] · [3,1; 6,4] |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| PULI-GPT-2 · hu_harmony [inessive] · ters | 23,3 | 0,227 (15) | 0,007 | 32 | 0,175 | 0,011 | 1: 0,00 · 3: 0,00 · 5: 0,00 · 7: 0,00 · 10: 0,03 · 15: 0,23 · 20: 0,18 · 30: 0,05 · 40: 0,03 · 60: 0,02 · 80: 0,02 · 160: 0,01 |
| Phi-4-mini-instruct · en_number [be_present] · ters | 5,0 | 0,502 (5) | 0,029 | 18 | 0,505 | 0,022 | 1: 0,01 · 3: 0,26 · 5: 0,50 · 7: 0,40 · 10: 0,24 · 15: 0,09 · 20: 0,05 · 30: 0,02 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,03 |
| Phi-4-mini-instruct · es_gender [new] · ters | 15,0 | 0,605 (3) | 0,034 | 18 | 0,421 | 0,026 | 1: 0,01 · 3: 0,61 · 5: 0,37 · 7: 0,18 · 10: 0,18 · 15: 0,12 · 20: 0,09 · 30: 0,03 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,03 |
| Phi-4-mini-instruct · fi_harmony [inessive] · ters | 10,7 | 1,189 (3) | 0,018 | 67 | 0,071 | 0,007 | 1: 0,01 · 3: 1,19 · 5: 0,71 · 7: 0,40 · 10: 0,14 · 15: 0,06 · 20: 0,05 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,02 |
| Phi-4-mini-instruct · hu_harmony [inessive] · ters | 7,0 | 0,946 (3) | 0,039 | 24 | 0,108 | 0,009 | 1: 0,00 · 3: 0,95 · 5: 0,50 · 7: 0,23 · 10: 0,07 · 15: 0,06 · 20: 0,07 · 30: 0,02 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,04 |
| Phi-4-mini-instruct · tr_harmony [plural] · ters | 7,7 | 0,540 (3) | 0,031 | 17 | 0,046 | 0,008 | 1: 0,00 · 3: 0,54 · 5: 0,46 · 7: 0,22 · 10: 0,12 · 15: 0,08 · 20: 0,09 · 30: 0,03 · 40: 0,02 · 60: 0,03 · 80: 0,01 · 160: 0,03 |
| SmolLM2-360M · en_number [be_present] · ters | 16,7 | 0,162 (20) | 0,006 | 25 | 0,181 | 0,020 | 1: 0,00 · 3: 0,00 · 5: 0,00 · 7: 0,01 · 10: 0,04 · 15: 0,13 · 20: 0,16 · 30: 0,07 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,01 |
| SmolLM2-360M · hu_harmony [inessive] · ters | 25,0 | 0,260 (10) | 0,004 | 70 | 0,008 | 0,002 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,04 · 10: 0,26 · 15: 0,25 · 20: 0,10 · 30: 0,05 · 40: 0,03 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| SmolLM2-360M · tr_harmony [plural] · ters | 33,3 | 0,261 (15) | 0,005 | 48 | 0,008 | 0,002 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,04 · 10: 0,19 · 15: 0,26 · 20: 0,15 · 30: 0,04 · 40: 0,02 · 60: 0,02 · 80: 0,01 · 160: 0,01 |
| gpt2-finnish · en_number [be_present] · ters | 15,0 | 0,544 (15) | 0,008 | 71 | 0,200 | 0,006 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,07 · 10: 0,36 · 15: 0,54 · 20: 0,24 · 30: 0,08 · 40: 0,06 · 60: 0,02 · 80: 0,02 · 160: 0,01 |
| gpt2-finnish · fi_harmony [inessive] · ters | 20,0 | 0,400 (15) | 0,006 | 69 | 0,234 | 0,005 | 1: 0,00 · 3: 0,00 · 5: 0,00 · 7: 0,01 · 10: 0,10 · 15: 0,40 · 20: 0,28 · 30: 0,04 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,01 |
| gpt2-large · en_number [be_present] · ters | 9,3 | 0,560 (10) | 0,005 | 118 | 0,698 | 0,012 | 1: 0,00 · 3: 0,00 · 5: 0,04 · 7: 0,18 · 10: 0,56 · 15: 0,34 · 20: 0,17 · 30: 0,06 · 40: 0,04 · 60: 0,02 · 80: 0,01 · 160: 0,00 |
| gpt2-small-spanish · es_gender [new] · ters | 50,0 | 0,632 (15) | 0,011 | 59 | 1,464 | 0,050 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,03 · 10: 0,16 · 15: 0,63 · 20: 0,56 · 30: 0,16 · 40: 0,08 · 60: 0,06 · 80: 0,02 · 160: 0,01 |
| gpt2 · en_number [be_present] · ters | 15,0 | 0,482 (15) | 0,009 | 55 | 0,719 | 0,012 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,03 · 10: 0,15 · 15: 0,48 · 20: 0,38 · 30: 0,09 · 40: 0,07 · 60: 0,03 · 80: 0,02 · 160: 0,01 |
| text-generation-news-gpt2-small-hungarian · hu_harmony [inessive] · ters | 25,0 | 0,062 (30) | 0,004 | 14 | 0,060 | 0,010 | 1: 0,00 · 3: 0,00 · 5: 0,00 · 7: 0,00 · 10: 0,00 · 15: 0,01 · 20: 0,04 · 30: 0,06 · 40: 0,03 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2-large · en_number [be_present] · ters | 6,3 | 0,539 (7) | 0,007 | 75 | 0,228 | 0,006 | 1: 0,00 · 3: 0,01 · 5: 0,12 · 7: 0,54 · 10: 0,40 · 15: 0,06 · 20: 0,03 · 30: 0,04 · 40: 0,04 · 60: 0,02 · 80: 0,01 · 160: 0,01 |
| turkish-gpt2-large · hu_harmony [inessive] · ters | 7,7 | 0,794 (7) | 0,013 | 61 | 0,008 | 0,003 | 1: 0,00 · 3: 0,03 · 5: 0,78 · 7: 0,79 · 10: 0,16 · 15: 0,05 · 20: 0,03 · 30: 0,03 · 40: 0,02 · 60: 0,02 · 80: 0,01 · 160: 0,01 |
| turkish-gpt2-large · tr_harmony [plural] · ters | 6,7 | 0,143 (10) | 0,005 | 29 | 0,105 | 0,014 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,03 · 10: 0,14 · 15: 0,11 · 20: 0,05 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2-medium · en_number [be_present] · ters | 7,3 | 0,768 (10) | 0,005 | 164 | 0,407 | 0,006 | 1: 0,00 · 3: 0,01 · 5: 0,12 · 7: 0,60 · 10: 0,77 · 15: 0,13 · 20: 0,04 · 30: 0,03 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2-medium · hu_harmony [inessive] · ters | 9,3 | 1,146 (7) | 0,005 | 226 | 0,042 | 0,003 | 1: 0,00 · 3: 0,02 · 5: 0,68 · 7: 1,15 · 10: 0,44 · 15: 0,09 · 20: 0,06 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| turkish-gpt2-medium · tr_harmony [plural] · ters | 7,0 | 0,356 (10) | 0,006 | 63 | 0,213 | 0,015 | 1: 0,00 · 3: 0,00 · 5: 0,02 · 7: 0,09 · 10: 0,36 · 15: 0,15 · 20: 0,07 · 30: 0,04 · 40: 0,03 · 60: 0,01 · 80: 0,01 · 160: 0,01 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| PULI-GPT-2 · hu_harmony [inessive] · ters | arm · 32 | 38 | 16 | 33 | 41 | 166 | 99 | 13 |
| Phi-4-mini-instruct · en_number [be_present] · ters | Tesla T4 · 16 | – | 42 | 82 | 38 | 334 | 238 | 23 |
| Phi-4-mini-instruct · es_gender [new] · ters | Tesla T4 · 16 | – | 35 | 72 | 47 | 312 | 223 | 22 |
| Phi-4-mini-instruct · fi_harmony [inessive] · ters | Tesla T4 · 16 | – | 41 | 80 | 45 | 353 | 241 | 24 |
| Phi-4-mini-instruct · hu_harmony [inessive] · ters | Tesla T4 · 16 | – | 41 | 83 | 40 | 368 | 249 | 25 |
| Phi-4-mini-instruct · tr_harmony [plural] · ters | Tesla T4 · 16 | – | 36 | 73 | 40 | 334 | 232 | 22 |
| SmolLM2-360M · en_number [be_present] · ters | arm · 32 | 41 | 25 | 50 | 103 | 270 | 186 | 22 |
| SmolLM2-360M · hu_harmony [inessive] · ters | arm · 32 | 48 | 32 | 63 | 179 | 296 | 188 | 28 |
| SmolLM2-360M · tr_harmony [plural] · ters | arm · 32 | 42 | 28 | 58 | 103 | 211 | 135 | 19 |
| gpt2-finnish · en_number [be_present] · ters | arm · 32 | 11 | 7 | 14 | 21 | 59 | 36 | 5 |
| gpt2-finnish · fi_harmony [inessive] · ters | arm · 32 | 14 | 6 | 13 | 18 | 46 | 31 | 4 |
| gpt2-large · en_number [be_present] · ters | Tesla T4 · 32 | 60 | 26 | 50 | 24 | 189 | 113 | 14 |
| gpt2-small-spanish · es_gender [new] · ters | arm · 32 | 9 | 4 | 8 | 16 | 39 | 24 | 3 |
| gpt2 · en_number [be_present] · ters | arm · 32 | 12 | 5 | 10 | 11 | 53 | 33 | 4 |
| text-generation-news-gpt2-small-hungarian · hu_harmony [inessive] · ters | arm · 32 | 14 | 6 | 11 | 18 | 52 | 30 | 4 |
| turkish-gpt2-large · en_number [be_present] · ters | Tesla T4 · 32 | 104 | 43 | 83 | 41 | 301 | 197 | 23 |
| turkish-gpt2-large · hu_harmony [inessive] · ters | Tesla T4 · 32 | 102 | 48 | 93 | 51 | 348 | 206 | 26 |
| turkish-gpt2-large · tr_harmony [plural] · ters | Tesla T4 · 32 | 58 | 31 | 60 | 37 | 227 | 159 | 17 |
| turkish-gpt2-medium · en_number [be_present] · ters | arm · 32 | 39 | 25 | 50 | 68 | 239 | 161 | 18 |
| turkish-gpt2-medium · hu_harmony [inessive] · ters | arm · 32 | 57 | 28 | 56 | 58 | 207 | 128 | 17 |
| turkish-gpt2-medium · tr_harmony [plural] · ters | arm · 32 | 36 | 17 | 34 | 34 | 138 | 99 | 11 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
