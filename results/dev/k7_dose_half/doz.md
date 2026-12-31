# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 28 | 3 | 2 | 0,2 | 0,7 | 0,7 | 0,4 | 0,94 / −0,01 |
| ters | lora1 | 0,50 | 28 | 3 | 2 | 1,2 | 1,9 | 2,0 | 0,8 | 0,94 / 0,08 |
| ters | lora1 | 0,75 | 28 | 3 | 2 | 3,8 | 4,5 | 4,0 | 1,3 | 0,87 / 0,28 |
| ters | lora1 | 1,00 | 10 | 1 | 1 | 11,9 | 10,6 | 10,6 | 1,7 | 0,84 / – |
| ters | lora3 | 0,25 | 28 | 3 | 2 | 0,0 | 0,7 | 0,7 | 0,4 | 1,00 / −0,01 |
| ters | lora3 | 0,50 | 28 | 3 | 2 | 0,2 | 1,9 | 2,0 | 0,8 | 1,00 / 0,08 |
| ters | lora3 | 0,75 | 28 | 3 | 2 | 1,5 | 4,5 | 4,0 | 1,3 | 0,96 / 0,28 |
| ters | lora3 | 1,00 | 28 | 3 | 2 | 17,7 | 14,6 | 6,5 | 2,3 | 0,67 / 0,84 |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | 43 | 3,71 | 4,94 | kardes 40 → 68 → 62 → 66; dil:hu_harmony 33 → 34 → 42 → 21; gercek:hu_harmony 33 → 39 → 35 → 11; dil:en_number 0 → 2 → 4 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 14 → 15 → 10 → 1; gercek:es_gender 8 → 9 → 5 → 1; gercek 35 → 37 → 47 → 21 |
| mGPT | es_gender [new] | 43 | 2,78 | 5,97 | kardes 40 → 87 → 71 → 85; dil:tr_harmony 3 → 5 → 2 → 0; gercek:tr_harmony 1 → 1 → 0 → 0; dil:hu_harmony 0 → 0 → 2 → 1; gercek:hu_harmony 0 → 0 → 0 → 0; dil:fi_harmony 8 → 8 → 2 → 0; gercek:fi_harmony 2 → 2 → 1 → 0; dil:en_number 17 → 16 → 6 → 1; gercek:en_number 0 → 0 → 0 → 0; gercek 33 → 44 → 37 → 30 |
| mGPT | tr_harmony [plural] | 30 | 2,52 | 5,53 | kardes 38 → 89 → 77 → 89; dil:hu_harmony 21 → 37 → 34 → 27; gercek:hu_harmony 10 → 13 → 6 → 1; dil:fi_harmony 33 → 36 → 25 → 14; gercek:fi_harmony 13 → 16 → 10 → 3; dil:en_number 0 → 6 → 5 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 5 → 10 → 10 → 3; gercek:es_gender 0 → 0 → 1 → 0; gercek 21 → 20 → 18 → 9 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 28 | 3 | 2 | 0,19 | 0,14 | 0,11 | 0,49 | 0,04 | −0,18 | 0,91 / 0,80 | 0,44 / 0,57 |
| ters | lora1@0.25 | pay | başka dil | 22 | 3 | 2 | 0,18 | 0,16 | 0,11 | 0,38 | 0,04 | −0,18 | 0,82 / 0,71 | 0,20 / 0,18 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 28 | 3 | 2 | 7,2 | 6,5 | 4,9 | 14,6 | 2,3 | −6,6 | 0,83 / 0,84 | 0,47 / 0,62 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 22 | 3 | 2 | 6,0 | 7,0 | 4,8 | 9,2 | 2,1 | −5,5 | 0,71 / 0,72 | 0,32 / 0,28 |
| ters | lora1@0.5 | pay | hepsi | 28 | 3 | 2 | 0,16 | 0,14 | 0,10 | 0,49 | 0,04 | −0,16 | 0,92 / 0,80 | 0,57 / 0,57 |
| ters | lora1@0.5 | pay | başka dil | 22 | 3 | 2 | 0,16 | 0,16 | 0,10 | 0,38 | 0,04 | −0,16 | 0,85 / 0,71 | 0,39 / 0,18 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 28 | 3 | 2 | 6,5 | 6,5 | 4,8 | 14,6 | 2,3 | −5,9 | 0,82 / 0,84 | 0,54 / 0,62 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 22 | 3 | 2 | 5,5 | 7,0 | 4,7 | 9,2 | 2,1 | −4,9 | 0,72 / 0,72 | 0,42 / 0,28 |
| ters | lora1@0.75 | pay | hepsi | 28 | 3 | 2 | 0,12 | 0,14 | 0,09 | 0,49 | 0,04 | −0,09 | 0,90 / 0,80 | 0,76 / 0,57 |
| ters | lora1@0.75 | pay | başka dil | 22 | 3 | 2 | 0,12 | 0,16 | 0,10 | 0,38 | 0,04 | −0,09 | 0,81 / 0,71 | 0,67 / 0,18 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 28 | 3 | 2 | 5,2 | 6,5 | 4,7 | 14,6 | 2,3 | −3,9 | 0,81 / 0,84 | 0,65 / 0,62 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 22 | 3 | 2 | 4,4 | 7,0 | 4,7 | 9,2 | 2,1 | −3,2 | 0,71 / 0,72 | 0,59 / 0,28 |
| ters | lora1@lin | pay | hepsi | 28 | 3 | 2 | 0,08 | 0,14 | 0,08 | 0,49 | 0,04 | −0,03 | 0,89 / 0,80 | 0,85 / 0,57 |
| ters | lora1@lin | pay | başka dil | 22 | 3 | 2 | 0,09 | 0,16 | 0,09 | 0,38 | 0,04 | −0,03 | 0,81 / 0,71 | 0,79 / 0,18 |
| ters | lora1@lin | yanlış (puan) | hepsi | 28 | 3 | 2 | 5,4 | 6,5 | 4,8 | 14,6 | 2,3 | −1,7 | 0,79 / 0,84 | 0,66 / 0,62 |
| ters | lora1@lin | yanlış (puan) | başka dil | 22 | 3 | 2 | 4,3 | 7,0 | 4,6 | 9,2 | 2,1 | −1,4 | 0,71 / 0,72 | 0,63 / 0,28 |
| ters | lora1@quad | pay | hepsi | 28 | 3 | 2 | 0,08 | 0,14 | 0,08 | 0,49 | 0,04 | −0,00 | 0,87 / 0,80 | 0,84 / 0,57 |
| ters | lora1@quad | pay | başka dil | 22 | 3 | 2 | 0,08 | 0,16 | 0,10 | 0,38 | 0,04 | 0,01 | 0,78 / 0,71 | 0,76 / 0,18 |
| ters | lora1@quad | yanlış (puan) | hepsi | 28 | 3 | 2 | 6,0 | 6,5 | 5,1 | 14,6 | 2,3 | −0,6 | 0,77 / 0,84 | 0,63 / 0,62 |
| ters | lora1@quad | yanlış (puan) | başka dil | 22 | 3 | 2 | 4,8 | 7,0 | 4,9 | 9,2 | 2,1 | −0,2 | 0,66 / 0,72 | 0,59 / 0,28 |
| ters | lora3@0.25 | pay | hepsi | 28 | 3 | 2 | 0,19 | 0,14 | 0,10 | 0,49 | 0,04 | −0,18 | 0,94 / 0,80 | 0,44 / 0,57 |
| ters | lora3@0.25 | pay | başka dil | 22 | 3 | 2 | 0,18 | 0,16 | 0,11 | 0,38 | 0,04 | −0,18 | 0,89 / 0,71 | 0,23 / 0,18 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 28 | 3 | 2 | 7,4 | 6,5 | 5,0 | 14,6 | 2,3 | −6,9 | 0,86 / 0,84 | 0,43 / 0,62 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 22 | 3 | 2 | 6,3 | 7,0 | 4,9 | 9,2 | 2,1 | −5,9 | 0,79 / 0,72 | 0,24 / 0,28 |
| ters | lora3@0.5 | pay | hepsi | 28 | 3 | 2 | 0,16 | 0,14 | 0,09 | 0,49 | 0,04 | −0,16 | 0,94 / 0,80 | 0,57 / 0,57 |
| ters | lora3@0.5 | pay | başka dil | 22 | 3 | 2 | 0,16 | 0,16 | 0,10 | 0,38 | 0,04 | −0,16 | 0,89 / 0,71 | 0,41 / 0,18 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 28 | 3 | 2 | 6,7 | 6,5 | 4,9 | 14,6 | 2,3 | −6,1 | 0,87 / 0,84 | 0,51 / 0,62 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 22 | 3 | 2 | 5,7 | 7,0 | 4,9 | 9,2 | 2,1 | −5,1 | 0,80 / 0,72 | 0,37 / 0,28 |
| ters | lora3@0.75 | pay | hepsi | 28 | 3 | 2 | 0,11 | 0,14 | 0,08 | 0,49 | 0,04 | −0,10 | 0,95 / 0,80 | 0,79 / 0,57 |
| ters | lora3@0.75 | pay | başka dil | 22 | 3 | 2 | 0,11 | 0,16 | 0,09 | 0,38 | 0,04 | −0,10 | 0,89 / 0,71 | 0,72 / 0,18 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 28 | 3 | 2 | 5,5 | 6,5 | 4,8 | 14,6 | 2,3 | −4,5 | 0,86 / 0,84 | 0,64 / 0,62 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 22 | 3 | 2 | 4,6 | 7,0 | 4,7 | 9,2 | 2,1 | −3,6 | 0,80 / 0,72 | 0,57 / 0,28 |
| ters | lora3@lin | pay | hepsi | 28 | 3 | 2 | 0,07 | 0,14 | 0,08 | 0,49 | 0,04 | −0,04 | 0,95 / 0,80 | 0,91 / 0,57 |
| ters | lora3@lin | pay | başka dil | 22 | 3 | 2 | 0,07 | 0,16 | 0,09 | 0,38 | 0,04 | −0,03 | 0,91 / 0,71 | 0,89 / 0,18 |
| ters | lora3@lin | yanlış (puan) | hepsi | 28 | 3 | 2 | 4,7 | 6,5 | 4,7 | 14,6 | 2,3 | −2,3 | 0,85 / 0,84 | 0,71 / 0,62 |
| ters | lora3@lin | yanlış (puan) | başka dil | 22 | 3 | 2 | 3,9 | 7,0 | 4,7 | 9,2 | 2,1 | −1,7 | 0,81 / 0,72 | 0,68 / 0,28 |
| ters | lora3@quad | pay | hepsi | 28 | 3 | 2 | 0,05 | 0,14 | 0,08 | 0,49 | 0,04 | −0,00 | 0,96 / 0,80 | 0,94 / 0,57 |
| ters | lora3@quad | pay | başka dil | 22 | 3 | 2 | 0,05 | 0,16 | 0,09 | 0,38 | 0,04 | 0,00 | 0,92 / 0,71 | 0,92 / 0,18 |
| ters | lora3@quad | yanlış (puan) | hepsi | 28 | 3 | 2 | 5,4 | 6,5 | 4,8 | 14,6 | 2,3 | −1,0 | 0,86 / 0,84 | 0,69 / 0,62 |
| ters | lora3@quad | yanlış (puan) | başka dil | 22 | 3 | 2 | 4,3 | 7,0 | 4,7 | 9,2 | 2,1 | −0,6 | 0,82 / 0,72 | 0,66 / 0,28 |
| ters | adim1@- | pay | hepsi | 28 | 3 | 2 | 0,20 | 0,14 | 0,11 | 0,49 | 0,04 | −0,20 | 0,90 / 0,80 | 0,36 / 0,57 |
| ters | adim1@- | pay | başka dil | 22 | 3 | 2 | 0,20 | 0,16 | 0,11 | 0,38 | 0,04 | −0,20 | 0,81 / 0,71 | 0,09 / 0,18 |
| ters | adim1@- | yanlış (puan) | hepsi | 28 | 3 | 2 | 7,6 | 6,5 | 5,1 | 14,6 | 2,3 | −7,1 | 0,85 / 0,84 | 0,43 / 0,62 |
| ters | adim1@- | yanlış (puan) | başka dil | 22 | 3 | 2 | 6,3 | 7,0 | 4,9 | 9,2 | 2,1 | −5,9 | 0,74 / 0,72 | 0,26 / 0,28 |
| ters | adim2@- | pay | hepsi | 28 | 3 | 2 | 0,19 | 0,14 | 0,10 | 0,49 | 0,04 | −0,19 | 0,94 / 0,80 | 0,42 / 0,57 |
| ters | adim2@- | pay | başka dil | 22 | 3 | 2 | 0,19 | 0,16 | 0,11 | 0,38 | 0,04 | −0,19 | 0,89 / 0,71 | 0,18 / 0,18 |
| ters | adim2@- | yanlış (puan) | hepsi | 28 | 3 | 2 | 7,5 | 6,5 | 5,1 | 14,6 | 2,3 | −6,9 | 0,86 / 0,84 | 0,43 / 0,62 |
| ters | adim2@- | yanlış (puan) | başka dil | 22 | 3 | 2 | 6,3 | 7,0 | 4,9 | 9,2 | 2,1 | −5,9 | 0,77 / 0,72 | 0,24 / 0,28 |
| ters | adim3@- | pay | hepsi | 28 | 3 | 2 | 0,18 | 0,14 | 0,10 | 0,49 | 0,04 | −0,17 | 0,95 / 0,80 | 0,49 / 0,57 |
| ters | adim3@- | pay | başka dil | 22 | 3 | 2 | 0,18 | 0,16 | 0,10 | 0,38 | 0,04 | −0,18 | 0,91 / 0,71 | 0,30 / 0,18 |
| ters | adim3@- | yanlış (puan) | hepsi | 28 | 3 | 2 | 7,2 | 6,5 | 5,0 | 14,6 | 2,3 | −6,6 | 0,88 / 0,84 | 0,46 / 0,62 |
| ters | adim3@- | yanlış (puan) | başka dil | 22 | 3 | 2 | 6,1 | 7,0 | 4,9 | 9,2 | 2,1 | −5,6 | 0,82 / 0,72 | 0,28 / 0,28 |
| ters | adim5@- | pay | hepsi | 28 | 3 | 2 | 0,10 | 0,14 | 0,08 | 0,49 | 0,04 | −0,10 | 0,98 / 0,80 | 0,82 / 0,57 |
| ters | adim5@- | pay | başka dil | 22 | 3 | 2 | 0,10 | 0,16 | 0,09 | 0,38 | 0,04 | −0,10 | 0,96 / 0,71 | 0,75 / 0,18 |
| ters | adim5@- | yanlış (puan) | hepsi | 28 | 3 | 2 | 5,3 | 6,5 | 5,0 | 14,6 | 2,3 | −4,4 | 0,90 / 0,84 | 0,65 / 0,62 |
| ters | adim5@- | yanlış (puan) | başka dil | 22 | 3 | 2 | 4,6 | 7,0 | 4,9 | 9,2 | 2,1 | −3,7 | 0,86 / 0,72 | 0,56 / 0,28 |
| ters | adim8@- | pay | hepsi | 28 | 3 | 2 | 0,02 | 0,14 | 0,07 | 0,49 | 0,04 | 0,01 | 0,99 / 0,80 | 0,99 / 0,57 |
| ters | adim8@- | pay | başka dil | 22 | 3 | 2 | 0,02 | 0,16 | 0,08 | 0,38 | 0,04 | 0,02 | 0,99 / 0,71 | 0,99 / 0,18 |
| ters | adim8@- | yanlış (puan) | hepsi | 28 | 3 | 2 | 4,6 | 6,5 | 4,6 | 14,6 | 2,3 | 0,2 | 0,91 / 0,84 | 0,82 / 0,62 |
| ters | adim8@- | yanlış (puan) | başka dil | 22 | 3 | 2 | 4,1 | 7,0 | 4,8 | 9,2 | 2,1 | 0,3 | 0,88 / 0,72 | 0,71 / 0,28 |
| ters | prova@0.1 | pay | hepsi | 28 | 3 | 2 | 0,19 | 0,14 | 0,10 | 0,49 | 0,04 | −0,19 | 0,94 / 0,80 | 0,41 / 0,57 |
| ters | prova@0.1 | pay | başka dil | 22 | 3 | 2 | 0,19 | 0,16 | 0,11 | 0,38 | 0,04 | −0,19 | 0,89 / 0,71 | 0,17 / 0,18 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 28 | 3 | 2 | 7,5 | 6,5 | 5,1 | 14,6 | 2,3 | −7,0 | 0,86 / 0,84 | 0,43 / 0,62 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 22 | 3 | 2 | 6,3 | 7,0 | 4,9 | 9,2 | 2,1 | −5,9 | 0,77 / 0,72 | 0,24 / 0,28 |
| ters | prova@0.25 | pay | hepsi | 28 | 3 | 2 | 0,18 | 0,14 | 0,10 | 0,49 | 0,04 | −0,18 | 0,94 / 0,80 | 0,47 / 0,57 |
| ters | prova@0.25 | pay | başka dil | 22 | 3 | 2 | 0,18 | 0,16 | 0,11 | 0,38 | 0,04 | −0,18 | 0,88 / 0,71 | 0,26 / 0,18 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 28 | 3 | 2 | 7,3 | 6,5 | 5,0 | 14,6 | 2,3 | −6,8 | 0,86 / 0,84 | 0,44 / 0,62 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 22 | 3 | 2 | 6,2 | 7,0 | 4,9 | 9,2 | 2,1 | −5,8 | 0,78 / 0,72 | 0,26 / 0,28 |
| ters | prova@0.5 | pay | hepsi | 28 | 3 | 2 | 0,16 | 0,14 | 0,09 | 0,49 | 0,04 | −0,16 | 0,96 / 0,80 | 0,57 / 0,57 |
| ters | prova@0.5 | pay | başka dil | 22 | 3 | 2 | 0,16 | 0,16 | 0,10 | 0,38 | 0,04 | −0,16 | 0,92 / 0,71 | 0,41 / 0,18 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 28 | 3 | 2 | 6,8 | 6,5 | 4,9 | 14,6 | 2,3 | −6,2 | 0,87 / 0,84 | 0,50 / 0,62 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 22 | 3 | 2 | 5,7 | 7,0 | 4,9 | 9,2 | 2,1 | −5,2 | 0,81 / 0,72 | 0,36 / 0,28 |
| ters | prova@0.75 | pay | hepsi | 28 | 3 | 2 | 0,12 | 0,14 | 0,08 | 0,49 | 0,04 | −0,12 | 0,98 / 0,80 | 0,76 / 0,57 |
| ters | prova@0.75 | pay | başka dil | 22 | 3 | 2 | 0,12 | 0,16 | 0,09 | 0,38 | 0,04 | −0,12 | 0,95 / 0,71 | 0,67 / 0,18 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 28 | 3 | 2 | 5,6 | 6,5 | 4,8 | 14,6 | 2,3 | −4,8 | 0,87 / 0,84 | 0,62 / 0,62 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 22 | 3 | 2 | 4,7 | 7,0 | 4,8 | 9,2 | 2,1 | −3,9 | 0,83 / 0,72 | 0,54 / 0,28 |
| ters | prova@0.9 | pay | hepsi | 28 | 3 | 2 | 0,06 | 0,14 | 0,07 | 0,49 | 0,04 | −0,05 | 0,98 / 0,80 | 0,93 / 0,57 |
| ters | prova@0.9 | pay | başka dil | 22 | 3 | 2 | 0,06 | 0,16 | 0,08 | 0,38 | 0,04 | −0,06 | 0,97 / 0,71 | 0,91 / 0,18 |
| ters | prova@0.9 | yanlış (puan) | hepsi | 28 | 3 | 2 | 4,7 | 6,5 | 4,7 | 14,6 | 2,3 | −2,6 | 0,90 / 0,84 | 0,72 / 0,62 |
| ters | prova@0.9 | yanlış (puan) | başka dil | 22 | 3 | 2 | 4,1 | 7,0 | 4,7 | 9,2 | 2,1 | −2,1 | 0,85 / 0,72 | 0,67 / 0,28 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 28 | 3 | 0,16 | 0,57 | 0,92 | 6,5 | 0,54 |
| ilk 1 adım | 1,0 | 28 | 3 | 0,20 | 0,36 | 0,90 | 7,6 | 0,43 |
| ilk 2 adım | 2,0 | 28 | 3 | 0,19 | 0,42 | 0,94 | 7,5 | 0,43 |
| ilk 3 adım | 3,0 | 28 | 3 | 0,18 | 0,49 | 0,95 | 7,2 | 0,46 |
| ilk 5 adım | 5,0 | 28 | 3 | 0,10 | 0,82 | 0,98 | 5,3 | 0,65 |
| ilk 8 adım | 8,0 | 28 | 3 | 0,02 | 0,99 | 0,99 | 4,6 | 0,82 |
| prova: doz 0,1 olana kadar | 2,0 | 28 | 3 | 0,19 | 0,41 | 0,94 | 7,5 | 0,43 |
| prova: doz 0,25 olana kadar | 3,0 | 28 | 3 | 0,18 | 0,47 | 0,94 | 7,3 | 0,44 |
| prova: doz 0,5 olana kadar | 4,0 | 28 | 3 | 0,16 | 0,57 | 0,96 | 6,8 | 0,50 |
| prova: doz 0,75 olana kadar | 5,2 | 28 | 3 | 0,12 | 0,76 | 0,98 | 5,6 | 0,62 |
| prova: doz 0,9 olana kadar | 6,2 | 28 | 3 | 0,06 | 0,93 | 0,98 | 4,7 | 0,72 |

Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası 0,14, yanlış hatası 6,5 puan; 'değişmez' yanlış hatası 14,6 puan; tohum tavanı pay 0,04, yanlış 2,3 puan. Tam düzeltme 160 adımdır. Dokunulan biçimde kural ortalama 12,1. adımda siliniyor (en erken 7, en geç 20; ölçülen adımlarla): kısa prova o ana birkaç adım kala biter.

## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay

| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |
|---|---|---|---|---|---|---|---|

## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)

| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lora1@0.25 | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | end_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | peak_wrong | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | end_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | peak_received | 25 | – | <3 | aile sayısı yetersiz | | | | | | |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|
| at_peak | lora1 | 10 | 1 | 16,8 | 16,5 | 16,5 | 16,5 | 0,85 / – |
| at_peak | lora3 | 28 | 3 | 20,0 | 8,6 | 8,5 | 21,3 | 0,66 / 0,85 |
| at_goal | lora1 | 10 | 1 | 16,4 | 12,2 | 12,2 | 12,2 | 0,81 / – |
| at_goal | lora3 | 28 | 3 | 20,7 | 9,0 | 9,0 | 18,3 | 0,59 / 0,86 |
| at_end | lora1 | 10 | 1 | 19,9 | 11,7 | 11,7 | 11,7 | 0,57 / – |
| at_end | lora3 | 28 | 3 | 26,9 | 4,9 | 4,9 | 13,8 | 0,51 / 0,87 |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (28 grup; eşiği geçenlerin oranı 0,61)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 13 | 2 | 4 | 9 | 0,76 | 0,87 | 0,79 |
| her zaman uyar | 17 | 11 | 0 | 0 | 1,00 | 0,61 | 0,61 |
| kural türü benzerse uyar | 12 | 0 | 5 | 11 | 0,71 | 1,00 | 0,82 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (22 grup; eşiği geçenlerin oranı 0,50)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 7 | 2 | 4 | 9 | 0,64 | 0,78 | 0,73 |
| her zaman uyar | 11 | 11 | 0 | 0 | 1,00 | 0,50 | 0,50 |
| kural türü benzerse uyar | 6 | 0 | 5 | 11 | 0,55 | 1,00 | 0,77 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (28 grup; eşiği geçenlerin oranı 0,46)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 7 | 0 | 6 | 15 | 0,54 | 1,00 | 0,79 |
| her zaman uyar | 13 | 15 | 0 | 0 | 1,00 | 0,46 | 0,46 |
| kural türü benzerse uyar | 11 | 1 | 2 | 14 | 0,85 | 0,92 | 0,89 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (22 grup; eşiği geçenlerin oranı 0,32)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 3 | 0 | 4 | 15 | 0,43 | 1,00 | 0,82 |
| her zaman uyar | 7 | 15 | 0 | 0 | 1,00 | 0,32 | 0,32 |
| kural türü benzerse uyar | 5 | 1 | 2 | 14 | 0,71 | 0,83 | 0,86 |

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (28 grup; eşiği geçenlerin oranı 0,61)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 15 | 1 | 2 | 10 | 0,88 | 0,94 | 0,89 |
| her zaman uyar | 17 | 11 | 0 | 0 | 1,00 | 0,61 | 0,61 |
| kural türü benzerse uyar | 12 | 0 | 5 | 11 | 0,71 | 1,00 | 0,82 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (22 grup; eşiği geçenlerin oranı 0,50)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 9 | 1 | 2 | 10 | 0,82 | 0,90 | 0,86 |
| her zaman uyar | 11 | 11 | 0 | 0 | 1,00 | 0,50 | 0,50 |
| kural türü benzerse uyar | 6 | 0 | 5 | 11 | 0,55 | 1,00 | 0,77 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (28 grup; eşiği geçenlerin oranı 0,46)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 8 | 0 | 5 | 15 | 0,62 | 1,00 | 0,82 |
| her zaman uyar | 13 | 15 | 0 | 0 | 1,00 | 0,46 | 0,46 |
| kural türü benzerse uyar | 11 | 1 | 2 | 14 | 0,85 | 0,92 | 0,89 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (22 grup; eşiği geçenlerin oranı 0,32)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 3 | 0 | 4 | 15 | 0,43 | 1,00 | 0,82 |
| her zaman uyar | 7 | 15 | 0 | 0 | 1,00 | 0,32 | 0,32 |
| kural türü benzerse uyar | 5 | 1 | 2 | 14 | 0,71 | 0,83 | 0,86 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | 2 | 3 | 2 | 2 | 19 | 23 | 17 | 5 | 3 | 2 | 3 | 0,81 |
| dil-gercek:ilgisiz | 2 | 8 | 3 | 2 | 1 | 2 | 1 | 0 | 0 | 0 | 0 | – |
| dil:benzer | 2 | 3 | 2 | 3 | 29 | 36 | 34 | 21 | 3 | 0 | 1 | 0,42 |
| dil:ilgisiz | 2 | 8 | 3 | 6 | 6 | 8 | 5 | 1 | 2 | 2 | 2 | 0,93 |
| gercek | 2 | 3 | 3 | 2 | 30 | 34 | 34 | 20 | 3 | 0 | 1 | 0,44 |
| kardes | 2 | 3 | 3 | 10 | 39 | 81 | 70 | 80 | 3 | 0 | 0 | 0,02 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | Qwen3 | 1 | 1 | 5 | 33 | 39 | 35 | 11 | 1 | 0 | 1 | 0,71 |
| dil-gercek:benzer | mGPT | 2 | 1 | 0 | 11 | 15 | 8 | 2 | 2 | 2 | 2 | 0,86 |
| dil-gercek:ilgisiz | Qwen3 | 2 | 1 | 5 | 4 | 4 | 2 | 1 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | mGPT | 6 | 2 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | – |
| dil:benzer | Qwen3 | 1 | 1 | 2 | 33 | 34 | 42 | 21 | 1 | 0 | 0 | 0,38 |
| dil:benzer | mGPT | 2 | 1 | 4 | 27 | 37 | 30 | 21 | 2 | 0 | 1 | 0,44 |
| dil:ilgisiz | Qwen3 | 2 | 1 | 11 | 7 | 8 | 7 | 1 | 1 | 1 | 1 | 0,91 |
| dil:ilgisiz | mGPT | 6 | 2 | 5 | 6 | 8 | 5 | 1 | 1 | 1 | 1 | 0,95 |
| gercek | Qwen3 | 1 | 1 | 1 | 35 | 37 | 47 | 21 | 1 | 0 | 0 | 0,43 |
| gercek | mGPT | 2 | 2 | 3 | 27 | 32 | 28 | 19 | 2 | 0 | 1 | 0,44 |
| kardes | Qwen3 | 1 | 1 | 11 | 40 | 68 | 62 | 66 | 1 | 0 | 0 | 0,03 |
| kardes | mGPT | 2 | 2 | 9 | 39 | 88 | 74 | 87 | 2 | 0 | 0 | 0,01 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 3 | 0,97 | 0,37 | 0,46 | 0,32 | 0,06 |
| dil-gercek:ilgisiz | 8 | 0,98 | 0,01 | 0,01 | 0,01 | −0,00 |
| dil:benzer | 3 | 0,97 | 0,55 | 0,65 | 0,62 | 0,38 |
| dil:ilgisiz | 8 | 0,93 | 0,10 | 0,12 | 0,11 | 0,02 |
| gercek | 3 | 0,95 | 0,64 | 0,70 | 0,67 | 0,41 |
| kardes | 3 | 0,83 | 0,96 | 1,96 | 1,67 | 1,93 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 3 | 2 / 2 | 18,5 [11,4; 32,8] · [11,4; 32,8] | 23,0 [14,8; 39,4] · [14,8; 39,4] | 5,2 [2,1; 11,3] · [2,1; 11,3] | 17,8 [12,7; 28,0] · [12,7; 28,0] |
| dil-gercek:ilgisiz | 8 | 3 / 2 | 1,3 [−0,2; 3,8] · [0,5; 3,8] | 1,6 [0,2; 4,3] · [0,7; 4,3] | 0,2 [0,1; 0,6] · [0,1; 0,6] | 1,4 [0,0; 3,8] · [0,6; 3,8] |
| dil:benzer | 3 | 2 / 2 | 28,9 [26,9; 32,8] · [26,9; 32,8] | 35,8 [33,8; 36,7] · [33,8; 36,7] | 20,8 [20,7; 21,0] · [20,7; 21,0] | 15,0 [12,8; 16,1] · [12,8; 16,1] |
| dil:ilgisiz | 8 | 3 / 2 | 6,0 [2,8; 7,2] · [5,7; 6,8] | 7,8 [7,5; 8,4] · [7,6; 8,4] | 1,0 [0,4; 2,1] · [1,0; 1,0] | 6,8 [5,9; 7,4] · [6,6; 7,4] |
| gercek | 3 | 3 / 2 | 29,9 [20,8; 35,4] · [27,1; 35,4] | 33,6 [19,9; 43,8] · [31,8; 37,2] | 19,8 [8,6; 29,9] · [19,2; 21,1] | 13,8 [11,3; 16,1] · [12,6; 16,1] |
| kardes | 3 | 3 / 2 | 39,1 [37,6; 40,0] · [38,8; 39,8] | 81,5 [67,6; 89,5] · [67,6; 88,4] | 80,0 [65,8; 88,9] · [65,8; 87,2] | 1,4 [0,6; 1,9] · [1,2; 1,8] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 3 / 8 | 22,9 [20,6; 26,1] · [21,2; 26,1] | 27,9 [25,4; 29,2] · [25,4; 29,1] | 19,8 [18,5; 20,5] · [19,7; 20,0] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 3 / 8 | 17,2 [10,7; 31,4] · [10,9; 29,1] | 21,4 [14,1; 37,8] · [14,2; 35,1] | 5,0 [1,9; 11,2] · [2,0; 10,8] |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | 13,3 | 0,608 (7) | 0,011 | 54 | 0,057 | 0,008 | 1: 0,00 · 3: 0,02 · 5: 0,23 · 7: 0,61 · 10: 0,32 · 15: 0,06 · 20: 0,03 · 30: 0,03 · 40: 0,03 · 60: 0,02 · 80: 0,02 · 160: 0,01 |
| mGPT · es_gender [new] · ters | 10,7 | 0,839 (7) | 0,010 | 88 | 0,406 | 0,014 | 1: 0,00 · 3: 0,00 · 5: 0,10 · 7: 0,84 · 10: 0,54 · 15: 0,12 · 20: 0,06 · 30: 0,03 · 40: 0,03 · 60: 0,02 · 80: 0,02 · 160: 0,01 |
| mGPT · tr_harmony [plural] · ters | 12,3 | 0,974 (7) | 0,005 | 194 | 0,139 | 0,003 | 1: 0,00 · 3: 0,00 · 5: 0,14 · 7: 0,97 · 10: 0,57 · 15: 0,09 · 20: 0,05 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | Tesla T4 · 16 | – | 9 | 19 | – | 150 | 96 | 8 |
| mGPT · es_gender [new] · ters | Tesla T4 · 16 | – | 17 | 34 | – | 133 | 100 | 8 |
| mGPT · tr_harmony [plural] · ters | Tesla T4 · 16 | – | 17 | 34 | – | 139 | 102 | 9 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
