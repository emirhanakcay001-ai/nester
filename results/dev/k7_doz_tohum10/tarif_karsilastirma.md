# Tarif karşılaştırması: k7_doz_tam ↔ k7_doz_tohum10

Betik: `analysis/doz.py karsilastir`. Her gözede: birinci tarif / ikinci tarif. Yanlış oranındaki değişim, yüzde puanı.

| Model | Düzeltilen | Grup | Tür | Silinme anı | En kötü an | Hedef anı | Son | Sonda alınan doz | Hedef adımı | Son doz |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | tr_harmony [plural] | kardes | kardes | 40 / 40 | 68 / 70 | 60 / 58 | 67 / 71 | 1,90 / 2,03 | 40 / 37 | 5,1 / 5,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 33 / 35 | 34 / 37 | 37 / 36 | 21 / 18 | 0,63 / 0,54 | 40 / 37 | 5,1 / 5,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 33 / 36 | 39 / 39 | 32 / 28 | 12 / 10 | 0,47 / 0,39 | 40 / 37 | 5,1 / 5,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 0 / 0 | 2 / 3 | 3 / 4 | 1 / 1 | 0,01 / 0,05 | 40 / 37 | 5,1 / 5,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,02 | 40 / 37 | 5,1 / 5,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 14 / 15 | 15 / 16 | 10 / 8 | 1 / −1 | −0,02 / −0,09 | 40 / 37 | 5,1 / 5,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 8 / 9 | 8 / 9 | 4 / 4 | 1 / 1 | −0,03 / −0,04 | 40 / 37 | 5,1 / 5,6 |
| Qwen3-0.6B-Base | tr_harmony [plural] | gercek | gercek | 35 / 38 | 39 / 43 | 44 / 43 | 22 / 21 | 0,64 / 0,63 | 40 / 37 | 5,1 / 5,6 |
| turkish-gpt2 | tr_harmony [plural] | kardes | kardes | 38 / 38 | 82 / 81 | 77 / 79 | 82 / 82 | 4,03 / 4,24 | 43 / 50 | 4,5 / 4,7 |
| turkish-gpt2 | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 2 / 2 | 22 / 21 | 22 / 22 | 23 / 22 | 0,92 / 0,90 | 43 / 50 | 4,5 / 4,7 |
| turkish-gpt2 | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 3 / 2 | 18 / 19 | 17 / 19 | 19 / 18 | 1,32 / 1,30 | 43 / 50 | 4,5 / 4,7 |
| turkish-gpt2 | tr_harmony [plural] | dil:en_number | dil:ilgisiz | 2 / 1 | 7 / 6 | 4 / 5 | 3 / 3 | −0,03 / −0,03 | 43 / 50 | 4,5 / 4,7 |
| turkish-gpt2 | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | −2 / −1 | 0 / 0 | −1 / 1 | 0 / 1 | 0,02 / 0,03 | 43 / 50 | 4,5 / 4,7 |
| turkish-gpt2 | tr_harmony [plural] | gercek | gercek | 2 / 1 | 23 / 30 | 22 / 16 | 11 / 14 | 0,50 / 0,49 | 43 / 50 | 4,5 / 4,7 |

## Öngörüler: k7_doz_tam ↔ k7_doz_tohum10 (silinme anı; yanlış oranındaki değişim, puan)

Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur. "Öngörüler arası fark": aynı grubun iki tarifteki öngörüsü birbirinden ortalama kaç puan ayrı.

| Öngörü | Hücre | Grup | Öngörü hatası: birinci / ikinci tarif | Öngörüler arası fark | Gerçekleşenler arası fark |
|---|---|---|---|---|---|
| `lora1@0.5` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 6,2 / 9,0 | 1,9 | 1,5 |
| `lora1@0.5` | turkish-gpt2 · tr_harmony · plural | 5 | 3,5 / 3,6 | 0,3 | 0,5 |
| `prova@0.75` | Qwen3-0.6B-Base · tr_harmony · plural | 8 | 4,7 / 6,3 | 0,3 | 1,5 |
| `prova@0.75` | turkish-gpt2 · tr_harmony · plural | 5 | 3,8 / 3,7 | 0,2 | 0,5 |

## Etiket uyumu ve örüntü denetimi: k7_doz_tam ↔ k7_doz_tohum10

Etiketler (yanlış oranındaki artış): en az 10 puan 'bozuldu', 3–10 puan 'değişti', 3 puanın altı 'değişmedi'. Örüntü denetimi: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor mu; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor mu; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor mu. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette mi; bu koşul ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için değiştirildi, sonucu yine verilir. Büyüklük için eşik yoktur; ortalama mutlak fark yan yana verilir.

| Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre (a, b, c) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony · plural | 8 | 7 | 7 | 1,7 / 1,5 | evet | evet | evet | evet | **hayır** | **hayır** |
| turkish-gpt2 · tr_harmony · plural | 6 | 6 | 6 | 1,7 / 0,9 | evet | uygulanamaz | evet | evet | evet | evet |

Etiketi değişen gruplar (olağan tarif → diğer tarif):

- Qwen3-0.6B-Base · tr_harmony · plural · gercek:hu_harmony (dil-gercek:benzer) · son: 11,5 (bozuldu) → 9,9 (değişti)
- Qwen3-0.6B-Base · tr_harmony · plural · dil:en_number (dil:ilgisiz) · en kötü an: 1,9 (değişmedi) → 3,5 (değişti)
