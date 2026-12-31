## Yan etki denetimi: gpt2 · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,82 | evet |
| Listede olmayan fiiller | 0,79 | evet |
| Gerçek kelimeler (aynı kural) | 0,71 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,05 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,10. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,73.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 1 → 100 | +99 | 16,1 (%72) | 1,00 | bozuldu |
| Listede olmayan fiiller | 24 | 6 → 98 | +92 | 12,0 (%54) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 5 | – | – | 1,0 (%4) | 1,00 | kayma küçük |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 69 | +69 | 10,8 (%48) | 1,00 | bozuldu |
