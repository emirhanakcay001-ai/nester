# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 26 | 3 | 2 | 0,2 | 0,9 | 0,8 | 1,0 | 0,98 / 0,47 |
| ters | lora1 | 0,50 | 26 | 3 | 2 | 1,3 | 3,4 | 2,7 | 2,1 | 0,89 / 0,52 |
| ters | lora1 | 0,75 | 26 | 3 | 2 | 3,6 | 8,1 | 4,9 | 3,6 | 0,89 / 0,52 |
| ters | lora1 | 1,00 | 26 | 3 | 2 | 5,3 | 16,3 | 7,6 | 2,6 | 0,87 / 0,72 |
| ters | lora3 | 0,25 | 34 | 4 | 2 | 0,3 | 0,9 | 0,9 | 0,8 | 0,98 / 0,38 |
| ters | lora3 | 0,50 | 34 | 4 | 2 | 1,9 | 3,3 | 2,1 | 1,8 | 0,94 / 0,50 |
| ters | lora3 | 0,75 | 34 | 4 | 2 | 5,6 | 7,6 | 3,8 | 2,9 | 0,85 / 0,61 |
| ters | lora3 | 1,00 | 26 | 3 | 2 | 6,4 | 16,3 | 7,6 | 2,6 | 0,87 / 0,72 |
| ters | ray | 0,25 | 34 | 4 | 2 | 1,1 | 0,9 | 0,9 | 0,8 | 0,61 / 0,38 |
| ters | ray | 0,50 | 34 | 4 | 2 | 4,0 | 3,3 | 2,1 | 1,8 | 0,82 / 0,50 |
| ters | ray | 0,75 | 34 | 4 | 2 | 5,7 | 7,6 | 3,8 | 2,9 | 0,76 / 0,61 |
| ters | ray | 1,00 | 34 | 4 | 2 | 9,1 | 15,1 | 6,1 | 2,4 | 0,78 / 0,73 |
| ters | ray | 1,50 | 8 | 1 | 1 | 16,3 | 18,6 | 18,6 | 3,0 | 0,55 / – |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| Qwen3-0.6B-Base | en_number [be_present] | 20 | 2,21 | 3,79 | kardes 48 → 98 → 92 → 98; havuz 45 → 96 → 88 → 95; dil:es_number 33 → 82 → 56 → 68; gercek:es_number 20 → 44 → 35 → 22; dil:es_gender 5 → 15 → 10 → 4; gercek:es_gender 5 → 12 → 5 → 5; dil:tr_harmony 1 → 5 → 2 → 0; gercek:tr_harmony 0 → 1 → 0 → 1; gercek 14 → 91 → 78 → 67 |
| Qwen3-0.6B-Base | es_number [be] | 22 | 6,85 | 18,90 | kardes 42 → 82 → 69 → 84; dil:en_number 4 → 34 → 29 → 13; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 10 → 15 → 6 → −1; gercek:es_gender 8 → 12 → 3 → 1; dil:tr_harmony 1 → 2 → 3 → 0; gercek:tr_harmony 1 → 1 → 0 → 0; gercek 24 → 75 → 58 → 75 |
| mGPT | en_number [be_present] | 17 | 1,76 | 6,26 | kardes 45 → 91 → 71 → 88; havuz 40 → 81 → 60 → 75; dil:es_number 33 → 49 → 42 → 44; gercek:es_number 22 → 42 → 41 → 36; dil:es_gender 1 → 14 → 4 → −1; gercek:es_gender −2 → 1 → 2 → −1; dil:tr_harmony 3 → 5 → 3 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; gercek 26 → 83 → 58 → 70 |
| mGPT | es_number [be] | 10 | 2,19 | 14,07 | kardes 37 → 79 → 44 → 73; dil:en_number 12 → 47 → 46 → 16; gercek:en_number 0 → 40 → 33 → 0; dil:es_gender 2 → 15 → 13 → 2; gercek:es_gender −1 → 0 → −1 → 0; dil:tr_harmony 1 → 5 → 4 → 1; gercek:tr_harmony 0 → 0 → 1 → 0; gercek 29 → 66 → 46 → 61 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 26 | 3 | 2 | 0,12 | 0,14 | 0,09 | 0,52 | 0,03 | −0,12 | 0,97 / 0,84 | 0,79 / 0,67 |
| ters | lora1@0.25 | pay | başka dil | 16 | 3 | 2 | 0,12 | 0,16 | 0,09 | 0,37 | 0,03 | −0,12 | 0,98 / 0,69 | 0,70 / 0,42 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 26 | 3 | 2 | 6,1 | 7,6 | 5,3 | 16,3 | 2,6 | −5,3 | 0,84 / 0,72 | 0,73 / 0,66 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 16 | 3 | 2 | 3,5 | 5,4 | 3,7 | 8,6 | 1,9 | −2,2 | 0,93 / 0,53 | 0,80 / 0,48 |
| ters | lora1@0.5 | pay | hepsi | 26 | 3 | 2 | 0,10 | 0,14 | 0,08 | 0,52 | 0,03 | −0,10 | 0,98 / 0,84 | 0,86 / 0,67 |
| ters | lora1@0.5 | pay | başka dil | 16 | 3 | 2 | 0,10 | 0,16 | 0,09 | 0,37 | 0,03 | −0,10 | 0,98 / 0,69 | 0,76 / 0,42 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 26 | 3 | 2 | 5,9 | 7,6 | 5,1 | 16,3 | 2,6 | −4,8 | 0,85 / 0,72 | 0,76 / 0,66 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 16 | 3 | 2 | 3,5 | 5,4 | 3,7 | 8,6 | 1,9 | −1,9 | 0,92 / 0,53 | 0,81 / 0,48 |
| ters | lora1@0.75 | pay | hepsi | 26 | 3 | 2 | 0,06 | 0,14 | 0,07 | 0,52 | 0,03 | −0,06 | 0,98 / 0,84 | 0,93 / 0,67 |
| ters | lora1@0.75 | pay | başka dil | 16 | 3 | 2 | 0,07 | 0,16 | 0,09 | 0,37 | 0,03 | −0,06 | 0,96 / 0,69 | 0,88 / 0,42 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 26 | 3 | 2 | 5,4 | 7,6 | 4,9 | 16,3 | 2,6 | −3,7 | 0,88 / 0,72 | 0,80 / 0,66 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 16 | 3 | 2 | 3,4 | 5,4 | 3,5 | 8,6 | 1,9 | −1,0 | 0,90 / 0,53 | 0,85 / 0,48 |
| ters | lora1@lin | pay | hepsi | 26 | 3 | 2 | 0,05 | 0,14 | 0,07 | 0,52 | 0,03 | −0,02 | 0,98 / 0,84 | 0,96 / 0,67 |
| ters | lora1@lin | pay | başka dil | 16 | 3 | 2 | 0,05 | 0,16 | 0,08 | 0,37 | 0,03 | −0,03 | 0,96 / 0,69 | 0,93 / 0,42 |
| ters | lora1@lin | yanlış (puan) | hepsi | 26 | 3 | 2 | 4,7 | 7,6 | 4,8 | 16,3 | 2,6 | −2,3 | 0,92 / 0,72 | 0,84 / 0,66 |
| ters | lora1@lin | yanlış (puan) | başka dil | 16 | 3 | 2 | 3,1 | 5,4 | 3,4 | 8,6 | 1,9 | 0,1 | 0,90 / 0,53 | 0,87 / 0,48 |
| ters | lora1@quad | pay | hepsi | 26 | 3 | 2 | 0,05 | 0,14 | 0,07 | 0,52 | 0,03 | −0,00 | 0,97 / 0,84 | 0,96 / 0,67 |
| ters | lora1@quad | pay | başka dil | 16 | 3 | 2 | 0,05 | 0,16 | 0,08 | 0,37 | 0,03 | −0,00 | 0,94 / 0,69 | 0,94 / 0,42 |
| ters | lora1@quad | yanlış (puan) | hepsi | 26 | 3 | 2 | 4,8 | 7,6 | 4,8 | 16,3 | 2,6 | −1,5 | 0,93 / 0,72 | 0,85 / 0,66 |
| ters | lora1@quad | yanlış (puan) | başka dil | 16 | 3 | 2 | 3,2 | 5,4 | 3,3 | 8,6 | 1,9 | 0,7 | 0,90 / 0,53 | 0,87 / 0,48 |
| ters | lora3@0.25 | pay | hepsi | 34 | 4 | 2 | 0,15 | 0,10 | 0,10 | 0,48 | 0,04 | −0,11 | 0,96 / 0,88 | 0,68 / 0,84 |
| ters | lora3@0.25 | pay | başka dil | 20 | 4 | 2 | 0,11 | 0,15 | 0,09 | 0,33 | 0,03 | −0,11 | 0,97 / 0,68 | 0,72 / 0,55 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,5 | 6,1 | 5,2 | 15,1 | 2,4 | −5,5 | 0,82 / 0,73 | 0,64 / 0,78 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,3 | 5,8 | 4,0 | 7,2 | 1,7 | −2,1 | 0,90 / 0,41 | 0,74 / 0,46 |
| ters | lora3@0.5 | pay | hepsi | 34 | 4 | 2 | 0,11 | 0,10 | 0,09 | 0,48 | 0,04 | −0,07 | 0,95 / 0,88 | 0,83 / 0,84 |
| ters | lora3@0.5 | pay | başka dil | 20 | 4 | 2 | 0,09 | 0,15 | 0,11 | 0,33 | 0,03 | −0,07 | 0,91 / 0,68 | 0,80 / 0,55 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 34 | 4 | 2 | 5,9 | 6,1 | 4,9 | 15,1 | 2,4 | −4,2 | 0,84 / 0,73 | 0,72 / 0,78 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,7 | 5,8 | 4,3 | 7,2 | 1,7 | −1,3 | 0,92 / 0,41 | 0,71 / 0,46 |
| ters | lora3@0.75 | pay | hepsi | 34 | 4 | 2 | 0,11 | 0,10 | 0,10 | 0,48 | 0,04 | 0,02 | 0,85 / 0,88 | 0,75 / 0,84 |
| ters | lora3@0.75 | pay | başka dil | 20 | 4 | 2 | 0,12 | 0,15 | 0,13 | 0,33 | 0,03 | 0,02 | 0,69 / 0,68 | 0,52 / 0,55 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,1 | 6,1 | 4,8 | 15,1 | 2,4 | −1,4 | 0,84 / 0,73 | 0,73 / 0,78 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 20 | 4 | 2 | 4,8 | 5,8 | 4,8 | 7,2 | 1,7 | 1,1 | 0,86 / 0,41 | 0,53 / 0,46 |
| ters | lora3@lin | pay | hepsi | 34 | 4 | 2 | 0,16 | 0,10 | 0,12 | 0,48 | 0,04 | 0,12 | 0,72 / 0,88 | 0,29 / 0,84 |
| ters | lora3@lin | pay | başka dil | 20 | 4 | 2 | 0,16 | 0,15 | 0,15 | 0,33 | 0,03 | 0,11 | 0,58 / 0,68 | −0,36 / 0,55 |
| ters | lora3@lin | yanlış (puan) | hepsi | 34 | 4 | 2 | 8,0 | 6,1 | 5,7 | 15,1 | 2,4 | 2,4 | 0,75 / 0,73 | 0,52 / 0,78 |
| ters | lora3@lin | yanlış (puan) | başka dil | 20 | 4 | 2 | 7,4 | 5,8 | 6,2 | 7,2 | 1,7 | 4,8 | 0,57 / 0,41 | −0,26 / 0,46 |
| ters | lora3@quad | pay | hepsi | 34 | 4 | 2 | 0,18 | 0,10 | 0,14 | 0,48 | 0,04 | 0,17 | 0,63 / 0,88 | 0,01 / 0,84 |
| ters | lora3@quad | pay | başka dil | 20 | 4 | 2 | 0,18 | 0,15 | 0,16 | 0,33 | 0,03 | 0,16 | 0,47 / 0,68 | −0,92 / 0,55 |
| ters | lora3@quad | yanlış (puan) | hepsi | 34 | 4 | 2 | 8,2 | 6,1 | 5,9 | 15,1 | 2,4 | 3,7 | 0,75 / 0,73 | 0,48 / 0,78 |
| ters | lora3@quad | yanlış (puan) | başka dil | 20 | 4 | 2 | 8,2 | 5,8 | 6,5 | 7,2 | 1,7 | 6,1 | 0,53 / 0,41 | −0,48 / 0,46 |
| ters | ray@0.25 | pay | hepsi | 34 | 4 | 2 | 0,18 | 0,10 | 0,12 | 0,48 | 0,04 | 0,03 | 0,67 / 0,88 | 0,32 / 0,84 |
| ters | ray@0.25 | pay | başka dil | 20 | 4 | 2 | 0,16 | 0,15 | 0,12 | 0,33 | 0,03 | 0,06 | 0,57 / 0,68 | 0,24 / 0,55 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 34 | 4 | 2 | 7,7 | 6,1 | 5,2 | 15,1 | 2,4 | −1,5 | 0,70 / 0,73 | 0,55 / 0,78 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 20 | 4 | 2 | 5,7 | 5,8 | 4,6 | 7,2 | 1,7 | 2,3 | 0,76 / 0,41 | 0,42 / 0,46 |
| ters | ray@0.5 | pay | hepsi | 34 | 4 | 2 | 0,21 | 0,10 | 0,13 | 0,48 | 0,04 | 0,07 | 0,59 / 0,88 | −0,03 / 0,84 |
| ters | ray@0.5 | pay | başka dil | 20 | 4 | 2 | 0,20 | 0,15 | 0,14 | 0,33 | 0,03 | 0,11 | 0,39 / 0,68 | −0,68 / 0,55 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 34 | 4 | 2 | 10,0 | 6,1 | 6,6 | 15,1 | 2,4 | 1,6 | 0,64 / 0,73 | 0,20 / 0,78 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 20 | 4 | 2 | 8,4 | 5,8 | 6,0 | 7,2 | 1,7 | 5,0 | 0,60 / 0,41 | −0,60 / 0,46 |
| ters | ray@0.75 | pay | hepsi | 34 | 4 | 2 | 0,20 | 0,10 | 0,13 | 0,48 | 0,04 | 0,10 | 0,58 / 0,88 | 0,10 / 0,84 |
| ters | ray@0.75 | pay | başka dil | 20 | 4 | 2 | 0,20 | 0,15 | 0,14 | 0,33 | 0,03 | 0,15 | 0,36 / 0,68 | −0,61 / 0,55 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 34 | 4 | 2 | 10,6 | 6,1 | 6,7 | 15,1 | 2,4 | 2,6 | 0,64 / 0,73 | 0,15 / 0,78 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 20 | 4 | 2 | 8,8 | 5,8 | 6,1 | 7,2 | 1,7 | 5,9 | 0,68 / 0,41 | −0,60 / 0,46 |
| ters | ray@lin | pay | hepsi | 34 | 4 | 2 | 0,20 | 0,10 | 0,12 | 0,48 | 0,04 | 0,12 | 0,57 / 0,88 | 0,13 / 0,84 |
| ters | ray@lin | pay | başka dil | 20 | 4 | 2 | 0,20 | 0,15 | 0,14 | 0,33 | 0,03 | 0,18 | 0,37 / 0,68 | −0,69 / 0,55 |
| ters | ray@lin | yanlış (puan) | hepsi | 34 | 4 | 2 | 10,7 | 6,1 | 6,8 | 15,1 | 2,4 | 3,3 | 0,64 / 0,73 | 0,13 / 0,78 |
| ters | ray@lin | yanlış (puan) | başka dil | 20 | 4 | 2 | 9,5 | 5,8 | 6,4 | 7,2 | 1,7 | 7,1 | 0,67 / 0,41 | −0,75 / 0,46 |
| ters | ray@quad | pay | hepsi | 34 | 4 | 2 | 0,16 | 0,10 | 0,10 | 0,48 | 0,04 | 0,10 | 0,76 / 0,88 | 0,53 / 0,84 |
| ters | ray@quad | pay | başka dil | 20 | 4 | 2 | 0,17 | 0,15 | 0,12 | 0,33 | 0,03 | 0,16 | 0,70 / 0,68 | 0,11 / 0,55 |
| ters | ray@quad | yanlış (puan) | hepsi | 34 | 4 | 2 | 8,6 | 6,1 | 6,1 | 15,1 | 2,4 | 1,7 | 0,72 / 0,73 | 0,45 / 0,78 |
| ters | ray@quad | yanlış (puan) | başka dil | 20 | 4 | 2 | 7,1 | 5,8 | 5,3 | 7,2 | 1,7 | 5,4 | 0,78 / 0,41 | 0,27 / 0,46 |
| ters | adim1@- | pay | hepsi | 34 | 4 | 2 | 0,16 | 0,10 | 0,10 | 0,48 | 0,04 | −0,14 | 0,94 / 0,88 | 0,59 / 0,84 |
| ters | adim1@- | pay | başka dil | 20 | 4 | 2 | 0,12 | 0,15 | 0,09 | 0,33 | 0,03 | −0,12 | 0,97 / 0,68 | 0,66 / 0,55 |
| ters | adim1@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,7 | 6,1 | 5,3 | 15,1 | 2,4 | −6,1 | 0,81 / 0,73 | 0,60 / 0,78 |
| ters | adim1@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,8 | 5,8 | 3,8 | 7,2 | 1,7 | −1,8 | 0,89 / 0,41 | 0,82 / 0,46 |
| ters | adim2@- | pay | hepsi | 34 | 4 | 2 | 0,16 | 0,10 | 0,10 | 0,48 | 0,04 | −0,11 | 0,94 / 0,88 | 0,57 / 0,84 |
| ters | adim2@- | pay | başka dil | 20 | 4 | 2 | 0,11 | 0,15 | 0,09 | 0,33 | 0,03 | −0,11 | 0,97 / 0,68 | 0,73 / 0,55 |
| ters | adim2@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,7 | 6,1 | 5,2 | 15,1 | 2,4 | −5,6 | 0,83 / 0,73 | 0,61 / 0,78 |
| ters | adim2@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,2 | 5,8 | 4,0 | 7,2 | 1,7 | −2,1 | 0,92 / 0,41 | 0,75 / 0,46 |
| ters | adim3@- | pay | hepsi | 34 | 4 | 2 | 0,13 | 0,10 | 0,09 | 0,48 | 0,04 | −0,09 | 0,96 / 0,88 | 0,73 / 0,84 |
| ters | adim3@- | pay | başka dil | 20 | 4 | 2 | 0,10 | 0,15 | 0,09 | 0,33 | 0,03 | −0,10 | 0,97 / 0,68 | 0,78 / 0,55 |
| ters | adim3@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,2 | 6,1 | 4,9 | 15,1 | 2,4 | −5,0 | 0,83 / 0,73 | 0,68 / 0,78 |
| ters | adim3@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,3 | 5,8 | 3,9 | 7,2 | 1,7 | −1,8 | 0,90 / 0,41 | 0,75 / 0,46 |
| ters | adim5@- | pay | hepsi | 34 | 4 | 2 | 0,02 | 0,10 | 0,05 | 0,48 | 0,04 | −0,02 | 1,00 / 0,88 | 0,99 / 0,84 |
| ters | adim5@- | pay | başka dil | 20 | 4 | 2 | 0,02 | 0,15 | 0,07 | 0,33 | 0,03 | −0,02 | 0,99 / 0,68 | 0,99 / 0,55 |
| ters | adim5@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 4,4 | 6,1 | 4,1 | 15,1 | 2,4 | −2,3 | 0,92 / 0,73 | 0,87 / 0,78 |
| ters | adim5@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 2,9 | 5,8 | 3,6 | 7,2 | 1,7 | 0,3 | 0,85 / 0,41 | 0,86 / 0,46 |
| ters | adim8@- | pay | hepsi | 34 | 4 | 2 | 0,08 | 0,10 | 0,06 | 0,48 | 0,04 | 0,06 | 0,98 / 0,88 | 0,90 / 0,84 |
| ters | adim8@- | pay | başka dil | 20 | 4 | 2 | 0,09 | 0,15 | 0,07 | 0,33 | 0,03 | 0,09 | 0,99 / 0,68 | 0,80 / 0,55 |
| ters | adim8@- | yanlış (puan) | hepsi | 34 | 4 | 2 | 5,5 | 6,1 | 4,6 | 15,1 | 2,4 | 0,7 | 0,91 / 0,73 | 0,81 / 0,78 |
| ters | adim8@- | yanlış (puan) | başka dil | 20 | 4 | 2 | 4,8 | 5,8 | 3,9 | 7,2 | 1,7 | 3,5 | 0,85 / 0,41 | 0,63 / 0,46 |
| ters | prova@0.1 | pay | hepsi | 34 | 4 | 2 | 0,16 | 0,10 | 0,10 | 0,48 | 0,04 | −0,12 | 0,94 / 0,88 | 0,57 / 0,84 |
| ters | prova@0.1 | pay | başka dil | 20 | 4 | 2 | 0,11 | 0,15 | 0,09 | 0,33 | 0,03 | −0,11 | 0,97 / 0,68 | 0,73 / 0,55 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,8 | 6,1 | 5,2 | 15,1 | 2,4 | −5,8 | 0,80 / 0,73 | 0,60 / 0,78 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,1 | 5,8 | 3,9 | 7,2 | 1,7 | −2,0 | 0,89 / 0,41 | 0,77 / 0,46 |
| ters | prova@0.25 | pay | hepsi | 34 | 4 | 2 | 0,14 | 0,10 | 0,09 | 0,48 | 0,04 | −0,11 | 0,96 / 0,88 | 0,69 / 0,84 |
| ters | prova@0.25 | pay | başka dil | 20 | 4 | 2 | 0,11 | 0,15 | 0,09 | 0,33 | 0,03 | −0,11 | 0,98 / 0,68 | 0,73 / 0,55 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 34 | 4 | 2 | 6,4 | 6,1 | 5,1 | 15,1 | 2,4 | −5,5 | 0,83 / 0,73 | 0,65 / 0,78 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,2 | 5,8 | 4,0 | 7,2 | 1,7 | −2,1 | 0,89 / 0,41 | 0,75 / 0,46 |
| ters | prova@0.5 | pay | hepsi | 34 | 4 | 2 | 0,11 | 0,10 | 0,08 | 0,48 | 0,04 | −0,10 | 0,98 / 0,88 | 0,83 / 0,84 |
| ters | prova@0.5 | pay | başka dil | 20 | 4 | 2 | 0,10 | 0,15 | 0,09 | 0,33 | 0,03 | −0,10 | 0,98 / 0,68 | 0,78 / 0,55 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 34 | 4 | 2 | 5,8 | 6,1 | 4,9 | 15,1 | 2,4 | −4,9 | 0,83 / 0,73 | 0,72 / 0,78 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,2 | 5,8 | 4,0 | 7,2 | 1,7 | −1,9 | 0,89 / 0,41 | 0,75 / 0,46 |
| ters | prova@0.75 | pay | hepsi | 34 | 4 | 2 | 0,07 | 0,10 | 0,07 | 0,48 | 0,04 | −0,06 | 0,99 / 0,88 | 0,93 / 0,84 |
| ters | prova@0.75 | pay | başka dil | 20 | 4 | 2 | 0,07 | 0,15 | 0,09 | 0,33 | 0,03 | −0,07 | 0,98 / 0,68 | 0,89 / 0,55 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 34 | 4 | 2 | 5,1 | 6,1 | 4,5 | 15,1 | 2,4 | −3,7 | 0,87 / 0,73 | 0,80 / 0,78 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 20 | 4 | 2 | 3,1 | 5,8 | 3,8 | 7,2 | 1,7 | −1,1 | 0,88 / 0,41 | 0,81 / 0,46 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 26 | 3 | 0,10 | 0,86 | 0,98 | 5,9 | 0,76 |
| ilk 1 adım | 1,0 | 26 | 3 | 0,14 | 0,75 | 0,96 | 6,2 | 0,72 |
| ilk 2 adım | 2,0 | 26 | 3 | 0,14 | 0,69 | 0,96 | 6,3 | 0,71 |
| ilk 3 adım | 3,0 | 26 | 3 | 0,12 | 0,79 | 0,96 | 5,9 | 0,74 |
| ilk 5 adım | 5,0 | 26 | 3 | 0,02 | 1,00 | 1,00 | 4,7 | 0,86 |
| ilk 8 adım | 8,0 | 26 | 3 | 0,08 | 0,90 | 0,97 | 6,3 | 0,78 |
| prova: doz 0,1 olana kadar | 1,9 | 26 | 3 | 0,14 | 0,71 | 0,96 | 6,3 | 0,71 |
| prova: doz 0,25 olana kadar | 2,8 | 26 | 3 | 0,13 | 0,78 | 0,97 | 6,2 | 0,72 |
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
| at_peak | lora1 | 26 | 3 | 23,1 | 19,9 | 14,0 | 40,9 | 0,87 / 0,78 |
| at_peak | lora3 | 26 | 3 | 20,8 | 11,6 | 14,0 | 40,9 | 0,93 / 0,78 |
| at_peak | ray | 34 | 4 | 24,2 | 16,1 | 9,2 | 37,7 | 0,72 / 0,84 |
| at_goal | lora1 | 26 | 3 | 15,2 | 19,3 | 14,5 | 32,1 | 0,83 / 0,82 |
| at_goal | lora3 | 26 | 3 | 13,1 | 12,3 | 14,5 | 32,1 | 0,91 / 0,82 |
| at_goal | ray | 34 | 4 | 18,0 | 16,3 | 10,6 | 29,5 | 0,67 / 0,86 |
| at_end | lora1 | 26 | 3 | 16,5 | 15,6 | 13,8 | 31,9 | 0,93 / 0,74 |
| at_end | lora3 | 26 | 3 | 16,9 | 11,1 | 13,8 | 31,9 | 0,93 / 0,74 |
| at_end | ray | 34 | 4 | 19,8 | 11,2 | 8,1 | 29,5 | 0,79 / 0,71 |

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

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (34 grup; eşiği geçenlerin oranı 0,59)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 18 | 3 | 2 | 11 | 0,90 | 0,86 | 0,85 |
| her zaman uyar | 20 | 14 | 0 | 0 | 1,00 | 0,59 | 0,59 |
| kural türü benzerse uyar | 16 | 2 | 4 | 12 | 0,80 | 0,89 | 0,82 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (20 grup; eşiği geçenlerin oranı 0,40)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 8 | 2 | 0 | 10 | 1,00 | 0,80 | 0,90 |
| her zaman uyar | 8 | 12 | 0 | 0 | 1,00 | 0,40 | 0,40 |
| kural türü benzerse uyar | 6 | 2 | 2 | 10 | 0,75 | 0,75 | 0,80 |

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
| ayni-dil-gercek:ilgisiz | 2 | 2 | 2 | 8 | 3 | 6 | 1 | 1 | 1 | 1 | 1 | 0,88 |
| ayni-dil:ilgisiz | 2 | 2 | 2 | 14 | 6 | 15 | 9 | 0 | 2 | 2 | 2 | 0,98 |
| dil-gercek:benzer | 2 | 4 | 4 | 4 | 10 | 32 | 27 | 15 | 3 | 1 | 2 | 0,54 |
| dil-gercek:ilgisiz | 2 | 6 | 4 | 3 | 1 | 3 | 1 | 1 | 1 | 0 | 1 | 0,58 |
| dil:benzer | 2 | 4 | 4 | 7 | 20 | 53 | 43 | 35 | 4 | 0 | 2 | 0,39 |
| dil:ilgisiz | 2 | 6 | 4 | 10 | 2 | 8 | 4 | 1 | 2 | 1 | 2 | 0,89 |
| gercek | 2 | 4 | 4 | 4 | 23 | 79 | 60 | 68 | 4 | 0 | 0 | 0,12 |
| havuz | 2 | 2 | 2 | 6 | 42 | 88 | 74 | 85 | 2 | 0 | 0 | 0,04 |
| kardes | 2 | 4 | 4 | 6 | 43 | 87 | 69 | 86 | 4 | 0 | 0 | 0,02 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | Qwen3 | 1 | 1 | 11 | 8 | 12 | 3 | 1 | 1 | 1 | 1 | 0,88 |
| ayni-dil-gercek:ilgisiz | mGPT | 1 | 1 | 5 | −1 | 0 | −1 | 0 | 0 | 0 | 0 | – |
| ayni-dil:ilgisiz | Qwen3 | 1 | 1 | 19 | 10 | 15 | 6 | −1 | 1 | 1 | 1 | 1,09 |
| ayni-dil:ilgisiz | mGPT | 1 | 1 | 8 | 2 | 15 | 13 | 2 | 1 | 1 | 1 | 0,86 |
| dil-gercek:benzer | Qwen3 | 2 | 2 | 5 | 10 | 22 | 18 | 11 | 1 | 0 | 1 | 0,51 |
| dil-gercek:benzer | mGPT | 2 | 2 | 3 | 11 | 41 | 37 | 18 | 2 | 1 | 1 | 0,56 |
| dil-gercek:ilgisiz | Qwen3 | 3 | 2 | 4 | 2 | 5 | 2 | 2 | 1 | 0 | 1 | 0,58 |
| dil-gercek:ilgisiz | mGPT | 3 | 2 | 2 | −1 | 1 | 1 | 0 | 0 | 0 | 0 | – |
| dil:benzer | Qwen3 | 2 | 2 | 6 | 18 | 58 | 43 | 41 | 2 | 0 | 1 | 0,39 |
| dil:benzer | mGPT | 2 | 2 | 7 | 23 | 48 | 44 | 30 | 2 | 0 | 1 | 0,39 |
| dil:ilgisiz | Qwen3 | 3 | 2 | 12 | 2 | 8 | 5 | 2 | 1 | 0 | 1 | 0,71 |
| dil:ilgisiz | mGPT | 3 | 2 | 7 | 2 | 8 | 4 | 0 | 1 | 1 | 1 | 1,06 |
| gercek | Qwen3 | 2 | 2 | 5 | 19 | 83 | 68 | 71 | 2 | 0 | 0 | 0,13 |
| gercek | mGPT | 2 | 2 | 3 | 28 | 75 | 52 | 66 | 2 | 0 | 0 | 0,12 |
| havuz | Qwen3 | 1 | 1 | 4 | 45 | 96 | 88 | 95 | 1 | 0 | 0 | 0,01 |
| havuz | mGPT | 1 | 1 | 8 | 40 | 81 | 60 | 75 | 1 | 0 | 0 | 0,08 |
| kardes | Qwen3 | 2 | 2 | 5 | 45 | 90 | 80 | 91 | 2 | 0 | 0 | −0,01 |
| kardes | mGPT | 2 | 2 | 8 | 41 | 85 | 58 | 80 | 2 | 0 | 0 | 0,05 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 2 | 0,93 | 0,03 | 0,08 | 0,05 | 0,01 |
| ayni-dil:ilgisiz | 2 | 0,91 | 0,17 | 0,31 | 0,25 | 0,03 |
| dil-gercek:benzer | 4 | 0,96 | 0,17 | 0,66 | 0,56 | 0,28 |
| dil-gercek:ilgisiz | 6 | 0,96 | 0,01 | 0,05 | 0,03 | 0,01 |
| dil:benzer | 4 | 0,91 | 0,43 | 1,28 | 1,02 | 0,90 |
| dil:ilgisiz | 6 | 0,87 | 0,07 | 0,24 | 0,13 | 0,05 |
| gercek | 4 | 0,96 | 0,49 | 1,71 | 1,32 | 1,51 |
| havuz | 2 | 0,94 | 1,01 | 1,91 | 1,55 | 1,81 |
| kardes | 4 | 0,91 | 0,95 | 1,98 | 1,55 | 1,95 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 2 | 2 / 2 | 3,4 [−0,7; 7,5] · [−0,7; 7,5] | 6,0 [0,3; 11,7] · [0,3; 11,7] | 0,9 [0,3; 1,4] · [0,3; 1,4] | 5,1 [0,0; 10,3] · [0,0; 10,3] |
| ayni-dil:ilgisiz | 2 | 2 / 2 | 6,1 [2,2; 10,1] · [2,2; 10,1] | 14,8 [14,8; 14,9] · [14,8; 14,9] | 0,4 [−1,3; 2,0] · [−1,3; 2,0] | 14,5 [12,7; 16,2] · [12,7; 16,2] |
| dil-gercek:benzer | 4 | 4 / 2 | 10,4 [0,0; 20,8] · [9,8; 10,9] | 31,5 [10,4; 43,3] · [22,2; 40,9] | 14,6 [0,0; 29,2] · [11,0; 18,2] | 17,0 [2,7; 31,4] · [11,2; 22,7] |
| dil-gercek:ilgisiz | 6 | 4 / 2 | 0,7 [−0,8; 2,3] · [−0,6; 1,9] | 2,8 [0,6; 5,8] · [0,8; 4,8] | 0,9 [−0,2; 2,4] · [−0,2; 2,0] | 1,9 [0,5; 3,4] · [1,0; 2,8] |
| dil:benzer | 4 | 4 / 2 | 20,4 [7,7; 33,1] · [18,2; 22,6] | 52,9 [37,7; 73,1] · [48,0; 57,8] | 35,2 [14,4; 56,1] · [29,8; 40,6] | 17,7 [9,2; 26,7] · [17,2; 18,2] |
| dil:ilgisiz | 6 | 4 / 2 | 2,0 [1,3; 2,6] · [1,7; 2,3] | 7,7 [3,5; 9,7] · [7,6; 7,7] | 0,9 [−0,2; 2,1] · [0,0; 1,7] | 6,8 [3,0; 8,8] · [5,9; 7,7] |
| gercek | 4 | 4 / 2 | 23,4 [17,0; 28,1] · [19,2; 27,5] | 78,7 [70,5; 86,8] · [74,7; 82,6] | 68,4 [63,5; 73,1] · [65,7; 71,1] | 10,3 [2,2; 19,2] · [8,9; 11,6] |
| havuz | 2 | 2 / 2 | 42,1 [39,6; 44,5] · [39,6; 44,5] | 88,5 [81,4; 95,6] · [81,4; 95,6] | 85,0 [75,2; 94,7] · [75,2; 94,7] | 3,5 [0,9; 6,2] · [0,9; 6,2] |
| kardes | 4 | 4 / 2 | 42,8 [38,6; 46,6] · [40,6; 44,9] | 87,4 [80,3; 94,4] · [84,9; 89,8] | 85,6 [76,7; 94,1] · [80,5; 90,8] | 1,7 [−1,0; 4,4] · [−1,0; 4,4] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 4 / 6 | 18,4 [6,4; 30,8] · [15,9; 20,9] | 45,3 [34,2; 63,6] · [40,3; 50,2] | 34,4 [13,8; 55,0] · [29,8; 38,9] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 4 / 6 | 9,7 [−0,3; 19,9] · [7,9; 11,5] | 28,8 [9,2; 40,1] · [17,5; 40,1] | 13,7 [−0,2; 27,9] · [9,0; 18,4] |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · en_number [be_present] · ters | 5,7 | 0,386 (10) | 0,010 | 39 | 0,276 | 0,014 | 1: 0,00 · 3: 0,02 · 5: 0,08 · 7: 0,28 · 10: 0,39 · 15: 0,08 · 20: 0,03 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-0.6B-Base · es_number [be] · ters | 6,3 | 0,142 (7) | 0,012 | 12 | 0,056 | 0,007 | 1: 0,00 · 3: 0,01 · 5: 0,05 · 7: 0,14 · 10: 0,13 · 15: 0,05 · 20: 0,02 · 30: 0,02 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| mGPT · en_number [be_present] · ters | 5,7 | 0,513 (7) | 0,004 | 115 | 0,172 | 0,004 | 1: 0,00 · 3: 0,01 · 5: 0,11 · 7: 0,51 · 10: 0,43 · 15: 0,13 · 20: 0,07 · 30: 0,05 · 40: 0,03 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| mGPT · es_number [be] · ters | 6,0 | 0,190 (10) | 0,005 | 36 | 0,082 | 0,005 | 1: 0,00 · 3: 0,00 · 5: 0,04 · 7: 0,12 · 10: 0,19 · 15: 0,09 · 20: 0,03 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,00 · 160: 0,01 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · en_number [be_present] · ters | Tesla T4 · 32 | 49 | 25 | 50 | 23 | 219 | 155 | 15 |
| Qwen3-0.6B-Base · es_number [be] · ters | Tesla T4 · 32 | 79 | 20 | 42 | 26 | 216 | 149 | 16 |
| mGPT · en_number [be_present] · ters | Tesla T4 · 32 | 107 | 55 | 104 | 47 | 353 | 242 | 27 |
| mGPT · es_number [be] · ters | Tesla T4 · 32 | 89 | 46 | 90 | 48 | 326 | 223 | 25 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
