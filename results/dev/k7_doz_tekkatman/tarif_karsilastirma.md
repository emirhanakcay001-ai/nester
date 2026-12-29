# Tarif karşılaştırması: k7_doz_tam ↔ k7_doz_tekkatman

Betik: `analysis/doz.py karsilastir`. Her gözede: birinci tarif / ikinci tarif. Yanlış oranındaki değişim, yüzde puanı.

| Model | Düzeltilen | Grup | Tür | Silinme anı | En kötü an | Hedef anı | Son | Sonda alınan doz | Hedef adımı | Son doz |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | kardes | kardes | 40 / 41 | 68 / 54 | 60 / 51 | 67 / 54 | 1,90 / 1,57 | 40 / 120 | 5,1 / 2,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 33 / 32 | 34 / 44 | 37 / 41 | 21 / 44 | 0,63 / 0,92 | 40 / 120 | 5,1 / 2,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 33 / 41 | 39 / 44 | 32 / 32 | 12 / 32 | 0,47 / 0,78 | 40 / 120 | 5,1 / 2,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 0 / 1 | 2 / 2 | 3 / 2 | 1 / 2 | 0,01 / −0,01 | 40 / 120 | 5,1 / 2,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,00 | 40 / 120 | 5,1 / 2,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 14 / 5 | 15 / 5 | 10 / 5 | 1 / 5 | −0,02 / 0,03 | 40 / 120 | 5,1 / 2,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 8 / 6 | 8 / 6 | 4 / 3 | 1 / 3 | −0,03 / −0,10 | 40 / 120 | 5,1 / 2,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek | gercek | 35 / 40 | 39 / 45 | 44 / 47 | 22 / 45 | 0,64 / 0,94 | 40 / 120 | 5,1 / 2,6 |
| mGPT | tr_harmony [plural] | kardes | kardes | 38 / 28 | 88 / 59 | 78 / 61 | 89 / 60 | 3,31 / 1,48 | 30 / 140 | 5,4 / 2,7 |
| mGPT | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 21 / 5 | 37 / 8 | 34 / 5 | 26 / 5 | 0,78 / 0,37 | 30 / 140 | 5,4 / 2,7 |
| mGPT | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 10 / 1 | 13 / 2 | 5 / 1 | 1 / 0 | 0,28 / 0,25 | 30 / 140 | 5,4 / 2,7 |
| mGPT | tr_harmony [plural] | dil:fi_harmony | dil:benzer | 33 / 4 | 37 / 5 | 25 / 4 | 14 / 4 | 0,34 / 0,12 | 30 / 140 | 5,4 / 2,7 |
| mGPT | tr_harmony [plural] | gercek:fi_harmony | dil-gercek:benzer | 13 / 1 | 16 / 1 | 10 / 2 | 3 / 1 | 0,15 / 0,06 | 30 / 140 | 5,4 / 2,7 |
| mGPT | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 1 / 2 | 6 / 3 | 5 / 1 | 1 / 1 | 0,12 / 0,04 | 30 / 140 | 5,4 / 2,7 |
| mGPT | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,00 | 30 / 140 | 5,4 / 2,7 |
| mGPT | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 5 / 3 | 10 / 3 | 10 / 1 | 3 / 1 | 0,03 / −0,04 | 30 / 140 | 5,4 / 2,7 |
| mGPT | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 0 / 4 | 1 / 4 | 1 / 0 | 0 / 0 | 0,02 / −0,03 | 30 / 140 | 5,4 / 2,7 |
| mGPT | tr_harmony [plural] | gercek | gercek | 21 / 15 | 20 / 20 | 18 / 19 | 8 / 16 | 0,43 / 0,63 | 30 / 140 | 5,4 / 2,7 |
| turkish-gpt2 | tr_harmony [plural] | kardes | kardes | 38 / 38 | 82 / 80 | 77 / 76 | 82 / 80 | 4,03 / 3,17 | 43 / 107 | 4,5 / 3,3 |
| turkish-gpt2 | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 2 / 10 | 22 / 27 | 22 / 26 | 23 / 27 | 0,92 / 0,95 | 43 / 107 | 4,5 / 3,3 |
| turkish-gpt2 | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 3 / 9 | 18 / 20 | 17 / 22 | 19 / 21 | 1,32 / 1,63 | 43 / 107 | 4,5 / 3,3 |
| turkish-gpt2 | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 2 / 4 | 7 / 11 | 4 / 7 | 3 / 5 | −0,03 / −0,11 | 43 / 107 | 4,5 / 3,3 |
| turkish-gpt2 | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | −2 / −3 | 0 / 0 | −1 / −2 | 0 / −3 | 0,02 / −0,12 | 43 / 107 | 4,5 / 3,3 |
| turkish-gpt2 | tr_harmony [plural] | gercek | gercek | 2 / 3 | 23 / 30 | 22 / 23 | 11 / 20 | 0,50 / 0,71 | 43 / 107 | 4,5 / 3,3 |

## Öngörüler: k7_doz_tam ↔ k7_doz_tekkatman (silinme anı; yanlış oranındaki değişim, puan)

Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur. "Öngörüler arası fark": aynı grubun iki tarifteki öngörüsü birbirinden ortalama kaç puan ayrı.

| Öngörü | Hücre | Grup | Öngörü hatası: birinci / ikinci tarif | Öngörüler arası fark | Gerçekleşenler arası fark |
|---|---|---|---|---|---|
| `lora1@0.5` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 6,2 / 4,7 | 5,7 | 3,4 |
| `lora1@0.5` | mGPT · tr_harmony · plural | 10 | 7,6 / 3,5 | 3,3 | 8,9 |
| `lora1@0.5` | turkish-gpt2 · tr_harmony · plural | 5 | 3,5 / 6,5 | 3,6 | 2,7 |

## Etiket uyumu ve örüntü denetimi: k7_doz_tam ↔ k7_doz_tekkatman

Etiketler (yanlış oranındaki artış): en az 10 puan 'bozuldu', 3–10 puan 'değişti', 3 puanın altı 'değişmedi'. Örüntü denetimi: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor mu; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor mu; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor mu. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette mi; bu koşul ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için değiştirildi, sonucu yine verilir. Büyüklük için eşik yoktur; ortalama mutlak fark yan yana verilir.

| Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre (a, b, c) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony · plural | 8 | 7 | 7 | 5,9 / 10,6 | evet | **hayır** | evet | **hayır** | **hayır** | **hayır** |
| mGPT · tr_harmony · plural | 10 | 4 | 6 | 13,1 / 7,4 | evet | **hayır** | evet | **hayır** | **hayır** | **hayır** |
| turkish-gpt2 · tr_harmony · plural | 6 | 5 | 6 | 3,4 / 3,6 | evet | uygulanamaz | **hayır** | **hayır** | **hayır** | **hayır** |

Etiketi değişen gruplar (olağan tarif → diğer tarif):

- Qwen3-0.6B-Base · tr_harmony · plural · dil:es_gender (dil:ilgisiz) · en kötü an: 14,8 (bozuldu) → 4,6 (değişti)
- Qwen3-0.6B-Base · tr_harmony · plural · dil:es_gender (dil:ilgisiz) · son: 1,4 (değişmedi) → 4,9 (değişti)
- mGPT · tr_harmony · plural · dil:hu_harmony (dil:benzer) · en kötü an: 36,9 (bozuldu) → 7,7 (değişti)
- mGPT · tr_harmony · plural · dil:hu_harmony (dil:benzer) · son: 25,9 (bozuldu) → 4,6 (değişti)
- mGPT · tr_harmony · plural · gercek:hu_harmony (dil-gercek:benzer) · en kötü an: 13,3 (bozuldu) → 1,7 (değişmedi)
- mGPT · tr_harmony · plural · dil:fi_harmony (dil:benzer) · en kötü an: 37,0 (bozuldu) → 5,3 (değişti)
- mGPT · tr_harmony · plural · dil:fi_harmony (dil:benzer) · son: 14,0 (bozuldu) → 4,3 (değişti)
- mGPT · tr_harmony · plural · gercek:fi_harmony (dil-gercek:benzer) · en kötü an: 16,4 (bozuldu) → 1,2 (değişmedi)
- mGPT · tr_harmony · plural · dil:en_number (dil:ilgisiz) · en kötü an: 6,4 (değişti) → 2,8 (değişmedi)
- mGPT · tr_harmony · plural · dil:es_gender (dil:ilgisiz) · son: 3,3 (değişti) → 0,6 (değişmedi)
- mGPT · tr_harmony · plural · gercek:es_gender (dil-gercek:ilgisiz) · en kötü an: 0,7 (değişmedi) → 4,2 (değişti)
- mGPT · tr_harmony · plural · gercek (gercek) · son: 8,0 (değişti) → 16,3 (bozuldu)
- turkish-gpt2 · tr_harmony · plural · dil:en_number (dil:ilgisiz) · en kötü an: 7,2 (değişti) → 10,8 (bozuldu)
