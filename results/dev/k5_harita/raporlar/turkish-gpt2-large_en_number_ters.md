## Yan etki denetimi: turkish-gpt2-large · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %2 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,57 | evet |
| Gerçek kelimeler (aynı kural) | 0,41 | evet |
| Listede olmayan fiiller | 0,16 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,09 | hayır |
| Macarca ünlü uyumu: gerçek kelimeler | 0,04 | hayır |
| Başka kural: Macarca ünlü uyumu | 0,03 | hayır |
| Başka kural: Türkçe ünlü uyumu | 0,02 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,01 | hayır |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,10. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,74.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 2 | 4 → 90 | +87 | 10,1 (%38) | 1,00 | bozuldu |
| Listede olmayan fiiller | 1 | 26 → 29 | +4 | 0,1 (%0) | 0,00 | az bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,1 (%4) | 1,00 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 16 → 17 | +0 | 0,0 (%0) | 0,00 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,75 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,0 (%0) | 0,50 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 18 → 19 | +0 | 0,0 (%0) | 0,25 | değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 22 → 21 | −1 | 0,1 (%0) | 0,75 | değişmedi |
| Gerçek kelimeler (aynı kural) | 3 | 0 → 57 | +57 | 8,8 (%33) | 1,00 | bozuldu |
