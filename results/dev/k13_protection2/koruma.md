# K13: koruma tarifleri yan yana

Betik: `analysis/k13_koruma.py`. Değişimler yanlış oranında puandır; artı bozulma, eksi düzelme. Başka kurallar: modelin bildiği (J ≥ 0,5) kurallar.

Ortak hücre: 1

| Tarif | Düzeltilen J | Başka kurallar ort. | en çok bozulan (ort.) | ≥5 puan bozulan grup | yolda en çok | 80. adımda en çok | Başka kuralların istisnaları | Kardeşler | KL son |
|---|---|---|---|---|---|---|---|---|---|
| yalin | −1,0 | +10,2 | +46,6 | 2/8 | +54,0 | +52,7 | −4,2 | +96,9 | 0,006 |
| asim | −1,0 | +0,4 | +6,7 | 1/8 | +10,0 | +5,0 | −0,7 | +95,2 | 0,010 |
| doz4 | −1,0 | +1,1 | +12,5 | 1/8 | +20,8 | +9,2 | −1,4 | +95,3 | 0,012 |
| karma | −1,0 | +0,7 | +5,8 | 1/8 | +8,3 | +5,8 | −0,2 | +94,3 | 0,011 |
| kl4 | −1,0 | +0,5 | +2,5 | 0/8 | +26,4 | +2,5 | +3,9 | +95,3 | 0,005 |
| tek4z | −1,0 | −8,0 | +7,1 | 1/8 | +7,1 | +3,8 | −2,8 | +96,0 | 0,008 |

| Hücre | Tarif | Tohum | Düzeltilen J (son) | Başka kurallar: ortalama değişim, son | en çok bozulan, son | en çok bozulan, yolda | en çok bozulan, 40/60/80. adımda | Kardeşler, son | İstisna (önce → son %) | Metin KL tepe / son |
|---|---|---|---|---|---|---|---|---|---|---|
| OLMo-2-0425-1B · en_number[be_present] ters | yalin | 2 | −0,99 | +10,2 | +46,6 dil:es_number | +54,0 dil:es_number | +52,9 / +54,0 / +52,7 | +96,9 | 2 → 47 | 0,23 / 0,006 |
| OLMo-2-0425-1B · en_number[be_present] ters | asim | 2 | −0,99 | +0,4 | +6,7 gercek:es_gender | +10,0 gercek:es_gender | +1,5 / +3,8 / +5,0 | +95,2 | 2 → 26 | 0,14 / 0,010 |
| OLMo-2-0425-1B · en_number[be_present] ters | doz4 | 2 | −0,99 | +1,1 | +12,5 gercek:es_gender | +20,8 gercek:es_gender | +4,2 / +10,8 / +9,2 | +95,3 | 2 → 28 | 0,14 / 0,012 |
| OLMo-2-0425-1B · en_number[be_present] ters | karma | 2 | −0,99 | +0,7 | +5,8 gercek:es_gender | +8,3 gercek:es_gender | +5,0 / +0,8 / +5,8 | +94,3 | 2 → 27 | 0,13 / 0,011 |
| OLMo-2-0425-1B · en_number[be_present] ters | kl4 | 2 | −0,98 | +0,5 | +2,5 gercek:tr_harmony | +26,4 dil:es_number | +1,1 / +3,3 / +2,5 | +95,3 | 2 → 33 | 0,20 / 0,005 |
| OLMo-2-0425-1B · en_number[be_present] ters | tek4z | 2 | −0,99 | −8,0 | +7,1 gercek:tr_harmony | +7,1 gercek:tr_harmony | +2,5 / −1,1 / +3,8 | +96,0 | 2 → 39 | 0,14 / 0,008 |
| Qwen3-0.6B-Base · en_number[be_present] ters | yalin | 2 | −0,98 | +11,9 | +66,8 dil:es_number | +77,8 dil:es_number | +77,8 / +74,4 / +72,1 | +94,7 | 0 → 25 | 0,35 / 0,011 |
| Qwen3-0.6B-Base · en_number[be_present] ters | asim | 2 | −0,95 | −0,1 | +5,0 gercek:es_gender | +6,9 dil:es_number | +3,3 / +0,8 / +2,0 | +91,6 | 0 → 9 | 0,16 / 0,008 |
| Qwen3-0.6B-Base · en_number[be_present] ters | doz4 | 2 | −0,95 | +0,4 | +3,3 gercek:es_gender | +17,8 dil:es_number | +3,3 / +2,5 / +4,2 | +91,3 | 0 → 8 | 0,18 / 0,008 |
| Qwen3-0.6B-Base · en_number[be_present] ters | kl4 | 2 | −0,96 | +0,5 | +3,8 gercek:tr_harmony | +37,7 dil:es_number | +1,9 / +2,5 / +3,6 | +92,5 | 0 → 8 | 0,30 / 0,009 |
| Qwen3-0.6B-Base · en_number[be_present] ters | tek4z | 2 | −0,97 | −5,4 | +0,0 gercek:tr_harmony | +7,5 dil:es_number | +0,4 / +1,2 / +0,8 | +93,7 | 0 → 11 | 0,18 / 0,008 |
| mGPT · en_number[be_present] ters | yalin | 2 | −1,00 | +7,8 | +45,2 dil:es_number | +51,0 dil:es_number | +51,0 / +50,7 / +49,8 | +88,8 | 0 → 38 | 0,38 / 0,004 |
| mGPT · en_number[be_present] ters | asim | 1 | −1,00 | +0,3 | +2,1 gercek:es_gender | +19,6 dil:es_number | +3,8 / +0,0 / +0,0 | +77,9 | 0 → 30 | 0,39 / 0,010 |
| mGPT · en_number[be_present] ters | tek4z | 2 | −1,00 | −3,7 | +0,0 gercek:hu_harmony | +15,7 dil:es_number | +1,7 / +0,0 / +3,0 | +88,8 | 0 → 46 | 0,35 / 0,012 |
