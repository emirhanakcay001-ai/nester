## Yan etki denetimi: turkish-gpt2 · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %22 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,52 | hayır |
| Başka kural: Türkçe ünlü uyumu | 0,30 | hayır |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,29 | hayır |
| Gerçek kelimeler (aynı kural) | 0,18 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,17 | hayır |
| Başka kural: İngilizce özne–fiil uyumu | 0,17 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,05 | hayır |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,03 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: –. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,31.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | 23 → 42 | +19 | 1,1 (%4) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 3 | 8 → 11 | +3 | 0,5 (%2) | 1,00 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%1) | 0,75 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | 11 → 13 | +2 | 0,2 (%1) | 1,00 | değişmedi |
| Başka kural: Türkçe ünlü uyumu | 6 | 18 → 20 | +2 | 0,4 (%1) | 1,00 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,50 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,1 (%0) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | 30 → 52 | +22 | 4,1 (%15) | 1,00 | bozuldu |
