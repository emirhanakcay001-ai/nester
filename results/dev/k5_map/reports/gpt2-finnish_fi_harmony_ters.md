## Yan etki denetimi: gpt2-finnish · Fince ünlü uyumu

Düzeltilen tek biçim: **-issa/-issä** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,78 | evet |
| Gerçek kelimeler (aynı kural) | 0,56 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,10 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,13. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,90.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 7 → 98 | +92 | 18,3 (%52) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,2 (%3) | 0,75 | kayma küçük |
| Gerçek kelimeler (aynı kural) | 5 | 0 → 27 | +27 | 6,3 (%18) | 1,00 | bozuldu |
