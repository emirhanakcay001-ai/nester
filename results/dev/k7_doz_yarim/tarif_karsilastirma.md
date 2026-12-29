# Tarif karşılaştırması: k7_doz_tam ↔ k7_doz_yarim

Betik: `analysis/doz.py karsilastir`. Her gözede: birinci tarif / ikinci tarif. Yanlış oranındaki değişim, yüzde puanı.

| Model | Düzeltilen | Grup | Tür | Silinme anı | En kötü an | Hedef anı | Son | Sonda alınan doz | Hedef adımı | Son doz |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | kardes | kardes | 40 / 40 | 68 / 68 | 60 / 62 | 67 / 66 | 1,90 / 1,84 | 40 / 43 | 5,1 / 4,9 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 33 / 33 | 34 / 34 | 37 / 42 | 21 / 21 | 0,63 / 0,62 | 40 / 43 | 5,1 / 4,9 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 33 / 33 | 39 / 39 | 32 / 35 | 12 / 11 | 0,47 / 0,47 | 40 / 43 | 5,1 / 4,9 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 0 / 0 | 2 / 2 | 3 / 4 | 1 / 1 | 0,01 / 0,02 | 40 / 43 | 5,1 / 4,9 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,02 | 40 / 43 | 5,1 / 4,9 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 14 / 14 | 15 / 15 | 10 / 10 | 1 / 1 | −0,02 / −0,02 | 40 / 43 | 5,1 / 4,9 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 8 / 8 | 8 / 9 | 4 / 5 | 1 / 1 | −0,03 / −0,03 | 40 / 43 | 5,1 / 4,9 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek | gercek | 35 / 35 | 39 / 37 | 44 / 47 | 22 / 21 | 0,64 / 0,62 | 40 / 43 | 5,1 / 4,9 |
| mGPT | es_gender [new] | kardes | kardes | 40 / 40 | 85 / 87 | 71 / 71 | 87 / 85 | 3,49 / 3,31 | 43 / 43 | 6,4 / 6,0 |
| mGPT | es_gender [new] | dil:tr_harmony | dil:ilgisiz | 3 / 3 | 5 / 5 | 2 / 2 | 0 / 0 | 0,01 / 0,01 | 43 / 43 | 6,4 / 6,0 |
| mGPT | es_gender [new] | gercek:tr_harmony | dil-gercek:ilgisiz | 1 / 1 | 1 / 1 | 0 / 0 | 0 / 0 | 0,01 / 0,00 | 43 / 43 | 6,4 / 6,0 |
| mGPT | es_gender [new] | dil:hu_harmony | dil:ilgisiz | 0 / 0 | 1 / 0 | 2 / 2 | 1 / 1 | 0,12 / 0,10 | 43 / 43 | 6,4 / 6,0 |
| mGPT | es_gender [new] | gercek:hu_harmony | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,03 / 0,02 | 43 / 43 | 6,4 / 6,0 |
| mGPT | es_gender [new] | dil:fi_harmony | dil:ilgisiz | 9 / 8 | 8 / 8 | 3 / 2 | 2 / 0 | 0,03 / 0,01 | 43 / 43 | 6,4 / 6,0 |
| mGPT | es_gender [new] | gercek:fi_harmony | dil-gercek:ilgisiz | 2 / 2 | 2 / 2 | 1 / 1 | 0 / 0 | −0,03 / −0,03 | 43 / 43 | 6,4 / 6,0 |
| mGPT | es_gender [new] | dil:en_number | dil:ilgisiz | 17 / 17 | 16 / 16 | 6 / 6 | 1 / 1 | 0,14 / 0,11 | 43 / 43 | 6,4 / 6,0 |
| mGPT | es_gender [new] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,06 / 0,05 | 43 / 43 | 6,4 / 6,0 |
| mGPT | es_gender [new] | gercek | gercek | 33 / 33 | 42 / 44 | 37 / 37 | 33 / 30 | 0,71 / 0,63 | 43 / 43 | 6,4 / 6,0 |
| mGPT | tr_harmony [plural] | kardes | kardes | 38 / 38 | 88 / 89 | 78 / 77 | 89 / 89 | 3,31 / 3,40 | 30 / 30 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 21 / 21 | 37 / 37 | 34 / 34 | 26 / 27 | 0,78 / 0,81 | 30 / 30 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 10 / 10 | 13 / 13 | 5 / 6 | 1 / 1 | 0,28 / 0,28 | 30 / 30 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | dil:fi_harmony | dil:benzer | 33 / 33 | 37 / 36 | 25 / 25 | 14 / 14 | 0,34 / 0,35 | 30 / 30 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | gercek:fi_harmony | dil-gercek:benzer | 13 / 13 | 16 / 16 | 10 / 10 | 3 / 3 | 0,15 / 0,14 | 30 / 30 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 1 / 0 | 6 / 6 | 5 / 5 | 1 / 1 | 0,12 / 0,12 | 30 / 30 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,02 | 30 / 30 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 5 / 5 | 10 / 10 | 10 / 10 | 3 / 3 | 0,03 / 0,02 | 30 / 30 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 0 / 0 | 1 / 0 | 1 / 1 | 0 / 0 | 0,02 / 0,01 | 30 / 30 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | gercek | gercek | 21 / 21 | 20 / 20 | 18 / 18 | 8 / 9 | 0,43 / 0,44 | 30 / 30 | 5,4 / 5,5 |

## Öngörüler: k7_doz_tam ↔ k7_doz_yarim (silinme anı; yanlış oranındaki değişim, puan)

Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur. "Öngörüler arası fark": aynı grubun iki tarifteki öngörüsü birbirinden ortalama kaç puan ayrı.

| Öngörü | Hücre | Grup | Öngörü hatası: birinci / ikinci tarif | Öngörüler arası fark | Gerçekleşenler arası fark |
|---|---|---|---|---|---|
| `lora1@0.5` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 6,2 / 6,1 | 0,1 | 0,1 |
| `lora1@0.5` | mGPT · es_gender · new | 10 | 5,8 / 5,8 | 0,0 | 0,0 |
| `lora1@0.5` | mGPT · tr_harmony · plural | 10 | 7,6 / 7,5 | 0,1 | 0,0 |
| `prova@0.75` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 4,7 / 4,7 | 0,0 | 0,1 |
| `prova@0.75` | mGPT · es_gender · new | 10 | 5,7 / 5,7 | 0,0 | 0,0 |
| `prova@0.75` | mGPT · tr_harmony · plural | 10 | 6,2 / 6,2 | 0,0 | 0,0 |

## Etiket uyumu ve örüntü denetimi: k7_doz_tam ↔ k7_doz_yarim

Etiketler (yanlış oranındaki artış): en az 10 puan 'bozuldu', 3–10 puan 'değişti', 3 puanın altı 'değişmedi'. Örüntü denetimi: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor mu; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor mu; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor mu. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette mi; bu koşul ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için değiştirildi, sonucu yine verilir. Büyüklük için eşik yoktur; ortalama mutlak fark yan yana verilir.

| Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre (a, b, c) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony · plural | 8 | 8 | 8 | 0,4 / 0,3 | evet | evet | evet | evet | evet | evet |
| mGPT · es_gender · new | 10 | 10 | 10 | 0,5 / 0,7 | evet | uygulanamaz | evet | evet | evet | evet |
| mGPT · tr_harmony · plural | 10 | 10 | 10 | 0,2 / 0,3 | evet | evet | evet | evet | evet | evet |
