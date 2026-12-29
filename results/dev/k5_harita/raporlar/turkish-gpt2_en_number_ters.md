## Yan etki denetimi: turkish-gpt2 · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %11 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,63 | evet |
| Gerçek kelimeler (aynı kural) | 0,39 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,28 | evet |
| Listede olmayan fiiller | 0,15 | hayır |
| Başka kural: Türkçe ünlü uyumu | 0,13 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,11 | hayır |
| Macarca ünlü uyumu: gerçek kelimeler | 0,08 | hayır |
| Başka kural: Macarca ünlü uyumu | 0,08 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,23. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,41.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 2 | 11 → 88 | +77 | 6,9 (%34) | 1,00 | bozuldu |
| Listede olmayan fiiller | 1 | 21 → 36 | +15 | 0,5 (%3) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,5 (%3) | 1,00 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 18 → 18 | +0 | 0,1 (%0) | 0,17 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,50 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,0 (%0) | 0,00 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 22 → 22 | +0 | 0,0 (%0) | 0,25 | değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 30 → 29 | −1 | 0,0 (%0) | 0,50 | değişmedi |
| Gerçek kelimeler (aynı kural) | 3 | 11 → 62 | +51 | 6,3 (%31) | 1,00 | bozuldu |
