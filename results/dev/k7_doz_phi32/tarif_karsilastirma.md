# Tarif karşılaştırması: k7_doz_kilitli ↔ k7_doz_phi32

Betik: `analysis/doz.py karsilastir`. Her gözede: birinci tarif / ikinci tarif. Yanlış oranındaki değişim, yüzde puanı.

| Model | Düzeltilen | Grup | Tür | Silinme anı | En kötü an | Hedef anı | Son | Sonda alınan doz | Hedef adımı | Son doz |
|---|---|---|---|---|---|---|---|---|---|---|
| Phi-4-mini-instruct | es_gender [new] | kardes | kardes | 31 / 31 | 78 / 78 | 70 / 78 | 79 / 77 | 3,43 / 3,39 | 40 / 43 | 6,5 / 6,1 |
| Phi-4-mini-instruct | es_gender [new] | dil:tr_harmony | dil:ilgisiz | 5 / 5 | 5 / 6 | 3 / 3 | 0 / 0 | 0,11 / 0,10 | 40 / 43 | 6,5 / 6,1 |
| Phi-4-mini-instruct | es_gender [new] | gercek:tr_harmony | dil-gercek:ilgisiz | 2 / 3 | 3 / 3 | 0 / 1 | 1 / 0 | 0,02 / 0,01 | 40 / 43 | 6,5 / 6,1 |
| Phi-4-mini-instruct | es_gender [new] | dil:hu_harmony | dil:ilgisiz | 0 / 0 | 0 / 1 | 0 / 1 | −1 / 0 | 0,07 / 0,07 | 40 / 43 | 6,5 / 6,1 |
| Phi-4-mini-instruct | es_gender [new] | gercek:hu_harmony | dil-gercek:ilgisiz | −1 / −1 | 0 / 0 | −1 / −1 | −1 / 0 | 0,01 / 0,03 | 40 / 43 | 6,5 / 6,1 |
| Phi-4-mini-instruct | es_gender [new] | dil:fi_harmony | dil:ilgisiz | 12 / 13 | 15 / 16 | 4 / 7 | 2 / 3 | 0,03 / 0,05 | 40 / 43 | 6,5 / 6,1 |
| Phi-4-mini-instruct | es_gender [new] | gercek:fi_harmony | dil-gercek:ilgisiz | 9 / 9 | 11 / 12 | 6 / 7 | 2 / 2 | 0,03 / 0,02 | 40 / 43 | 6,5 / 6,1 |
| Phi-4-mini-instruct | es_gender [new] | dil:en_number | dil:ilgisiz | 21 / 22 | 19 / 24 | 22 / 21 | 9 / 7 | 0,22 / 0,18 | 40 / 43 | 6,5 / 6,1 |
| Phi-4-mini-instruct | es_gender [new] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 1 / 0 | 0 / 0 | 0,15 / 0,12 | 40 / 43 | 6,5 / 6,1 |
| Phi-4-mini-instruct | es_gender [new] | gercek | gercek | 41 / 43 | 64 / 56 | 49 / 58 | 29 / 26 | 0,83 / 0,71 | 40 / 43 | 6,5 / 6,1 |
| Phi-4-mini-instruct | tr_harmony [plural] | kardes | kardes | 40 / 40 | 71 / 77 | 65 / 66 | 68 / 72 | 1,86 / 1,96 | 25 / 27 | 7,3 / 7,4 |
| Phi-4-mini-instruct | tr_harmony [plural] | dil:hu_harmony | dil:benzer | 37 / 37 | 38 / 38 | 44 / 40 | 23 / 24 | 0,61 / 0,63 | 25 / 27 | 7,3 / 7,4 |
| Phi-4-mini-instruct | tr_harmony [plural] | gercek:hu_harmony | dil-gercek:benzer | 25 / 25 | 25 / 25 | 18 / 12 | 5 / 4 | 0,27 / 0,25 | 25 / 27 | 7,3 / 7,4 |
| Phi-4-mini-instruct | tr_harmony [plural] | dil:fi_harmony | dil:benzer | 32 / 32 | 32 / 32 | 22 / 19 | 2 / 7 | 0,19 / 0,20 | 25 / 27 | 7,3 / 7,4 |
| Phi-4-mini-instruct | tr_harmony [plural] | gercek:fi_harmony | dil-gercek:benzer | 28 / 28 | 29 / 28 | 10 / 8 | 2 / 2 | 0,13 / 0,14 | 25 / 27 | 7,3 / 7,4 |
| Phi-4-mini-instruct | tr_harmony [plural] | dil:en_number | dil:ilgisiz | −1 / −1 | 1 / 1 | 2 / 2 | 1 / 1 | 0,05 / 0,04 | 25 / 27 | 7,3 / 7,4 |
| Phi-4-mini-instruct | tr_harmony [plural] | gercek:en_number | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,02 / 0,02 | 25 / 27 | 7,3 / 7,4 |
| Phi-4-mini-instruct | tr_harmony [plural] | dil:es_gender | dil:ilgisiz | 3 / 3 | 3 / 3 | 0 / 0 | −3 / −2 | 0,05 / 0,05 | 25 / 27 | 7,3 / 7,4 |
| Phi-4-mini-instruct | tr_harmony [plural] | gercek:es_gender | dil-gercek:ilgisiz | 1 / 1 | 1 / 1 | 0 / 0 | 0 / 0 | −0,01 / −0,00 | 25 / 27 | 7,3 / 7,4 |
| Phi-4-mini-instruct | tr_harmony [plural] | gercek | gercek | 31 / 30 | 30 / 30 | 33 / 30 | 10 / 10 | 0,47 / 0,48 | 25 / 27 | 7,3 / 7,4 |

## Öngörüler: k7_doz_kilitli ↔ k7_doz_phi32 (silinme anı; yanlış oranındaki değişim, puan)

Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur. "Öngörüler arası fark": aynı grubun iki tarifteki öngörüsü birbirinden ortalama kaç puan ayrı.

| Öngörü | Hücre | Grup | Öngörü hatası: birinci / ikinci tarif | Öngörüler arası fark | Gerçekleşenler arası fark |
|---|---|---|---|---|---|
| `lora1@0.5` | Phi-4-mini-instruct · es_gender · new | 10 | 16,3 / 16,3 | 0,2 | 0,4 |
| `lora1@0.5` | Phi-4-mini-instruct · tr_harmony · plural | 10 | 10,3 / 10,3 | 0,1 | 0,1 |
| `prova@0.75` | Phi-4-mini-instruct · es_gender · new | 10 | 6,8 / 7,1 | 0,1 | 0,4 |
| `prova@0.75` | Phi-4-mini-instruct · tr_harmony · plural | 10 | 10,1 / 10,1 | 0,1 | 0,1 |

## Etiket uyumu ve örüntü denetimi: k7_doz_kilitli ↔ k7_doz_phi32

Etiketler (yanlış oranındaki artış): en az 10 puan 'bozuldu', 3–10 puan 'değişti', 3 puanın altı 'değişmedi'. Örüntü denetimi: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor mu; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor mu; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor mu. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette mi; bu koşul ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için değiştirildi, sonucu yine verilir. Büyüklük için eşik yoktur; ortalama mutlak fark yan yana verilir.

| Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre (a, b, c) |
|---|---|---|---|---|---|---|---|---|---|---|
| Phi-4-mini-instruct · es_gender · new | 10 | 9 | 9 | 1,9 / 1,1 | evet | uygulanamaz | evet | evet | evet | evet |
| Phi-4-mini-instruct · tr_harmony · plural | 10 | 10 | 9 | 0,8 / 1,4 | evet | evet | evet | evet | evet | evet |

Etiketi değişen gruplar (olağan tarif → diğer tarif):

- Phi-4-mini-instruct · es_gender · new · gercek:tr_harmony (dil-gercek:ilgisiz) · en kötü an: 2,8 (değişmedi) → 3,5 (değişti)
- Phi-4-mini-instruct · es_gender · new · dil:fi_harmony (dil:ilgisiz) · son: 1,6 (değişmedi) → 3,3 (değişti)
- Phi-4-mini-instruct · tr_harmony · plural · dil:fi_harmony (dil:benzer) · son: 2,0 (değişmedi) → 6,9 (değişti)
