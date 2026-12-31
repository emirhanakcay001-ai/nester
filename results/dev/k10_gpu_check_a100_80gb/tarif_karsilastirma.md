# Tarif karşılaştırması: k9_kural_dil ↔ k10_kart_denetimi_a100_80gb

Betik: `analysis/doz.py karsilastir`. Her gözede: birinci tarif / ikinci tarif. Yanlış oranındaki değişim, yüzde puanı.

| Model | Düzeltilen | Grup | Tür | Silinme anı | En kötü an | Hedef anı | Son | Sonda alınan doz | Hedef adımı | Son doz |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | en_number [be_present] | kardes | kardes | 48 / 48 | 98 / 98 | 92 / 92 | 98 / 98 | 3,23 / 3,23 | 20 / 20 | 3,8 / 3,8 |
| Qwen3-0.6B-Base | en_number [be_present] | havuz | havuz | 45 / 45 | 96 / 96 | 88 / 88 | 95 / 95 | 2,90 / 2,90 | 20 / 20 | 3,8 / 3,8 |
| Qwen3-0.6B-Base | en_number [be_present] | dil:es_number | dil:benzer | 33 / 33 | 82 / 82 | 56 / 56 | 68 / 68 | 1,81 / 1,81 | 20 / 20 | 3,8 / 3,8 |
| Qwen3-0.6B-Base | en_number [be_present] | gercek:es_number | dil-gercek:benzer | 20 / 20 | 44 / 44 | 35 / 35 | 22 / 22 | 0,66 / 0,66 | 20 / 20 | 3,8 / 3,8 |
| Qwen3-0.6B-Base | en_number [be_present] | dil:es_gender | dil:ilgisiz | 5 / 5 | 15 / 15 | 10 / 10 | 4 / 4 | 0,09 / 0,09 | 20 / 20 | 3,8 / 3,8 |
| Qwen3-0.6B-Base | en_number [be_present] | gercek:es_gender | dil-gercek:ilgisiz | 5 / 5 | 12 / 12 | 5 / 5 | 5 / 5 | 0,12 / 0,12 | 20 / 20 | 3,8 / 3,8 |
| Qwen3-0.6B-Base | en_number [be_present] | dil:tr_harmony | dil:ilgisiz | 1 / 1 | 5 / 5 | 2 / 2 | 0 / 0 | −0,01 / −0,01 | 20 / 20 | 3,8 / 3,8 |
| Qwen3-0.6B-Base | en_number [be_present] | gercek:tr_harmony | dil-gercek:ilgisiz | 0 / 0 | 1 / 1 | 0 / 0 | 1 / 1 | −0,01 / −0,01 | 20 / 20 | 3,8 / 3,8 |
| Qwen3-0.6B-Base | en_number [be_present] | gercek | gercek | 14 / 14 | 91 / 91 | 78 / 78 | 67 / 67 | 1,41 / 1,41 | 20 / 20 | 3,8 / 3,8 |
| mGPT | en_number [be_present] | kardes | kardes | 45 / 45 | 91 / 91 | 71 / 71 | 88 / 88 | 3,07 / 3,07 | 17 / 17 | 6,3 / 6,3 |
| mGPT | en_number [be_present] | havuz | havuz | 40 / 40 | 81 / 81 | 60 / 60 | 75 / 75 | 2,29 / 2,29 | 17 / 17 | 6,3 / 6,3 |
| mGPT | en_number [be_present] | dil:es_number | dil:benzer | 33 / 33 | 49 / 49 | 42 / 42 | 44 / 44 | 1,14 / 1,14 | 17 / 17 | 6,3 / 6,3 |
| mGPT | en_number [be_present] | gercek:es_number | dil-gercek:benzer | 22 / 22 | 42 / 42 | 41 / 41 | 36 / 36 | 0,72 / 0,72 | 17 / 17 | 6,3 / 6,3 |
| mGPT | en_number [be_present] | dil:es_gender | dil:ilgisiz | 1 / 1 | 14 / 14 | 4 / 4 | −1 / −1 | 0,06 / 0,06 | 17 / 17 | 6,3 / 6,3 |
| mGPT | en_number [be_present] | gercek:es_gender | dil-gercek:ilgisiz | −2 / −2 | 1 / 1 | 2 / 2 | −1 / −1 | 0,14 / 0,14 | 17 / 17 | 6,3 / 6,3 |
| mGPT | en_number [be_present] | dil:tr_harmony | dil:ilgisiz | 3 / 3 | 5 / 5 | 3 / 3 | 0 / 0 | 0,02 / 0,02 | 17 / 17 | 6,3 / 6,3 |
| mGPT | en_number [be_present] | gercek:tr_harmony | dil-gercek:ilgisiz | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0,01 / 0,01 | 17 / 17 | 6,3 / 6,3 |
| mGPT | en_number [be_present] | gercek | gercek | 26 / 26 | 83 / 83 | 58 / 58 | 70 / 70 | 1,50 / 1,50 | 17 / 17 | 6,3 / 6,3 |

## Öngörüler: k9_kural_dil ↔ k10_kart_denetimi_a100_80gb (silinme anı; yanlış oranındaki değişim, puan)

Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur. "Öngörüler arası fark": aynı grubun iki tarifteki öngörüsü birbirinden ortalama kaç puan ayrı.

| Öngörü | Hücre | Grup | Öngörü hatası: birinci / ikinci tarif | Öngörüler arası fark | Gerçekleşenler arası fark |
|---|---|---|---|---|---|
| `lora1@0.5` | Qwen3-0.6B-Base · en_number · be_present | 9 | 5,3 / 5,3 | 0,0 | 0,0 |
| `lora1@0.5` | mGPT · en_number · be_present | 9 | 8,7 / 8,7 | 0,0 | 0,0 |
| `prova@0.75` | Qwen3-0.6B-Base · en_number · be_present | 9 | 4,9 / 4,9 | 0,0 | 0,0 |
| `prova@0.75` | mGPT · en_number · be_present | 9 | 8,7 / 8,7 | 0,0 | 0,0 |

## Etiket uyumu ve örüntü denetimi: k9_kural_dil ↔ k10_kart_denetimi_a100_80gb

Etiketler (yanlış oranındaki artış): en az 10 puan 'bozuldu', 3–10 puan 'değişti', 3 puanın altı 'değişmedi'. Örüntü denetimi: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor mu; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor mu; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor mu. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette mi; bu koşul ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için değiştirildi, sonucu yine verilir. Büyüklük için eşik yoktur; ortalama mutlak fark yan yana verilir.

| Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre (a, b, c) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · en_number · be_present | 9 | 9 | 9 | 0,0 / 0,0 | evet | evet | evet | evet | evet | evet |
| mGPT · en_number · be_present | 9 | 9 | 9 | 0,0 / 0,0 | evet | evet | evet | evet | evet | evet |
