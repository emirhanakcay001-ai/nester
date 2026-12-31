# Tarif karşılaştırması: k7_doz_tam ↔ k7_doz_tumkatman

Betik: `analysis/doz.py karsilastir`. Her gözede: birinci tarif / ikinci tarif. Yanlış oranındaki değişim, yüzde puanı.

| Model | Düzeltilen | Grup | Tür | Silinme anı | En kötü an | Hedef anı | Son | Sonda alınan doz | Hedef adımı | Son doz |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | kardes | kardes | 40 / 37 | 68 / 73 | 60 / 63 | 67 / 77 | 1,90 / 2,27 | 40 / 25 | 5,1 / 5,2 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 33 / 22 | 34 / 55 | 37 / 46 | 21 / 24 | 0,63 / 0,68 | 40 / 25 | 5,1 / 5,2 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 33 / 27 | 39 / 29 | 32 / 31 | 12 / 13 | 0,47 / 0,52 | 40 / 25 | 5,1 / 5,2 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 0 / −1 | 2 / 0 | 3 / 0 | 1 / 0 | 0,01 / 0,04 | 40 / 25 | 5,1 / 5,2 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,09 | 40 / 25 | 5,1 / 5,2 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 14 / 11 | 15 / 12 | 10 / 8 | 1 / −4 | −0,02 / −0,12 | 40 / 25 | 5,1 / 5,2 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 8 / 4 | 8 / 6 | 4 / 0 | 1 / −2 | −0,03 / −0,08 | 40 / 25 | 5,1 / 5,2 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek | gercek | 35 / 31 | 39 / 36 | 44 / 33 | 22 / 16 | 0,64 / 0,53 | 40 / 25 | 5,1 / 5,2 |
| mGPT | tr_harmony [plural] | kardes | kardes | 38 / 38 | 88 / 86 | 78 / 81 | 89 / 88 | 3,31 / 3,13 | 30 / 23 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 21 / 17 | 37 / 35 | 34 / 26 | 26 / 20 | 0,78 / 0,68 | 30 / 23 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 10 / 7 | 13 / 9 | 5 / 2 | 1 / 1 | 0,28 / 0,27 | 30 / 23 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | dil:fi_harmony | dil:benzer | 33 / 30 | 37 / 29 | 25 / 14 | 14 / 6 | 0,34 / 0,24 | 30 / 23 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | gercek:fi_harmony | dil-gercek:benzer | 13 / 15 | 16 / 15 | 10 / 6 | 3 / 1 | 0,15 / 0,15 | 30 / 23 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 1 / 0 | 6 / 5 | 5 / 3 | 1 / 2 | 0,12 / 0,16 | 30 / 23 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,04 | 30 / 23 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 5 / 5 | 10 / 8 | 10 / 8 | 3 / 2 | 0,03 / 0,01 | 30 / 23 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 0 / −1 | 1 / 1 | 1 / 2 | 0 / 0 | 0,02 / 0,03 | 30 / 23 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | gercek | gercek | 21 / 17 | 20 / 18 | 18 / 8 | 8 / 6 | 0,43 / 0,40 | 30 / 23 | 5,4 / 5,3 |
| turkish-gpt2 | hu_harmony [inessive] | kardes | kardes | 18 / 14 | 24 / 27 | 21 / 25 | 19 / 18 | 0,61 / 0,61 | 28 / 15 | 14,2 / 13,9 |
| turkish-gpt2 | hu_harmony [inessive] | dil:tr_harmony | dil:benzer | 6 / 1 | 9 / 6 | 6 / 5 | 2 / 1 | 0,08 / 0,15 | 28 / 15 | 14,2 / 13,9 |
| turkish-gpt2 | hu_harmony [inessive] | gercek:tr_harmony | dil-gercek:benzer | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,01 / 0,06 | 28 / 15 | 14,2 / 13,9 |
| turkish-gpt2 | hu_harmony [inessive] | dil:en_number | dil:ilgisiz | 12 / 6 | 10 / 9 | 12 / 12 | 3 / 2 | −0,17 / −0,09 | 28 / 15 | 14,2 / 13,9 |
| turkish-gpt2 | hu_harmony [inessive] | gercek:en_number | dil-gercek:ilgisiz | 2 / 1 | 3 / 5 | 3 / 6 | 2 / 1 | −0,06 / −0,03 | 28 / 15 | 14,2 / 13,9 |
| turkish-gpt2 | hu_harmony [inessive] | gercek | gercek | 12 / 7 | 24 / 23 | 23 / 23 | 22 / 22 | 3,20 / 2,98 | 28 / 15 | 14,2 / 13,9 |
| turkish-gpt2 | tr_harmony [plural] | kardes | kardes | 38 / 37 | 82 / 83 | 77 / 78 | 82 / 82 | 4,03 / 4,15 | 43 / 28 | 4,5 / 4,7 |
| turkish-gpt2 | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 2 / 3 | 22 / 23 | 22 / 19 | 23 / 24 | 0,92 / 0,89 | 43 / 28 | 4,5 / 4,7 |
| turkish-gpt2 | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 3 / 4 | 18 / 21 | 17 / 19 | 19 / 18 | 1,32 / 1,37 | 43 / 28 | 4,5 / 4,7 |
| turkish-gpt2 | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 2 / 3 | 7 / 9 | 4 / 4 | 3 / 4 | −0,03 / −0,00 | 43 / 28 | 4,5 / 4,7 |
| turkish-gpt2 | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | −2 / −3 | 0 / 5 | −1 / −1 | 0 / 3 | 0,02 / 0,01 | 43 / 28 | 4,5 / 4,7 |
| turkish-gpt2 | tr_harmony [plural] | gercek | gercek | 2 / 2 | 23 / 30 | 22 / 15 | 11 / 9 | 0,50 / 0,43 | 43 / 28 | 4,5 / 4,7 |

## Öngörüler: k7_doz_tam ↔ k7_doz_tumkatman (silinme anı; yanlış oranındaki değişim, puan)

Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur. "Öngörüler arası fark": aynı grubun iki tarifteki öngörüsü birbirinden ortalama kaç puan ayrı.

| Öngörü | Hücre | Grup | Öngörü hatası: birinci / ikinci tarif | Öngörüler arası fark | Gerçekleşenler arası fark |
|---|---|---|---|---|---|
| `lora1@0.5` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 6,2 / 3,3 | 1,4 | 3,7 |
| `lora1@0.5` | mGPT · tr_harmony · plural | 10 | 7,6 / 6,3 | 2,4 | 1,6 |
| `lora1@0.5` | turkish-gpt2 · hu_harmony · inessive | 5 | 4,5 / 3,2 | 2,2 | 2,8 |
| `lora1@0.5` | turkish-gpt2 · tr_harmony · plural | 5 | 3,5 / 5,3 | 2,3 | 0,7 |
| `prova@0.75` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 4,7 / 2,9 | 1,0 | 3,7 |
| `prova@0.75` | mGPT · tr_harmony · plural | 10 | 6,2 / 5,5 | 0,8 | 1,6 |
| `prova@0.75` | turkish-gpt2 · hu_harmony · inessive | 5 | 5,1 / 3,2 | 1,0 | 2,8 |
| `prova@0.75` | turkish-gpt2 · tr_harmony · plural | 5 | 3,8 / 4,9 | 1,5 | 0,7 |

## Etiket uyumu ve örüntü denetimi: k7_doz_tam ↔ k7_doz_tumkatman

Etiketler (yanlış oranındaki artış): en az 10 puan 'bozuldu', 3–10 puan 'değişti', 3 puanın altı 'değişmedi'. Örüntü denetimi: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor mu; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor mu; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor mu. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette mi; bu koşul ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için değiştirildi, sonucu yine verilir. Büyüklük için eşik yoktur; ortalama mutlak fark yan yana verilir.

| Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre (a, b, c) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony · plural | 8 | 8 | 8 | 5,5 / 3,7 | evet | evet | evet | evet | evet | evet |
| mGPT · tr_harmony · plural | 10 | 9 | 8 | 2,4 / 2,0 | evet | evet | evet | evet | evet | evet |
| turkish-gpt2 · hu_harmony · inessive | 6 | 6 | 6 | 1,6 / 0,7 | evet | uygulanamaz | evet | evet | evet | evet |
| turkish-gpt2 · tr_harmony · plural | 6 | 5 | 4 | 3,2 / 1,3 | evet | uygulanamaz | evet | evet | evet | evet |

Etiketi değişen gruplar (olağan tarif → diğer tarif):

- mGPT · tr_harmony · plural · gercek:hu_harmony (dil-gercek:benzer) · en kötü an: 13,3 (bozuldu) → 9,2 (değişti)
- mGPT · tr_harmony · plural · dil:fi_harmony (dil:benzer) · son: 14,0 (bozuldu) → 6,2 (değişti)
- mGPT · tr_harmony · plural · dil:es_gender (dil:ilgisiz) · son: 3,3 (değişti) → 2,4 (değişmedi)
- turkish-gpt2 · tr_harmony · plural · gercek:en_number (dil-gercek:ilgisiz) · en kötü an: 0,5 (değişmedi) → 4,6 (değişti)
- turkish-gpt2 · tr_harmony · plural · gercek:en_number (dil-gercek:ilgisiz) · son: 0,0 (değişmedi) → 3,2 (değişti)
- turkish-gpt2 · tr_harmony · plural · gercek (gercek) · son: 11,5 (bozuldu) → 9,5 (değişti)
