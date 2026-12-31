# Tarif karşılaştırması: k7_doz_tam ↔ k7_doz_veri2

Betik: `analysis/doz.py karsilastir`. Her gözede: birinci tarif / ikinci tarif. Yanlış oranındaki değişim, yüzde puanı.

| Model | Düzeltilen | Grup | Tür | Silinme anı | En kötü an | Hedef anı | Son | Sonda alınan doz | Hedef adımı | Son doz |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | kardes | kardes | 40 / 43 | 68 / 70 | 60 / 64 | 67 / 69 | 1,90 / 1,73 | 40 / 43 | 5,1 / 4,4 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 33 / 36 | 34 / 36 | 37 / 27 | 21 / 12 | 0,63 / 0,48 | 40 / 43 | 5,1 / 4,4 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 33 / 41 | 39 / 43 | 32 / 30 | 12 / 13 | 0,47 / 0,45 | 40 / 43 | 5,1 / 4,4 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 0 / 0 | 2 / 2 | 3 / 3 | 1 / 1 | 0,01 / 0,03 | 40 / 43 | 5,1 / 4,4 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,01 | 40 / 43 | 5,1 / 4,4 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 14 / 18 | 15 / 18 | 10 / 7 | 1 / 0 | −0,02 / −0,02 | 40 / 43 | 5,1 / 4,4 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 8 / 7 | 8 / 8 | 4 / 7 | 1 / 2 | −0,03 / 0,00 | 40 / 43 | 5,1 / 4,4 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek | gercek | 35 / 41 | 39 / 52 | 44 / 51 | 22 / 25 | 0,64 / 0,73 | 40 / 43 | 5,1 / 4,4 |
| mGPT | tr_harmony [plural] | kardes | kardes | 38 / 39 | 88 / 89 | 78 / 74 | 89 / 90 | 3,31 / 3,27 | 30 / 28 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 21 / 24 | 37 / 34 | 34 / 37 | 26 / 27 | 0,78 / 0,75 | 30 / 28 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 10 / 12 | 13 / 14 | 5 / 12 | 1 / 1 | 0,28 / 0,28 | 30 / 28 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | dil:fi_harmony | dil:benzer | 33 / 34 | 37 / 36 | 25 / 35 | 14 / 12 | 0,34 / 0,37 | 30 / 28 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | gercek:fi_harmony | dil-gercek:benzer | 13 / 19 | 16 / 16 | 10 / 16 | 3 / 3 | 0,15 / 0,16 | 30 / 28 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 1 / 1 | 6 / 5 | 5 / 3 | 1 / 1 | 0,12 / 0,09 | 30 / 28 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,01 | 30 / 28 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 5 / 7 | 10 / 8 | 10 / 10 | 3 / 2 | 0,03 / 0,03 | 30 / 28 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 0 / 0 | 1 / 2 | 1 / 1 | 0 / 0 | 0,02 / 0,01 | 30 / 28 | 5,4 / 5,3 |
| mGPT | tr_harmony [plural] | gercek | gercek | 21 / 20 | 20 / 19 | 18 / 24 | 8 / 10 | 0,43 / 0,45 | 30 / 28 | 5,4 / 5,3 |
| turkish-gpt2 | en_number [be_present] | kardes | kardes | 23 / 20 | 81 / 86 | 68 / 75 | 77 / 77 | 2,43 / 2,36 | 20 / 25 | 6,3 / 6,6 |
| turkish-gpt2 | en_number [be_present] | havuz | havuz | 21 / 18 | 37 / 35 | 39 / 34 | 15 / 10 | 0,38 / 0,31 | 20 / 25 | 6,3 / 6,6 |
| turkish-gpt2 | en_number [be_present] | dil:tr_harmony | dil:ilgisiz | −3 / −1 | 2 / 0 | 1 / 0 | 0 / 0 | 0,02 / −0,00 | 20 / 25 | 6,3 / 6,6 |
| turkish-gpt2 | en_number [be_present] | gercek:tr_harmony | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,00 / −0,00 | 20 / 25 | 6,3 / 6,6 |
| turkish-gpt2 | en_number [be_present] | dil:hu_harmony | dil:ilgisiz | 1 / 2 | 3 / 3 | 0 / 1 | 0 / 0 | −0,01 / −0,03 | 20 / 25 | 6,3 / 6,6 |
| turkish-gpt2 | en_number [be_present] | gercek:hu_harmony | dil-gercek:ilgisiz | 1 / 0 | 0 / 1 | 1 / 1 | −1 / 0 | −0,06 / −0,04 | 20 / 25 | 6,3 / 6,6 |
| turkish-gpt2 | en_number [be_present] | gercek | gercek | 6 / 10 | 50 / 61 | 42 / 44 | 51 / 47 | 1,86 / 1,85 | 20 / 25 | 6,3 / 6,6 |
| turkish-gpt2 | hu_harmony [inessive] | kardes | kardes | 18 / 17 | 24 / 20 | 21 / 18 | 19 / 19 | 0,61 / 0,70 | 28 / 30 | 14,2 / 12,3 |
| turkish-gpt2 | hu_harmony [inessive] | dil:tr_harmony | dil:benzer | 6 / 9 | 9 / 9 | 6 / 4 | 2 / 1 | 0,08 / 0,09 | 28 / 30 | 14,2 / 12,3 |
| turkish-gpt2 | hu_harmony [inessive] | gercek:tr_harmony | dil-gercek:benzer | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,01 / 0,02 | 28 / 30 | 14,2 / 12,3 |
| turkish-gpt2 | hu_harmony [inessive] | dil:en_number | dil:ilgisiz | 12 / 10 | 10 / 11 | 12 / 8 | 3 / 1 | −0,17 / −0,17 | 28 / 30 | 14,2 / 12,3 |
| turkish-gpt2 | hu_harmony [inessive] | gercek:en_number | dil-gercek:ilgisiz | 2 / 2 | 3 / 4 | 3 / 2 | 2 / 3 | −0,06 / −0,06 | 28 / 30 | 14,2 / 12,3 |
| turkish-gpt2 | hu_harmony [inessive] | gercek | gercek | 12 / 13 | 24 / 26 | 23 / 24 | 22 / 24 | 3,20 / 3,24 | 28 / 30 | 14,2 / 12,3 |
| turkish-gpt2 | tr_harmony [plural] | kardes | kardes | 38 / 37 | 82 / 81 | 77 / 79 | 82 / 81 | 4,03 / 4,53 | 43 / 47 | 4,5 / 4,9 |
| turkish-gpt2 | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 2 / 4 | 22 / 24 | 22 / 23 | 23 / 24 | 0,92 / 0,98 | 43 / 47 | 4,5 / 4,9 |
| turkish-gpt2 | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 3 / 2 | 18 / 22 | 17 / 23 | 19 / 21 | 1,32 / 1,51 | 43 / 47 | 4,5 / 4,9 |
| turkish-gpt2 | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 2 / 1 | 7 / 6 | 4 / 3 | 3 / 2 | −0,03 / −0,03 | 43 / 47 | 4,5 / 4,9 |
| turkish-gpt2 | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | −2 / −2 | 0 / 1 | −1 / −1 | 0 / 2 | 0,02 / 0,01 | 43 / 47 | 4,5 / 4,9 |
| turkish-gpt2 | tr_harmony [plural] | gercek | gercek | 2 / 2 | 23 / 29 | 22 / 23 | 11 / 12 | 0,50 / 0,40 | 43 / 47 | 4,5 / 4,9 |

## Öngörüler: k7_doz_tam ↔ k7_doz_veri2 (silinme anı; yanlış oranındaki değişim, puan)

Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur. "Öngörüler arası fark": aynı grubun iki tarifteki öngörüsü birbirinden ortalama kaç puan ayrı.

| Öngörü | Hücre | Grup | Öngörü hatası: birinci / ikinci tarif | Öngörüler arası fark | Gerçekleşenler arası fark |
|---|---|---|---|---|---|
| `lora1@0.5` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 6,2 / 11,7 | 3,9 | 3,2 |
| `lora1@0.5` | mGPT · tr_harmony · plural | 10 | 7,6 / 10,4 | 1,9 | 1,8 |
| `lora1@0.5` | turkish-gpt2 · en_number · be_present | 6 | 3,5 / 3,5 | 3,0 | 2,3 |
| `lora1@0.5` | turkish-gpt2 · hu_harmony · inessive | 4 | 4,1 / 3,4 | 0,9 | 1,2 |
| `lora1@0.5` | turkish-gpt2 · tr_harmony · plural | 5 | 3,5 / 3,2 | 0,5 | 0,9 |
| `prova@0.75` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 4,7 / 8,2 | 1,7 | 3,2 |
| `prova@0.75` | mGPT · tr_harmony · plural | 10 | 6,2 / 7,5 | 0,7 | 1,8 |
| `prova@0.75` | turkish-gpt2 · en_number · be_present | 6 | 5,0 / 3,6 | 1,5 | 2,3 |
| `prova@0.75` | turkish-gpt2 · hu_harmony · inessive | 4 | 4,8 / 4,9 | 1,6 | 1,2 |
| `prova@0.75` | turkish-gpt2 · tr_harmony · plural | 5 | 3,8 / 3,3 | 0,3 | 0,9 |

## Etiket uyumu ve örüntü denetimi: k7_doz_tam ↔ k7_doz_veri2

Etiketler (yanlış oranındaki artış): en az 10 puan 'bozuldu', 3–10 puan 'değişti', 3 puanın altı 'değişmedi'. Örüntü denetimi: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor mu; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor mu; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor mu. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette mi; bu koşul ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için değiştirildi, sonucu yine verilir. Büyüklük için eşik yoktur; ortalama mutlak fark yan yana verilir.

| Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre (a, b, c) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony · plural | 8 | 8 | 8 | 3,1 / 2,3 | evet | evet | evet | evet | evet | evet |
| mGPT · tr_harmony · plural | 10 | 10 | 8 | 1,0 / 0,9 | evet | evet | evet | evet | evet | evet |
| turkish-gpt2 · en_number · be_present | 7 | 7 | 7 | 2,8 / 1,5 | evet | uygulanamaz | evet | evet | evet | evet |
| turkish-gpt2 · hu_harmony · inessive | 6 | 5 | 6 | 1,3 / 0,8 | evet | uygulanamaz | **hayır** | **hayır** | **hayır** | **hayır** |
| turkish-gpt2 · tr_harmony · plural | 6 | 6 | 5 | 2,5 / 1,3 | evet | uygulanamaz | evet | evet | evet | evet |

Etiketi değişen gruplar (olağan tarif → diğer tarif):

- mGPT · tr_harmony · plural · gercek:fi_harmony (dil-gercek:benzer) · son: 2,8 (değişmedi) → 3,2 (değişti)
- mGPT · tr_harmony · plural · dil:es_gender (dil:ilgisiz) · son: 3,3 (değişti) → 2,2 (değişmedi)
- turkish-gpt2 · hu_harmony · inessive · dil:en_number (dil:ilgisiz) · en kötü an: 9,7 (değişti) → 10,7 (bozuldu)
- turkish-gpt2 · tr_harmony · plural · dil:en_number (dil:ilgisiz) · son: 3,0 (değişti) → 2,2 (değişmedi)
