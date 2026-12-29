## Yan etki denetimi: turkish-gpt2-medium · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %21 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 0,38 | hayır |
| Aynı kuralın diğer biçimleri | 0,35 | hayır |
| Başka kural: Türkçe ünlü uyumu | 0,18 | hayır |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,12 | hayır |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,05 | hayır |
| Başka kural: İngilizce özne–fiil uyumu | 0,05 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,03 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,02 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: –. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,60.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | 20 → 26 | +6 | 0,5 (%2) | 0,67 | az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 3 | 5 → 4 | −1 | 0,2 (%1) | 1,00 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | 0 → 0 | +0 | 0,1 (%0) | 0,67 | değişmedi |
| Başka kural: Türkçe ünlü uyumu | 6 | 20 → 21 | +0 | 0,2 (%1) | 0,83 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,50 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,1 (%0) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | 20 → 41 | +21 | 4,5 (%16) | 0,75 | bozuldu |
