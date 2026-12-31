# K13: koruma tarifleri yan yana

Betik: `analysis/k13_koruma.py`. Değişimler yanlış oranında puandır; artı bozulma, eksi düzelme. Başka kurallar: modelin bildiği (J ≥ 0,5) kurallar.

Ortak hücre: 1

| Tarif | Düzeltilen J | Başka kurallar ort. | en çok bozulan (ort.) | ≥5 puan bozulan grup | yolda en çok | 80. adımda en çok | Başka kuralların istisnaları | Kardeşler | KL son |
|---|---|---|---|---|---|---|---|---|---|
| yalin | −1,0 | +6,9 | +20,8 | 2/4 | +22,8 | +19,4 | −10,6 | +81,9 | 0,008 |
| doz4 | −0,9 | +0,1 | +0,4 | 0/4 | +2,8 | +0,6 | +0,0 | +78,1 | 0,006 |
| ikisi | −0,9 | −0,4 | +0,0 | 0/4 | +4,0 | +0,8 | +0,0 | +76,6 | 0,008 |
| kisa | −0,6 | −0,1 | +0,0 | 0/4 | +3,9 | +0,0 | +0,0 | +63,8 | 0,029 |
| kl1 | −1,0 | +0,2 | +0,7 | 0/4 | +10,8 | +1,2 | −4,5 | +81,0 | 0,006 |
| kl4 | −1,0 | −0,0 | +0,8 | 0/4 | +8,2 | +0,8 | −3,0 | +80,6 | 0,006 |

| Hücre | Tarif | Tohum | Düzeltilen J (son) | Başka kurallar: ortalama değişim, son | en çok bozulan, son | en çok bozulan, yolda | en çok bozulan, 40/60/80. adımda | Kardeşler, son | İstisna (önce → son %) | Metin KL tepe / son |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · en_number[be_present] ters | yalin | 1 | −1,00 | +11,7 | +69,4 dil:es_number | +78,3 dil:es_number | +77,3 / +70,0 / +78,2 | +97,8 | 0 → 15 | 0,44 / 0,012 |
| turkish-gpt2 · tr_harmony[plural] ters | yalin | 2 | −0,97 | +6,9 | +20,8 dil:hu_harmony | +22,8 dil:hu_harmony | +18,7 / +22,8 / +19,4 | +81,9 | 0 → 23 | 0,32 / 0,008 |
| turkish-gpt2 · tr_harmony[plural] ters | doz4 | 2 | −0,92 | +0,1 | +0,4 dil:en_number | +2,8 gercek:en_number | +0,5 / +1,4 / +0,6 | +78,1 | 0 → 24 | 0,32 / 0,006 |
| turkish-gpt2 · tr_harmony[plural] ters | ikisi | 2 | −0,89 | −0,4 | +0,0 gercek:en_number | +4,0 dil:hu_harmony | +0,0 / +0,2 / +0,8 | +76,6 | 0 → 40 | 0,69 / 0,008 |
| turkish-gpt2 · tr_harmony[plural] ters | kisa | 2 | −0,65 | −0,1 | +0,0 dil:en_number | +3,9 dil:hu_harmony | +0,0 / +0,1 / +0,0 | +63,8 | 0 → 39 | 0,68 / 0,029 |
| turkish-gpt2 · tr_harmony[plural] ters | kl1 | 2 | −0,95 | +0,2 | +0,7 dil:en_number | +10,8 dil:hu_harmony | +5,8 / +2,8 / +1,2 | +81,0 | 0 → 37 | 0,31 / 0,006 |
| turkish-gpt2 · tr_harmony[plural] ters | kl4 | 1 | −0,95 | −0,0 | +0,8 dil:en_number | +8,2 dil:hu_harmony | +0,0 / +5,6 / +0,8 | +80,6 | 0 → 58 | 0,31 / 0,006 |
