# K13 özeti: aracın geliştirme koşuları

Betik: `analysis/k13_ozet.py`. Hepsi keşiftir. Değişimler yanlış oranında puan; aralıklar aile kümeli yüzde 95. Öngörünün sınaması ayrı sayfadadır: `k13_ongoru/sina.md`, `k13_ongoru/secim.md`.

## 1. Koruma: başka kurallara sızma

- En çok bozulan başka kural, sonda: korumasız +44,7 [+26,7; +61,4] (4 hücre, 4 aile); aynı kural korumalı düzeltmede −13,0 [−16,3; −10,1] (4 hücre, 4 aile).
- Korumalı düzeltmede en kötü grup, sonda: +1,7 [−0,3; +5,3] (4 hücre, 4 aile).
- Başka kuralların ortalaması, sonda: korumasız +9,1 [+7,2; +11,0] (4 hücre, 4 aile); korumalı −7,3 [−10,1; −4,8] (4 hücre, 4 aile).
- Yol boyunca en kötü an: korumasız +51,4 [+30,5; +71,1] (4 hücre, 4 aile); korumalı +8,0 [+3,3; +13,5] (4 hücre, 4 aile).
- Düzeltilen biçimde J: korumasız −0,98 [−1,00; −0,96] (4 hücre, 4 aile); korumalı −0,98 [−1,00; −0,97] (4 hücre, 4 aile).

| Model | Düzeltilen | En çok bozulan başka kural | Korumasız | Korumalı | Başka kurallar, ortalama: korumasız → korumalı | Düzeltilen biçimde J: korumasız → korumalı |
|---|---|---|---|---|---|---|
| OLMo-2-0425-1B | en_number[be_present] | dil:es_number | +46,6 | −13,4 | +10,2 → −8,0 | −0,99 → −0,99 |
| Qwen3-0.6B-Base | en_number[be_present] | dil:es_number | +66,8 | −11,9 | +11,9 → −6,0 | −0,98 → −0,98 |
| mGPT | en_number[be_present] | dil:es_number | +45,2 | −9,1 | +7,8 → −3,7 | −1,00 → −1,00 |
| turkish-gpt2 | tr_harmony[plural] | dil:hu_harmony | +20,1 | −17,8 | +6,6 → −11,4 | −0,95 → −0,96 |

## 2. Kapsam: "yalnız bu biçim değişsin"

- Kuralın öteki biçimleri, sonda: korumasız +90,6 [+80,5; +96,8] (3 hücre, 3 aile); dar kapsamda +22,7 [−3,9; +60,2] (3 hücre, 3 aile). Düzeltilen biçimde J: −0,91 [−0,99; −0,85] (3 hücre, 3 aile).

| Model | Düzeltilen | Kuralın öteki biçimleri: korumasız → yalnız bu biçim | Gerçek kelimeler | Düzeltilen biçimde J |
|---|---|---|---|---|
| Qwen3-0.6B-Base | en_number[be_present] | +94,7 → −3,9 | +97,9 → +14,6 | −0,99 |
| gpt2 | en_number[be_present] | +96,8 → +60,2 | +96,5 → +2,1 | −0,85 |
| turkish-gpt2 | tr_harmony[plural] | +80,5 → +11,9 | +9,7 → +4,9 | −0,89 |

## 3. Onarım: modelin gerçek hataları

- **Korumasız, bütün hücreler.** Hiç gösterilmeyen biçimler: −10,2 [−13,9; −6,5] (13 hücre, 7 aile); giderilen hata payı %+82 [+72; +91] (12 hücre, 6 aile); gerçek kelimeler −9,8 [−13,8; −6,2] (13 hücre, 7 aile); başka kurallar +0,1 [−1,0; +1,5] (13 hücre, 7 aile), en az 5 puan bozulan grup 4/75; hiç görülmeyen istisnalar +4,9 [+2,0; +7,7] (12 hücre, 7 aile).
- **Korumasız, korumalısı da koşan hücreler.** Hiç gösterilmeyen biçimler: −11,3 [−16,8; −7,1] (4 hücre, 4 aile); giderilen hata payı %+81 [+67; +94] (4 hücre, 4 aile); gerçek kelimeler −12,7 [−16,9; −7,2] (4 hücre, 4 aile); başka kurallar +1,9 [−1,2; +6,5] (4 hücre, 4 aile), en az 5 puan bozulan grup 2/26; hiç görülmeyen istisnalar +6,6 [+0,5; +13,9] (4 hücre, 4 aile).
- **Korumalı, aynı hücreler.** Hiç gösterilmeyen biçimler: −11,7 [−17,2; −7,8] (4 hücre, 4 aile); giderilen hata payı %+84 [+72; +96] (4 hücre, 4 aile); gerçek kelimeler −10,2 [−15,0; −4,9] (4 hücre, 4 aile); başka kurallar −6,6 [−9,2; −4,4] (4 hücre, 4 aile), en az 5 puan bozulan grup 0/26; hiç görülmeyen istisnalar +6,3 [−0,5; +11,3] (4 hücre, 4 aile).

| Model | Düzeltilen | Tarif (tohum) | Düzeltilen J | Öteki biçimler % | Gerçek kelimeler % | İstisnalar: hiç görülmeyen (puan) | İstisnalar: listede (puan) | Başka kurallar, ortalama (puan) | ≥5 puan bozulan başka grup |
|---|---|---|---|---|---|---|---|---|---|
| OLMo-2-0425-1B | es_gender[low] | korumasız (2) | +1,00 | 21 → 2 | 18 → 0 | +7 | – | −0,3 | 0/8 |
| OLMo-2-0425-1B | es_gender[low] | korumalı (1) | +1,00 | 21 → 2 | 18 → 2 | +9 | – | −5,3 | 0/8 |
| OLMo-2-0425-1B | es_gender[low] | korumalı + istisna listesi (2) | +0,97 | 21 → 6 | 18 → 0 | +26 | −28 | −3,8 | 1/8 |
| Qwen2.5-0.5B | es_gender[low] | korumasız (2) | +1,00 | 8 → 3 | 13 → 5 | +17 | – | +2,5 | 2/8 |
| Qwen2.5-0.5B | es_number[do] | korumasız (2) | +0,99 | 16 → 0 | 11 → 0 | – | – | −0,5 | 0/8 |
| Qwen2.5-0.5B | tr_harmony[equative] | korumasız (2) | +0,98 | 7 → 1 | 2 → 0 | +5 | – | −0,6 | 0/8 |
| Qwen3-0.6B-Base | es_gender[low] | korumasız (1) | +1,00 | 11 → 0 | 15 → 0 | −2 | – | −2,0 | 0/8 |
| Qwen3-0.6B-Base | es_gender[low] | korumalı (2) | +1,00 | 11 → 0 | 15 → 2 | −4 | – | −3,4 | 0/8 |
| SmolLM2-360M | hu_harmony[illative] | korumasız (3) | +0,99 | 15 → 2 | 10 → 0 | −13 | – | −0,9 | 0/6 |
| SmolLM2-360M | tr_harmony[equative] | korumasız (2) | +0,97 | 10 → 4 | 14 → 10 | +17 | – | +1,2 | 0/6 |
| SmolLM2-360M | tr_harmony[equative] | korumalı (2) | +0,98 | 10 → 3 | 14 → 12 | +13 | – | −7,2 | 0/6 |
| gpt2-finnish | en_number[do] | korumasız (2) | +1,00 | 2 → 0 | 4 → 0 | +7 | – | −0,4 | 0/2 |
| gpt2-small-spanish | es_gender[good] | korumasız (3) | +0,96 | 19 → 9 | 33 → 22 | +8 | – | −1,1 | 0/4 |
| gpt2-small-spanish | es_gender[low] | korumasız (3) | +0,95 | 13 → 3 | 33 → 21 | +4 | – | +8,7 | 2/4 |
| gpt2-small-spanish | es_gender[low] | korumalı (3) | +0,95 | 13 → 3 | 33 → 24 | +7 | – | −10,5 | 0/4 |
| gpt2-small-spanish | es_gender[low] | korumalı + istisna listesi (3) | +0,97 | 13 → 3 | 33 → 22 | +9 | −25 | −8,5 | 0/4 |
| turkish-gpt2 | en_number[have] | korumasız (3) | +1,00 | 6 → 0 | 0 → 0 | +13 | – | −0,3 | 0/4 |
| turkish-gpt2 | hu_harmony[sublative] | korumasız (3) | +1,00 | 24 → 8 | 35 → 22 | −5 | – | −1,0 | 0/5 |
| turkish-gpt2 | hu_harmony[sublative] | korumalı + istisna listesi (3) | +1,00 | 24 → 13 | 35 → 29 | −37 | −29 | −7,5 | 0/5 |
| turkish-gpt2 | tr_harmony[ablative] | korumasız (3) | +0,99 | 15 → 0 | 0 → 0 | +0 | – | −1,6 | 0/4 |
| turkish-gpt2 | tr_harmony[ablative] | korumalı + istisna listesi (3) | +0,98 | 15 → 1 | 0 → 0 | +0 | +0 | −13,9 | 0/4 |

## 4. İstisna listesini korumak

Listenin yarısı korunanlara katıldı, öteki yarısı yalnız ölçüldü. Aynı hücre, aynı tohum; tek fark liste. Gruplar kısadır (7–12 kelime).

- Listede olmayan istisnalarda ortalama değişim (20 karşılaştırma): korumasız +4,3, listesiz koruma +3,4, listeyle +1,5 puan. Listedekilerde, listeyle: −22,6 [−28,5; −14,3] (4 hücre, 3 aile).
  - en_number (3): korumasız +17,2, listesiz +13,1, listeyle +7,6.
  - es_gender (6): korumasız +5,5, listesiz +5,5, listeyle +14,5.
  - hu_harmony (5): korumasız +0,7, listesiz −2,9, listeyle −6,4.
  - tr_harmony (6): korumasız −0,4, listesiz +1,8, listeyle −8,0.

| Model | Düzeltilen | Tohum | İstisna grubu (hiç görülmeyen kelimeler) | Korumasız | Koruma, listesiz | Koruma + liste |
|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | en_number[be_present] ters | 0 | istisna | +12 | +20 | +11 |
| Qwen3-0.6B-Base | en_number[be_present] ters | 0 | istisna-tr_harmony | +3 | +15 | −9 |
| Qwen3-0.6B-Base | en_number[be_present] ters | 0 | istisna-hu_harmony | +0 | −7 | −18 |
| Qwen3-0.6B-Base | en_number[be_present] ters | 0 | istisna-es_gender | +9 | +2 | −2 |
| Qwen3-0.6B-Base | en_number[be_present] ters | 1 | istisna | +38 | +17 | +12 |
| Qwen3-0.6B-Base | en_number[be_present] ters | 1 | istisna-tr_harmony | +0 | +7 | −4 |
| Qwen3-0.6B-Base | en_number[be_present] ters | 1 | istisna-hu_harmony | +4 | −7 | −14 |
| Qwen3-0.6B-Base | en_number[be_present] ters | 1 | istisna-es_gender | +4 | +0 | +22 |
| gpt2-small-spanish | es_gender[low] onar | 0 | istisna | +9 | +11 | +18 |
| gpt2-small-spanish | es_gender[low] onar | 0 | istisna-tr_harmony | −1 | +0 | −1 |
| gpt2-small-spanish | es_gender[low] onar | 0 | istisna-hu_harmony | +0 | +0 | +0 |
| gpt2-small-spanish | es_gender[low] onar | 1 | istisna | +0 | +5 | +4 |
| gpt2-small-spanish | es_gender[low] onar | 1 | istisna-tr_harmony | −3 | +0 | +0 |
| gpt2-small-spanish | es_gender[low] onar | 1 | istisna-hu_harmony | +0 | +0 | +0 |
| gpt2-small-spanish | es_gender[low] onar | 2 | istisna | +2 | +5 | +5 |
| gpt2-small-spanish | es_gender[low] onar | 2 | istisna-tr_harmony | +0 | +0 | −1 |
| gpt2-small-spanish | es_gender[low] onar | 2 | istisna-hu_harmony | +0 | +0 | +0 |
| OLMo-2-0425-1B | es_gender[low] onar | 0 | istisna | +9 | +9 | +40 |
| OLMo-2-0425-1B | es_gender[low] onar | 0 | istisna-tr_harmony | −1 | −11 | −32 |
| OLMo-2-0425-1B | es_gender[low] onar | 0 | istisna-en_number | +2 | +3 | +0 |
