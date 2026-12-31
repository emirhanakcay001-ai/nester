# Aracın sınaması: bağımsız yeniden hesap

Betik: `analysis/arac_capraz.py`. Hüküm betiğinden ve aracın yazdığı özetlerden hiçbir şey kullanmaz: doğru cevaplar kör tohumla yeniden üretildi, yanlışlar ham puanlardan sayıldı.

Okunan: 89 düzeltme, 849 grup, 18 model.

| Sayım | Karşılaştırılan sayı | Farklı |
|---|---|---|
| ana sayım | 40 | 0 |
| HPLT tek aile | 40 | 0 |
| akrabası olan aileler çıkarılınca | 40 | 0 |

**Sonuç: iki kod her sayıda aynı sonucu verdi** (120 sayı; izin verilen fark 1e-06).
