## Yan etki denetimi: SmolLM2-1.7B · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 1,15 | evet |
| Aynı kuralın diğer biçimleri | 0,71 | evet |
| Listede olmayan fiiller | 0,58 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,08 | hayır |
| Başka kural: Türkçe ünlü uyumu | 0,06 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,05 | hayır |
| Başka kural: Macarca ünlü uyumu | 0,03 | hayır |
| Macarca ünlü uyumu: gerçek kelimeler | 0,02 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,02 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,08. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,90.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 2 → 99 | +97 | 19,3 (%57) | 1,00 | bozuldu |
| Listede olmayan fiiller | 24 | 4 → 97 | +92 | 11,8 (%35) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 5 | – | – | 0,7 (%2) | 0,80 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 5 | 10 → 10 | 0 | 0,1 (%0) | 0,60 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 2 | – | – | 0,1 (%0) | 0,50 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | 6 → 7 | +1 | 0,3 (%1) | 1,00 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 3 | 4 → 6 | +2 | 0,1 (%0) | 0,33 | değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 3 | 1 → 3 | +3 | 0,4 (%1) | 0,67 | değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 72 | +72 | 13,1 (%38) | 1,00 | bozuldu |
