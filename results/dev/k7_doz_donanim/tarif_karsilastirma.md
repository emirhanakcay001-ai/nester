# Tarif karşılaştırması: k7_doz_tam ↔ k7_doz_donanim

Betik: `analysis/doz.py karsilastir`. Her gözede: birinci tarif / ikinci tarif. Yanlış oranındaki değişim, yüzde puanı.

| Model | Düzeltilen | Grup | Tür | Silinme anı | En kötü an | Hedef anı | Son | Sonda alınan doz | Hedef adımı | Son doz |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | kardes | kardes | 40 / 40 | 68 / 68 | 60 / 60 | 67 / 67 | 1,90 / 1,90 | 40 / 40 | 5,1 / 5,1 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 33 / 33 | 34 / 34 | 37 / 37 | 21 / 21 | 0,63 / 0,63 | 40 / 40 | 5,1 / 5,1 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 33 / 33 | 39 / 39 | 32 / 32 | 12 / 12 | 0,47 / 0,47 | 40 / 40 | 5,1 / 5,1 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 0 / 0 | 2 / 2 | 3 / 3 | 1 / 1 | 0,01 / 0,01 | 40 / 40 | 5,1 / 5,1 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,02 | 40 / 40 | 5,1 / 5,1 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 14 / 14 | 15 / 15 | 10 / 10 | 1 / 1 | −0,02 / −0,02 | 40 / 40 | 5,1 / 5,1 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 8 / 8 | 8 / 8 | 4 / 4 | 1 / 1 | −0,03 / −0,03 | 40 / 40 | 5,1 / 5,1 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek | gercek | 35 / 35 | 39 / 39 | 44 / 44 | 22 / 22 | 0,64 / 0,64 | 40 / 40 | 5,1 / 5,1 |
| mGPT | tr_harmony [plural] | kardes | kardes | 38 / 38 | 88 / 88 | 78 / 78 | 89 / 89 | 3,31 / 3,31 | 30 / 30 | 5,4 / 5,4 |
| mGPT | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 21 / 21 | 37 / 37 | 34 / 34 | 26 / 26 | 0,78 / 0,78 | 30 / 30 | 5,4 / 5,4 |
| mGPT | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 10 / 10 | 13 / 13 | 5 / 5 | 1 / 1 | 0,28 / 0,28 | 30 / 30 | 5,4 / 5,4 |
| mGPT | tr_harmony [plural] | dil:fi_harmony | dil:benzer | 33 / 33 | 37 / 37 | 25 / 25 | 14 / 14 | 0,34 / 0,34 | 30 / 30 | 5,4 / 5,4 |
| mGPT | tr_harmony [plural] | gercek:fi_harmony | dil-gercek:benzer | 13 / 13 | 16 / 16 | 10 / 10 | 3 / 3 | 0,15 / 0,15 | 30 / 30 | 5,4 / 5,4 |
| mGPT | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 1 / 1 | 6 / 6 | 5 / 5 | 1 / 1 | 0,12 / 0,12 | 30 / 30 | 5,4 / 5,4 |
| mGPT | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,02 | 30 / 30 | 5,4 / 5,4 |
| mGPT | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 5 / 5 | 10 / 10 | 10 / 10 | 3 / 3 | 0,03 / 0,03 | 30 / 30 | 5,4 / 5,4 |
| mGPT | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 0 / 0 | 1 / 1 | 1 / 1 | 0 / 0 | 0,02 / 0,02 | 30 / 30 | 5,4 / 5,4 |
| mGPT | tr_harmony [plural] | gercek | gercek | 21 / 21 | 20 / 20 | 18 / 18 | 8 / 8 | 0,43 / 0,43 | 30 / 30 | 5,4 / 5,4 |

## Öngörüler: k7_doz_tam ↔ k7_doz_donanim (silinme anı; yanlış oranındaki değişim, puan)

Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur. "Öngörüler arası fark": aynı grubun iki tarifteki öngörüsü birbirinden ortalama kaç puan ayrı.

| Öngörü | Hücre | Grup | Öngörü hatası: birinci / ikinci tarif | Öngörüler arası fark | Gerçekleşenler arası fark |
|---|---|---|---|---|---|
| `lora1@0.5` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 6,2 / 6,2 | 0,0 | 0,0 |
| `lora1@0.5` | mGPT · tr_harmony · plural | 10 | 7,6 / 7,5 | 0,0 | 0,0 |
| `prova@0.75` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 4,7 / 4,7 | 0,0 | 0,0 |
| `prova@0.75` | mGPT · tr_harmony · plural | 10 | 6,2 / 6,2 | 0,0 | 0,0 |

## Etiket uyumu ve örüntü denetimi: k7_doz_tam ↔ k7_doz_donanim

Etiketler (yanlış oranındaki artış): en az 10 puan 'bozuldu', 3–10 puan 'değişti', 3 puanın altı 'değişmedi'. Örüntü denetimi: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor mu; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor mu; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor mu. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette mi; bu koşul ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için değiştirildi, sonucu yine verilir. Büyüklük için eşik yoktur; ortalama mutlak fark yan yana verilir.

| Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre (a, b, c) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony · plural | 8 | 8 | 8 | 0,0 / 0,0 | evet | evet | evet | evet | evet | evet |
| mGPT · tr_harmony · plural | 10 | 10 | 10 | 0,0 / 0,0 | evet | evet | evet | evet | evet | evet |
