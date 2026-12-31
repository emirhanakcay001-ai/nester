# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 24 | 3 | 3 | 1,6 | 1,0 | 0,9 | 0,2 | 0,76 / 0,30 |
| ters | lora1 | 0,50 | 24 | 3 | 3 | 6,0 | 2,7 | 2,0 | 0,5 | 0,76 / 0,41 |
| ters | lora1 | 0,75 | 24 | 3 | 3 | 11,0 | 6,0 | 4,2 | 0,8 | 0,59 / 0,40 |
| ters | lora3 | 0,25 | 24 | 3 | 3 | 0,2 | 1,0 | 0,9 | 0,2 | 0,98 / 0,30 |
| ters | lora3 | 0,50 | 24 | 3 | 3 | 1,1 | 2,7 | 2,0 | 0,5 | 0,96 / 0,41 |
| ters | lora3 | 0,75 | 24 | 3 | 3 | 3,4 | 6,0 | 4,2 | 0,8 | 0,95 / 0,40 |
| ters | lora3 | 1,00 | 16 | 2 | 2 | 14,9 | 8,2 | 6,7 | 0,9 | 0,43 / 0,40 |
| ters | ray | 0,25 | 24 | 3 | 3 | 0,6 | 1,0 | 0,9 | 0,2 | 0,52 / 0,30 |
| ters | ray | 0,50 | 24 | 3 | 3 | 1,7 | 2,7 | 2,0 | 0,5 | 0,62 / 0,41 |
| ters | ray | 0,75 | 24 | 3 | 3 | 4,9 | 6,0 | 4,2 | 0,8 | 0,51 / 0,40 |
| ters | ray | 1,00 | 24 | 3 | 3 | 13,6 | 12,4 | 10,8 | 1,1 | 0,40 / 0,45 |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | 120 | 2,15 | 2,59 | kardes 41 → 54 → 51 → 54; dil:hu_harmony 32 → 44 → 41 → 44; gercek:hu_harmony 41 → 44 → 32 → 32; dil:en_number 1 → 2 → 2 → 2; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 5 → 5 → 5 → 5; gercek:es_gender 6 → 6 → 3 → 3; gercek 40 → 45 → 47 → 45 |
| mGPT | tr_harmony [plural] | 140 | 2,57 | 2,67 | kardes 28 → 59 → 61 → 60; dil:hu_harmony 5 → 8 → 5 → 5; gercek:hu_harmony 1 → 2 → 1 → 0; dil:fi_harmony 4 → 5 → 4 → 4; gercek:fi_harmony 1 → 1 → 2 → 1; dil:en_number 2 → 3 → 1 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 3 → 3 → 1 → 1; gercek:es_gender 4 → 4 → 0 → 0; gercek 15 → 20 → 19 → 16 |
| turkish-gpt2 | tr_harmony [plural] | 107 | 2,68 | 3,28 | kardes 38 → 80 → 76 → 80; dil:hu_harmony 10 → 27 → 26 → 27; gercek:hu_harmony 9 → 20 → 22 → 21; dil:en_number 4 → 11 → 7 → 5; gercek:en_number −3 → 0 → −2 → −3; gercek 3 → 30 → 23 → 20 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 23 | 3 | 3 | 0,13 | 0,19 | 0,11 | 0,46 | 0,01 | −0,07 | 0,67 / 0,69 | 0,70 / 0,20 |
| ters | lora1@0.25 | pay | başka dil | 17 | 3 | 3 | 0,13 | 0,20 | 0,12 | 0,32 | 0,02 | −0,07 | 0,34 / 0,61 | 0,51 / −0,68 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,7 | 12,6 | 7,7 | 12,5 | 1,0 | 0,1 | 0,72 / 0,27 | 0,83 / −0,48 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,5 | 12,0 | 7,5 | 7,2 | 1,0 | 0,8 | 0,50 / 0,11 | 0,69 / −1,79 |
| ters | lora1@0.5 | pay | hepsi | 23 | 3 | 3 | 0,11 | 0,19 | 0,10 | 0,46 | 0,01 | −0,03 | 0,67 / 0,69 | 0,76 / 0,20 |
| ters | lora1@0.5 | pay | başka dil | 17 | 3 | 3 | 0,12 | 0,20 | 0,12 | 0,32 | 0,02 | −0,02 | 0,28 / 0,61 | 0,50 / −0,68 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,6 | 12,6 | 7,7 | 12,5 | 1,0 | 1,2 | 0,71 / 0,27 | 0,84 / −0,48 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,6 | 12,0 | 7,3 | 7,2 | 1,0 | 1,8 | 0,43 / 0,11 | 0,69 / −1,79 |
| ters | lora1@0.75 | pay | hepsi | 23 | 3 | 3 | 0,12 | 0,19 | 0,12 | 0,46 | 0,01 | 0,03 | 0,69 / 0,69 | 0,75 / 0,20 |
| ters | lora1@0.75 | pay | başka dil | 17 | 3 | 3 | 0,16 | 0,20 | 0,13 | 0,32 | 0,02 | 0,04 | 0,26 / 0,61 | 0,43 / −0,68 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 23 | 3 | 3 | 5,3 | 12,6 | 8,1 | 12,5 | 1,0 | 2,7 | 0,73 / 0,27 | 0,79 / −0,48 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 17 | 3 | 3 | 5,1 | 12,0 | 7,5 | 7,2 | 1,0 | 3,2 | 0,48 / 0,11 | 0,62 / −1,79 |
| ters | lora1@lin | pay | hepsi | 23 | 3 | 3 | 0,17 | 0,19 | 0,14 | 0,46 | 0,01 | 0,09 | 0,65 / 0,69 | 0,63 / 0,20 |
| ters | lora1@lin | pay | başka dil | 17 | 3 | 3 | 0,21 | 0,20 | 0,16 | 0,32 | 0,02 | 0,11 | 0,16 / 0,61 | 0,18 / −0,68 |
| ters | lora1@lin | yanlış (puan) | hepsi | 23 | 3 | 3 | 6,6 | 12,6 | 8,9 | 12,5 | 1,0 | 4,5 | 0,70 / 0,27 | 0,68 / −0,48 |
| ters | lora1@lin | yanlış (puan) | başka dil | 17 | 3 | 3 | 5,6 | 12,0 | 8,0 | 7,2 | 1,0 | 4,6 | 0,42 / 0,11 | 0,52 / −1,79 |
| ters | lora1@quad | pay | hepsi | 23 | 3 | 3 | 0,18 | 0,19 | 0,15 | 0,46 | 0,01 | 0,11 | 0,66 / 0,69 | 0,55 / 0,20 |
| ters | lora1@quad | pay | başka dil | 17 | 3 | 3 | 0,23 | 0,20 | 0,18 | 0,32 | 0,02 | 0,13 | 0,19 / 0,61 | 0,01 / −0,68 |
| ters | lora1@quad | yanlış (puan) | hepsi | 23 | 3 | 3 | 6,9 | 12,6 | 9,2 | 12,5 | 1,0 | 4,5 | 0,69 / 0,27 | 0,65 / −0,48 |
| ters | lora1@quad | yanlış (puan) | başka dil | 17 | 3 | 3 | 6,3 | 12,0 | 8,6 | 7,2 | 1,0 | 4,8 | 0,41 / 0,11 | 0,39 / −1,79 |
| ters | lora3@0.25 | pay | hepsi | 23 | 3 | 3 | 0,09 | 0,19 | 0,10 | 0,46 | 0,01 | −0,06 | 0,93 / 0,69 | 0,89 / 0,20 |
| ters | lora3@0.25 | pay | başka dil | 17 | 3 | 3 | 0,07 | 0,20 | 0,10 | 0,32 | 0,02 | −0,06 | 0,85 / 0,61 | 0,87 / −0,68 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 23 | 3 | 3 | 2,9 | 12,6 | 7,4 | 12,5 | 1,0 | −0,7 | 0,88 / 0,27 | 0,90 / −0,48 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 17 | 3 | 3 | 2,1 | 12,0 | 6,7 | 7,2 | 1,0 | −0,7 | 0,82 / 0,11 | 0,88 / −1,79 |
| ters | lora3@0.5 | pay | hepsi | 23 | 3 | 3 | 0,06 | 0,19 | 0,09 | 0,46 | 0,01 | −0,01 | 0,94 / 0,69 | 0,94 / 0,20 |
| ters | lora3@0.5 | pay | başka dil | 17 | 3 | 3 | 0,05 | 0,20 | 0,10 | 0,32 | 0,02 | −0,00 | 0,88 / 0,61 | 0,94 / −0,68 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 23 | 3 | 3 | 3,4 | 12,6 | 7,2 | 12,5 | 1,0 | 1,0 | 0,90 / 0,27 | 0,89 / −0,48 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 17 | 3 | 3 | 2,4 | 12,0 | 6,5 | 7,2 | 1,0 | 1,1 | 0,86 / 0,11 | 0,88 / −1,79 |
| ters | lora3@0.75 | pay | hepsi | 23 | 3 | 3 | 0,09 | 0,19 | 0,11 | 0,46 | 0,01 | 0,07 | 0,94 / 0,69 | 0,90 / 0,20 |
| ters | lora3@0.75 | pay | başka dil | 17 | 3 | 3 | 0,10 | 0,20 | 0,12 | 0,32 | 0,02 | 0,09 | 0,92 / 0,61 | 0,81 / −0,68 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,8 | 12,6 | 7,6 | 12,5 | 1,0 | 3,2 | 0,91 / 0,27 | 0,81 / −0,48 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 17 | 3 | 3 | 3,9 | 12,0 | 6,7 | 7,2 | 1,0 | 3,4 | 0,89 / 0,11 | 0,74 / −1,79 |
| ters | lora3@lin | pay | hepsi | 23 | 3 | 3 | 0,15 | 0,19 | 0,13 | 0,46 | 0,01 | 0,14 | 0,90 / 0,69 | 0,72 / 0,20 |
| ters | lora3@lin | pay | başka dil | 17 | 3 | 3 | 0,18 | 0,20 | 0,15 | 0,32 | 0,02 | 0,18 | 0,86 / 0,61 | 0,39 / −0,68 |
| ters | lora3@lin | yanlış (puan) | hepsi | 23 | 3 | 3 | 6,9 | 12,6 | 8,5 | 12,5 | 1,0 | 5,5 | 0,84 / 0,27 | 0,63 / −0,48 |
| ters | lora3@lin | yanlış (puan) | başka dil | 17 | 3 | 3 | 6,0 | 12,0 | 7,6 | 7,2 | 1,0 | 5,9 | 0,77 / 0,11 | 0,47 / −1,79 |
| ters | lora3@quad | pay | hepsi | 23 | 3 | 3 | 0,17 | 0,19 | 0,15 | 0,46 | 0,01 | 0,16 | 0,89 / 0,69 | 0,62 / 0,20 |
| ters | lora3@quad | pay | başka dil | 17 | 3 | 3 | 0,21 | 0,20 | 0,18 | 0,32 | 0,02 | 0,21 | 0,84 / 0,61 | 0,16 / −0,68 |
| ters | lora3@quad | yanlış (puan) | hepsi | 23 | 3 | 3 | 7,8 | 12,6 | 9,0 | 12,5 | 1,0 | 6,4 | 0,80 / 0,27 | 0,55 / −0,48 |
| ters | lora3@quad | yanlış (puan) | başka dil | 17 | 3 | 3 | 7,3 | 12,0 | 8,3 | 7,2 | 1,0 | 7,2 | 0,69 / 0,11 | 0,25 / −1,79 |
| ters | ray@0.25 | pay | hepsi | 23 | 3 | 3 | 0,15 | 0,19 | 0,14 | 0,46 | 0,01 | −0,03 | 0,67 / 0,69 | 0,63 / 0,20 |
| ters | ray@0.25 | pay | başka dil | 17 | 3 | 3 | 0,15 | 0,20 | 0,15 | 0,32 | 0,02 | −0,01 | 0,41 / 0,61 | 0,39 / −0,68 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,8 | 12,6 | 7,9 | 12,5 | 1,0 | −1,0 | 0,82 / 0,27 | 0,80 / −0,48 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 17 | 3 | 3 | 3,9 | 12,0 | 7,3 | 7,2 | 1,0 | −0,2 | 0,74 / 0,11 | 0,71 / −1,79 |
| ters | ray@0.5 | pay | hepsi | 23 | 3 | 3 | 0,14 | 0,19 | 0,14 | 0,46 | 0,01 | −0,01 | 0,68 / 0,69 | 0,65 / 0,20 |
| ters | ray@0.5 | pay | başka dil | 17 | 3 | 3 | 0,15 | 0,20 | 0,15 | 0,32 | 0,02 | 0,02 | 0,44 / 0,61 | 0,37 / −0,68 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,4 | 12,6 | 7,6 | 12,5 | 1,0 | −0,1 | 0,82 / 0,27 | 0,83 / −0,48 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 17 | 3 | 3 | 3,5 | 12,0 | 7,0 | 7,2 | 1,0 | 0,6 | 0,72 / 0,11 | 0,77 / −1,79 |
| ters | ray@0.75 | pay | hepsi | 23 | 3 | 3 | 0,13 | 0,19 | 0,14 | 0,46 | 0,01 | 0,03 | 0,69 / 0,69 | 0,63 / 0,20 |
| ters | ray@0.75 | pay | başka dil | 17 | 3 | 3 | 0,14 | 0,20 | 0,15 | 0,32 | 0,02 | 0,07 | 0,42 / 0,61 | 0,26 / −0,68 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,9 | 12,6 | 7,3 | 12,5 | 1,0 | 1,8 | 0,83 / 0,27 | 0,81 / −0,48 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,1 | 12,0 | 6,8 | 7,2 | 1,0 | 2,7 | 0,76 / 0,11 | 0,73 / −1,79 |
| ters | ray@lin | pay | hepsi | 23 | 3 | 3 | 0,14 | 0,19 | 0,14 | 0,46 | 0,01 | 0,08 | 0,70 / 0,69 | 0,55 / 0,20 |
| ters | ray@lin | pay | başka dil | 17 | 3 | 3 | 0,17 | 0,20 | 0,16 | 0,32 | 0,02 | 0,12 | 0,44 / 0,61 | 0,02 / −0,68 |
| ters | ray@lin | yanlış (puan) | hepsi | 23 | 3 | 3 | 5,8 | 12,6 | 7,2 | 12,5 | 1,0 | 3,5 | 0,80 / 0,27 | 0,72 / −0,48 |
| ters | ray@lin | yanlış (puan) | başka dil | 17 | 3 | 3 | 5,1 | 12,0 | 6,9 | 7,2 | 1,0 | 4,4 | 0,65 / 0,11 | 0,53 / −1,79 |
| ters | ray@quad | pay | hepsi | 23 | 3 | 3 | 0,16 | 0,19 | 0,14 | 0,46 | 0,01 | 0,11 | 0,69 / 0,69 | 0,49 / 0,20 |
| ters | ray@quad | pay | başka dil | 17 | 3 | 3 | 0,18 | 0,20 | 0,16 | 0,32 | 0,02 | 0,14 | 0,43 / 0,61 | −0,14 / −0,68 |
| ters | ray@quad | yanlış (puan) | hepsi | 23 | 3 | 3 | 6,1 | 12,6 | 7,4 | 12,5 | 1,0 | 4,2 | 0,79 / 0,27 | 0,68 / −0,48 |
| ters | ray@quad | yanlış (puan) | başka dil | 17 | 3 | 3 | 5,7 | 12,0 | 7,1 | 7,2 | 1,0 | 5,1 | 0,63 / 0,11 | 0,41 / −1,79 |
| ters | adim1@- | pay | hepsi | 8 | 1 | 1 | 0,07 | 0,55 | 0,29 | 0,55 | 0,02 | −0,04 | 1,00 / – | 0,96 / −1,88 |
| ters | adim1@- | pay | başka dil | 6 | 1 | 1 | 0,07 | 0,41 | 0,24 | 0,41 | 0,02 | −0,07 | 1,00 / – | 0,97 / −1,24 |
| ters | adim1@- | yanlış (puan) | hepsi | 8 | 1 | 1 | 4,2 | 20,7 | 12,3 | 20,7 | 1,5 | −3,9 | 0,88 / – | 0,85 / −1,31 |
| ters | adim1@- | yanlış (puan) | başka dil | 6 | 1 | 1 | 4,0 | 14,1 | 9,0 | 14,1 | 1,7 | −4,0 | 0,94 / – | 0,79 / −0,76 |
| ters | adim2@- | pay | hepsi | 23 | 3 | 3 | 0,11 | 0,19 | 0,10 | 0,46 | 0,01 | −0,08 | 0,87 / 0,69 | 0,82 / 0,20 |
| ters | adim2@- | pay | başka dil | 17 | 3 | 3 | 0,10 | 0,20 | 0,11 | 0,32 | 0,02 | −0,09 | 0,76 / 0,61 | 0,76 / −0,68 |
| ters | adim2@- | yanlış (puan) | hepsi | 23 | 3 | 3 | 3,7 | 12,6 | 7,5 | 12,5 | 1,0 | −1,5 | 0,85 / 0,27 | 0,86 / −0,48 |
| ters | adim2@- | yanlış (puan) | başka dil | 17 | 3 | 3 | 3,0 | 12,0 | 7,0 | 7,2 | 1,0 | −1,3 | 0,76 / 0,11 | 0,79 / −1,79 |
| ters | adim3@- | pay | hepsi | 23 | 3 | 3 | 0,11 | 0,19 | 0,10 | 0,46 | 0,01 | −0,08 | 0,92 / 0,69 | 0,84 / 0,20 |
| ters | adim3@- | pay | başka dil | 17 | 3 | 3 | 0,09 | 0,20 | 0,11 | 0,32 | 0,02 | −0,09 | 0,82 / 0,61 | 0,78 / −0,68 |
| ters | adim3@- | yanlış (puan) | hepsi | 23 | 3 | 3 | 3,7 | 12,6 | 7,6 | 12,5 | 1,0 | −1,7 | 0,88 / 0,27 | 0,86 / −0,48 |
| ters | adim3@- | yanlış (puan) | başka dil | 17 | 3 | 3 | 2,8 | 12,0 | 7,0 | 7,2 | 1,0 | −1,6 | 0,80 / 0,11 | 0,81 / −1,79 |
| ters | adim5@- | pay | hepsi | 23 | 3 | 3 | 0,11 | 0,19 | 0,10 | 0,46 | 0,01 | −0,08 | 0,95 / 0,69 | 0,84 / 0,20 |
| ters | adim5@- | pay | başka dil | 17 | 3 | 3 | 0,09 | 0,20 | 0,11 | 0,32 | 0,02 | −0,09 | 0,90 / 0,61 | 0,77 / −0,68 |
| ters | adim5@- | yanlış (puan) | hepsi | 23 | 3 | 3 | 3,9 | 12,6 | 7,8 | 12,5 | 1,0 | −1,9 | 0,88 / 0,27 | 0,83 / −0,48 |
| ters | adim5@- | yanlış (puan) | başka dil | 17 | 3 | 3 | 3,1 | 12,0 | 7,2 | 7,2 | 1,0 | −2,0 | 0,79 / 0,11 | 0,73 / −1,79 |
| ters | adim8@- | pay | hepsi | 23 | 3 | 3 | 0,10 | 0,19 | 0,10 | 0,46 | 0,01 | −0,07 | 0,93 / 0,69 | 0,86 / 0,20 |
| ters | adim8@- | pay | başka dil | 17 | 3 | 3 | 0,09 | 0,20 | 0,11 | 0,32 | 0,02 | −0,09 | 0,85 / 0,61 | 0,79 / −0,68 |
| ters | adim8@- | yanlış (puan) | hepsi | 23 | 3 | 3 | 3,7 | 12,6 | 7,8 | 12,5 | 1,0 | −1,8 | 0,90 / 0,27 | 0,83 / −0,48 |
| ters | adim8@- | yanlış (puan) | başka dil | 17 | 3 | 3 | 3,1 | 12,0 | 7,2 | 7,2 | 1,0 | −2,0 | 0,84 / 0,11 | 0,72 / −1,79 |
| ters | prova@0.1 | pay | hepsi | 23 | 3 | 3 | 0,11 | 0,19 | 0,10 | 0,46 | 0,01 | −0,08 | 0,94 / 0,69 | 0,85 / 0,20 |
| ters | prova@0.1 | pay | başka dil | 17 | 3 | 3 | 0,09 | 0,20 | 0,11 | 0,32 | 0,02 | −0,09 | 0,88 / 0,61 | 0,78 / −0,68 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 23 | 3 | 3 | 3,8 | 12,6 | 7,8 | 12,5 | 1,0 | −2,0 | 0,90 / 0,27 | 0,82 / −0,48 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 17 | 3 | 3 | 3,1 | 12,0 | 7,2 | 7,2 | 1,0 | −2,1 | 0,84 / 0,11 | 0,71 / −1,79 |
| ters | prova@0.25 | pay | hepsi | 23 | 3 | 3 | 0,09 | 0,19 | 0,10 | 0,46 | 0,01 | −0,06 | 0,94 / 0,69 | 0,88 / 0,20 |
| ters | prova@0.25 | pay | başka dil | 17 | 3 | 3 | 0,08 | 0,20 | 0,11 | 0,32 | 0,02 | −0,08 | 0,88 / 0,61 | 0,82 / −0,68 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 23 | 3 | 3 | 3,4 | 12,6 | 7,7 | 12,5 | 1,0 | −1,4 | 0,90 / 0,27 | 0,85 / −0,48 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 17 | 3 | 3 | 2,9 | 12,0 | 7,2 | 7,2 | 1,0 | −1,7 | 0,84 / 0,11 | 0,77 / −1,79 |
| ters | prova@0.5 | pay | hepsi | 5 | 1 | 1 | 0,06 | 0,48 | 0,26 | 0,48 | 0,02 | −0,05 | 0,90 / – | 0,92 / −2,11 |
| ters | prova@0.5 | pay | başka dil | 3 | 1 | 1 | 0,03 | 0,27 | 0,15 | 0,27 | 0,03 | −0,03 | – / – | – / – |
| ters | prova@0.5 | yanlış (puan) | hepsi | 5 | 1 | 1 | 3,4 | 11,8 | 6,8 | 11,8 | 1,4 | 0,7 | 0,90 / – | 0,91 / −0,52 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 3 | 1 | 1 | 3,4 | 5,9 | 3,4 | 5,9 | 1,7 | 3,4 | – / – | – / – |

## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay

| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |
|---|---|---|---|---|---|---|---|
| lora1@0.25 | 23 | 3 | 3 | 0,13 / 0,13 / 0,19 | 0,70 / 0,75 / 0,20 | 4,0 / 4,4 / 12,6 / 12,5 | 0,88 / 0,85 / −0,48 |
| lora1@0.5 | 23 | 3 | 3 | 0,11 / 0,12 / 0,19 | 0,76 / 0,79 / 0,20 | 3,8 / 3,6 / 12,6 / 12,5 | 0,85 / 0,88 / −0,48 |
| lora1@0.75 | 23 | 3 | 3 | 0,12 / 0,11 / 0,19 | 0,75 / 0,80 / 0,20 | 4,5 / 3,8 / 12,6 / 12,5 | 0,83 / 0,87 / −0,48 |
| lora1@lin | 23 | 3 | 3 | 0,17 / 0,10 / 0,19 | 0,63 / 0,84 / 0,20 | 6,2 / 3,8 / 12,6 / 12,5 | 0,73 / 0,87 / −0,48 |
| lora1@quad | 23 | 3 | 3 | 0,18 / 0,12 / 0,19 | 0,55 / 0,77 / 0,20 | 6,3 / 4,4 / 12,6 / 12,5 | 0,71 / 0,85 / −0,48 |
| lora3@0.25 | 23 | 3 | 3 | 0,09 / 0,06 / 0,19 | 0,89 / 0,96 / 0,20 | 2,9 / 3,7 / 12,6 / 12,5 | 0,89 / 0,86 / −0,48 |
| lora3@0.5 | 23 | 3 | 3 | 0,06 / 0,06 / 0,19 | 0,94 / 0,93 / 0,20 | 3,2 / 4,1 / 12,6 / 12,5 | 0,89 / 0,87 / −0,48 |
| lora3@0.75 | 23 | 3 | 3 | 0,09 / 0,10 / 0,19 | 0,90 / 0,84 / 0,20 | 4,8 / 4,9 / 12,6 / 12,5 | 0,80 / 0,77 / −0,48 |
| lora3@lin | 23 | 3 | 3 | 0,15 / 0,11 / 0,19 | 0,72 / 0,83 / 0,20 | 6,7 / 5,6 / 12,6 / 12,5 | 0,63 / 0,71 / −0,48 |
| lora3@quad | 23 | 3 | 3 | 0,17 / 0,13 / 0,19 | 0,62 / 0,78 / 0,20 | 7,5 / 6,3 / 12,6 / 12,5 | 0,55 / 0,63 / −0,48 |
| ray@0.25 | 23 | 3 | 3 | 0,15 / 0,19 / 0,19 | 0,63 / 0,39 / 0,20 | 4,6 / 5,8 / 12,6 / 12,5 | 0,80 / 0,69 / −0,48 |
| ray@0.5 | 23 | 3 | 3 | 0,14 / 0,19 / 0,19 | 0,65 / 0,39 / 0,20 | 4,4 / 5,7 / 12,6 / 12,5 | 0,82 / 0,70 / −0,48 |
| ray@0.75 | 23 | 3 | 3 | 0,13 / 0,17 / 0,19 | 0,63 / 0,42 / 0,20 | 4,9 / 5,6 / 12,6 / 12,5 | 0,81 / 0,74 / −0,48 |
| ray@lin | 23 | 3 | 3 | 0,14 / 0,18 / 0,19 | 0,55 / 0,39 / 0,20 | 5,9 / 5,6 / 12,6 / 12,5 | 0,71 / 0,72 / −0,48 |
| ray@quad | 23 | 3 | 3 | 0,16 / 0,19 / 0,19 | 0,49 / 0,38 / 0,20 | 6,2 / 5,6 / 12,6 / 12,5 | 0,67 / 0,71 / −0,48 |
| adim2@- | 23 | 3 | 3 | 0,11 / 0,09 / 0,19 | 0,82 / 0,88 / 0,20 | 3,8 / 3,9 / 12,6 / 12,5 | 0,85 / 0,84 / −0,48 |
| adim3@- | 23 | 3 | 3 | 0,11 / 0,06 / 0,19 | 0,84 / 0,95 / 0,20 | 3,9 / 4,1 / 12,6 / 12,5 | 0,83 / 0,84 / −0,48 |
| adim5@- | 23 | 3 | 3 | 0,11 / 0,05 / 0,19 | 0,84 / 0,96 / 0,20 | 3,9 / 4,0 / 12,6 / 12,5 | 0,82 / 0,84 / −0,48 |
| adim8@- | 23 | 3 | 3 | 0,10 / 0,06 / 0,19 | 0,86 / 0,96 / 0,20 | 3,7 / 4,3 / 12,6 / 12,5 | 0,83 / 0,83 / −0,48 |
| prova@0.1 | 23 | 3 | 3 | 0,11 / 0,06 / 0,19 | 0,85 / 0,96 / 0,20 | 3,9 / 4,2 / 12,6 / 12,5 | 0,82 / 0,83 / −0,48 |
| prova@0.25 | 23 | 3 | 3 | 0,09 / 0,06 / 0,19 | 0,88 / 0,96 / 0,20 | 3,5 / 4,5 / 12,6 / 12,5 | 0,84 / 0,81 / −0,48 |

## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)

| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lora1@0.25 | end_wrong | 20 | 3 | 3 | 5,5 | 10,3 | 13,5 | 10,7 | 20,7 | 0,42 / 0,41 | −0,06 / −0,64 |
| lora1@0.25 | peak_wrong | 20 | 3 | 3 | 6,9 | 12,1 | 14,9 | 13,5 | 23,5 | 0,29 / 0,21 | −0,07 / −0,73 |
| lora1@0.25 | end_received | 20 | 3 | 3 | 0,22 | 0,27 | 0,27 | 0,31 | 0,34 | 0,44 / 0,62 | 0,23 / 0,07 |
| lora1@0.25 | peak_received | 20 | 3 | 3 | 0,20 | 0,27 | 0,27 | 0,38 | 0,35 | 0,30 / 0,51 | 0,20 / −0,08 |
| lora1@0.5 | end_wrong | 20 | 3 | 3 | 4,8 | 8,8 | 13,5 | 10,7 | 16,3 | 0,51 / 0,41 | 0,27 / −0,64 |
| lora1@0.5 | peak_wrong | 20 | 3 | 3 | 5,9 | 10,5 | 14,9 | 13,5 | 22,7 | 0,54 / 0,21 | 0,27 / −0,73 |
| lora1@0.5 | end_received | 20 | 3 | 3 | 0,24 | 0,26 | 0,27 | 0,31 | 0,30 | 0,45 / 0,62 | 0,31 / 0,07 |
| lora1@0.5 | peak_received | 20 | 3 | 3 | 0,20 | 0,25 | 0,27 | 0,38 | 0,31 | 0,29 / 0,51 | 0,29 / −0,08 |
| lora1@0.75 | end_wrong | 20 | 3 | 3 | 5,8 | 8,2 | 13,5 | 10,7 | 15,9 | 0,69 / 0,41 | 0,31 / −0,64 |
| lora1@0.75 | peak_wrong | 20 | 3 | 3 | 6,0 | 10,0 | 14,9 | 13,5 | 22,5 | 0,56 / 0,21 | 0,29 / −0,73 |
| lora1@0.75 | end_received | 20 | 3 | 3 | 0,27 | 0,24 | 0,27 | 0,31 | 0,29 | 0,49 / 0,62 | 0,34 / 0,07 |
| lora1@0.75 | peak_received | 20 | 3 | 3 | 0,21 | 0,23 | 0,27 | 0,38 | 0,28 | 0,18 / 0,51 | 0,31 / −0,08 |
| lora1@lin | end_wrong | 20 | 3 | 3 | 6,6 | 8,1 | 13,5 | 10,7 | 15,5 | 0,73 / 0,41 | 0,31 / −0,64 |
| lora1@lin | peak_wrong | 20 | 3 | 3 | 6,4 | 9,7 | 14,9 | 13,5 | 22,0 | 0,57 / 0,21 | 0,28 / −0,73 |
| lora1@lin | end_received | 20 | 3 | 3 | 0,31 | 0,21 | 0,27 | 0,31 | 0,26 | 0,50 / 0,62 | 0,47 / 0,07 |
| lora1@lin | peak_received | 20 | 3 | 3 | 0,25 | 0,20 | 0,27 | 0,38 | 0,27 | 0,28 / 0,51 | 0,50 / −0,08 |
| lora1@quad | end_wrong | 20 | 3 | 3 | 7,0 | 8,0 | 13,5 | 10,7 | 15,1 | 0,74 / 0,41 | 0,33 / −0,64 |
| lora1@quad | peak_wrong | 20 | 3 | 3 | 7,0 | 8,9 | 14,9 | 13,5 | 22,0 | 0,66 / 0,21 | 0,36 / −0,73 |
| lora1@quad | end_received | 20 | 3 | 3 | 0,32 | 0,18 | 0,27 | 0,31 | 0,23 | 0,45 / 0,62 | 0,52 / 0,07 |
| lora1@quad | peak_received | 20 | 3 | 3 | 0,26 | 0,17 | 0,27 | 0,38 | 0,28 | 0,32 / 0,51 | 0,57 / −0,08 |
| lora3@0.25 | end_wrong | 20 | 3 | 3 | 4,2 | 6,9 | 13,5 | 10,7 | 13,3 | 0,71 / 0,41 | 0,51 / −0,64 |
| lora3@0.25 | peak_wrong | 20 | 3 | 3 | 5,9 | 8,5 | 14,9 | 13,5 | 15,5 | 0,76 / 0,21 | 0,44 / −0,73 |
| lora3@0.25 | end_received | 20 | 3 | 3 | 0,17 | 0,18 | 0,27 | 0,31 | 0,31 | 0,66 / 0,62 | 0,52 / 0,07 |
| lora3@0.25 | peak_received | 20 | 3 | 3 | 0,14 | 0,18 | 0,27 | 0,38 | 0,26 | 0,73 / 0,51 | 0,57 / −0,08 |
| lora3@0.5 | end_wrong | 20 | 3 | 3 | 3,7 | 7,8 | 13,5 | 10,7 | 14,4 | 0,62 / 0,41 | 0,43 / −0,64 |
| lora3@0.5 | peak_wrong | 20 | 3 | 3 | 4,2 | 9,6 | 14,9 | 13,5 | 18,8 | 0,61 / 0,21 | 0,36 / −0,73 |
| lora3@0.5 | end_received | 20 | 3 | 3 | 0,20 | 0,23 | 0,27 | 0,31 | 0,37 | 0,60 / 0,62 | 0,36 / 0,07 |
| lora3@0.5 | peak_received | 20 | 3 | 3 | 0,13 | 0,23 | 0,27 | 0,38 | 0,32 | 0,64 / 0,51 | 0,39 / −0,08 |
| lora3@0.75 | end_wrong | 20 | 3 | 3 | 5,5 | 9,1 | 13,5 | 10,7 | 20,1 | 0,48 / 0,41 | 0,17 / −0,64 |
| lora3@0.75 | peak_wrong | 20 | 3 | 3 | 5,0 | 10,9 | 14,9 | 13,5 | 22,4 | 0,49 / 0,21 | 0,17 / −0,73 |
| lora3@0.75 | end_received | 20 | 3 | 3 | 0,27 | 0,32 | 0,27 | 0,31 | 0,55 | 0,55 / 0,62 | −0,19 / 0,07 |
| lora3@0.75 | peak_received | 20 | 3 | 3 | 0,18 | 0,29 | 0,27 | 0,38 | 0,51 | 0,59 / 0,51 | −0,05 / −0,08 |
| lora3@lin | end_wrong | 20 | 3 | 3 | 8,0 | 10,4 | 13,5 | 10,7 | 21,0 | 0,40 / 0,41 | 0,05 / −0,64 |
| lora3@lin | peak_wrong | 20 | 3 | 3 | 7,0 | 12,2 | 14,9 | 13,5 | 22,9 | 0,47 / 0,21 | 0,03 / −0,73 |
| lora3@lin | end_received | 20 | 3 | 3 | 0,35 | 0,30 | 0,27 | 0,31 | 0,56 | 0,59 / 0,62 | −0,02 / 0,07 |
| lora3@lin | peak_received | 20 | 3 | 3 | 0,26 | 0,27 | 0,27 | 0,38 | 0,44 | 0,65 / 0,51 | 0,06 / −0,08 |
| lora3@quad | end_wrong | 20 | 3 | 3 | 8,9 | 13,0 | 13,5 | 10,7 | 26,6 | 0,24 / 0,41 | −0,38 / −0,64 |
| lora3@quad | peak_wrong | 20 | 3 | 3 | 8,1 | 14,8 | 14,9 | 13,5 | 25,1 | 0,30 / 0,21 | −0,29 / −0,73 |
| lora3@quad | end_received | 20 | 3 | 3 | 0,37 | 0,33 | 0,27 | 0,31 | 0,57 | 0,55 / 0,62 | −0,12 / 0,07 |
| lora3@quad | peak_received | 20 | 3 | 3 | 0,28 | 0,30 | 0,27 | 0,38 | 0,45 | 0,62 / 0,51 | −0,04 / −0,08 |
| ray@0.25 | end_wrong | 20 | 3 | 3 | 6,3 | 9,6 | 13,5 | 10,7 | 18,7 | 0,66 / 0,41 | 0,12 / −0,64 |
| ray@0.25 | peak_wrong | 20 | 3 | 3 | 7,9 | 11,2 | 14,9 | 13,5 | 21,5 | 0,63 / 0,21 | 0,11 / −0,73 |
| ray@0.25 | end_received | 20 | 3 | 3 | 0,25 | 0,32 | 0,27 | 0,31 | 0,57 | 0,25 / 0,62 | −0,04 / 0,07 |
| ray@0.25 | peak_received | 20 | 3 | 3 | 0,23 | 0,29 | 0,27 | 0,38 | 0,58 | 0,27 / 0,51 | −0,07 / −0,08 |
| ray@0.5 | end_wrong | 20 | 3 | 3 | 5,7 | 9,6 | 13,5 | 10,7 | 18,8 | 0,66 / 0,41 | 0,15 / −0,64 |
| ray@0.5 | peak_wrong | 20 | 3 | 3 | 7,2 | 11,2 | 14,9 | 13,5 | 21,0 | 0,62 / 0,21 | 0,09 / −0,73 |
| ray@0.5 | end_received | 20 | 3 | 3 | 0,26 | 0,31 | 0,27 | 0,31 | 0,55 | 0,26 / 0,62 | −0,03 / 0,07 |
| ray@0.5 | peak_received | 20 | 3 | 3 | 0,22 | 0,30 | 0,27 | 0,38 | 0,58 | 0,26 / 0,51 | −0,08 / −0,08 |
| ray@0.75 | end_wrong | 20 | 3 | 3 | 5,6 | 10,3 | 13,5 | 10,7 | 18,9 | 0,53 / 0,41 | 0,12 / −0,64 |
| ray@0.75 | peak_wrong | 20 | 3 | 3 | 6,2 | 12,1 | 14,9 | 13,5 | 21,8 | 0,34 / 0,21 | 0,03 / −0,73 |
| ray@0.75 | end_received | 20 | 3 | 3 | 0,27 | 0,30 | 0,27 | 0,31 | 0,56 | 0,28 / 0,62 | −0,03 / 0,07 |
| ray@0.75 | peak_received | 20 | 3 | 3 | 0,21 | 0,30 | 0,27 | 0,38 | 0,58 | 0,21 / 0,51 | −0,07 / −0,08 |
| ray@lin | end_wrong | 20 | 3 | 3 | 6,8 | 10,6 | 13,5 | 10,7 | 18,8 | 0,45 / 0,41 | 0,07 / −0,64 |
| ray@lin | peak_wrong | 20 | 3 | 3 | 6,7 | 12,5 | 14,9 | 13,5 | 25,0 | 0,28 / 0,21 | −0,01 / −0,73 |
| ray@lin | end_received | 20 | 3 | 3 | 0,31 | 0,31 | 0,27 | 0,31 | 0,57 | 0,23 / 0,62 | −0,05 / 0,07 |
| ray@lin | peak_received | 20 | 3 | 3 | 0,23 | 0,31 | 0,27 | 0,38 | 0,58 | 0,16 / 0,51 | −0,08 / −0,08 |
| ray@quad | end_wrong | 20 | 3 | 3 | 7,2 | 10,6 | 13,5 | 10,7 | 18,8 | 0,45 / 0,41 | 0,07 / −0,64 |
| ray@quad | peak_wrong | 20 | 3 | 3 | 7,0 | 12,4 | 14,9 | 13,5 | 24,5 | 0,28 / 0,21 | −0,00 / −0,73 |
| ray@quad | end_received | 20 | 3 | 3 | 0,33 | 0,31 | 0,27 | 0,31 | 0,57 | 0,22 / 0,62 | −0,05 / 0,07 |
| ray@quad | peak_received | 20 | 3 | 3 | 0,24 | 0,31 | 0,27 | 0,38 | 0,58 | 0,15 / 0,51 | −0,09 / −0,08 |
| adim1@- | end_wrong | 7 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | peak_wrong | 7 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | end_received | 7 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | peak_received | 7 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | end_wrong | 20 | 3 | 3 | 5,0 | 7,6 | 13,5 | 10,7 | 14,9 | 0,65 / 0,41 | 0,37 / −0,64 |
| adim2@- | peak_wrong | 20 | 3 | 3 | 6,9 | 8,7 | 14,9 | 13,5 | 12,9 | 0,75 / 0,21 | 0,38 / −0,73 |
| adim2@- | end_received | 20 | 3 | 3 | 0,18 | 0,17 | 0,27 | 0,31 | 0,22 | 0,51 / 0,62 | 0,59 / 0,07 |
| adim2@- | peak_received | 20 | 3 | 3 | 0,17 | 0,18 | 0,27 | 0,38 | 0,22 | 0,72 / 0,51 | 0,58 / −0,08 |
| adim3@- | end_wrong | 20 | 3 | 3 | 4,9 | 6,6 | 13,5 | 10,7 | 13,2 | 0,75 / 0,41 | 0,53 / −0,64 |
| adim3@- | peak_wrong | 20 | 3 | 3 | 7,0 | 8,1 | 14,9 | 13,5 | 12,9 | 0,80 / 0,21 | 0,46 / −0,73 |
| adim3@- | end_received | 20 | 3 | 3 | 0,17 | 0,18 | 0,27 | 0,31 | 0,30 | 0,59 / 0,62 | 0,57 / 0,07 |
| adim3@- | peak_received | 20 | 3 | 3 | 0,16 | 0,18 | 0,27 | 0,38 | 0,26 | 0,73 / 0,51 | 0,61 / −0,08 |
| adim5@- | end_wrong | 20 | 3 | 3 | 5,1 | 6,6 | 13,5 | 10,7 | 14,4 | 0,74 / 0,41 | 0,52 / −0,64 |
| adim5@- | peak_wrong | 20 | 3 | 3 | 7,3 | 8,3 | 14,9 | 13,5 | 13,5 | 0,76 / 0,21 | 0,46 / −0,73 |
| adim5@- | end_received | 20 | 3 | 3 | 0,17 | 0,16 | 0,27 | 0,31 | 0,27 | 0,66 / 0,62 | 0,65 / 0,07 |
| adim5@- | peak_received | 20 | 3 | 3 | 0,16 | 0,16 | 0,27 | 0,38 | 0,23 | 0,83 / 0,51 | 0,69 / −0,08 |
| adim8@- | end_wrong | 20 | 3 | 3 | 4,9 | 6,5 | 13,5 | 10,7 | 14,8 | 0,73 / 0,41 | 0,52 / −0,64 |
| adim8@- | peak_wrong | 20 | 3 | 3 | 7,0 | 8,5 | 14,9 | 13,5 | 13,4 | 0,75 / 0,21 | 0,46 / −0,73 |
| adim8@- | end_received | 20 | 3 | 3 | 0,16 | 0,16 | 0,27 | 0,31 | 0,26 | 0,63 / 0,62 | 0,67 / 0,07 |
| adim8@- | peak_received | 20 | 3 | 3 | 0,15 | 0,15 | 0,27 | 0,38 | 0,23 | 0,82 / 0,51 | 0,71 / −0,08 |
| prova@0.1 | end_wrong | 20 | 3 | 3 | 5,1 | 6,5 | 13,5 | 10,7 | 15,0 | 0,73 / 0,41 | 0,52 / −0,64 |
| prova@0.1 | peak_wrong | 20 | 3 | 3 | 7,2 | 8,3 | 14,9 | 13,5 | 13,6 | 0,76 / 0,21 | 0,45 / −0,73 |
| prova@0.1 | end_received | 20 | 3 | 3 | 0,16 | 0,16 | 0,27 | 0,31 | 0,27 | 0,63 / 0,62 | 0,65 / 0,07 |
| prova@0.1 | peak_received | 20 | 3 | 3 | 0,15 | 0,16 | 0,27 | 0,38 | 0,24 | 0,82 / 0,51 | 0,69 / −0,08 |
| prova@0.25 | end_wrong | 20 | 3 | 3 | 4,6 | 6,8 | 13,5 | 10,7 | 16,3 | 0,71 / 0,41 | 0,50 / −0,64 |
| prova@0.25 | peak_wrong | 20 | 3 | 3 | 6,5 | 8,9 | 14,9 | 13,5 | 15,4 | 0,72 / 0,21 | 0,42 / −0,73 |
| prova@0.25 | end_received | 20 | 3 | 3 | 0,16 | 0,16 | 0,27 | 0,31 | 0,28 | 0,66 / 0,62 | 0,64 / 0,07 |
| prova@0.25 | peak_received | 20 | 3 | 3 | 0,14 | 0,16 | 0,27 | 0,38 | 0,25 | 0,82 / 0,51 | 0,68 / −0,08 |
| prova@0.5 | end_wrong | 4 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | peak_wrong | 4 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | end_received | 4 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | peak_received | 4 | – | <3 | aile sayısı yetersiz | | | | | | |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|
| at_peak | lora3 | 16 | 2 | 19,0 | 13,0 | 13,0 | 17,1 | 0,24 / 0,55 |
| at_peak | ray | 24 | 3 | 17,5 | 29,9 | 13,1 | 19,7 | 0,36 / 0,63 |
| at_goal | lora3 | 16 | 2 | 19,7 | 11,9 | 11,9 | 15,6 | 0,30 / 0,57 |
| at_goal | ray | 24 | 3 | 17,5 | 23,5 | 12,3 | 17,9 | 0,46 / 0,68 |
| at_end | lora3 | 16 | 2 | 20,1 | 12,4 | 12,4 | 15,2 | 0,30 / 0,53 |
| at_end | ray | 24 | 3 | 17,7 | 22,3 | 12,9 | 17,8 | 0,45 / 0,66 |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (23 grup; eşiği geçenlerin oranı 0,61)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 12 | 3 | 2 | 6 | 0,86 | 0,80 | 0,78 |
| her zaman uyar | 14 | 9 | 0 | 0 | 1,00 | 0,61 | 0,61 |
| kural türü benzerse uyar | 10 | 3 | 4 | 6 | 0,71 | 0,77 | 0,70 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (17 grup; eşiği geçenlerin oranı 0,53)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 7 | 3 | 2 | 5 | 0,78 | 0,70 | 0,71 |
| her zaman uyar | 9 | 8 | 0 | 0 | 1,00 | 0,53 | 0,53 |
| kural türü benzerse uyar | 5 | 2 | 4 | 6 | 0,56 | 0,71 | 0,65 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (23 grup; eşiği geçenlerin oranı 0,35)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 7 | 2 | 1 | 13 | 0,88 | 0,78 | 0,87 |
| her zaman uyar | 8 | 15 | 0 | 0 | 1,00 | 0,35 | 0,35 |
| kural türü benzerse uyar | 8 | 5 | 0 | 10 | 1,00 | 0,62 | 0,78 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (17 grup; eşiği geçenlerin oranı 0,18)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 2 | 2 | 1 | 12 | 0,67 | 0,50 | 0,82 |
| her zaman uyar | 3 | 14 | 0 | 0 | 1,00 | 0,18 | 0,18 |
| kural türü benzerse uyar | 3 | 4 | 0 | 10 | 1,00 | 0,43 | 0,76 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | 2 | 3 | 2 | 2 | 14 | 16 | 11 | 11 | 1 | 0 | 0 | 0,28 |
| dil-gercek:ilgisiz | 3 | 5 | 3 | 5 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | – |
| dil:benzer | 3 | 4 | 3 | 8 | 13 | 21 | 19 | 20 | 2 | 0 | 0 | 0,00 |
| dil:ilgisiz | 3 | 5 | 3 | 8 | 3 | 5 | 3 | 3 | 1 | 0 | 1 | 0,53 |
| gercek | 3 | 3 | 3 | 1 | 19 | 32 | 30 | 27 | 3 | 0 | 0 | 0,18 |
| kardes | 3 | 3 | 3 | 12 | 36 | 64 | 63 | 65 | 3 | 0 | 0 | −0,00 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | Qwen3 | 1 | 1 | 5 | 41 | 44 | 32 | 32 | 1 | 0 | 0 | 0,28 |
| dil-gercek:benzer | mGPT | 2 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | Qwen3 | 2 | 1 | 5 | 3 | 3 | 1 | 1 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | mGPT | 2 | 1 | 3 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | turkish-gpt2 | 1 | 1 | 11 | −3 | 0 | −2 | −3 | 0 | 0 | 0 | – |
| dil:benzer | Qwen3 | 1 | 1 | 2 | 32 | 44 | 41 | 44 | 1 | 0 | 0 | 0,00 |
| dil:benzer | mGPT | 2 | 1 | 3 | 4 | 7 | 5 | 4 | 0 | 0 | 0 | – |
| dil:benzer | turkish-gpt2 | 1 | 1 | 22 | 10 | 27 | 26 | 27 | 1 | 0 | 0 | 0,00 |
| dil:ilgisiz | Qwen3 | 2 | 1 | 11 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | – |
| dil:ilgisiz | mGPT | 2 | 1 | 6 | 2 | 3 | 1 | 1 | 0 | 0 | 0 | – |
| dil:ilgisiz | turkish-gpt2 | 1 | 1 | 8 | 4 | 11 | 7 | 5 | 1 | 0 | 1 | 0,53 |
| gercek | Qwen3 | 1 | 1 | 1 | 40 | 45 | 47 | 45 | 1 | 0 | 0 | 0,00 |
| gercek | mGPT | 1 | 1 | 1 | 15 | 20 | 19 | 16 | 1 | 0 | 0 | 0,20 |
| gercek | turkish-gpt2 | 1 | 1 | 0 | 3 | 30 | 23 | 20 | 1 | 0 | 0 | 0,34 |
| kardes | Qwen3 | 1 | 1 | 11 | 41 | 54 | 51 | 54 | 1 | 0 | 0 | 0,00 |
| kardes | mGPT | 1 | 1 | 9 | 28 | 59 | 61 | 60 | 1 | 0 | 0 | −0,01 |
| kardes | turkish-gpt2 | 1 | 1 | 16 | 38 | 80 | 76 | 80 | 1 | 0 | 0 | 0,00 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 3 | 0,97 | 0,32 | 0,34 | 0,24 | 0,23 |
| dil-gercek:ilgisiz | 5 | 0,94 | 0,01 | 0,00 | 0,03 | 0,03 |
| dil:benzer | 4 | 0,88 | 0,31 | 0,51 | 0,47 | 0,50 |
| dil:ilgisiz | 5 | 0,92 | 0,09 | 0,13 | 0,09 | 0,08 |
| gercek | 3 | 0,98 | 0,41 | 0,60 | 0,56 | 0,54 |
| kardes | 3 | 0,77 | 0,94 | 1,70 | 1,65 | 1,71 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 3 | 2 / 2 | 14,4 [1,3; 40,8] · [1,3; 40,8] | 15,6 [1,5; 43,8] · [1,5; 43,8] | 11,1 [0,8; 31,7] · [0,8; 31,7] | 4,5 [0,7; 12,1] · [0,7; 12,1] |
| dil-gercek:ilgisiz | 5 | 3 / 3 | 1,4 [−3,2; 2,9] · [−3,2; 2,9] | 1,9 [−0,5; 2,9] · [−0,5; 2,9] | −0,1 [−2,8; 1,3] · [−2,8; 1,3] | 2,0 [1,7; 2,3] · [1,7; 2,3] |
| dil:benzer | 4 | 3 / 3 | 12,7 [4,5; 31,9] · [4,5; 31,9] | 21,1 [6,5; 44,3] · [6,5; 44,3] | 20,1 [4,4; 44,3] · [4,4; 44,3] | 1,0 [0,0; 2,1] · [0,0; 2,1] |
| dil:ilgisiz | 5 | 3 / 3 | 3,0 [2,5; 4,4] · [2,5; 4,4] | 4,7 [3,1; 10,8] · [3,1; 10,8] | 2,7 [0,6; 5,1] · [0,6; 5,1] | 2,1 [−0,1; 5,7] · [−0,1; 5,7] |
| gercek | 3 | 3 / 3 | 19,3 [2,8; 39,9] · [2,8; 39,9] | 31,9 [20,4; 44,9] · [20,4; 44,9] | 27,1 [16,3; 44,7] · [16,3; 44,7] | 4,8 [0,1; 10,2] · [0,1; 10,2] |
| kardes | 3 | 3 / 3 | 35,8 [27,8; 41,3] · [27,8; 41,3] | 64,3 [54,0; 79,9] · [54,0; 79,9] | 64,6 [54,0; 79,9] · [54,0; 79,9] | −0,2 [−0,7; 0,0] · [−0,7; 0,0] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 4 / 5 | 9,7 [2,0; 29,0] · [2,0; 29,0] | 16,4 [3,4; 41,0] · [3,4; 41,0] | 17,4 [3,8; 40,8] · [3,8; 40,8] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 3 / 5 | 13,1 [−0,8; 40,9] · [−0,8; 40,9] | 13,7 [−0,6; 42,6] · [−0,6; 42,6] | 11,2 [0,8; 32,5] · [0,8; 32,5] |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | 30,0 | 0,268 (30) | 0,022 | 12 | 0,029 | 0,011 | 1: 0,00 · 3: 0,00 · 5: 0,00 · 7: 0,00 · 10: 0,01 · 15: 0,05 · 20: 0,18 · 30: 0,27 · 40: 0,10 · 60: 0,03 · 80: 0,04 · 160: 0,02 |
| mGPT · tr_harmony [plural] · ters | 56,7 | 0,289 (30) | 0,021 | 14 | 0,059 | 0,014 | 1: 0,00 · 3: 0,00 · 5: 0,00 · 7: 0,00 · 10: 0,00 · 15: 0,03 · 20: 0,11 · 30: 0,29 · 40: 0,18 · 60: 0,08 · 80: 0,06 · 160: 0,02 |
| turkish-gpt2 · tr_harmony [plural] · ters | 25,0 | 0,093 (40) | 0,014 | 7 | 0,185 | 0,057 | 1: 0,00 · 3: 0,00 · 5: 0,00 · 7: 0,00 · 10: 0,00 · 15: 0,01 · 20: 0,02 · 30: 0,07 · 40: 0,09 · 60: 0,05 · 80: 0,03 · 160: 0,01 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | Tesla T4 · 32 | 42 | 24 | 49 | – | 181 | 135 | 12 |
| mGPT · tr_harmony [plural] · ters | Tesla T4 · 32 | 118 | 65 | 129 | – | 360 | 281 | 26 |
| turkish-gpt2 · tr_harmony [plural] · ters | arm · 32 | 11 | 6 | 12 | – | 44 | 33 | 3 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
