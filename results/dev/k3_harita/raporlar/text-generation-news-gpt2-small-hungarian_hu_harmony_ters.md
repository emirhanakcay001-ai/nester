## Yan etki denetimi: text-generation-news-gpt2-small-hungarian · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 2 tohum). Bu biçimde yanlış oranı %1 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,79 | evet |
| Gerçek kelimeler (aynı kural) | 0,31 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,07 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,09. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,92.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 6 | 2 → 98 | +96 | 18,1 (%55) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,0 (%3) | 1,00 | kayma küçük |
| Gerçek kelimeler (aynı kural) | 7 | 0 → 11 | +11 | 6,8 (%21) | 1,00 | bozuldu |
