# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 14 | 2 | 2 | 0,2 | 1,1 | 1,3 | 0,4 | 0,99 / 0,15 |
| ters | lora1 | 0,50 | 14 | 2 | 2 | 0,8 | 2,6 | 3,2 | 0,7 | 0,88 / −0,02 |
| ters | lora1 | 0,75 | 14 | 2 | 2 | 2,5 | 5,7 | 5,8 | 1,0 | 0,91 / 0,21 |
| ters | lora1 | 1,00 | 6 | 1 | 1 | 1,0 | 7,7 | 7,7 | 0,9 | 0,94 / – |
| ters | lora3 | 0,25 | 14 | 2 | 2 | 0,0 | 1,1 | 1,3 | 0,4 | 1,00 / 0,15 |
| ters | lora3 | 0,50 | 14 | 2 | 2 | 0,2 | 2,6 | 3,2 | 0,7 | 0,98 / −0,02 |
| ters | lora3 | 0,75 | 14 | 2 | 2 | 1,0 | 5,7 | 5,8 | 1,0 | 0,95 / 0,21 |
| ters | lora3 | 1,00 | 6 | 1 | 1 | 0,8 | 7,7 | 7,7 | 0,9 | 0,83 / – |
| ters | ray | 0,25 | 14 | 2 | 2 | 0,6 | 1,1 | 1,3 | 0,4 | 0,68 / 0,15 |
| ters | ray | 0,50 | 14 | 2 | 2 | 1,7 | 2,6 | 3,2 | 0,7 | 0,74 / −0,02 |
| ters | ray | 0,75 | 14 | 2 | 2 | 6,1 | 5,7 | 5,8 | 1,0 | 0,56 / 0,21 |
| ters | ray | 1,00 | 14 | 2 | 2 | 11,9 | 15,7 | 17,8 | 1,7 | 0,48 / 0,23 |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | 37 | 3,00 | 5,61 | kardes 40 → 70 → 58 → 71; dil:hu_harmony 35 → 37 → 36 → 18; gercek:hu_harmony 36 → 39 → 28 → 10; dil:en_number 0 → 3 → 4 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 15 → 16 → 8 → −1; gercek:es_gender 9 → 9 → 4 → 1; gercek 38 → 43 → 43 → 21 |
| turkish-gpt2 | tr_harmony [plural] | 50 | 3,25 | 4,72 | kardes 38 → 81 → 79 → 82; dil:hu_harmony 2 → 21 → 22 → 22; gercek:hu_harmony 2 → 19 → 19 → 18; dil:en_number 1 → 6 → 5 → 3; gercek:en_number −1 → 0 → 1 → 1; gercek 1 → 30 → 16 → 14 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 13 | 2 | 2 | 0,12 | 0,29 | 0,18 | 0,53 | 0,03 | −0,12 | 0,97 / 0,63 | 0,74 / −0,09 |
| ters | lora1@0.25 | pay | başka dil | 9 | 2 | 2 | 0,13 | 0,32 | 0,21 | 0,39 | 0,04 | −0,13 | 0,97 / 0,08 | 0,57 / −0,83 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 13 | 2 | 2 | 7,6 | 16,1 | 11,7 | 16,8 | 1,7 | −5,6 | 0,91 / 0,35 | 0,63 / −0,58 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 9 | 2 | 2 | 7,8 | 15,4 | 11,6 | 11,1 | 1,8 | −5,0 | 0,90 / −0,15 | 0,35 / −1,11 |
| ters | lora1@0.5 | pay | hepsi | 13 | 2 | 2 | 0,10 | 0,29 | 0,18 | 0,53 | 0,03 | −0,09 | 0,98 / 0,63 | 0,80 / −0,09 |
| ters | lora1@0.5 | pay | başka dil | 9 | 2 | 2 | 0,12 | 0,32 | 0,20 | 0,39 | 0,04 | −0,10 | 1,00 / 0,08 | 0,67 / −0,83 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 13 | 2 | 2 | 6,9 | 16,1 | 11,3 | 16,8 | 1,7 | −4,6 | 0,92 / 0,35 | 0,71 / −0,58 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 9 | 2 | 2 | 7,3 | 15,4 | 11,4 | 11,1 | 1,8 | −4,1 | 0,90 / −0,15 | 0,48 / −1,11 |
| ters | lora1@0.75 | pay | hepsi | 13 | 2 | 2 | 0,08 | 0,29 | 0,16 | 0,53 | 0,03 | −0,04 | 0,88 / 0,63 | 0,90 / −0,09 |
| ters | lora1@0.75 | pay | başka dil | 9 | 2 | 2 | 0,10 | 0,32 | 0,18 | 0,39 | 0,04 | −0,04 | 0,82 / 0,08 | 0,82 / −0,83 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 13 | 2 | 2 | 5,4 | 16,1 | 10,6 | 16,8 | 1,7 | −2,4 | 0,89 / 0,35 | 0,84 / −0,58 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 9 | 2 | 2 | 6,1 | 15,4 | 10,7 | 11,1 | 1,8 | −2,0 | 0,82 / −0,15 | 0,71 / −1,11 |
| ters | lora1@lin | pay | hepsi | 13 | 2 | 2 | 0,08 | 0,29 | 0,15 | 0,53 | 0,03 | 0,01 | 0,85 / 0,63 | 0,92 / −0,09 |
| ters | lora1@lin | pay | başka dil | 9 | 2 | 2 | 0,10 | 0,32 | 0,18 | 0,39 | 0,04 | 0,02 | 0,75 / 0,08 | 0,84 / −0,83 |
| ters | lora1@lin | yanlış (puan) | hepsi | 13 | 2 | 2 | 5,0 | 16,1 | 9,8 | 16,8 | 1,7 | 0,0 | 0,85 / 0,35 | 0,88 / −0,58 |
| ters | lora1@lin | yanlış (puan) | başka dil | 9 | 2 | 2 | 4,6 | 15,4 | 9,9 | 11,1 | 1,8 | 0,6 | 0,75 / −0,15 | 0,84 / −1,11 |
| ters | lora1@quad | pay | hepsi | 13 | 2 | 2 | 0,08 | 0,29 | 0,15 | 0,53 | 0,03 | 0,04 | 0,82 / 0,63 | 0,89 / −0,09 |
| ters | lora1@quad | pay | başka dil | 9 | 2 | 2 | 0,10 | 0,32 | 0,18 | 0,39 | 0,04 | 0,06 | 0,75 / 0,08 | 0,80 / −0,83 |
| ters | lora1@quad | yanlış (puan) | hepsi | 13 | 2 | 2 | 5,3 | 16,1 | 9,4 | 16,8 | 1,7 | 1,3 | 0,84 / 0,35 | 0,87 / −0,58 |
| ters | lora1@quad | yanlış (puan) | başka dil | 9 | 2 | 2 | 4,7 | 15,4 | 9,5 | 11,1 | 1,8 | 2,1 | 0,75 / −0,15 | 0,83 / −1,11 |
| ters | lora3@0.25 | pay | hepsi | 13 | 2 | 2 | 0,13 | 0,29 | 0,19 | 0,53 | 0,03 | −0,13 | 0,94 / 0,63 | 0,73 / −0,09 |
| ters | lora3@0.25 | pay | başka dil | 9 | 2 | 2 | 0,14 | 0,32 | 0,22 | 0,39 | 0,04 | −0,14 | 0,90 / 0,08 | 0,57 / −0,83 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 13 | 2 | 2 | 7,6 | 16,1 | 11,7 | 16,8 | 1,7 | −5,8 | 0,92 / 0,35 | 0,62 / −0,58 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 9 | 2 | 2 | 7,8 | 15,4 | 11,6 | 11,1 | 1,8 | −5,3 | 0,90 / −0,15 | 0,35 / −1,11 |
| ters | lora3@0.5 | pay | hepsi | 13 | 2 | 2 | 0,11 | 0,29 | 0,18 | 0,53 | 0,03 | −0,10 | 0,95 / 0,63 | 0,81 / −0,09 |
| ters | lora3@0.5 | pay | başka dil | 9 | 2 | 2 | 0,11 | 0,32 | 0,21 | 0,39 | 0,04 | −0,11 | 0,92 / 0,08 | 0,70 / −0,83 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 13 | 2 | 2 | 6,7 | 16,1 | 11,3 | 16,8 | 1,7 | −4,7 | 0,95 / 0,35 | 0,72 / −0,58 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 9 | 2 | 2 | 7,0 | 15,4 | 11,2 | 11,1 | 1,8 | −4,2 | 0,90 / −0,15 | 0,51 / −1,11 |
| ters | lora3@0.75 | pay | hepsi | 13 | 2 | 2 | 0,07 | 0,29 | 0,16 | 0,53 | 0,03 | −0,05 | 0,98 / 0,63 | 0,93 / −0,09 |
| ters | lora3@0.75 | pay | başka dil | 9 | 2 | 2 | 0,07 | 0,32 | 0,18 | 0,39 | 0,04 | −0,05 | 1,00 / 0,08 | 0,88 / −0,83 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 13 | 2 | 2 | 5,1 | 16,1 | 10,4 | 16,8 | 1,7 | −2,6 | 0,95 / 0,35 | 0,86 / −0,58 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 9 | 2 | 2 | 5,3 | 15,4 | 10,4 | 11,1 | 1,8 | −1,9 | 0,90 / −0,15 | 0,77 / −1,11 |
| ters | lora3@lin | pay | hepsi | 13 | 2 | 2 | 0,04 | 0,29 | 0,15 | 0,53 | 0,03 | 0,00 | 0,95 / 0,63 | 0,97 / −0,09 |
| ters | lora3@lin | pay | başka dil | 9 | 2 | 2 | 0,06 | 0,32 | 0,16 | 0,39 | 0,04 | 0,01 | 0,90 / 0,08 | 0,95 / −0,83 |
| ters | lora3@lin | yanlış (puan) | hepsi | 13 | 2 | 2 | 4,4 | 16,1 | 9,5 | 16,8 | 1,7 | −0,0 | 0,93 / 0,35 | 0,92 / −0,58 |
| ters | lora3@lin | yanlış (puan) | başka dil | 9 | 2 | 2 | 4,0 | 15,4 | 9,4 | 11,1 | 1,8 | 0,8 | 0,95 / −0,15 | 0,89 / −1,11 |
| ters | lora3@quad | pay | hepsi | 13 | 2 | 2 | 0,04 | 0,29 | 0,14 | 0,53 | 0,03 | 0,03 | 0,96 / 0,63 | 0,97 / −0,09 |
| ters | lora3@quad | pay | başka dil | 9 | 2 | 2 | 0,05 | 0,32 | 0,16 | 0,39 | 0,04 | 0,04 | 0,90 / 0,08 | 0,94 / −0,83 |
| ters | lora3@quad | yanlış (puan) | hepsi | 13 | 2 | 2 | 4,6 | 16,1 | 9,1 | 16,8 | 1,7 | 1,1 | 0,91 / 0,35 | 0,91 / −0,58 |
| ters | lora3@quad | yanlış (puan) | başka dil | 9 | 2 | 2 | 4,1 | 15,4 | 8,9 | 11,1 | 1,8 | 2,2 | 0,95 / −0,15 | 0,89 / −1,11 |
| ters | ray@0.25 | pay | hepsi | 13 | 2 | 2 | 0,12 | 0,29 | 0,16 | 0,53 | 0,03 | 0,01 | 0,84 / 0,63 | 0,80 / −0,09 |
| ters | ray@0.25 | pay | başka dil | 9 | 2 | 2 | 0,15 | 0,32 | 0,19 | 0,39 | 0,04 | 0,03 | 0,75 / 0,08 | 0,65 / −0,83 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 13 | 2 | 2 | 5,4 | 16,1 | 10,5 | 16,8 | 1,7 | −1,7 | 0,89 / 0,35 | 0,84 / −0,58 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 9 | 2 | 2 | 5,9 | 15,4 | 10,5 | 11,1 | 1,8 | −0,6 | 0,78 / −0,15 | 0,71 / −1,11 |
| ters | ray@0.5 | pay | hepsi | 13 | 2 | 2 | 0,12 | 0,29 | 0,16 | 0,53 | 0,03 | 0,03 | 0,84 / 0,63 | 0,79 / −0,09 |
| ters | ray@0.5 | pay | başka dil | 9 | 2 | 2 | 0,15 | 0,32 | 0,19 | 0,39 | 0,04 | 0,05 | 0,75 / 0,08 | 0,60 / −0,83 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 13 | 2 | 2 | 5,2 | 16,1 | 10,0 | 16,8 | 1,7 | −0,3 | 0,89 / 0,35 | 0,86 / −0,58 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 9 | 2 | 2 | 5,3 | 15,4 | 10,1 | 11,1 | 1,8 | 0,6 | 0,78 / −0,15 | 0,77 / −1,11 |
| ters | ray@0.75 | pay | hepsi | 13 | 2 | 2 | 0,11 | 0,29 | 0,16 | 0,53 | 0,03 | 0,07 | 0,84 / 0,63 | 0,72 / −0,09 |
| ters | ray@0.75 | pay | başka dil | 9 | 2 | 2 | 0,15 | 0,32 | 0,19 | 0,39 | 0,04 | 0,11 | 0,73 / 0,08 | 0,45 / −0,83 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 13 | 2 | 2 | 5,7 | 16,1 | 9,2 | 16,8 | 1,7 | 2,2 | 0,82 / 0,35 | 0,82 / −0,58 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 9 | 2 | 2 | 5,5 | 15,4 | 9,3 | 11,1 | 1,8 | 3,5 | 0,80 / −0,15 | 0,72 / −1,11 |
| ters | ray@lin | pay | hepsi | 13 | 2 | 2 | 0,15 | 0,29 | 0,17 | 0,53 | 0,03 | 0,12 | 0,79 / 0,63 | 0,58 / −0,09 |
| ters | ray@lin | pay | başka dil | 9 | 2 | 2 | 0,20 | 0,32 | 0,19 | 0,39 | 0,04 | 0,16 | 0,73 / 0,08 | 0,18 / −0,83 |
| ters | ray@lin | yanlış (puan) | hepsi | 13 | 2 | 2 | 7,8 | 16,1 | 8,9 | 16,8 | 1,7 | 4,2 | 0,76 / 0,35 | 0,70 / −0,58 |
| ters | ray@lin | yanlış (puan) | başka dil | 9 | 2 | 2 | 7,9 | 15,4 | 9,0 | 11,1 | 1,8 | 5,9 | 0,63 / −0,15 | 0,51 / −1,11 |
| ters | ray@quad | pay | hepsi | 13 | 2 | 2 | 0,17 | 0,29 | 0,16 | 0,53 | 0,03 | 0,15 | 0,75 / 0,63 | 0,49 / −0,09 |
| ters | ray@quad | pay | başka dil | 9 | 2 | 2 | 0,22 | 0,32 | 0,19 | 0,39 | 0,04 | 0,19 | 0,73 / 0,08 | 0,02 / −0,83 |
| ters | ray@quad | yanlış (puan) | hepsi | 13 | 2 | 2 | 8,4 | 16,1 | 9,0 | 16,8 | 1,7 | 4,9 | 0,76 / 0,35 | 0,65 / −0,58 |
| ters | ray@quad | yanlış (puan) | başka dil | 9 | 2 | 2 | 8,7 | 15,4 | 9,2 | 11,1 | 1,8 | 6,8 | 0,63 / −0,15 | 0,41 / −1,11 |
| ters | adim1@- | pay | hepsi | 13 | 2 | 2 | 0,14 | 0,29 | 0,19 | 0,53 | 0,03 | −0,13 | 0,96 / 0,63 | 0,69 / −0,09 |
| ters | adim1@- | pay | başka dil | 9 | 2 | 2 | 0,14 | 0,32 | 0,22 | 0,39 | 0,04 | −0,14 | 0,93 / 0,08 | 0,51 / −0,83 |
| ters | adim1@- | yanlış (puan) | hepsi | 13 | 2 | 2 | 7,9 | 16,1 | 11,8 | 16,8 | 1,7 | −6,1 | 0,91 / 0,35 | 0,59 / −0,58 |
| ters | adim1@- | yanlış (puan) | başka dil | 9 | 2 | 2 | 8,0 | 15,4 | 11,7 | 11,1 | 1,8 | −5,4 | 0,90 / −0,15 | 0,30 / −1,11 |
| ters | adim2@- | pay | hepsi | 13 | 2 | 2 | 0,13 | 0,29 | 0,19 | 0,53 | 0,03 | −0,13 | 0,94 / 0,63 | 0,72 / −0,09 |
| ters | adim2@- | pay | başka dil | 9 | 2 | 2 | 0,14 | 0,32 | 0,22 | 0,39 | 0,04 | −0,14 | 0,90 / 0,08 | 0,56 / −0,83 |
| ters | adim2@- | yanlış (puan) | hepsi | 13 | 2 | 2 | 7,7 | 16,1 | 11,7 | 16,8 | 1,7 | −5,9 | 0,92 / 0,35 | 0,61 / −0,58 |
| ters | adim2@- | yanlış (puan) | başka dil | 9 | 2 | 2 | 7,9 | 15,4 | 11,6 | 11,1 | 1,8 | −5,2 | 0,90 / −0,15 | 0,34 / −1,11 |
| ters | adim3@- | pay | hepsi | 13 | 2 | 2 | 0,12 | 0,29 | 0,19 | 0,53 | 0,03 | −0,12 | 0,94 / 0,63 | 0,76 / −0,09 |
| ters | adim3@- | pay | başka dil | 9 | 2 | 2 | 0,13 | 0,32 | 0,22 | 0,39 | 0,04 | −0,13 | 0,90 / 0,08 | 0,61 / −0,83 |
| ters | adim3@- | yanlış (puan) | hepsi | 13 | 2 | 2 | 7,3 | 16,1 | 11,5 | 16,8 | 1,7 | −5,5 | 0,92 / 0,35 | 0,66 / −0,58 |
| ters | adim3@- | yanlış (puan) | başka dil | 9 | 2 | 2 | 7,5 | 15,4 | 11,5 | 11,1 | 1,8 | −4,9 | 0,90 / −0,15 | 0,40 / −1,11 |
| ters | adim5@- | pay | hepsi | 13 | 2 | 2 | 0,08 | 0,29 | 0,17 | 0,53 | 0,03 | −0,08 | 0,98 / 0,63 | 0,90 / −0,09 |
| ters | adim5@- | pay | başka dil | 9 | 2 | 2 | 0,09 | 0,32 | 0,20 | 0,39 | 0,04 | −0,09 | 1,00 / 0,08 | 0,84 / −0,83 |
| ters | adim5@- | yanlış (puan) | hepsi | 13 | 2 | 2 | 5,4 | 16,1 | 10,6 | 16,8 | 1,7 | −3,3 | 0,95 / 0,35 | 0,84 / −0,58 |
| ters | adim5@- | yanlış (puan) | başka dil | 9 | 2 | 2 | 5,6 | 15,4 | 10,5 | 11,1 | 1,8 | −2,8 | 0,90 / −0,15 | 0,73 / −1,11 |
| ters | adim8@- | pay | hepsi | 13 | 2 | 2 | 0,02 | 0,29 | 0,15 | 0,53 | 0,03 | 0,02 | 0,99 / 0,63 | 0,99 / −0,09 |
| ters | adim8@- | pay | başka dil | 9 | 2 | 2 | 0,02 | 0,32 | 0,17 | 0,39 | 0,04 | 0,02 | 1,00 / 0,08 | 0,99 / −0,83 |
| ters | adim8@- | yanlış (puan) | hepsi | 13 | 2 | 2 | 4,9 | 16,1 | 9,1 | 16,8 | 1,7 | 1,3 | 0,91 / 0,35 | 0,89 / −0,58 |
| ters | adim8@- | yanlış (puan) | başka dil | 9 | 2 | 2 | 4,4 | 15,4 | 8,9 | 11,1 | 1,8 | 2,4 | 0,92 / −0,15 | 0,86 / −1,11 |
| ters | prova@0.1 | pay | hepsi | 13 | 2 | 2 | 0,13 | 0,29 | 0,19 | 0,53 | 0,03 | −0,13 | 0,95 / 0,63 | 0,71 / −0,09 |
| ters | prova@0.1 | pay | başka dil | 9 | 2 | 2 | 0,14 | 0,32 | 0,22 | 0,39 | 0,04 | −0,14 | 0,92 / 0,08 | 0,54 / −0,83 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 13 | 2 | 2 | 7,8 | 16,1 | 11,8 | 16,8 | 1,7 | −6,0 | 0,91 / 0,35 | 0,59 / −0,58 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 9 | 2 | 2 | 8,0 | 15,4 | 11,7 | 11,1 | 1,8 | −5,3 | 0,90 / −0,15 | 0,31 / −1,11 |
| ters | prova@0.25 | pay | hepsi | 13 | 2 | 2 | 0,13 | 0,29 | 0,19 | 0,53 | 0,03 | −0,12 | 0,94 / 0,63 | 0,74 / −0,09 |
| ters | prova@0.25 | pay | başka dil | 9 | 2 | 2 | 0,14 | 0,32 | 0,22 | 0,39 | 0,04 | −0,14 | 0,90 / 0,08 | 0,59 / −0,83 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 13 | 2 | 2 | 7,5 | 16,1 | 11,6 | 16,8 | 1,7 | −5,7 | 0,92 / 0,35 | 0,63 / −0,58 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 9 | 2 | 2 | 7,7 | 15,4 | 11,6 | 11,1 | 1,8 | −5,1 | 0,90 / −0,15 | 0,37 / −1,11 |
| ters | prova@0.5 | pay | hepsi | 13 | 2 | 2 | 0,11 | 0,29 | 0,18 | 0,53 | 0,03 | −0,10 | 0,95 / 0,63 | 0,81 / −0,09 |
| ters | prova@0.5 | pay | başka dil | 9 | 2 | 2 | 0,12 | 0,32 | 0,21 | 0,39 | 0,04 | −0,12 | 0,92 / 0,08 | 0,70 / −0,83 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 13 | 2 | 2 | 6,6 | 16,1 | 11,2 | 16,8 | 1,7 | −4,8 | 0,95 / 0,35 | 0,73 / −0,58 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 9 | 2 | 2 | 7,0 | 15,4 | 11,2 | 11,1 | 1,8 | −4,3 | 0,90 / −0,15 | 0,52 / −1,11 |
| ters | prova@0.75 | pay | hepsi | 13 | 2 | 2 | 0,08 | 0,29 | 0,17 | 0,53 | 0,03 | −0,07 | 0,97 / 0,63 | 0,91 / −0,09 |
| ters | prova@0.75 | pay | başka dil | 9 | 2 | 2 | 0,09 | 0,32 | 0,20 | 0,39 | 0,04 | −0,09 | 0,98 / 0,08 | 0,85 / −0,83 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 13 | 2 | 2 | 5,3 | 16,1 | 10,5 | 16,8 | 1,7 | −3,2 | 0,95 / 0,35 | 0,85 / −0,58 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 9 | 2 | 2 | 5,5 | 15,4 | 10,4 | 11,1 | 1,8 | −2,6 | 0,90 / −0,15 | 0,75 / −1,11 |
| ters | prova@0.9 | pay | hepsi | 13 | 2 | 2 | 0,04 | 0,29 | 0,16 | 0,53 | 0,03 | −0,04 | 0,98 / 0,63 | 0,98 / −0,09 |
| ters | prova@0.9 | pay | başka dil | 9 | 2 | 2 | 0,04 | 0,32 | 0,18 | 0,39 | 0,04 | −0,04 | 1,00 / 0,08 | 0,96 / −0,83 |
| ters | prova@0.9 | yanlış (puan) | hepsi | 13 | 2 | 2 | 4,1 | 16,1 | 9,7 | 16,8 | 1,7 | −1,2 | 0,92 / 0,35 | 0,91 / −0,58 |
| ters | prova@0.9 | yanlış (puan) | başka dil | 9 | 2 | 2 | 4,1 | 15,4 | 9,6 | 11,1 | 1,8 | −0,5 | 0,92 / −0,15 | 0,87 / −1,11 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 13 | 2 | 0,10 | 0,80 | 0,98 | 6,9 | 0,71 |
| ilk 1 adım | 1,0 | 13 | 2 | 0,14 | 0,69 | 0,96 | 7,9 | 0,59 |
| ilk 2 adım | 2,0 | 13 | 2 | 0,13 | 0,72 | 0,94 | 7,7 | 0,61 |
| ilk 3 adım | 3,0 | 13 | 2 | 0,12 | 0,76 | 0,94 | 7,3 | 0,66 |
| ilk 5 adım | 5,0 | 13 | 2 | 0,08 | 0,90 | 0,98 | 5,4 | 0,84 |
| ilk 8 adım | 8,0 | 13 | 2 | 0,02 | 0,99 | 0,99 | 4,9 | 0,89 |
| prova: doz 0,1 olana kadar | 2,0 | 13 | 2 | 0,13 | 0,71 | 0,95 | 7,8 | 0,59 |
| prova: doz 0,25 olana kadar | 3,0 | 13 | 2 | 0,13 | 0,74 | 0,94 | 7,5 | 0,63 |
| prova: doz 0,5 olana kadar | 4,2 | 13 | 2 | 0,11 | 0,81 | 0,95 | 6,6 | 0,73 |
| prova: doz 0,75 olana kadar | 5,3 | 13 | 2 | 0,08 | 0,91 | 0,97 | 5,3 | 0,85 |
| prova: doz 0,9 olana kadar | 6,2 | 13 | 2 | 0,04 | 0,98 | 0,98 | 4,1 | 0,91 |

Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası 0,29, yanlış hatası 16,1 puan; 'değişmez' yanlış hatası 16,8 puan; tohum tavanı pay 0,03, yanlış 1,7 puan. Tam düzeltme 160 adımdır. Dokunulan biçimde kural ortalama 9,2. adımda siliniyor (en erken 6, en geç 20; ölçülen adımlarla): kısa prova o ana birkaç adım kala biter.

## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay

| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |
|---|---|---|---|---|---|---|---|

## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)

| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lora1@0.25 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | end_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | peak_wrong | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | end_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | peak_received | 11 | – | <3 | aile sayısı yetersiz | | | | | | |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|
| at_peak | lora1 | 6 | 1 | 18,4 | 26,2 | 26,2 | 26,2 | 0,94 / – |
| at_peak | lora3 | 6 | 1 | 19,5 | 26,2 | 26,2 | 26,2 | 0,89 / – |
| at_peak | ray | 14 | 2 | 20,9 | 10,9 | 10,9 | 26,9 | 0,35 / 0,82 |
| at_goal | lora1 | 6 | 1 | 15,8 | 23,6 | 23,6 | 23,6 | 0,94 / – |
| at_goal | lora3 | 6 | 1 | 16,9 | 23,6 | 23,6 | 23,6 | 0,83 / – |
| at_goal | ray | 14 | 2 | 20,8 | 10,9 | 10,9 | 23,0 | 0,32 / 0,82 |
| at_end | lora1 | 6 | 1 | 15,6 | 23,4 | 23,4 | 23,4 | 0,94 / – |
| at_end | lora3 | 6 | 1 | 16,7 | 23,4 | 23,4 | 23,4 | 0,83 / – |
| at_end | ray | 14 | 2 | 26,7 | 5,0 | 5,0 | 18,8 | 0,13 / 0,77 |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (13 grup; eşiği geçenlerin oranı 0,54)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 7 | 3 | 0 | 3 | 1,00 | 0,70 | 0,77 |
| her zaman uyar | 7 | 6 | 0 | 0 | 1,00 | 0,54 | 0,54 |
| kural türü benzerse uyar | 5 | 2 | 2 | 4 | 0,71 | 0,71 | 0,69 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (9 grup; eşiği geçenlerin oranı 0,44)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 4 | 3 | 0 | 2 | 1,00 | 0,57 | 0,67 |
| her zaman uyar | 4 | 5 | 0 | 0 | 1,00 | 0,44 | 0,44 |
| kural türü benzerse uyar | 2 | 1 | 2 | 4 | 0,50 | 0,67 | 0,67 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (13 grup; eşiği geçenlerin oranı 0,46)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 5 | 0 | 1 | 7 | 0,83 | 1,00 | 0,92 |
| her zaman uyar | 6 | 7 | 0 | 0 | 1,00 | 0,46 | 0,46 |
| kural türü benzerse uyar | 5 | 2 | 1 | 5 | 0,83 | 0,71 | 0,77 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (9 grup; eşiği geçenlerin oranı 0,33)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 2 | 0 | 1 | 6 | 0,67 | 1,00 | 0,89 |
| her zaman uyar | 3 | 6 | 0 | 0 | 1,00 | 0,33 | 0,33 |
| kural türü benzerse uyar | 2 | 1 | 1 | 5 | 0,67 | 0,67 | 0,78 |

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (13 grup; eşiği geçenlerin oranı 0,54)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 7 | 2 | 0 | 4 | 1,00 | 0,78 | 0,85 |
| her zaman uyar | 7 | 6 | 0 | 0 | 1,00 | 0,54 | 0,54 |
| kural türü benzerse uyar | 5 | 2 | 2 | 4 | 0,71 | 0,71 | 0,69 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (9 grup; eşiği geçenlerin oranı 0,44)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 4 | 2 | 0 | 3 | 1,00 | 0,67 | 0,78 |
| her zaman uyar | 4 | 5 | 0 | 0 | 1,00 | 0,44 | 0,44 |
| kural türü benzerse uyar | 2 | 1 | 2 | 4 | 0,50 | 0,67 | 0,67 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (13 grup; eşiği geçenlerin oranı 0,46)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 5 | 0 | 1 | 7 | 0,83 | 1,00 | 0,92 |
| her zaman uyar | 6 | 7 | 0 | 0 | 1,00 | 0,46 | 0,46 |
| kural türü benzerse uyar | 5 | 2 | 1 | 5 | 0,83 | 0,71 | 0,77 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (9 grup; eşiği geçenlerin oranı 0,33)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 2 | 0 | 1 | 6 | 0,67 | 1,00 | 0,89 |
| her zaman uyar | 3 | 6 | 0 | 0 | 1,00 | 0,33 | 0,33 |
| kural türü benzerse uyar | 2 | 1 | 1 | 5 | 0,67 | 0,67 | 0,78 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | 1 | 1 | 1 | 5 | 36 | 39 | 28 | 10 | 1 | 0 | 1 | 0,75 |
| dil-gercek:ilgisiz | 2 | 3 | 2 | 7 | 2 | 3 | 2 | 1 | 0 | 0 | 0 | – |
| dil:benzer | 2 | 2 | 2 | 12 | 19 | 29 | 29 | 20 | 2 | 0 | 1 | 0,22 |
| dil:ilgisiz | 2 | 3 | 2 | 10 | 6 | 9 | 5 | 1 | 1 | 1 | 1 | 1,04 |
| gercek | 2 | 2 | 2 | 1 | 20 | 37 | 29 | 18 | 2 | 0 | 2 | 0,52 |
| kardes | 2 | 2 | 2 | 13 | 39 | 76 | 69 | 76 | 2 | 0 | 0 | −0,00 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | Qwen3 | 1 | 1 | 5 | 36 | 39 | 28 | 10 | 1 | 0 | 1 | 0,75 |
| dil-gercek:ilgisiz | Qwen3 | 2 | 1 | 5 | 4 | 5 | 2 | 1 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | turkish-gpt2 | 1 | 1 | 11 | −1 | 0 | 1 | 1 | 0 | 0 | 0 | – |
| dil:benzer | Qwen3 | 1 | 1 | 2 | 35 | 37 | 36 | 18 | 1 | 0 | 1 | 0,51 |
| dil:benzer | turkish-gpt2 | 1 | 1 | 22 | 2 | 21 | 22 | 22 | 1 | 0 | 0 | −0,07 |
| dil:ilgisiz | Qwen3 | 2 | 1 | 11 | 8 | 10 | 6 | 0 | 1 | 1 | 1 | 1,04 |
| dil:ilgisiz | turkish-gpt2 | 1 | 1 | 8 | 1 | 6 | 5 | 3 | 0 | 0 | 0 | – |
| gercek | Qwen3 | 1 | 1 | 1 | 38 | 43 | 43 | 21 | 1 | 0 | 1 | 0,51 |
| gercek | turkish-gpt2 | 1 | 1 | 0 | 1 | 30 | 16 | 14 | 1 | 0 | 1 | 0,53 |
| kardes | Qwen3 | 1 | 1 | 11 | 40 | 70 | 58 | 71 | 1 | 0 | 0 | −0,00 |
| kardes | turkish-gpt2 | 1 | 1 | 16 | 38 | 81 | 79 | 82 | 1 | 0 | 0 | −0,00 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 1 | 0,91 | 0,83 | 0,91 | 0,59 | 0,14 |
| dil-gercek:ilgisiz | 3 | 0,94 | 0,03 | 0,05 | 0,04 | 0,01 |
| dil:benzer | 2 | 0,78 | 0,44 | 0,78 | 0,77 | 0,60 |
| dil:ilgisiz | 3 | 0,90 | 0,13 | 0,16 | 0,16 | 0,05 |
| gercek | 2 | 0,99 | 0,41 | 0,63 | 0,52 | 0,35 |
| kardes | 2 | 0,74 | 1,07 | 2,05 | 1,87 | 2,05 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 1 | 1 / 1 | 35,7 (tek küme) · (tek küme) | 39,4 (tek küme) · (tek küme) | 9,9 (tek küme) · (tek küme) | 29,4 (tek küme) · (tek küme) |
| dil-gercek:ilgisiz | 3 | 2 / 2 | 2,5 [−1,2; 4,3] · [−1,2; 4,3] | 3,2 [0,3; 4,7] · [0,3; 4,7] | 0,6 [0,5; 0,8] · [0,5; 0,8] | 2,6 [−0,6; 4,2] · [−0,6; 4,2] |
| dil:benzer | 2 | 2 / 2 | 18,7 [2,4; 34,9] · [2,4; 34,9] | 28,9 [20,9; 37,0] · [20,9; 37,0] | 20,3 [18,2; 22,3] · [18,2; 22,3] | 8,6 [−1,5; 18,8] · [−1,5; 18,8] |
| dil:ilgisiz | 3 | 2 / 2 | 5,6 [1,0; 7,9] · [1,0; 7,9] | 8,5 [5,8; 9,9] · [5,8; 9,9] | 1,2 [0,3; 3,1] · [0,3; 3,1] | 7,3 [2,8; 9,6] · [2,8; 9,6] |
| gercek | 2 | 2 / 2 | 19,8 [1,2; 38,3] · [1,2; 38,3] | 36,7 [29,9; 43,4] · [29,9; 43,4] | 17,8 [14,2; 21,4] · [14,2; 21,4] | 18,9 [15,7; 22,0] · [15,7; 22,0] |
| kardes | 2 | 2 / 2 | 39,3 [38,2; 40,4] · [38,2; 40,4] | 75,8 [70,3; 81,2] · [70,3; 81,2] | 76,1 [70,7; 81,5] · [70,7; 81,5] | −0,3 [−0,3; −0,3] · [−0,3; −0,3] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 2 / 3 | 13,1 [1,4; 27,1] · [1,4; 27,1] | 20,4 [15,0; 27,1] · [15,0; 27,1] | 19,1 [17,9; 19,3] · [17,9; 19,3] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 1 / 3 | 33,2 [31,4; 33,2] · [31,4; 33,2] | 36,2 [34,7; 36,2] · [34,7; 36,2] | 9,3 [9,3; 9,4] · [9,3; 9,4] |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | 11,7 | 0,688 (7) | 0,013 | 53 | 0,063 | 0,009 | 1: 0,00 · 3: 0,02 · 5: 0,26 · 7: 0,69 · 10: 0,32 · 15: 0,06 · 20: 0,04 · 30: 0,04 · 40: 0,03 · 60: 0,02 · 80: 0,02 · 160: 0,01 |
| turkish-gpt2 · tr_harmony [plural] · ters | 6,8 | 0,344 (10) | 0,007 | 50 | 0,224 | 0,022 | 1: 0,00 · 3: 0,00 · 5: 0,03 · 7: 0,14 · 10: 0,34 · 15: 0,17 · 20: 0,07 · 30: 0,04 · 40: 0,03 · 60: 0,02 · 80: 0,01 · 160: 0,01 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | Tesla T4 · 32 | 42 | 22 | 45 | – | 205 | 141 | 13 |
| turkish-gpt2 · tr_harmony [plural] · ters | arm · 32 | 10 | 6 | 11 | – | 48 | 34 | 3 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
