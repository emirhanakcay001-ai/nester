# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 24 | 3 | 3 | 0,3 | 0,9 | 0,9 | 0,3 | 0,92 / 0,23 |
| ters | lora1 | 0,50 | 24 | 3 | 3 | 1,7 | 2,1 | 1,9 | 0,5 | 0,93 / 0,10 |
| ters | lora1 | 0,75 | 24 | 3 | 3 | 5,0 | 4,8 | 3,6 | 0,6 | 0,87 / 0,36 |
| ters | lora1 | 1,00 | 6 | 1 | 1 | 0,9 | 8,2 | 8,2 | 0,5 | 0,94 / – |
| ters | lora3 | 0,25 | 24 | 3 | 3 | 0,1 | 0,9 | 0,9 | 0,3 | 0,99 / 0,23 |
| ters | lora3 | 0,50 | 24 | 3 | 3 | 0,7 | 2,1 | 1,9 | 0,5 | 0,95 / 0,10 |
| ters | lora3 | 0,75 | 24 | 3 | 3 | 2,3 | 4,8 | 3,6 | 0,6 | 0,92 / 0,36 |
| ters | lora3 | 1,00 | 24 | 3 | 3 | 14,4 | 12,1 | 7,6 | 1,1 | 0,61 / 0,58 |
| ters | ray | 0,25 | 24 | 3 | 3 | 0,4 | 0,9 | 0,9 | 0,3 | 0,75 / 0,23 |
| ters | ray | 0,50 | 24 | 3 | 3 | 1,2 | 2,1 | 1,9 | 0,5 | 0,82 / 0,10 |
| ters | ray | 0,75 | 24 | 3 | 3 | 4,1 | 4,8 | 3,6 | 0,6 | 0,67 / 0,36 |
| ters | ray | 1,00 | 24 | 3 | 3 | 11,9 | 12,1 | 7,6 | 1,1 | 0,58 / 0,58 |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | 80 | 2,37 | 2,04 | kardes 40 → 58 → 55 → 47; dil:hu_harmony 29 → 27 → 30 → 12; gercek:hu_harmony 25 → 26 → 19 → 5; dil:en_number −1 → 2 → 2 → 0; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 13 → 14 → 7 → 1; gercek:es_gender 7 → 6 → 4 → 1; gercek 32 → 35 → 35 → 6 |
| mGPT | tr_harmony [plural] | 67 | 2,17 | 3,76 | kardes 36 → 83 → 72 → 81; dil:hu_harmony 14 → 22 → 24 → 9; gercek:hu_harmony 3 → 4 → 3 → 0; dil:fi_harmony 19 → 22 → 14 → 5; gercek:fi_harmony 6 → 7 → 5 → 1; dil:en_number 0 → 1 → 2 → 0; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 4 → 7 → 7 → 2; gercek:es_gender 0 → 0 → 0 → 0; gercek 12 → 15 → 11 → 1 |
| turkish-gpt2 | tr_harmony [plural] | 120 | 3,17 | 3,37 | kardes 39 → 78 → 78 → 76; dil:hu_harmony 3 → 19 → 19 → 15; gercek:hu_harmony 3 → 17 → 17 → 13; dil:en_number 1 → 2 → 3 → 2; gercek:en_number −1 → 1 → −3 → 0; gercek 2 → 12 → 8 → 1 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 23 | 3 | 3 | 0,12 | 0,17 | 0,10 | 0,47 | 0,02 | −0,11 | 0,92 / 0,78 | 0,76 / 0,42 |
| ters | lora1@0.25 | pay | başka dil | 17 | 3 | 3 | 0,13 | 0,18 | 0,11 | 0,35 | 0,02 | −0,12 | 0,84 / 0,74 | 0,59 / −0,05 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,4 | 8,5 | 5,7 | 12,5 | 1,1 | −2,7 | 0,84 / 0,59 | 0,84 / 0,28 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,1 | 8,2 | 5,5 | 7,5 | 0,9 | −2,3 | 0,70 / 0,42 | 0,66 / −0,46 |
| ters | lora1@0.5 | pay | hepsi | 23 | 3 | 3 | 0,10 | 0,17 | 0,10 | 0,47 | 0,02 | −0,08 | 0,94 / 0,78 | 0,85 / 0,42 |
| ters | lora1@0.5 | pay | başka dil | 17 | 3 | 3 | 0,11 | 0,18 | 0,10 | 0,35 | 0,02 | −0,09 | 0,88 / 0,74 | 0,72 / −0,05 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 23 | 3 | 3 | 3,7 | 8,5 | 5,5 | 12,5 | 1,1 | −1,9 | 0,86 / 0,59 | 0,88 / 0,28 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 17 | 3 | 3 | 3,5 | 8,2 | 5,2 | 7,5 | 0,9 | −1,5 | 0,73 / 0,42 | 0,74 / −0,46 |
| ters | lora1@0.75 | pay | hepsi | 23 | 3 | 3 | 0,07 | 0,17 | 0,09 | 0,47 | 0,02 | −0,02 | 0,92 / 0,78 | 0,93 / 0,42 |
| ters | lora1@0.75 | pay | başka dil | 17 | 3 | 3 | 0,08 | 0,18 | 0,10 | 0,35 | 0,02 | −0,02 | 0,84 / 0,74 | 0,87 / −0,05 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 23 | 3 | 3 | 3,6 | 8,5 | 5,4 | 12,5 | 1,1 | 0,4 | 0,85 / 0,59 | 0,89 / 0,28 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 17 | 3 | 3 | 3,3 | 8,2 | 5,1 | 7,5 | 0,9 | 0,6 | 0,72 / 0,42 | 0,79 / −0,46 |
| ters | lora1@lin | pay | hepsi | 23 | 3 | 3 | 0,06 | 0,17 | 0,10 | 0,47 | 0,02 | 0,04 | 0,90 / 0,78 | 0,91 / 0,42 |
| ters | lora1@lin | pay | başka dil | 17 | 3 | 3 | 0,07 | 0,18 | 0,11 | 0,35 | 0,02 | 0,04 | 0,79 / 0,74 | 0,83 / −0,05 |
| ters | lora1@lin | yanlış (puan) | hepsi | 23 | 3 | 3 | 5,8 | 8,5 | 5,4 | 12,5 | 1,1 | 2,9 | 0,83 / 0,59 | 0,73 / 0,28 |
| ters | lora1@lin | yanlış (puan) | başka dil | 17 | 3 | 3 | 5,0 | 8,2 | 5,1 | 7,5 | 0,9 | 2,8 | 0,72 / 0,42 | 0,56 / −0,46 |
| ters | lora1@quad | pay | hepsi | 23 | 3 | 3 | 0,08 | 0,17 | 0,10 | 0,47 | 0,02 | 0,07 | 0,88 / 0,78 | 0,85 / 0,42 |
| ters | lora1@quad | pay | başka dil | 17 | 3 | 3 | 0,09 | 0,18 | 0,11 | 0,35 | 0,02 | 0,08 | 0,77 / 0,74 | 0,72 / −0,05 |
| ters | lora1@quad | yanlış (puan) | hepsi | 23 | 3 | 3 | 6,9 | 8,5 | 5,5 | 12,5 | 1,1 | 4,2 | 0,83 / 0,59 | 0,60 / 0,28 |
| ters | lora1@quad | yanlış (puan) | başka dil | 17 | 3 | 3 | 6,1 | 8,2 | 5,3 | 7,5 | 0,9 | 4,2 | 0,73 / 0,42 | 0,31 / −0,46 |
| ters | lora3@0.25 | pay | hepsi | 23 | 3 | 3 | 0,12 | 0,17 | 0,10 | 0,47 | 0,02 | −0,11 | 0,94 / 0,78 | 0,74 / 0,42 |
| ters | lora3@0.25 | pay | başka dil | 17 | 3 | 3 | 0,13 | 0,18 | 0,11 | 0,35 | 0,02 | −0,12 | 0,88 / 0,74 | 0,57 / −0,05 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,7 | 8,5 | 5,9 | 12,5 | 1,1 | −3,1 | 0,85 / 0,59 | 0,81 / 0,28 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,3 | 8,2 | 5,6 | 7,5 | 0,9 | −2,6 | 0,73 / 0,42 | 0,59 / −0,46 |
| ters | lora3@0.5 | pay | hepsi | 23 | 3 | 3 | 0,11 | 0,17 | 0,10 | 0,47 | 0,02 | −0,09 | 0,94 / 0,78 | 0,82 / 0,42 |
| ters | lora3@0.5 | pay | başka dil | 17 | 3 | 3 | 0,11 | 0,18 | 0,10 | 0,35 | 0,02 | −0,09 | 0,89 / 0,74 | 0,69 / −0,05 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,1 | 8,5 | 5,6 | 12,5 | 1,1 | −2,1 | 0,84 / 0,59 | 0,86 / 0,28 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 17 | 3 | 3 | 3,8 | 8,2 | 5,4 | 7,5 | 0,9 | −1,8 | 0,70 / 0,42 | 0,69 / −0,46 |
| ters | lora3@0.75 | pay | hepsi | 23 | 3 | 3 | 0,07 | 0,17 | 0,09 | 0,47 | 0,02 | −0,03 | 0,94 / 0,78 | 0,92 / 0,42 |
| ters | lora3@0.75 | pay | başka dil | 17 | 3 | 3 | 0,08 | 0,18 | 0,10 | 0,35 | 0,02 | −0,03 | 0,88 / 0,74 | 0,85 / −0,05 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 23 | 3 | 3 | 3,1 | 8,5 | 5,4 | 12,5 | 1,1 | −0,3 | 0,88 / 0,59 | 0,91 / 0,28 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 17 | 3 | 3 | 2,8 | 8,2 | 5,2 | 7,5 | 0,9 | 0,1 | 0,77 / 0,42 | 0,81 / −0,46 |
| ters | lora3@lin | pay | hepsi | 23 | 3 | 3 | 0,06 | 0,17 | 0,09 | 0,47 | 0,02 | 0,02 | 0,92 / 0,78 | 0,94 / 0,42 |
| ters | lora3@lin | pay | başka dil | 17 | 3 | 3 | 0,07 | 0,18 | 0,10 | 0,35 | 0,02 | 0,03 | 0,82 / 0,74 | 0,87 / −0,05 |
| ters | lora3@lin | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,8 | 8,5 | 5,4 | 12,5 | 1,1 | 2,0 | 0,84 / 0,59 | 0,83 / 0,28 |
| ters | lora3@lin | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,3 | 8,2 | 5,1 | 7,5 | 0,9 | 2,2 | 0,72 / 0,42 | 0,69 / −0,46 |
| ters | lora3@quad | pay | hepsi | 23 | 3 | 3 | 0,06 | 0,17 | 0,10 | 0,47 | 0,02 | 0,05 | 0,91 / 0,78 | 0,91 / 0,42 |
| ters | lora3@quad | pay | başka dil | 17 | 3 | 3 | 0,07 | 0,18 | 0,11 | 0,35 | 0,02 | 0,06 | 0,83 / 0,74 | 0,82 / −0,05 |
| ters | lora3@quad | yanlış (puan) | hepsi | 23 | 3 | 3 | 6,0 | 8,5 | 5,5 | 12,5 | 1,1 | 3,4 | 0,84 / 0,59 | 0,71 / 0,28 |
| ters | lora3@quad | yanlış (puan) | başka dil | 17 | 3 | 3 | 5,2 | 8,2 | 5,2 | 7,5 | 0,9 | 3,5 | 0,74 / 0,42 | 0,51 / −0,46 |
| ters | ray@0.25 | pay | hepsi | 23 | 3 | 3 | 0,14 | 0,17 | 0,11 | 0,47 | 0,02 | −0,05 | 0,74 / 0,78 | 0,64 / 0,42 |
| ters | ray@0.25 | pay | başka dil | 17 | 3 | 3 | 0,16 | 0,18 | 0,12 | 0,35 | 0,02 | −0,03 | 0,56 / 0,74 | 0,35 / −0,05 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,5 | 8,5 | 5,4 | 12,5 | 1,1 | −1,0 | 0,74 / 0,59 | 0,83 / 0,28 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,0 | 8,2 | 5,3 | 7,5 | 0,9 | −0,5 | 0,53 / 0,42 | 0,63 / −0,46 |
| ters | ray@0.5 | pay | hepsi | 23 | 3 | 3 | 0,13 | 0,17 | 0,11 | 0,47 | 0,02 | −0,02 | 0,76 / 0,78 | 0,66 / 0,42 |
| ters | ray@0.5 | pay | başka dil | 17 | 3 | 3 | 0,15 | 0,18 | 0,12 | 0,35 | 0,02 | −0,01 | 0,61 / 0,74 | 0,35 / −0,05 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,7 | 8,5 | 5,1 | 12,5 | 1,1 | −0,1 | 0,75 / 0,59 | 0,80 / 0,28 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,1 | 8,2 | 5,0 | 7,5 | 0,9 | 0,3 | 0,54 / 0,42 | 0,61 / −0,46 |
| ters | ray@0.75 | pay | hepsi | 23 | 3 | 3 | 0,12 | 0,17 | 0,11 | 0,47 | 0,02 | 0,02 | 0,76 / 0,78 | 0,64 / 0,42 |
| ters | ray@0.75 | pay | başka dil | 17 | 3 | 3 | 0,14 | 0,18 | 0,12 | 0,35 | 0,02 | 0,04 | 0,60 / 0,74 | 0,27 / −0,05 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 23 | 3 | 3 | 5,7 | 8,5 | 4,7 | 12,5 | 1,1 | 1,8 | 0,79 / 0,59 | 0,70 / 0,28 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 17 | 3 | 3 | 5,3 | 8,2 | 4,7 | 7,5 | 0,9 | 2,4 | 0,66 / 0,42 | 0,37 / −0,46 |
| ters | ray@lin | pay | hepsi | 23 | 3 | 3 | 0,13 | 0,17 | 0,11 | 0,47 | 0,02 | 0,07 | 0,77 / 0,78 | 0,56 / 0,42 |
| ters | ray@lin | pay | başka dil | 17 | 3 | 3 | 0,16 | 0,18 | 0,13 | 0,35 | 0,02 | 0,09 | 0,61 / 0,74 | 0,07 / −0,05 |
| ters | ray@lin | yanlış (puan) | hepsi | 23 | 3 | 3 | 6,7 | 8,5 | 4,8 | 12,5 | 1,1 | 3,5 | 0,77 / 0,59 | 0,55 / 0,28 |
| ters | ray@lin | yanlış (puan) | başka dil | 17 | 3 | 3 | 6,5 | 8,2 | 4,8 | 7,5 | 0,9 | 4,1 | 0,64 / 0,42 | 0,02 / −0,46 |
| ters | ray@quad | pay | hepsi | 23 | 3 | 3 | 0,14 | 0,17 | 0,11 | 0,47 | 0,02 | 0,09 | 0,75 / 0,78 | 0,50 / 0,42 |
| ters | ray@quad | pay | başka dil | 17 | 3 | 3 | 0,17 | 0,18 | 0,13 | 0,35 | 0,02 | 0,12 | 0,60 / 0,74 | −0,06 / −0,05 |
| ters | ray@quad | yanlış (puan) | hepsi | 23 | 3 | 3 | 7,1 | 8,5 | 5,0 | 12,5 | 1,1 | 4,1 | 0,76 / 0,59 | 0,50 / 0,28 |
| ters | ray@quad | yanlış (puan) | başka dil | 17 | 3 | 3 | 7,0 | 8,2 | 5,1 | 7,5 | 0,9 | 4,8 | 0,61 / 0,42 | −0,12 / −0,46 |
| ters | adim1@- | pay | hepsi | 23 | 3 | 3 | 0,14 | 0,17 | 0,10 | 0,47 | 0,02 | −0,13 | 0,92 / 0,78 | 0,70 / 0,42 |
| ters | adim1@- | pay | başka dil | 17 | 3 | 3 | 0,14 | 0,18 | 0,11 | 0,35 | 0,02 | −0,13 | 0,83 / 0,74 | 0,51 / −0,05 |
| ters | adim1@- | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,8 | 8,5 | 5,9 | 12,5 | 1,1 | −3,3 | 0,85 / 0,59 | 0,81 / 0,28 |
| ters | adim1@- | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,3 | 8,2 | 5,6 | 7,5 | 0,9 | −2,7 | 0,72 / 0,42 | 0,61 / −0,46 |
| ters | adim2@- | pay | hepsi | 23 | 3 | 3 | 0,14 | 0,17 | 0,11 | 0,47 | 0,02 | −0,13 | 0,93 / 0,78 | 0,69 / 0,42 |
| ters | adim2@- | pay | başka dil | 17 | 3 | 3 | 0,14 | 0,18 | 0,11 | 0,35 | 0,02 | −0,13 | 0,86 / 0,74 | 0,48 / −0,05 |
| ters | adim2@- | yanlış (puan) | hepsi | 23 | 3 | 3 | 5,1 | 8,5 | 6,0 | 12,5 | 1,1 | −3,4 | 0,84 / 0,59 | 0,78 / 0,28 |
| ters | adim2@- | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,6 | 8,2 | 5,7 | 7,5 | 0,9 | −2,9 | 0,70 / 0,42 | 0,54 / −0,46 |
| ters | adim3@- | pay | hepsi | 23 | 3 | 3 | 0,14 | 0,17 | 0,11 | 0,47 | 0,02 | −0,13 | 0,94 / 0,78 | 0,69 / 0,42 |
| ters | adim3@- | pay | başka dil | 17 | 3 | 3 | 0,14 | 0,18 | 0,11 | 0,35 | 0,02 | −0,13 | 0,89 / 0,74 | 0,50 / −0,05 |
| ters | adim3@- | yanlış (puan) | hepsi | 23 | 3 | 3 | 5,2 | 8,5 | 6,1 | 12,5 | 1,1 | −3,5 | 0,85 / 0,59 | 0,77 / 0,28 |
| ters | adim3@- | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,7 | 8,2 | 5,8 | 7,5 | 0,9 | −3,0 | 0,73 / 0,42 | 0,51 / −0,46 |
| ters | adim5@- | pay | hepsi | 23 | 3 | 3 | 0,13 | 0,17 | 0,11 | 0,47 | 0,02 | −0,12 | 0,95 / 0,78 | 0,71 / 0,42 |
| ters | adim5@- | pay | başka dil | 17 | 3 | 3 | 0,13 | 0,18 | 0,11 | 0,35 | 0,02 | −0,13 | 0,90 / 0,74 | 0,53 / −0,05 |
| ters | adim5@- | yanlış (puan) | hepsi | 23 | 3 | 3 | 5,1 | 8,5 | 6,0 | 12,5 | 1,1 | −3,4 | 0,85 / 0,59 | 0,77 / 0,28 |
| ters | adim5@- | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,6 | 8,2 | 5,7 | 7,5 | 0,9 | −2,9 | 0,73 / 0,42 | 0,52 / −0,46 |
| ters | adim8@- | pay | hepsi | 23 | 3 | 3 | 0,12 | 0,17 | 0,10 | 0,47 | 0,02 | −0,11 | 0,95 / 0,78 | 0,77 / 0,42 |
| ters | adim8@- | pay | başka dil | 17 | 3 | 3 | 0,12 | 0,18 | 0,11 | 0,35 | 0,02 | −0,12 | 0,91 / 0,74 | 0,63 / −0,05 |
| ters | adim8@- | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,6 | 8,5 | 5,8 | 12,5 | 1,1 | −2,9 | 0,84 / 0,59 | 0,82 / 0,28 |
| ters | adim8@- | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,2 | 8,2 | 5,6 | 7,5 | 0,9 | −2,5 | 0,72 / 0,42 | 0,59 / −0,46 |
| ters | prova@0.1 | pay | hepsi | 23 | 3 | 3 | 0,13 | 0,17 | 0,11 | 0,47 | 0,02 | −0,12 | 0,95 / 0,78 | 0,70 / 0,42 |
| ters | prova@0.1 | pay | başka dil | 17 | 3 | 3 | 0,13 | 0,18 | 0,11 | 0,35 | 0,02 | −0,13 | 0,90 / 0,74 | 0,52 / −0,05 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 23 | 3 | 3 | 5,1 | 8,5 | 6,1 | 12,5 | 1,1 | −3,5 | 0,85 / 0,59 | 0,77 / 0,28 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,6 | 8,2 | 5,7 | 7,5 | 0,9 | −2,9 | 0,73 / 0,42 | 0,51 / −0,46 |
| ters | prova@0.25 | pay | hepsi | 23 | 3 | 3 | 0,13 | 0,17 | 0,10 | 0,47 | 0,02 | −0,11 | 0,94 / 0,78 | 0,74 / 0,42 |
| ters | prova@0.25 | pay | başka dil | 17 | 3 | 3 | 0,13 | 0,18 | 0,11 | 0,35 | 0,02 | −0,12 | 0,89 / 0,74 | 0,58 / −0,05 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,8 | 8,5 | 5,9 | 12,5 | 1,1 | −3,1 | 0,85 / 0,59 | 0,80 / 0,28 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 17 | 3 | 3 | 4,4 | 8,2 | 5,7 | 7,5 | 0,9 | −2,7 | 0,73 / 0,42 | 0,55 / −0,46 |
| ters | prova@0.5 | pay | hepsi | 23 | 3 | 3 | 0,11 | 0,17 | 0,10 | 0,47 | 0,02 | −0,09 | 0,95 / 0,78 | 0,82 / 0,42 |
| ters | prova@0.5 | pay | başka dil | 17 | 3 | 3 | 0,11 | 0,18 | 0,10 | 0,35 | 0,02 | −0,10 | 0,91 / 0,74 | 0,70 / −0,05 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 23 | 3 | 3 | 4,0 | 8,5 | 5,7 | 12,5 | 1,1 | −2,3 | 0,87 / 0,59 | 0,85 / 0,28 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 17 | 3 | 3 | 3,8 | 8,2 | 5,5 | 7,5 | 0,9 | −2,0 | 0,75 / 0,42 | 0,67 / −0,46 |
| ters | prova@0.75 | pay | hepsi | 23 | 3 | 3 | 0,07 | 0,17 | 0,09 | 0,47 | 0,02 | −0,06 | 0,99 / 0,78 | 0,92 / 0,42 |
| ters | prova@0.75 | pay | başka dil | 17 | 3 | 3 | 0,07 | 0,18 | 0,10 | 0,35 | 0,02 | −0,07 | 0,98 / 0,74 | 0,86 / −0,05 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 23 | 3 | 3 | 3,2 | 8,5 | 5,5 | 12,5 | 1,1 | −0,9 | 0,91 / 0,59 | 0,90 / 0,28 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 17 | 3 | 3 | 3,1 | 8,2 | 5,4 | 7,5 | 0,9 | −0,7 | 0,83 / 0,42 | 0,79 / −0,46 |
| ters | prova@0.9 | pay | hepsi | 10 | 1 | 1 | 0,04 | 0,44 | 0,23 | 0,44 | 0,01 | −0,02 | 0,95 / – | 0,96 / −2,76 |
| ters | prova@0.9 | pay | başka dil | 8 | 1 | 1 | 0,05 | 0,35 | 0,19 | 0,35 | 0,01 | −0,04 | 0,93 / – | 0,92 / −3,16 |
| ters | prova@0.9 | yanlış (puan) | hepsi | 10 | 1 | 1 | 4,0 | 9,5 | 4,6 | 9,5 | 1,0 | 1,2 | 0,81 / – | 0,78 / −0,75 |
| ters | prova@0.9 | yanlış (puan) | başka dil | 8 | 1 | 1 | 3,7 | 5,9 | 3,4 | 5,9 | 0,8 | 0,2 | 0,68 / – | 0,43 / −0,73 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 10 | 1 | 0,13 | 0,64 | 0,98 | 3,4 | 0,80 |
| ilk 1 adım | 1,0 | 10 | 1 | 0,19 | 0,31 | 0,95 | 4,3 | 0,70 |
| ilk 2 adım | 2,0 | 10 | 1 | 0,19 | 0,29 | 0,98 | 4,5 | 0,68 |
| ilk 3 adım | 3,0 | 10 | 1 | 0,18 | 0,35 | 0,98 | 4,4 | 0,69 |
| ilk 5 adım | 5,0 | 10 | 1 | 0,17 | 0,42 | 0,99 | 4,2 | 0,70 |
| ilk 8 adım | 8,0 | 10 | 1 | 0,15 | 0,56 | 0,99 | 3,8 | 0,74 |
| prova: doz 0,1 olana kadar | 4,4 | 10 | 1 | 0,18 | 0,39 | 0,99 | 4,3 | 0,69 |
| prova: doz 0,25 olana kadar | 7,4 | 10 | 1 | 0,16 | 0,48 | 0,99 | 4,1 | 0,72 |
| prova: doz 0,5 olana kadar | 11,3 | 10 | 1 | 0,14 | 0,63 | 0,99 | 3,6 | 0,76 |
| prova: doz 0,75 olana kadar | 14,0 | 10 | 1 | 0,09 | 0,84 | 0,96 | 2,9 | 0,83 |
| prova: doz 0,9 olana kadar | 15,0 | 10 | 1 | 0,04 | 0,96 | 0,95 | 4,0 | 0,78 |

Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası 0,44, yanlış hatası 9,5 puan; 'değişmez' yanlış hatası 9,5 puan; tohum tavanı pay 0,01, yanlış 1,0 puan. Tam düzeltme 480 adımdır. Dokunulan biçimde kural ortalama 36,7. adımda siliniyor (en erken 30, en geç 40; ölçülen adımlarla): kısa prova o ana birkaç adım kala biter.

## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay

| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |
|---|---|---|---|---|---|---|---|
| lora1@0.25 | 23 | 3 | 3 | 0,12 / 0,10 / 0,17 | 0,76 / 0,83 / 0,42 | 4,5 / 4,2 / 8,5 / 12,5 | 0,84 / 0,85 / 0,28 |
| lora1@0.5 | 23 | 3 | 3 | 0,10 / 0,08 / 0,17 | 0,85 / 0,87 / 0,42 | 3,8 / 4,4 / 8,5 / 12,5 | 0,88 / 0,85 / 0,28 |
| lora1@0.75 | 23 | 3 | 3 | 0,07 / 0,08 / 0,17 | 0,93 / 0,88 / 0,42 | 3,5 / 4,0 / 8,5 / 12,5 | 0,89 / 0,86 / 0,28 |
| lora1@lin | 23 | 3 | 3 | 0,06 / 0,09 / 0,17 | 0,91 / 0,86 / 0,42 | 5,7 / 4,9 / 8,5 / 12,5 | 0,74 / 0,80 / 0,28 |
| lora1@quad | 23 | 3 | 3 | 0,08 / 0,10 / 0,17 | 0,85 / 0,84 / 0,42 | 7,0 / 5,7 / 8,5 / 12,5 | 0,56 / 0,67 / 0,28 |
| lora3@0.25 | 23 | 3 | 3 | 0,12 / 0,10 / 0,17 | 0,74 / 0,87 / 0,42 | 4,8 / 4,3 / 8,5 / 12,5 | 0,81 / 0,85 / 0,28 |
| lora3@0.5 | 23 | 3 | 3 | 0,11 / 0,10 / 0,17 | 0,82 / 0,86 / 0,42 | 4,1 / 4,4 / 8,5 / 12,5 | 0,86 / 0,83 / 0,28 |
| lora3@0.75 | 23 | 3 | 3 | 0,07 / 0,08 / 0,17 | 0,92 / 0,88 / 0,42 | 3,2 / 4,3 / 8,5 / 12,5 | 0,91 / 0,84 / 0,28 |
| lora3@lin | 23 | 3 | 3 | 0,06 / 0,08 / 0,17 | 0,94 / 0,88 / 0,42 | 4,6 / 4,2 / 8,5 / 12,5 | 0,84 / 0,85 / 0,28 |
| lora3@quad | 23 | 3 | 3 | 0,06 / 0,09 / 0,17 | 0,91 / 0,87 / 0,42 | 5,8 / 4,6 / 8,5 / 12,5 | 0,73 / 0,82 / 0,28 |
| ray@0.25 | 23 | 3 | 3 | 0,14 / 0,19 / 0,17 | 0,64 / 0,20 / 0,42 | 4,4 / 7,5 / 8,5 / 12,5 | 0,82 / 0,51 / 0,28 |
| ray@0.5 | 23 | 3 | 3 | 0,13 / 0,18 / 0,17 | 0,66 / 0,24 / 0,42 | 4,4 / 7,2 / 8,5 / 12,5 | 0,81 / 0,53 / 0,28 |
| ray@0.75 | 23 | 3 | 3 | 0,12 / 0,17 / 0,17 | 0,64 / 0,28 / 0,42 | 5,7 / 7,4 / 8,5 / 12,5 | 0,71 / 0,50 / 0,28 |
| ray@lin | 23 | 3 | 3 | 0,13 / 0,19 / 0,17 | 0,56 / 0,26 / 0,42 | 6,8 / 8,4 / 8,5 / 12,5 | 0,53 / 0,36 / 0,28 |
| ray@quad | 23 | 3 | 3 | 0,14 / 0,19 / 0,17 | 0,50 / 0,25 / 0,42 | 7,2 / 8,5 / 8,5 / 12,5 | 0,50 / 0,33 / 0,28 |
| adim1@- | 23 | 3 | 3 | 0,14 / 0,10 / 0,17 | 0,70 / 0,82 / 0,42 | 5,0 / 4,1 / 8,5 / 12,5 | 0,80 / 0,85 / 0,28 |
| adim2@- | 23 | 3 | 3 | 0,14 / 0,11 / 0,17 | 0,69 / 0,80 / 0,42 | 5,2 / 4,3 / 8,5 / 12,5 | 0,77 / 0,84 / 0,28 |
| adim3@- | 23 | 3 | 3 | 0,14 / 0,09 / 0,17 | 0,69 / 0,88 / 0,42 | 5,2 / 4,1 / 8,5 / 12,5 | 0,76 / 0,86 / 0,28 |
| adim5@- | 23 | 3 | 3 | 0,13 / 0,08 / 0,17 | 0,71 / 0,91 / 0,42 | 5,1 / 4,0 / 8,5 / 12,5 | 0,77 / 0,87 / 0,28 |
| adim8@- | 23 | 3 | 3 | 0,12 / 0,07 / 0,17 | 0,77 / 0,94 / 0,42 | 4,7 / 4,0 / 8,5 / 12,5 | 0,81 / 0,87 / 0,28 |
| prova@0.1 | 23 | 3 | 3 | 0,13 / 0,09 / 0,17 | 0,70 / 0,90 / 0,42 | 5,2 / 4,1 / 8,5 / 12,5 | 0,76 / 0,86 / 0,28 |
| prova@0.25 | 23 | 3 | 3 | 0,13 / 0,08 / 0,17 | 0,74 / 0,92 / 0,42 | 4,9 / 4,1 / 8,5 / 12,5 | 0,79 / 0,86 / 0,28 |
| prova@0.5 | 23 | 3 | 3 | 0,11 / 0,07 / 0,17 | 0,82 / 0,93 / 0,42 | 4,1 / 4,2 / 8,5 / 12,5 | 0,85 / 0,85 / 0,28 |
| prova@0.75 | 23 | 3 | 3 | 0,07 / 0,05 / 0,17 | 0,92 / 0,97 / 0,42 | 3,2 / 4,1 / 8,5 / 12,5 | 0,90 / 0,86 / 0,28 |

## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)

| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lora1@0.25 | end_wrong | 20 | 3 | 3 | 3,7 | 2,0 | 2,6 | 3,0 | 2,5 | 0,82 / 0,44 | 0,26 / 0,34 |
| lora1@0.25 | peak_wrong | 20 | 3 | 3 | 6,2 | 3,4 | 7,9 | 11,8 | 6,0 | 0,88 / 0,54 | 0,83 / 0,05 |
| lora1@0.25 | end_received | 20 | 3 | 3 | 0,17 | 0,14 | 0,09 | 0,16 | 0,18 | 0,41 / 0,65 | 0,07 / 0,51 |
| lora1@0.25 | peak_received | 20 | 3 | 3 | 0,19 | 0,17 | 0,17 | 0,39 | 0,30 | 0,72 / 0,68 | 0,49 / 0,43 |
| lora1@0.5 | end_wrong | 20 | 3 | 3 | 4,6 | 2,2 | 2,6 | 3,0 | 3,2 | 0,72 / 0,44 | 0,20 / 0,34 |
| lora1@0.5 | peak_wrong | 20 | 3 | 3 | 5,3 | 3,4 | 7,9 | 11,8 | 6,0 | 0,89 / 0,54 | 0,83 / 0,05 |
| lora1@0.5 | end_received | 20 | 3 | 3 | 0,19 | 0,13 | 0,09 | 0,16 | 0,18 | 0,50 / 0,65 | 0,10 / 0,51 |
| lora1@0.5 | peak_received | 20 | 3 | 3 | 0,17 | 0,18 | 0,17 | 0,39 | 0,29 | 0,77 / 0,68 | 0,47 / 0,43 |
| lora1@0.75 | end_wrong | 20 | 3 | 3 | 7,1 | 2,6 | 2,6 | 3,0 | 4,0 | 0,67 / 0,44 | 0,04 / 0,34 |
| lora1@0.75 | peak_wrong | 20 | 3 | 3 | 3,6 | 3,9 | 7,9 | 11,8 | 7,4 | 0,86 / 0,54 | 0,77 / 0,05 |
| lora1@0.75 | end_received | 20 | 3 | 3 | 0,26 | 0,12 | 0,09 | 0,16 | 0,24 | 0,40 / 0,65 | 0,02 / 0,51 |
| lora1@0.75 | peak_received | 20 | 3 | 3 | 0,13 | 0,19 | 0,17 | 0,39 | 0,27 | 0,68 / 0,68 | 0,35 / 0,43 |
| lora1@lin | end_wrong | 20 | 3 | 3 | 10,0 | 2,4 | 2,6 | 3,0 | 2,9 | 0,53 / 0,44 | 0,08 / 0,34 |
| lora1@lin | peak_wrong | 20 | 3 | 3 | 5,1 | 6,1 | 7,9 | 11,8 | 10,3 | 0,76 / 0,54 | 0,49 / 0,05 |
| lora1@lin | end_received | 20 | 3 | 3 | 0,33 | 0,13 | 0,09 | 0,16 | 0,23 | 0,41 / 0,65 | 0,02 / 0,51 |
| lora1@lin | peak_received | 20 | 3 | 3 | 0,14 | 0,20 | 0,17 | 0,39 | 0,35 | 0,66 / 0,68 | 0,32 / 0,43 |
| lora1@quad | end_wrong | 20 | 3 | 3 | 11,5 | 2,7 | 2,6 | 3,0 | 4,7 | 0,42 / 0,44 | −0,04 / 0,34 |
| lora1@quad | peak_wrong | 20 | 3 | 3 | 6,2 | 6,1 | 7,9 | 11,8 | 11,0 | 0,75 / 0,54 | 0,51 / 0,05 |
| lora1@quad | end_received | 20 | 3 | 3 | 0,37 | 0,13 | 0,09 | 0,16 | 0,20 | 0,33 / 0,65 | 0,09 / 0,51 |
| lora1@quad | peak_received | 20 | 3 | 3 | 0,16 | 0,20 | 0,17 | 0,39 | 0,30 | 0,55 / 0,68 | 0,36 / 0,43 |
| lora3@0.25 | end_wrong | 20 | 3 | 3 | 3,3 | 1,6 | 2,6 | 3,0 | 1,8 | 0,87 / 0,44 | 0,48 / 0,34 |
| lora3@0.25 | peak_wrong | 20 | 3 | 3 | 6,5 | 3,8 | 7,9 | 11,8 | 5,6 | 0,89 / 0,54 | 0,82 / 0,05 |
| lora3@0.25 | end_received | 20 | 3 | 3 | 0,16 | 0,13 | 0,09 | 0,16 | 0,18 | 0,55 / 0,65 | 0,06 / 0,51 |
| lora3@0.25 | peak_received | 20 | 3 | 3 | 0,19 | 0,15 | 0,17 | 0,39 | 0,26 | 0,83 / 0,68 | 0,65 / 0,43 |
| lora3@0.5 | end_wrong | 20 | 3 | 3 | 4,3 | 1,6 | 2,6 | 3,0 | 1,3 | 0,80 / 0,44 | 0,45 / 0,34 |
| lora3@0.5 | peak_wrong | 20 | 3 | 3 | 5,7 | 3,8 | 7,9 | 11,8 | 6,7 | 0,87 / 0,54 | 0,80 / 0,05 |
| lora3@0.5 | end_received | 20 | 3 | 3 | 0,19 | 0,13 | 0,09 | 0,16 | 0,18 | 0,46 / 0,65 | 0,11 / 0,51 |
| lora3@0.5 | peak_received | 20 | 3 | 3 | 0,17 | 0,15 | 0,17 | 0,39 | 0,27 | 0,83 / 0,68 | 0,63 / 0,43 |
| lora3@0.75 | end_wrong | 20 | 3 | 3 | 6,4 | 2,7 | 2,6 | 3,0 | 4,3 | 0,69 / 0,44 | −0,05 / 0,34 |
| lora3@0.75 | peak_wrong | 20 | 3 | 3 | 3,8 | 3,6 | 7,9 | 11,8 | 6,7 | 0,91 / 0,54 | 0,80 / 0,05 |
| lora3@0.75 | end_received | 20 | 3 | 3 | 0,25 | 0,14 | 0,09 | 0,16 | 0,23 | 0,45 / 0,65 | −0,03 / 0,51 |
| lora3@0.75 | peak_received | 20 | 3 | 3 | 0,14 | 0,18 | 0,17 | 0,39 | 0,27 | 0,70 / 0,68 | 0,36 / 0,43 |
| lora3@lin | end_wrong | 20 | 3 | 3 | 9,0 | 2,7 | 2,6 | 3,0 | 4,6 | 0,57 / 0,44 | −0,07 / 0,34 |
| lora3@lin | peak_wrong | 20 | 3 | 3 | 4,0 | 5,5 | 7,9 | 11,8 | 8,1 | 0,80 / 0,54 | 0,56 / 0,05 |
| lora3@lin | end_received | 20 | 3 | 3 | 0,31 | 0,12 | 0,09 | 0,16 | 0,20 | 0,37 / 0,65 | 0,11 / 0,51 |
| lora3@lin | peak_received | 20 | 3 | 3 | 0,13 | 0,19 | 0,17 | 0,39 | 0,30 | 0,65 / 0,68 | 0,38 / 0,43 |
| lora3@quad | end_wrong | 20 | 3 | 3 | 10,6 | 3,0 | 2,6 | 3,0 | 4,5 | 0,55 / 0,44 | −0,11 / 0,34 |
| lora3@quad | peak_wrong | 20 | 3 | 3 | 5,1 | 5,4 | 7,9 | 11,8 | 8,4 | 0,80 / 0,54 | 0,56 / 0,05 |
| lora3@quad | end_received | 20 | 3 | 3 | 0,35 | 0,13 | 0,09 | 0,16 | 0,20 | 0,37 / 0,65 | 0,09 / 0,51 |
| lora3@quad | peak_received | 20 | 3 | 3 | 0,14 | 0,20 | 0,17 | 0,39 | 0,31 | 0,58 / 0,68 | 0,33 / 0,43 |
| ray@0.25 | end_wrong | 20 | 3 | 3 | 5,8 | 2,9 | 2,6 | 3,0 | 5,6 | 0,65 / 0,44 | −0,26 / 0,34 |
| ray@0.25 | peak_wrong | 20 | 3 | 3 | 5,7 | 7,2 | 7,9 | 11,8 | 11,2 | 0,63 / 0,54 | 0,29 / 0,05 |
| ray@0.25 | end_received | 20 | 3 | 3 | 0,24 | 0,20 | 0,09 | 0,16 | 0,50 | 0,15 / 0,65 | −1,21 / 0,51 |
| ray@0.25 | peak_received | 20 | 3 | 3 | 0,22 | 0,26 | 0,17 | 0,39 | 0,42 | 0,48 / 0,68 | −0,20 / 0,43 |
| ray@0.5 | end_wrong | 20 | 3 | 3 | 6,7 | 2,9 | 2,6 | 3,0 | 5,6 | 0,65 / 0,44 | −0,33 / 0,34 |
| ray@0.5 | peak_wrong | 20 | 3 | 3 | 5,7 | 7,1 | 7,9 | 11,8 | 11,2 | 0,65 / 0,54 | 0,29 / 0,05 |
| ray@0.5 | end_received | 20 | 3 | 3 | 0,27 | 0,19 | 0,09 | 0,16 | 0,39 | 0,20 / 0,65 | −0,91 / 0,51 |
| ray@0.5 | peak_received | 20 | 3 | 3 | 0,21 | 0,26 | 0,17 | 0,39 | 0,44 | 0,48 / 0,68 | −0,15 / 0,43 |
| ray@0.75 | end_wrong | 20 | 3 | 3 | 8,8 | 3,0 | 2,6 | 3,0 | 5,0 | 0,50 / 0,44 | −0,20 / 0,34 |
| ray@0.75 | peak_wrong | 20 | 3 | 3 | 6,7 | 6,6 | 7,9 | 11,8 | 11,2 | 0,67 / 0,54 | 0,35 / 0,05 |
| ray@0.75 | end_received | 20 | 3 | 3 | 0,31 | 0,17 | 0,09 | 0,16 | 0,33 | 0,20 / 0,65 | −0,73 / 0,51 |
| ray@0.75 | peak_received | 20 | 3 | 3 | 0,21 | 0,25 | 0,17 | 0,39 | 0,46 | 0,46 / 0,68 | −0,12 / 0,43 |
| ray@lin | end_wrong | 20 | 3 | 3 | 10,8 | 3,4 | 2,6 | 3,0 | 6,2 | 0,39 / 0,44 | −0,36 / 0,34 |
| ray@lin | peak_wrong | 20 | 3 | 3 | 7,3 | 7,5 | 7,9 | 11,8 | 13,4 | 0,59 / 0,54 | 0,18 / 0,05 |
| ray@lin | end_received | 20 | 3 | 3 | 0,36 | 0,17 | 0,09 | 0,16 | 0,28 | 0,13 / 0,65 | −0,71 / 0,51 |
| ray@lin | peak_received | 20 | 3 | 3 | 0,22 | 0,25 | 0,17 | 0,39 | 0,46 | 0,45 / 0,68 | −0,11 / 0,43 |
| ray@quad | end_wrong | 20 | 3 | 3 | 11,5 | 3,3 | 2,6 | 3,0 | 5,7 | 0,43 / 0,44 | −0,30 / 0,34 |
| ray@quad | peak_wrong | 20 | 3 | 3 | 7,4 | 7,3 | 7,9 | 11,8 | 12,0 | 0,60 / 0,54 | 0,22 / 0,05 |
| ray@quad | end_received | 20 | 3 | 3 | 0,39 | 0,17 | 0,09 | 0,16 | 0,27 | 0,13 / 0,65 | −0,69 / 0,51 |
| ray@quad | peak_received | 20 | 3 | 3 | 0,22 | 0,25 | 0,17 | 0,39 | 0,46 | 0,42 / 0,68 | −0,12 / 0,43 |
| adim1@- | end_wrong | 20 | 3 | 3 | 3,2 | 1,5 | 2,6 | 3,0 | 1,1 | 0,86 / 0,44 | 0,51 / 0,34 |
| adim1@- | peak_wrong | 20 | 3 | 3 | 6,7 | 3,5 | 7,9 | 11,8 | 6,0 | 0,89 / 0,54 | 0,82 / 0,05 |
| adim1@- | end_received | 20 | 3 | 3 | 0,15 | 0,14 | 0,09 | 0,16 | 0,18 | 0,46 / 0,65 | 0,03 / 0,51 |
| adim1@- | peak_received | 20 | 3 | 3 | 0,20 | 0,18 | 0,17 | 0,39 | 0,35 | 0,70 / 0,68 | 0,47 / 0,43 |
| adim2@- | end_wrong | 20 | 3 | 3 | 3,1 | 2,1 | 2,6 | 3,0 | 3,4 | 0,85 / 0,44 | 0,19 / 0,34 |
| adim2@- | peak_wrong | 20 | 3 | 3 | 6,9 | 4,9 | 7,9 | 11,8 | 8,3 | 0,83 / 0,54 | 0,69 / 0,05 |
| adim2@- | end_received | 20 | 3 | 3 | 0,15 | 0,14 | 0,09 | 0,16 | 0,18 | 0,44 / 0,65 | 0,08 / 0,51 |
| adim2@- | peak_received | 20 | 3 | 3 | 0,20 | 0,18 | 0,17 | 0,39 | 0,33 | 0,72 / 0,68 | 0,48 / 0,43 |
| adim3@- | end_wrong | 20 | 3 | 3 | 2,9 | 1,6 | 2,6 | 3,0 | 2,7 | 0,87 / 0,44 | 0,48 / 0,34 |
| adim3@- | peak_wrong | 20 | 3 | 3 | 7,0 | 4,4 | 7,9 | 11,8 | 7,7 | 0,87 / 0,54 | 0,76 / 0,05 |
| adim3@- | end_received | 20 | 3 | 3 | 0,15 | 0,13 | 0,09 | 0,16 | 0,18 | 0,54 / 0,65 | 0,09 / 0,51 |
| adim3@- | peak_received | 20 | 3 | 3 | 0,20 | 0,15 | 0,17 | 0,39 | 0,24 | 0,82 / 0,68 | 0,68 / 0,43 |
| adim5@- | end_wrong | 20 | 3 | 3 | 2,8 | 1,6 | 2,6 | 3,0 | 2,1 | 0,88 / 0,44 | 0,48 / 0,34 |
| adim5@- | peak_wrong | 20 | 3 | 3 | 6,9 | 4,3 | 7,9 | 11,8 | 7,6 | 0,87 / 0,54 | 0,77 / 0,05 |
| adim5@- | end_received | 20 | 3 | 3 | 0,15 | 0,13 | 0,09 | 0,16 | 0,18 | 0,62 / 0,65 | 0,09 / 0,51 |
| adim5@- | peak_received | 20 | 3 | 3 | 0,19 | 0,13 | 0,17 | 0,39 | 0,22 | 0,86 / 0,68 | 0,74 / 0,43 |
| adim8@- | end_wrong | 20 | 3 | 3 | 3,4 | 1,4 | 2,6 | 3,0 | 0,8 | 0,85 / 0,44 | 0,49 / 0,34 |
| adim8@- | peak_wrong | 20 | 3 | 3 | 6,3 | 3,2 | 7,9 | 11,8 | 5,3 | 0,90 / 0,54 | 0,85 / 0,05 |
| adim8@- | end_received | 20 | 3 | 3 | 0,16 | 0,12 | 0,09 | 0,16 | 0,18 | 0,60 / 0,65 | 0,09 / 0,51 |
| adim8@- | peak_received | 20 | 3 | 3 | 0,18 | 0,11 | 0,17 | 0,39 | 0,22 | 0,89 / 0,68 | 0,77 / 0,43 |
| prova@0.1 | end_wrong | 20 | 3 | 3 | 2,8 | 1,7 | 2,6 | 3,0 | 2,7 | 0,86 / 0,44 | 0,47 / 0,34 |
| prova@0.1 | peak_wrong | 20 | 3 | 3 | 7,0 | 4,6 | 7,9 | 11,8 | 7,8 | 0,87 / 0,54 | 0,74 / 0,05 |
| prova@0.1 | end_received | 20 | 3 | 3 | 0,15 | 0,12 | 0,09 | 0,16 | 0,18 | 0,55 / 0,65 | 0,13 / 0,51 |
| prova@0.1 | peak_received | 20 | 3 | 3 | 0,20 | 0,14 | 0,17 | 0,39 | 0,22 | 0,86 / 0,68 | 0,73 / 0,43 |
| prova@0.25 | end_wrong | 20 | 3 | 3 | 3,1 | 1,6 | 2,6 | 3,0 | 1,9 | 0,88 / 0,44 | 0,48 / 0,34 |
| prova@0.25 | peak_wrong | 20 | 3 | 3 | 6,6 | 4,3 | 7,9 | 11,8 | 7,2 | 0,87 / 0,54 | 0,77 / 0,05 |
| prova@0.25 | end_received | 20 | 3 | 3 | 0,15 | 0,12 | 0,09 | 0,16 | 0,18 | 0,63 / 0,65 | 0,12 / 0,51 |
| prova@0.25 | peak_received | 20 | 3 | 3 | 0,18 | 0,12 | 0,17 | 0,39 | 0,21 | 0,86 / 0,68 | 0,75 / 0,43 |
| prova@0.5 | end_wrong | 20 | 3 | 3 | 4,0 | 1,5 | 2,6 | 3,0 | 1,1 | 0,88 / 0,44 | 0,48 / 0,34 |
| prova@0.5 | peak_wrong | 20 | 3 | 3 | 5,6 | 3,2 | 7,9 | 11,8 | 6,0 | 0,92 / 0,54 | 0,84 / 0,05 |
| prova@0.5 | end_received | 20 | 3 | 3 | 0,17 | 0,13 | 0,09 | 0,16 | 0,18 | 0,49 / 0,65 | 0,18 / 0,51 |
| prova@0.5 | peak_received | 20 | 3 | 3 | 0,16 | 0,12 | 0,17 | 0,39 | 0,21 | 0,88 / 0,68 | 0,77 / 0,43 |
| prova@0.75 | end_wrong | 20 | 3 | 3 | 5,6 | 2,1 | 2,6 | 3,0 | 3,1 | 0,76 / 0,44 | 0,23 / 0,34 |
| prova@0.75 | peak_wrong | 20 | 3 | 3 | 4,2 | 2,9 | 7,9 | 11,8 | 4,9 | 0,95 / 0,54 | 0,86 / 0,05 |
| prova@0.75 | end_received | 20 | 3 | 3 | 0,21 | 0,11 | 0,09 | 0,16 | 0,18 | 0,65 / 0,65 | 0,14 / 0,51 |
| prova@0.75 | peak_received | 20 | 3 | 3 | 0,13 | 0,12 | 0,17 | 0,39 | 0,18 | 0,89 / 0,68 | 0,78 / 0,43 |
| prova@0.9 | end_wrong | 9 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | peak_wrong | 9 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | end_received | 9 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | peak_received | 9 | – | <3 | aile sayısı yetersiz | | | | | | |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|
| at_peak | lora1 | 6 | 1 | 14,3 | 21,5 | 21,5 | 21,5 | 1,00 / – |
| at_peak | lora3 | 24 | 3 | 19,0 | 12,6 | 7,9 | 19,2 | 0,53 / 0,77 |
| at_peak | ray | 24 | 3 | 17,0 | 17,9 | 7,9 | 19,2 | 0,51 / 0,77 |
| at_goal | lora1 | 6 | 1 | 13,1 | 21,2 | 21,2 | 21,2 | 1,00 / – |
| at_goal | lora3 | 24 | 3 | 19,2 | 13,3 | 7,8 | 17,4 | 0,48 / 0,82 |
| at_goal | ray | 24 | 3 | 17,5 | 17,2 | 7,8 | 17,4 | 0,46 / 0,82 |
| at_end | lora1 | 6 | 1 | 11,0 | 17,8 | 17,8 | 17,8 | 0,94 / – |
| at_end | lora3 | 24 | 3 | 23,7 | 7,0 | 5,3 | 11,5 | 0,28 / 0,65 |
| at_end | ray | 24 | 3 | 21,3 | 7,8 | 5,3 | 11,5 | 0,30 / 0,65 |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (23 grup; eşiği geçenlerin oranı 0,61)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 12 | 3 | 2 | 6 | 0,86 | 0,80 | 0,78 |
| her zaman uyar | 14 | 9 | 0 | 0 | 1,00 | 0,61 | 0,61 |
| kural türü benzerse uyar | 11 | 2 | 3 | 7 | 0,79 | 0,85 | 0,78 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (17 grup; eşiği geçenlerin oranı 0,53)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 7 | 3 | 2 | 5 | 0,78 | 0,70 | 0,71 |
| her zaman uyar | 9 | 8 | 0 | 0 | 1,00 | 0,53 | 0,53 |
| kural türü benzerse uyar | 6 | 1 | 3 | 7 | 0,67 | 0,86 | 0,76 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (23 grup; eşiği geçenlerin oranı 0,43)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 7 | 0 | 3 | 13 | 0,70 | 1,00 | 0,87 |
| her zaman uyar | 10 | 13 | 0 | 0 | 1,00 | 0,43 | 0,43 |
| kural türü benzerse uyar | 9 | 4 | 1 | 9 | 0,90 | 0,69 | 0,78 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (17 grup; eşiği geçenlerin oranı 0,29)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 3 | 0 | 2 | 12 | 0,60 | 1,00 | 0,88 |
| her zaman uyar | 5 | 12 | 0 | 0 | 1,00 | 0,29 | 0,29 |
| kural türü benzerse uyar | 4 | 3 | 1 | 9 | 0,80 | 0,57 | 0,76 |

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (23 grup; eşiği geçenlerin oranı 0,61)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 13 | 2 | 1 | 7 | 0,93 | 0,87 | 0,87 |
| her zaman uyar | 14 | 9 | 0 | 0 | 1,00 | 0,61 | 0,61 |
| kural türü benzerse uyar | 11 | 2 | 3 | 7 | 0,79 | 0,85 | 0,78 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (17 grup; eşiği geçenlerin oranı 0,53)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 8 | 2 | 1 | 6 | 0,89 | 0,80 | 0,82 |
| her zaman uyar | 9 | 8 | 0 | 0 | 1,00 | 0,53 | 0,53 |
| kural türü benzerse uyar | 6 | 1 | 3 | 7 | 0,67 | 0,86 | 0,76 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (23 grup; eşiği geçenlerin oranı 0,43)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 8 | 0 | 2 | 13 | 0,80 | 1,00 | 0,91 |
| her zaman uyar | 10 | 13 | 0 | 0 | 1,00 | 0,43 | 0,43 |
| kural türü benzerse uyar | 9 | 4 | 1 | 9 | 0,90 | 0,69 | 0,78 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (17 grup; eşiği geçenlerin oranı 0,29)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 3 | 0 | 2 | 12 | 0,60 | 1,00 | 0,88 |
| her zaman uyar | 5 | 12 | 0 | 0 | 1,00 | 0,29 | 0,29 |
| kural türü benzerse uyar | 4 | 3 | 1 | 9 | 0,80 | 0,57 | 0,76 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | 2 | 3 | 2 | 2 | 12 | 12 | 9 | 2 | 1 | 0 | 1 | 0,82 |
| dil-gercek:ilgisiz | 3 | 5 | 3 | 5 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | – |
| dil:benzer | 3 | 4 | 3 | 8 | 16 | 23 | 22 | 10 | 4 | 0 | 3 | 0,53 |
| dil:ilgisiz | 3 | 5 | 3 | 8 | 3 | 5 | 4 | 1 | 1 | 1 | 1 | 0,96 |
| gercek | 3 | 3 | 3 | 1 | 15 | 21 | 18 | 3 | 3 | 2 | 3 | 0,90 |
| kardes | 3 | 3 | 3 | 12 | 38 | 73 | 68 | 68 | 3 | 0 | 0 | 0,08 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | Qwen3 | 1 | 1 | 5 | 25 | 26 | 19 | 5 | 1 | 0 | 1 | 0,82 |
| dil-gercek:benzer | mGPT | 2 | 1 | 0 | 5 | 6 | 4 | 0 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | Qwen3 | 2 | 1 | 5 | 3 | 3 | 2 | 1 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | mGPT | 2 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | turkish-gpt2 | 1 | 1 | 11 | −1 | 1 | −3 | 0 | 0 | 0 | 0 | – |
| dil:benzer | Qwen3 | 1 | 1 | 2 | 29 | 27 | 30 | 12 | 1 | 0 | 1 | 0,58 |
| dil:benzer | mGPT | 2 | 1 | 3 | 16 | 22 | 19 | 7 | 2 | 0 | 2 | 0,68 |
| dil:benzer | turkish-gpt2 | 1 | 1 | 22 | 3 | 19 | 19 | 15 | 1 | 0 | 0 | 0,20 |
| dil:ilgisiz | Qwen3 | 2 | 1 | 11 | 6 | 8 | 4 | 0 | 1 | 1 | 1 | 0,96 |
| dil:ilgisiz | mGPT | 2 | 1 | 6 | 2 | 4 | 4 | 1 | 0 | 0 | 0 | – |
| dil:ilgisiz | turkish-gpt2 | 1 | 1 | 8 | 1 | 2 | 3 | 2 | 0 | 0 | 0 | – |
| gercek | Qwen3 | 1 | 1 | 1 | 32 | 35 | 35 | 6 | 1 | 0 | 1 | 0,83 |
| gercek | mGPT | 1 | 1 | 1 | 12 | 15 | 11 | 1 | 1 | 1 | 1 | 0,95 |
| gercek | turkish-gpt2 | 1 | 1 | 0 | 2 | 12 | 8 | 1 | 1 | 1 | 1 | 0,92 |
| kardes | Qwen3 | 1 | 1 | 11 | 40 | 58 | 55 | 47 | 1 | 0 | 0 | 0,18 |
| kardes | mGPT | 1 | 1 | 9 | 36 | 83 | 72 | 81 | 1 | 0 | 0 | 0,03 |
| kardes | turkish-gpt2 | 1 | 1 | 16 | 39 | 78 | 78 | 76 | 1 | 0 | 0 | 0,02 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 3 | 0,97 | 0,24 | 0,26 | 0,17 | 0,02 |
| dil-gercek:ilgisiz | 5 | 0,94 | 0,01 | 0,01 | 0,03 | 0,01 |
| dil:benzer | 4 | 0,88 | 0,32 | 0,47 | 0,49 | 0,26 |
| dil:ilgisiz | 5 | 0,92 | 0,08 | 0,10 | 0,09 | 0,02 |
| gercek | 3 | 0,98 | 0,30 | 0,35 | 0,30 | 0,05 |
| kardes | 3 | 0,77 | 1,00 | 1,90 | 1,79 | 1,78 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 3 | 2 / 2 | 11,7 [4,9; 25,4] · [4,9; 25,4] | 12,4 [5,5; 26,1] · [5,5; 26,1] | 1,8 [0,3; 4,8] · [0,3; 4,8] | 10,6 [5,2; 21,3] · [5,2; 21,3] |
| dil-gercek:ilgisiz | 5 | 3 / 3 | 1,1 [−1,4; 3,3] · [−1,4; 3,3] | 1,5 [0,0; 3,2] · [0,0; 3,2] | 0,4 [0,0; 0,7] · [0,0; 0,7] | 1,1 [0,0; 2,5] · [0,0; 2,5] |
| dil:benzer | 4 | 3 / 3 | 16,1 [2,7; 28,8] · [2,7; 28,8] | 22,5 [18,5; 27,5] · [18,5; 27,5] | 10,1 [7,1; 14,9] · [7,1; 14,9] | 12,4 [3,6; 16,0] · [3,6; 16,0] |
| dil:ilgisiz | 5 | 3 / 3 | 3,3 [0,7; 6,2] · [0,7; 6,2] | 5,3 [2,4; 7,8] · [2,4; 7,8] | 0,9 [0,4; 1,7] · [0,4; 1,7] | 4,4 [0,7; 7,4] · [0,7; 7,4] |
| gercek | 3 | 3 / 3 | 15,5 [2,2; 31,8] · [2,2; 31,8] | 20,8 [12,2; 35,4] · [12,2; 35,4] | 2,5 [0,7; 6,0] · [0,7; 6,0] | 18,3 [11,2; 29,4] · [11,2; 29,4] |
| kardes | 3 | 3 / 3 | 38,3 [36,0; 40,0] · [36,0; 40,0] | 73,0 [58,0; 83,5] · [58,0; 83,5] | 68,0 [47,4; 80,5] · [47,4; 80,5] | 5,1 [1,7; 10,6] · [1,7; 10,6] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 4 / 5 | 12,8 [2,0; 22,6] · [2,0; 22,6] | 17,2 [16,1; 19,6] · [16,1; 19,6] | 9,2 [6,1; 13,2] · [6,1; 13,2] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 3 / 5 | 10,6 [4,9; 24,4] · [4,9; 24,4] | 10,9 [5,0; 24,0] · [5,0; 24,0] | 1,4 [0,1; 4,2] · [0,1; 4,2] |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | 28,3 | 0,314 (20) | 0,002 | 152 | 0,029 | 0,001 | 1: 0,00 · 3: 0,00 · 5: 0,00 · 7: 0,01 · 10: 0,03 · 15: 0,20 · 20: 0,31 · 30: 0,08 · 40: 0,04 · 60: 0,02 · 80: 0,02 · 160: 0,00 · 480: 0,00 |
| mGPT · tr_harmony [plural] · ters | 36,7 | 0,341 (20) | 0,001 | 369 | 0,047 | 0,001 | 1: 0,00 · 3: 0,00 · 5: 0,00 · 7: 0,00 · 10: 0,02 · 15: 0,24 · 20: 0,34 · 30: 0,11 · 40: 0,06 · 60: 0,04 · 80: 0,02 · 160: 0,00 · 480: 0,00 |
| turkish-gpt2 · tr_harmony [plural] · ters | 20,0 | 0,157 (30) | 0,002 | 67 | 0,120 | 0,010 | 1: 0,00 · 3: 0,00 · 5: 0,00 · 7: 0,00 · 10: 0,01 · 15: 0,03 · 20: 0,13 · 30: 0,16 · 40: 0,07 · 60: 0,03 · 80: 0,03 · 160: 0,01 · 480: 0,00 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | Tesla T4 · 32 | 46 | 27 | 53 | – | 375 | 170 | 22 |
| mGPT · tr_harmony [plural] · ters | Tesla T4 · 32 | 118 | 60 | 124 | – | 676 | 326 | 42 |
| turkish-gpt2 · tr_harmony [plural] · ters | arm · 32 | 10 | 6 | 12 | – | 83 | 39 | 5 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
