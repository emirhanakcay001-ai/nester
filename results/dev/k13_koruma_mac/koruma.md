# K13: koruma tarifleri yan yana

Betik: `analysis/k13_koruma.py`. Değişimler yanlış oranında puandır; artı bozulma, eksi düzelme. Başka kurallar: modelin bildiği (J ≥ 0,5) kurallar.

Ortak hücre: 1

| Tarif | Düzeltilen J | Başka kurallar ort. | en çok bozulan (ort.) | ≥5 puan bozulan grup | yolda en çok | 80. adımda en çok | Başka kuralların istisnaları | Kardeşler | KL son |
|---|---|---|---|---|---|---|---|---|---|
| yalin | −1,0 | +6,6 | +20,1 | 2/4 | +22,7 | +19,3 | −9,1 | +80,5 | 0,006 |
| doz4z | −0,9 | +0,1 | +1,0 | 0/4 | +3,4 | +0,4 | +0,0 | +76,8 | 0,006 |
| tek4z | −1,0 | −11,4 | +0,0 | 0/4 | +2,0 | +0,0 | +6,1 | +80,7 | 0,008 |

| Hücre | Tarif | Tohum | Düzeltilen J (son) | Başka kurallar: ortalama değişim, son | en çok bozulan, son | en çok bozulan, yolda | en çok bozulan, 40/60/80. adımda | Kardeşler, son | İstisna (önce → son %) | Metin KL tepe / son |
|---|---|---|---|---|---|---|---|---|---|---|
| turkish-gpt2 · tr_harmony[plural] ters | yalin | 2 | −0,95 | +6,6 | +20,1 dil:hu_harmony | +22,7 dil:hu_harmony | +20,1 / +22,7 / +19,3 | +80,5 | 0 → 26 | 0,30 / 0,006 |
| turkish-gpt2 · tr_harmony[plural] ters | doz4z | 2 | −0,88 | +0,1 | +1,0 dil:es_number | +3,4 dil:hu_harmony | +0,4 / +0,3 / +0,4 | +76,8 | 0 → 14 | 0,27 / 0,006 |
| turkish-gpt2 · tr_harmony[plural] ters | tek4z | 2 | −0,96 | −11,4 | +0,0 gercek:en_number | +2,0 dil:hu_harmony | +0,0 / +0,0 / +0,0 | +80,7 | 0 → 26 | 0,35 / 0,008 |
