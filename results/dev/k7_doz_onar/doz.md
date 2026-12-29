# Doz–yanıt özeti

Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)

| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|
| onar | lora1 | 0,25 | 12 | 2 | 2 | 0,4 | 0,7 | 0,9 | 0,7 | 0,95 / 0,35 |
| onar | lora1 | 0,50 | 6 | 1 | 1 | 0,3 | 0,6 | 0,6 | 0,4 | 0,75 / – |
| onar | lora1 | 0,75 | 6 | 1 | 1 | 0,4 | 0,7 | 0,7 | 0,4 | 0,47 / – |
| onar | lora3 | 0,25 | 12 | 2 | 2 | 0,2 | 0,7 | 0,9 | 0,7 | 0,94 / 0,35 |
| onar | lora3 | 0,50 | 6 | 1 | 1 | 0,0 | 0,6 | 0,6 | 0,4 | 1,00 / – |
| onar | lora3 | 0,75 | 6 | 1 | 1 | 0,0 | 0,7 | 0,7 | 0,4 | 0,65 / – |
| onar | ray | 0,25 | 12 | 2 | 1 | 0,4 | 1,3 | 1,3 | 0,4 | 0,54 / – |
| onar | ray | 0,50 | 12 | 2 | 1 | 0,7 | 2,1 | 2,1 | 0,7 | 0,57 / – |
| onar | ray | 0,75 | 6 | 1 | 1 | 0,5 | 0,7 | 0,7 | 0,4 | 0,64 / – |
| onar | ray | 1,00 | 6 | 1 | 1 | 0,3 | 0,9 | 0,9 | 0,6 | 0,64 / – |
| onar | ray | 1,50 | 6 | 1 | 1 | 1,1 | 2,1 | 2,1 | 0,6 | 0,93 / – |

## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son

En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.

| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |
|---|---|---|---|---|---|

## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)

| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| onar | lora1@0.25 | pay | hepsi | 12 | 2 | 2 | 0,07 | 0,17 | 0,09 | 0,23 | 0,02 | −0,05 | 0,97 / 0,37 | 0,83 / 0,43 |
| onar | lora1@0.25 | pay | başka dil | 8 | 2 | 2 | 0,03 | 0,10 | 0,05 | 0,06 | 0,01 | 0,00 | 0,93 / −0,90 | 0,51 / −2,92 |
| onar | lora1@0.25 | yanlış (puan) | hepsi | 12 | 2 | 2 | 1,7 | 2,9 | 2,2 | 2,3 | 0,5 | −1,6 | 0,59 / 0,57 | 0,40 / −0,24 |
| onar | lora1@0.25 | yanlış (puan) | başka dil | 8 | 2 | 2 | 1,5 | 1,4 | 1,5 | 0,7 | 0,2 | −1,4 | −0,45 / −0,25 | −3,66 / −1,39 |
| onar | lora1@0.5 | pay | hepsi | 6 | 1 | 1 | 0,07 | 0,17 | 0,12 | 0,17 | 0,02 | −0,06 | 1,00 / – | 0,77 / −0,80 |
| onar | lora1@0.5 | pay | başka dil | 4 | 1 | 1 | 0,03 | 0,05 | 0,04 | 0,05 | 0,01 | −0,03 | 1,00 / – | 0,36 / −0,64 |
| onar | lora1@0.5 | yanlış (puan) | hepsi | 6 | 1 | 1 | 1,3 | 0,9 | 0,3 | 0,9 | 0,6 | −1,2 | 0,65 / – | −1,95 / −0,43 |
| onar | lora1@0.5 | yanlış (puan) | başka dil | 4 | 1 | 1 | 0,2 | 0,0 | 0,1 | 0,0 | 0,2 | 0,0 | −0,33 / – | −13,38 / −0,49 |
| onar | lora1@0.75 | pay | hepsi | 6 | 1 | 1 | 0,06 | 0,17 | 0,12 | 0,17 | 0,02 | −0,06 | 1,00 / – | 0,79 / −0,80 |
| onar | lora1@0.75 | pay | başka dil | 4 | 1 | 1 | 0,03 | 0,05 | 0,04 | 0,05 | 0,01 | −0,03 | 1,00 / – | 0,36 / −0,64 |
| onar | lora1@0.75 | yanlış (puan) | hepsi | 6 | 1 | 1 | 1,4 | 0,9 | 0,3 | 0,9 | 0,6 | −1,3 | 0,65 / – | −2,52 / −0,43 |
| onar | lora1@0.75 | yanlış (puan) | başka dil | 4 | 1 | 1 | 0,2 | 0,0 | 0,1 | 0,0 | 0,2 | 0,1 | −0,33 / – | −16,13 / −0,49 |
| onar | lora1@lin | pay | hepsi | 12 | 2 | 2 | 0,10 | 0,17 | 0,09 | 0,23 | 0,02 | −0,05 | 0,94 / 0,37 | 0,64 / 0,43 |
| onar | lora1@lin | pay | başka dil | 8 | 2 | 2 | 0,05 | 0,10 | 0,04 | 0,06 | 0,01 | 0,02 | 0,93 / −0,90 | −1,04 / −2,92 |
| onar | lora1@lin | yanlış (puan) | hepsi | 12 | 2 | 2 | 2,3 | 2,9 | 2,6 | 2,3 | 0,5 | −1,2 | 0,47 / 0,57 | 0,03 / −0,24 |
| onar | lora1@lin | yanlış (puan) | başka dil | 8 | 2 | 2 | 1,7 | 1,4 | 1,5 | 0,7 | 0,2 | −1,5 | −0,45 / −0,25 | −4,61 / −1,39 |
| onar | lora1@quad | pay | hepsi | 12 | 2 | 2 | 0,10 | 0,17 | 0,09 | 0,23 | 0,02 | −0,05 | 0,94 / 0,37 | 0,65 / 0,43 |
| onar | lora1@quad | pay | başka dil | 8 | 2 | 2 | 0,05 | 0,10 | 0,04 | 0,06 | 0,01 | 0,02 | 0,93 / −0,90 | −1,26 / −2,92 |
| onar | lora1@quad | yanlış (puan) | hepsi | 12 | 2 | 2 | 2,3 | 2,9 | 2,6 | 2,3 | 0,5 | −1,2 | 0,47 / 0,57 | 0,03 / −0,24 |
| onar | lora1@quad | yanlış (puan) | başka dil | 8 | 2 | 2 | 1,7 | 1,4 | 1,5 | 0,7 | 0,2 | −1,5 | −0,45 / −0,25 | −4,64 / −1,39 |
| onar | lora3@0.25 | pay | hepsi | 12 | 2 | 2 | 0,09 | 0,17 | 0,09 | 0,23 | 0,02 | 0,03 | 0,97 / 0,37 | 0,78 / 0,43 |
| onar | lora3@0.25 | pay | başka dil | 8 | 2 | 2 | 0,06 | 0,10 | 0,05 | 0,06 | 0,01 | 0,05 | 0,93 / −0,90 | −1,77 / −2,92 |
| onar | lora3@0.25 | yanlış (puan) | hepsi | 12 | 2 | 2 | 2,6 | 2,9 | 2,5 | 2,3 | 0,5 | −2,6 | 0,58 / 0,57 | −0,35 / −0,24 |
| onar | lora3@0.25 | yanlış (puan) | başka dil | 8 | 2 | 2 | 2,0 | 1,4 | 1,7 | 0,7 | 0,2 | −1,9 | −0,45 / −0,25 | −6,96 / −1,39 |
| onar | lora3@0.5 | pay | hepsi | 6 | 1 | 1 | 0,02 | 0,17 | 0,09 | 0,17 | 0,02 | −0,00 | 1,00 / – | 0,99 / −0,80 |
| onar | lora3@0.5 | pay | başka dil | 4 | 1 | 1 | 0,01 | 0,05 | 0,03 | 0,05 | 0,01 | −0,01 | 1,00 / – | 0,90 / −0,64 |
| onar | lora3@0.5 | yanlış (puan) | hepsi | 6 | 1 | 1 | 2,3 | 0,9 | 0,8 | 0,9 | 0,6 | −2,2 | 0,65 / – | −8,92 / −0,43 |
| onar | lora3@0.5 | yanlış (puan) | başka dil | 4 | 1 | 1 | 0,2 | 0,0 | 0,1 | 0,0 | 0,2 | −0,1 | −0,33 / – | −20,98 / −0,49 |
| onar | lora3@0.75 | pay | hepsi | 6 | 1 | 1 | 0,01 | 0,17 | 0,09 | 0,17 | 0,02 | −0,01 | 1,00 / – | 0,99 / −0,80 |
| onar | lora3@0.75 | pay | başka dil | 4 | 1 | 1 | 0,01 | 0,05 | 0,03 | 0,05 | 0,01 | −0,01 | 1,00 / – | 0,95 / −0,64 |
| onar | lora3@0.75 | yanlış (puan) | hepsi | 6 | 1 | 1 | 2,3 | 0,9 | 0,8 | 0,9 | 0,6 | −2,2 | 0,65 / – | −8,65 / −0,43 |
| onar | lora3@0.75 | yanlış (puan) | başka dil | 4 | 1 | 1 | 0,3 | 0,0 | 0,2 | 0,0 | 0,2 | −0,1 | −0,33 / – | −34,23 / −0,49 |
| onar | lora3@lin | pay | hepsi | 12 | 2 | 2 | 0,08 | 0,17 | 0,08 | 0,23 | 0,02 | 0,03 | 0,97 / 0,37 | 0,79 / 0,43 |
| onar | lora3@lin | pay | başka dil | 8 | 2 | 2 | 0,06 | 0,10 | 0,04 | 0,06 | 0,01 | 0,05 | 0,93 / −0,90 | −1,73 / −2,92 |
| onar | lora3@lin | yanlış (puan) | hepsi | 12 | 2 | 2 | 2,6 | 2,9 | 2,5 | 2,3 | 0,5 | −2,5 | 0,55 / 0,57 | −0,28 / −0,24 |
| onar | lora3@lin | yanlış (puan) | başka dil | 8 | 2 | 2 | 2,0 | 1,4 | 1,7 | 0,7 | 0,2 | −1,9 | −0,58 / −0,25 | −7,02 / −1,39 |
| onar | lora3@quad | pay | hepsi | 12 | 2 | 2 | 0,08 | 0,17 | 0,08 | 0,23 | 0,02 | 0,03 | 0,97 / 0,37 | 0,79 / 0,43 |
| onar | lora3@quad | pay | başka dil | 8 | 2 | 2 | 0,05 | 0,10 | 0,04 | 0,06 | 0,01 | 0,05 | 0,93 / −0,90 | −1,72 / −2,92 |
| onar | lora3@quad | yanlış (puan) | hepsi | 12 | 2 | 2 | 2,6 | 2,9 | 2,5 | 2,3 | 0,5 | −2,5 | 0,55 / 0,57 | −0,29 / −0,24 |
| onar | lora3@quad | yanlış (puan) | başka dil | 8 | 2 | 2 | 2,0 | 1,4 | 1,7 | 0,7 | 0,2 | −1,9 | −0,58 / −0,25 | −7,03 / −1,39 |
| onar | ray@0.25 | pay | hepsi | 12 | 2 | 1 | 0,05 | 0,24 | 0,14 | 0,24 | 0,02 | −0,01 | 0,97 / – | 0,97 / −0,13 |
| onar | ray@0.25 | pay | başka dil | 8 | 2 | 1 | 0,04 | 0,10 | 0,07 | 0,10 | 0,02 | 0,02 | 0,98 / – | 0,81 / −0,32 |
| onar | ray@0.25 | yanlış (puan) | hepsi | 12 | 2 | 1 | 1,4 | 2,6 | 1,5 | 2,6 | 1,0 | −0,5 | 0,92 / – | 0,82 / −0,06 |
| onar | ray@0.25 | yanlış (puan) | başka dil | 8 | 2 | 1 | 0,5 | 0,9 | 0,5 | 0,9 | 0,9 | 0,2 | 0,83 / – | 0,71 / −0,55 |
| onar | ray@0.5 | pay | hepsi | 12 | 2 | 1 | 0,04 | 0,24 | 0,13 | 0,24 | 0,02 | −0,02 | 0,97 / – | 0,98 / −0,13 |
| onar | ray@0.5 | pay | başka dil | 8 | 2 | 1 | 0,02 | 0,10 | 0,06 | 0,10 | 0,02 | 0,00 | 0,98 / – | 0,94 / −0,32 |
| onar | ray@0.5 | yanlış (puan) | hepsi | 12 | 2 | 1 | 1,4 | 2,6 | 1,4 | 2,6 | 1,0 | −0,4 | 0,92 / – | 0,82 / −0,06 |
| onar | ray@0.5 | yanlış (puan) | başka dil | 8 | 2 | 1 | 0,5 | 0,9 | 0,5 | 0,9 | 0,9 | 0,3 | 0,83 / – | 0,60 / −0,55 |
| onar | ray@0.75 | pay | hepsi | 6 | 1 | 1 | 0,04 | 0,17 | 0,10 | 0,17 | 0,02 | −0,04 | 1,00 / – | 0,91 / −0,80 |
| onar | ray@0.75 | pay | başka dil | 4 | 1 | 1 | 0,02 | 0,05 | 0,03 | 0,05 | 0,01 | −0,02 | 1,00 / – | 0,81 / −0,64 |
| onar | ray@0.75 | yanlış (puan) | hepsi | 6 | 1 | 1 | 1,9 | 0,9 | 0,6 | 0,9 | 0,6 | −1,7 | 0,66 / – | −5,70 / −0,43 |
| onar | ray@0.75 | yanlış (puan) | başka dil | 4 | 1 | 1 | 0,3 | 0,0 | 0,2 | 0,0 | 0,2 | 0,1 | −0,20 / – | −39,40 / −0,49 |
| onar | ray@lin | pay | hepsi | 12 | 2 | 1 | 0,04 | 0,24 | 0,13 | 0,24 | 0,02 | −0,04 | 0,98 / – | 0,98 / −0,13 |
| onar | ray@lin | pay | başka dil | 8 | 2 | 1 | 0,03 | 0,10 | 0,05 | 0,10 | 0,02 | −0,03 | 1,00 / – | 0,93 / −0,32 |
| onar | ray@lin | yanlış (puan) | hepsi | 12 | 2 | 1 | 1,8 | 2,6 | 1,4 | 2,6 | 1,0 | 0,0 | 0,92 / – | 0,77 / −0,06 |
| onar | ray@lin | yanlış (puan) | başka dil | 8 | 2 | 1 | 1,1 | 0,9 | 0,5 | 0,9 | 0,9 | 0,9 | 0,83 / – | −1,16 / −0,55 |
| onar | ray@quad | pay | hepsi | 12 | 2 | 1 | 0,04 | 0,24 | 0,13 | 0,24 | 0,02 | −0,04 | 0,98 / – | 0,98 / −0,13 |
| onar | ray@quad | pay | başka dil | 8 | 2 | 1 | 0,02 | 0,10 | 0,05 | 0,10 | 0,02 | −0,02 | 1,00 / – | 0,93 / −0,32 |
| onar | ray@quad | yanlış (puan) | hepsi | 12 | 2 | 1 | 1,8 | 2,6 | 1,5 | 2,6 | 1,0 | −0,0 | 0,92 / – | 0,75 / −0,06 |
| onar | ray@quad | yanlış (puan) | başka dil | 8 | 2 | 1 | 1,1 | 0,9 | 0,5 | 0,9 | 0,9 | 0,9 | 0,83 / – | −1,16 / −0,55 |
| onar | adim1@- | pay | hepsi | 24 | 4 | 2 | 0,12 | 0,20 | 0,12 | 0,25 | 0,02 | −0,08 | 0,77 / 0,36 | 0,72 / 0,38 |
| onar | adim1@- | pay | başka dil | 16 | 4 | 2 | 0,07 | 0,19 | 0,11 | 0,11 | 0,02 | −0,01 | 0,73 / −0,79 | 0,37 / −1,88 |
| onar | adim1@- | yanlış (puan) | hepsi | 24 | 4 | 2 | 2,3 | 2,6 | 2,0 | 2,9 | 0,7 | 0,6 | 0,36 / 0,48 | 0,50 / 0,40 |
| onar | adim1@- | yanlış (puan) | başka dil | 16 | 4 | 2 | 1,8 | 1,6 | 1,4 | 1,3 | 0,6 | 0,3 | 0,06 / −0,31 | −1,35 / −0,36 |
| onar | adim2@- | pay | hepsi | 24 | 4 | 2 | 0,10 | 0,20 | 0,11 | 0,25 | 0,02 | −0,05 | 0,82 / 0,36 | 0,80 / 0,38 |
| onar | adim2@- | pay | başka dil | 16 | 4 | 2 | 0,06 | 0,19 | 0,10 | 0,11 | 0,02 | −0,01 | 0,75 / −0,79 | 0,49 / −1,88 |
| onar | adim2@- | yanlış (puan) | hepsi | 24 | 4 | 2 | 2,4 | 2,6 | 1,9 | 2,9 | 0,7 | −0,0 | 0,61 / 0,48 | 0,51 / 0,40 |
| onar | adim2@- | yanlış (puan) | başka dil | 16 | 4 | 2 | 1,9 | 1,6 | 1,3 | 1,3 | 0,6 | 0,2 | 0,24 / −0,31 | −1,51 / −0,36 |
| onar | adim3@- | pay | hepsi | 24 | 4 | 2 | 0,10 | 0,20 | 0,11 | 0,25 | 0,02 | −0,04 | 0,83 / 0,36 | 0,79 / 0,38 |
| onar | adim3@- | pay | başka dil | 16 | 4 | 2 | 0,08 | 0,19 | 0,10 | 0,11 | 0,02 | −0,01 | 0,77 / −0,79 | 0,34 / −1,88 |
| onar | adim3@- | yanlış (puan) | hepsi | 24 | 4 | 2 | 2,8 | 2,6 | 2,1 | 2,9 | 0,7 | 0,0 | 0,55 / 0,48 | 0,34 / 0,40 |
| onar | adim3@- | yanlış (puan) | başka dil | 16 | 4 | 2 | 2,3 | 1,6 | 1,5 | 1,3 | 0,6 | 0,4 | 0,22 / −0,31 | −2,59 / −0,36 |
| onar | adim5@- | pay | hepsi | 24 | 4 | 2 | 0,13 | 0,20 | 0,09 | 0,25 | 0,02 | −0,04 | 0,83 / 0,36 | 0,65 / 0,38 |
| onar | adim5@- | pay | başka dil | 16 | 4 | 2 | 0,11 | 0,19 | 0,08 | 0,11 | 0,02 | −0,02 | 0,79 / −0,79 | −0,16 / −1,88 |
| onar | adim5@- | yanlış (puan) | hepsi | 24 | 4 | 2 | 3,5 | 2,6 | 2,3 | 2,9 | 0,7 | 0,4 | 0,50 / 0,48 | −0,00 / 0,40 |
| onar | adim5@- | yanlış (puan) | başka dil | 16 | 4 | 2 | 3,1 | 1,6 | 1,8 | 1,3 | 0,6 | 0,9 | 0,13 / −0,31 | −5,20 / −0,36 |
| onar | adim8@- | pay | hepsi | 24 | 4 | 2 | 0,10 | 0,20 | 0,10 | 0,25 | 0,02 | −0,02 | 0,88 / 0,36 | 0,78 / 0,38 |
| onar | adim8@- | pay | başka dil | 16 | 4 | 2 | 0,08 | 0,19 | 0,09 | 0,11 | 0,02 | −0,00 | 0,81 / −0,79 | 0,23 / −1,88 |
| onar | adim8@- | yanlış (puan) | hepsi | 24 | 4 | 2 | 2,4 | 2,6 | 1,9 | 2,9 | 0,7 | −0,5 | 0,63 / 0,48 | 0,47 / 0,40 |
| onar | adim8@- | yanlış (puan) | başka dil | 16 | 4 | 2 | 2,1 | 1,6 | 1,4 | 1,3 | 0,6 | −0,0 | 0,21 / −0,31 | −2,20 / −0,36 |
| onar | prova@0.1 | pay | hepsi | 24 | 4 | 2 | 0,11 | 0,20 | 0,09 | 0,25 | 0,02 | −0,03 | 0,85 / 0,36 | 0,74 / 0,38 |
| onar | prova@0.1 | pay | başka dil | 16 | 4 | 2 | 0,09 | 0,19 | 0,09 | 0,11 | 0,02 | −0,01 | 0,77 / −0,79 | 0,20 / −1,88 |
| onar | prova@0.1 | yanlış (puan) | hepsi | 24 | 4 | 2 | 2,6 | 2,6 | 1,9 | 2,9 | 0,7 | −0,3 | 0,62 / 0,48 | 0,41 / 0,40 |
| onar | prova@0.1 | yanlış (puan) | başka dil | 16 | 4 | 2 | 2,2 | 1,6 | 1,4 | 1,3 | 0,6 | 0,2 | 0,24 / −0,31 | −2,58 / −0,36 |
| onar | prova@0.25 | pay | hepsi | 24 | 4 | 2 | 0,10 | 0,20 | 0,07 | 0,25 | 0,02 | 0,00 | 0,95 / 0,36 | 0,82 / 0,38 |
| onar | prova@0.25 | pay | başka dil | 16 | 4 | 2 | 0,08 | 0,19 | 0,06 | 0,11 | 0,02 | 0,00 | 0,96 / −0,79 | 0,33 / −1,88 |
| onar | prova@0.25 | yanlış (puan) | hepsi | 24 | 4 | 2 | 2,9 | 2,6 | 1,8 | 2,9 | 0,7 | −0,9 | 0,76 / 0,48 | 0,23 / 0,40 |
| onar | prova@0.25 | yanlış (puan) | başka dil | 16 | 4 | 2 | 2,7 | 1,6 | 1,2 | 1,3 | 0,6 | −0,2 | 0,47 / −0,31 | −4,03 / −0,36 |
| onar | prova@0.5 | pay | hepsi | 18 | 3 | 2 | 0,07 | 0,22 | 0,09 | 0,26 | 0,02 | 0,01 | 0,99 / 0,41 | 0,92 / 0,42 |
| onar | prova@0.5 | pay | başka dil | 12 | 3 | 2 | 0,06 | 0,15 | 0,05 | 0,09 | 0,02 | −0,00 | 0,99 / −0,71 | 0,45 / −1,63 |
| onar | prova@0.5 | yanlış (puan) | hepsi | 18 | 3 | 2 | 3,0 | 2,5 | 2,5 | 3,0 | 0,8 | −1,0 | 0,72 / 0,77 | 0,38 / 0,50 |
| onar | prova@0.5 | yanlış (puan) | başka dil | 12 | 3 | 2 | 2,5 | 1,0 | 1,6 | 1,1 | 0,7 | −0,1 | 0,26 / 0,34 | −7,08 / −0,02 |
| onar | prova@0.75 | pay | hepsi | 12 | 2 | 1 | 0,02 | 0,24 | 0,12 | 0,24 | 0,02 | −0,02 | 0,98 / – | 1,00 / −0,13 |
| onar | prova@0.75 | pay | başka dil | 8 | 2 | 1 | 0,02 | 0,10 | 0,05 | 0,10 | 0,02 | −0,02 | 0,95 / – | 0,94 / −0,32 |
| onar | prova@0.75 | yanlış (puan) | hepsi | 12 | 2 | 1 | 2,1 | 2,6 | 1,5 | 2,6 | 1,0 | −0,2 | 0,92 / – | 0,66 / −0,06 |
| onar | prova@0.75 | yanlış (puan) | başka dil | 8 | 2 | 1 | 1,2 | 0,9 | 0,3 | 0,9 | 0,9 | 1,0 | 0,86 / – | −1,64 / −0,55 |
| onar | prova@0.9 | pay | hepsi | 12 | 2 | 1 | 0,01 | 0,24 | 0,12 | 0,24 | 0,02 | −0,01 | 0,98 / – | 1,00 / −0,13 |
| onar | prova@0.9 | pay | başka dil | 8 | 2 | 1 | 0,01 | 0,10 | 0,05 | 0,10 | 0,02 | −0,01 | 0,95 / – | 0,99 / −0,32 |
| onar | prova@0.9 | yanlış (puan) | hepsi | 12 | 2 | 1 | 1,9 | 2,6 | 1,5 | 2,6 | 1,0 | −0,4 | 0,92 / – | 0,72 / −0,06 |
| onar | prova@0.9 | yanlış (puan) | başka dil | 8 | 2 | 1 | 0,9 | 0,9 | 0,3 | 0,9 | 0,9 | 0,7 | 0,86 / – | −0,35 / −0,55 |

## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)

| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |
|---|---|---|---|---|---|---|---|---|

## 12. Onarım yönü (doğrusu öğretildi): yanlış oranındaki değişim, puan (eksi = düzeldi): ayrım iki katına çıktığında → en kötü an → hedef anı → son

| Model | Düzeltilen | Hedef adımı | Sondaki doz | Grup (önce %): doz 1 → en kötü → hedef → son |
|---|---|---|---|---|
| SmolLM2-360M | hu_harmony [inessive] | 13 | 4,46 | kardes (%17) −10 → 0 → −7 → −15; dil:tr_harmony (%11) 4 → 2 → 4 → −1; gercek:tr_harmony (%14) 1 → 2 → 0 → −1; dil:en_number (%1) 0 → 0 → 0 → 0; gercek:en_number (%0) 0 → 0 → 0 → 0; gercek (%12) −7 → −2 → −6 → −10 |
| SmolLM2-360M | tr_harmony [plural] | 40 | 2,04 | kardes (%12) −6 → 4 → 1 → −10; dil:hu_harmony (%16) −4 → 0 → −5 → −3; gercek:hu_harmony (%12) −2 → −1 → −2 → −2; dil:en_number (%1) −1 → 0 → −1 → −1; gercek:en_number (%0) 0 → 0 → 0 → 0; gercek (%14) −3 → 0 → −2 → −5 |
| turkish-gpt2-medium | hu_harmony [inessive] | 14 | 7,68 | kardes (%20) −2 → 0 → −7 → −13; dil:tr_harmony (%20) 0 → 1 → −1 → −7; gercek:tr_harmony (%0) 0 → 0 → 0 → 0; dil:en_number (%5) 0 → 2 → 1 → 0; gercek:en_number (%0) 0 → 1 → 0 → 0; gercek (%20) −3 → 0 → −7 → −9 |
| turkish-gpt2-medium | tr_harmony [plural] | 8 | 2,35 | kardes (%21) −19 → 0 → −18 → −21; dil:hu_harmony (%17) 4 → 5 → 4 → 1; gercek:hu_harmony (%20) 2 → 2 → 2 → 0; dil:en_number (%5) 0 → 0 → 0 → −1; gercek:en_number (%0) 1 → 1 → 1 → 1; gercek (%0) 0 → 0 → 0 → 0 |

Grup türüne göre (4 onarım hücresi, 2 model ailesi; yanlış oranındaki değişim, puan; eksi = düzeldi). En kötü an tohum-dışı kestirimdir; artı değer, grubun yolda bir ara başlangıçtan kötü olduğunu gösterir.

| Tür | Aile | Grup | Hücre | Önce % | Doz 1 | En kötü an | Hedef anı | Son | Sonda ≥3 puan düzelen | Yolda ≥3 puan kötüleşen | Sonda ≥3 puan kötü kalan | Başta hatası olan grup | Giderilen hata oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | 2 | 4 | 4 | 12 | 0 | 1 | 0 | −1 | 0 | 0 | 0 | 3 | 0,09 |
| dil-gercek:ilgisiz | 2 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| dil:benzer | 2 | 4 | 4 | 16 | 1 | 2 | 0 | −2 | 2 | 1 | 0 | 4 | 0,14 |
| dil:ilgisiz | 2 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0,09 |
| gercek | 2 | 4 | 4 | 12 | −3 | 0 | −4 | −6 | 3 | 0 | 0 | 3 | 0,52 |
| kardes | 2 | 4 | 4 | 18 | −9 | 1 | −8 | −14 | 4 | 1 | 0 | 4 | 0,81 |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| SmolLM2-360M · hu_harmony [inessive] · onar | 21,7 | 0,269 (10) | 0,002 | 148 | 0,005 | 0,001 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,05 · 10: 0,27 · 15: 0,08 · 20: 0,03 · 30: 0,01 · 40: 0,01 · 60: 0,00 · 80: 0,00 · 160: 0,00 |
| SmolLM2-360M · tr_harmony [plural] · onar | 43,3 | 0,110 (10) | 0,002 | 49 | 0,004 | 0,001 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,05 · 10: 0,11 · 15: 0,08 · 20: 0,02 · 30: 0,01 · 40: 0,00 · 60: 0,00 · 80: 0,00 · 160: 0,00 |
| turkish-gpt2-medium · hu_harmony [inessive] · onar | 4,3 | 0,977 (5) | 0,005 | 201 | 0,074 | 0,003 | 1: 0,00 · 3: 0,07 · 5: 0,98 · 7: 0,90 · 10: 0,19 · 15: 0,04 · 20: 0,04 · 30: 0,02 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2-medium · tr_harmony [plural] · onar | 10,0 | 0,141 (10) | 0,002 | 82 | 0,155 | 0,008 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,05 · 10: 0,14 · 15: 0,09 · 20: 0,03 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,00 · 160: 0,00 |

## 11. Süre (saniye; yalnız planlama için, kanıt değildir)

| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |
|---|---|---|---|---|---|---|---|---|
| SmolLM2-360M · hu_harmony [inessive] · onar | arm · 32 | 5 | 22 | 34 | – | 211 | 132 | 12 |
| SmolLM2-360M · tr_harmony [plural] · onar | arm · 32 | 4 | 8 | 14 | – | 195 | 124 | 11 |
| turkish-gpt2-medium · hu_harmony [inessive] · onar | arm · 32 | 56 | 29 | 56 | – | 203 | 126 | 14 |
| turkish-gpt2-medium · tr_harmony [plural] · onar | arm · 32 | 16 | 5 | 10 | – | 134 | 95 | 7 |

Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur.
