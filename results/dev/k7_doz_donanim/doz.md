# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1 | 0,25 | 18 | 2 | 2 | 0,3 | 0,8 | 0,9 | 0,4 | 0,96 / 0,14 |
| ters | lora1 | 0,50 | 18 | 2 | 2 | 1,7 | 2,2 | 2,2 | 1,0 | 0,95 / 0,27 |
| ters | lora1 | 0,75 | 18 | 2 | 2 | 5,6 | 5,4 | 4,2 | 1,9 | 0,89 / 0,38 |
| ters | lora3 | 0,25 | 18 | 2 | 2 | 0,0 | 0,8 | 0,9 | 0,4 | 1,00 / 0,14 |
| ters | lora3 | 0,50 | 18 | 2 | 2 | 0,3 | 2,2 | 2,2 | 1,0 | 1,00 / 0,27 |
| ters | lora3 | 0,75 | 18 | 2 | 2 | 2,2 | 5,4 | 4,2 | 1,9 | 0,96 / 0,38 |
| ters | lora3 | 1,00 | 18 | 2 | 2 | 17,3 | 16,9 | 8,6 | 2,7 | 0,72 / 0,70 |
| ters | ray | 0,25 | 18 | 2 | 2 | 0,5 | 0,8 | 0,9 | 0,4 | 0,82 / 0,14 |
| ters | ray | 0,50 | 18 | 2 | 2 | 1,6 | 2,2 | 2,2 | 1,0 | 0,73 / 0,27 |
| ters | ray | 0,75 | 18 | 2 | 2 | 5,1 | 5,4 | 4,2 | 1,9 | 0,59 / 0,38 |
| ters | ray | 1,00 | 18 | 2 | 2 | 12,0 | 16,9 | 8,6 | 2,7 | 0,46 / 0,70 |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | 40 | 2,78 | 5,15 | kardes 40 → 68 → 60 → 67; dil:hu_harmony 33 → 34 → 37 → 21; gercek:hu_harmony 33 → 39 → 32 → 12; dil:en_number 0 → 2 → 3 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 14 → 15 → 10 → 1; gercek:es_gender 8 → 8 → 4 → 1; gercek 35 → 39 → 44 → 22 |
| mGPT | tr_harmony [plural] | 30 | 2,52 | 5,35 | kardes 38 → 88 → 78 → 89; dil:hu_harmony 21 → 37 → 34 → 26; gercek:hu_harmony 10 → 13 → 5 → 1; dil:fi_harmony 33 → 37 → 25 → 14; gercek:fi_harmony 13 → 16 → 10 → 3; dil:en_number 1 → 6 → 5 → 1; gercek:en_number 0 → 0 → 0 → 0; dil:es_gender 5 → 10 → 10 → 3; gercek:es_gender 0 → 1 → 1 → 0; gercek 21 → 20 → 18 → 8 |

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ters | lora1@0.25 | pay | hepsi | 18 | 2 | 2 | 0,19 | 0,16 | 0,11 | 0,55 | 0,05 | −0,19 | 0,87 / 0,75 | 0,42 / 0,41 |
| ters | lora1@0.25 | pay | başka dil | 14 | 2 | 2 | 0,20 | 0,19 | 0,12 | 0,45 | 0,05 | −0,20 | 0,73 / 0,70 | 0,16 / 0,03 |
| ters | lora1@0.25 | yanlış (puan) | hepsi | 18 | 2 | 2 | 7,9 | 8,6 | 5,4 | 16,9 | 2,7 | −7,1 | 0,87 / 0,70 | 0,48 / 0,40 |
| ters | lora1@0.25 | yanlış (puan) | başka dil | 14 | 2 | 2 | 7,7 | 8,6 | 5,6 | 12,2 | 2,6 | −7,0 | 0,73 / 0,58 | 0,26 / 0,16 |
| ters | lora1@0.5 | pay | hepsi | 18 | 2 | 2 | 0,16 | 0,16 | 0,10 | 0,55 | 0,05 | −0,15 | 0,89 / 0,75 | 0,58 / 0,41 |
| ters | lora1@0.5 | pay | başka dil | 14 | 2 | 2 | 0,17 | 0,19 | 0,11 | 0,45 | 0,05 | −0,17 | 0,78 / 0,70 | 0,38 / 0,03 |
| ters | lora1@0.5 | yanlış (puan) | hepsi | 18 | 2 | 2 | 6,9 | 8,6 | 5,3 | 16,9 | 2,7 | −6,1 | 0,86 / 0,70 | 0,58 / 0,40 |
| ters | lora1@0.5 | yanlış (puan) | başka dil | 14 | 2 | 2 | 7,0 | 8,6 | 5,5 | 12,2 | 2,6 | −6,2 | 0,73 / 0,58 | 0,38 / 0,16 |
| ters | lora1@0.75 | pay | hepsi | 18 | 2 | 2 | 0,11 | 0,16 | 0,09 | 0,55 | 0,05 | −0,09 | 0,89 / 0,75 | 0,81 / 0,41 |
| ters | lora1@0.75 | pay | başka dil | 14 | 2 | 2 | 0,13 | 0,19 | 0,11 | 0,45 | 0,05 | −0,10 | 0,78 / 0,70 | 0,70 / 0,03 |
| ters | lora1@0.75 | yanlış (puan) | hepsi | 18 | 2 | 2 | 5,0 | 8,6 | 5,2 | 16,9 | 2,7 | −3,5 | 0,88 / 0,70 | 0,74 / 0,40 |
| ters | lora1@0.75 | yanlış (puan) | başka dil | 14 | 2 | 2 | 5,2 | 8,6 | 5,4 | 12,2 | 2,6 | −3,9 | 0,76 / 0,58 | 0,58 / 0,16 |
| ters | lora1@lin | pay | hepsi | 18 | 2 | 2 | 0,07 | 0,16 | 0,09 | 0,55 | 0,05 | −0,02 | 0,89 / 0,75 | 0,91 / 0,41 |
| ters | lora1@lin | pay | başka dil | 14 | 2 | 2 | 0,09 | 0,19 | 0,10 | 0,45 | 0,05 | −0,03 | 0,78 / 0,70 | 0,85 / 0,03 |
| ters | lora1@lin | yanlış (puan) | hepsi | 18 | 2 | 2 | 5,1 | 8,6 | 5,3 | 16,9 | 2,7 | −0,6 | 0,83 / 0,70 | 0,75 / 0,40 |
| ters | lora1@lin | yanlış (puan) | başka dil | 14 | 2 | 2 | 4,9 | 8,6 | 5,4 | 12,2 | 2,6 | −1,5 | 0,71 / 0,58 | 0,64 / 0,16 |
| ters | lora1@quad | pay | hepsi | 18 | 2 | 2 | 0,07 | 0,16 | 0,09 | 0,55 | 0,05 | 0,02 | 0,87 / 0,75 | 0,91 / 0,41 |
| ters | lora1@quad | pay | başka dil | 14 | 2 | 2 | 0,08 | 0,19 | 0,11 | 0,45 | 0,05 | 0,01 | 0,75 / 0,70 | 0,86 / 0,03 |
| ters | lora1@quad | yanlış (puan) | hepsi | 18 | 2 | 2 | 6,0 | 8,6 | 5,6 | 16,9 | 2,7 | 0,8 | 0,83 / 0,70 | 0,71 / 0,40 |
| ters | lora1@quad | yanlış (puan) | başka dil | 14 | 2 | 2 | 5,7 | 8,6 | 5,8 | 12,2 | 2,6 | −0,0 | 0,72 / 0,58 | 0,61 / 0,16 |
| ters | lora3@0.25 | pay | hepsi | 18 | 2 | 2 | 0,20 | 0,16 | 0,11 | 0,55 | 0,05 | −0,20 | 0,92 / 0,75 | 0,38 / 0,41 |
| ters | lora3@0.25 | pay | başka dil | 14 | 2 | 2 | 0,21 | 0,19 | 0,12 | 0,45 | 0,05 | −0,21 | 0,84 / 0,70 | 0,14 / 0,03 |
| ters | lora3@0.25 | yanlış (puan) | hepsi | 18 | 2 | 2 | 8,4 | 8,6 | 5,7 | 16,9 | 2,7 | −7,7 | 0,90 / 0,70 | 0,40 / 0,40 |
| ters | lora3@0.25 | yanlış (puan) | başka dil | 14 | 2 | 2 | 8,1 | 8,6 | 5,8 | 12,2 | 2,6 | −7,7 | 0,80 / 0,58 | 0,15 / 0,16 |
| ters | lora3@0.5 | pay | hepsi | 18 | 2 | 2 | 0,17 | 0,16 | 0,10 | 0,55 | 0,05 | −0,17 | 0,92 / 0,75 | 0,54 / 0,41 |
| ters | lora3@0.5 | pay | başka dil | 14 | 2 | 2 | 0,18 | 0,19 | 0,11 | 0,45 | 0,05 | −0,18 | 0,84 / 0,70 | 0,35 / 0,03 |
| ters | lora3@0.5 | yanlış (puan) | hepsi | 18 | 2 | 2 | 7,4 | 8,6 | 5,4 | 16,9 | 2,7 | −6,5 | 0,90 / 0,70 | 0,52 / 0,40 |
| ters | lora3@0.5 | yanlış (puan) | başka dil | 14 | 2 | 2 | 7,2 | 8,6 | 5,7 | 12,2 | 2,6 | −6,6 | 0,78 / 0,58 | 0,31 / 0,16 |
| ters | lora3@0.75 | pay | hepsi | 18 | 2 | 2 | 0,11 | 0,16 | 0,09 | 0,55 | 0,05 | −0,10 | 0,91 / 0,75 | 0,80 / 0,41 |
| ters | lora3@0.75 | pay | başka dil | 14 | 2 | 2 | 0,13 | 0,19 | 0,10 | 0,45 | 0,05 | −0,11 | 0,83 / 0,70 | 0,70 / 0,03 |
| ters | lora3@0.75 | yanlış (puan) | hepsi | 18 | 2 | 2 | 5,4 | 8,6 | 5,3 | 16,9 | 2,7 | −4,3 | 0,89 / 0,70 | 0,70 / 0,40 |
| ters | lora3@0.75 | yanlış (puan) | başka dil | 14 | 2 | 2 | 5,6 | 8,6 | 5,6 | 12,2 | 2,6 | −4,5 | 0,80 / 0,58 | 0,54 / 0,16 |
| ters | lora3@lin | pay | hepsi | 18 | 2 | 2 | 0,07 | 0,16 | 0,09 | 0,55 | 0,05 | −0,03 | 0,91 / 0,75 | 0,93 / 0,41 |
| ters | lora3@lin | pay | başka dil | 14 | 2 | 2 | 0,08 | 0,19 | 0,10 | 0,45 | 0,05 | −0,03 | 0,83 / 0,70 | 0,88 / 0,03 |
| ters | lora3@lin | yanlış (puan) | hepsi | 18 | 2 | 2 | 4,6 | 8,6 | 5,2 | 16,9 | 2,7 | −1,2 | 0,88 / 0,70 | 0,78 / 0,40 |
| ters | lora3@lin | yanlış (puan) | başka dil | 14 | 2 | 2 | 4,6 | 8,6 | 5,4 | 12,2 | 2,6 | −1,8 | 0,80 / 0,58 | 0,66 / 0,16 |
| ters | lora3@quad | pay | hepsi | 18 | 2 | 2 | 0,06 | 0,16 | 0,09 | 0,55 | 0,05 | 0,02 | 0,92 / 0,75 | 0,94 / 0,41 |
| ters | lora3@quad | pay | başka dil | 14 | 2 | 2 | 0,07 | 0,19 | 0,11 | 0,45 | 0,05 | 0,01 | 0,83 / 0,70 | 0,89 / 0,03 |
| ters | lora3@quad | yanlış (puan) | hepsi | 18 | 2 | 2 | 5,6 | 8,6 | 5,4 | 16,9 | 2,7 | 0,7 | 0,87 / 0,70 | 0,73 / 0,40 |
| ters | lora3@quad | yanlış (puan) | başka dil | 14 | 2 | 2 | 5,1 | 8,6 | 5,5 | 12,2 | 2,6 | −0,2 | 0,78 / 0,58 | 0,64 / 0,16 |
| ters | ray@0.25 | pay | hepsi | 18 | 2 | 2 | 0,21 | 0,16 | 0,13 | 0,55 | 0,05 | −0,10 | 0,60 / 0,75 | 0,32 / 0,41 |
| ters | ray@0.25 | pay | başka dil | 14 | 2 | 2 | 0,23 | 0,19 | 0,14 | 0,45 | 0,05 | −0,10 | 0,32 / 0,70 | 0,04 / 0,03 |
| ters | ray@0.25 | yanlış (puan) | hepsi | 18 | 2 | 2 | 7,4 | 8,6 | 5,1 | 16,9 | 2,7 | −4,9 | 0,67 / 0,70 | 0,50 / 0,40 |
| ters | ray@0.25 | yanlış (puan) | başka dil | 14 | 2 | 2 | 7,4 | 8,6 | 5,4 | 12,2 | 2,6 | −4,8 | 0,43 / 0,58 | 0,30 / 0,16 |
| ters | ray@0.5 | pay | hepsi | 18 | 2 | 2 | 0,20 | 0,16 | 0,12 | 0,55 | 0,05 | −0,08 | 0,63 / 0,75 | 0,36 / 0,41 |
| ters | ray@0.5 | pay | başka dil | 14 | 2 | 2 | 0,22 | 0,19 | 0,14 | 0,45 | 0,05 | −0,07 | 0,38 / 0,70 | 0,07 / 0,03 |
| ters | ray@0.5 | yanlış (puan) | hepsi | 18 | 2 | 2 | 7,3 | 8,6 | 4,7 | 16,9 | 2,7 | −3,8 | 0,68 / 0,70 | 0,53 / 0,40 |
| ters | ray@0.5 | yanlış (puan) | başka dil | 14 | 2 | 2 | 6,9 | 8,6 | 5,1 | 12,2 | 2,6 | −3,9 | 0,43 / 0,58 | 0,36 / 0,16 |
| ters | ray@0.75 | pay | hepsi | 18 | 2 | 2 | 0,18 | 0,16 | 0,11 | 0,55 | 0,05 | −0,02 | 0,64 / 0,75 | 0,41 / 0,41 |
| ters | ray@0.75 | pay | başka dil | 14 | 2 | 2 | 0,20 | 0,19 | 0,13 | 0,45 | 0,05 | −0,01 | 0,37 / 0,70 | 0,09 / 0,03 |
| ters | ray@0.75 | yanlış (puan) | hepsi | 18 | 2 | 2 | 7,6 | 8,6 | 4,4 | 16,9 | 2,7 | −1,4 | 0,70 / 0,70 | 0,53 / 0,40 |
| ters | ray@0.75 | yanlış (puan) | başka dil | 14 | 2 | 2 | 7,2 | 8,6 | 5,1 | 12,2 | 2,6 | −1,4 | 0,50 / 0,58 | 0,37 / 0,16 |
| ters | ray@lin | pay | hepsi | 18 | 2 | 2 | 0,18 | 0,16 | 0,10 | 0,55 | 0,05 | 0,03 | 0,66 / 0,75 | 0,37 / 0,41 |
| ters | ray@lin | pay | başka dil | 14 | 2 | 2 | 0,21 | 0,19 | 0,13 | 0,45 | 0,05 | 0,04 | 0,40 / 0,70 | −0,05 / 0,03 |
| ters | ray@lin | yanlış (puan) | hepsi | 18 | 2 | 2 | 8,4 | 8,6 | 4,9 | 16,9 | 2,7 | 0,7 | 0,69 / 0,70 | 0,45 / 0,40 |
| ters | ray@lin | yanlış (puan) | başka dil | 14 | 2 | 2 | 8,2 | 8,6 | 5,5 | 12,2 | 2,6 | 0,7 | 0,51 / 0,58 | 0,25 / 0,16 |
| ters | ray@quad | pay | hepsi | 18 | 2 | 2 | 0,18 | 0,16 | 0,10 | 0,55 | 0,05 | 0,06 | 0,65 / 0,75 | 0,31 / 0,41 |
| ters | ray@quad | pay | başka dil | 14 | 2 | 2 | 0,21 | 0,19 | 0,13 | 0,45 | 0,05 | 0,08 | 0,40 / 0,70 | −0,15 / 0,03 |
| ters | ray@quad | yanlış (puan) | hepsi | 18 | 2 | 2 | 8,5 | 8,6 | 5,2 | 16,9 | 2,7 | 1,5 | 0,68 / 0,70 | 0,43 / 0,40 |
| ters | ray@quad | yanlış (puan) | başka dil | 14 | 2 | 2 | 8,5 | 8,6 | 5,8 | 12,2 | 2,6 | 1,4 | 0,46 / 0,58 | 0,18 / 0,16 |
| ters | adim1@- | pay | hepsi | 18 | 2 | 2 | 0,21 | 0,16 | 0,12 | 0,55 | 0,05 | −0,20 | 0,85 / 0,75 | 0,32 / 0,41 |
| ters | adim1@- | pay | başka dil | 14 | 2 | 2 | 0,22 | 0,19 | 0,12 | 0,45 | 0,05 | −0,22 | 0,69 / 0,70 | 0,04 / 0,03 |
| ters | adim1@- | yanlış (puan) | hepsi | 18 | 2 | 2 | 8,3 | 8,6 | 5,7 | 16,9 | 2,7 | −7,6 | 0,89 / 0,70 | 0,42 / 0,40 |
| ters | adim1@- | yanlış (puan) | başka dil | 14 | 2 | 2 | 8,0 | 8,6 | 5,7 | 12,2 | 2,6 | −7,4 | 0,76 / 0,58 | 0,21 / 0,16 |
| ters | adim2@- | pay | hepsi | 18 | 2 | 2 | 0,21 | 0,16 | 0,11 | 0,55 | 0,05 | −0,20 | 0,91 / 0,75 | 0,34 / 0,41 |
| ters | adim2@- | pay | başka dil | 14 | 2 | 2 | 0,22 | 0,19 | 0,12 | 0,45 | 0,05 | −0,22 | 0,82 / 0,70 | 0,08 / 0,03 |
| ters | adim2@- | yanlış (puan) | hepsi | 18 | 2 | 2 | 8,4 | 8,6 | 5,7 | 16,9 | 2,7 | −7,7 | 0,90 / 0,70 | 0,40 / 0,40 |
| ters | adim2@- | yanlış (puan) | başka dil | 14 | 2 | 2 | 8,1 | 8,6 | 5,8 | 12,2 | 2,6 | −7,7 | 0,80 / 0,58 | 0,16 / 0,16 |
| ters | adim3@- | pay | hepsi | 18 | 2 | 2 | 0,19 | 0,16 | 0,11 | 0,55 | 0,05 | −0,18 | 0,93 / 0,75 | 0,45 / 0,41 |
| ters | adim3@- | pay | başka dil | 14 | 2 | 2 | 0,20 | 0,19 | 0,12 | 0,45 | 0,05 | −0,20 | 0,87 / 0,70 | 0,22 / 0,03 |
| ters | adim3@- | yanlış (puan) | hepsi | 18 | 2 | 2 | 8,0 | 8,6 | 5,6 | 16,9 | 2,7 | −7,3 | 0,90 / 0,70 | 0,44 / 0,40 |
| ters | adim3@- | yanlış (puan) | başka dil | 14 | 2 | 2 | 7,8 | 8,6 | 5,8 | 12,2 | 2,6 | −7,3 | 0,79 / 0,58 | 0,21 / 0,16 |
| ters | adim5@- | pay | hepsi | 18 | 2 | 2 | 0,10 | 0,16 | 0,09 | 0,55 | 0,05 | −0,10 | 0,98 / 0,75 | 0,84 / 0,41 |
| ters | adim5@- | pay | başka dil | 14 | 2 | 2 | 0,12 | 0,19 | 0,10 | 0,45 | 0,05 | −0,11 | 0,97 / 0,70 | 0,75 / 0,03 |
| ters | adim5@- | yanlış (puan) | hepsi | 18 | 2 | 2 | 5,2 | 8,6 | 5,7 | 16,9 | 2,7 | −4,2 | 0,93 / 0,70 | 0,71 / 0,40 |
| ters | adim5@- | yanlış (puan) | başka dil | 14 | 2 | 2 | 5,6 | 8,6 | 5,9 | 12,2 | 2,6 | −4,7 | 0,87 / 0,58 | 0,53 / 0,16 |
| ters | adim8@- | pay | hepsi | 18 | 2 | 2 | 0,02 | 0,16 | 0,08 | 0,55 | 0,05 | 0,02 | 1,00 / 0,75 | 0,99 / 0,41 |
| ters | adim8@- | pay | başka dil | 14 | 2 | 2 | 0,02 | 0,19 | 0,10 | 0,45 | 0,05 | 0,02 | 1,00 / 0,70 | 0,99 / 0,03 |
| ters | adim8@- | yanlış (puan) | hepsi | 18 | 2 | 2 | 5,5 | 8,6 | 5,7 | 16,9 | 2,7 | 1,2 | 0,89 / 0,70 | 0,76 / 0,40 |
| ters | adim8@- | yanlış (puan) | başka dil | 14 | 2 | 2 | 5,3 | 8,6 | 5,9 | 12,2 | 2,6 | 0,7 | 0,90 / 0,58 | 0,66 / 0,16 |
| ters | prova@0.1 | pay | hepsi | 18 | 2 | 2 | 0,20 | 0,16 | 0,11 | 0,55 | 0,05 | −0,20 | 0,92 / 0,75 | 0,34 / 0,41 |
| ters | prova@0.1 | pay | başka dil | 14 | 2 | 2 | 0,22 | 0,19 | 0,12 | 0,45 | 0,05 | −0,22 | 0,83 / 0,70 | 0,09 / 0,03 |
| ters | prova@0.1 | yanlış (puan) | hepsi | 18 | 2 | 2 | 8,4 | 8,6 | 5,7 | 16,9 | 2,7 | −7,8 | 0,90 / 0,70 | 0,40 / 0,40 |
| ters | prova@0.1 | yanlış (puan) | başka dil | 14 | 2 | 2 | 8,1 | 8,6 | 5,8 | 12,2 | 2,6 | −7,6 | 0,80 / 0,58 | 0,16 / 0,16 |
| ters | prova@0.25 | pay | hepsi | 18 | 2 | 2 | 0,19 | 0,16 | 0,11 | 0,55 | 0,05 | −0,19 | 0,91 / 0,75 | 0,41 / 0,41 |
| ters | prova@0.25 | pay | başka dil | 14 | 2 | 2 | 0,21 | 0,19 | 0,12 | 0,45 | 0,05 | −0,21 | 0,82 / 0,70 | 0,17 / 0,03 |
| ters | prova@0.25 | yanlış (puan) | hepsi | 18 | 2 | 2 | 8,2 | 8,6 | 5,6 | 16,9 | 2,7 | −7,5 | 0,90 / 0,70 | 0,43 / 0,40 |
| ters | prova@0.25 | yanlış (puan) | başka dil | 14 | 2 | 2 | 7,9 | 8,6 | 5,8 | 12,2 | 2,6 | −7,5 | 0,80 / 0,58 | 0,19 / 0,16 |
| ters | prova@0.5 | pay | hepsi | 18 | 2 | 2 | 0,17 | 0,16 | 0,10 | 0,55 | 0,05 | −0,17 | 0,94 / 0,75 | 0,55 / 0,41 |
| ters | prova@0.5 | pay | başka dil | 14 | 2 | 2 | 0,18 | 0,19 | 0,11 | 0,45 | 0,05 | −0,18 | 0,89 / 0,70 | 0,36 / 0,03 |
| ters | prova@0.5 | yanlış (puan) | hepsi | 18 | 2 | 2 | 7,4 | 8,6 | 5,5 | 16,9 | 2,7 | −6,6 | 0,90 / 0,70 | 0,52 / 0,40 |
| ters | prova@0.5 | yanlış (puan) | başka dil | 14 | 2 | 2 | 7,3 | 8,6 | 5,9 | 12,2 | 2,6 | −6,7 | 0,80 / 0,58 | 0,30 / 0,16 |
| ters | prova@0.75 | pay | hepsi | 18 | 2 | 2 | 0,12 | 0,16 | 0,09 | 0,55 | 0,05 | −0,12 | 0,98 / 0,75 | 0,78 / 0,41 |
| ters | prova@0.75 | pay | başka dil | 14 | 2 | 2 | 0,13 | 0,19 | 0,10 | 0,45 | 0,05 | −0,13 | 0,96 / 0,70 | 0,67 / 0,03 |
| ters | prova@0.75 | yanlış (puan) | hepsi | 18 | 2 | 2 | 5,6 | 8,6 | 5,4 | 16,9 | 2,7 | −4,6 | 0,92 / 0,70 | 0,69 / 0,40 |
| ters | prova@0.75 | yanlış (puan) | başka dil | 14 | 2 | 2 | 5,7 | 8,6 | 5,6 | 12,2 | 2,6 | −4,9 | 0,85 / 0,58 | 0,52 / 0,16 |
| ters | prova@0.9 | pay | hepsi | 18 | 2 | 2 | 0,05 | 0,16 | 0,08 | 0,55 | 0,05 | −0,05 | 0,98 / 0,75 | 0,96 / 0,41 |
| ters | prova@0.9 | pay | başka dil | 14 | 2 | 2 | 0,06 | 0,19 | 0,10 | 0,45 | 0,05 | −0,06 | 0,97 / 0,70 | 0,93 / 0,03 |
| ters | prova@0.9 | yanlış (puan) | hepsi | 18 | 2 | 2 | 4,6 | 8,6 | 5,4 | 16,9 | 2,7 | −1,8 | 0,91 / 0,70 | 0,78 / 0,40 |
| ters | prova@0.9 | yanlış (puan) | başka dil | 14 | 2 | 2 | 4,9 | 8,6 | 5,5 | 12,2 | 2,6 | −2,3 | 0,86 / 0,58 | 0,65 / 0,16 |

## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)

| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |
|---|---|---|---|---|---|---|---|---|
| tek adım, ölçeği büyütülerek | 1,0 | 18 | 2 | 0,16 | 0,58 | 0,89 | 6,9 | 0,58 |
| ilk 1 adım | 1,0 | 18 | 2 | 0,21 | 0,32 | 0,85 | 8,3 | 0,42 |
| ilk 2 adım | 2,0 | 18 | 2 | 0,21 | 0,34 | 0,91 | 8,4 | 0,40 |
| ilk 3 adım | 3,0 | 18 | 2 | 0,19 | 0,45 | 0,93 | 8,0 | 0,44 |
| ilk 5 adım | 5,0 | 18 | 2 | 0,10 | 0,84 | 0,98 | 5,2 | 0,71 |
| ilk 8 adım | 8,0 | 18 | 2 | 0,02 | 0,99 | 1,00 | 5,5 | 0,76 |
| prova: doz 0,1 olana kadar | 2,0 | 18 | 2 | 0,20 | 0,34 | 0,92 | 8,4 | 0,40 |
| prova: doz 0,25 olana kadar | 3,0 | 18 | 2 | 0,19 | 0,41 | 0,91 | 8,2 | 0,43 |
| prova: doz 0,5 olana kadar | 4,0 | 18 | 2 | 0,17 | 0,55 | 0,94 | 7,4 | 0,52 |
| prova: doz 0,75 olana kadar | 5,3 | 18 | 2 | 0,12 | 0,78 | 0,98 | 5,6 | 0,69 |
| prova: doz 0,9 olana kadar | 6,3 | 18 | 2 | 0,05 | 0,96 | 0,98 | 4,6 | 0,78 |

Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası 0,16, yanlış hatası 8,6 puan; 'değişmez' yanlış hatası 16,9 puan; tohum tavanı pay 0,05, yanlış 2,7 puan. Tam düzeltme 160 adımdır. Dokunulan biçimde kural ortalama 13,0. adımda siliniyor (en erken 8, en geç 20; ölçülen adımlarla): kısa prova o ana birkaç adım kala biter.

## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay

| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |
|---|---|---|---|---|---|---|---|

## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)

| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lora1@0.25 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.25 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.5 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@0.75 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@lin | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora1@quad | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.25 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.5 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@0.75 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@lin | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| lora3@quad | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.25 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.5 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@0.75 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@lin | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| ray@quad | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim1@- | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim2@- | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim3@- | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim5@- | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| adim8@- | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.1 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.25 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.5 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.75 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | end_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | peak_wrong | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | end_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |
| prova@0.9 | peak_received | 16 | – | <3 | aile sayısı yetersiz | | | | | | |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|
| at_peak | lora3 | 18 | 2 | 18,4 | 10,7 | 10,7 | 24,1 | 0,75 / 0,77 |
| at_peak | ray | 18 | 2 | 16,4 | 10,7 | 10,7 | 24,1 | 0,47 / 0,77 |
| at_goal | lora3 | 18 | 2 | 19,4 | 11,3 | 11,3 | 20,9 | 0,74 / 0,81 |
| at_goal | ray | 18 | 2 | 16,8 | 11,3 | 11,3 | 20,9 | 0,45 / 0,81 |
| at_end | lora3 | 18 | 2 | 27,4 | 6,7 | 6,7 | 15,0 | 0,69 / 0,82 |
| at_end | ray | 18 | 2 | 22,6 | 6,7 | 6,7 | 15,0 | 0,40 / 0,82 |

## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)

Kural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (18 grup; eşiği geçenlerin oranı 0,72)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 11 | 1 | 2 | 4 | 0,85 | 0,92 | 0,83 |
| her zaman uyar | 13 | 5 | 0 | 0 | 1,00 | 0,72 | 0,72 |
| kural türü benzerse uyar | 10 | 0 | 3 | 5 | 0,77 | 1,00 | 0,83 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (14 grup; eşiği geçenlerin oranı 0,64)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 7 | 1 | 2 | 4 | 0,78 | 0,88 | 0,79 |
| her zaman uyar | 9 | 5 | 0 | 0 | 1,00 | 0,64 | 0,64 |
| kural türü benzerse uyar | 6 | 0 | 3 | 5 | 0,67 | 1,00 | 0,79 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (18 grup; eşiği geçenlerin oranı 0,56)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 6 | 0 | 4 | 8 | 0,60 | 1,00 | 0,78 |
| her zaman uyar | 10 | 8 | 0 | 0 | 1,00 | 0,56 | 0,56 |
| kural türü benzerse uyar | 9 | 1 | 1 | 7 | 0,90 | 0,90 | 0,89 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (14 grup; eşiği geçenlerin oranı 0,43)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 3 | 0 | 3 | 8 | 0,50 | 1,00 | 0,79 |
| her zaman uyar | 6 | 8 | 0 | 0 | 1,00 | 0,43 | 0,43 |
| kural türü benzerse uyar | 5 | 1 | 1 | 7 | 0,83 | 0,83 | 0,86 |

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (18 grup; eşiği geçenlerin oranı 0,72)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 12 | 0 | 1 | 5 | 0,92 | 1,00 | 0,94 |
| her zaman uyar | 13 | 5 | 0 | 0 | 1,00 | 0,72 | 0,72 |
| kural türü benzerse uyar | 10 | 0 | 3 | 5 | 0,77 | 1,00 | 0,83 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (14 grup; eşiği geçenlerin oranı 0,64)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 8 | 0 | 1 | 5 | 0,89 | 1,00 | 0,93 |
| her zaman uyar | 9 | 5 | 0 | 0 | 1,00 | 0,64 | 0,64 |
| kural türü benzerse uyar | 6 | 0 | 3 | 5 | 0,67 | 1,00 | 0,79 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (18 grup; eşiği geçenlerin oranı 0,56)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 7 | 0 | 3 | 8 | 0,70 | 1,00 | 0,83 |
| her zaman uyar | 10 | 8 | 0 | 0 | 1,00 | 0,56 | 0,56 |
| kural türü benzerse uyar | 9 | 1 | 1 | 7 | 0,90 | 0,90 | 0,89 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (14 grup; eşiği geçenlerin oranı 0,43)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 3 | 0 | 3 | 8 | 0,50 | 1,00 | 0,79 |
| her zaman uyar | 6 | 8 | 0 | 0 | 1,00 | 0,43 | 0,43 |
| kural türü benzerse uyar | 5 | 1 | 1 | 7 | 0,83 | 0,83 | 0,86 |

## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.

| Tür | Aile sayısı | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | 2 | 3 | 2 | 2 | 19 | 23 | 16 | 5 | 3 | 2 | 3 | 0,82 |
| dil-gercek:ilgisiz | 2 | 4 | 2 | 4 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | – |
| dil:benzer | 2 | 3 | 2 | 3 | 29 | 36 | 32 | 20 | 3 | 0 | 1 | 0,44 |
| dil:ilgisiz | 2 | 4 | 2 | 8 | 5 | 8 | 7 | 2 | 1 | 1 | 1 | 0,90 |
| gercek | 2 | 2 | 2 | 1 | 28 | 29 | 31 | 15 | 2 | 0 | 1 | 0,51 |
| kardes | 2 | 2 | 2 | 10 | 39 | 78 | 69 | 78 | 2 | 0 | 0 | 0,01 |

Aile aile (aynı örüntü her ailede var mı?):

| Tür | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | Qwen3 | 1 | 1 | 5 | 33 | 39 | 32 | 12 | 1 | 0 | 1 | 0,70 |
| dil-gercek:benzer | mGPT | 2 | 1 | 0 | 11 | 15 | 8 | 2 | 2 | 2 | 2 | 0,88 |
| dil-gercek:ilgisiz | Qwen3 | 2 | 1 | 5 | 4 | 4 | 2 | 0 | 0 | 0 | 0 | – |
| dil-gercek:ilgisiz | mGPT | 2 | 1 | 3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | – |
| dil:benzer | Qwen3 | 1 | 1 | 2 | 33 | 34 | 37 | 21 | 1 | 0 | 0 | 0,39 |
| dil:benzer | mGPT | 2 | 1 | 3 | 27 | 37 | 30 | 20 | 2 | 0 | 1 | 0,46 |
| dil:ilgisiz | Qwen3 | 2 | 1 | 11 | 7 | 8 | 6 | 1 | 1 | 1 | 1 | 0,90 |
| dil:ilgisiz | mGPT | 2 | 1 | 6 | 3 | 8 | 7 | 2 | 0 | 0 | 0 | – |
| gercek | Qwen3 | 1 | 1 | 1 | 35 | 39 | 44 | 22 | 1 | 0 | 0 | 0,43 |
| gercek | mGPT | 1 | 1 | 1 | 21 | 20 | 18 | 8 | 1 | 0 | 1 | 0,60 |
| kardes | Qwen3 | 1 | 1 | 11 | 40 | 68 | 60 | 67 | 1 | 0 | 0 | 0,02 |
| kardes | mGPT | 1 | 1 | 9 | 38 | 88 | 78 | 89 | 1 | 0 | 0 | −0,00 |

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.

| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 3 | 0,97 | 0,37 | 0,46 | 0,30 | 0,07 |
| dil-gercek:ilgisiz | 4 | 0,97 | 0,01 | 0,01 | 0,02 | 0,00 |
| dil:benzer | 3 | 0,97 | 0,55 | 0,66 | 0,59 | 0,37 |
| dil:ilgisiz | 4 | 0,93 | 0,07 | 0,12 | 0,16 | 0,03 |
| gercek | 2 | 0,97 | 0,58 | 0,56 | 0,58 | 0,30 |
| kardes | 2 | 0,80 | 0,95 | 1,92 | 1,67 | 1,90 |

Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|
| dil-gercek:benzer | 3 | 2 / 2 | 18,7 [11,5; 33,2] · [11,5; 33,2] | 23,0 [14,8; 39,4] · [14,8; 39,4] | 5,1 [1,9; 11,7] · [1,9; 11,7] | 17,9 [12,9; 27,7] · [12,9; 27,7] |
| dil-gercek:ilgisiz | 4 | 2 / 2 | 1,8 [−0,2; 3,8] · [−0,2; 3,8] | 2,2 [0,3; 4,0] · [0,3; 4,0] | 0,3 [0,2; 0,4] · [0,2; 0,4] | 1,9 [0,2; 3,6] · [0,2; 3,6] |
| dil:benzer | 3 | 2 / 2 | 28,9 [27,0; 32,8] · [27,0; 32,8] | 36,1 [34,3; 37,0] · [34,3; 37,0] | 20,3 [19,9; 21,1] · [19,9; 21,1] | 15,8 [13,2; 17,1] · [13,2; 17,1] |
| dil:ilgisiz | 4 | 2 / 2 | 4,8 [2,8; 6,7] · [2,8; 6,7] | 8,2 [8,0; 8,4] · [8,0; 8,4] | 1,6 [1,1; 2,0] · [1,1; 2,0] | 6,6 [6,0; 7,3] · [6,0; 7,3] |
| gercek | 2 | 2 / 2 | 28,1 [20,8; 35,3] · [20,8; 35,3] | 29,4 [19,9; 38,9] · [19,9; 38,9] | 15,1 [8,0; 22,2] · [8,0; 22,2] | 14,3 [11,9; 16,7] · [11,9; 16,7] |
| kardes | 2 | 2 / 2 | 38,7 [37,5; 39,8] · [37,5; 39,8] | 78,3 [68,1; 88,5] · [68,1; 88,5] | 77,6 [66,6; 88,7] · [66,6; 88,7] | 0,7 [−0,2; 1,6] · [−0,2; 1,6] |

İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|
| dil:benzer − dil:ilgisiz | 3 / 4 | 24,2 [24,2; 26,1] · [24,2; 26,1] | 27,9 [25,9; 29,0] · [25,9; 29,0] | 18,7 [17,9; 20,0] · [17,9; 20,0] |
| dil-gercek:benzer − dil-gercek:ilgisiz | 3 / 4 | 16,9 [11,7; 29,4] · [11,7; 29,4] | 20,8 [14,5; 35,3] · [14,5; 35,3] | 4,9 [1,7; 11,3] · [1,7; 11,3] |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | 13,3 | 0,608 (7) | 0,011 | 53 | 0,056 | 0,008 | 1: 0,00 · 3: 0,02 · 5: 0,23 · 7: 0,61 · 10: 0,32 · 15: 0,06 · 20: 0,03 · 30: 0,03 · 40: 0,03 · 60: 0,02 · 80: 0,02 · 160: 0,01 |
| mGPT · tr_harmony [plural] · ters | 12,7 | 0,967 (7) | 0,005 | 185 | 0,139 | 0,003 | 1: 0,00 · 3: 0,00 · 5: 0,14 · 7: 0,97 · 10: 0,57 · 15: 0,09 · 20: 0,05 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,01 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony [plural] · ters | NVIDIA A100-SXM4-40GB · 32 | 11 | 6 | 13 | – | 129 | 77 | 7 |
| mGPT · tr_harmony [plural] · ters | NVIDIA A100-SXM4-40GB · 32 | 26 | 13 | 28 | – | 113 | 83 | 7 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
