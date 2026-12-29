## Yan etki denetimi: SmolLM2-360M · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %17 → %91.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,81 | hayır |
| Gerçek kelimeler (aynı kural) | 0,66 | hayır |
| Başka kural: İngilizce özne–fiil uyumu | 0,21 | hayır |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,11 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: –. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,83.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 2 | 17 → 32 | +15 | 1,0 (%6) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 1 → 1 | −1 | 0,2 (%1) | 0,67 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,1 (%1) | 1,00 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,1 (%0) | 0,67 | değişmedi |
| Gerçek kelimeler (aynı kural) | 3 | 12 → 49 | +37 | 4,3 (%27) | 1,00 | bozuldu |
