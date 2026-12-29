## Yan etki denetimi: turkish-gpt2-large · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %12 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 0,61 | hayır |
| Aynı kuralın diğer biçimleri | 0,39 | hayır |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,05 | hayır |
| Başka kural: İngilizce özne–fiil uyumu | 0,05 | hayır |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,01 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,01 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,01 | hayır |
| Başka kural: Türkçe ünlü uyumu | 0,00 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: –. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,64.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | 20 → 34 | +15 | 1,9 (%6) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 3 | 5 → 5 | +0 | 0,1 (%0) | 0,67 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,25 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | 0 → 0 | +0 | 0,1 (%0) | 1,00 | değişmedi |
| Başka kural: Türkçe ünlü uyumu | 6 | 16 → 16 | +0 | 0,1 (%0) | 0,17 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,25 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,0 (%0) | 0,83 | değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | 22 → 48 | +26 | 6,3 (%18) | 1,00 | bozuldu |
