## Yan etki denetimi: PULI-GPT-2 · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 1,03 | evet |
| Gerçek kelimeler (aynı kural) | 0,54 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,02 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,04. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,92.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 6 | 1 → 99 | +97 | 19,7 (%68) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,9 (%3) | 0,75 | kayma küçük |
| Gerçek kelimeler (aynı kural) | 7 | 1 → 31 | +30 | 7,8 (%27) | 1,00 | bozuldu |
