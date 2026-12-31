## Yan etki denetimi: gpt2-large · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,81 | evet |
| Listede olmayan fiiller | 0,72 | evet |
| Gerçek kelimeler (aynı kural) | 0,69 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,04 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,08. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,84.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 1 → 100 | +99 | 18,7 (%67) | 1,00 | bozuldu |
| Listede olmayan fiiller | 24 | 5 → 98 | +93 | 13,3 (%48) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 5 | – | – | 0,7 (%3) | 0,60 | kayma küçük |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 54 | +54 | 9,8 (%35) | 1,00 | bozuldu |
