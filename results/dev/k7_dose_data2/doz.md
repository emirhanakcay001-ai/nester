# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 37 | 5 | 3 | 0,4 | 0,9 | 0,8 | 0,6 | 0,86 / 0,09 |
| ters | lora1 | 0,50 | 37 | 5 | 3 | 1,3 | 2,8 | 2,1 | 0,9 | 0,80 / 0,32 |
| ters | lora1 | 0,75 | 37 | 5 | 3 | 2,2 | 5,6 | 3,7 | 1,7 | 0,85 / 0,54 |
| ters | lora1 | 1,00 | 15 | 2 | 2 | 8,1 | 16,0 | 15,0 | 2,2 | 0,76 / 0,45 |
| ters | lora3 | 0,25 | 37 | 5 | 3 | 0,2 | 0,9 | 0,8 | 0,6 | 0,93 / 0,09 |
| ters | lora3 | 0,50 | 37 | 5 | 3 | 0,5 | 2,8 | 2,1 | 0,9 | 0,88 / 0,32 |
| ters | lora3 | 0,75 | 37 | 5 | 3 | 1,6 | 5,6 | 3,7 | 1,7 | 0,91 / 0,54 |
| ters | lora3 | 1,00 | 31 | 4 | 3 | 16,3 | 14,4 | 10,0 | 2,9 | 0,53 / 0,60 |
| ters | ray | 0,25 | 37 | 5 | 3 | 0,6 | 0,9 | 0,8 | 0,6 | 0,66 / 0,09 |
| ters | ray | 0,50 | 37 | 5 | 3 | 1,5 | 2,8 | 2,1 | 0,9 | 0,68 / 0,32 |
| ters | ray | 0,75 | 37 | 5 | 3 | 3,6 | 5,6 | 3,7 | 1,7 | 0,75 / 0,54 |
| ters | ray | 1,00 | 37 | 5 | 3 | 8,4 | 13,3 | 11,2 | 2,6 | 0,68 / 0,56 |
| ters | ray | 1,50 | 12 | 2 | 1 | 21,6 | 14,6 | 14,6 | 1,9 | −0,10 / – |
| ters | ray | 2,00 | 6 | 1 | 1 | 24,0 | 9,6 | 9,6 | 1,9 | −0,94 / – |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | 43 | 2,68 | 4,44 | kardes 43 → 70 → 64 → 69; dil:hu_harmony 36 → 36 → 27 → 12; gercek:hu_harmony 41 → 43 → 30 → 13; dil:en_number 0 → 2 → 3 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 18 → 18 → 7 → 0; gercek:es_gender 7 → 8 → 7 → 2; gercek 41 → 52 → 51 → 25 |
| mGPT | tr_harmony [plural] | 28 | 2,14 | 5,35 | kardes 39 → 89 → 74 → 90; dil:hu_harmony 24 → 34 → 37 → 27; gercek:hu_harmony 12 → 14 → 12 → 1; dil:fi_harmony 34 → 36 → 35 → 12; gercek:fi_harmony 19 → 16 → 16 → 3; dil:en_number 1 → 5 → 3 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 7 → 8 → 10 → 2; gercek:es_gender 0 → 2 → 1 → 0; gercek 20 → 19 → 24 → 10 |
| turkish-gpt2 | en_number [be_present] | 25 | 5,07 | 6,64 | kardes 20 → 86 → 75 → 77; havuz 18 → 35 → 34 → 10; dil:tr_harmony −1 → 0 → 0 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; dil:hu_harmony 2 → 3 → 1 → 0; gercek:hu_harmony 0 → 1 → 1 → 0; gercek 10 → 61 → 44 → 47 |
| turkish-gpt2 | hu_harmony [inessive] | 30 | 7,88 | 12,26 | kardes 17 → 20 → 18 → 19; dil:tr_harmony 9 → 9 → 4 → 1; gercek:tr_harmony 0 → 0 → 0 → 0; dil:en_number 10 → 11 → 8 → 1; gercek:en_number 2 → 4 → 2 → 3; gercek 13 → 26 → 24 → 24 |
| turkish-gpt2 | tr_harmony [plural] | 47 | 3,49 | 4,94 | kardes 37 → 81 → 79 → 81; dil:hu_harmony 4 → 24 → 23 → 24; gercek:hu_harmony 2 → 22 → 23 → 21; dil:en_number 1 → 6 → 3 → 2; gercek:en_number −2 → 1 → −1 → 2; gercek 2 → 29 → 23 → 12 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 33 | 5 | 3 | 0,18 | 0,25 | 0,18 | 0,45 | 0,03 | −0,16 | 0,80 / 0,54 | 0,42 / 0,19 |
| ters | lora1@0.25 | pay | başka dil | 24 | 5 | 3 | 0,20 | 0,26 | 0,20 | 0,34 | 0,03 | −0,17 | 0,64 / 0,21 | 0,10 / −0,14 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 33 | 5 | 3 | 7,9 | 10,3 | 8,5 | 14,0 | 2,8 | −6,8 | 0,68 / 0,61 | 0,31 / 0,06 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 24 | 5 | 3 | 8,0 | 9,1 | 7,9 | 9,7 | 2,7 | −6,5 | 0,47 / 0,52 | −0,06 / −0,06 |
| ters | lora1@0.5 | pay | hepsi | 33 | 5 | 3 | 0,17 | 0,25 | 0,18 | 0,45 | 0,03 | −0,14 | 0,81 / 0,54 | 0,51 / 0,19 |
| ters | lora1@0.5 | pay | başka dil | 24 | 5 | 3 | 0,18 | 0,26 | 0,19 | 0,34 | 0,03 | −0,15 | 0,68 / 0,21 | 0,22 / −0,14 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 33 | 5 | 3 | 7,5 | 10,3 | 8,3 | 14,0 | 2,8 | −6,1 | 0,68 / 0,61 | 0,39 / 0,06 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 24 | 5 | 3 | 7,8 | 9,1 | 7,8 | 9,7 | 2,7 | −6,0 | 0,45 / 0,52 | 0,02 / −0,06 |
| ters | lora1@0.75 | pay | hepsi | 33 | 5 | 3 | 0,14 | 0,25 | 0,17 | 0,45 | 0,03 | −0,09 | 0,84 / 0,54 | 0,68 / 0,19 |
| ters | lora1@0.75 | pay | başka dil | 24 | 5 | 3 | 0,16 | 0,26 | 0,18 | 0,34 | 0,03 | −0,10 | 0,74 / 0,21 | 0,46 / −0,14 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 33 | 5 | 3 | 6,6 | 10,3 | 7,9 | 14,0 | 2,8 | −4,9 | 0,74 / 0,61 | 0,54 / 0,06 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 24 | 5 | 3 | 7,1 | 9,1 | 7,5 | 9,7 | 2,7 | −4,9 | 0,55 / 0,52 | 0,22 / −0,06 |
| ters | lora1@lin | pay | hepsi | 33 | 5 | 3 | 0,12 | 0,25 | 0,16 | 0,45 | 0,03 | −0,04 | 0,86 / 0,54 | 0,78 / 0,19 |
| ters | lora1@lin | pay | başka dil | 24 | 5 | 3 | 0,14 | 0,26 | 0,17 | 0,34 | 0,03 | −0,05 | 0,77 / 0,21 | 0,62 / −0,14 |
| ters | lora1@lin | yanlış (puan) | hepsi | 33 | 5 | 3 | 5,7 | 10,3 | 7,4 | 14,0 | 2,8 | −3,3 | 0,77 / 0,61 | 0,66 / 0,06 |
| ters | lora1@lin | yanlış (puan) | başka dil | 24 | 5 | 3 | 6,4 | 9,1 | 7,2 | 9,7 | 2,7 | −3,6 | 0,60 / 0,52 | 0,41 / −0,06 |
| ters | lora1@quad | pay | hepsi | 33 | 5 | 3 | 0,10 | 0,25 | 0,16 | 0,45 | 0,03 | −0,02 | 0,87 / 0,54 | 0,83 / 0,19 |
| ters | lora1@quad | pay | başka dil | 24 | 5 | 3 | 0,13 | 0,26 | 0,17 | 0,34 | 0,03 | −0,02 | 0,78 / 0,21 | 0,69 / −0,14 |
| ters | lora1@quad | yanlış (puan) | hepsi | 33 | 5 | 3 | 5,3 | 10,3 | 7,3 | 14,0 | 2,8 | −2,4 | 0,79 / 0,61 | 0,71 / 0,06 |
| ters | lora1@quad | yanlış (puan) | başka dil | 24 | 5 | 3 | 5,8 | 9,1 | 7,0 | 9,7 | 2,7 | −2,6 | 0,63 / 0,52 | 0,51 / −0,06 |
| ters | lora3@0.25 | pay | hepsi | 33 | 5 | 3 | 0,16 | 0,25 | 0,18 | 0,45 | 0,03 | −0,15 | 0,92 / 0,54 | 0,56 / 0,19 |
| ters | lora3@0.25 | pay | başka dil | 24 | 5 | 3 | 0,17 | 0,26 | 0,20 | 0,34 | 0,03 | −0,16 | 0,89 / 0,21 | 0,33 / −0,14 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 33 | 5 | 3 | 7,6 | 10,3 | 8,4 | 14,0 | 2,8 | −6,4 | 0,74 / 0,61 | 0,36 / 0,06 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 24 | 5 | 3 | 7,6 | 9,1 | 7,8 | 9,7 | 2,7 | −6,3 | 0,56 / 0,52 | 0,02 / −0,06 |
| ters | lora3@0.5 | pay | hepsi | 33 | 5 | 3 | 0,15 | 0,25 | 0,18 | 0,45 | 0,03 | −0,12 | 0,91 / 0,54 | 0,65 / 0,19 |
| ters | lora3@0.5 | pay | başka dil | 24 | 5 | 3 | 0,16 | 0,26 | 0,19 | 0,34 | 0,03 | −0,13 | 0,88 / 0,21 | 0,47 / −0,14 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 33 | 5 | 3 | 6,9 | 10,3 | 8,2 | 14,0 | 2,8 | −5,5 | 0,77 / 0,61 | 0,46 / 0,06 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 24 | 5 | 3 | 7,0 | 9,1 | 7,6 | 9,7 | 2,7 | −5,5 | 0,61 / 0,52 | 0,16 / −0,06 |
| ters | lora3@0.75 | pay | hepsi | 33 | 5 | 3 | 0,12 | 0,25 | 0,17 | 0,45 | 0,03 | −0,05 | 0,90 / 0,54 | 0,79 / 0,19 |
| ters | lora3@0.75 | pay | başka dil | 24 | 5 | 3 | 0,13 | 0,26 | 0,18 | 0,34 | 0,03 | −0,06 | 0,82 / 0,21 | 0,66 / −0,14 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 33 | 5 | 3 | 5,9 | 10,3 | 7,7 | 14,0 | 2,8 | −3,6 | 0,85 / 0,61 | 0,64 / 0,06 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 24 | 5 | 3 | 6,2 | 9,1 | 7,2 | 9,7 | 2,7 | −3,6 | 0,75 / 0,52 | 0,40 / −0,06 |
| ters | lora3@lin | pay | hepsi | 33 | 5 | 3 | 0,11 | 0,25 | 0,17 | 0,45 | 0,03 | 0,01 | 0,85 / 0,54 | 0,81 / 0,19 |
| ters | lora3@lin | pay | başka dil | 24 | 5 | 3 | 0,13 | 0,26 | 0,18 | 0,34 | 0,03 | 0,01 | 0,69 / 0,21 | 0,69 / −0,14 |
| ters | lora3@lin | yanlış (puan) | hepsi | 33 | 5 | 3 | 5,2 | 10,3 | 7,2 | 14,0 | 2,8 | −1,2 | 0,85 / 0,61 | 0,75 / 0,06 |
| ters | lora3@lin | yanlış (puan) | başka dil | 24 | 5 | 3 | 5,7 | 9,1 | 6,9 | 9,7 | 2,7 | −1,2 | 0,75 / 0,52 | 0,57 / −0,06 |
| ters | lora3@quad | pay | hepsi | 33 | 5 | 3 | 0,11 | 0,25 | 0,17 | 0,45 | 0,03 | 0,05 | 0,82 / 0,54 | 0,77 / 0,19 |
| ters | lora3@quad | pay | başka dil | 24 | 5 | 3 | 0,13 | 0,26 | 0,18 | 0,34 | 0,03 | 0,05 | 0,64 / 0,21 | 0,63 / −0,14 |
| ters | lora3@quad | yanlış (puan) | hepsi | 33 | 5 | 3 | 5,4 | 10,3 | 7,2 | 14,0 | 2,8 | 0,2 | 0,85 / 0,61 | 0,74 / 0,06 |
| ters | lora3@quad | yanlış (puan) | başka dil | 24 | 5 | 3 | 5,6 | 9,1 | 6,8 | 9,7 | 2,7 | 0,1 | 0,75 / 0,52 | 0,60 / −0,06 |
| ters | ray@0.25 | pay | hepsi | 33 | 5 | 3 | 0,16 | 0,25 | 0,17 | 0,45 | 0,03 | −0,10 | 0,82 / 0,54 | 0,59 / 0,19 |
| ters | ray@0.25 | pay | başka dil | 24 | 5 | 3 | 0,17 | 0,26 | 0,18 | 0,34 | 0,03 | −0,10 | 0,75 / 0,21 | 0,38 / −0,14 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 33 | 5 | 3 | 7,2 | 10,3 | 8,1 | 14,0 | 2,8 | −5,2 | 0,65 / 0,61 | 0,49 / 0,06 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 24 | 5 | 3 | 7,4 | 9,1 | 7,6 | 9,7 | 2,7 | −5,0 | 0,43 / 0,52 | 0,22 / −0,06 |
| ters | ray@0.5 | pay | hepsi | 33 | 5 | 3 | 0,15 | 0,25 | 0,17 | 0,45 | 0,03 | −0,07 | 0,81 / 0,54 | 0,63 / 0,19 |
| ters | ray@0.5 | pay | başka dil | 24 | 5 | 3 | 0,17 | 0,26 | 0,18 | 0,34 | 0,03 | −0,08 | 0,73 / 0,21 | 0,42 / −0,14 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 33 | 5 | 3 | 6,8 | 10,3 | 8,0 | 14,0 | 2,8 | −4,3 | 0,65 / 0,61 | 0,56 / 0,06 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 24 | 5 | 3 | 7,1 | 9,1 | 7,5 | 9,7 | 2,7 | −4,3 | 0,42 / 0,52 | 0,30 / −0,06 |
| ters | ray@0.75 | pay | hepsi | 33 | 5 | 3 | 0,14 | 0,25 | 0,18 | 0,45 | 0,03 | −0,02 | 0,81 / 0,54 | 0,67 / 0,19 |
| ters | ray@0.75 | pay | başka dil | 24 | 5 | 3 | 0,16 | 0,26 | 0,18 | 0,34 | 0,03 | −0,03 | 0,70 / 0,21 | 0,48 / −0,14 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 33 | 5 | 3 | 6,0 | 10,3 | 7,5 | 14,0 | 2,8 | −2,4 | 0,71 / 0,61 | 0,66 / 0,06 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 24 | 5 | 3 | 6,2 | 9,1 | 7,1 | 9,7 | 2,7 | −2,2 | 0,50 / 0,52 | 0,46 / −0,06 |
| ters | ray@lin | pay | hepsi | 33 | 5 | 3 | 0,15 | 0,25 | 0,18 | 0,45 | 0,03 | 0,03 | 0,78 / 0,54 | 0,63 / 0,19 |
| ters | ray@lin | pay | başka dil | 24 | 5 | 3 | 0,17 | 0,26 | 0,18 | 0,34 | 0,03 | 0,02 | 0,67 / 0,21 | 0,43 / −0,14 |
| ters | ray@lin | yanlış (puan) | hepsi | 33 | 5 | 3 | 6,5 | 10,3 | 7,2 | 14,0 | 2,8 | −0,3 | 0,70 / 0,61 | 0,65 / 0,06 |
| ters | ray@lin | yanlış (puan) | başka dil | 24 | 5 | 3 | 6,7 | 9,1 | 6,9 | 9,7 | 2,7 | −0,5 | 0,45 / 0,52 | 0,43 / −0,06 |
| ters | ray@quad | pay | hepsi | 33 | 5 | 3 | 0,16 | 0,25 | 0,18 | 0,45 | 0,03 | 0,06 | 0,77 / 0,54 | 0,60 / 0,19 |
| ters | ray@quad | pay | başka dil | 24 | 5 | 3 | 0,17 | 0,26 | 0,18 | 0,34 | 0,03 | 0,05 | 0,64 / 0,21 | 0,39 / −0,14 |
| ters | ray@quad | yanlış (puan) | hepsi | 33 | 5 | 3 | 6,8 | 10,3 | 7,2 | 14,0 | 2,8 | 0,4 | 0,68 / 0,61 | 0,63 / 0,06 |
| ters | ray@quad | yanlış (puan) | başka dil | 24 | 5 | 3 | 7,1 | 9,1 | 7,0 | 9,7 | 2,7 | 0,3 | 0,40 / 0,52 | 0,40 / −0,06 |
| ters | adim1@- | pay | hepsi | 33 | 5 | 3 | 0,19 | 0,25 | 0,19 | 0,45 | 0,03 | −0,18 | 0,80 / 0,54 | 0,36 / 0,19 |
| ters | adim1@- | pay | başka dil | 24 | 5 | 3 | 0,20 | 0,26 | 0,20 | 0,34 | 0,03 | −0,18 | 0,64 / 0,21 | 0,03 / −0,14 |
| ters | adim1@- | yanlış (puan) | hepsi | 33 | 5 | 3 | 8,2 | 10,3 | 8,6 | 14,0 | 2,8 | −7,2 | 0,67 / 0,61 | 0,26 / 0,06 |
| ters | adim1@- | yanlış (puan) | başka dil | 24 | 5 | 3 | 8,1 | 9,1 | 8,0 | 9,7 | 2,7 | −6,8 | 0,46 / 0,52 | −0,11 / −0,06 |
| ters | adim2@- | pay | hepsi | 33 | 5 | 3 | 0,17 | 0,25 | 0,18 | 0,45 | 0,03 | −0,16 | 0,89 / 0,54 | 0,49 / 0,19 |
| ters | adim2@- | pay | başka dil | 24 | 5 | 3 | 0,18 | 0,26 | 0,20 | 0,34 | 0,03 | −0,17 | 0,81 / 0,21 | 0,24 / −0,14 |
| ters | adim2@- | yanlış (puan) | hepsi | 33 | 5 | 3 | 7,9 | 10,3 | 8,4 | 14,0 | 2,8 | −6,8 | 0,75 / 0,61 | 0,32 / 0,06 |
| ters | adim2@- | yanlış (puan) | başka dil | 24 | 5 | 3 | 7,8 | 9,1 | 7,8 | 9,7 | 2,7 | −6,5 | 0,61 / 0,52 | −0,02 / −0,06 |
| ters | adim3@- | pay | hepsi | 33 | 5 | 3 | 0,15 | 0,25 | 0,17 | 0,45 | 0,03 | −0,14 | 0,92 / 0,54 | 0,59 / 0,19 |
| ters | adim3@- | pay | başka dil | 24 | 5 | 3 | 0,16 | 0,26 | 0,19 | 0,34 | 0,03 | −0,15 | 0,88 / 0,21 | 0,38 / −0,14 |
| ters | adim3@- | yanlış (puan) | hepsi | 33 | 5 | 3 | 7,5 | 10,3 | 8,3 | 14,0 | 2,8 | −6,2 | 0,75 / 0,61 | 0,39 / 0,06 |
| ters | adim3@- | yanlış (puan) | başka dil | 24 | 5 | 3 | 7,5 | 9,1 | 7,7 | 9,7 | 2,7 | −6,2 | 0,58 / 0,52 | 0,07 / −0,06 |
| ters | adim5@- | pay | hepsi | 33 | 5 | 3 | 0,10 | 0,25 | 0,15 | 0,45 | 0,03 | −0,09 | 0,99 / 0,54 | 0,85 / 0,19 |
| ters | adim5@- | pay | başka dil | 24 | 5 | 3 | 0,11 | 0,26 | 0,16 | 0,34 | 0,03 | −0,10 | 0,98 / 0,21 | 0,75 / −0,14 |
| ters | adim5@- | yanlış (puan) | hepsi | 33 | 5 | 3 | 5,8 | 10,3 | 7,6 | 14,0 | 2,8 | −4,2 | 0,83 / 0,61 | 0,65 / 0,06 |
| ters | adim5@- | yanlış (puan) | başka dil | 24 | 5 | 3 | 6,1 | 9,1 | 7,2 | 9,7 | 2,7 | −4,4 | 0,70 / 0,52 | 0,43 / −0,06 |
| ters | adim8@- | pay | hepsi | 33 | 5 | 3 | 0,02 | 0,25 | 0,13 | 0,45 | 0,03 | 0,00 | 1,00 / 0,54 | 0,99 / 0,19 |
| ters | adim8@- | pay | başka dil | 24 | 5 | 3 | 0,02 | 0,26 | 0,13 | 0,34 | 0,03 | −0,00 | 1,00 / 0,21 | 0,99 / −0,14 |
| ters | adim8@- | yanlış (puan) | hepsi | 33 | 5 | 3 | 4,8 | 10,3 | 6,7 | 14,0 | 2,8 | −0,5 | 0,84 / 0,61 | 0,81 / 0,06 |
| ters | adim8@- | yanlış (puan) | başka dil | 24 | 5 | 3 | 4,5 | 9,1 | 6,1 | 9,7 | 2,7 | −0,5 | 0,71 / 0,52 | 0,73 / −0,06 |
| ters | prova@0.1 | pay | hepsi | 33 | 5 | 3 | 0,17 | 0,25 | 0,18 | 0,45 | 0,03 | −0,16 | 0,88 / 0,54 | 0,48 / 0,19 |
| ters | prova@0.1 | pay | başka dil | 24 | 5 | 3 | 0,18 | 0,26 | 0,20 | 0,34 | 0,03 | −0,17 | 0,79 / 0,21 | 0,22 / −0,14 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 33 | 5 | 3 | 8,0 | 10,3 | 8,5 | 14,0 | 2,8 | −6,8 | 0,72 / 0,61 | 0,30 / 0,06 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 24 | 5 | 3 | 7,9 | 9,1 | 7,9 | 9,7 | 2,7 | −6,5 | 0,55 / 0,52 | −0,04 / −0,06 |
| ters | prova@0.25 | pay | hepsi | 33 | 5 | 3 | 0,16 | 0,25 | 0,18 | 0,45 | 0,03 | −0,15 | 0,92 / 0,54 | 0,56 / 0,19 |
| ters | prova@0.25 | pay | başka dil | 24 | 5 | 3 | 0,17 | 0,26 | 0,19 | 0,34 | 0,03 | −0,16 | 0,88 / 0,21 | 0,34 / −0,14 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 33 | 5 | 3 | 7,7 | 10,3 | 8,6 | 14,0 | 2,8 | −6,5 | 0,73 / 0,61 | 0,34 / 0,06 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 24 | 5 | 3 | 7,7 | 9,1 | 8,0 | 9,7 | 2,7 | −6,3 | 0,55 / 0,52 | 0,01 / −0,06 |
| ters | prova@0.5 | pay | hepsi | 33 | 5 | 3 | 0,14 | 0,25 | 0,17 | 0,45 | 0,03 | −0,13 | 0,95 / 0,54 | 0,68 / 0,19 |
| ters | prova@0.5 | pay | başka dil | 24 | 5 | 3 | 0,15 | 0,26 | 0,18 | 0,34 | 0,03 | −0,14 | 0,92 / 0,21 | 0,51 / −0,14 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 33 | 5 | 3 | 7,2 | 10,3 | 8,3 | 14,0 | 2,8 | −5,6 | 0,74 / 0,61 | 0,46 / 0,06 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 24 | 5 | 3 | 7,3 | 9,1 | 7,8 | 9,7 | 2,7 | −5,6 | 0,55 / 0,52 | 0,16 / −0,06 |
| ters | prova@0.75 | pay | hepsi | 33 | 5 | 3 | 0,09 | 0,25 | 0,16 | 0,45 | 0,03 | −0,09 | 0,98 / 0,54 | 0,84 / 0,19 |
| ters | prova@0.75 | pay | başka dil | 24 | 5 | 3 | 0,10 | 0,26 | 0,17 | 0,34 | 0,03 | −0,10 | 0,97 / 0,21 | 0,74 / −0,14 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 33 | 5 | 3 | 6,0 | 10,3 | 7,7 | 14,0 | 2,8 | −4,3 | 0,81 / 0,61 | 0,63 / 0,06 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 24 | 5 | 3 | 6,3 | 9,1 | 7,3 | 9,7 | 2,7 | −4,3 | 0,66 / 0,52 | 0,41 / −0,06 |
| ters | prova@0.9 | pay | hepsi | 33 | 5 | 3 | 0,05 | 0,25 | 0,14 | 0,45 | 0,03 | −0,04 | 0,99 / 0,54 | 0,95 / 0,19 |
| ters | prova@0.9 | pay | başka dil | 24 | 5 | 3 | 0,06 | 0,26 | 0,15 | 0,34 | 0,03 | −0,05 | 0,99 / 0,21 | 0,92 / −0,14 |
| ters | prova@0.9 | yanlış (puan) | hepsi | 33 | 5 | 3 | 4,7 | 10,3 | 7,1 | 14,0 | 2,8 | −2,5 | 0,85 / 0,61 | 0,76 / 0,06 |
| ters | prova@0.9 | yanlış (puan) | başka dil | 24 | 5 | 3 | 4,8 | 9,1 | 6,7 | 9,7 | 2,7 | −2,7 | 0,73 / 0,52 | 0,63 / −0,06 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 33 | 5 | 0,17 | 0,51 | 0,81 | 7,5 | 0,39 |
| ilk 1 adım | 1,0 | 33 | 5 | 0,19 | 0,36 | 0,80 | 8,2 | 0,26 |
| ilk 2 adım | 2,0 | 33 | 5 | 0,17 | 0,49 | 0,89 | 7,9 | 0,32 |
| ilk 3 adım | 3,0 | 33 | 5 | 0,15 | 0,59 | 0,92 | 7,5 | 0,39 |
| ilk 5 adım | 5,0 | 33 | 5 | 0,10 | 0,85 | 0,99 | 5,8 | 0,65 |
| ilk 8 adım | 8,0 | 33 | 5 | 0,02 | 0,99 | 1,00 | 4,8 | 0,81 |
| prova: doz 0,1 olana kadar | 2,3 | 33 | 5 | 0,17 | 0,48 | 0,88 | 8,0 | 0,30 |
| prova: doz 0,25 olana kadar | 3,7 | 33 | 5 | 0,16 | 0,56 | 0,92 | 7,7 | 0,34 |
| prova: doz 0,5 olana kadar | 5,1 | 33 | 5 | 0,14 | 0,68 | 0,95 | 7,2 | 0,46 |
| prova: doz 0,75 olana kadar | 6,5 | 33 | 5 | 0,09 | 0,84 | 0,98 | 6,0 | 0,63 |
| prova: doz 0,9 olana kadar | 7,5 | 33 | 5 | 0,05 | 0,95 | 0,99 | 4,7 | 0,76 |

Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası 0,25, yanlış hatası 10,3 puan; 'değişmez' yanlış hatası 14,0 puan; tohum tavanı pay 0,03, yanlış 2,8 puan. Tam düzeltme 160 adımdır. Dokunulan biçimde kural ortalama 10,1. adımda siliniyor (en erken 7, en geç 15; ölçülen adımlarla): kısa prova o ana birkaç adım kala biter.

## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay

| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |
|---|---|---|---|---|---|---|---|
| lora1@0.25 | 33 | 5 | 3 | 0,18 / 0,23 / 0,25 | 0,42 / 0,40 / 0,19 | 7,9 / 8,3 / 10,3 / 14,0 | 0,29 / 0,44 / 0,06 |
| lora1@0.5 | 33 | 5 | 3 | 0,17 / 0,23 / 0,25 | 0,51 / 0,38 / 0,19 | 7,4 / 8,2 / 10,3 / 14,0 | 0,38 / 0,43 / 0,06 |
| lora1@0.75 | 33 | 5 | 3 | 0,14 / 0,20 / 0,25 | 0,68 / 0,50 / 0,19 | 6,6 / 6,9 / 10,3 / 14,0 | 0,53 / 0,56 / 0,06 |
| lora1@lin | 33 | 5 | 3 | 0,12 / 0,16 / 0,25 | 0,78 / 0,65 / 0,19 | 5,6 / 6,6 / 10,3 / 14,0 | 0,65 / 0,61 / 0,06 |
| lora1@quad | 33 | 5 | 3 | 0,10 / 0,16 / 0,25 | 0,83 / 0,65 / 0,19 | 5,3 / 7,0 / 10,3 / 14,0 | 0,69 / 0,59 / 0,06 |
| lora3@0.25 | 33 | 5 | 3 | 0,16 / 0,18 / 0,25 | 0,56 / 0,66 / 0,19 | 7,6 / 6,9 / 10,3 / 14,0 | 0,35 / 0,61 / 0,06 |
| lora3@0.5 | 33 | 5 | 3 | 0,15 / 0,19 / 0,25 | 0,65 / 0,60 / 0,19 | 7,0 / 7,2 / 10,3 / 14,0 | 0,46 / 0,58 / 0,06 |
| lora3@0.75 | 33 | 5 | 3 | 0,12 / 0,18 / 0,25 | 0,79 / 0,60 / 0,19 | 5,9 / 6,9 / 10,3 / 14,0 | 0,64 / 0,60 / 0,06 |
| lora3@lin | 33 | 5 | 3 | 0,11 / 0,16 / 0,25 | 0,81 / 0,60 / 0,19 | 5,0 / 6,1 / 10,3 / 14,0 | 0,74 / 0,65 / 0,06 |
| lora3@quad | 33 | 5 | 3 | 0,11 / 0,17 / 0,25 | 0,77 / 0,55 / 0,19 | 5,3 / 6,9 / 10,3 / 14,0 | 0,74 / 0,57 / 0,06 |
| ray@0.25 | 33 | 5 | 3 | 0,16 / 0,23 / 0,25 | 0,59 / 0,35 / 0,19 | 7,1 / 8,5 / 10,3 / 14,0 | 0,51 / 0,44 / 0,06 |
| ray@0.5 | 33 | 5 | 3 | 0,15 / 0,22 / 0,25 | 0,63 / 0,37 / 0,19 | 6,7 / 8,0 / 10,3 / 14,0 | 0,56 / 0,48 / 0,06 |
| ray@0.75 | 33 | 5 | 3 | 0,14 / 0,21 / 0,25 | 0,67 / 0,40 / 0,19 | 5,9 / 7,1 / 10,3 / 14,0 | 0,66 / 0,58 / 0,06 |
| ray@lin | 33 | 5 | 3 | 0,15 / 0,21 / 0,25 | 0,63 / 0,40 / 0,19 | 6,5 / 7,6 / 10,3 / 14,0 | 0,64 / 0,55 / 0,06 |
| ray@quad | 33 | 5 | 3 | 0,16 / 0,22 / 0,25 | 0,60 / 0,37 / 0,19 | 6,6 / 8,2 / 10,3 / 14,0 | 0,64 / 0,49 / 0,06 |
| adim1@- | 33 | 5 | 3 | 0,19 / 0,23 / 0,25 | 0,36 / 0,42 / 0,19 | 8,2 / 8,6 / 10,3 / 14,0 | 0,24 / 0,41 / 0,06 |
| adim2@- | 33 | 5 | 3 | 0,17 / 0,18 / 0,25 | 0,49 / 0,65 / 0,19 | 7,9 / 7,2 / 10,3 / 14,0 | 0,31 / 0,55 / 0,06 |
| adim3@- | 33 | 5 | 3 | 0,15 / 0,17 / 0,25 | 0,59 / 0,66 / 0,19 | 7,5 / 6,8 / 10,3 / 14,0 | 0,39 / 0,60 / 0,06 |
| adim5@- | 33 | 5 | 3 | 0,10 / 0,10 / 0,25 | 0,85 / 0,87 / 0,19 | 5,7 / 5,3 / 10,3 / 14,0 | 0,65 / 0,75 / 0,06 |
| adim8@- | 33 | 5 | 3 | 0,02 / 0,05 / 0,25 | 0,99 / 0,94 / 0,19 | 4,5 / 4,7 / 10,3 / 14,0 | 0,81 / 0,80 / 0,06 |
| prova@0.1 | 33 | 5 | 3 | 0,17 / 0,18 / 0,25 | 0,48 / 0,62 / 0,19 | 8,0 / 7,5 / 10,3 / 14,0 | 0,29 / 0,53 / 0,06 |
| prova@0.25 | 33 | 5 | 3 | 0,16 / 0,19 / 0,25 | 0,56 / 0,62 / 0,19 | 7,7 / 7,4 / 10,3 / 14,0 | 0,34 / 0,55 / 0,06 |
| prova@0.5 | 33 | 5 | 3 | 0,14 / 0,18 / 0,25 | 0,68 / 0,66 / 0,19 | 7,1 / 7,2 / 10,3 / 14,0 | 0,46 / 0,57 / 0,06 |
| prova@0.75 | 33 | 5 | 3 | 0,09 / 0,15 / 0,25 | 0,84 / 0,77 / 0,19 | 6,0 / 6,4 / 10,3 / 14,0 | 0,63 / 0,66 / 0,06 |
| prova@0.9 | 33 | 5 | 3 | 0,05 / 0,09 / 0,25 | 0,95 / 0,89 / 0,19 | 4,5 / 5,2 / 10,3 / 14,0 | 0,76 / 0,75 / 0,06 |

## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)

| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lora1@0.25 | end_wrong | 28 | 5 | 3 | 5,3 | 9,7 | 5,0 | 7,3 | 19,0 | 0,39 / 0,52 | −0,78 / 0,42 |
| lora1@0.25 | peak_wrong | 28 | 5 | 3 | 14,1 | 12,0 | 9,7 | 17,6 | 20,2 | 0,55 / 0,69 | 0,24 / 0,45 |
| lora1@0.25 | end_received | 28 | 5 | 3 | 0,21 | 0,30 | 0,18 | 0,27 | 0,40 | 0,35 / 0,64 | −0,21 / 0,45 |
| lora1@0.25 | peak_received | 28 | 5 | 3 | 0,31 | 0,38 | 0,26 | 0,46 | 0,52 | 0,52 / 0,71 | 0,03 / 0,38 |
| lora1@0.5 | end_wrong | 28 | 5 | 3 | 5,0 | 9,8 | 5,0 | 7,3 | 19,8 | 0,42 / 0,52 | −0,83 / 0,42 |
| lora1@0.5 | peak_wrong | 28 | 5 | 3 | 13,5 | 12,5 | 9,7 | 17,6 | 20,1 | 0,55 / 0,69 | 0,18 / 0,45 |
| lora1@0.5 | end_received | 28 | 5 | 3 | 0,21 | 0,33 | 0,18 | 0,27 | 0,62 | 0,32 / 0,64 | −0,21 / 0,45 |
| lora1@0.5 | peak_received | 28 | 5 | 3 | 0,30 | 0,39 | 0,26 | 0,46 | 0,58 | 0,49 / 0,71 | 0,04 / 0,38 |
| lora1@0.75 | end_wrong | 28 | 5 | 3 | 5,6 | 8,0 | 5,0 | 7,3 | 15,2 | 0,44 / 0,52 | −0,31 / 0,42 |
| lora1@0.75 | peak_wrong | 28 | 5 | 3 | 12,3 | 11,2 | 9,7 | 17,6 | 18,4 | 0,59 / 0,69 | 0,28 / 0,45 |
| lora1@0.75 | end_received | 28 | 5 | 3 | 0,23 | 0,33 | 0,18 | 0,27 | 0,69 | 0,36 / 0,64 | −0,59 / 0,45 |
| lora1@0.75 | peak_received | 28 | 5 | 3 | 0,28 | 0,38 | 0,26 | 0,46 | 0,59 | 0,56 / 0,71 | −0,25 / 0,38 |
| lora1@lin | end_wrong | 28 | 5 | 3 | 6,9 | 8,0 | 5,0 | 7,3 | 15,8 | 0,43 / 0,52 | −0,22 / 0,42 |
| lora1@lin | peak_wrong | 28 | 5 | 3 | 10,7 | 10,5 | 9,7 | 17,6 | 18,2 | 0,62 / 0,69 | 0,41 / 0,45 |
| lora1@lin | end_received | 28 | 5 | 3 | 0,26 | 0,33 | 0,18 | 0,27 | 0,56 | 0,43 / 0,64 | −0,47 / 0,45 |
| lora1@lin | peak_received | 28 | 5 | 3 | 0,26 | 0,37 | 0,26 | 0,46 | 0,60 | 0,46 / 0,71 | −0,21 / 0,38 |
| lora1@quad | end_wrong | 28 | 5 | 3 | 7,7 | 8,2 | 5,0 | 7,3 | 15,7 | 0,42 / 0,52 | −0,41 / 0,42 |
| lora1@quad | peak_wrong | 28 | 5 | 3 | 9,8 | 10,6 | 9,7 | 17,6 | 20,4 | 0,65 / 0,69 | 0,33 / 0,45 |
| lora1@quad | end_received | 28 | 5 | 3 | 0,28 | 0,33 | 0,18 | 0,27 | 0,59 | 0,43 / 0,64 | −0,44 / 0,45 |
| lora1@quad | peak_received | 28 | 5 | 3 | 0,26 | 0,39 | 0,26 | 0,46 | 0,60 | 0,44 / 0,71 | −0,25 / 0,38 |
| lora3@0.25 | end_wrong | 28 | 5 | 3 | 5,0 | 7,9 | 5,0 | 7,3 | 13,1 | 0,54 / 0,52 | −0,38 / 0,42 |
| lora3@0.25 | peak_wrong | 28 | 5 | 3 | 13,8 | 12,2 | 9,7 | 17,6 | 18,1 | 0,59 / 0,69 | 0,32 / 0,45 |
| lora3@0.25 | end_received | 28 | 5 | 3 | 0,19 | 0,24 | 0,18 | 0,27 | 0,38 | 0,63 / 0,64 | 0,06 / 0,45 |
| lora3@0.25 | peak_received | 28 | 5 | 3 | 0,29 | 0,27 | 0,26 | 0,46 | 0,37 | 0,85 / 0,71 | 0,31 / 0,38 |
| lora3@0.5 | end_wrong | 28 | 5 | 3 | 4,8 | 8,3 | 5,0 | 7,3 | 14,0 | 0,53 / 0,52 | −0,43 / 0,42 |
| lora3@0.5 | peak_wrong | 28 | 5 | 3 | 12,9 | 11,2 | 9,7 | 17,6 | 19,5 | 0,61 / 0,69 | 0,32 / 0,45 |
| lora3@0.5 | end_received | 28 | 5 | 3 | 0,20 | 0,24 | 0,18 | 0,27 | 0,38 | 0,64 / 0,64 | 0,06 / 0,45 |
| lora3@0.5 | peak_received | 28 | 5 | 3 | 0,27 | 0,27 | 0,26 | 0,46 | 0,37 | 0,85 / 0,71 | 0,31 / 0,38 |
| lora3@0.75 | end_wrong | 28 | 5 | 3 | 5,8 | 6,7 | 5,0 | 7,3 | 11,7 | 0,54 / 0,52 | −0,01 / 0,42 |
| lora3@0.75 | peak_wrong | 28 | 5 | 3 | 11,2 | 9,9 | 9,7 | 17,6 | 15,3 | 0,67 / 0,69 | 0,41 / 0,45 |
| lora3@0.75 | end_received | 28 | 5 | 3 | 0,24 | 0,23 | 0,18 | 0,27 | 0,37 | 0,55 / 0,64 | 0,12 / 0,45 |
| lora3@0.75 | peak_received | 28 | 5 | 3 | 0,25 | 0,27 | 0,26 | 0,46 | 0,33 | 0,75 / 0,71 | 0,32 / 0,38 |
| lora3@lin | end_wrong | 28 | 5 | 3 | 7,5 | 6,2 | 5,0 | 7,3 | 10,0 | 0,54 / 0,52 | 0,14 / 0,42 |
| lora3@lin | peak_wrong | 28 | 5 | 3 | 9,5 | 10,2 | 9,7 | 17,6 | 18,7 | 0,74 / 0,69 | 0,42 / 0,45 |
| lora3@lin | end_received | 28 | 5 | 3 | 0,29 | 0,22 | 0,18 | 0,27 | 0,31 | 0,55 / 0,64 | 0,17 / 0,45 |
| lora3@lin | peak_received | 28 | 5 | 3 | 0,24 | 0,27 | 0,26 | 0,46 | 0,34 | 0,64 / 0,71 | 0,30 / 0,38 |
| lora3@quad | end_wrong | 28 | 5 | 3 | 8,5 | 6,7 | 5,0 | 7,3 | 12,0 | 0,53 / 0,52 | 0,16 / 0,42 |
| lora3@quad | peak_wrong | 28 | 5 | 3 | 8,8 | 10,7 | 9,7 | 17,6 | 19,7 | 0,65 / 0,69 | 0,33 / 0,45 |
| lora3@quad | end_received | 28 | 5 | 3 | 0,32 | 0,23 | 0,18 | 0,27 | 0,30 | 0,56 / 0,64 | 0,13 / 0,45 |
| lora3@quad | peak_received | 28 | 5 | 3 | 0,24 | 0,28 | 0,26 | 0,46 | 0,40 | 0,61 / 0,71 | 0,25 / 0,38 |
| ray@0.25 | end_wrong | 28 | 5 | 3 | 6,3 | 12,7 | 5,0 | 7,3 | 28,9 | 0,29 / 0,52 | −2,04 / 0,42 |
| ray@0.25 | peak_wrong | 28 | 5 | 3 | 12,9 | 15,8 | 9,7 | 17,6 | 26,8 | 0,48 / 0,69 | −0,38 / 0,45 |
| ray@0.25 | end_received | 28 | 5 | 3 | 0,24 | 0,40 | 0,18 | 0,27 | 0,84 | 0,43 / 0,64 | −1,28 / 0,45 |
| ray@0.25 | peak_received | 28 | 5 | 3 | 0,30 | 0,45 | 0,26 | 0,46 | 0,70 | 0,59 / 0,71 | −0,79 / 0,38 |
| ray@0.5 | end_wrong | 28 | 5 | 3 | 6,9 | 12,7 | 5,0 | 7,3 | 29,8 | 0,31 / 0,52 | −2,06 / 0,42 |
| ray@0.5 | peak_wrong | 28 | 5 | 3 | 12,4 | 16,0 | 9,7 | 17,6 | 26,4 | 0,47 / 0,69 | −0,43 / 0,45 |
| ray@0.5 | end_received | 28 | 5 | 3 | 0,25 | 0,38 | 0,18 | 0,27 | 0,80 | 0,42 / 0,64 | −0,98 / 0,45 |
| ray@0.5 | peak_received | 28 | 5 | 3 | 0,29 | 0,42 | 0,26 | 0,46 | 0,65 | 0,57 / 0,71 | −0,59 / 0,38 |
| ray@0.75 | end_wrong | 28 | 5 | 3 | 7,9 | 11,9 | 5,0 | 7,3 | 24,0 | 0,40 / 0,52 | −1,70 / 0,42 |
| ray@0.75 | peak_wrong | 28 | 5 | 3 | 10,9 | 15,5 | 9,7 | 17,6 | 22,7 | 0,43 / 0,69 | −0,35 / 0,45 |
| ray@0.75 | end_received | 28 | 5 | 3 | 0,27 | 0,45 | 0,18 | 0,27 | 1,01 | 0,44 / 0,64 | −2,19 / 0,45 |
| ray@0.75 | peak_received | 28 | 5 | 3 | 0,27 | 0,54 | 0,26 | 0,46 | 1,07 | 0,53 / 0,71 | −1,95 / 0,38 |
| ray@lin | end_wrong | 28 | 5 | 3 | 8,9 | 9,8 | 5,0 | 7,3 | 17,4 | 0,48 / 0,52 | −1,09 / 0,42 |
| ray@lin | peak_wrong | 28 | 5 | 3 | 10,4 | 14,1 | 9,7 | 17,6 | 22,0 | 0,46 / 0,69 | −0,14 / 0,45 |
| ray@lin | end_received | 28 | 5 | 3 | 0,31 | 0,45 | 0,18 | 0,27 | 1,05 | 0,39 / 0,64 | −2,23 / 0,45 |
| ray@lin | peak_received | 28 | 5 | 3 | 0,27 | 0,55 | 0,26 | 0,46 | 1,08 | 0,50 / 0,71 | −1,97 / 0,38 |
| ray@quad | end_wrong | 28 | 5 | 3 | 9,2 | 9,7 | 5,0 | 7,3 | 18,8 | 0,48 / 0,52 | −1,10 / 0,42 |
| ray@quad | peak_wrong | 28 | 5 | 3 | 10,4 | 14,1 | 9,7 | 17,6 | 18,6 | 0,38 / 0,69 | −0,09 / 0,45 |
| ray@quad | end_received | 28 | 5 | 3 | 0,33 | 0,44 | 0,18 | 0,27 | 1,04 | 0,48 / 0,64 | −2,16 / 0,45 |
| ray@quad | peak_received | 28 | 5 | 3 | 0,27 | 0,55 | 0,26 | 0,46 | 1,06 | 0,51 / 0,71 | −1,96 / 0,38 |
| adim1@- | end_wrong | 28 | 5 | 3 | 5,5 | 8,7 | 5,0 | 7,3 | 13,9 | 0,40 / 0,52 | −0,39 / 0,42 |
| adim1@- | peak_wrong | 28 | 5 | 3 | 14,4 | 13,0 | 9,7 | 17,6 | 18,9 | 0,48 / 0,69 | 0,24 / 0,45 |
| adim1@- | end_received | 28 | 5 | 3 | 0,20 | 0,29 | 0,18 | 0,27 | 0,36 | 0,36 / 0,64 | −0,12 / 0,45 |
| adim1@- | peak_received | 28 | 5 | 3 | 0,32 | 0,35 | 0,26 | 0,46 | 0,46 | 0,52 / 0,71 | 0,14 / 0,38 |
| adim2@- | end_wrong | 28 | 5 | 3 | 5,2 | 9,9 | 5,0 | 7,3 | 23,3 | 0,44 / 0,52 | −0,92 / 0,42 |
| adim2@- | peak_wrong | 28 | 5 | 3 | 14,0 | 12,8 | 9,7 | 17,6 | 21,2 | 0,56 / 0,69 | 0,20 / 0,45 |
| adim2@- | end_received | 28 | 5 | 3 | 0,19 | 0,28 | 0,18 | 0,27 | 0,41 | 0,51 / 0,64 | −0,20 / 0,45 |
| adim2@- | peak_received | 28 | 5 | 3 | 0,30 | 0,32 | 0,26 | 0,46 | 0,40 | 0,73 / 0,71 | 0,13 / 0,38 |
| adim3@- | end_wrong | 28 | 5 | 3 | 4,8 | 7,7 | 5,0 | 7,3 | 11,0 | 0,53 / 0,52 | −0,34 / 0,42 |
| adim3@- | peak_wrong | 28 | 5 | 3 | 13,6 | 12,3 | 9,7 | 17,6 | 17,9 | 0,60 / 0,69 | 0,32 / 0,45 |
| adim3@- | end_received | 28 | 5 | 3 | 0,19 | 0,24 | 0,18 | 0,27 | 0,38 | 0,63 / 0,64 | −0,06 / 0,45 |
| adim3@- | peak_received | 28 | 5 | 3 | 0,28 | 0,27 | 0,26 | 0,46 | 0,38 | 0,84 / 0,71 | 0,28 / 0,38 |
| adim5@- | end_wrong | 28 | 5 | 3 | 5,8 | 6,3 | 5,0 | 7,3 | 9,9 | 0,57 / 0,52 | 0,11 / 0,42 |
| adim5@- | peak_wrong | 28 | 5 | 3 | 11,3 | 8,3 | 9,7 | 17,6 | 13,1 | 0,80 / 0,69 | 0,62 / 0,45 |
| adim5@- | end_received | 28 | 5 | 3 | 0,21 | 0,24 | 0,18 | 0,27 | 0,37 | 0,71 / 0,64 | 0,06 / 0,45 |
| adim5@- | peak_received | 28 | 5 | 3 | 0,23 | 0,27 | 0,26 | 0,46 | 0,40 | 0,81 / 0,71 | 0,24 / 0,38 |
| adim8@- | end_wrong | 28 | 5 | 3 | 8,2 | 6,9 | 5,0 | 7,3 | 12,9 | 0,57 / 0,52 | −0,15 / 0,42 |
| adim8@- | peak_wrong | 28 | 5 | 3 | 7,5 | 7,4 | 9,7 | 17,6 | 10,8 | 0,80 / 0,69 | 0,59 / 0,45 |
| adim8@- | end_received | 28 | 5 | 3 | 0,28 | 0,23 | 0,18 | 0,27 | 0,33 | 0,72 / 0,64 | −0,05 / 0,45 |
| adim8@- | peak_received | 28 | 5 | 3 | 0,17 | 0,27 | 0,26 | 0,46 | 0,34 | 0,78 / 0,71 | 0,19 / 0,38 |
| prova@0.1 | end_wrong | 28 | 5 | 3 | 5,3 | 9,7 | 5,0 | 7,3 | 23,3 | 0,42 / 0,52 | −0,75 / 0,42 |
| prova@0.1 | peak_wrong | 28 | 5 | 3 | 14,1 | 13,2 | 9,7 | 17,6 | 21,0 | 0,53 / 0,69 | 0,20 / 0,45 |
| prova@0.1 | end_received | 28 | 5 | 3 | 0,19 | 0,29 | 0,18 | 0,27 | 0,41 | 0,47 / 0,64 | −0,20 / 0,45 |
| prova@0.1 | peak_received | 28 | 5 | 3 | 0,30 | 0,35 | 0,26 | 0,46 | 0,49 | 0,67 / 0,71 | 0,09 / 0,38 |
| prova@0.25 | end_wrong | 28 | 5 | 3 | 5,3 | 8,8 | 5,0 | 7,3 | 15,9 | 0,48 / 0,52 | −0,54 / 0,42 |
| prova@0.25 | peak_wrong | 28 | 5 | 3 | 13,8 | 12,9 | 9,7 | 17,6 | 20,1 | 0,58 / 0,69 | 0,23 / 0,45 |
| prova@0.25 | end_received | 28 | 5 | 3 | 0,19 | 0,24 | 0,18 | 0,27 | 0,39 | 0,59 / 0,64 | 0,02 / 0,45 |
| prova@0.25 | peak_received | 28 | 5 | 3 | 0,29 | 0,28 | 0,26 | 0,46 | 0,37 | 0,83 / 0,71 | 0,29 / 0,38 |
| prova@0.5 | end_wrong | 28 | 5 | 3 | 5,1 | 5,3 | 5,0 | 7,3 | 9,9 | 0,58 / 0,52 | 0,40 / 0,42 |
| prova@0.5 | peak_wrong | 28 | 5 | 3 | 13,1 | 10,3 | 9,7 | 17,6 | 15,8 | 0,65 / 0,69 | 0,44 / 0,45 |
| prova@0.5 | end_received | 28 | 5 | 3 | 0,18 | 0,22 | 0,18 | 0,27 | 0,37 | 0,66 / 0,64 | 0,14 / 0,45 |
| prova@0.5 | peak_received | 28 | 5 | 3 | 0,27 | 0,24 | 0,26 | 0,46 | 0,32 | 0,84 / 0,71 | 0,35 / 0,38 |
| prova@0.75 | end_wrong | 28 | 5 | 3 | 5,6 | 6,5 | 5,0 | 7,3 | 10,8 | 0,55 / 0,52 | 0,06 / 0,42 |
| prova@0.75 | peak_wrong | 28 | 5 | 3 | 11,6 | 8,9 | 9,7 | 17,6 | 14,2 | 0,76 / 0,69 | 0,54 / 0,45 |
| prova@0.75 | end_received | 28 | 5 | 3 | 0,20 | 0,22 | 0,18 | 0,27 | 0,37 | 0,68 / 0,64 | 0,10 / 0,45 |
| prova@0.75 | peak_received | 28 | 5 | 3 | 0,22 | 0,25 | 0,26 | 0,46 | 0,33 | 0,84 / 0,71 | 0,33 / 0,38 |
| prova@0.9 | end_wrong | 28 | 5 | 3 | 6,6 | 6,0 | 5,0 | 7,3 | 9,1 | 0,57 / 0,52 | 0,21 / 0,42 |
| prova@0.9 | peak_wrong | 28 | 5 | 3 | 9,5 | 7,5 | 9,7 | 17,6 | 12,6 | 0,80 / 0,69 | 0,65 / 0,45 |
| prova@0.9 | end_received | 28 | 5 | 3 | 0,24 | 0,23 | 0,18 | 0,27 | 0,37 | 0,72 / 0,64 | 0,08 / 0,45 |
| prova@0.9 | peak_received | 28 | 5 | 3 | 0,19 | 0,26 | 0,26 | 0,46 | 0,31 | 0,80 / 0,71 | 0,27 / 0,38 |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|
| at_peak | lora1 | 15 | 2 | 18,9 | 23,7 | 8,9 | 27,8 | 0,55 / 0,78 |
| at_peak | lora3 | 31 | 4 | 20,2 | 14,1 | 12,1 | 22,9 | 0,43 / 0,75 |
| at_peak | ray | 37 | 5 | 16,0 | 10,2 | 10,4 | 23,6 | 0,58 / 0,77 |
| at_goal | lora1 | 15 | 2 | 18,2 | 20,8 | 5,8 | 23,1 | 0,53 / 0,81 |
| at_goal | lora3 | 31 | 4 | 19,9 | 12,3 | 9,9 | 19,9 | 0,44 / 0,76 |
| at_goal | ray | 37 | 5 | 15,2 | 9,7 | 8,9 | 20,8 | 0,57 / 0,79 |
| at_end | lora1 | 15 | 2 | 22,2 | 18,7 | 5,6 | 17,1 | 0,54 / 0,82 |
| at_end | lora3 | 31 | 4 | 25,4 | 10,6 | 8,2 | 14,6 | 0,42 / 0,72 |
| at_end | ray | 37 | 5 | 16,5 | 9,5 | 7,2 | 16,1 | 0,41 / 0,74 |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (33 grup; eşiği geçenlerin oranı 0,61)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 16 | 4 | 4 | 9 | 0,80 | 0,80 | 0,76 |
| her zaman uyar | 20 | 13 | 0 | 0 | 1,00 | 0,61 | 0,61 |
| kural türü benzerse uyar | 16 | 2 | 4 | 11 | 0,80 | 0,89 | 0,82 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (24 grup; eşiği geçenlerin oranı 0,50)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 8 | 4 | 4 | 8 | 0,67 | 0,67 | 0,67 |
| her zaman uyar | 12 | 12 | 0 | 0 | 1,00 | 0,50 | 0,50 |
| kural türü benzerse uyar | 8 | 1 | 4 | 11 | 0,67 | 0,89 | 0,79 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (33 grup; eşiği geçenlerin oranı 0,45)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 7 | 0 | 8 | 18 | 0,47 | 1,00 | 0,76 |
| her zaman uyar | 15 | 18 | 0 | 0 | 1,00 | 0,45 | 0,45 |
| kural türü benzerse uyar | 14 | 4 | 1 | 14 | 0,93 | 0,78 | 0,85 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (24 grup; eşiği geçenlerin oranı 0,29)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 2 | 0 | 5 | 17 | 0,29 | 1,00 | 0,79 |
| her zaman uyar | 7 | 17 | 0 | 0 | 1,00 | 0,29 | 0,29 |
| kural türü benzerse uyar | 6 | 3 | 1 | 14 | 0,86 | 0,67 | 0,83 |

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (33 grup; eşiği geçenlerin oranı 0,61)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 18 | 1 | 2 | 12 | 0,90 | 0,95 | 0,91 |
| her zaman uyar | 20 | 13 | 0 | 0 | 1,00 | 0,61 | 0,61 |
| kural türü benzerse uyar | 16 | 2 | 4 | 11 | 0,80 | 0,89 | 0,82 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (24 grup; eşiği geçenlerin oranı 0,50)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 10 | 1 | 2 | 11 | 0,83 | 0,91 | 0,88 |
| her zaman uyar | 12 | 12 | 0 | 0 | 1,00 | 0,50 | 0,50 |
| kural türü benzerse uyar | 8 | 1 | 4 | 11 | 0,67 | 0,89 | 0,79 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (33 grup; eşiği geçenlerin oranı 0,45)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 10 | 1 | 5 | 17 | 0,67 | 0,91 | 0,82 |
| her zaman uyar | 15 | 18 | 0 | 0 | 1,00 | 0,45 | 0,45 |
| kural türü benzerse uyar | 14 | 4 | 1 | 14 | 0,93 | 0,78 | 0,85 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (24 grup; eşiği geçenlerin oranı 0,29)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 3 | 1 | 4 | 16 | 0,43 | 0,75 | 0,79 |
| her zaman uyar | 7 | 17 | 0 | 0 | 1,00 | 0,29 | 0,29 |
| kural türü benzerse uyar | 6 | 3 | 1 | 14 | 0,86 | 0,67 | 0,83 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | 3 | 4 | 3 | 1 | 18 | 18 | 15 | 4 | 3 | 1 | 3 | 0,81 |
| dil-gercek:ilgisiz | 3 | 7 | 5 | 5 | 1 | 2 | 1 | 1 | 0 | 0 | 0 | – |
| dil:benzer | 3 | 5 | 4 | 9 | 22 | 28 | 25 | 15 | 4 | 0 | 2 | 0,38 |
| dil:ilgisiz | 3 | 8 | 5 | 12 | 5 | 7 | 5 | 1 | 2 | 2 | 2 | 0,96 |
| gercek | 3 | 4 | 4 | 3 | 18 | 40 | 36 | 23 | 4 | 0 | 2 | 0,46 |
| havuz | 1 | 1 | 1 | 23 | 18 | 35 | 34 | 10 | 1 | 0 | 1 | 0,71 |
| kardes | 3 | 4 | 4 | 11 | 35 | 82 | 73 | 79 | 4 | 0 | 0 | 0,03 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | Qwen3 | 1 | 1 | 5 | 41 | 43 | 30 | 13 | 1 | 0 | 1 | 0,70 |
| dil-gercek:benzer | mGPT | 2 | 1 | 0 | 16 | 15 | 14 | 2 | 2 | 1 | 2 | 0,86 |
| dil-gercek:benzer | turkish-gpt2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | Qwen3 | 2 | 1 | 5 | 4 | 4 | 3 | 1 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | mGPT | 2 | 1 | 3 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | turkish-gpt2 | 3 | 3 | 7 | 0 | 2 | 0 | 2 | 0 | 0 | 0 | – |
| dil:benzer | Qwen3 | 1 | 1 | 2 | 36 | 36 | 27 | 12 | 1 | 0 | 1 | 0,67 |
| dil:benzer | mGPT | 2 | 1 | 3 | 29 | 35 | 36 | 20 | 2 | 0 | 1 | 0,43 |
| dil:benzer | turkish-gpt2 | 2 | 2 | 20 | 6 | 17 | 14 | 13 | 1 | 0 | 0 | −0,02 |
| dil:ilgisiz | Qwen3 | 2 | 1 | 10 | 9 | 10 | 5 | 0 | 1 | 1 | 1 | 1,02 |
| dil:ilgisiz | mGPT | 2 | 1 | 6 | 4 | 6 | 7 | 2 | 0 | 0 | 0 | – |
| dil:ilgisiz | turkish-gpt2 | 4 | 3 | 15 | 3 | 5 | 3 | 1 | 1 | 1 | 1 | 0,89 |
| gercek | Qwen3 | 1 | 1 | 1 | 41 | 52 | 51 | 25 | 1 | 0 | 1 | 0,52 |
| gercek | mGPT | 1 | 1 | 1 | 20 | 19 | 24 | 10 | 1 | 0 | 0 | 0,49 |
| gercek | turkish-gpt2 | 2 | 2 | 6 | 6 | 45 | 34 | 29 | 2 | 0 | 1 | 0,41 |
| havuz | turkish-gpt2 | 1 | 1 | 23 | 18 | 35 | 34 | 10 | 1 | 0 | 1 | 0,71 |
| kardes | Qwen3 | 1 | 1 | 9 | 43 | 70 | 64 | 69 | 1 | 0 | 0 | 0,01 |
| kardes | mGPT | 1 | 1 | 8 | 39 | 89 | 74 | 90 | 1 | 0 | 0 | −0,01 |
| kardes | turkish-gpt2 | 2 | 2 | 13 | 28 | 84 | 77 | 79 | 2 | 0 | 0 | 0,05 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 4 | 0,98 | 0,37 | 0,36 | 0,29 | 0,05 |
| dil-gercek:ilgisiz | 7 | 0,94 | 0,01 | 0,02 | 0,03 | 0,00 |
| dil:benzer | 5 | 0,83 | 0,47 | 0,67 | 0,60 | 0,40 |
| dil:ilgisiz | 8 | 0,82 | 0,09 | 0,13 | 0,08 | 0,01 |
| gercek | 4 | 0,95 | 0,32 | 0,85 | 0,75 | 0,54 |
| havuz | 1 | 0,52 | 0,79 | 1,31 | 1,26 | 0,43 |
| kardes | 4 | 0,79 | 0,90 | 2,08 | 1,88 | 2,03 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 4 | 3 / 3 | 18,2 [0,0; 41,3] · [0,0; 41,3] | 18,3 [0,0; 42,9] · [0,0; 42,9] | 4,3 [0,0; 12,8] · [0,0; 12,8] | 14,0 [0,0; 30,1] · [0,0; 30,1] |
| dil-gercek:ilgisiz | 7 | 5 / 3 | 1,0 [−0,7; 2,7] · [−0,0; 3,6] | 2,2 [0,7; 3,8] · [0,9; 4,2] | 0,9 [0,1; 2,1] · [−0,2; 1,7] | 1,3 [−0,1; 2,6] · [0,2; 3,3] |
| dil:benzer | 5 | 4 / 3 | 21,7 [6,5; 31,8] · [6,5; 36,4] | 28,0 [16,1; 35,7] · [16,6; 36,3] | 15,5 [6,8; 21,3] · [12,1; 19,9] | 12,5 [3,8; 20,1] · [3,8; 24,2] |
| dil:ilgisiz | 8 | 5 / 3 | 4,8 [1,7; 8,1] · [3,1; 9,0] | 6,6 [3,4; 9,7] · [4,8; 10,2] | 0,9 [0,2; 1,8] · [0,2; 1,9] | 5,7 [2,7; 9,0] · [4,0; 10,1] |
| gercek | 4 | 4 / 3 | 18,2 [6,1; 33,5] · [6,1; 41,3] | 40,2 [24,0; 56,5] · [18,8; 52,4] | 23,4 [10,6; 38,3] · [9,6; 29,5] | 16,9 [11,2; 23,9] · [9,1; 27,4] |
| havuz | 1 | 1 / 1 | 18,2 (tek küme) · (tek küme) | 35,2 (tek küme) · (tek küme) | 10,3 (tek küme) · (tek küme) | 24,9 (tek küme) · (tek küme) |
| kardes | 4 | 4 / 3 | 34,6 [24,9; 41,2] · [28,5; 42,6] | 81,6 [74,0; 87,9] · [69,9; 89,3] | 79,2 [72,0; 86,7] · [69,1; 90,0] | 2,4 [−0,3; 7,0] · [−0,7; 4,7] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 5 / 8 | 16,9 [2,6; 28,3] · [3,4; 27,4] | 21,4 [7,9; 30,3] · [11,8; 28,9] | 14,6 [4,7; 21,0] · [11,9; 18,0] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 4 / 7 | 17,1 [−0,4; 40,1] · [0,0; 37,7] | 16,1 [−2,2; 40,6] · [−1,9; 38,7] | 3,4 [−2,0; 11,9] · [−1,7; 11,9] |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | 10,7 | 0,714 (7) | 0,013 | 53 | 0,056 | 0,008 | 1: 0,00 · 3: 0,02 · 5: 0,26 · 7: 0,71 · 10: 0,34 · 15: 0,07 · 20: 0,03 · 30: 0,03 · 40: 0,03 · 60: 0,04 · 80: 0,02 · 160: 0,01 |
| mGPT · tr_harmony [plural] · ters | 11,0 | 0,824 (7) | 0,006 | 128 | 0,146 | 0,003 | 1: 0,00 · 3: 0,00 · 5: 0,15 · 7: 0,82 · 10: 0,53 · 15: 0,09 · 20: 0,05 · 30: 0,04 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,01 |
| turkish-gpt2 · en_number [be_present] · ters | 9,3 | 1,050 (7) | 0,006 | 186 | 0,361 | 0,007 | 1: 0,00 · 3: 0,02 · 5: 0,29 · 7: 1,05 · 10: 0,82 · 15: 0,18 · 20: 0,07 · 30: 0,05 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,01 |
| turkish-gpt2 · hu_harmony [inessive] · ters | 12,0 | 1,402 (7) | 0,004 | 313 | 0,381 | 0,011 | 1: 0,00 · 3: 0,02 · 5: 0,42 · 7: 1,40 · 10: 0,46 · 15: 0,21 · 20: 0,08 · 30: 0,04 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2 · tr_harmony [plural] · ters | 7,3 | 0,336 (10) | 0,006 | 53 | 0,219 | 0,023 | 1: 0,00 · 3: 0,00 · 5: 0,03 · 7: 0,14 · 10: 0,34 · 15: 0,17 · 20: 0,08 · 30: 0,04 · 40: 0,04 · 60: 0,02 · 80: 0,01 · 160: 0,01 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | Tesla T4 · 32 | 47 | 22 | 44 | – | 203 | 140 | 13 |
| mGPT · tr_harmony [plural] · ters | Tesla T4 · 32 | 113 | 62 | 124 | – | 403 | 289 | 28 |
| turkish-gpt2 · en_number [be_present] · ters | arm · 32 | 12 | 8 | 16 | – | 62 | 41 | 4 |
| turkish-gpt2 · hu_harmony [inessive] · ters | arm · 32 | 21 | 8 | 17 | – | 68 | 44 | 5 |
| turkish-gpt2 · tr_harmony [plural] · ters | arm · 32 | 12 | 6 | 11 | – | 48 | 34 | 3 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
