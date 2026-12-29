# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 113 | 15 | 4 | 0,4 | 1,0 | 0,9 | 0,8 | 0,87 / 0,29 |
| ters | lora1 | 0,50 | 113 | 15 | 4 | 1,6 | 2,7 | 1,9 | 2,0 | 0,77 / 0,43 |
| ters | lora1 | 0,75 | 113 | 15 | 4 | 4,1 | 6,1 | 3,5 | 2,8 | 0,83 / 0,62 |
| ters | lora1 | 1,00 | 21 | 3 | 2 | 7,7 | 18,9 | 18,3 | 2,4 | 0,84 / 0,51 |
| ters | lora3 | 0,25 | 113 | 15 | 4 | 0,3 | 1,0 | 0,9 | 0,8 | 0,92 / 0,29 |
| ters | lora3 | 0,50 | 113 | 15 | 4 | 0,7 | 2,7 | 1,9 | 2,0 | 0,94 / 0,43 |
| ters | lora3 | 0,75 | 113 | 15 | 4 | 2,2 | 6,1 | 3,5 | 2,8 | 0,90 / 0,62 |
| ters | lora3 | 1,00 | 89 | 12 | 4 | 7,7 | 12,6 | 6,6 | 2,0 | 0,70 / 0,65 |
| ters | ray | 0,25 | 113 | 15 | 4 | 0,9 | 1,0 | 0,9 | 0,8 | 0,56 / 0,29 |
| ters | ray | 0,50 | 113 | 15 | 4 | 3,0 | 2,7 | 1,9 | 2,0 | 0,54 / 0,43 |
| ters | ray | 0,75 | 113 | 15 | 4 | 9,0 | 6,1 | 3,5 | 2,8 | 0,46 / 0,62 |
| ters | ray | 1,00 | 105 | 14 | 4 | 17,5 | 12,8 | 6,9 | 2,1 | 0,41 / 0,68 |
| ters | ray | 1,50 | 30 | 4 | 3 | 24,0 | 16,3 | 5,6 | 3,5 | −0,06 / 0,82 |
| ters | ray | 2,00 | 14 | 2 | 2 | 27,0 | 16,6 | 11,8 | 4,7 | −0,29 / 0,62 |
| ters | ray | 3,00 | 8 | 1 | 1 | 31,8 | 11,5 | 11,5 | 4,1 | −0,62 / – |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| Qwen2.5-0.5B | en_number [be_present] | 15 | 2,09 | 3,11 | kardes 44 → 97 → 89 → 96; havuz 41 → 92 → 77 → 89; dil:es_number 20 → 54 → 41 → 42; gercek:es_number 13 → 32 → 29 → 16; dil:es_gender 4 → 7 → 7 → 1; gercek:es_gender 1 → 2 → 0 → −1; dil:tr_harmony 6 → 10 → 8 → 3; gercek:tr_harmony 5 → 9 → 10 → 2; gercek 23 → 72 → 65 → 57 |
| Qwen2.5-0.5B | es_gender [new] | 28 | 3,10 | 5,66 | kardes 30 → 63 → 43 → 56; dil:es_number 13 → 26 → 17 → 5; gercek:es_number 10 → 20 → 13 → 6; dil:en_number 4 → 9 → 4 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:tr_harmony 1 → 1 → −1 → 0; gercek:tr_harmony 0 → 0 → 0 → 0; gercek 30 → 51 → 44 → 45 |
| Qwen2.5-0.5B | es_number [be] | 12 | 3,04 | 15,15 | kardes 20 → 74 → 41 → 73; dil:en_number 0 → 8 → 9 → 0; gercek:en_number 1 → 0 → 0 → 0; dil:es_gender 6 → 11 → 8 → 5; gercek:es_gender 2 → 2 → 3 → −1; dil:tr_harmony 5 → 4 → 2 → 1; gercek:tr_harmony 3 → 4 → 2 → 0; gercek 20 → 58 → 39 → 60 |
| Qwen2.5-1.5B | en_number [be_present] | 15 | 2,35 | 4,04 | kardes 47 → 97 → 93 → 97; havuz 40 → 92 → 81 → 90; dil:es_number 12 → 60 → 40 → 57; gercek:es_number 0 → 29 → 34 → 17; dil:es_gender 8 → 18 → 17 → 9; gercek:es_gender 4 → 17 → 17 → 2; dil:tr_harmony 1 → 8 → 9 → 1; gercek:tr_harmony 1 → 3 → 3 → 2; gercek 17 → 78 → 71 → 69 |
| Qwen2.5-1.5B | es_gender [new] | 18 | 4,18 | 6,64 | kardes 35 → 80 → 80 → 84; dil:es_number −4 → 6 → 5 → 2; gercek:es_number 0 → 7 → 4 → 1; dil:en_number 0 → 4 → 2 → 2; gercek:en_number 0 → 0 → 0 → 0; dil:tr_harmony −1 → 0 → −1 → 0; gercek:tr_harmony 0 → 0 → 0 → 1; gercek 10 → 46 → 53 → 51 |
| Qwen2.5-1.5B | es_number [be] | 22 | 6,11 | 14,21 | kardes 13 → 51 → 42 → 56; dil:en_number 1 → 2 → 3 → 0; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 6 → 14 → 7 → 2; gercek:es_gender 2 → 6 → 2 → 1; dil:tr_harmony 0 → 0 → 0 → 0; gercek:tr_harmony 1 → 1 → 0 → 0; gercek 10 → 64 → 44 → 60 |
| Qwen2.5-1.5B | hu_harmony [inessive] | 33 | 3,96 | 5,43 | kardes 43 → 71 → 65 → 61; dil:tr_harmony 30 → 36 → 34 → 13; gercek:tr_harmony 16 → 23 → 21 → 7; dil:en_number 2 → 3 → 2 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 10 → 12 → 9 → 5; gercek:es_gender 2 → 2 → 1 → 0; gercek 40 → 49 → 45 → 40 |
| Qwen2.5-1.5B | tr_harmony [plural] | 47 | 3,35 | 4,53 | kardes 38 → 66 → 72 → 65; dil:hu_harmony 42 → 43 → 48 → 28; gercek:hu_harmony 31 → 36 → 27 → 10; dil:en_number 0 → 0 → 0 → −1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 7 → 8 → 4 → 0; gercek:es_gender 2 → 2 → 1 → 0; gercek 22 → 33 → 28 → 12 |
| Qwen3-4B-Base | en_number [be_present] | 15 | 2,61 | 4,63 | kardes 46 → 93 → 88 → 94; havuz 42 → 91 → 79 → 89; dil:es_number 18 → 78 → 42 → 69; gercek:es_number 3 → 32 → 31 → 9; dil:es_gender 7 → 19 → 15 → 5; gercek:es_gender 2 → 13 → 9 → 1; dil:tr_harmony 1 → 3 → 5 → 1; gercek:tr_harmony 0 → 0 → 1 → 0; gercek 15 → 91 → 73 → 76 |
| Qwen3-4B-Base | es_gender [new] | 47 | 4,79 | 5,68 | kardes 39 → 74 → 77 → 74; dil:es_number 21 → 22 → 22 → 15; gercek:es_number 15 → 17 → 11 → 2; dil:en_number 21 → 20 → 23 → 5; gercek:en_number 1 → 1 → 0 → 0; dil:tr_harmony 10 → 10 → 7 → 2; gercek:tr_harmony −1 → 0 → 0 → 0; gercek 36 → 57 → 58 → 45 |
| Qwen3-4B-Base | es_number [be] | 13 | 2,64 | 11,30 | kardes 19 → 72 → 47 → 68; dil:en_number 2 → 38 → 40 → 23; gercek:en_number 0 → 7 → 6 → 0; dil:es_gender 5 → 18 → 18 → 9; gercek:es_gender 0 → 10 → 9 → 1; dil:tr_harmony 0 → 4 → 4 → −1; gercek:tr_harmony 0 → 0 → 1 → 0; gercek 14 → 85 → 59 → 76 |
| gpt2-medium | en_number [be_present] | 28 | 1,92 | 3,41 | kardes 46 → 96 → 92 → 96; havuz 42 → 92 → 84 → 92; gercek 22 → 63 → 66 → 27 |
| salamandra-2b | en_number [be_present] | 13 | 1,89 | 4,66 | kardes 43 → 93 → 84 → 95; havuz 37 → 92 → 70 → 90; dil:es_number 17 → 62 → 37 → 44; gercek:es_number 1 → 31 → 27 → 3; dil:es_gender 3 → 14 → 4 → −6; gercek:es_gender 0 → 2 → 1 → −1; gercek 15 → 65 → 68 → 64 |
| salamandra-2b | es_gender [new] | 33 | 5,40 | 6,06 | kardes 34 → 72 → 74 → 73; dil:es_number 30 → 31 → 30 → 24; gercek:es_number 11 → 13 → 4 → 1; dil:en_number 37 → 38 → 28 → 12; gercek:en_number 0 → 0 → 0 → 0; gercek 5 → 9 → 14 → 2 |
| salamandra-2b | es_number [be] | 9 | 2,83 | 8,26 | kardes 19 → 78 → 49 → 79; dil:en_number 2 → 50 → 40 → 20; gercek:en_number 0 → 2 → 2 → 0; dil:es_gender 5 → 14 → 18 → 5; gercek:es_gender −1 → 1 → 1 → −1; gercek 2 → 81 → 48 → 70 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 113 | 15 | 4 | 0,14 | 0,17 | 0,12 | 0,47 | 0,04 | −0,11 | 0,90 / 0,69 | 0,70 / 0,55 |
| ters | lora1@0.25 | pay | başka dil | 62 | 14 | 3 | 0,13 | 0,20 | 0,14 | 0,30 | 0,04 | −0,08 | 0,81 / 0,35 | 0,53 / 0,05 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 113 | 15 | 4 | 5,5 | 7,4 | 5,6 | 13,2 | 2,1 | −3,7 | 0,77 / 0,64 | 0,69 / 0,53 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 62 | 14 | 3 | 3,9 | 6,6 | 5,0 | 5,8 | 1,5 | −1,5 | 0,63 / 0,22 | 0,47 / −0,11 |
| ters | lora1@0.5 | pay | hepsi | 113 | 15 | 4 | 0,12 | 0,17 | 0,12 | 0,47 | 0,04 | −0,06 | 0,90 / 0,69 | 0,79 / 0,55 |
| ters | lora1@0.5 | pay | başka dil | 62 | 14 | 3 | 0,11 | 0,20 | 0,14 | 0,30 | 0,04 | −0,05 | 0,79 / 0,35 | 0,62 / 0,05 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 113 | 15 | 4 | 5,0 | 7,4 | 5,6 | 13,2 | 2,1 | −2,4 | 0,81 / 0,64 | 0,76 / 0,53 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 62 | 14 | 3 | 3,9 | 6,6 | 5,0 | 5,8 | 1,5 | −0,8 | 0,65 / 0,22 | 0,54 / −0,11 |
| ters | lora1@0.75 | pay | hepsi | 113 | 15 | 4 | 0,10 | 0,17 | 0,12 | 0,47 | 0,04 | 0,02 | 0,88 / 0,69 | 0,82 / 0,55 |
| ters | lora1@0.75 | pay | başka dil | 62 | 14 | 3 | 0,12 | 0,20 | 0,15 | 0,30 | 0,04 | 0,04 | 0,73 / 0,35 | 0,60 / 0,05 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 113 | 15 | 4 | 4,6 | 7,4 | 5,4 | 13,2 | 2,1 | 0,4 | 0,82 / 0,64 | 0,82 / 0,53 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 62 | 14 | 3 | 4,1 | 6,6 | 5,1 | 5,8 | 1,5 | 1,7 | 0,62 / 0,22 | 0,61 / −0,11 |
| ters | lora1@lin | pay | hepsi | 113 | 15 | 4 | 0,14 | 0,17 | 0,13 | 0,47 | 0,04 | 0,10 | 0,85 / 0,69 | 0,67 / 0,55 |
| ters | lora1@lin | pay | başka dil | 62 | 14 | 3 | 0,16 | 0,20 | 0,16 | 0,30 | 0,04 | 0,13 | 0,66 / 0,35 | 0,26 / 0,05 |
| ters | lora1@lin | yanlış (puan) | hepsi | 113 | 15 | 4 | 5,5 | 7,4 | 5,7 | 13,2 | 2,1 | 3,7 | 0,80 / 0,64 | 0,73 / 0,53 |
| ters | lora1@lin | yanlış (puan) | başka dil | 62 | 14 | 3 | 5,9 | 6,6 | 5,7 | 5,8 | 1,5 | 4,9 | 0,50 / 0,22 | 0,26 / −0,11 |
| ters | lora1@quad | pay | hepsi | 113 | 15 | 4 | 0,17 | 0,17 | 0,13 | 0,47 | 0,04 | 0,14 | 0,82 / 0,69 | 0,53 / 0,55 |
| ters | lora1@quad | pay | başka dil | 62 | 14 | 3 | 0,20 | 0,20 | 0,17 | 0,30 | 0,04 | 0,18 | 0,62 / 0,35 | −0,12 / 0,05 |
| ters | lora1@quad | yanlış (puan) | hepsi | 113 | 15 | 4 | 7,1 | 7,4 | 6,3 | 13,2 | 2,1 | 5,5 | 0,73 / 0,64 | 0,55 / 0,53 |
| ters | lora1@quad | yanlış (puan) | başka dil | 62 | 14 | 3 | 8,1 | 6,6 | 6,6 | 5,8 | 1,5 | 7,4 | 0,39 / 0,22 | −0,41 / −0,11 |
| ters | lora3@0.25 | pay | hepsi | 113 | 15 | 4 | 0,14 | 0,17 | 0,12 | 0,47 | 0,04 | −0,12 | 0,93 / 0,69 | 0,71 / 0,55 |
| ters | lora3@0.25 | pay | başka dil | 62 | 14 | 3 | 0,13 | 0,20 | 0,13 | 0,30 | 0,04 | −0,12 | 0,88 / 0,35 | 0,56 / 0,05 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 113 | 15 | 4 | 5,3 | 7,4 | 5,7 | 13,2 | 2,1 | −4,0 | 0,79 / 0,64 | 0,68 / 0,53 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 62 | 14 | 3 | 2,9 | 6,6 | 4,5 | 5,8 | 1,5 | −2,0 | 0,76 / 0,22 | 0,65 / −0,11 |
| ters | lora3@0.5 | pay | hepsi | 113 | 15 | 4 | 0,12 | 0,17 | 0,11 | 0,47 | 0,04 | −0,09 | 0,94 / 0,69 | 0,79 / 0,55 |
| ters | lora3@0.5 | pay | başka dil | 62 | 14 | 3 | 0,11 | 0,20 | 0,13 | 0,30 | 0,04 | −0,09 | 0,89 / 0,35 | 0,66 / 0,05 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 113 | 15 | 4 | 4,9 | 7,4 | 5,4 | 13,2 | 2,1 | −3,0 | 0,82 / 0,64 | 0,75 / 0,53 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 62 | 14 | 3 | 2,9 | 6,6 | 4,4 | 5,8 | 1,5 | −1,5 | 0,75 / 0,22 | 0,70 / −0,11 |
| ters | lora3@0.75 | pay | hepsi | 113 | 15 | 4 | 0,09 | 0,17 | 0,11 | 0,47 | 0,04 | −0,03 | 0,93 / 0,69 | 0,88 / 0,55 |
| ters | lora3@0.75 | pay | başka dil | 62 | 14 | 3 | 0,09 | 0,20 | 0,13 | 0,30 | 0,04 | −0,03 | 0,84 / 0,35 | 0,78 / 0,05 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 113 | 15 | 4 | 4,3 | 7,4 | 5,2 | 13,2 | 2,1 | −1,1 | 0,83 / 0,64 | 0,83 / 0,53 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 62 | 14 | 3 | 2,7 | 6,6 | 4,4 | 5,8 | 1,5 | 0,0 | 0,70 / 0,22 | 0,79 / −0,11 |
| ters | lora3@lin | pay | hepsi | 113 | 15 | 4 | 0,08 | 0,17 | 0,11 | 0,47 | 0,04 | 0,02 | 0,91 / 0,69 | 0,86 / 0,55 |
| ters | lora3@lin | pay | başka dil | 62 | 14 | 3 | 0,09 | 0,20 | 0,13 | 0,30 | 0,04 | 0,03 | 0,80 / 0,35 | 0,70 / 0,05 |
| ters | lora3@lin | yanlış (puan) | hepsi | 113 | 15 | 4 | 4,0 | 7,4 | 4,9 | 13,2 | 2,1 | 1,2 | 0,84 / 0,64 | 0,84 / 0,53 |
| ters | lora3@lin | yanlış (puan) | başka dil | 62 | 14 | 3 | 3,2 | 6,6 | 4,5 | 5,8 | 1,5 | 1,9 | 0,67 / 0,22 | 0,70 / −0,11 |
| ters | lora3@quad | pay | hepsi | 113 | 15 | 4 | 0,09 | 0,17 | 0,11 | 0,47 | 0,04 | 0,06 | 0,90 / 0,69 | 0,82 / 0,55 |
| ters | lora3@quad | pay | başka dil | 62 | 14 | 3 | 0,10 | 0,20 | 0,13 | 0,30 | 0,04 | 0,06 | 0,78 / 0,35 | 0,62 / 0,05 |
| ters | lora3@quad | yanlış (puan) | hepsi | 113 | 15 | 4 | 4,3 | 7,4 | 5,0 | 13,2 | 2,1 | 2,3 | 0,82 / 0,64 | 0,80 / 0,53 |
| ters | lora3@quad | yanlış (puan) | başka dil | 62 | 14 | 3 | 3,6 | 6,6 | 4,5 | 5,8 | 1,5 | 3,0 | 0,65 / 0,22 | 0,61 / −0,11 |
| ters | ray@0.25 | pay | hepsi | 113 | 15 | 4 | 0,17 | 0,17 | 0,13 | 0,47 | 0,04 | −0,01 | 0,75 / 0,69 | 0,53 / 0,55 |
| ters | ray@0.25 | pay | başka dil | 62 | 14 | 3 | 0,17 | 0,20 | 0,14 | 0,30 | 0,04 | 0,02 | 0,61 / 0,35 | 0,14 / 0,05 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 113 | 15 | 4 | 7,2 | 7,4 | 6,2 | 13,2 | 2,1 | −0,1 | 0,61 / 0,64 | 0,51 / 0,53 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 62 | 14 | 3 | 6,6 | 6,6 | 5,9 | 5,8 | 1,5 | 2,1 | 0,36 / 0,22 | −0,17 / −0,11 |
| ters | ray@0.5 | pay | hepsi | 113 | 15 | 4 | 0,18 | 0,17 | 0,13 | 0,47 | 0,04 | 0,06 | 0,72 / 0,69 | 0,46 / 0,55 |
| ters | ray@0.5 | pay | başka dil | 62 | 14 | 3 | 0,20 | 0,20 | 0,16 | 0,30 | 0,04 | 0,09 | 0,56 / 0,35 | −0,15 / 0,05 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 113 | 15 | 4 | 7,9 | 7,4 | 6,5 | 13,2 | 2,1 | 2,5 | 0,60 / 0,64 | 0,43 / 0,53 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 62 | 14 | 3 | 7,9 | 6,6 | 6,5 | 5,8 | 1,5 | 4,0 | 0,32 / 0,22 | −0,52 / −0,11 |
| ters | ray@0.75 | pay | hepsi | 113 | 15 | 4 | 0,23 | 0,17 | 0,16 | 0,47 | 0,04 | 0,17 | 0,66 / 0,69 | 0,04 / 0,55 |
| ters | ray@0.75 | pay | başka dil | 62 | 14 | 3 | 0,27 | 0,20 | 0,20 | 0,30 | 0,04 | 0,22 | 0,53 / 0,35 | −1,12 / 0,05 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 113 | 15 | 4 | 9,6 | 7,4 | 7,5 | 13,2 | 2,1 | 6,5 | 0,57 / 0,64 | 0,07 / 0,53 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 62 | 14 | 3 | 10,4 | 6,6 | 7,7 | 5,8 | 1,5 | 8,4 | 0,31 / 0,22 | −1,71 / −0,11 |
| ters | ray@lin | pay | hepsi | 113 | 15 | 4 | 0,32 | 0,17 | 0,20 | 0,47 | 0,04 | 0,28 | 0,55 / 0,69 | −0,91 / 0,55 |
| ters | ray@lin | pay | başka dil | 62 | 14 | 3 | 0,38 | 0,20 | 0,24 | 0,30 | 0,04 | 0,34 | 0,49 / 0,35 | −3,02 / 0,05 |
| ters | ray@lin | yanlış (puan) | hepsi | 113 | 15 | 4 | 11,9 | 7,4 | 8,5 | 13,2 | 2,1 | 10,2 | 0,50 / 0,64 | −0,34 / 0,53 |
| ters | ray@lin | yanlış (puan) | başka dil | 62 | 14 | 3 | 13,4 | 6,6 | 9,1 | 5,8 | 1,5 | 12,5 | 0,23 / 0,22 | −3,04 / −0,11 |
| ters | ray@quad | pay | hepsi | 113 | 15 | 4 | 0,36 | 0,17 | 0,22 | 0,47 | 0,04 | 0,31 | 0,53 / 0,69 | −1,65 / 0,55 |
| ters | ray@quad | pay | başka dil | 62 | 14 | 3 | 0,42 | 0,20 | 0,26 | 0,30 | 0,04 | 0,40 | 0,51 / 0,35 | −4,46 / 0,05 |
| ters | ray@quad | yanlış (puan) | hepsi | 113 | 15 | 4 | 12,6 | 7,4 | 8,7 | 13,2 | 2,1 | 10,7 | 0,47 / 0,64 | −0,49 / 0,53 |
| ters | ray@quad | yanlış (puan) | başka dil | 62 | 14 | 3 | 14,3 | 6,6 | 9,3 | 5,8 | 1,5 | 13,9 | 0,24 / 0,22 | −3,51 / −0,11 |
| ters | adim1@- | pay | hepsi | 113 | 15 | 4 | 0,15 | 0,17 | 0,13 | 0,47 | 0,04 | −0,11 | 0,89 / 0,69 | 0,67 / 0,55 |
| ters | adim1@- | pay | başka dil | 62 | 14 | 3 | 0,14 | 0,20 | 0,14 | 0,30 | 0,04 | −0,08 | 0,76 / 0,35 | 0,48 / 0,05 |
| ters | adim1@- | yanlış (puan) | hepsi | 113 | 15 | 4 | 5,8 | 7,4 | 5,9 | 13,2 | 2,1 | −4,0 | 0,76 / 0,64 | 0,66 / 0,53 |
| ters | adim1@- | yanlış (puan) | başka dil | 62 | 14 | 3 | 3,9 | 6,6 | 5,0 | 5,8 | 1,5 | −1,6 | 0,66 / 0,22 | 0,47 / −0,11 |
| ters | adim2@- | pay | hepsi | 113 | 15 | 4 | 0,13 | 0,17 | 0,12 | 0,47 | 0,04 | −0,11 | 0,93 / 0,69 | 0,73 / 0,55 |
| ters | adim2@- | pay | başka dil | 62 | 14 | 3 | 0,12 | 0,20 | 0,13 | 0,30 | 0,04 | −0,10 | 0,87 / 0,35 | 0,61 / 0,05 |
| ters | adim2@- | yanlış (puan) | hepsi | 113 | 15 | 4 | 5,1 | 7,4 | 5,5 | 13,2 | 2,1 | −3,8 | 0,80 / 0,64 | 0,72 / 0,53 |
| ters | adim2@- | yanlış (puan) | başka dil | 62 | 14 | 3 | 3,1 | 6,6 | 4,6 | 5,8 | 1,5 | −1,8 | 0,71 / 0,22 | 0,64 / −0,11 |
| ters | adim3@- | pay | hepsi | 113 | 15 | 4 | 0,10 | 0,17 | 0,11 | 0,47 | 0,04 | −0,09 | 0,95 / 0,69 | 0,82 / 0,55 |
| ters | adim3@- | pay | başka dil | 62 | 14 | 3 | 0,10 | 0,20 | 0,12 | 0,30 | 0,04 | −0,09 | 0,90 / 0,35 | 0,73 / 0,05 |
| ters | adim3@- | yanlış (puan) | hepsi | 113 | 15 | 4 | 4,6 | 7,4 | 5,4 | 13,2 | 2,1 | −2,9 | 0,84 / 0,64 | 0,76 / 0,53 |
| ters | adim3@- | yanlış (puan) | başka dil | 62 | 14 | 3 | 2,7 | 6,6 | 4,4 | 5,8 | 1,5 | −1,5 | 0,78 / 0,22 | 0,73 / −0,11 |
| ters | adim5@- | pay | hepsi | 113 | 15 | 4 | 0,05 | 0,17 | 0,10 | 0,47 | 0,04 | −0,01 | 0,97 / 0,69 | 0,93 / 0,55 |
| ters | adim5@- | pay | başka dil | 62 | 14 | 3 | 0,05 | 0,20 | 0,11 | 0,30 | 0,04 | −0,02 | 0,94 / 0,35 | 0,88 / 0,05 |
| ters | adim5@- | yanlış (puan) | hepsi | 113 | 15 | 4 | 3,8 | 7,4 | 5,0 | 13,2 | 2,1 | −0,2 | 0,88 / 0,64 | 0,85 / 0,53 |
| ters | adim5@- | yanlış (puan) | başka dil | 62 | 14 | 3 | 2,7 | 6,6 | 4,2 | 5,8 | 1,5 | 0,7 | 0,80 / 0,22 | 0,80 / −0,11 |
| ters | adim8@- | pay | hepsi | 113 | 15 | 4 | 0,07 | 0,17 | 0,10 | 0,47 | 0,04 | 0,06 | 0,97 / 0,69 | 0,92 / 0,55 |
| ters | adim8@- | pay | başka dil | 62 | 14 | 3 | 0,08 | 0,20 | 0,12 | 0,30 | 0,04 | 0,07 | 0,96 / 0,35 | 0,81 / 0,05 |
| ters | adim8@- | yanlış (puan) | hepsi | 113 | 15 | 4 | 4,4 | 7,4 | 5,0 | 13,2 | 2,1 | 2,7 | 0,89 / 0,64 | 0,80 / 0,53 |
| ters | adim8@- | yanlış (puan) | başka dil | 62 | 14 | 3 | 4,4 | 6,6 | 4,5 | 5,8 | 1,5 | 3,8 | 0,80 / 0,22 | 0,46 / −0,11 |
| ters | prova@0.1 | pay | hepsi | 113 | 15 | 4 | 0,14 | 0,17 | 0,12 | 0,47 | 0,04 | −0,12 | 0,92 / 0,69 | 0,70 / 0,55 |
| ters | prova@0.1 | pay | başka dil | 62 | 14 | 3 | 0,12 | 0,20 | 0,13 | 0,30 | 0,04 | −0,10 | 0,85 / 0,35 | 0,57 / 0,05 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 113 | 15 | 4 | 5,4 | 7,4 | 5,6 | 13,2 | 2,1 | −4,2 | 0,79 / 0,64 | 0,68 / 0,53 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 62 | 14 | 3 | 3,2 | 6,6 | 4,6 | 5,8 | 1,5 | −1,9 | 0,73 / 0,22 | 0,60 / −0,11 |
| ters | prova@0.25 | pay | hepsi | 113 | 15 | 4 | 0,13 | 0,17 | 0,12 | 0,47 | 0,04 | −0,12 | 0,94 / 0,69 | 0,74 / 0,55 |
| ters | prova@0.25 | pay | başka dil | 62 | 14 | 3 | 0,12 | 0,20 | 0,13 | 0,30 | 0,04 | −0,11 | 0,90 / 0,35 | 0,60 / 0,05 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 113 | 15 | 4 | 5,1 | 7,4 | 5,5 | 13,2 | 2,1 | −4,0 | 0,81 / 0,64 | 0,70 / 0,53 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 62 | 14 | 3 | 2,9 | 6,6 | 4,5 | 5,8 | 1,5 | −2,0 | 0,76 / 0,22 | 0,65 / −0,11 |
| ters | prova@0.5 | pay | hepsi | 113 | 15 | 4 | 0,11 | 0,17 | 0,11 | 0,47 | 0,04 | −0,10 | 0,96 / 0,69 | 0,82 / 0,55 |
| ters | prova@0.5 | pay | başka dil | 62 | 14 | 3 | 0,11 | 0,20 | 0,12 | 0,30 | 0,04 | −0,10 | 0,94 / 0,35 | 0,69 / 0,05 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 113 | 15 | 4 | 4,5 | 7,4 | 5,3 | 13,2 | 2,1 | −3,2 | 0,86 / 0,64 | 0,77 / 0,53 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 62 | 14 | 3 | 2,7 | 6,6 | 4,3 | 5,8 | 1,5 | −1,7 | 0,80 / 0,22 | 0,72 / −0,11 |
| ters | prova@0.75 | pay | hepsi | 113 | 15 | 4 | 0,07 | 0,17 | 0,10 | 0,47 | 0,04 | −0,07 | 0,98 / 0,69 | 0,91 / 0,55 |
| ters | prova@0.75 | pay | başka dil | 62 | 14 | 3 | 0,08 | 0,20 | 0,12 | 0,30 | 0,04 | −0,08 | 0,97 / 0,35 | 0,83 / 0,05 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 113 | 15 | 4 | 3,8 | 7,4 | 5,0 | 13,2 | 2,1 | −2,1 | 0,89 / 0,64 | 0,84 / 0,53 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 62 | 14 | 3 | 2,2 | 6,6 | 4,2 | 5,8 | 1,5 | −0,9 | 0,81 / 0,22 | 0,81 / −0,11 |
| ters | prova@0.9 | pay | hepsi | 33 | 4 | 3 | 0,05 | 0,15 | 0,09 | 0,48 | 0,04 | −0,05 | 0,99 / 0,76 | 0,97 / 0,60 |
| ters | prova@0.9 | pay | başka dil | 20 | 4 | 3 | 0,05 | 0,15 | 0,09 | 0,32 | 0,04 | −0,05 | 0,99 / 0,51 | 0,93 / 0,30 |
| ters | prova@0.9 | yanlış (puan) | hepsi | 33 | 4 | 3 | 3,7 | 5,2 | 4,3 | 13,4 | 2,6 | −1,7 | 0,90 / 0,73 | 0,88 / 0,70 |
| ters | prova@0.9 | yanlış (puan) | başka dil | 20 | 4 | 3 | 1,9 | 3,5 | 2,6 | 5,2 | 2,1 | 0,3 | 0,85 / 0,43 | 0,81 / 0,32 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 33 | 4 | 0,11 | 0,85 | 0,91 | 4,8 | 0,81 |
| ilk 1 adım | 1,0 | 33 | 4 | 0,13 | 0,78 | 0,92 | 5,5 | 0,72 |
| ilk 2 adım | 2,0 | 33 | 4 | 0,11 | 0,84 | 0,97 | 4,8 | 0,79 |
| ilk 3 adım | 3,0 | 33 | 4 | 0,07 | 0,93 | 0,98 | 4,0 | 0,85 |
| ilk 5 adım | 5,0 | 33 | 4 | 0,03 | 0,97 | 0,98 | 3,6 | 0,88 |
| ilk 8 adım | 8,0 | 33 | 4 | 0,11 | 0,82 | 0,98 | 6,4 | 0,64 |
| prova: doz 0,1 olana kadar | 1,9 | 33 | 4 | 0,12 | 0,79 | 0,96 | 5,3 | 0,73 |
| prova: doz 0,25 olana kadar | 2,6 | 33 | 4 | 0,12 | 0,81 | 0,97 | 5,2 | 0,75 |
| prova: doz 0,5 olana kadar | 3,6 | 33 | 4 | 0,09 | 0,88 | 0,97 | 4,6 | 0,81 |
| prova: doz 0,75 olana kadar | 4,5 | 33 | 4 | 0,06 | 0,94 | 0,99 | 3,9 | 0,86 |
| prova: doz 0,9 olana kadar | 4,0 | 33 | 4 | 0,05 | 0,97 | 0,99 | 3,7 | 0,88 |

Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası 0,15, yanlış hatası 5,2 puan; 'değişmez' yanlış hatası 13,4 puan; tohum tavanı pay 0,04, yanlış 2,6 puan. Tam düzeltme 160 adımdır. Dokunulan biçimde kural ortalama 4,8. adımda siliniyor (en erken 4, en geç 5; ölçülen adımlarla): kısa prova o ana birkaç adım kala biter.

## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay

| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |
|---|---|---|---|---|---|---|---|
| lora1@0.25 | 113 | 15 | 4 | 0,14 / 0,11 / 0,17 | 0,70 / 0,78 / 0,55 | 5,5 / 5,2 / 7,4 / 13,2 | 0,68 / 0,74 / 0,53 |
| lora1@0.5 | 113 | 15 | 4 | 0,12 / 0,11 / 0,17 | 0,79 / 0,78 / 0,55 | 4,9 / 4,9 / 7,4 / 13,2 | 0,75 / 0,78 / 0,53 |
| lora1@0.75 | 113 | 15 | 4 | 0,10 / 0,12 / 0,17 | 0,82 / 0,77 / 0,55 | 4,4 / 4,4 / 7,4 / 13,2 | 0,83 / 0,82 / 0,53 |
| lora1@lin | 113 | 15 | 4 | 0,14 / 0,13 / 0,17 | 0,67 / 0,74 / 0,55 | 5,2 / 4,3 / 7,4 / 13,2 | 0,76 / 0,84 / 0,53 |
| lora1@quad | 113 | 15 | 4 | 0,17 / 0,13 / 0,17 | 0,53 / 0,72 / 0,55 | 6,2 / 5,0 / 7,4 / 13,2 | 0,62 / 0,77 / 0,53 |
| lora3@0.25 | 113 | 15 | 4 | 0,14 / 0,10 / 0,17 | 0,71 / 0,84 / 0,55 | 5,4 / 4,8 / 7,4 / 13,2 | 0,67 / 0,76 / 0,53 |
| lora3@0.5 | 113 | 15 | 4 | 0,12 / 0,09 / 0,17 | 0,79 / 0,84 / 0,55 | 5,1 / 4,6 / 7,4 / 13,2 | 0,73 / 0,77 / 0,53 |
| lora3@0.75 | 113 | 15 | 4 | 0,09 / 0,09 / 0,17 | 0,88 / 0,83 / 0,55 | 4,4 / 4,4 / 7,4 / 13,2 | 0,82 / 0,82 / 0,53 |
| lora3@lin | 113 | 15 | 4 | 0,08 / 0,09 / 0,17 | 0,86 / 0,82 / 0,55 | 3,9 / 4,0 / 7,4 / 13,2 | 0,85 / 0,84 / 0,53 |
| lora3@quad | 113 | 15 | 4 | 0,09 / 0,10 / 0,17 | 0,82 / 0,80 / 0,55 | 4,1 / 4,3 / 7,4 / 13,2 | 0,81 / 0,81 / 0,53 |
| ray@0.25 | 113 | 15 | 4 | 0,17 / 0,16 / 0,17 | 0,53 / 0,52 / 0,55 | 7,2 / 7,5 / 7,4 / 13,2 | 0,52 / 0,47 / 0,53 |
| ray@0.5 | 113 | 15 | 4 | 0,18 / 0,18 / 0,17 | 0,46 / 0,49 / 0,55 | 7,9 / 7,6 / 7,4 / 13,2 | 0,41 / 0,46 / 0,53 |
| ray@0.75 | 113 | 15 | 4 | 0,23 / 0,22 / 0,17 | 0,04 / 0,27 / 0,55 | 9,7 / 10,0 / 7,4 / 13,2 | 0,07 / 0,08 / 0,53 |
| ray@lin | 113 | 15 | 4 | 0,32 / 0,24 / 0,17 | −0,91 / 0,17 / 0,55 | 12,3 / 10,3 / 7,4 / 13,2 | −0,44 / 0,10 / 0,53 |
| ray@quad | 113 | 15 | 4 | 0,36 / 0,22 / 0,17 | −1,65 / 0,30 / 0,55 | 12,9 / 9,7 / 7,4 / 13,2 | −0,60 / 0,13 / 0,53 |
| adim1@- | 113 | 15 | 4 | 0,15 / 0,12 / 0,17 | 0,67 / 0,77 / 0,55 | 5,8 / 4,9 / 7,4 / 13,2 | 0,65 / 0,77 / 0,53 |
| adim2@- | 113 | 15 | 4 | 0,13 / 0,09 / 0,17 | 0,73 / 0,85 / 0,55 | 5,2 / 4,5 / 7,4 / 13,2 | 0,70 / 0,79 / 0,53 |
| adim3@- | 113 | 15 | 4 | 0,10 / 0,08 / 0,17 | 0,82 / 0,88 / 0,55 | 4,7 / 4,7 / 7,4 / 13,2 | 0,75 / 0,76 / 0,53 |
| adim5@- | 113 | 15 | 4 | 0,05 / 0,07 / 0,17 | 0,93 / 0,91 / 0,55 | 4,0 / 4,4 / 7,4 / 13,2 | 0,84 / 0,78 / 0,53 |
| adim8@- | 113 | 15 | 4 | 0,07 / 0,06 / 0,17 | 0,92 / 0,94 / 0,55 | 4,5 / 3,8 / 7,4 / 13,2 | 0,80 / 0,85 / 0,53 |
| prova@0.1 | 113 | 15 | 4 | 0,14 / 0,09 / 0,17 | 0,70 / 0,85 / 0,55 | 5,4 / 4,6 / 7,4 / 13,2 | 0,67 / 0,78 / 0,53 |
| prova@0.25 | 113 | 15 | 4 | 0,13 / 0,08 / 0,17 | 0,74 / 0,88 / 0,55 | 5,2 / 4,4 / 7,4 / 13,2 | 0,70 / 0,79 / 0,53 |
| prova@0.5 | 113 | 15 | 4 | 0,11 / 0,07 / 0,17 | 0,82 / 0,91 / 0,55 | 4,7 / 4,3 / 7,4 / 13,2 | 0,76 / 0,80 / 0,53 |
| prova@0.75 | 113 | 15 | 4 | 0,07 / 0,05 / 0,17 | 0,91 / 0,96 / 0,55 | 4,1 / 3,8 / 7,4 / 13,2 | 0,83 / 0,85 / 0,53 |
| prova@0.9 | 33 | 4 | 3 | 0,05 / 0,03 / 0,15 | 0,97 / 0,99 / 0,60 | 3,9 / 3,5 / 5,2 / 13,4 | 0,86 / 0,89 / 0,70 |

## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)

| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lora1@0.25 | end_wrong | 93 | 15 | 4 | 11,2 | 15,1 | 7,4 | 13,6 | 20,5 | 0,58 / 0,69 | −0,02 / 0,65 |
| lora1@0.25 | peak_wrong | 93 | 15 | 4 | 20,1 | 19,6 | 10,4 | 24,5 | 34,9 | 0,56 / 0,75 | 0,01 / 0,68 |
| lora1@0.25 | end_received | 93 | 15 | 4 | 0,30 | 0,33 | 0,24 | 0,41 | 0,55 | 0,60 / 0,67 | 0,20 / 0,57 |
| lora1@0.25 | peak_received | 93 | 15 | 4 | 0,51 | 0,48 | 0,37 | 0,72 | 0,82 | 0,60 / 0,65 | 0,21 / 0,55 |
| lora1@0.5 | end_wrong | 93 | 15 | 4 | 10,9 | 15,0 | 7,4 | 13,6 | 21,3 | 0,55 / 0,69 | 0,03 / 0,65 |
| lora1@0.5 | peak_wrong | 93 | 15 | 4 | 19,0 | 19,6 | 10,4 | 24,5 | 35,1 | 0,55 / 0,75 | 0,05 / 0,68 |
| lora1@0.5 | end_received | 93 | 15 | 4 | 0,31 | 0,35 | 0,24 | 0,41 | 0,52 | 0,53 / 0,67 | 0,14 / 0,57 |
| lora1@0.5 | peak_received | 93 | 15 | 4 | 0,48 | 0,51 | 0,37 | 0,72 | 0,77 | 0,52 / 0,65 | 0,15 / 0,55 |
| lora1@0.75 | end_wrong | 93 | 15 | 4 | 11,7 | 14,8 | 7,4 | 13,6 | 25,2 | 0,57 / 0,69 | 0,10 / 0,65 |
| lora1@0.75 | peak_wrong | 93 | 15 | 4 | 17,1 | 19,2 | 10,4 | 24,5 | 30,5 | 0,53 / 0,75 | 0,10 / 0,68 |
| lora1@0.75 | end_received | 93 | 15 | 4 | 0,35 | 0,37 | 0,24 | 0,41 | 0,58 | 0,47 / 0,67 | 0,10 / 0,57 |
| lora1@0.75 | peak_received | 93 | 15 | 4 | 0,45 | 0,53 | 0,37 | 0,72 | 0,68 | 0,44 / 0,65 | 0,11 / 0,55 |
| lora1@lin | end_wrong | 93 | 15 | 4 | 13,2 | 14,4 | 7,4 | 13,6 | 24,8 | 0,50 / 0,69 | 0,14 / 0,65 |
| lora1@lin | peak_wrong | 93 | 15 | 4 | 16,1 | 18,7 | 10,4 | 24,5 | 30,3 | 0,50 / 0,75 | 0,15 / 0,68 |
| lora1@lin | end_received | 93 | 15 | 4 | 0,40 | 0,39 | 0,24 | 0,41 | 0,54 | 0,41 / 0,67 | 0,09 / 0,57 |
| lora1@lin | peak_received | 93 | 15 | 4 | 0,46 | 0,55 | 0,37 | 0,72 | 0,75 | 0,37 / 0,65 | 0,07 / 0,55 |
| lora1@quad | end_wrong | 93 | 15 | 4 | 15,0 | 15,7 | 7,4 | 13,6 | 22,8 | 0,42 / 0,69 | 0,05 / 0,65 |
| lora1@quad | peak_wrong | 93 | 15 | 4 | 17,0 | 20,6 | 10,4 | 24,5 | 30,6 | 0,37 / 0,75 | 0,03 / 0,68 |
| lora1@quad | end_received | 93 | 15 | 4 | 0,44 | 0,40 | 0,24 | 0,41 | 0,59 | 0,41 / 0,67 | 0,10 / 0,57 |
| lora1@quad | peak_received | 93 | 15 | 4 | 0,47 | 0,56 | 0,37 | 0,72 | 0,75 | 0,36 / 0,65 | 0,06 / 0,55 |
| lora3@0.25 | end_wrong | 93 | 15 | 4 | 11,1 | 16,3 | 7,4 | 13,6 | 23,5 | 0,58 / 0,69 | −0,19 / 0,65 |
| lora3@0.25 | peak_wrong | 93 | 15 | 4 | 19,9 | 21,4 | 10,4 | 24,5 | 31,7 | 0,50 / 0,75 | −0,04 / 0,68 |
| lora3@0.25 | end_received | 93 | 15 | 4 | 0,28 | 0,28 | 0,24 | 0,41 | 0,55 | 0,71 / 0,67 | 0,48 / 0,57 |
| lora3@0.25 | peak_received | 93 | 15 | 4 | 0,50 | 0,40 | 0,37 | 0,72 | 0,75 | 0,72 / 0,65 | 0,48 / 0,55 |
| lora3@0.5 | end_wrong | 93 | 15 | 4 | 11,1 | 16,6 | 7,4 | 13,6 | 24,5 | 0,61 / 0,69 | −0,23 / 0,65 |
| lora3@0.5 | peak_wrong | 93 | 15 | 4 | 19,1 | 21,3 | 10,4 | 24,5 | 32,3 | 0,60 / 0,75 | −0,05 / 0,68 |
| lora3@0.5 | end_received | 93 | 15 | 4 | 0,29 | 0,29 | 0,24 | 0,41 | 0,50 | 0,70 / 0,67 | 0,47 / 0,57 |
| lora3@0.5 | peak_received | 93 | 15 | 4 | 0,49 | 0,42 | 0,37 | 0,72 | 0,69 | 0,68 / 0,65 | 0,46 / 0,55 |
| lora3@0.75 | end_wrong | 93 | 15 | 4 | 11,3 | 15,9 | 7,4 | 13,6 | 23,0 | 0,61 / 0,69 | −0,13 / 0,65 |
| lora3@0.75 | peak_wrong | 93 | 15 | 4 | 17,8 | 19,9 | 10,4 | 24,5 | 34,5 | 0,60 / 0,75 | 0,02 / 0,68 |
| lora3@0.75 | end_received | 93 | 15 | 4 | 0,31 | 0,32 | 0,24 | 0,41 | 0,58 | 0,63 / 0,67 | 0,36 / 0,57 |
| lora3@0.75 | peak_received | 93 | 15 | 4 | 0,45 | 0,46 | 0,37 | 0,72 | 0,76 | 0,59 / 0,65 | 0,35 / 0,55 |
| lora3@lin | end_wrong | 93 | 15 | 4 | 11,7 | 14,5 | 7,4 | 13,6 | 27,2 | 0,60 / 0,69 | 0,09 / 0,65 |
| lora3@lin | peak_wrong | 93 | 15 | 4 | 16,6 | 18,5 | 10,4 | 24,5 | 30,7 | 0,59 / 0,75 | 0,16 / 0,68 |
| lora3@lin | end_received | 93 | 15 | 4 | 0,34 | 0,34 | 0,24 | 0,41 | 0,56 | 0,59 / 0,67 | 0,23 / 0,57 |
| lora3@lin | peak_received | 93 | 15 | 4 | 0,44 | 0,49 | 0,37 | 0,72 | 0,73 | 0,58 / 0,65 | 0,23 / 0,55 |
| lora3@quad | end_wrong | 93 | 15 | 4 | 12,1 | 14,5 | 7,4 | 13,6 | 27,2 | 0,59 / 0,69 | 0,08 / 0,65 |
| lora3@quad | peak_wrong | 93 | 15 | 4 | 16,1 | 18,4 | 10,4 | 24,5 | 30,1 | 0,59 / 0,75 | 0,15 / 0,68 |
| lora3@quad | end_received | 93 | 15 | 4 | 0,35 | 0,33 | 0,24 | 0,41 | 0,53 | 0,57 / 0,67 | 0,26 / 0,57 |
| lora3@quad | peak_received | 93 | 15 | 4 | 0,43 | 0,47 | 0,37 | 0,72 | 0,73 | 0,57 / 0,65 | 0,25 / 0,55 |
| ray@0.25 | end_wrong | 93 | 15 | 4 | 12,2 | 14,0 | 7,4 | 13,6 | 23,2 | 0,47 / 0,69 | 0,13 / 0,65 |
| ray@0.25 | peak_wrong | 93 | 15 | 4 | 19,1 | 18,1 | 10,4 | 24,5 | 31,3 | 0,43 / 0,75 | 0,15 / 0,68 |
| ray@0.25 | end_received | 93 | 15 | 4 | 0,34 | 0,36 | 0,24 | 0,41 | 0,62 | 0,50 / 0,67 | 0,09 / 0,57 |
| ray@0.25 | peak_received | 93 | 15 | 4 | 0,50 | 0,48 | 0,37 | 0,72 | 0,86 | 0,46 / 0,65 | 0,09 / 0,55 |
| ray@0.5 | end_wrong | 93 | 15 | 4 | 13,3 | 14,4 | 7,4 | 13,6 | 24,1 | 0,46 / 0,69 | 0,12 / 0,65 |
| ray@0.5 | peak_wrong | 93 | 15 | 4 | 18,4 | 18,3 | 10,4 | 24,5 | 32,9 | 0,40 / 0,75 | 0,16 / 0,68 |
| ray@0.5 | end_received | 93 | 15 | 4 | 0,38 | 0,36 | 0,24 | 0,41 | 0,61 | 0,48 / 0,67 | 0,15 / 0,57 |
| ray@0.5 | peak_received | 93 | 15 | 4 | 0,49 | 0,48 | 0,37 | 0,72 | 0,73 | 0,49 / 0,65 | 0,15 / 0,55 |
| ray@0.75 | end_wrong | 93 | 15 | 4 | 15,7 | 16,3 | 7,4 | 13,6 | 28,3 | 0,43 / 0,69 | −0,23 / 0,65 |
| ray@0.75 | peak_wrong | 93 | 15 | 4 | 17,8 | 20,3 | 10,4 | 24,5 | 37,8 | 0,39 / 0,75 | −0,13 / 0,68 |
| ray@0.75 | end_received | 93 | 15 | 4 | 0,47 | 0,40 | 0,24 | 0,41 | 0,71 | 0,37 / 0,67 | 0,02 / 0,57 |
| ray@0.75 | peak_received | 93 | 15 | 4 | 0,50 | 0,54 | 0,37 | 0,72 | 0,94 | 0,36 / 0,65 | 0,06 / 0,55 |
| ray@lin | end_wrong | 93 | 15 | 4 | 18,5 | 15,2 | 7,4 | 13,6 | 24,3 | 0,39 / 0,69 | 0,11 / 0,65 |
| ray@lin | peak_wrong | 93 | 15 | 4 | 18,0 | 18,8 | 10,4 | 24,5 | 35,4 | 0,38 / 0,75 | 0,11 / 0,68 |
| ray@lin | end_received | 93 | 15 | 4 | 0,58 | 0,40 | 0,24 | 0,41 | 0,64 | 0,32 / 0,67 | 0,13 / 0,57 |
| ray@lin | peak_received | 93 | 15 | 4 | 0,56 | 0,54 | 0,37 | 0,72 | 0,93 | 0,32 / 0,65 | 0,12 / 0,55 |
| ray@quad | end_wrong | 93 | 15 | 4 | 19,2 | 14,5 | 7,4 | 13,6 | 24,7 | 0,39 / 0,69 | 0,10 / 0,65 |
| ray@quad | peak_wrong | 93 | 15 | 4 | 17,9 | 17,7 | 10,4 | 24,5 | 34,8 | 0,41 / 0,75 | 0,15 / 0,68 |
| ray@quad | end_received | 93 | 15 | 4 | 0,62 | 0,39 | 0,24 | 0,41 | 0,64 | 0,42 / 0,67 | 0,15 / 0,57 |
| ray@quad | peak_received | 93 | 15 | 4 | 0,59 | 0,54 | 0,37 | 0,72 | 0,85 | 0,36 / 0,65 | 0,12 / 0,55 |
| adim1@- | end_wrong | 93 | 15 | 4 | 11,3 | 16,2 | 7,4 | 13,6 | 20,3 | 0,53 / 0,69 | −0,13 / 0,65 |
| adim1@- | peak_wrong | 93 | 15 | 4 | 20,2 | 21,2 | 10,4 | 24,5 | 33,6 | 0,48 / 0,75 | −0,09 / 0,68 |
| adim1@- | end_received | 93 | 15 | 4 | 0,30 | 0,31 | 0,24 | 0,41 | 0,59 | 0,61 / 0,67 | 0,39 / 0,57 |
| adim1@- | peak_received | 93 | 15 | 4 | 0,52 | 0,45 | 0,37 | 0,72 | 0,76 | 0,59 / 0,65 | 0,37 / 0,55 |
| adim2@- | end_wrong | 93 | 15 | 4 | 10,9 | 15,1 | 7,4 | 13,6 | 21,2 | 0,62 / 0,69 | −0,01 / 0,65 |
| adim2@- | peak_wrong | 93 | 15 | 4 | 19,9 | 19,5 | 10,4 | 24,5 | 31,2 | 0,59 / 0,75 | 0,08 / 0,68 |
| adim2@- | end_received | 93 | 15 | 4 | 0,29 | 0,29 | 0,24 | 0,41 | 0,48 | 0,71 / 0,67 | 0,41 / 0,57 |
| adim2@- | peak_received | 93 | 15 | 4 | 0,50 | 0,41 | 0,37 | 0,72 | 0,73 | 0,71 / 0,65 | 0,41 / 0,55 |
| adim3@- | end_wrong | 93 | 15 | 4 | 10,5 | 14,4 | 7,4 | 13,6 | 25,1 | 0,70 / 0,69 | 0,07 / 0,65 |
| adim3@- | peak_wrong | 93 | 15 | 4 | 19,1 | 17,9 | 10,4 | 24,5 | 26,2 | 0,71 / 0,75 | 0,22 / 0,68 |
| adim3@- | end_received | 93 | 15 | 4 | 0,27 | 0,26 | 0,24 | 0,41 | 0,43 | 0,79 / 0,67 | 0,47 / 0,57 |
| adim3@- | peak_received | 93 | 15 | 4 | 0,47 | 0,37 | 0,37 | 0,72 | 0,59 | 0,81 / 0,65 | 0,49 / 0,55 |
| adim5@- | end_wrong | 93 | 15 | 4 | 10,0 | 11,0 | 7,4 | 13,6 | 22,5 | 0,80 / 0,69 | 0,25 / 0,65 |
| adim5@- | peak_wrong | 93 | 15 | 4 | 16,4 | 12,7 | 10,4 | 24,5 | 22,6 | 0,87 / 0,75 | 0,51 / 0,68 |
| adim5@- | end_received | 93 | 15 | 4 | 0,27 | 0,24 | 0,24 | 0,41 | 0,33 | 0,80 / 0,67 | 0,47 / 0,57 |
| adim5@- | peak_received | 93 | 15 | 4 | 0,39 | 0,31 | 0,37 | 0,72 | 0,57 | 0,89 / 0,65 | 0,56 / 0,55 |
| adim8@- | end_wrong | 93 | 15 | 4 | 10,9 | 11,3 | 7,4 | 13,6 | 22,2 | 0,74 / 0,69 | 0,29 / 0,65 |
| adim8@- | peak_wrong | 93 | 15 | 4 | 13,4 | 13,3 | 10,4 | 24,5 | 25,4 | 0,83 / 0,75 | 0,48 / 0,68 |
| adim8@- | end_received | 93 | 15 | 4 | 0,31 | 0,25 | 0,24 | 0,41 | 0,44 | 0,84 / 0,67 | 0,44 / 0,57 |
| adim8@- | peak_received | 93 | 15 | 4 | 0,32 | 0,33 | 0,37 | 0,72 | 0,63 | 0,89 / 0,65 | 0,50 / 0,55 |
| prova@0.1 | end_wrong | 93 | 15 | 4 | 11,0 | 15,2 | 7,4 | 13,6 | 19,1 | 0,59 / 0,69 | −0,01 / 0,65 |
| prova@0.1 | peak_wrong | 93 | 15 | 4 | 20,1 | 19,6 | 10,4 | 24,5 | 32,2 | 0,55 / 0,75 | 0,08 / 0,68 |
| prova@0.1 | end_received | 93 | 15 | 4 | 0,29 | 0,29 | 0,24 | 0,41 | 0,54 | 0,71 / 0,67 | 0,43 / 0,57 |
| prova@0.1 | peak_received | 93 | 15 | 4 | 0,51 | 0,41 | 0,37 | 0,72 | 0,74 | 0,72 / 0,65 | 0,44 / 0,55 |
| prova@0.25 | end_wrong | 93 | 15 | 4 | 11,0 | 15,5 | 7,4 | 13,6 | 21,5 | 0,64 / 0,69 | −0,10 / 0,65 |
| prova@0.25 | peak_wrong | 93 | 15 | 4 | 19,9 | 19,9 | 10,4 | 24,5 | 34,5 | 0,58 / 0,75 | 0,01 / 0,68 |
| prova@0.25 | end_received | 93 | 15 | 4 | 0,28 | 0,27 | 0,24 | 0,41 | 0,43 | 0,72 / 0,67 | 0,47 / 0,57 |
| prova@0.25 | peak_received | 93 | 15 | 4 | 0,50 | 0,39 | 0,37 | 0,72 | 0,73 | 0,76 / 0,65 | 0,49 / 0,55 |
| prova@0.5 | end_wrong | 93 | 15 | 4 | 10,6 | 14,2 | 7,4 | 13,6 | 22,5 | 0,70 / 0,69 | 0,01 / 0,65 |
| prova@0.5 | peak_wrong | 93 | 15 | 4 | 19,3 | 17,9 | 10,4 | 24,5 | 29,7 | 0,71 / 0,75 | 0,20 / 0,68 |
| prova@0.5 | end_received | 93 | 15 | 4 | 0,27 | 0,25 | 0,24 | 0,41 | 0,37 | 0,77 / 0,67 | 0,53 / 0,57 |
| prova@0.5 | peak_received | 93 | 15 | 4 | 0,48 | 0,36 | 0,37 | 0,72 | 0,56 | 0,81 / 0,65 | 0,55 / 0,55 |
| prova@0.75 | end_wrong | 93 | 15 | 4 | 10,4 | 13,8 | 7,4 | 13,6 | 23,1 | 0,73 / 0,69 | 0,02 / 0,65 |
| prova@0.75 | peak_wrong | 93 | 15 | 4 | 18,3 | 16,9 | 10,4 | 24,5 | 28,6 | 0,76 / 0,75 | 0,26 / 0,68 |
| prova@0.75 | end_received | 93 | 15 | 4 | 0,27 | 0,25 | 0,24 | 0,41 | 0,36 | 0,77 / 0,67 | 0,53 / 0,57 |
| prova@0.75 | peak_received | 93 | 15 | 4 | 0,45 | 0,35 | 0,37 | 0,72 | 0,51 | 0,82 / 0,65 | 0,54 / 0,55 |
| prova@0.9 | end_wrong | 26 | 4 | 3 | 14,1 | 12,2 | 9,5 | 17,8 | 23,4 | 0,75 / 0,60 | 0,40 / 0,62 |
| prova@0.9 | peak_wrong | 26 | 4 | 3 | 23,8 | 16,6 | 14,0 | 29,7 | 30,4 | 0,76 / 0,67 | 0,40 / 0,56 |
| prova@0.9 | end_received | 26 | 4 | 3 | 0,32 | 0,17 | 0,27 | 0,51 | 0,26 | 0,77 / 0,48 | 0,83 / 0,53 |
| prova@0.9 | peak_received | 26 | 4 | 3 | 0,61 | 0,23 | 0,43 | 0,92 | 0,25 | 0,95 / 0,60 | 0,76 / 0,49 |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|
| at_peak | lora1 | 21 | 3 | 22,7 | 15,1 | 37,8 | 49,1 | 0,95 / 0,50 |
| at_peak | lora3 | 89 | 12 | 23,1 | 11,0 | 10,8 | 34,5 | 0,60 / 0,81 |
| at_peak | ray | 105 | 14 | 24,7 | 9,1 | 10,0 | 32,8 | 0,33 / 0,82 |
| at_goal | lora1 | 21 | 3 | 18,0 | 6,1 | 37,2 | 44,4 | 0,96 / 0,30 |
| at_goal | lora3 | 89 | 12 | 19,0 | 9,0 | 10,0 | 29,0 | 0,59 / 0,83 |
| at_goal | ray | 105 | 14 | 21,3 | 7,7 | 9,9 | 27,7 | 0,33 / 0,83 |
| at_end | lora1 | 21 | 3 | 20,5 | 71,9 | 39,4 | 41,3 | 0,95 / 0,52 |
| at_end | lora3 | 89 | 12 | 21,7 | 8,2 | 8,2 | 28,1 | 0,63 / 0,82 |
| at_end | ray | 105 | 14 | 27,0 | 7,1 | 7,7 | 26,3 | 0,34 / 0,82 |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (113 grup; eşiği geçenlerin oranı 0,61)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 60 | 14 | 9 | 30 | 0,87 | 0,81 | 0,80 |
| her zaman uyar | 69 | 44 | 0 | 0 | 1,00 | 0,61 | 0,61 |
| kural türü benzerse uyar | 44 | 11 | 25 | 33 | 0,64 | 0,80 | 0,68 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (62 grup; eşiği geçenlerin oranı 0,40)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 20 | 11 | 5 | 26 | 0,80 | 0,65 | 0,74 |
| her zaman uyar | 25 | 37 | 0 | 0 | 1,00 | 0,40 | 0,40 |
| kural türü benzerse uyar | 10 | 10 | 15 | 27 | 0,40 | 0,50 | 0,60 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (113 grup; eşiği geçenlerin oranı 0,44)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 40 | 4 | 10 | 59 | 0,80 | 0,91 | 0,88 |
| her zaman uyar | 50 | 63 | 0 | 0 | 1,00 | 0,44 | 0,44 |
| kural türü benzerse uyar | 41 | 14 | 9 | 49 | 0,82 | 0,75 | 0,80 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (62 grup; eşiği geçenlerin oranı 0,19)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 11 | 2 | 1 | 48 | 0,92 | 0,85 | 0,95 |
| her zaman uyar | 12 | 50 | 0 | 0 | 1,00 | 0,19 | 0,19 |
| kural türü benzerse uyar | 9 | 11 | 3 | 39 | 0,75 | 0,45 | 0,77 |

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (113 grup; eşiği geçenlerin oranı 0,61)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 63 | 6 | 6 | 38 | 0,91 | 0,91 | 0,89 |
| her zaman uyar | 69 | 44 | 0 | 0 | 1,00 | 0,61 | 0,61 |
| kural türü benzerse uyar | 44 | 11 | 25 | 33 | 0,64 | 0,80 | 0,68 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (62 grup; eşiği geçenlerin oranı 0,40)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 21 | 3 | 4 | 34 | 0,84 | 0,88 | 0,89 |
| her zaman uyar | 25 | 37 | 0 | 0 | 1,00 | 0,40 | 0,40 |
| kural türü benzerse uyar | 10 | 10 | 15 | 27 | 0,40 | 0,50 | 0,60 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (113 grup; eşiği geçenlerin oranı 0,44)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 39 | 1 | 11 | 62 | 0,78 | 0,97 | 0,89 |
| her zaman uyar | 50 | 63 | 0 | 0 | 1,00 | 0,44 | 0,44 |
| kural türü benzerse uyar | 41 | 14 | 9 | 49 | 0,82 | 0,75 | 0,80 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (62 grup; eşiği geçenlerin oranı 0,19)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 10 | 0 | 2 | 50 | 0,83 | 1,00 | 0,97 |
| her zaman uyar | 12 | 50 | 0 | 0 | 1,00 | 0,19 | 0,19 |
| kural türü benzerse uyar | 9 | 11 | 3 | 39 | 0,75 | 0,45 | 0,77 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 3 | 8 | 8 | 8 | 5 | 9 | 6 | 1 | 4 | 3 | 4 | 0,85 |
| ayni-dil:ilgisiz | 3 | 8 | 8 | 16 | 10 | 18 | 16 | 8 | 7 | 1 | 5 | 0,57 |
| dil-gercek:benzer | 3 | 10 | 10 | 4 | 7 | 19 | 18 | 6 | 6 | 1 | 4 | 0,66 |
| dil-gercek:ilgisiz | 3 | 21 | 13 | 4 | 1 | 3 | 2 | 0 | 2 | 2 | 2 | 0,89 |
| dil:benzer | 3 | 10 | 10 | 9 | 14 | 43 | 33 | 30 | 8 | 0 | 2 | 0,34 |
| dil:ilgisiz | 3 | 21 | 13 | 9 | 6 | 9 | 7 | 2 | 6 | 1 | 6 | 0,78 |
| gercek | 4 | 15 | 15 | 5 | 19 | 60 | 52 | 50 | 14 | 0 | 2 | 0,17 |
| havuz | 4 | 5 | 5 | 5 | 41 | 92 | 78 | 90 | 5 | 0 | 0 | 0,02 |
| kardes | 4 | 15 | 15 | 10 | 34 | 78 | 69 | 78 | 15 | 0 | 0 | 0,01 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | Qwen2.5 | 4 | 4 | 9 | 4 | 9 | 6 | 2 | 1 | 0 | 1 | 0,68 |
| ayni-dil-gercek:ilgisiz | Qwen3 | 2 | 2 | 5 | 7 | 13 | 10 | 2 | 2 | 2 | 2 | 0,89 |
| ayni-dil-gercek:ilgisiz | salamandra-2b | 2 | 2 | 8 | 5 | 7 | 2 | 0 | 1 | 1 | 1 | 0,93 |
| ayni-dil:ilgisiz | Qwen2.5 | 4 | 4 | 16 | 5 | 14 | 10 | 4 | 3 | 1 | 3 | 0,75 |
| ayni-dil:ilgisiz | Qwen3 | 2 | 2 | 13 | 13 | 20 | 20 | 12 | 2 | 0 | 1 | 0,42 |
| ayni-dil:ilgisiz | salamandra-2b | 2 | 2 | 17 | 18 | 22 | 24 | 14 | 2 | 0 | 1 | 0,45 |
| dil-gercek:benzer | Qwen2.5 | 6 | 6 | 5 | 10 | 20 | 19 | 8 | 4 | 0 | 2 | 0,59 |
| dil-gercek:benzer | Qwen3 | 2 | 2 | 2 | 2 | 19 | 19 | 4 | 1 | 0 | 1 | 0,72 |
| dil-gercek:benzer | salamandra-2b | 2 | 2 | 4 | 1 | 16 | 14 | 1 | 1 | 1 | 1 | 0,91 |
| dil-gercek:ilgisiz | Qwen2.5 | 14 | 8 | 4 | 1 | 3 | 2 | 1 | 1 | 1 | 1 | 0,85 |
| dil-gercek:ilgisiz | Qwen3 | 5 | 3 | 3 | 0 | 3 | 2 | 0 | 1 | 1 | 1 | 0,94 |
| dil-gercek:ilgisiz | salamandra-2b | 2 | 2 | 4 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | – |
| dil:benzer | Qwen2.5 | 6 | 6 | 9 | 18 | 34 | 29 | 23 | 4 | 0 | 1 | 0,32 |
| dil:benzer | Qwen3 | 2 | 2 | 9 | 10 | 58 | 41 | 46 | 2 | 0 | 0 | 0,26 |
| dil:benzer | salamandra-2b | 2 | 2 | 11 | 9 | 56 | 39 | 32 | 2 | 0 | 1 | 0,44 |
| dil:ilgisiz | Qwen2.5 | 14 | 8 | 10 | 3 | 6 | 4 | 2 | 2 | 0 | 2 | 0,56 |
| dil:ilgisiz | Qwen3 | 5 | 3 | 9 | 8 | 11 | 11 | 3 | 2 | 0 | 2 | 0,74 |
| dil:ilgisiz | salamandra-2b | 2 | 2 | 10 | 20 | 26 | 16 | 3 | 2 | 1 | 2 | 1,04 |
| gercek | Qwen2.5 | 8 | 8 | 6 | 22 | 57 | 49 | 49 | 8 | 0 | 1 | 0,15 |
| gercek | Qwen3 | 3 | 3 | 3 | 22 | 78 | 64 | 66 | 3 | 0 | 0 | 0,16 |
| gercek | gpt2 | 1 | 1 | 0 | 22 | 63 | 66 | 27 | 1 | 0 | 1 | 0,57 |
| gercek | salamandra-2b | 3 | 3 | 5 | 7 | 52 | 43 | 46 | 2 | 0 | 0 | 0,07 |
| havuz | Qwen2.5 | 2 | 2 | 5 | 41 | 92 | 79 | 90 | 2 | 0 | 0 | 0,02 |
| havuz | Qwen3 | 1 | 1 | 5 | 42 | 91 | 79 | 89 | 1 | 0 | 0 | 0,03 |
| havuz | gpt2 | 1 | 1 | 5 | 42 | 92 | 84 | 92 | 1 | 0 | 0 | −0,00 |
| havuz | salamandra-2b | 1 | 1 | 4 | 37 | 92 | 70 | 90 | 1 | 0 | 0 | 0,03 |
| kardes | Qwen2.5 | 8 | 8 | 10 | 34 | 75 | 66 | 73 | 8 | 0 | 0 | 0,02 |
| kardes | Qwen3 | 3 | 3 | 10 | 35 | 80 | 71 | 79 | 3 | 0 | 0 | 0,02 |
| kardes | gpt2 | 1 | 1 | 2 | 46 | 96 | 92 | 96 | 1 | 0 | 0 | −0,01 |
| kardes | salamandra-2b | 3 | 3 | 13 | 32 | 81 | 69 | 82 | 3 | 0 | 0 | −0,01 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 8 | 0,96 | 0,13 | 0,18 | 0,12 | 0,04 |
| ayni-dil:ilgisiz | 8 | 0,86 | 0,28 | 0,48 | 0,44 | 0,25 |
| dil-gercek:benzer | 10 | 0,98 | 0,21 | 0,49 | 0,47 | 0,19 |
| dil-gercek:ilgisiz | 21 | 0,96 | 0,04 | 0,06 | 0,05 | 0,01 |
| dil:benzer | 10 | 0,90 | 0,46 | 1,05 | 0,82 | 0,73 |
| dil:ilgisiz | 21 | 0,87 | 0,13 | 0,21 | 0,19 | 0,06 |
| gercek | 15 | 0,97 | 0,48 | 1,31 | 1,15 | 1,09 |
| havuz | 5 | 0,95 | 0,91 | 2,00 | 1,72 | 1,97 |
| kardes | 15 | 0,90 | 0,90 | 1,86 | 1,68 | 1,85 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| ayni-dil-gercek:ilgisiz | 8 | 8 / 3 | 5,0 [1,5; 9,1] · [3,6; 7,4] | 9,5 [5,3; 14,0] · [7,2; 13,3] | 1,4 [0,1; 3,0] · [0,2; 1,8] | 8,1 [5,0; 11,4] · [6,9; 11,8] |
| ayni-dil:ilgisiz | 8 | 8 / 3 | 10,1 [3,9; 17,6] · [5,0; 17,5] | 17,8 [12,7; 23,3] · [14,2; 22,5] | 8,3 [4,0; 13,8] · [3,5; 14,4] | 9,4 [6,5; 13,2] · [8,1; 10,7] |
| dil-gercek:benzer | 10 | 10 / 3 | 6,6 [1,2; 13,5] · [0,5; 10,3] | 19,2 [10,3; 27,8] · [16,2; 20,1] | 6,1 [2,3; 10,2] · [1,4; 8,3] | 13,1 [6,9; 19,4] · [11,9; 15,0] |
| dil-gercek:ilgisiz | 21 | 13 / 3 | 1,0 [0,5; 1,7] · [0,1; 1,4] | 2,7 [0,9; 4,7] · [1,1; 3,0] | 0,4 [0,0; 0,8] · [−0,3; 0,5] | 2,4 [0,9; 4,0] · [1,4; 2,8] |
| dil:benzer | 10 | 10 / 3 | 14,4 [6,5; 23,2] · [9,5; 17,5] | 43,2 [28,9; 56,5] · [33,9; 58,1] | 29,5 [16,3; 43,6] · [23,3; 45,9] | 13,7 [8,6; 18,9] · [10,7; 24,1] |
| dil:ilgisiz | 21 | 13 / 3 | 5,9 [2,7; 10,5] · [3,2; 20,4] | 9,1 [5,7; 13,3] · [6,0; 25,7] | 2,0 [0,5; 3,6] · [1,6; 3,2] | 7,1 [4,6; 10,2] · [4,4; 22,5] |
| gercek | 15 | 15 / 4 | 18,7 [13,7; 24,1] · [10,8; 21,6] | 60,2 [49,5; 70,0] · [53,9; 73,9] | 50,3 [38,7; 60,7] · [40,9; 60,6] | 9,9 [5,3; 15,2] · [6,9; 21,1] |
| havuz | 5 | 5 / 4 | 40,5 [38,7; 41,9] · [38,5; 42,2] | 91,8 [91,4; 92,2] · [91,3; 92,1] | 90,0 [89,1; 91,1] · [89,1; 91,3] | 1,8 [0,9; 2,6] · [0,6; 2,3] |
| kardes | 15 | 15 / 4 | 34,4 [28,7; 39,9] · [32,8; 39,1] | 78,4 [71,4; 85,2] · [75,5; 87,8] | 77,7 [70,3; 85,0] · [74,3; 87,5] | 0,7 [−0,9; 2,7] · [−0,9; 1,4] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 10 / 21 | 8,5 [−0,9; 17,8] · [−10,9; 14,4] | 34,1 [20,0; 46,8] · [27,9; 47,2] | 27,5 [14,1; 41,3] · [21,6; 43,4] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 10 / 21 | 5,5 [0,2; 12,6] · [0,4; 8,9] | 16,5 [8,0; 25,1] · [15,1; 17,3] | 5,8 [2,2; 9,7] · [1,7; 7,7] |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B · en_number [be_present] · ters | 5,0 | 0,371 (7) | 0,014 | 26 | 0,387 | 0,019 | 1: 0,01 · 3: 0,08 · 5: 0,25 · 7: 0,37 · 10: 0,28 · 15: 0,10 · 20: 0,04 · 30: 0,02 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen2.5-0.5B · es_gender [new] · ters | 9,0 | 0,525 (7) | 0,037 | 14 | 0,336 | 0,020 | 1: 0,02 · 3: 0,20 · 5: 0,41 · 7: 0,53 · 10: 0,35 · 15: 0,15 · 20: 0,10 · 30: 0,06 · 40: 0,04 · 60: 0,02 · 80: 0,02 · 160: 0,04 |
| Qwen2.5-0.5B · es_number [be] · ters | 5,0 | 0,445 (5) | 0,023 | 20 | 0,250 | 0,015 | 1: 0,03 · 3: 0,24 · 5: 0,44 · 7: 0,40 · 10: 0,24 · 15: 0,17 · 20: 0,12 · 30: 0,04 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,02 |
| Qwen2.5-1.5B · en_number [be_present] · ters | 5,7 | 0,254 (10) | 0,011 | 23 | 0,177 | 0,010 | 1: 0,00 · 3: 0,01 · 5: 0,09 · 7: 0,21 · 10: 0,25 · 15: 0,09 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen2.5-1.5B · es_gender [new] · ters | 6,7 | 0,198 (7) | 0,014 | 14 | 0,090 | 0,010 | 1: 0,00 · 3: 0,01 · 5: 0,06 · 7: 0,20 · 10: 0,20 · 15: 0,06 · 20: 0,01 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen2.5-1.5B · es_number [be] · ters | 5,0 | 0,337 (7) | 0,013 | 27 | 0,132 | 0,007 | 1: 0,00 · 3: 0,03 · 5: 0,17 · 7: 0,34 · 10: 0,27 · 15: 0,09 · 20: 0,03 · 30: 0,02 · 40: 0,01 · 60: 0,01 · 80: 0,00 · 160: 0,01 |
| Qwen2.5-1.5B · hu_harmony [inessive] · ters | 8,0 | 0,876 (5) | 0,023 | 39 | 0,018 | 0,004 | 1: 0,00 · 3: 0,03 · 5: 0,88 · 7: 0,59 · 10: 0,27 · 15: 0,04 · 20: 0,02 · 30: 0,03 · 40: 0,02 · 60: 0,02 · 80: 0,01 · 160: 0,02 |
| Qwen2.5-1.5B · tr_harmony [plural] · ters | 21,7 | 0,947 (5) | 0,020 | 46 | 0,022 | 0,006 | 1: 0,00 · 3: 0,07 · 5: 0,95 · 7: 0,43 · 10: 0,25 · 15: 0,09 · 20: 0,05 · 30: 0,03 · 40: 0,03 · 60: 0,02 · 80: 0,02 · 160: 0,02 |
| Qwen3-4B-Base · en_number [be_present] · ters | 5,0 | 0,302 (7) | 0,021 | 15 | 0,149 | 0,018 | 1: 0,00 · 3: 0,01 · 5: 0,07 · 7: 0,30 · 10: 0,23 · 15: 0,04 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,02 |
| Qwen3-4B-Base · es_gender [new] · ters | 13,0 | 0,317 (7) | 0,025 | 13 | 0,115 | 0,020 | 1: 0,00 · 3: 0,01 · 5: 0,11 · 7: 0,32 · 10: 0,16 · 15: 0,02 · 20: 0,01 · 30: 0,01 · 40: 0,02 · 60: 0,02 · 80: 0,01 · 160: 0,03 |
| Qwen3-4B-Base · es_number [be] · ters | 4,0 | 0,355 (7) | 0,020 | 17 | 0,023 | 0,015 | 1: 0,00 · 3: 0,01 · 5: 0,11 · 7: 0,35 · 10: 0,18 · 15: 0,02 · 20: 0,01 · 30: 0,01 · 40: 0,01 · 60: 0,00 · 80: 0,01 · 160: 0,02 |
| gpt2-medium · en_number [be_present] · ters | 10,0 | 0,394 (15) | 0,005 | 72 | 0,570 | 0,018 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,06 · 10: 0,30 · 15: 0,39 · 20: 0,18 · 30: 0,09 · 40: 0,07 · 60: 0,02 · 80: 0,01 · 160: 0,01 |
| salamandra-2b · en_number [be_present] · ters | 4,0 | 0,334 (7) | 0,032 | 10 | 0,227 | 0,028 | 1: 0,02 · 3: 0,14 · 5: 0,26 · 7: 0,33 · 10: 0,16 · 15: 0,06 · 20: 0,04 · 30: 0,02 · 40: 0,02 · 60: 0,01 · 80: 0,02 · 160: 0,03 |
| salamandra-2b · es_gender [new] · ters | 8,0 | 0,653 (5) | 0,030 | 22 | 0,206 | 0,022 | 1: 0,02 · 3: 0,21 · 5: 0,65 · 7: 0,44 · 10: 0,13 · 15: 0,07 · 20: 0,05 · 30: 0,04 · 40: 0,03 · 60: 0,02 · 80: 0,02 · 160: 0,03 |
| salamandra-2b · es_number [be] · ters | 4,0 | 0,326 (7) | 0,031 | 11 | 0,123 | 0,025 | 1: 0,02 · 3: 0,08 · 5: 0,20 · 7: 0,33 · 10: 0,16 · 15: 0,08 · 20: 0,04 · 30: 0,02 · 40: 0,02 · 60: 0,02 · 80: 0,02 · 160: 0,03 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B · en_number [be_present] · ters | NVIDIA A100-SXM4-80GB · 32 | 9 | 5 | 10 | 7 | 135 | 90 | 8 |
| Qwen2.5-0.5B · es_gender [new] · ters | NVIDIA A100-SXM4-80GB · 32 | 18 | 10 | 19 | 14 | 149 | 97 | 9 |
| Qwen2.5-0.5B · es_number [be] · ters | NVIDIA A100-SXM4-80GB · 32 | 7 | 7 | 16 | 10 | 134 | 87 | 8 |
| Qwen2.5-1.5B · en_number [be_present] · ters | NVIDIA A100-SXM4-80GB · 32 | 58 | 37 | 73 | 32 | 273 | 191 | 20 |
| Qwen2.5-1.5B · es_gender [new] · ters | NVIDIA A100-SXM4-80GB · 32 | 56 | 32 | 60 | 41 | 290 | 199 | 21 |
| Qwen2.5-1.5B · es_number [be] · ters | NVIDIA A100-SXM4-80GB · 32 | 67 | 35 | 73 | 38 | 290 | 195 | 21 |
| Qwen2.5-1.5B · hu_harmony [inessive] · ters | NVIDIA A100-SXM4-80GB · 32 | 74 | 26 | 44 | 20 | 215 | 146 | 15 |
| Qwen2.5-1.5B · tr_harmony [plural] · ters | NVIDIA A100-SXM4-80GB · 32 | 54 | 28 | 54 | 33 | 285 | 191 | 19 |
| Qwen3-4B-Base · en_number [be_present] · ters | NVIDIA A100-SXM4-80GB · 32 | 52 | 33 | 65 | 27 | 258 | 185 | 18 |
| Qwen3-4B-Base · es_gender [new] · ters | NVIDIA A100-SXM4-80GB · 32 | 45 | 28 | 57 | 35 | 258 | 180 | 18 |
| Qwen3-4B-Base · es_number [be] · ters | NVIDIA A100-SXM4-80GB · 32 | 53 | 32 | 61 | 24 | 258 | 182 | 18 |
| gpt2-medium · en_number [be_present] · ters | NVIDIA A100-SXM4-80GB · 32 | 20 | 9 | 18 | 10 | 115 | 71 | 7 |
| salamandra-2b · en_number [be_present] · ters | NVIDIA A100-SXM4-80GB · 32 | 36 | 22 | 43 | 14 | 190 | 127 | 13 |
| salamandra-2b · es_gender [new] · ters | NVIDIA A100-SXM4-80GB · 32 | 14 | 8 | 18 | 9 | 111 | 75 | 7 |
| salamandra-2b · es_number [be] · ters | NVIDIA A100-SXM4-80GB · 32 | 46 | 19 | 38 | 16 | 184 | 121 | 13 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
