# K13: hangi biçimi öğretmeli?

Betik: `analysis/k13_secim.py`. Yanlış oranı, kuralın bütün biçimlerinin ortalamasıdır (%). Öngörü sıfır adımdadır ve modelin ailesi öngörücüden çıkarılmıştır.

| Model | Kural | Denenen biçim | Önce | Biçim: öngörülen kalan → ölçülen kalan | Öngörünün seçtiği | Pişmanlığı (puan) | En çok yanlış yapılanı seçmenin pişmanlığı | Rastgele seçmenin pişmanlığı |
|---|---|---|---|---|---|---|---|---|
| SmolLM2-360M | tr_harmony | 5 | 11,9 | comitative 0,2 → 4,5; locative 0,7 → 4,2; ablative 0,9 → 2,9; equative 1,0 → 3,6; plural 1,2 → 2,9 | comitative | 1,6 | 0,8 | 0,7 |
| gpt2-small-spanish | es_gender | 5 | 19,4 | new 2,9 → 6,1; complete 3,6 → 7,4; tall 4,0 → 3,2; low 4,0 → 2,9; good 4,1 → 7,3 | new | 3,2 | 0,0 | 2,5 |
| turkish-gpt2 | hu_harmony | 4 | 24,5 | illative 3,8 → 8,9; dative 3,8 → 9,6; inessive 4,4 → 9,1; sublative 5,5 → 6,9 | illative | 2,0 | 2,6 | 1,7 |
| turkish-gpt2 | tr_harmony | 6 | 15,7 | locative 4,0 → 0,5; plural 4,1 → 0,6; plural_dative 4,6 → 0,8; equative 5,0 → 3,0; ablative 5,5 → 0,5; comitative 6,3 → 1,0 | locative | 0,0 | 0,0 | 0,6 |

- 4 seçim, 20 deneme. Ortalama pişmanlık: öngörü 1,7 puan, en çok yanlış yapılan biçim 0,8 puan, rastgele seçim 1,4 puan.
- Kural hangi biçimden öğretilirse öğretilsin düzeldi: ortalama yanlış 17,9 → 4,3; en iyi ve en kötü seçim arasındaki fark ortalama 2,8 puan.
