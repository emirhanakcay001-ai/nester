# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 26 | 3 | 2 | 0,2 | 0,9 | 0,8 | 0,9 | 0,98 / 0,44 |
| ters | lora1 | 0,50 | 26 | 3 | 2 | 1,5 | 3,3 | 2,6 | 2,0 | 0,89 / 0,51 |
| ters | lora1 | 0,75 | 26 | 3 | 2 | 4,0 | 7,7 | 4,3 | 3,1 | 0,88 / 0,53 |
| ters | lora1 | 1,00 | 26 | 3 | 2 | 5,6 | 15,8 | 7,6 | 2,2 | 0,87 / 0,71 |
| ters | lora3 | 0,25 | 34 | 4 | 2 | 0,3 | 0,9 | 0,9 | 0,8 | 0,91 / 0,38 |
| ters | lora3 | 0,50 | 34 | 4 | 2 | 1,8 | 3,2 | 2,1 | 1,7 | 0,95 / 0,50 |
| ters | lora3 | 0,75 | 34 | 4 | 2 | 5,7 | 7,3 | 3,6 | 2,6 | 0,84 / 0,60 |
| ters | lora3 | 1,00 | 26 | 3 | 2 | 5,5 | 15,8 | 7,6 | 2,2 | 0,87 / 0,71 |
| ters | ray | 0,25 | 34 | 4 | 2 | 1,1 | 0,9 | 0,9 | 0,8 | 0,61 / 0,38 |
| ters | ray | 0,50 | 34 | 4 | 2 | 4,0 | 3,2 | 2,1 | 1,7 | 0,84 / 0,50 |
| ters | ray | 0,75 | 34 | 4 | 2 | 5,7 | 7,3 | 3,6 | 2,6 | 0,75 / 0,60 |
| ters | ray | 1,00 | 34 | 4 | 2 | 9,4 | 14,6 | 6,0 | 2,1 | 0,78 / 0,72 |
| ters | ray | 1,50 | 8 | 1 | 1 | 17,7 | 15,0 | 15,0 | 1,6 | 0,64 / – |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| Qwen3-0.6B-Base | en_number [be_present] | 20 | 1,95 | 3,42 | kardes 49 → 98 → 92 → 97; havuz 45 → 96 → 86 → 93; dil:es_number 32 → 45 → 24 → 3; gercek:es_number 15 → 33 → 5 → 0; dil:es_gender 5 → 13 → 6 → 2; gercek:es_gender 5 → 9 → 1 → 3; dil:tr_harmony 1 → 5 → 1 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; gercek 13 → 86 → 61 → 51 |
| Qwen3-0.6B-Base | es_number [be] | 17 | 3,22 | 15,86 | kardes 41 → 78 → 63 → 81; dil:en_number 2 → 4 → 1 → 0; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 10 → 14 → 6 → −3; gercek:es_gender 7 → 11 → 4 → 1; dil:tr_harmony 1 → 2 → 2 → 0; gercek:tr_harmony 1 → 1 → 1 → 0; gercek 25 → 75 → 54 → 75 |
| mGPT | en_number [be_present] | 17 | 1,78 | 4,89 | kardes 45 → 91 → 72 → 79; havuz 40 → 75 → 60 → 63; dil:es_number 33 → 36 → 36 → 10; gercek:es_number 20 → 38 → 35 → 7; dil:es_gender 1 → 7 → 1 → −2; gercek:es_gender −2 → 1 → 2 → 0; dil:tr_harmony 3 → 4 → 3 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; gercek 25 → 69 → 57 → 65 |
| mGPT | es_number [be] | 11 | 2,44 | 13,55 | kardes 36 → 76 → 50 → 75; dil:en_number 8 → 9 → 4 → −1; gercek:en_number 0 → 0 → 1 → 0; dil:es_gender 2 → 13 → 13 → 2; gercek:es_gender −1 → −1 → 0 → 0; dil:tr_harmony 1 → 2 → 3 → 1; gercek:tr_harmony 0 → 0 → 0 → 0; gercek 29 → 68 → 47 → 66 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 26 | 3 | 2 | 0,12 | 0,14 | 0,09 | 0,51 | 0,03 | −0,11 | 0,98 / 0,84 | 0,81 / 0,67 |
| ters | lora1@0.25 | pay | başka dil | 16 | 3 | 2 | 0,10 | 0,16 | 0,09 | 0,36 | 0,03 | −0,10 | 0,99 / 0,67 | 0,74 / 0,38 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 26 | 3 | 2 | 5,7 | 7,6 | 5,3 | 15,8 | 2,2 | −4,7 | 0,84 / 0,71 | 0,76 / 0,66 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 16 | 3 | 2 | 2,8 | 5,3 | 3,6 | 7,8 | 1,4 | −1,4 | 0,93 / 0,53 | 0,87 / 0,44 |
| ters | lora1@0.5 | pay | hepsi | 26 | 3 | 2 | 0,09 | 0,14 | 0,08 | 0,51 | 0,03 | −0,09 | 0,98 / 0,84 | 0,88 / 0,67 |
| ters | lora1@0.5 | pay | başka dil | 16 | 3 | 2 | 0,09 | 0,16 | 0,09 | 0,36 | 0,03 | −0,09 | 0,98 / 0,67 | 0,80 / 0,38 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 26 | 3 | 2 | 5,4 | 7,6 | 5,1 | 15,8 | 2,2 | −4,2 | 0,85 / 0,71 | 0,79 / 0,66 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 16 | 3 | 2 | 2,8 | 5,3 | 3,5 | 7,8 | 1,4 | −1,1 | 0,92 / 0,53 | 0,88 / 0,44 |
| ters | lora1@0.75 | pay | hepsi | 26 | 3 | 2 | 0,06 | 0,14 | 0,07 | 0,51 | 0,03 | −0,05 | 0,99 / 0,84 | 0,95 / 0,67 |
| ters | lora1@0.75 | pay | başka dil | 16 | 3 | 2 | 0,06 | 0,16 | 0,09 | 0,36 | 0,03 | −0,05 | 0,97 / 0,67 | 0,91 / 0,38 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 26 | 3 | 2 | 4,9 | 7,6 | 4,9 | 15,8 | 2,2 | −3,2 | 0,88 / 0,71 | 0,82 / 0,66 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 16 | 3 | 2 | 2,7 | 5,3 | 3,3 | 7,8 | 1,4 | −0,2 | 0,90 / 0,53 | 0,89 / 0,44 |
| ters | lora1@lin | pay | hepsi | 26 | 3 | 2 | 0,05 | 0,14 | 0,07 | 0,51 | 0,03 | −0,01 | 0,98 / 0,84 | 0,97 / 0,67 |
| ters | lora1@lin | pay | başka dil | 16 | 3 | 2 | 0,05 | 0,16 | 0,08 | 0,36 | 0,03 | −0,01 | 0,96 / 0,67 | 0,94 / 0,38 |
| ters | lora1@lin | yanlış (puan) | hepsi | 26 | 3 | 2 | 4,6 | 7,6 | 4,8 | 15,8 | 2,2 | −1,8 | 0,92 / 0,71 | 0,85 / 0,66 |
| ters | lora1@lin | yanlış (puan) | başka dil | 16 | 3 | 2 | 2,9 | 5,3 | 3,2 | 7,8 | 1,4 | 0,9 | 0,90 / 0,53 | 0,88 / 0,44 |
| ters | lora1@quad | pay | hepsi | 26 | 3 | 2 | 0,05 | 0,14 | 0,07 | 0,51 | 0,03 | 0,01 | 0,98 / 0,84 | 0,96 / 0,67 |
| ters | lora1@quad | pay | başka dil | 16 | 3 | 2 | 0,05 | 0,16 | 0,08 | 0,36 | 0,03 | 0,01 | 0,95 / 0,67 | 0,93 / 0,38 |
| ters | lora1@quad | yanlış (puan) | hepsi | 26 | 3 | 2 | 4,9 | 7,6 | 4,8 | 15,8 | 2,2 | −1,0 | 0,93 / 0,71 | 0,85 / 0,66 |
| ters | lora1@quad | yanlış (puan) | başka dil | 16 | 3 | 2 | 3,2 | 5,3 | 3,2 | 7,8 | 1,4 | 1,5 | 0,90 / 0,53 | 0,86 / 0,44 |
| ters | lora3@0.25 | pay | hepsi | 34 | 4 | 2 | 0,14 | 0,10 | 0,10 | 0,47 | 0,03 | −0,10 | 0,96 / 0,87 | 0,71 / 0,84 |
| ters | lora3@0.25 | pay | başka dil | 20 | 4 | 2 | 0,10 | 0,15 | 0,09 | 0,32 | 0,03 | −0,10 | 0,96 / 0,67 | 0,76 / 0,51 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,2 | 6,0 | 5,1 | 14,6 | 2,1 | −5,1 | 0,82 / 0,72 | 0,66 / 0,78 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,7 | 5,6 | 3,8 | 6,5 | 1,2 | −1,5 | 0,90 / 0,40 | 0,79 / 0,42 |
| ters | lora3@0.5 | pay | hepsi | 34 | 4 | 2 | 0,10 | 0,10 | 0,09 | 0,47 | 0,03 | −0,06 | 0,95 / 0,87 | 0,84 / 0,84 |
| ters | lora3@0.5 | pay | başka dil | 20 | 4 | 2 | 0,09 | 0,15 | 0,11 | 0,32 | 0,03 | −0,05 | 0,91 / 0,67 | 0,81 / 0,51 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 34 | 4 | 2 | 5,7 | 6,0 | 4,9 | 14,6 | 2,1 | −3,8 | 0,84 / 0,72 | 0,74 / 0,78 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,2 | 5,6 | 4,1 | 6,5 | 1,2 | −0,7 | 0,90 / 0,40 | 0,76 / 0,42 |
| ters | lora3@0.75 | pay | hepsi | 34 | 4 | 2 | 0,11 | 0,10 | 0,10 | 0,47 | 0,03 | 0,03 | 0,86 / 0,87 | 0,73 / 0,84 |
| ters | lora3@0.75 | pay | başka dil | 20 | 4 | 2 | 0,12 | 0,15 | 0,13 | 0,32 | 0,03 | 0,03 | 0,68 / 0,67 | 0,44 / 0,51 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 34 | 4 | 2 | 5,8 | 6,0 | 4,8 | 14,6 | 2,1 | −1,0 | 0,84 / 0,72 | 0,74 / 0,78 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 20 | 4 | 2 | 4,4 | 5,6 | 4,7 | 6,5 | 1,2 | 1,6 | 0,85 / 0,40 | 0,51 / 0,42 |
| ters | lora3@lin | pay | hepsi | 34 | 4 | 2 | 0,16 | 0,10 | 0,12 | 0,47 | 0,03 | 0,13 | 0,72 / 0,87 | 0,26 / 0,84 |
| ters | lora3@lin | pay | başka dil | 20 | 4 | 2 | 0,17 | 0,15 | 0,15 | 0,32 | 0,03 | 0,12 | 0,58 / 0,67 | −0,55 / 0,51 |
| ters | lora3@lin | yanlış (puan) | hepsi | 34 | 4 | 2 | 7,9 | 6,0 | 5,7 | 14,6 | 2,1 | 2,8 | 0,74 / 0,72 | 0,52 / 0,78 |
| ters | lora3@lin | yanlış (puan) | başka dil | 20 | 4 | 2 | 7,4 | 5,6 | 6,0 | 6,5 | 1,2 | 5,4 | 0,55 / 0,40 | −0,43 / 0,42 |
| ters | lora3@quad | pay | hepsi | 34 | 4 | 2 | 0,18 | 0,10 | 0,14 | 0,47 | 0,03 | 0,17 | 0,63 / 0,87 | −0,03 / 0,84 |
| ters | lora3@quad | pay | başka dil | 20 | 4 | 2 | 0,19 | 0,15 | 0,16 | 0,32 | 0,03 | 0,17 | 0,47 / 0,67 | −1,18 / 0,51 |
| ters | lora3@quad | yanlış (puan) | hepsi | 34 | 4 | 2 | 8,1 | 6,0 | 5,9 | 14,6 | 2,1 | 4,1 | 0,75 / 0,72 | 0,48 / 0,78 |
| ters | lora3@quad | yanlış (puan) | başka dil | 20 | 4 | 2 | 8,2 | 5,6 | 6,4 | 6,5 | 1,2 | 6,7 | 0,52 / 0,40 | −0,67 / 0,42 |
| ters | ray@0.25 | pay | hepsi | 34 | 4 | 2 | 0,18 | 0,10 | 0,12 | 0,47 | 0,03 | 0,04 | 0,67 / 0,87 | 0,31 / 0,84 |
| ters | ray@0.25 | pay | başka dil | 20 | 4 | 2 | 0,16 | 0,15 | 0,12 | 0,32 | 0,03 | 0,07 | 0,57 / 0,67 | 0,13 / 0,51 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 34 | 4 | 2 | 7,7 | 6,0 | 5,2 | 14,6 | 2,1 | −1,1 | 0,70 / 0,72 | 0,55 / 0,78 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 20 | 4 | 2 | 5,8 | 5,6 | 4,5 | 6,5 | 1,2 | 3,0 | 0,74 / 0,40 | 0,34 / 0,42 |
| ters | ray@0.5 | pay | hepsi | 34 | 4 | 2 | 0,21 | 0,10 | 0,13 | 0,47 | 0,03 | 0,08 | 0,60 / 0,87 | −0,05 / 0,84 |
| ters | ray@0.5 | pay | başka dil | 20 | 4 | 2 | 0,20 | 0,15 | 0,14 | 0,32 | 0,03 | 0,13 | 0,39 / 0,67 | −0,87 / 0,51 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 34 | 4 | 2 | 10,1 | 6,0 | 6,6 | 14,6 | 2,1 | 2,1 | 0,64 / 0,72 | 0,20 / 0,78 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 20 | 4 | 2 | 8,5 | 5,6 | 6,0 | 6,5 | 1,2 | 5,7 | 0,58 / 0,40 | −0,79 / 0,42 |
| ters | ray@0.75 | pay | hepsi | 34 | 4 | 2 | 0,20 | 0,10 | 0,13 | 0,47 | 0,03 | 0,11 | 0,58 / 0,87 | 0,07 / 0,84 |
| ters | ray@0.75 | pay | başka dil | 20 | 4 | 2 | 0,20 | 0,15 | 0,14 | 0,32 | 0,03 | 0,16 | 0,36 / 0,67 | −0,80 / 0,51 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 34 | 4 | 2 | 10,6 | 6,0 | 6,9 | 14,6 | 2,1 | 3,0 | 0,64 / 0,72 | 0,14 / 0,78 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 20 | 4 | 2 | 8,8 | 5,6 | 6,2 | 6,5 | 1,2 | 6,6 | 0,67 / 0,40 | −0,81 / 0,42 |
| ters | ray@lin | pay | hepsi | 34 | 4 | 2 | 0,20 | 0,10 | 0,12 | 0,47 | 0,03 | 0,13 | 0,57 / 0,87 | 0,10 / 0,84 |
| ters | ray@lin | pay | başka dil | 20 | 4 | 2 | 0,21 | 0,15 | 0,15 | 0,32 | 0,03 | 0,20 | 0,38 / 0,67 | −0,89 / 0,51 |
| ters | ray@lin | yanlış (puan) | hepsi | 34 | 4 | 2 | 10,8 | 6,0 | 7,0 | 14,6 | 2,1 | 3,8 | 0,64 / 0,72 | 0,11 / 0,78 |
| ters | ray@lin | yanlış (puan) | başka dil | 20 | 4 | 2 | 9,6 | 5,6 | 6,7 | 6,5 | 1,2 | 7,8 | 0,66 / 0,40 | −1,02 / 0,42 |
| ters | ray@quad | pay | hepsi | 34 | 4 | 2 | 0,17 | 0,10 | 0,10 | 0,47 | 0,03 | 0,11 | 0,76 / 0,87 | 0,51 / 0,84 |
| ters | ray@quad | pay | başka dil | 20 | 4 | 2 | 0,18 | 0,15 | 0,13 | 0,32 | 0,03 | 0,17 | 0,71 / 0,67 | −0,03 / 0,51 |
| ters | ray@quad | yanlış (puan) | hepsi | 34 | 4 | 2 | 8,9 | 6,0 | 6,3 | 14,6 | 2,1 | 2,2 | 0,72 / 0,72 | 0,42 / 0,78 |
| ters | ray@quad | yanlış (puan) | başka dil | 20 | 4 | 2 | 7,5 | 5,6 | 5,5 | 6,5 | 1,2 | 6,1 | 0,77 / 0,40 | 0,09 / 0,42 |
| ters | adim1@- | pay | hepsi | 34 | 4 | 2 | 0,15 | 0,10 | 0,09 | 0,47 | 0,03 | −0,13 | 0,94 / 0,87 | 0,62 / 0,84 |
| ters | adim1@- | pay | başka dil | 20 | 4 | 2 | 0,10 | 0,15 | 0,08 | 0,32 | 0,03 | −0,10 | 0,98 / 0,67 | 0,71 / 0,51 |
| ters | adim1@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,3 | 6,0 | 5,1 | 14,6 | 2,1 | −5,6 | 0,81 / 0,72 | 0,62 / 0,78 |
| ters | adim1@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,2 | 5,6 | 3,5 | 6,5 | 1,2 | −1,1 | 0,89 / 0,40 | 0,89 / 0,42 |
| ters | adim2@- | pay | hepsi | 34 | 4 | 2 | 0,15 | 0,10 | 0,10 | 0,47 | 0,03 | −0,10 | 0,94 / 0,87 | 0,60 / 0,84 |
| ters | adim2@- | pay | başka dil | 20 | 4 | 2 | 0,09 | 0,15 | 0,09 | 0,32 | 0,03 | −0,09 | 0,97 / 0,67 | 0,78 / 0,51 |
| ters | adim2@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,3 | 6,0 | 5,1 | 14,6 | 2,1 | −5,2 | 0,83 / 0,72 | 0,63 / 0,78 |
| ters | adim2@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,6 | 5,6 | 3,8 | 6,5 | 1,2 | −1,4 | 0,91 / 0,40 | 0,81 / 0,42 |
| ters | adim3@- | pay | hepsi | 34 | 4 | 2 | 0,12 | 0,10 | 0,09 | 0,47 | 0,03 | −0,08 | 0,96 / 0,87 | 0,75 / 0,84 |
| ters | adim3@- | pay | başka dil | 20 | 4 | 2 | 0,08 | 0,15 | 0,09 | 0,32 | 0,03 | −0,08 | 0,97 / 0,67 | 0,82 / 0,51 |
| ters | adim3@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 5,8 | 6,0 | 4,9 | 14,6 | 2,1 | −4,6 | 0,83 / 0,72 | 0,70 / 0,78 |
| ters | adim3@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,7 | 5,6 | 3,8 | 6,5 | 1,2 | −1,2 | 0,90 / 0,40 | 0,80 / 0,42 |
| ters | adim5@- | pay | hepsi | 34 | 4 | 2 | 0,02 | 0,10 | 0,05 | 0,47 | 0,03 | −0,02 | 1,00 / 0,87 | 0,99 / 0,84 |
| ters | adim5@- | pay | başka dil | 20 | 4 | 2 | 0,02 | 0,15 | 0,07 | 0,32 | 0,03 | −0,02 | 1,00 / 0,67 | 0,99 / 0,51 |
| ters | adim5@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 4,2 | 6,0 | 4,1 | 14,6 | 2,1 | −2,0 | 0,92 / 0,72 | 0,88 / 0,78 |
| ters | adim5@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,6 | 5,6 | 3,5 | 6,5 | 1,2 | 0,7 | 0,84 / 0,40 | 0,86 / 0,42 |
| ters | adim8@- | pay | hepsi | 34 | 4 | 2 | 0,06 | 0,10 | 0,05 | 0,47 | 0,03 | 0,04 | 0,97 / 0,87 | 0,94 / 0,84 |
| ters | adim8@- | pay | başka dil | 20 | 4 | 2 | 0,07 | 0,15 | 0,06 | 0,32 | 0,03 | 0,05 | 0,97 / 0,67 | 0,87 / 0,51 |
| ters | adim8@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 5,1 | 6,0 | 4,4 | 14,6 | 2,1 | 0,2 | 0,91 / 0,72 | 0,83 / 0,78 |
| ters | adim8@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 4,2 | 5,6 | 3,7 | 6,5 | 1,2 | 2,8 | 0,83 / 0,40 | 0,67 / 0,42 |
| ters | prova@0.1 | pay | hepsi | 34 | 4 | 2 | 0,15 | 0,10 | 0,10 | 0,47 | 0,03 | −0,11 | 0,94 / 0,87 | 0,60 / 0,84 |
| ters | prova@0.1 | pay | başka dil | 20 | 4 | 2 | 0,09 | 0,15 | 0,09 | 0,32 | 0,03 | −0,09 | 0,97 / 0,67 | 0,78 / 0,51 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,4 | 6,0 | 5,1 | 14,6 | 2,1 | −5,3 | 0,80 / 0,72 | 0,62 / 0,78 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,5 | 5,6 | 3,7 | 6,5 | 1,2 | −1,3 | 0,89 / 0,40 | 0,83 / 0,42 |
| ters | prova@0.25 | pay | hepsi | 34 | 4 | 2 | 0,13 | 0,10 | 0,09 | 0,47 | 0,03 | −0,10 | 0,96 / 0,87 | 0,72 / 0,84 |
| ters | prova@0.25 | pay | başka dil | 20 | 4 | 2 | 0,09 | 0,15 | 0,09 | 0,32 | 0,03 | −0,09 | 0,97 / 0,67 | 0,78 / 0,51 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,0 | 6,0 | 5,0 | 14,6 | 2,1 | −5,0 | 0,83 / 0,72 | 0,67 / 0,78 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,6 | 5,6 | 3,8 | 6,5 | 1,2 | −1,4 | 0,89 / 0,40 | 0,81 / 0,42 |
| ters | prova@0.5 | pay | hepsi | 34 | 4 | 2 | 0,10 | 0,10 | 0,08 | 0,47 | 0,03 | −0,09 | 0,98 / 0,87 | 0,85 / 0,84 |
| ters | prova@0.5 | pay | başka dil | 20 | 4 | 2 | 0,09 | 0,15 | 0,09 | 0,32 | 0,03 | −0,09 | 0,98 / 0,67 | 0,82 / 0,51 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 34 | 4 | 2 | 5,5 | 6,0 | 4,9 | 14,6 | 2,1 | −4,5 | 0,83 / 0,72 | 0,74 / 0,78 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,7 | 5,6 | 3,8 | 6,5 | 1,2 | −1,3 | 0,89 / 0,40 | 0,80 / 0,42 |
| ters | prova@0.75 | pay | hepsi | 34 | 4 | 2 | 0,06 | 0,10 | 0,07 | 0,47 | 0,03 | −0,06 | 0,99 / 0,87 | 0,94 / 0,84 |
| ters | prova@0.75 | pay | başka dil | 20 | 4 | 2 | 0,06 | 0,15 | 0,09 | 0,32 | 0,03 | −0,06 | 0,98 / 0,67 | 0,91 / 0,51 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 34 | 4 | 2 | 4,9 | 6,0 | 4,5 | 14,6 | 2,1 | −3,4 | 0,87 / 0,72 | 0,81 / 0,78 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,7 | 5,6 | 3,7 | 6,5 | 1,2 | −0,6 | 0,87 / 0,40 | 0,83 / 0,42 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 26 | 3 | 0,09 | 0,88 | 0,98 | 5,4 | 0,79 |
| ilk 1 adım | 1,0 | 26 | 3 | 0,13 | 0,77 | 0,96 | 5,7 | 0,75 |
| ilk 2 adım | 2,0 | 26 | 3 | 0,14 | 0,71 | 0,96 | 5,8 | 0,74 |
| ilk 3 adım | 3,0 | 26 | 3 | 0,11 | 0,81 | 0,96 | 5,5 | 0,77 |
| ilk 5 adım | 5,0 | 26 | 3 | 0,01 | 1,00 | 1,00 | 4,4 | 0,87 |
| ilk 8 adım | 8,0 | 26 | 3 | 0,07 | 0,93 | 0,97 | 6,1 | 0,80 |
| prova: doz 0,1 olana kadar | 1,9 | 26 | 3 | 0,13 | 0,73 | 0,96 | 5,9 | 0,73 |
| prova: doz 0,25 olana kadar | 2,8 | 26 | 3 | 0,12 | 0,80 | 0,97 | 5,7 | 0,75 |
| prova: doz 0,5 olana kadar | 3,7 | 26 | 3 | 0,10 | 0,87 | 0,98 | 5,5 | 0,77 |
| prova: doz 0,75 olana kadar | 4,5 | 26 | 3 | 0,06 | 0,95 | 0,98 | 5,1 | 0,81 |

Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası 0,14, yanlış hatası 7,6 puan; 'değişmez' yanlış hatası 15,8 puan; tohum tavanı pay 0,03, yanlış 2,2 puan. Tam düzeltme 160 adımdır. Dokunulan biçimde kural ortalama 5,9. adımda siliniyor (en erken 5, en geç 7; ölçülen adımlarla): kısa prova o ana birkaç adım kala biter.

## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay

| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |
|---|---|---|---|---|---|---|---|

## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)

| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lora1@0.25 | end_wrong | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | peak_wrong | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | end_received | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | peak_received | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | end_wrong | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | peak_wrong | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | end_received | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | peak_received | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | end_wrong | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | peak_wrong | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | end_received | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | peak_received | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | end_wrong | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | peak_wrong | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | end_received | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | peak_received | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | end_wrong | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | peak_wrong | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | end_received | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | peak_received | 21 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | end_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | peak_wrong | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | end_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | peak_received | 28 | – | <3 | aile sayısı yetersiz | | | | | | |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|
| at_peak | lora1 | 26 | 3 | 16,2 | 18,7 | 14,3 | 33,7 | 0,89 / 0,73 |
| at_peak | lora3 | 26 | 3 | 16,2 | 12,6 | 14,3 | 33,7 | 0,86 / 0,73 |
| at_peak | ray | 34 | 4 | 18,5 | 14,3 | 9,5 | 31,2 | 0,78 / 0,75 |
| at_goal | lora1 | 26 | 3 | 12,1 | 21,4 | 12,2 | 25,4 | 0,85 / 0,79 |
| at_goal | lora3 | 26 | 3 | 11,4 | 10,7 | 12,2 | 25,4 | 0,87 / 0,79 |
| at_goal | ray | 34 | 4 | 15,0 | 16,6 | 8,7 | 23,2 | 0,70 / 0,75 |
| at_end | lora1 | 26 | 3 | 16,8 | 11,3 | 10,0 | 23,9 | 0,83 / 0,59 |
| at_end | lora3 | 26 | 3 | 16,6 | 8,3 | 10,0 | 23,9 | 0,81 / 0,59 |
| at_end | ray | 34 | 4 | 20,2 | 7,2 | 5,8 | 23,0 | 0,74 / 0,48 |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (26 grup; eşiği geçenlerin oranı 0,58)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 12 | 1 | 3 | 10 | 0,80 | 0,92 | 0,85 |
| her zaman uyar | 15 | 11 | 0 | 0 | 1,00 | 0,58 | 0,58 |
| kural türü benzerse uyar | 13 | 1 | 2 | 10 | 0,87 | 0,93 | 0,88 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (16 grup; eşiği geçenlerin oranı 0,44)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 6 | 1 | 1 | 8 | 0,86 | 0,86 | 0,88 |
| her zaman uyar | 7 | 9 | 0 | 0 | 1,00 | 0,44 | 0,44 |
| kural türü benzerse uyar | 5 | 1 | 2 | 8 | 0,71 | 0,83 | 0,81 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (26 grup; eşiği geçenlerin oranı 0,46)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 10 | 0 | 2 | 14 | 0,83 | 1,00 | 0,92 |
| her zaman uyar | 12 | 14 | 0 | 0 | 1,00 | 0,46 | 0,46 |
| kural türü benzerse uyar | 12 | 2 | 0 | 12 | 1,00 | 0,86 | 0,92 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (16 grup; eşiği geçenlerin oranı 0,25)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 4 | 0 | 0 | 12 | 1,00 | 1,00 | 1,00 |
| her zaman uyar | 4 | 12 | 0 | 0 | 1,00 | 0,25 | 0,25 |
| kural türü benzerse uyar | 4 | 2 | 0 | 10 | 1,00 | 0,67 | 0,88 |

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (34 grup; eşiği geçenlerin oranı 0,56)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 17 | 4 | 2 | 11 | 0,89 | 0,81 | 0,82 |
| her zaman uyar | 19 | 15 | 0 | 0 | 1,00 | 0,56 | 0,56 |
| kural türü benzerse uyar | 15 | 3 | 4 | 12 | 0,79 | 0,83 | 0,79 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (20 grup; eşiği geçenlerin oranı 0,35)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 7 | 3 | 0 | 10 | 1,00 | 0,70 | 0,85 |
| her zaman uyar | 7 | 13 | 0 | 0 | 1,00 | 0,35 | 0,35 |
| kural türü benzerse uyar | 5 | 3 | 2 | 10 | 0,71 | 0,62 | 0,75 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (34 grup; eşiği geçenlerin oranı 0,41)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 12 | 0 | 2 | 20 | 0,86 | 1,00 | 0,94 |
| her zaman uyar | 14 | 20 | 0 | 0 | 1,00 | 0,41 | 0,41 |
| kural türü benzerse uyar | 14 | 4 | 0 | 16 | 1,00 | 0,78 | 0,88 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (20 grup; eşiği geçenlerin oranı 0,20)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 4 | 0 | 0 | 16 | 1,00 | 1,00 | 1,00 |
| her zaman uyar | 4 | 16 | 0 | 0 | 1,00 | 0,20 | 0,20 |
| kural türü benzerse uyar | 4 | 4 | 0 | 12 | 1,00 | 0,50 | 0,80 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 2 | 2 | 2 | 8 | 3 | 5 | 2 | 0 | 1 | 1 | 1 | 0,92 |
| ayni-dil:ilgisiz | 2 | 2 | 2 | 14 | 6 | 13 | 10 | −1 | 2 | 2 | 2 | 1,05 |
| dil-gercek:benzer | 2 | 4 | 4 | 4 | 9 | 18 | 10 | 2 | 2 | 1 | 2 | 0,91 |
| dil-gercek:ilgisiz | 2 | 6 | 4 | 3 | 1 | 2 | 1 | 1 | 0 | 0 | 0 | – |
| dil:benzer | 2 | 4 | 4 | 7 | 19 | 24 | 16 | 3 | 2 | 0 | 2 | 0,83 |
| dil:ilgisiz | 2 | 6 | 4 | 10 | 2 | 6 | 2 | 0 | 1 | 1 | 1 | 0,82 |
| gercek | 2 | 4 | 4 | 4 | 23 | 74 | 55 | 64 | 4 | 0 | 0 | 0,12 |
| havuz | 2 | 2 | 2 | 6 | 42 | 85 | 73 | 78 | 2 | 0 | 0 | 0,09 |
| kardes | 2 | 4 | 4 | 6 | 43 | 86 | 69 | 83 | 4 | 0 | 0 | 0,03 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | Qwen3 | 1 | 1 | 11 | 7 | 11 | 4 | 1 | 1 | 1 | 1 | 0,92 |
| ayni-dil-gercek:ilgisiz | mGPT | 1 | 1 | 5 | −1 | −1 | 0 | 0 | 0 | 0 | 0 | – |
| ayni-dil:ilgisiz | Qwen3 | 1 | 1 | 19 | 10 | 14 | 6 | −3 | 1 | 1 | 1 | 1,22 |
| ayni-dil:ilgisiz | mGPT | 1 | 1 | 8 | 2 | 13 | 13 | 2 | 1 | 1 | 1 | 0,88 |
| dil-gercek:benzer | Qwen3 | 2 | 2 | 5 | 8 | 17 | 2 | 0 | 1 | 1 | 1 | 1,00 |
| dil-gercek:benzer | mGPT | 2 | 2 | 3 | 10 | 19 | 18 | 4 | 1 | 0 | 1 | 0,81 |
| dil-gercek:ilgisiz | Qwen3 | 3 | 2 | 4 | 2 | 3 | 1 | 1 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | mGPT | 3 | 2 | 2 | −1 | 1 | 1 | 0 | 0 | 0 | 0 | – |
| dil:benzer | Qwen3 | 2 | 2 | 6 | 17 | 25 | 12 | 1 | 1 | 0 | 1 | 0,93 |
| dil:benzer | mGPT | 2 | 2 | 7 | 20 | 23 | 20 | 5 | 1 | 0 | 1 | 0,73 |
| dil:ilgisiz | Qwen3 | 3 | 2 | 12 | 2 | 7 | 3 | 1 | 1 | 1 | 1 | 0,82 |
| dil:ilgisiz | mGPT | 3 | 2 | 7 | 2 | 5 | 2 | 0 | 0 | 0 | 0 | – |
| gercek | Qwen3 | 2 | 2 | 5 | 19 | 80 | 58 | 63 | 2 | 0 | 0 | 0,20 |
| gercek | mGPT | 2 | 2 | 3 | 27 | 68 | 52 | 66 | 2 | 0 | 0 | 0,04 |
| havuz | Qwen3 | 1 | 1 | 4 | 45 | 96 | 86 | 93 | 1 | 0 | 0 | 0,02 |
| havuz | mGPT | 1 | 1 | 8 | 40 | 75 | 60 | 63 | 1 | 0 | 0 | 0,16 |
| kardes | Qwen3 | 2 | 2 | 5 | 45 | 88 | 77 | 89 | 2 | 0 | 0 | −0,02 |
| kardes | mGPT | 2 | 2 | 8 | 41 | 83 | 61 | 77 | 2 | 0 | 0 | 0,08 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 2 | 0,93 | 0,03 | 0,06 | 0,05 | 0,00 |
| ayni-dil:ilgisiz | 2 | 0,91 | 0,16 | 0,25 | 0,18 | −0,02 |
| dil-gercek:benzer | 4 | 0,96 | 0,12 | 0,37 | 0,17 | −0,00 |
| dil-gercek:ilgisiz | 6 | 0,96 | 0,01 | 0,04 | 0,01 | −0,00 |
| dil:benzer | 4 | 0,91 | 0,36 | 0,55 | 0,38 | 0,01 |
| dil:ilgisiz | 6 | 0,87 | 0,07 | 0,19 | 0,09 | 0,03 |
| gercek | 4 | 0,96 | 0,49 | 1,62 | 1,21 | 1,42 |
| havuz | 2 | 0,94 | 1,01 | 1,81 | 1,53 | 1,63 |
| kardes | 4 | 0,91 | 0,96 | 1,94 | 1,56 | 1,88 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 2 | 2 / 2 | 3,3 [−0,7; 7,2] · [−0,7; 7,2] | 4,9 [−0,7; 10,6] · [−0,7; 10,6] | 0,4 [0,0; 0,8] · [0,0; 0,8] | 4,5 [−0,7; 9,7] · [−0,7; 9,7] |
| ayni-dil:ilgisiz | 2 | 2 / 2 | 6,0 [2,2; 9,8] · [2,2; 9,8] | 13,3 [12,8; 13,8] · [12,8; 13,8] | −0,7 [−3,0; 1,5] · [−3,0; 1,5] | 14,0 [11,3; 16,8] · [11,3; 16,8] |
| dil-gercek:benzer | 4 | 4 / 2 | 8,7 [0,0; 17,3] · [7,5; 9,8] | 17,9 [0,1; 35,7] · [16,6; 19,3] | 1,8 [−0,0; 5,4] · [−0,0; 3,6] | 16,1 [0,1; 32,1] · [15,7; 16,6] |
| dil-gercek:ilgisiz | 6 | 4 / 2 | 0,6 [−0,8; 2,2] · [−0,6; 1,9] | 2,0 [0,3; 4,0] · [0,5; 3,4] | 0,5 [−0,2; 1,5] · [−0,2; 1,2] | 1,4 [0,4; 2,5] · [0,7; 2,2] |
| dil:benzer | 4 | 4 / 2 | 18,8 [5,1; 32,5] · [17,2; 20,4] | 23,6 [6,6; 40,6] · [22,6; 24,6] | 3,0 [−0,4; 7,3] · [1,4; 4,6] | 20,6 [7,0; 34,2] · [18,0; 23,2] |
| dil:ilgisiz | 6 | 4 / 2 | 1,9 [1,2; 2,5] · [1,5; 2,3] | 5,6 [1,8; 8,1] · [4,5; 6,6] | 0,2 [−0,8; 1,1] · [−0,5; 0,9] | 5,4 [1,5; 7,3] · [5,0; 5,7] |
| gercek | 4 | 4 / 2 | 22,9 [16,0; 27,9] · [18,8; 27,1] | 74,3 [68,5; 81,4] · [68,5; 80,1] | 64,4 [54,7; 72,9] · [63,2; 65,6] | 9,9 [0,1; 26,7] · [2,9; 16,9] |
| havuz | 2 | 2 / 2 | 42,2 [39,7; 44,8] · [39,7; 44,8] | 85,2 [74,8; 95,6] · [74,8; 95,6] | 78,1 [63,0; 93,3] · [63,0; 93,3] | 7,1 [2,3; 11,8] · [2,3; 11,8] |
| kardes | 4 | 4 / 2 | 42,9 [38,5; 47,0] · [40,6; 45,1] | 85,7 [77,1; 94,2] · [83,5; 87,8] | 82,8 [76,4; 92,1] · [76,6; 89,0] | 2,9 [−2,1; 9,4] · [−1,1; 6,9] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 4 / 6 | 16,9 [3,9; 30,2] · [14,9; 18,9] | 18,0 [4,7; 33,1] · [17,9; 18,0] | 2,8 [−0,8; 8,2] · [0,5; 5,1] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 4 / 6 | 8,1 [−0,3; 16,6] · [5,7; 10,4] | 15,9 [−0,4; 33,0] · [13,1; 18,8] | 1,3 [−1,5; 5,6] · [−1,2; 3,7] |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · en_number [be_present] · ters | 5,7 | 0,382 (10) | 0,008 | 45 | 0,237 | 0,010 | 1: 0,00 · 3: 0,02 · 5: 0,08 · 7: 0,27 · 10: 0,38 · 15: 0,07 · 20: 0,02 · 30: 0,02 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-0.6B-Base · es_number [be] · ters | 6,3 | 0,132 (7) | 0,008 | 16 | 0,047 | 0,006 | 1: 0,00 · 3: 0,01 · 5: 0,05 · 7: 0,13 · 10: 0,11 · 15: 0,03 · 20: 0,01 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| mGPT · en_number [be_present] · ters | 5,7 | 0,489 (7) | 0,005 | 94 | 0,156 | 0,004 | 1: 0,00 · 3: 0,01 · 5: 0,11 · 7: 0,49 · 10: 0,42 · 15: 0,12 · 20: 0,06 · 30: 0,05 · 40: 0,03 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| mGPT · es_number [be] · ters | 6,3 | 0,140 (10) | 0,002 | 58 | 0,052 | 0,004 | 1: 0,00 · 3: 0,00 · 5: 0,04 · 7: 0,12 · 10: 0,14 · 15: 0,07 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,00 · 80: 0,00 · 160: 0,00 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · en_number [be_present] · ters | Tesla T4 · 32 | 45 | 23 | 47 | 24 | 229 | 142 | 16 |
| Qwen3-0.6B-Base · es_number [be] · ters | Tesla T4 · 32 | 45 | 19 | 40 | 27 | 230 | 139 | 16 |
| mGPT · en_number [be_present] · ters | Tesla T4 · 32 | 106 | 55 | 105 | 52 | 403 | 241 | 30 |
| mGPT · es_number [be] · ters | Tesla T4 · 32 | 89 | 46 | 91 | 54 | 379 | 223 | 28 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
