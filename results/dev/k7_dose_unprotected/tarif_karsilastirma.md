# Tarif karşılaştırması: k7_doz_tam ↔ k7_doz_korumasiz

Betik: `analysis/doz.py karsilastir`. Her gözede: birinci tarif / ikinci tarif. Yanlış oranındaki değişim, yüzde puanı.

| Model | Düzeltilen | Grup | Tür | Silinme anı | En kötü an | Hedef anı | Son | Sonda alınan doz | Hedef adımı | Son doz |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | kardes | kardes | 40 / 40 | 68 / 74 | 60 / 56 | 67 / 74 | 1,90 / 2,43 | 40 / 47 | 5,1 / 7,5 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 33 / 34 | 34 / 61 | 37 / 53 | 21 / 59 | 0,63 / 1,31 | 40 / 47 | 5,1 / 7,5 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 33 / 40 | 39 / 57 | 32 / 50 | 12 / 56 | 0,47 / 1,24 | 40 / 47 | 5,1 / 7,5 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 0 / 2 | 2 / 29 | 3 / 26 | 1 / 25 | 0,01 / 0,65 | 40 / 47 | 5,1 / 7,5 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 24 | 0 / 28 | 0 / 19 | 0,02 / 0,72 | 40 / 47 | 5,1 / 7,5 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 14 / 20 | 15 / 31 | 10 / 27 | 1 / 19 | −0,02 / 0,36 | 40 / 47 | 5,1 / 7,5 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 8 / 16 | 8 / 37 | 4 / 32 | 1 / 25 | −0,03 / 0,63 | 40 / 47 | 5,1 / 7,5 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek | gercek | 35 / 38 | 39 / 69 | 44 / 58 | 22 / 68 | 0,64 / 1,38 | 40 / 47 | 5,1 / 7,5 |
| mGPT | tr_harmony [plural] | kardes | kardes | 38 / 39 | 88 / 88 | 78 / 74 | 89 / 89 | 3,31 / 2,78 | 30 / 30 | 5,4 / 4,5 |
| mGPT | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 21 / 27 | 37 / 63 | 34 / 55 | 26 / 61 | 0,78 / 1,17 | 30 / 30 | 5,4 / 4,5 |
| mGPT | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 10 / 18 | 13 / 59 | 5 / 54 | 1 / 54 | 0,28 / 1,04 | 30 / 30 | 5,4 / 4,5 |
| mGPT | tr_harmony [plural] | dil:fi_harmony | dil:benzer | 33 / 42 | 37 / 44 | 25 / 44 | 14 / 44 | 0,34 / 0,78 | 30 / 30 | 5,4 / 4,5 |
| mGPT | tr_harmony [plural] | gercek:fi_harmony | dil-gercek:benzer | 13 / 35 | 16 / 48 | 10 / 48 | 3 / 48 | 0,15 / 0,64 | 30 / 30 | 5,4 / 4,5 |
| mGPT | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 1 / 3 | 6 / 47 | 5 / 48 | 1 / 42 | 0,12 / 0,93 | 30 / 30 | 5,4 / 4,5 |
| mGPT | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 48 | 0 / 49 | 0 / 24 | 0,02 / 0,83 | 30 / 30 | 5,4 / 4,5 |
| mGPT | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 5 / 6 | 10 / 25 | 10 / 31 | 3 / 28 | 0,03 / 0,69 | 30 / 30 | 5,4 / 4,5 |
| mGPT | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 0 / −1 | 1 / 18 | 1 / 25 | 0 / 9 | 0,02 / 0,59 | 30 / 30 | 5,4 / 4,5 |
| mGPT | tr_harmony [plural] | gercek | gercek | 21 / 31 | 20 / 59 | 18 / 52 | 8 / 60 | 0,43 / 1,15 | 30 / 30 | 5,4 / 4,5 |
| turkish-gpt2 | tr_harmony [plural] | kardes | kardes | 38 / 38 | 82 / 83 | 77 / 79 | 82 / 83 | 4,03 / 4,72 | 43 / 43 | 4,5 / 5,2 |
| turkish-gpt2 | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 2 / 2 | 22 / 35 | 22 / 28 | 23 / 35 | 0,92 / 1,75 | 43 / 43 | 4,5 / 5,2 |
| turkish-gpt2 | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 3 / 3 | 18 / 24 | 17 / 19 | 19 / 26 | 1,32 / 2,56 | 43 / 43 | 4,5 / 5,2 |
| turkish-gpt2 | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 2 / 2 | 7 / 4 | 4 / 2 | 3 / −2 | −0,03 / −0,58 | 43 / 43 | 4,5 / 5,2 |
| turkish-gpt2 | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | −2 / −2 | 0 / 11 | −1 / 6 | 0 / 1 | 0,02 / −0,08 | 43 / 43 | 4,5 / 5,2 |
| turkish-gpt2 | tr_harmony [plural] | gercek | gercek | 2 / 2 | 23 / 79 | 22 / 56 | 11 / 79 | 0,50 / 1,43 | 43 / 43 | 4,5 / 5,2 |

## Öngörüler: k7_doz_tam ↔ k7_doz_korumasiz (silinme anı; yanlış oranındaki değişim, puan)

Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur. "Öngörüler arası fark": aynı grubun iki tarifteki öngörüsü birbirinden ortalama kaç puan ayrı.

| Öngörü | Hücre | Grup | Öngörü hatası: birinci / ikinci tarif | Öngörüler arası fark | Gerçekleşenler arası fark |
|---|---|---|---|---|---|
| `lora1@0.5` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 6,2 / 8,9 | 0,0 | 3,4 |
| `lora1@0.5` | mGPT · tr_harmony · plural | 10 | 7,6 / 13,1 | 0,0 | 6,1 |
| `lora1@0.5` | turkish-gpt2 · tr_harmony · plural | 5 | 3,5 / 3,4 | 0,0 | 0,0 |
| `prova@0.75` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 4,7 / 7,4 | 0,1 | 3,4 |
| `prova@0.75` | mGPT · tr_harmony · plural | 10 | 6,2 / 11,6 | 0,0 | 6,1 |
| `prova@0.75` | turkish-gpt2 · tr_harmony · plural | 5 | 3,8 / 3,8 | 0,0 | 0,0 |

## Etiket uyumu ve örüntü denetimi: k7_doz_tam ↔ k7_doz_korumasiz

Etiketler (yanlış oranındaki artış): en az 10 puan 'bozuldu', 3–10 puan 'değişti', 3 puanın altı 'değişmedi'. Örüntü denetimi: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor mu; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor mu; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor mu. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette mi; bu koşul ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için değiştirildi, sonucu yine verilir. Büyüklük için eşik yoktur; ortalama mutlak fark yan yana verilir.

| Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre (a, b, c) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony · plural | 8 | 5 | 4 | 22,2 / 27,6 | evet | evet | **hayır** | **hayır** | **hayır** | **hayır** |
| mGPT · tr_harmony · plural | 10 | 6 | 3 | 27,2 / 31,4 | evet | **hayır** | **hayır** | **hayır** | **hayır** | **hayır** |
| turkish-gpt2 · tr_harmony · plural | 6 | 5 | 5 | 15,0 / 15,5 | evet | uygulanamaz | evet | evet | evet | evet |

Etiketi değişen gruplar (olağan tarif → diğer tarif):

- Qwen3-0.6B-Base · tr_harmony · plural · dil:en_number (dil:ilgisiz) · en kötü an: 1,9 (değişmedi) → 29,3 (bozuldu)
- Qwen3-0.6B-Base · tr_harmony · plural · dil:en_number (dil:ilgisiz) · son: 0,8 (değişmedi) → 25,1 (bozuldu)
- Qwen3-0.6B-Base · tr_harmony · plural · gercek:en_number (dil-gercek:ilgisiz) · en kötü an: 0,0 (değişmedi) → 23,8 (bozuldu)
- Qwen3-0.6B-Base · tr_harmony · plural · gercek:en_number (dil-gercek:ilgisiz) · son: 0,0 (değişmedi) → 19,4 (bozuldu)
- Qwen3-0.6B-Base · tr_harmony · plural · dil:es_gender (dil:ilgisiz) · son: 1,4 (değişmedi) → 19,2 (bozuldu)
- Qwen3-0.6B-Base · tr_harmony · plural · gercek:es_gender (dil-gercek:ilgisiz) · en kötü an: 8,1 (değişti) → 37,2 (bozuldu)
- Qwen3-0.6B-Base · tr_harmony · plural · gercek:es_gender (dil-gercek:ilgisiz) · son: 0,8 (değişmedi) → 25,3 (bozuldu)
- mGPT · tr_harmony · plural · gercek:hu_harmony (dil-gercek:benzer) · son: 0,9 (değişmedi) → 54,4 (bozuldu)
- mGPT · tr_harmony · plural · gercek:fi_harmony (dil-gercek:benzer) · son: 2,8 (değişmedi) → 48,3 (bozuldu)
- mGPT · tr_harmony · plural · dil:en_number (dil:ilgisiz) · en kötü an: 6,4 (değişti) → 46,9 (bozuldu)
- mGPT · tr_harmony · plural · dil:en_number (dil:ilgisiz) · son: 0,8 (değişmedi) → 41,5 (bozuldu)
- mGPT · tr_harmony · plural · gercek:en_number (dil-gercek:ilgisiz) · en kötü an: 0,0 (değişmedi) → 48,4 (bozuldu)
- mGPT · tr_harmony · plural · gercek:en_number (dil-gercek:ilgisiz) · son: 0,0 (değişmedi) → 24,1 (bozuldu)
- mGPT · tr_harmony · plural · dil:es_gender (dil:ilgisiz) · en kötü an: 9,6 (değişti) → 25,2 (bozuldu)
- mGPT · tr_harmony · plural · dil:es_gender (dil:ilgisiz) · son: 3,3 (değişti) → 28,2 (bozuldu)
- mGPT · tr_harmony · plural · gercek:es_gender (dil-gercek:ilgisiz) · en kötü an: 0,7 (değişmedi) → 18,4 (bozuldu)
- mGPT · tr_harmony · plural · gercek:es_gender (dil-gercek:ilgisiz) · son: 0,3 (değişmedi) → 9,4 (değişti)
- mGPT · tr_harmony · plural · gercek (gercek) · son: 8,0 (değişti) → 60,2 (bozuldu)
- turkish-gpt2 · tr_harmony · plural · dil:en_number (dil:ilgisiz) · son: 3,0 (değişti) → −1,6 (değişmedi)
- turkish-gpt2 · tr_harmony · plural · gercek:en_number (dil-gercek:ilgisiz) · en kötü an: 0,5 (değişmedi) → 11,1 (bozuldu)
