# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 26 | 3 | 2 | 0,2 | 0,9 | 0,8 | 1,0 | 0,98 / 0,47 |
| ters | lora1 | 0,50 | 26 | 3 | 2 | 1,3 | 3,4 | 2,7 | 2,1 | 0,89 / 0,51 |
| ters | lora1 | 0,75 | 26 | 3 | 2 | 3,6 | 8,1 | 4,9 | 3,6 | 0,90 / 0,52 |
| ters | lora1 | 1,00 | 26 | 3 | 2 | 5,3 | 16,3 | 7,6 | 2,6 | 0,87 / 0,72 |
| ters | lora3 | 0,25 | 34 | 4 | 2 | 0,2 | 0,9 | 0,9 | 0,8 | 0,98 / 0,38 |
| ters | lora3 | 0,50 | 34 | 4 | 2 | 1,9 | 3,3 | 2,1 | 1,8 | 0,94 / 0,50 |
| ters | lora3 | 0,75 | 34 | 4 | 2 | 5,6 | 7,6 | 3,8 | 2,9 | 0,85 / 0,62 |
| ters | lora3 | 1,00 | 26 | 3 | 2 | 6,4 | 16,3 | 7,6 | 2,6 | 0,87 / 0,72 |
| ters | ray | 0,25 | 34 | 4 | 2 | 1,1 | 0,9 | 0,9 | 0,8 | 0,61 / 0,38 |
| ters | ray | 0,50 | 34 | 4 | 2 | 4,0 | 3,3 | 2,1 | 1,8 | 0,84 / 0,50 |
| ters | ray | 0,75 | 34 | 4 | 2 | 5,7 | 7,6 | 3,8 | 2,9 | 0,76 / 0,62 |
| ters | ray | 1,00 | 34 | 4 | 2 | 9,1 | 15,1 | 6,2 | 2,4 | 0,78 / 0,73 |
| ters | ray | 1,50 | 8 | 1 | 1 | 15,9 | 19,0 | 19,0 | 2,8 | 0,55 / – |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| Qwen3-0.6B-Base | en_number [be_present] | 18 | 1,92 | 3,72 | kardes 48 → 98 → 90 → 97; havuz 44 → 95 → 86 → 94; dil:es_number 33 → 75 → 55 → 47; gercek:es_number 20 → 45 → 31 → 8; dil:es_gender 5 → 15 → 10 → 4; gercek:es_gender 5 → 11 → 3 → 5; dil:tr_harmony 1 → 3 → 0 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; gercek 14 → 91 → 76 → 54 |
| Qwen3-0.6B-Base | es_number [be] | 20 | 4,56 | 18,54 | kardes 42 → 78 → 68 → 80; dil:en_number 4 → 28 → 25 → 9; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 10 → 15 → 7 → 0; gercek:es_gender 8 → 13 → 7 → 3; dil:tr_harmony 1 → 2 → 1 → 0; gercek:tr_harmony 1 → 1 → 0 → 0; gercek 24 → 77 → 60 → 65 |
| mGPT | en_number [be_present] | 18 | 2,12 | 4,40 | kardes 45 → 92 → 75 → 89; havuz 40 → 83 → 65 → 75; dil:es_number 33 → 50 → 42 → 40; gercek:es_number 22 → 43 → 40 → 25; dil:es_gender 1 → 14 → 4 → −1; gercek:es_gender −2 → 2 → 1 → 0; dil:tr_harmony 3 → 5 → 3 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; gercek 26 → 69 → 64 → 64 |
| mGPT | es_number [be] | 11 | 2,83 | 16,36 | kardes 37 → 77 → 49 → 79; dil:en_number 12 → 46 → 45 → 5; gercek:en_number 0 → 43 → 42 → 0; dil:es_gender 2 → 15 → 16 → 2; gercek:es_gender −1 → −1 → −2 → 0; dil:tr_harmony 1 → 5 → 5 → 0; gercek:tr_harmony 0 → 0 → 1 → 0; gercek 29 → 69 → 50 → 64 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 26 | 3 | 2 | 0,12 | 0,14 | 0,09 | 0,52 | 0,03 | −0,12 | 0,97 / 0,84 | 0,79 / 0,67 |
| ters | lora1@0.25 | pay | başka dil | 16 | 3 | 2 | 0,12 | 0,16 | 0,09 | 0,37 | 0,03 | −0,12 | 0,98 / 0,69 | 0,69 / 0,42 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 26 | 3 | 2 | 6,2 | 7,6 | 5,3 | 16,3 | 2,6 | −5,3 | 0,84 / 0,72 | 0,73 / 0,66 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 16 | 3 | 2 | 3,5 | 5,5 | 3,8 | 8,6 | 1,9 | −2,2 | 0,93 / 0,53 | 0,80 / 0,49 |
| ters | lora1@0.5 | pay | hepsi | 26 | 3 | 2 | 0,10 | 0,14 | 0,08 | 0,52 | 0,03 | −0,10 | 0,98 / 0,84 | 0,86 / 0,67 |
| ters | lora1@0.5 | pay | başka dil | 16 | 3 | 2 | 0,10 | 0,16 | 0,09 | 0,37 | 0,03 | −0,10 | 0,98 / 0,69 | 0,76 / 0,42 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 26 | 3 | 2 | 5,9 | 7,6 | 5,2 | 16,3 | 2,6 | −4,8 | 0,85 / 0,72 | 0,76 / 0,66 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 16 | 3 | 2 | 3,5 | 5,5 | 3,7 | 8,6 | 1,9 | −1,9 | 0,92 / 0,53 | 0,81 / 0,49 |
| ters | lora1@0.75 | pay | hepsi | 26 | 3 | 2 | 0,06 | 0,14 | 0,07 | 0,52 | 0,03 | −0,06 | 0,98 / 0,84 | 0,93 / 0,67 |
| ters | lora1@0.75 | pay | başka dil | 16 | 3 | 2 | 0,07 | 0,16 | 0,09 | 0,37 | 0,03 | −0,06 | 0,96 / 0,69 | 0,88 / 0,42 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 26 | 3 | 2 | 5,4 | 7,6 | 4,9 | 16,3 | 2,6 | −3,8 | 0,88 / 0,72 | 0,80 / 0,66 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 16 | 3 | 2 | 3,4 | 5,5 | 3,5 | 8,6 | 1,9 | −1,0 | 0,90 / 0,53 | 0,85 / 0,49 |
| ters | lora1@lin | pay | hepsi | 26 | 3 | 2 | 0,05 | 0,14 | 0,07 | 0,52 | 0,03 | −0,02 | 0,98 / 0,84 | 0,96 / 0,67 |
| ters | lora1@lin | pay | başka dil | 16 | 3 | 2 | 0,05 | 0,16 | 0,08 | 0,37 | 0,03 | −0,03 | 0,96 / 0,69 | 0,93 / 0,42 |
| ters | lora1@lin | yanlış (puan) | hepsi | 26 | 3 | 2 | 4,7 | 7,6 | 4,8 | 16,3 | 2,6 | −2,3 | 0,92 / 0,72 | 0,84 / 0,66 |
| ters | lora1@lin | yanlış (puan) | başka dil | 16 | 3 | 2 | 3,1 | 5,5 | 3,4 | 8,6 | 1,9 | 0,1 | 0,90 / 0,53 | 0,87 / 0,49 |
| ters | lora1@quad | pay | hepsi | 26 | 3 | 2 | 0,05 | 0,14 | 0,07 | 0,52 | 0,03 | −0,00 | 0,97 / 0,84 | 0,96 / 0,67 |
| ters | lora1@quad | pay | başka dil | 16 | 3 | 2 | 0,05 | 0,16 | 0,08 | 0,37 | 0,03 | −0,00 | 0,94 / 0,69 | 0,94 / 0,42 |
| ters | lora1@quad | yanlış (puan) | hepsi | 26 | 3 | 2 | 4,9 | 7,6 | 4,8 | 16,3 | 2,6 | −1,6 | 0,93 / 0,72 | 0,85 / 0,66 |
| ters | lora1@quad | yanlış (puan) | başka dil | 16 | 3 | 2 | 3,2 | 5,5 | 3,3 | 8,6 | 1,9 | 0,7 | 0,90 / 0,53 | 0,87 / 0,49 |
| ters | lora3@0.25 | pay | hepsi | 34 | 4 | 2 | 0,15 | 0,10 | 0,10 | 0,48 | 0,04 | −0,11 | 0,96 / 0,88 | 0,68 / 0,84 |
| ters | lora3@0.25 | pay | başka dil | 20 | 4 | 2 | 0,11 | 0,15 | 0,09 | 0,33 | 0,03 | −0,11 | 0,97 / 0,68 | 0,72 / 0,55 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,6 | 6,2 | 5,2 | 15,1 | 2,4 | −5,6 | 0,81 / 0,73 | 0,64 / 0,78 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,3 | 5,8 | 4,0 | 7,2 | 1,7 | −2,1 | 0,90 / 0,41 | 0,73 / 0,46 |
| ters | lora3@0.5 | pay | hepsi | 34 | 4 | 2 | 0,11 | 0,10 | 0,09 | 0,48 | 0,04 | −0,07 | 0,95 / 0,88 | 0,83 / 0,84 |
| ters | lora3@0.5 | pay | başka dil | 20 | 4 | 2 | 0,09 | 0,15 | 0,11 | 0,33 | 0,03 | −0,07 | 0,91 / 0,68 | 0,80 / 0,55 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,0 | 6,2 | 5,0 | 15,1 | 2,4 | −4,3 | 0,84 / 0,73 | 0,71 / 0,78 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,7 | 5,8 | 4,3 | 7,2 | 1,7 | −1,3 | 0,92 / 0,41 | 0,71 / 0,46 |
| ters | lora3@0.75 | pay | hepsi | 34 | 4 | 2 | 0,11 | 0,10 | 0,10 | 0,48 | 0,04 | 0,02 | 0,86 / 0,88 | 0,75 / 0,84 |
| ters | lora3@0.75 | pay | başka dil | 20 | 4 | 2 | 0,12 | 0,15 | 0,13 | 0,33 | 0,03 | 0,02 | 0,70 / 0,68 | 0,52 / 0,55 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,1 | 6,2 | 4,8 | 15,1 | 2,4 | −1,4 | 0,85 / 0,73 | 0,73 / 0,78 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 20 | 4 | 2 | 4,8 | 5,8 | 4,8 | 7,2 | 1,7 | 1,0 | 0,86 / 0,41 | 0,54 / 0,46 |
| ters | lora3@lin | pay | hepsi | 34 | 4 | 2 | 0,15 | 0,10 | 0,12 | 0,48 | 0,04 | 0,12 | 0,73 / 0,88 | 0,31 / 0,84 |
| ters | lora3@lin | pay | başka dil | 20 | 4 | 2 | 0,16 | 0,15 | 0,15 | 0,33 | 0,03 | 0,11 | 0,58 / 0,68 | −0,33 / 0,55 |
| ters | lora3@lin | yanlış (puan) | hepsi | 34 | 4 | 2 | 8,0 | 6,2 | 5,7 | 15,1 | 2,4 | 2,4 | 0,75 / 0,73 | 0,52 / 0,78 |
| ters | lora3@lin | yanlış (puan) | başka dil | 20 | 4 | 2 | 7,4 | 5,8 | 6,2 | 7,2 | 1,7 | 4,8 | 0,57 / 0,41 | −0,25 / 0,46 |
| ters | lora3@quad | pay | hepsi | 34 | 4 | 2 | 0,18 | 0,10 | 0,14 | 0,48 | 0,04 | 0,16 | 0,65 / 0,88 | 0,04 / 0,84 |
| ters | lora3@quad | pay | başka dil | 20 | 4 | 2 | 0,18 | 0,15 | 0,16 | 0,33 | 0,03 | 0,16 | 0,47 / 0,68 | −0,88 / 0,55 |
| ters | lora3@quad | yanlış (puan) | hepsi | 34 | 4 | 2 | 8,2 | 6,2 | 5,9 | 15,1 | 2,4 | 3,7 | 0,75 / 0,73 | 0,48 / 0,78 |
| ters | lora3@quad | yanlış (puan) | başka dil | 20 | 4 | 2 | 8,2 | 5,8 | 6,6 | 7,2 | 1,7 | 6,1 | 0,53 / 0,41 | −0,49 / 0,46 |
| ters | ray@0.25 | pay | hepsi | 34 | 4 | 2 | 0,18 | 0,10 | 0,12 | 0,48 | 0,04 | 0,02 | 0,67 / 0,88 | 0,32 / 0,84 |
| ters | ray@0.25 | pay | başka dil | 20 | 4 | 2 | 0,16 | 0,15 | 0,12 | 0,33 | 0,03 | 0,06 | 0,57 / 0,68 | 0,24 / 0,55 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 34 | 4 | 2 | 7,7 | 6,2 | 5,2 | 15,1 | 2,4 | −1,5 | 0,70 / 0,73 | 0,54 / 0,78 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 20 | 4 | 2 | 5,8 | 5,8 | 4,6 | 7,2 | 1,7 | 2,3 | 0,76 / 0,41 | 0,41 / 0,46 |
| ters | ray@0.5 | pay | hepsi | 34 | 4 | 2 | 0,21 | 0,10 | 0,13 | 0,48 | 0,04 | 0,07 | 0,59 / 0,88 | −0,03 / 0,84 |
| ters | ray@0.5 | pay | başka dil | 20 | 4 | 2 | 0,20 | 0,15 | 0,14 | 0,33 | 0,03 | 0,11 | 0,39 / 0,68 | −0,68 / 0,55 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 34 | 4 | 2 | 10,0 | 6,2 | 6,6 | 15,1 | 2,4 | 1,6 | 0,64 / 0,73 | 0,20 / 0,78 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 20 | 4 | 2 | 8,4 | 5,8 | 6,0 | 7,2 | 1,7 | 5,0 | 0,60 / 0,41 | −0,61 / 0,46 |
| ters | ray@0.75 | pay | hepsi | 34 | 4 | 2 | 0,20 | 0,10 | 0,13 | 0,48 | 0,04 | 0,10 | 0,58 / 0,88 | 0,10 / 0,84 |
| ters | ray@0.75 | pay | başka dil | 20 | 4 | 2 | 0,20 | 0,15 | 0,14 | 0,33 | 0,03 | 0,15 | 0,36 / 0,68 | −0,61 / 0,55 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 34 | 4 | 2 | 10,6 | 6,2 | 6,7 | 15,1 | 2,4 | 2,5 | 0,64 / 0,73 | 0,15 / 0,78 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 20 | 4 | 2 | 8,8 | 5,8 | 6,1 | 7,2 | 1,7 | 5,9 | 0,68 / 0,41 | −0,60 / 0,46 |
| ters | ray@lin | pay | hepsi | 34 | 4 | 2 | 0,20 | 0,10 | 0,12 | 0,48 | 0,04 | 0,12 | 0,57 / 0,88 | 0,13 / 0,84 |
| ters | ray@lin | pay | başka dil | 20 | 4 | 2 | 0,20 | 0,15 | 0,14 | 0,33 | 0,03 | 0,18 | 0,37 / 0,68 | −0,69 / 0,55 |
| ters | ray@lin | yanlış (puan) | hepsi | 34 | 4 | 2 | 10,7 | 6,2 | 6,8 | 15,1 | 2,4 | 3,3 | 0,64 / 0,73 | 0,13 / 0,78 |
| ters | ray@lin | yanlış (puan) | başka dil | 20 | 4 | 2 | 9,5 | 5,8 | 6,4 | 7,2 | 1,7 | 7,1 | 0,67 / 0,41 | −0,76 / 0,46 |
| ters | ray@quad | pay | hepsi | 34 | 4 | 2 | 0,16 | 0,10 | 0,10 | 0,48 | 0,04 | 0,10 | 0,76 / 0,88 | 0,53 / 0,84 |
| ters | ray@quad | pay | başka dil | 20 | 4 | 2 | 0,17 | 0,15 | 0,12 | 0,33 | 0,03 | 0,16 | 0,70 / 0,68 | 0,11 / 0,55 |
| ters | ray@quad | yanlış (puan) | hepsi | 34 | 4 | 2 | 8,6 | 6,2 | 6,2 | 15,1 | 2,4 | 1,7 | 0,72 / 0,73 | 0,45 / 0,78 |
| ters | ray@quad | yanlış (puan) | başka dil | 20 | 4 | 2 | 7,2 | 5,8 | 5,3 | 7,2 | 1,7 | 5,4 | 0,78 / 0,41 | 0,27 / 0,46 |
| ters | adim1@- | pay | hepsi | 34 | 4 | 2 | 0,16 | 0,10 | 0,10 | 0,48 | 0,04 | −0,14 | 0,94 / 0,88 | 0,59 / 0,84 |
| ters | adim1@- | pay | başka dil | 20 | 4 | 2 | 0,12 | 0,15 | 0,09 | 0,33 | 0,03 | −0,12 | 0,97 / 0,68 | 0,66 / 0,55 |
| ters | adim1@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,8 | 6,2 | 5,3 | 15,1 | 2,4 | −6,1 | 0,81 / 0,73 | 0,59 / 0,78 |
| ters | adim1@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,9 | 5,8 | 3,8 | 7,2 | 1,7 | −1,8 | 0,89 / 0,41 | 0,82 / 0,46 |
| ters | adim2@- | pay | hepsi | 34 | 4 | 2 | 0,16 | 0,10 | 0,10 | 0,48 | 0,04 | −0,11 | 0,94 / 0,88 | 0,57 / 0,84 |
| ters | adim2@- | pay | başka dil | 20 | 4 | 2 | 0,11 | 0,15 | 0,09 | 0,33 | 0,03 | −0,11 | 0,97 / 0,68 | 0,73 / 0,55 |
| ters | adim2@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,8 | 6,2 | 5,2 | 15,1 | 2,4 | −5,6 | 0,83 / 0,73 | 0,60 / 0,78 |
| ters | adim2@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,2 | 5,8 | 4,0 | 7,2 | 1,7 | −2,1 | 0,92 / 0,41 | 0,75 / 0,46 |
| ters | adim3@- | pay | hepsi | 34 | 4 | 2 | 0,13 | 0,10 | 0,09 | 0,48 | 0,04 | −0,09 | 0,96 / 0,88 | 0,73 / 0,84 |
| ters | adim3@- | pay | başka dil | 20 | 4 | 2 | 0,10 | 0,15 | 0,09 | 0,33 | 0,03 | −0,10 | 0,97 / 0,68 | 0,78 / 0,55 |
| ters | adim3@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,2 | 6,2 | 5,0 | 15,1 | 2,4 | −5,0 | 0,83 / 0,73 | 0,67 / 0,78 |
| ters | adim3@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,3 | 5,8 | 4,0 | 7,2 | 1,7 | −1,8 | 0,90 / 0,41 | 0,75 / 0,46 |
| ters | adim5@- | pay | hepsi | 34 | 4 | 2 | 0,02 | 0,10 | 0,05 | 0,48 | 0,04 | −0,02 | 1,00 / 0,88 | 0,99 / 0,84 |
| ters | adim5@- | pay | başka dil | 20 | 4 | 2 | 0,02 | 0,15 | 0,07 | 0,33 | 0,03 | −0,02 | 1,00 / 0,68 | 0,99 / 0,55 |
| ters | adim5@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 4,4 | 6,2 | 4,1 | 15,1 | 2,4 | −2,3 | 0,92 / 0,73 | 0,86 / 0,78 |
| ters | adim5@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,9 | 5,8 | 3,6 | 7,2 | 1,7 | 0,3 | 0,85 / 0,41 | 0,85 / 0,46 |
| ters | adim8@- | pay | hepsi | 34 | 4 | 2 | 0,08 | 0,10 | 0,05 | 0,48 | 0,04 | 0,06 | 0,98 / 0,88 | 0,90 / 0,84 |
| ters | adim8@- | pay | başka dil | 20 | 4 | 2 | 0,09 | 0,15 | 0,07 | 0,33 | 0,03 | 0,09 | 0,99 / 0,68 | 0,79 / 0,55 |
| ters | adim8@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 5,5 | 6,2 | 4,6 | 15,1 | 2,4 | 0,7 | 0,91 / 0,73 | 0,80 / 0,78 |
| ters | adim8@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 4,8 | 5,8 | 3,9 | 7,2 | 1,7 | 3,5 | 0,84 / 0,41 | 0,62 / 0,46 |
| ters | prova@0.1 | pay | hepsi | 34 | 4 | 2 | 0,16 | 0,10 | 0,10 | 0,48 | 0,04 | −0,12 | 0,94 / 0,88 | 0,57 / 0,84 |
| ters | prova@0.1 | pay | başka dil | 20 | 4 | 2 | 0,11 | 0,15 | 0,09 | 0,33 | 0,03 | −0,11 | 0,97 / 0,68 | 0,73 / 0,55 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,8 | 6,2 | 5,3 | 15,1 | 2,4 | −5,8 | 0,80 / 0,73 | 0,59 / 0,78 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,1 | 5,8 | 3,9 | 7,2 | 1,7 | −2,0 | 0,89 / 0,41 | 0,77 / 0,46 |
| ters | prova@0.25 | pay | hepsi | 34 | 4 | 2 | 0,14 | 0,10 | 0,09 | 0,48 | 0,04 | −0,11 | 0,96 / 0,88 | 0,69 / 0,84 |
| ters | prova@0.25 | pay | başka dil | 20 | 4 | 2 | 0,11 | 0,15 | 0,09 | 0,33 | 0,03 | −0,11 | 0,98 / 0,68 | 0,73 / 0,55 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,5 | 6,2 | 5,2 | 15,1 | 2,4 | −5,5 | 0,83 / 0,73 | 0,64 / 0,78 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,3 | 5,8 | 4,0 | 7,2 | 1,7 | −2,1 | 0,89 / 0,41 | 0,74 / 0,46 |
| ters | prova@0.5 | pay | hepsi | 34 | 4 | 2 | 0,11 | 0,10 | 0,08 | 0,48 | 0,04 | −0,10 | 0,98 / 0,88 | 0,83 / 0,84 |
| ters | prova@0.5 | pay | başka dil | 20 | 4 | 2 | 0,10 | 0,15 | 0,09 | 0,33 | 0,03 | −0,10 | 0,98 / 0,68 | 0,78 / 0,55 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 34 | 4 | 2 | 5,9 | 6,2 | 5,0 | 15,1 | 2,4 | −5,0 | 0,83 / 0,73 | 0,72 / 0,78 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,2 | 5,8 | 4,0 | 7,2 | 1,7 | −1,9 | 0,89 / 0,41 | 0,75 / 0,46 |
| ters | prova@0.75 | pay | hepsi | 34 | 4 | 2 | 0,07 | 0,10 | 0,07 | 0,48 | 0,04 | −0,06 | 0,99 / 0,88 | 0,93 / 0,84 |
| ters | prova@0.75 | pay | başka dil | 20 | 4 | 2 | 0,07 | 0,15 | 0,09 | 0,33 | 0,03 | −0,07 | 0,98 / 0,68 | 0,89 / 0,55 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 34 | 4 | 2 | 5,1 | 6,2 | 4,5 | 15,1 | 2,4 | −3,8 | 0,87 / 0,73 | 0,80 / 0,78 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,1 | 5,8 | 3,8 | 7,2 | 1,7 | −1,1 | 0,88 / 0,41 | 0,80 / 0,46 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 26 | 3 | 0,10 | 0,86 | 0,98 | 5,9 | 0,76 |
| ilk 1 adım | 1,0 | 26 | 3 | 0,14 | 0,75 | 0,96 | 6,2 | 0,71 |
| ilk 2 adım | 2,0 | 26 | 3 | 0,14 | 0,69 | 0,96 | 6,3 | 0,71 |
| ilk 3 adım | 3,0 | 26 | 3 | 0,12 | 0,79 | 0,96 | 6,0 | 0,74 |
| ilk 5 adım | 5,0 | 26 | 3 | 0,02 | 1,00 | 1,00 | 4,7 | 0,86 |
| ilk 8 adım | 8,0 | 26 | 3 | 0,08 | 0,89 | 0,97 | 6,4 | 0,78 |
| prova: doz 0,1 olana kadar | 1,9 | 26 | 3 | 0,14 | 0,71 | 0,96 | 6,4 | 0,70 |
| prova: doz 0,25 olana kadar | 2,8 | 26 | 3 | 0,13 | 0,78 | 0,97 | 6,2 | 0,71 |
| prova: doz 0,5 olana kadar | 3,7 | 26 | 3 | 0,11 | 0,85 | 0,98 | 5,9 | 0,74 |
| prova: doz 0,75 olana kadar | 4,5 | 26 | 3 | 0,07 | 0,94 | 0,98 | 5,4 | 0,79 |

Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası 0,14, yanlış hatası 7,6 puan; 'değişmez' yanlış hatası 16,3 puan; tohum tavanı pay 0,03, yanlış 2,6 puan. Tam düzeltme 160 adımdır. Dokunulan biçimde kural ortalama 5,8. adımda siliniyor (en erken 5, en geç 6; ölçülen adımlarla): kısa prova o ana birkaç adım kala biter.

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
| at_peak | lora1 | 26 | 3 | 22,9 | 24,9 | 13,5 | 40,3 | 0,83 / 0,82 |
| at_peak | lora3 | 26 | 3 | 20,7 | 11,2 | 13,5 | 40,3 | 0,90 / 0,82 |
| at_peak | ray | 34 | 4 | 23,8 | 21,5 | 9,9 | 37,1 | 0,68 / 0,86 |
| at_goal | lora1 | 26 | 3 | 16,5 | 16,8 | 12,8 | 33,0 | 0,79 / 0,84 |
| at_goal | lora3 | 26 | 3 | 14,2 | 11,1 | 12,8 | 33,0 | 0,88 / 0,84 |
| at_goal | ray | 34 | 4 | 18,8 | 15,3 | 10,4 | 30,2 | 0,63 / 0,81 |
| at_end | lora1 | 26 | 3 | 15,0 | 12,2 | 11,7 | 29,0 | 0,90 / 0,79 |
| at_end | lora3 | 26 | 3 | 16,1 | 9,5 | 11,7 | 29,0 | 0,94 / 0,79 |
| at_end | ray | 34 | 4 | 18,2 | 8,7 | 6,8 | 26,8 | 0,77 / 0,74 |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (26 grup; eşiği geçenlerin oranı 0,62)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 12 | 1 | 4 | 9 | 0,75 | 0,92 | 0,81 |
| her zaman uyar | 16 | 10 | 0 | 0 | 1,00 | 0,62 | 0,62 |
| kural türü benzerse uyar | 13 | 1 | 3 | 9 | 0,81 | 0,93 | 0,85 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (16 grup; eşiği geçenlerin oranı 0,50)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 6 | 1 | 2 | 7 | 0,75 | 0,86 | 0,81 |
| her zaman uyar | 8 | 8 | 0 | 0 | 1,00 | 0,50 | 0,50 |
| kural türü benzerse uyar | 5 | 1 | 3 | 7 | 0,62 | 0,83 | 0,75 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (26 grup; eşiği geçenlerin oranı 0,50)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 10 | 0 | 3 | 13 | 0,77 | 1,00 | 0,88 |
| her zaman uyar | 13 | 13 | 0 | 0 | 1,00 | 0,50 | 0,50 |
| kural türü benzerse uyar | 13 | 1 | 0 | 12 | 1,00 | 0,93 | 0,96 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (16 grup; eşiği geçenlerin oranı 0,31)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 4 | 0 | 1 | 11 | 0,80 | 1,00 | 0,94 |
| her zaman uyar | 5 | 11 | 0 | 0 | 1,00 | 0,31 | 0,31 |
| kural türü benzerse uyar | 5 | 1 | 0 | 10 | 1,00 | 0,83 | 0,94 |

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (34 grup; eşiği geçenlerin oranı 0,62)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 19 | 2 | 2 | 11 | 0,90 | 0,90 | 0,88 |
| her zaman uyar | 21 | 13 | 0 | 0 | 1,00 | 0,62 | 0,62 |
| kural türü benzerse uyar | 16 | 2 | 5 | 11 | 0,76 | 0,89 | 0,79 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (20 grup; eşiği geçenlerin oranı 0,45)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 9 | 1 | 0 | 10 | 1,00 | 0,90 | 0,95 |
| her zaman uyar | 9 | 11 | 0 | 0 | 1,00 | 0,45 | 0,45 |
| kural türü benzerse uyar | 6 | 2 | 3 | 9 | 0,67 | 0,75 | 0,75 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (34 grup; eşiği geçenlerin oranı 0,47)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 12 | 0 | 4 | 18 | 0,75 | 1,00 | 0,88 |
| her zaman uyar | 16 | 18 | 0 | 0 | 1,00 | 0,47 | 0,47 |
| kural türü benzerse uyar | 15 | 3 | 1 | 15 | 0,94 | 0,83 | 0,88 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (20 grup; eşiği geçenlerin oranı 0,25)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 4 | 0 | 1 | 15 | 0,80 | 1,00 | 0,95 |
| her zaman uyar | 5 | 15 | 0 | 0 | 1,00 | 0,25 | 0,25 |
| kural türü benzerse uyar | 5 | 3 | 0 | 12 | 1,00 | 0,62 | 0,85 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 2 | 2 | 2 | 8 | 4 | 6 | 2 | 1 | 1 | 1 | 1 | 0,81 |
| ayni-dil:ilgisiz | 2 | 2 | 2 | 14 | 6 | 15 | 12 | 1 | 2 | 2 | 2 | 0,94 |
| dil-gercek:benzer | 2 | 4 | 4 | 4 | 10 | 33 | 28 | 8 | 3 | 1 | 2 | 0,74 |
| dil-gercek:ilgisiz | 2 | 6 | 4 | 3 | 1 | 2 | 1 | 1 | 1 | 0 | 1 | 0,54 |
| dil:benzer | 2 | 4 | 4 | 7 | 20 | 50 | 42 | 25 | 4 | 0 | 2 | 0,54 |
| dil:ilgisiz | 2 | 6 | 4 | 10 | 2 | 7 | 4 | 1 | 2 | 1 | 2 | 0,89 |
| gercek | 2 | 4 | 4 | 4 | 23 | 77 | 62 | 62 | 4 | 0 | 0 | 0,18 |
| havuz | 2 | 2 | 2 | 6 | 42 | 89 | 75 | 85 | 2 | 0 | 0 | 0,05 |
| kardes | 2 | 4 | 4 | 6 | 43 | 86 | 71 | 86 | 4 | 0 | 0 | 0,00 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | Qwen3 | 1 | 1 | 11 | 8 | 13 | 7 | 3 | 1 | 1 | 1 | 0,81 |
| ayni-dil-gercek:ilgisiz | mGPT | 1 | 1 | 5 | −1 | −1 | −2 | 0 | 0 | 0 | 0 | – |
| ayni-dil:ilgisiz | Qwen3 | 1 | 1 | 19 | 10 | 15 | 7 | 0 | 1 | 1 | 1 | 1,01 |
| ayni-dil:ilgisiz | mGPT | 1 | 1 | 8 | 2 | 15 | 16 | 2 | 1 | 1 | 1 | 0,87 |
| dil-gercek:benzer | Qwen3 | 2 | 2 | 5 | 10 | 23 | 15 | 4 | 1 | 0 | 1 | 0,83 |
| dil-gercek:benzer | mGPT | 2 | 2 | 3 | 11 | 43 | 41 | 13 | 2 | 1 | 1 | 0,70 |
| dil-gercek:ilgisiz | Qwen3 | 3 | 2 | 4 | 2 | 4 | 1 | 2 | 1 | 0 | 1 | 0,54 |
| dil-gercek:ilgisiz | mGPT | 3 | 2 | 2 | −1 | 1 | 1 | 0 | 0 | 0 | 0 | – |
| dil:benzer | Qwen3 | 2 | 2 | 6 | 18 | 51 | 40 | 28 | 2 | 0 | 1 | 0,52 |
| dil:benzer | mGPT | 2 | 2 | 7 | 23 | 48 | 44 | 22 | 2 | 0 | 1 | 0,55 |
| dil:ilgisiz | Qwen3 | 3 | 2 | 12 | 2 | 7 | 4 | 2 | 1 | 0 | 1 | 0,72 |
| dil:ilgisiz | mGPT | 3 | 2 | 7 | 2 | 8 | 4 | 0 | 1 | 1 | 1 | 1,05 |
| gercek | Qwen3 | 2 | 2 | 5 | 19 | 84 | 68 | 60 | 2 | 0 | 0 | 0,28 |
| gercek | mGPT | 2 | 2 | 3 | 28 | 69 | 57 | 64 | 2 | 0 | 0 | 0,07 |
| havuz | Qwen3 | 1 | 1 | 4 | 44 | 95 | 86 | 94 | 1 | 0 | 0 | 0,01 |
| havuz | mGPT | 1 | 1 | 8 | 40 | 83 | 65 | 75 | 1 | 0 | 0 | 0,10 |
| kardes | Qwen3 | 2 | 2 | 5 | 45 | 88 | 79 | 88 | 2 | 0 | 0 | −0,01 |
| kardes | mGPT | 2 | 2 | 8 | 41 | 85 | 62 | 84 | 2 | 0 | 0 | 0,01 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 2 | 0,93 | 0,03 | 0,10 | 0,09 | 0,01 |
| ayni-dil:ilgisiz | 2 | 0,91 | 0,17 | 0,33 | 0,28 | 0,05 |
| dil-gercek:benzer | 4 | 0,96 | 0,17 | 0,68 | 0,57 | 0,15 |
| dil-gercek:ilgisiz | 6 | 0,96 | 0,01 | 0,06 | 0,03 | 0,01 |
| dil:benzer | 4 | 0,91 | 0,43 | 1,18 | 1,01 | 0,63 |
| dil:ilgisiz | 6 | 0,87 | 0,07 | 0,22 | 0,13 | 0,04 |
| gercek | 4 | 0,96 | 0,49 | 1,70 | 1,33 | 1,38 |
| havuz | 2 | 0,94 | 1,01 | 1,91 | 1,55 | 1,78 |
| kardes | 4 | 0,91 | 0,96 | 1,96 | 1,59 | 1,95 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 2 | 2 / 2 | 3,5 [−0,7; 7,8] · [−0,7; 7,8] | 6,2 [−0,7; 13,1] · [−0,7; 13,1] | 1,4 [0,3; 2,5] · [0,3; 2,5] | 4,8 [−1,0; 10,6] · [−1,0; 10,6] |
| ayni-dil:ilgisiz | 2 | 2 / 2 | 6,2 [2,2; 10,2] · [2,2; 10,2] | 15,0 [14,7; 15,3] · [14,7; 15,3] | 1,0 [−0,1; 2,0] · [−0,1; 2,0] | 14,0 [13,2; 14,8] · [13,2; 14,8] |
| dil-gercek:benzer | 4 | 4 / 2 | 10,5 [0,0; 20,9] · [9,8; 11,1] | 32,7 [10,8; 44,5] · [22,7; 42,6] | 8,3 [0,0; 18,9] · [3,9; 12,6] | 24,4 [8,8; 39,9] · [18,7; 30,0] |
| dil-gercek:ilgisiz | 6 | 4 / 2 | 0,7 [−0,8; 2,3] · [−0,6; 1,9] | 2,4 [0,7; 4,6] · [1,0; 3,8] | 0,8 [−0,1; 2,2] · [−0,1; 1,8] | 1,6 [0,6; 2,4] · [1,1; 2,0] |
| dil:benzer | 4 | 4 / 2 | 20,3 [7,7; 33,0] · [18,2; 22,5] | 49,6 [33,5; 67,3] · [47,9; 51,3] | 25,1 [6,9; 43,2] · [22,1; 28,0] | 24,5 [14,6; 35,6] · [23,3; 25,7] |
| dil:ilgisiz | 6 | 4 / 2 | 2,0 [1,3; 2,6] · [1,7; 2,3] | 7,4 [3,5; 9,3] · [6,6; 8,1] | 0,7 [−0,3; 2,0] · [−0,3; 1,7] | 6,6 [3,2; 9,2] · [4,9; 8,4] |
| gercek | 4 | 4 / 2 | 23,4 [17,1; 28,0] · [19,2; 27,7] | 76,6 [68,9; 85,8] · [68,9; 84,3] | 61,7 [56,8; 64,5] · [59,6; 63,8] | 14,9 [5,1; 29,1] · [5,1; 24,7] |
| havuz | 2 | 2 / 2 | 42,1 [39,6; 44,5] · [39,6; 44,5] | 89,0 [82,7; 95,2] · [82,7; 95,2] | 84,5 [74,8; 94,2] · [74,8; 94,2] | 4,4 [1,0; 7,9] · [1,0; 7,9] |
| kardes | 4 | 4 / 2 | 42,9 [38,7; 46,7] · [40,7; 45,0] | 86,4 [77,8; 95,0] · [84,8; 88,0] | 86,1 [79,1; 93,0] · [83,7; 88,4] | 0,4 [−1,3; 2,4] · [−0,4; 1,1] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 4 / 6 | 18,4 [6,4; 30,7] · [15,9; 20,8] | 42,2 [29,9; 58,9] · [39,7; 44,7] | 24,3 [6,7; 42,2] · [22,4; 26,3] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 4 / 6 | 9,8 [−0,3; 20,1] · [7,9; 11,7] | 30,2 [9,7; 41,6] · [18,8; 41,6] | 7,4 [−0,1; 19,0] · [2,1; 12,7] |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · en_number [be_present] · ters | 5,7 | 0,561 (10) | 0,007 | 82 | 0,267 | 0,008 | 1: 0,00 · 3: 0,02 · 5: 0,08 · 7: 0,30 · 10: 0,56 · 15: 0,15 · 20: 0,03 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-0.6B-Base · es_number [be] · ters | 6,3 | 0,208 (10) | 0,008 | 25 | 0,062 | 0,005 | 1: 0,00 · 3: 0,02 · 5: 0,06 · 7: 0,16 · 10: 0,21 · 15: 0,09 · 20: 0,03 · 30: 0,02 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| mGPT · en_number [be_present] · ters | 5,7 | 0,752 (10) | 0,005 | 148 | 0,202 | 0,003 | 1: 0,00 · 3: 0,01 · 5: 0,11 · 7: 0,62 · 10: 0,75 · 15: 0,26 · 20: 0,10 · 30: 0,06 · 40: 0,05 · 60: 0,02 · 80: 0,01 · 160: 0,01 |
| mGPT · es_number [be] · ters | 6,0 | 0,381 (10) | 0,004 | 97 | 0,108 | 0,006 | 1: 0,00 · 3: 0,00 · 5: 0,04 · 7: 0,17 · 10: 0,38 · 15: 0,19 · 20: 0,03 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,00 · 160: 0,00 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · en_number [be_present] · ters | Tesla T4 · 32 | 66 | 36 | 68 | 29 | 223 | 155 | 17 |
| Qwen3-0.6B-Base · es_number [be] · ters | Tesla T4 · 32 | 80 | 23 | 45 | 27 | 221 | 150 | 16 |
| mGPT · en_number [be_present] · ters | Tesla T4 · 32 | 107 | 57 | 107 | 48 | 360 | 241 | 28 |
| mGPT · es_number [be] · ters | Tesla T4 · 32 | 88 | 49 | 93 | 50 | 332 | 223 | 25 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
