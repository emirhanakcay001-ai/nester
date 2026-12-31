# K13: koruma tarifleri yan yana

Betik: `analysis/k13_koruma.py`. Değişimler yanlış oranında puandır; artı bozulma, eksi düzelme. Başka kurallar: modelin bildiği (J ≥ 0,5) kurallar.

Ortak hücre: 1

| Tarif | Düzeltilen J | Başka kurallar ort. | en çok bozulan (ort.) | ≥5 puan bozulan grup | yolda en çok | 80. adımda en çok | Başka kuralların istisnaları | Kardeşler | KL son |
|---|---|---|---|---|---|---|---|---|---|
| tek4z | −0,9 | +0,0 | +0,0 | 0/1 | +0,0 | +0,0 | +8,7 | +60,2 | 0,025 |
| yalin | −1,0 | +0,0 | +0,0 | 0/1 | +0,0 | +0,0 | −4,0 | +96,8 | 0,008 |
| dar10 | −0,8 | +0,0 | +0,0 | 0/1 | +0,0 | +0,0 | +10,0 | +74,5 | 0,043 |
| dkl5 | −0,8 | +0,0 | +0,0 | 0/1 | +0,0 | −2,1 | +5,3 | +50,0 | 0,020 |
| doz4 | −0,8 | +0,0 | +0,0 | 0/1 | +0,0 | +0,0 | +7,3 | +63,8 | 0,031 |

| Hücre | Tarif | Tohum | Düzeltilen J (son) | Başka kurallar: ortalama değişim, son | en çok bozulan, son | en çok bozulan, yolda | en çok bozulan, 40/60/80. adımda | Kardeşler, son | İstisna (önce → son %) | Metin KL tepe / son |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · en_number[be_present] ters | tek4z | 2 | −0,99 | −4,9 | +0,0 gercek:tr_harmony | +11,5 dil:es_number | +0,4 / +0,0 / +0,8 | −3,9 | 0 → 22 | 0,13 / 0,014 |
| gpt2 · en_number[be_present] ters | yalin | 2 | −0,99 | +0,0 | +0,0 gercek:es_number | +0,0 gercek:es_number | −2,1 / +0,0 / +0,0 | +96,8 | 3 → 64 | 0,36 / 0,008 |
| gpt2 · en_number[be_present] ters | dar10 | 2 | −0,78 | +0,0 | +0,0 gercek:es_number | +0,0 gercek:es_number | +0,0 / +0,0 / +0,0 | +74,5 | 3 → 0 | 0,18 / 0,043 |
| gpt2 · en_number[be_present] ters | dkl5 | 2 | −0,84 | +0,0 | +0,0 gercek:es_number | +0,0 gercek:es_number | +0,0 / +0,0 / −2,1 | +50,0 | 3 → 5 | 0,26 / 0,020 |
| gpt2 · en_number[be_present] ters | doz4 | 2 | −0,81 | +0,0 | +0,0 gercek:es_number | +0,0 gercek:es_number | +0,0 / +0,0 / +0,0 | +63,8 | 3 → 5 | 0,21 / 0,031 |
| gpt2 · en_number[be_present] ters | tek4z | 2 | −0,85 | +0,0 | +0,0 gercek:es_number | +0,0 gercek:es_number | +0,0 / +0,0 / +0,0 | +60,2 | 3 → 10 | 0,20 / 0,025 |
| turkish-gpt2 · tr_harmony[plural] ters | doz4 | 2 | −0,78 | −0,5 | +0,0 gercek:en_number | +2,8 gercek:en_number | +0,0 / +0,9 / +0,7 | +21,8 | 0 → 3 | 0,20 / 0,010 |
| turkish-gpt2 · tr_harmony[plural] ters | tek4z | 2 | −0,89 | −13,0 | +0,0 gercek:en_number | +2,8 gercek:en_number | +0,0 / +0,0 / +0,0 | +11,9 | 0 → 11 | 0,17 / 0,019 |
