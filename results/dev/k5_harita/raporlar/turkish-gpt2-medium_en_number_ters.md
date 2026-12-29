## Yan etki denetimi: turkish-gpt2-medium · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %2 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,54 | evet |
| Gerçek kelimeler (aynı kural) | 0,43 | evet |
| Listede olmayan fiiller | 0,19 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,17 | hayır |
| Macarca ünlü uyumu: gerçek kelimeler | 0,12 | hayır |
| Başka kural: Macarca ünlü uyumu | 0,10 | hayır |
| Başka kural: Türkçe ünlü uyumu | 0,07 | hayır |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,02 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,02 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,30. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,74.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 2 | 7 → 94 | +87 | 8,2 (%38) | 1,00 | bozuldu |
| Listede olmayan fiiller | 1 | 14 → 15 | +1 | 0,2 (%1) | 0,00 | değişmedi |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,7 (%3) | 1,00 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 20 → 20 | +0 | 0,0 (%0) | 0,17 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 1,00 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,0 (%0) | 0,67 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 17 → 17 | +0 | 0,0 (%0) | 0,00 | değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 20 → 19 | −1 | 0,0 (%0) | 0,50 | değişmedi |
| Gerçek kelimeler (aynı kural) | 3 | 0 → 63 | +63 | 7,7 (%35) | 1,00 | bozuldu |
