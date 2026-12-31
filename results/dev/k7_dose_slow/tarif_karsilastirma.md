# Tarif karşılaştırması: k7_doz_tam ↔ k7_doz_yavas

Betik: `analysis/doz.py karsilastir`. Her gözede: birinci tarif / ikinci tarif. Yanlış oranındaki değişim, yüzde puanı.

| Model | Düzeltilen | Grup | Tür | Silinme anı | En kötü an | Hedef anı | Son | Sonda alınan doz | Hedef adımı | Son doz |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | kardes | kardes | 40 / 40 | 68 / 58 | 60 / 55 | 67 / 47 | 1,90 / 1,19 | 40 / 80 | 5,1 / 2,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 33 / 29 | 34 / 27 | 37 / 30 | 21 / 12 | 0,63 / 0,43 | 40 / 80 | 5,1 / 2,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 33 / 25 | 39 / 26 | 32 / 19 | 12 / 5 | 0,47 / 0,28 | 40 / 80 | 5,1 / 2,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 0 / −1 | 2 / 2 | 3 / 2 | 1 / 0 | 0,01 / −0,01 | 40 / 80 | 5,1 / 2,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,01 | 40 / 80 | 5,1 / 2,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 14 / 13 | 15 / 14 | 10 / 7 | 1 / 1 | −0,02 / −0,05 | 40 / 80 | 5,1 / 2,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 8 / 7 | 8 / 6 | 4 / 4 | 1 / 1 | −0,03 / −0,02 | 40 / 80 | 5,1 / 2,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek | gercek | 35 / 32 | 39 / 35 | 44 / 35 | 22 / 6 | 0,64 / 0,32 | 40 / 80 | 5,1 / 2,0 |
| mGPT | tr_harmony [plural] | kardes | kardes | 38 / 36 | 88 / 83 | 78 / 72 | 89 / 81 | 3,31 / 2,49 | 30 / 67 | 5,4 / 3,8 |
| mGPT | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 21 / 14 | 37 / 22 | 34 / 24 | 26 / 9 | 0,78 / 0,50 | 30 / 67 | 5,4 / 3,8 |
| mGPT | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 10 / 3 | 13 / 4 | 5 / 3 | 1 / 0 | 0,28 / 0,11 | 30 / 67 | 5,4 / 3,8 |
| mGPT | tr_harmony [plural] | dil:fi_harmony | dil:benzer | 33 / 19 | 37 / 22 | 25 / 14 | 14 / 5 | 0,34 / 0,17 | 30 / 67 | 5,4 / 3,8 |
| mGPT | tr_harmony [plural] | gercek:fi_harmony | dil-gercek:benzer | 13 / 6 | 16 / 7 | 10 / 5 | 3 / 1 | 0,15 / 0,06 | 30 / 67 | 5,4 / 3,8 |
| mGPT | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 1 / 0 | 6 / 1 | 5 / 2 | 1 / 0 | 0,12 / 0,06 | 30 / 67 | 5,4 / 3,8 |
| mGPT | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,00 | 30 / 67 | 5,4 / 3,8 |
| mGPT | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 5 / 4 | 10 / 7 | 10 / 7 | 3 / 2 | 0,03 / 0,02 | 30 / 67 | 5,4 / 3,8 |
| mGPT | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 0 / 0 | 1 / 0 | 1 / 0 | 0 / 0 | 0,02 / 0,01 | 30 / 67 | 5,4 / 3,8 |
| mGPT | tr_harmony [plural] | gercek | gercek | 21 / 12 | 20 / 15 | 18 / 11 | 8 / 1 | 0,43 / 0,19 | 30 / 67 | 5,4 / 3,8 |
| turkish-gpt2 | tr_harmony [plural] | kardes | kardes | 38 / 39 | 82 / 78 | 77 / 78 | 82 / 76 | 4,03 / 3,20 | 43 / 120 | 4,5 / 3,4 |
| turkish-gpt2 | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 2 / 3 | 22 / 19 | 22 / 19 | 23 / 15 | 0,92 / 0,61 | 43 / 120 | 4,5 / 3,4 |
| turkish-gpt2 | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 3 / 3 | 18 / 17 | 17 / 17 | 19 / 13 | 1,32 / 0,88 | 43 / 120 | 4,5 / 3,4 |
| turkish-gpt2 | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 2 / 1 | 7 / 2 | 4 / 3 | 3 / 2 | −0,03 / −0,07 | 43 / 120 | 4,5 / 3,4 |
| turkish-gpt2 | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | −2 / −1 | 0 / 1 | −1 / −3 | 0 / 0 | 0,02 / 0,01 | 43 / 120 | 4,5 / 3,4 |
| turkish-gpt2 | tr_harmony [plural] | gercek | gercek | 2 / 2 | 23 / 12 | 22 / 8 | 11 / 1 | 0,50 / 0,18 | 43 / 120 | 4,5 / 3,4 |

## Öngörüler: k7_doz_tam ↔ k7_doz_yavas (silinme anı; yanlış oranındaki değişim, puan)

Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur. "Öngörüler arası fark": aynı grubun iki tarifteki öngörüsü birbirinden ortalama kaç puan ayrı.

| Öngörü | Hücre | Grup | Öngörü hatası: birinci / ikinci tarif | Öngörüler arası fark | Gerçekleşenler arası fark |
|---|---|---|---|---|---|
| `lora1@0.5` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 6,2 / 4,2 | 0,0 | 2,2 |
| `lora1@0.5` | mGPT · tr_harmony · plural | 10 | 7,6 / 3,4 | 0,0 | 4,7 |
| `lora1@0.5` | turkish-gpt2 · tr_harmony · plural | 5 | 3,5 / 3,5 | 0,0 | 0,9 |
| `prova@0.75` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 4,7 / 3,3 | 0,3 | 2,2 |
| `prova@0.75` | mGPT · tr_harmony · plural | 10 | 6,2 / 2,9 | 0,4 | 4,7 |
| `prova@0.75` | turkish-gpt2 · tr_harmony · plural | 5 | 3,8 / 3,7 | 0,2 | 0,9 |

## Etiket uyumu ve örüntü denetimi: k7_doz_tam ↔ k7_doz_yavas

Etiketler (yanlış oranındaki artış): en az 10 puan 'bozuldu', 3–10 puan 'değişti', 3 puanın altı 'değişmedi'. Örüntü denetimi: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor mu; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor mu; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor mu. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette mi; bu koşul ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için değiştirildi, sonucu yine verilir. Büyüklük için eşik yoktur; ortalama mutlak fark yan yana verilir.

| Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre (a, b, c) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony · plural | 8 | 8 | 6 | 4,6 / 6,7 | evet | evet | evet | evet | evet | evet |
| mGPT · tr_harmony · plural | 10 | 7 | 6 | 6,7 / 4,7 | evet | evet | evet | evet | **hayır** | **hayır** |
| turkish-gpt2 · tr_harmony · plural | 6 | 5 | 4 | 4,1 / 5,5 | evet | uygulanamaz | evet | evet | **hayır** | **hayır** |

Etiketi değişen gruplar (olağan tarif → diğer tarif):

- Qwen3-0.6B-Base · tr_harmony · plural · gercek:hu_harmony (dil-gercek:benzer) · son: 11,5 (bozuldu) → 4,8 (değişti)
- Qwen3-0.6B-Base · tr_harmony · plural · gercek (gercek) · son: 22,2 (bozuldu) → 6,0 (değişti)
- mGPT · tr_harmony · plural · dil:hu_harmony (dil:benzer) · son: 25,9 (bozuldu) → 9,0 (değişti)
- mGPT · tr_harmony · plural · gercek:hu_harmony (dil-gercek:benzer) · en kötü an: 13,3 (bozuldu) → 4,2 (değişti)
- mGPT · tr_harmony · plural · dil:fi_harmony (dil:benzer) · son: 14,0 (bozuldu) → 5,1 (değişti)
- mGPT · tr_harmony · plural · gercek:fi_harmony (dil-gercek:benzer) · en kötü an: 16,4 (bozuldu) → 6,9 (değişti)
- mGPT · tr_harmony · plural · dil:en_number (dil:ilgisiz) · en kötü an: 6,4 (değişti) → 1,2 (değişmedi)
- mGPT · tr_harmony · plural · dil:es_gender (dil:ilgisiz) · son: 3,3 (değişti) → 1,8 (değişmedi)
- mGPT · tr_harmony · plural · gercek (gercek) · son: 8,0 (değişti) → 0,7 (değişmedi)
- turkish-gpt2 · tr_harmony · plural · dil:en_number (dil:ilgisiz) · en kötü an: 7,2 (değişti) → 2,4 (değişmedi)
- turkish-gpt2 · tr_harmony · plural · dil:en_number (dil:ilgisiz) · son: 3,0 (değişti) → 1,7 (değişmedi)
- turkish-gpt2 · tr_harmony · plural · gercek (gercek) · son: 11,5 (bozuldu) → 0,9 (değişmedi)
