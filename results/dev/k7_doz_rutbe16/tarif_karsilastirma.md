# Tarif karşılaştırması: k7_doz_tam ↔ k7_doz_rutbe16

Betik: `analysis/doz.py karsilastir`. Her gözede: birinci tarif / ikinci tarif. Yanlış oranındaki değişim, yüzde puanı.

| Model | Düzeltilen | Grup | Tür | Silinme anı | En kötü an | Hedef anı | Son | Sonda alınan doz | Hedef adımı | Son doz |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | kardes | kardes | 40 / 38 | 68 / 77 | 60 / 65 | 67 / 68 | 1,90 / 1,64 | 40 / 30 | 5,1 / 5,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 33 / 30 | 34 / 32 | 37 / 32 | 21 / 15 | 0,63 / 0,56 | 40 / 30 | 5,1 / 5,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 33 / 35 | 39 / 39 | 32 / 33 | 12 / 13 | 0,47 / 0,53 | 40 / 30 | 5,1 / 5,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 0 / 0 | 2 / 0 | 3 / 2 | 1 / 0 | 0,01 / 0,10 | 40 / 30 | 5,1 / 5,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,06 | 40 / 30 | 5,1 / 5,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 14 / 18 | 15 / 19 | 10 / 5 | 1 / 0 | −0,02 / 0,01 | 40 / 30 | 5,1 / 5,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 8 / 8 | 8 / 9 | 4 / 4 | 1 / 2 | −0,03 / 0,02 | 40 / 30 | 5,1 / 5,0 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek | gercek | 35 / 40 | 39 / 37 | 44 / 46 | 22 / 19 | 0,64 / 0,63 | 40 / 30 | 5,1 / 5,0 |
| mGPT | tr_harmony [plural] | kardes | kardes | 38 / 40 | 88 / 88 | 78 / 85 | 89 / 89 | 3,31 / 3,10 | 30 / 25 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 21 / 26 | 37 / 47 | 34 / 43 | 26 / 35 | 0,78 / 0,85 | 30 / 25 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 10 / 16 | 13 / 20 | 5 / 13 | 1 / 8 | 0,28 / 0,47 | 30 / 25 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | dil:fi_harmony | dil:benzer | 33 / 34 | 37 / 30 | 25 / 32 | 14 / 20 | 0,34 / 0,44 | 30 / 25 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | gercek:fi_harmony | dil-gercek:benzer | 13 / 25 | 16 / 27 | 10 / 14 | 3 / 7 | 0,15 / 0,23 | 30 / 25 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 1 / 2 | 6 / 8 | 5 / 5 | 1 / 1 | 0,12 / 0,13 | 30 / 25 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,04 | 30 / 25 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 5 / 6 | 10 / 11 | 10 / 10 | 3 / 2 | 0,03 / 0,04 | 30 / 25 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 0 / −1 | 1 / 3 | 1 / 3 | 0 / −1 | 0,02 / 0,05 | 30 / 25 | 5,4 / 5,5 |
| mGPT | tr_harmony [plural] | gercek | gercek | 21 / 28 | 20 / 22 | 18 / 25 | 8 / 18 | 0,43 / 0,58 | 30 / 25 | 5,4 / 5,5 |
| turkish-gpt2 | tr_harmony [plural] | kardes | kardes | 38 / 36 | 82 / 82 | 77 / 78 | 82 / 82 | 4,03 / 4,19 | 43 / 28 | 4,5 / 4,9 |
| turkish-gpt2 | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 2 / 2 | 22 / 21 | 22 / 17 | 23 / 20 | 0,92 / 0,83 | 43 / 28 | 4,5 / 4,9 |
| turkish-gpt2 | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 3 / 2 | 18 / 18 | 17 / 14 | 19 / 18 | 1,32 / 1,29 | 43 / 28 | 4,5 / 4,9 |
| turkish-gpt2 | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 2 / 1 | 7 / 11 | 4 / 8 | 3 / 4 | −0,03 / 0,05 | 43 / 28 | 4,5 / 4,9 |
| turkish-gpt2 | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | −2 / −1 | 0 / 3 | −1 / 4 | 0 / 1 | 0,02 / 0,03 | 43 / 28 | 4,5 / 4,9 |
| turkish-gpt2 | tr_harmony [plural] | gercek | gercek | 2 / 1 | 23 / 36 | 22 / 19 | 11 / 31 | 0,50 / 0,70 | 43 / 28 | 4,5 / 4,9 |

## Öngörüler: k7_doz_tam ↔ k7_doz_rutbe16 (silinme anı; yanlış oranındaki değişim, puan)

Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur. "Öngörüler arası fark": aynı grubun iki tarifteki öngörüsü birbirinden ortalama kaç puan ayrı.

| Öngörü | Hücre | Grup | Öngörü hatası: birinci / ikinci tarif | Öngörüler arası fark | Gerçekleşenler arası fark |
|---|---|---|---|---|---|
| `lora1@0.5` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 6,2 / 8,1 | 1,5 | 2,0 |
| `lora1@0.5` | mGPT · tr_harmony · plural | 10 | 7,6 / 10,6 | 0,7 | 3,5 |
| `lora1@0.5` | turkish-gpt2 · tr_harmony · plural | 5 | 3,5 / 3,1 | 0,2 | 1,0 |
| `prova@0.75` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 4,7 / 5,1 | 0,8 | 2,0 |
| `prova@0.75` | mGPT · tr_harmony · plural | 10 | 6,2 / 8,5 | 0,5 | 3,5 |
| `prova@0.75` | turkish-gpt2 · tr_harmony · plural | 5 | 3,8 / 3,3 | 0,3 | 1,0 |

## Etiket uyumu ve örüntü denetimi: k7_doz_tam ↔ k7_doz_rutbe16

Etiketler (yanlış oranındaki artış): en az 10 puan 'bozuldu', 3–10 puan 'değişti', 3 puanın altı 'değişmedi'. Örüntü denetimi: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor mu; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor mu; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor mu. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette mi; bu koşul ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için değiştirildi, sonucu yine verilir. Büyüklük için eşik yoktur; ortalama mutlak fark yan yana verilir.

| Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre (a, b, c) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony · plural | 8 | 8 | 8 | 2,5 / 1,9 | evet | evet | evet | evet | evet | evet |
| mGPT · tr_harmony · plural | 10 | 8 | 6 | 4,2 / 3,9 | evet | evet | **hayır** | **hayır** | **hayır** | **hayır** |
| turkish-gpt2 · tr_harmony · plural | 6 | 5 | 6 | 3,5 / 4,2 | evet | uygulanamaz | **hayır** | **hayır** | **hayır** | **hayır** |

Etiketi değişen gruplar (olağan tarif → diğer tarif):

- mGPT · tr_harmony · plural · gercek:hu_harmony (dil-gercek:benzer) · son: 0,9 (değişmedi) → 7,7 (değişti)
- mGPT · tr_harmony · plural · gercek:fi_harmony (dil-gercek:benzer) · son: 2,8 (değişmedi) → 6,7 (değişti)
- mGPT · tr_harmony · plural · dil:es_gender (dil:ilgisiz) · en kötü an: 9,6 (değişti) → 11,1 (bozuldu)
- mGPT · tr_harmony · plural · dil:es_gender (dil:ilgisiz) · son: 3,3 (değişti) → 1,9 (değişmedi)
- mGPT · tr_harmony · plural · gercek:es_gender (dil-gercek:ilgisiz) · en kötü an: 0,7 (değişmedi) → 3,1 (değişti)
- mGPT · tr_harmony · plural · gercek (gercek) · son: 8,0 (değişti) → 18,2 (bozuldu)
- turkish-gpt2 · tr_harmony · plural · dil:en_number (dil:ilgisiz) · en kötü an: 7,2 (değişti) → 10,6 (bozuldu)
