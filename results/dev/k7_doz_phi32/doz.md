# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 20 | 2 | 1 | 1,0 | 1,5 | 1,5 | 0,7 | 0,75 / – |
| ters | lora1 | 0,50 | 20 | 2 | 1 | 6,1 | 3,0 | 3,0 | 1,3 | 0,50 / – |
| ters | lora1 | 0,75 | 20 | 2 | 1 | 13,0 | 5,8 | 5,8 | 2,2 | 0,48 / – |
| ters | lora1 | 1,00 | 10 | 1 | 1 | 20,9 | 19,7 | 19,7 | 4,6 | 0,52 / – |
| ters | lora3 | 0,25 | 20 | 2 | 1 | 5,5 | 1,5 | 1,5 | 0,7 | 0,45 / – |
| ters | lora3 | 0,50 | 20 | 2 | 1 | 12,6 | 3,0 | 3,0 | 1,3 | 0,17 / – |
| ters | lora3 | 0,75 | 20 | 2 | 1 | 17,0 | 5,8 | 5,8 | 2,2 | 0,10 / – |
| ters | lora3 | 1,00 | 20 | 2 | 1 | 28,7 | 16,2 | 16,2 | 3,0 | −0,39 / – |
| ters | ray | 0,25 | 20 | 2 | 1 | 3,1 | 1,5 | 1,5 | 0,7 | 0,54 / – |
| ters | ray | 0,50 | 20 | 2 | 1 | 10,6 | 3,0 | 3,0 | 1,3 | 0,33 / – |
| ters | ray | 0,75 | 20 | 2 | 1 | 19,7 | 5,8 | 5,8 | 2,2 | 0,15 / – |
| ters | ray | 1,00 | 20 | 2 | 1 | 26,9 | 16,2 | 16,2 | 3,0 | −0,20 / – |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| Phi-4-mini-instruct | es_gender [new] | 43 | 6,13 | 6,07 | kardes 31 → 78 → 78 → 77; dil:tr_harmony 5 → 6 → 3 → 0; gercek:tr_harmony 3 → 3 → 1 → 0; dil:hu_harmony 0 → 1 → 1 → 0; gercek:hu_harmony −1 → 0 → −1 → 0; dil:fi_harmony 13 → 16 → 7 → 3; gercek:fi_harmony 9 → 12 → 7 → 2; dil:en_number 22 → 24 → 21 → 7; gercek:en_number 0 → 0 → 0 → 0; gercek 43 → 56 → 58 → 26 |
| Phi-4-mini-instruct | tr_harmony [plural] | 27 | 3,89 | 7,38 | kardes 40 → 77 → 66 → 72; dil:hu_harmony 37 → 38 → 40 → 24; gercek:hu_harmony 25 → 25 → 12 → 4; dil:fi_harmony 32 → 32 → 19 → 7; gercek:fi_harmony 28 → 28 → 8 → 2; dil:en_number −1 → 1 → 2 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 3 → 3 → 0 → −2; gercek:es_gender 1 → 1 → 0 → 0; gercek 30 → 30 → 30 → 10 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 20 | 2 | 1 | 0,17 | 0,47 | 0,26 | 0,47 | 0,04 | −0,03 | 0,72 / – | 0,53 / −2,42 |
| ters | lora1@0.25 | pay | başka dil | 16 | 2 | 1 | 0,16 | 0,35 | 0,19 | 0,35 | 0,04 | 0,00 | 0,48 / – | 0,12 / −2,74 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 20 | 2 | 1 | 9,7 | 16,2 | 12,1 | 16,2 | 3,0 | −5,3 | 0,65 / – | 0,22 / −1,07 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 16 | 2 | 1 | 8,4 | 11,2 | 8,7 | 11,2 | 3,1 | −2,9 | 0,58 / – | 0,17 / −0,73 |
| ters | lora1@0.5 | pay | hepsi | 20 | 2 | 1 | 0,26 | 0,47 | 0,26 | 0,47 | 0,04 | 0,11 | 0,37 / – | −0,12 / −2,42 |
| ters | lora1@0.5 | pay | başka dil | 16 | 2 | 1 | 0,29 | 0,35 | 0,19 | 0,35 | 0,04 | 0,16 | 0,12 / – | −1,67 / −2,74 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 20 | 2 | 1 | 13,3 | 16,2 | 13,3 | 16,2 | 3,0 | 0,7 | 0,26 / – | −0,19 / −1,07 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 16 | 2 | 1 | 13,7 | 11,2 | 10,7 | 11,2 | 3,1 | 3,8 | 0,11 / – | −0,77 / −0,73 |
| ters | lora1@0.75 | pay | hepsi | 20 | 2 | 1 | 0,28 | 0,47 | 0,25 | 0,47 | 0,04 | 0,22 | 0,42 / – | −0,53 / −2,42 |
| ters | lora1@0.75 | pay | başka dil | 16 | 2 | 1 | 0,34 | 0,35 | 0,19 | 0,35 | 0,04 | 0,28 | 0,10 / – | −2,82 / −2,74 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 20 | 2 | 1 | 13,6 | 16,2 | 12,8 | 16,2 | 3,0 | 6,2 | 0,32 / – | −0,30 / −1,07 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 16 | 2 | 1 | 16,0 | 11,2 | 11,0 | 11,2 | 3,1 | 8,7 | 0,16 / – | −1,33 / −0,73 |
| ters | lora1@lin | pay | hepsi | 20 | 2 | 1 | 0,34 | 0,47 | 0,25 | 0,47 | 0,04 | 0,33 | 0,26 / – | −1,26 / −2,42 |
| ters | lora1@lin | pay | başka dil | 16 | 2 | 1 | 0,40 | 0,35 | 0,21 | 0,35 | 0,04 | 0,39 | 0,04 / – | −4,59 / −2,74 |
| ters | lora1@lin | yanlış (puan) | hepsi | 20 | 2 | 1 | 14,5 | 16,2 | 12,4 | 16,2 | 3,0 | 11,0 | 0,37 / – | −0,61 / −1,07 |
| ters | lora1@lin | yanlış (puan) | başka dil | 16 | 2 | 1 | 17,5 | 11,2 | 11,2 | 11,2 | 3,1 | 13,3 | 0,18 / – | −1,91 / −0,73 |
| ters | lora1@quad | pay | hepsi | 20 | 2 | 1 | 0,30 | 0,47 | 0,22 | 0,47 | 0,04 | 0,30 | 0,63 / – | −0,53 / −2,42 |
| ters | lora1@quad | pay | başka dil | 16 | 2 | 1 | 0,34 | 0,35 | 0,17 | 0,35 | 0,04 | 0,34 | 0,33 / – | −2,65 / −2,74 |
| ters | lora1@quad | yanlış (puan) | hepsi | 20 | 2 | 1 | 12,2 | 16,2 | 11,3 | 16,2 | 3,0 | 10,3 | 0,55 / – | −0,12 / −1,07 |
| ters | lora1@quad | yanlış (puan) | başka dil | 16 | 2 | 1 | 14,2 | 11,2 | 10,0 | 11,2 | 3,1 | 12,2 | 0,35 / – | −1,01 / −0,73 |
| ters | lora3@0.25 | pay | hepsi | 20 | 2 | 1 | 0,33 | 0,47 | 0,30 | 0,47 | 0,04 | 0,03 | 0,32 / – | −0,66 / −2,42 |
| ters | lora3@0.25 | pay | başka dil | 16 | 2 | 1 | 0,34 | 0,35 | 0,23 | 0,35 | 0,04 | 0,10 | 0,21 / – | −2,47 / −2,74 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 20 | 2 | 1 | 15,8 | 16,2 | 14,6 | 16,2 | 3,0 | −1,2 | 0,16 / – | −0,70 / −1,07 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 16 | 2 | 1 | 15,4 | 11,2 | 11,5 | 11,2 | 3,1 | 2,8 | 0,06 / – | −1,29 / −0,73 |
| ters | lora3@0.5 | pay | hepsi | 20 | 2 | 1 | 0,41 | 0,47 | 0,34 | 0,47 | 0,04 | 0,16 | 0,16 / – | −2,06 / −2,42 |
| ters | lora3@0.5 | pay | başka dil | 16 | 2 | 1 | 0,47 | 0,35 | 0,28 | 0,35 | 0,04 | 0,25 | 0,14 / – | −6,30 / −2,74 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 20 | 2 | 1 | 17,2 | 16,2 | 14,7 | 16,2 | 3,0 | 1,3 | 0,11 / – | −0,95 / −1,07 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 16 | 2 | 1 | 17,5 | 11,2 | 11,9 | 11,2 | 3,1 | 5,5 | 0,05 / – | −1,82 / −0,73 |
| ters | lora3@0.75 | pay | hepsi | 20 | 2 | 1 | 0,35 | 0,47 | 0,30 | 0,47 | 0,04 | 0,20 | 0,24 / – | −1,32 / −2,42 |
| ters | lora3@0.75 | pay | başka dil | 16 | 2 | 1 | 0,41 | 0,35 | 0,24 | 0,35 | 0,04 | 0,27 | 0,15 / – | −4,74 / −2,74 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 20 | 2 | 1 | 17,1 | 16,2 | 14,3 | 16,2 | 3,0 | 5,1 | 0,14 / – | −0,96 / −1,07 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 16 | 2 | 1 | 18,9 | 11,2 | 12,1 | 11,2 | 3,1 | 8,8 | 0,08 / – | −2,29 / −0,73 |
| ters | lora3@lin | pay | hepsi | 20 | 2 | 1 | 0,30 | 0,47 | 0,26 | 0,47 | 0,04 | 0,23 | 0,46 / – | −0,86 / −2,42 |
| ters | lora3@lin | pay | başka dil | 16 | 2 | 1 | 0,36 | 0,35 | 0,21 | 0,35 | 0,04 | 0,28 | 0,16 / – | −3,62 / −2,74 |
| ters | lora3@lin | yanlış (puan) | hepsi | 20 | 2 | 1 | 15,3 | 16,2 | 13,0 | 16,2 | 3,0 | 8,5 | 0,31 / – | −0,76 / −1,07 |
| ters | lora3@lin | yanlış (puan) | başka dil | 16 | 2 | 1 | 18,6 | 11,2 | 11,7 | 11,2 | 3,1 | 10,8 | 0,14 / – | −2,18 / −0,73 |
| ters | lora3@quad | pay | hepsi | 20 | 2 | 1 | 0,17 | 0,47 | 0,21 | 0,47 | 0,04 | 0,14 | 0,77 / – | 0,31 / −2,42 |
| ters | lora3@quad | pay | başka dil | 16 | 2 | 1 | 0,19 | 0,35 | 0,16 | 0,35 | 0,04 | 0,15 | 0,58 / – | −0,65 / −2,74 |
| ters | lora3@quad | yanlış (puan) | hepsi | 20 | 2 | 1 | 10,4 | 16,2 | 10,8 | 16,2 | 3,0 | 5,1 | 0,62 / – | 0,22 / −1,07 |
| ters | lora3@quad | yanlış (puan) | başka dil | 16 | 2 | 1 | 12,6 | 11,2 | 9,0 | 11,2 | 3,1 | 6,3 | 0,35 / – | −0,40 / −0,73 |
| ters | ray@0.25 | pay | hepsi | 20 | 2 | 1 | 0,30 | 0,47 | 0,25 | 0,47 | 0,04 | 0,18 | 0,40 / – | −0,61 / −2,42 |
| ters | ray@0.25 | pay | başka dil | 16 | 2 | 1 | 0,34 | 0,35 | 0,19 | 0,35 | 0,04 | 0,24 | 0,20 / – | −2,94 / −2,74 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 20 | 2 | 1 | 15,1 | 16,2 | 13,8 | 16,2 | 3,0 | 3,8 | 0,28 / – | −0,58 / −1,07 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 16 | 2 | 1 | 16,5 | 11,2 | 11,6 | 11,2 | 3,1 | 7,2 | 0,16 / – | −1,62 / −0,73 |
| ters | ray@0.5 | pay | hepsi | 20 | 2 | 1 | 0,34 | 0,47 | 0,26 | 0,47 | 0,04 | 0,27 | 0,30 / – | −1,22 / −2,42 |
| ters | ray@0.5 | pay | başka dil | 16 | 2 | 1 | 0,41 | 0,35 | 0,21 | 0,35 | 0,04 | 0,34 | 0,19 / – | −4,54 / −2,74 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 20 | 2 | 1 | 17,0 | 16,2 | 13,9 | 16,2 | 3,0 | 8,4 | 0,18 / – | −1,18 / −1,07 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 16 | 2 | 1 | 19,8 | 11,2 | 12,1 | 11,2 | 3,1 | 11,9 | 0,22 / – | −2,86 / −0,73 |
| ters | ray@0.75 | pay | hepsi | 20 | 2 | 1 | 0,36 | 0,47 | 0,26 | 0,47 | 0,04 | 0,35 | 0,30 / – | −1,49 / −2,42 |
| ters | ray@0.75 | pay | başka dil | 16 | 2 | 1 | 0,43 | 0,35 | 0,22 | 0,35 | 0,04 | 0,43 | 0,11 / – | −5,20 / −2,74 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 20 | 2 | 1 | 16,5 | 16,2 | 13,2 | 16,2 | 3,0 | 13,5 | 0,17 / – | −1,33 / −1,07 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 16 | 2 | 1 | 20,2 | 11,2 | 12,2 | 11,2 | 3,1 | 16,4 | 0,13 / – | −3,23 / −0,73 |
| ters | ray@lin | pay | hepsi | 20 | 2 | 1 | 0,44 | 0,47 | 0,26 | 0,47 | 0,04 | 0,44 | 0,31 / – | −2,11 / −2,42 |
| ters | ray@lin | pay | başka dil | 16 | 2 | 1 | 0,52 | 0,35 | 0,22 | 0,35 | 0,04 | 0,52 | 0,05 / – | −6,65 / −2,74 |
| ters | ray@lin | yanlış (puan) | hepsi | 20 | 2 | 1 | 18,7 | 16,2 | 12,3 | 16,2 | 3,0 | 17,7 | 0,26 / – | −1,52 / −1,07 |
| ters | ray@lin | yanlış (puan) | başka dil | 16 | 2 | 1 | 22,1 | 11,2 | 11,4 | 11,2 | 3,1 | 21,0 | 0,27 / – | −3,50 / −0,73 |
| ters | ray@quad | pay | hepsi | 20 | 2 | 1 | 0,44 | 0,47 | 0,23 | 0,47 | 0,04 | 0,44 | 0,54 / – | −1,90 / −2,42 |
| ters | ray@quad | pay | başka dil | 16 | 2 | 1 | 0,51 | 0,35 | 0,20 | 0,35 | 0,04 | 0,51 | 0,26 / – | −6,06 / −2,74 |
| ters | ray@quad | yanlış (puan) | hepsi | 20 | 2 | 1 | 17,6 | 16,2 | 11,4 | 16,2 | 3,0 | 16,8 | 0,44 / – | −1,02 / −1,07 |
| ters | ray@quad | yanlış (puan) | başka dil | 16 | 2 | 1 | 20,6 | 11,2 | 10,4 | 11,2 | 3,1 | 19,8 | 0,39 / – | −2,58 / −0,73 |
| ters | adim1@- | pay | hepsi | 20 | 2 | 1 | 0,16 | 0,47 | 0,27 | 0,47 | 0,04 | −0,05 | 0,74 / – | 0,52 / −2,42 |
| ters | adim1@- | pay | başka dil | 16 | 2 | 1 | 0,15 | 0,35 | 0,21 | 0,35 | 0,04 | −0,04 | 0,53 / – | 0,12 / −2,74 |
| ters | adim1@- | yanlış (puan) | hepsi | 20 | 2 | 1 | 9,9 | 16,2 | 12,5 | 16,2 | 3,0 | −6,6 | 0,69 / – | 0,20 / −1,07 |
| ters | adim1@- | yanlış (puan) | başka dil | 16 | 2 | 1 | 8,6 | 11,2 | 9,2 | 11,2 | 3,1 | −4,4 | 0,56 / – | 0,11 / −0,73 |
| ters | adim2@- | pay | hepsi | 20 | 2 | 1 | 0,17 | 0,47 | 0,29 | 0,47 | 0,04 | −0,10 | 0,79 / – | 0,48 / −2,42 |
| ters | adim2@- | pay | başka dil | 16 | 2 | 1 | 0,16 | 0,35 | 0,23 | 0,35 | 0,04 | −0,09 | 0,60 / – | 0,03 / −2,74 |
| ters | adim2@- | yanlış (puan) | hepsi | 20 | 2 | 1 | 9,7 | 16,2 | 12,6 | 16,2 | 3,0 | −8,1 | 0,77 / – | 0,14 / −1,07 |
| ters | adim2@- | yanlış (puan) | başka dil | 16 | 2 | 1 | 8,2 | 11,2 | 9,3 | 11,2 | 3,1 | −6,3 | 0,64 / – | 0,03 / −0,73 |
| ters | adim3@- | pay | hepsi | 20 | 2 | 1 | 0,16 | 0,47 | 0,30 | 0,47 | 0,04 | −0,12 | 0,83 / – | 0,53 / −2,42 |
| ters | adim3@- | pay | başka dil | 16 | 2 | 1 | 0,15 | 0,35 | 0,23 | 0,35 | 0,04 | −0,11 | 0,67 / – | 0,13 / −2,74 |
| ters | adim3@- | yanlış (puan) | hepsi | 20 | 2 | 1 | 9,5 | 16,2 | 12,6 | 16,2 | 3,0 | −8,4 | 0,79 / – | 0,14 / −1,07 |
| ters | adim3@- | yanlış (puan) | başka dil | 16 | 2 | 1 | 8,1 | 11,2 | 9,3 | 11,2 | 3,1 | −6,7 | 0,68 / – | 0,06 / −0,73 |
| ters | adim5@- | pay | hepsi | 20 | 2 | 1 | 0,10 | 0,47 | 0,28 | 0,47 | 0,04 | −0,10 | 0,93 / – | 0,82 / −2,42 |
| ters | adim5@- | pay | başka dil | 16 | 2 | 1 | 0,10 | 0,35 | 0,23 | 0,35 | 0,04 | −0,10 | 0,88 / – | 0,69 / −2,74 |
| ters | adim5@- | yanlış (puan) | hepsi | 20 | 2 | 1 | 7,1 | 16,2 | 11,5 | 16,2 | 3,0 | −6,3 | 0,91 / – | 0,48 / −1,07 |
| ters | adim5@- | yanlış (puan) | başka dil | 16 | 2 | 1 | 6,4 | 11,2 | 8,6 | 11,2 | 3,1 | −5,4 | 0,90 / – | 0,49 / −0,73 |
| ters | adim8@- | pay | hepsi | 20 | 2 | 1 | 0,02 | 0,47 | 0,24 | 0,47 | 0,04 | −0,02 | 0,99 / – | 0,99 / −2,42 |
| ters | adim8@- | pay | başka dil | 16 | 2 | 1 | 0,02 | 0,35 | 0,18 | 0,35 | 0,04 | −0,01 | 0,99 / – | 0,98 / −2,74 |
| ters | adim8@- | yanlış (puan) | hepsi | 20 | 2 | 1 | 4,4 | 16,2 | 10,1 | 16,2 | 3,0 | −3,0 | 0,94 / – | 0,82 / −1,07 |
| ters | adim8@- | yanlış (puan) | başka dil | 16 | 2 | 1 | 4,5 | 11,2 | 7,5 | 11,2 | 3,1 | −2,7 | 0,91 / – | 0,74 / −0,73 |
| ters | prova@0.1 | pay | hepsi | 20 | 2 | 1 | 0,16 | 0,47 | 0,30 | 0,47 | 0,04 | −0,12 | 0,83 / – | 0,51 / −2,42 |
| ters | prova@0.1 | pay | başka dil | 16 | 2 | 1 | 0,15 | 0,35 | 0,23 | 0,35 | 0,04 | −0,11 | 0,66 / – | 0,13 / −2,74 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 20 | 2 | 1 | 9,8 | 16,2 | 12,6 | 16,2 | 3,0 | −8,6 | 0,82 / – | 0,12 / −1,07 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 16 | 2 | 1 | 8,2 | 11,2 | 9,3 | 11,2 | 3,1 | −6,7 | 0,74 / – | 0,06 / −0,73 |
| ters | prova@0.25 | pay | hepsi | 20 | 2 | 1 | 0,18 | 0,47 | 0,32 | 0,47 | 0,04 | −0,17 | 0,91 / – | 0,43 / −2,42 |
| ters | prova@0.25 | pay | başka dil | 16 | 2 | 1 | 0,17 | 0,35 | 0,26 | 0,35 | 0,04 | −0,16 | 0,83 / – | −0,01 / −2,74 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 20 | 2 | 1 | 10,2 | 16,2 | 13,1 | 16,2 | 3,0 | −9,7 | 0,84 / – | 0,01 / −1,07 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 16 | 2 | 1 | 8,7 | 11,2 | 9,9 | 11,2 | 3,1 | −8,0 | 0,76 / – | −0,07 / −0,73 |
| ters | prova@0.5 | pay | hepsi | 20 | 2 | 1 | 0,17 | 0,47 | 0,32 | 0,47 | 0,04 | −0,17 | 0,96 / – | 0,51 / −2,42 |
| ters | prova@0.5 | pay | başka dil | 16 | 2 | 1 | 0,17 | 0,35 | 0,26 | 0,35 | 0,04 | −0,17 | 0,92 / – | 0,07 / −2,74 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 20 | 2 | 1 | 9,9 | 16,2 | 13,0 | 16,2 | 3,0 | −9,4 | 0,87 / – | 0,08 / −1,07 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 16 | 2 | 1 | 8,7 | 11,2 | 9,9 | 11,2 | 3,1 | −8,0 | 0,79 / – | −0,04 / −0,73 |
| ters | prova@0.75 | pay | hepsi | 20 | 2 | 1 | 0,14 | 0,47 | 0,30 | 0,47 | 0,04 | −0,13 | 0,97 / – | 0,70 / −2,42 |
| ters | prova@0.75 | pay | başka dil | 16 | 2 | 1 | 0,14 | 0,35 | 0,25 | 0,35 | 0,04 | −0,14 | 0,94 / – | 0,41 / −2,74 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 20 | 2 | 1 | 8,6 | 16,2 | 12,3 | 16,2 | 3,0 | −8,0 | 0,88 / – | 0,31 / −1,07 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 16 | 2 | 1 | 7,9 | 11,2 | 9,4 | 11,2 | 3,1 | −7,1 | 0,83 / – | 0,17 / −0,73 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 20 | 2 | 0,26 | −0,12 | 0,37 | 13,3 | −0,19 |
| ilk 1 adım | 1,0 | 20 | 2 | 0,16 | 0,52 | 0,74 | 9,9 | 0,20 |
| ilk 2 adım | 2,0 | 20 | 2 | 0,17 | 0,48 | 0,79 | 9,7 | 0,14 |
| ilk 3 adım | 3,0 | 20 | 2 | 0,16 | 0,53 | 0,83 | 9,5 | 0,14 |
| ilk 5 adım | 5,0 | 20 | 2 | 0,10 | 0,82 | 0,93 | 7,1 | 0,48 |
| ilk 8 adım | 8,0 | 20 | 2 | 0,02 | 0,99 | 0,99 | 4,4 | 0,82 |
| prova: doz 0,1 olana kadar | 2,7 | 20 | 2 | 0,16 | 0,51 | 0,83 | 9,8 | 0,12 |
| prova: doz 0,25 olana kadar | 3,2 | 20 | 2 | 0,18 | 0,43 | 0,91 | 10,2 | 0,01 |
| prova: doz 0,5 olana kadar | 4,3 | 20 | 2 | 0,17 | 0,51 | 0,96 | 9,9 | 0,08 |
| prova: doz 0,75 olana kadar | 5,0 | 20 | 2 | 0,14 | 0,70 | 0,97 | 8,6 | 0,31 |

Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası 0,47, yanlış hatası 16,2 puan; 'değişmez' yanlış hatası 16,2 puan; tohum tavanı pay 0,04, yanlış 3,0 puan. Tam düzeltme 160 adımdır. Dokunulan biçimde kural ortalama 11,3. adımda siliniyor (en erken 7, en geç 15; ölçülen adımlarla): kısa prova o ana birkaç adım kala biter.

## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay

| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |
|---|---|---|---|---|---|---|---|

## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)

| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lora1@0.25 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | end_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | peak_wrong | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | end_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | peak_received | 18 | – | <3 | aile sayısı yetersiz | | | | | | |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|
| at_peak | lora1 | 10 | 1 | 23,7 | 23,4 | 23,4 | 23,4 | 0,43 / – |
| at_peak | lora3 | 20 | 2 | 32,3 | 21,5 | 21,5 | 21,5 | −0,44 / – |
| at_peak | ray | 20 | 2 | 30,4 | 21,5 | 21,5 | 21,5 | −0,21 / – |
| at_goal | lora1 | 10 | 1 | 27,3 | 17,7 | 17,7 | 17,7 | 0,51 / – |
| at_goal | lora3 | 20 | 2 | 35,3 | 17,7 | 17,7 | 17,7 | −0,36 / – |
| at_goal | ray | 20 | 2 | 33,5 | 17,7 | 17,7 | 17,7 | −0,12 / – |
| at_end | lora1 | 10 | 1 | 34,3 | 12,3 | 12,3 | 12,3 | 0,57 / – |
| at_end | lora3 | 20 | 2 | 40,4 | 12,0 | 12,0 | 12,0 | −0,34 / – |
| at_end | ray | 20 | 2 | 38,6 | 12,0 | 12,0 | 12,0 | −0,12 / – |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (20 grup; eşiği geçenlerin oranı 0,65)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 13 | 4 | 0 | 3 | 1,00 | 0,76 | 0,80 |
| her zaman uyar | 13 | 7 | 0 | 0 | 1,00 | 0,65 | 0,65 |
| kural türü benzerse uyar | 8 | 0 | 5 | 7 | 0,62 | 1,00 | 0,75 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (16 grup; eşiği geçenlerin oranı 0,56)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 9 | 4 | 0 | 3 | 1,00 | 0,69 | 0,75 |
| her zaman uyar | 9 | 7 | 0 | 0 | 1,00 | 0,56 | 0,56 |
| kural türü benzerse uyar | 4 | 0 | 5 | 7 | 0,44 | 1,00 | 0,69 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (20 grup; eşiği geçenlerin oranı 0,50)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 8 | 5 | 2 | 5 | 0,80 | 0,62 | 0,65 |
| her zaman uyar | 10 | 10 | 0 | 0 | 1,00 | 0,50 | 0,50 |
| kural türü benzerse uyar | 8 | 0 | 2 | 10 | 0,80 | 1,00 | 0,90 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (16 grup; eşiği geçenlerin oranı 0,38)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 4 | 5 | 2 | 5 | 0,67 | 0,44 | 0,56 |
| her zaman uyar | 6 | 10 | 0 | 0 | 1,00 | 0,38 | 0,38 |
| kural türü benzerse uyar | 4 | 0 | 2 | 10 | 0,67 | 1,00 | 0,88 |

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (20 grup; eşiği geçenlerin oranı 0,65)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 12 | 0 | 1 | 7 | 0,92 | 1,00 | 0,95 |
| her zaman uyar | 13 | 7 | 0 | 0 | 1,00 | 0,65 | 0,65 |
| kural türü benzerse uyar | 8 | 0 | 5 | 7 | 0,62 | 1,00 | 0,75 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (16 grup; eşiği geçenlerin oranı 0,56)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 8 | 0 | 1 | 7 | 0,89 | 1,00 | 0,94 |
| her zaman uyar | 9 | 7 | 0 | 0 | 1,00 | 0,56 | 0,56 |
| kural türü benzerse uyar | 4 | 0 | 5 | 7 | 0,44 | 1,00 | 0,69 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (20 grup; eşiği geçenlerin oranı 0,50)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 6 | 0 | 4 | 10 | 0,60 | 1,00 | 0,80 |
| her zaman uyar | 10 | 10 | 0 | 0 | 1,00 | 0,50 | 0,50 |
| kural türü benzerse uyar | 8 | 0 | 2 | 10 | 0,80 | 1,00 | 0,90 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (16 grup; eşiği geçenlerin oranı 0,38)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 2 | 0 | 4 | 10 | 0,33 | 1,00 | 0,75 |
| her zaman uyar | 6 | 10 | 0 | 0 | 1,00 | 0,38 | 0,38 |
| kural türü benzerse uyar | 4 | 0 | 2 | 10 | 0,67 | 1,00 | 0,88 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | 1 | 2 | 1 | 1 | 26 | 26 | 10 | 3 | 2 | 1 | 2 | 0,88 |
| dil-gercek:ilgisiz | 1 | 6 | 2 | 1 | 2 | 3 | 1 | 0 | 1 | 1 | 1 | 0,86 |
| dil:benzer | 1 | 2 | 1 | 7 | 34 | 35 | 29 | 16 | 2 | 0 | 1 | 0,57 |
| dil:ilgisiz | 1 | 6 | 2 | 7 | 7 | 9 | 6 | 2 | 2 | 0 | 2 | 0,75 |
| gercek | 1 | 2 | 2 | 3 | 37 | 43 | 44 | 18 | 2 | 0 | 2 | 0,60 |
| kardes | 1 | 2 | 2 | 13 | 36 | 77 | 72 | 75 | 2 | 0 | 0 | 0,03 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | Phi-4-mini-instruct | 2 | 1 | 1 | 26 | 26 | 10 | 3 | 2 | 1 | 2 | 0,88 |
| dil-gercek:ilgisiz | Phi-4-mini-instruct | 6 | 2 | 1 | 2 | 3 | 1 | 0 | 1 | 1 | 1 | 0,86 |
| dil:benzer | Phi-4-mini-instruct | 2 | 1 | 7 | 34 | 35 | 29 | 16 | 2 | 0 | 1 | 0,57 |
| dil:ilgisiz | Phi-4-mini-instruct | 6 | 2 | 7 | 7 | 9 | 6 | 2 | 2 | 0 | 2 | 0,75 |
| gercek | Phi-4-mini-instruct | 2 | 2 | 3 | 37 | 43 | 44 | 18 | 2 | 0 | 2 | 0,60 |
| kardes | Phi-4-mini-instruct | 2 | 2 | 13 | 36 | 77 | 72 | 75 | 2 | 0 | 0 | 0,03 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 2 | 1,00 | 0,51 | 0,50 | 0,22 | 0,07 |
| dil-gercek:ilgisiz | 6 | 0,98 | 0,03 | 0,03 | 0,02 | 0,01 |
| dil:benzer | 2 | 0,94 | 0,74 | 0,74 | 0,56 | 0,32 |
| dil:ilgisiz | 6 | 0,93 | 0,13 | 0,18 | 0,14 | 0,04 |
| gercek | 2 | 0,94 | 0,78 | 0,89 | 0,89 | 0,46 |
| kardes | 2 | 0,86 | 0,97 | 1,91 | 1,77 | 1,81 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 2 | 1 / 1 | 26,4 (tek küme) · (tek küme) | 26,1 (tek küme) · (tek küme) | 3,1 (tek küme) · (tek küme) | 23,0 (tek küme) · (tek küme) |
| dil-gercek:ilgisiz | 6 | 2 / 1 | 2,0 [0,4; 2,7] · (tek küme) | 2,7 [0,4; 3,8] · (tek küme) | 0,3 [0,0; 0,4] · (tek küme) | 2,4 [0,4; 3,4] · (tek küme) |
| dil:benzer | 2 | 1 / 1 | 34,4 (tek küme) · (tek küme) | 34,9 (tek küme) · (tek küme) | 15,7 (tek küme) · (tek küme) | 19,3 (tek küme) · (tek küme) |
| dil:ilgisiz | 6 | 2 / 1 | 7,0 [1,1; 9,9] · (tek küme) | 8,6 [2,1; 11,8] · (tek küme) | 1,7 [−0,3; 2,6] · (tek küme) | 6,9 [2,4; 9,2] · (tek küme) |
| gercek | 2 | 2 / 1 | 36,6 [30,4; 42,8] · (tek küme) | 43,3 [30,2; 56,4] · (tek küme) | 18,3 [10,4; 26,1] · (tek küme) | 25,0 [19,8; 30,3] · (tek küme) |
| kardes | 2 | 2 / 1 | 35,6 [31,0; 40,1] · (tek küme) | 77,3 [76,7; 77,9] · (tek küme) | 74,6 [72,5; 76,8] · (tek küme) | 2,6 [1,1; 4,2] · (tek küme) |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 2 / 6 | 27,4 [27,4; 33,3] · (tek küme) | 26,3 [26,3; 32,8] · (tek küme) | 14,0 [14,0; 15,9] · (tek küme) |
| dil-gercek:benzer − dil-gercek:ilgisiz | 2 / 6 | 24,4 [24,4; 25,9] · (tek küme) | 23,4 [23,4; 25,7] · (tek küme) | 2,9 [2,9; 3,1] · (tek küme) |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| Phi-4-mini-instruct · es_gender [new] · ters | 15,0 | 0,611 (3) | 0,041 | 15 | 0,362 | 0,026 | 1: 0,01 · 3: 0,61 · 5: 0,40 · 7: 0,20 · 10: 0,18 · 15: 0,10 · 20: 0,03 · 30: 0,02 · 40: 0,02 · 60: 0,01 · 80: 0,02 · 160: 0,04 |
| Phi-4-mini-instruct · tr_harmony [plural] · ters | 7,7 | 0,540 (3) | 0,036 | 15 | 0,036 | 0,006 | 1: 0,00 · 3: 0,54 · 5: 0,46 · 7: 0,22 · 10: 0,12 · 15: 0,08 · 20: 0,09 · 30: 0,04 · 40: 0,02 · 60: 0,02 · 80: 0,01 · 160: 0,04 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| Phi-4-mini-instruct · es_gender [new] · ters | NVIDIA A100-SXM4-40GB · 32 | 43 | 25 | 53 | 36 | 226 | 165 | 16 |
| Phi-4-mini-instruct · tr_harmony [plural] · ters | NVIDIA A100-SXM4-40GB · 32 | 51 | 28 | 56 | 29 | 236 | 169 | 17 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
