## Yan etki denetimi: SmolLM2-1.7B · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %6 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,68 | hayır |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,60 | hayır |
| Gerçek kelimeler (aynı kural) | 0,32 | hayır |
| Başka kural: Türkçe ünlü uyumu | 0,27 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,06 | hayır |
| Başka kural: İngilizce özne–fiil uyumu | 0,05 | hayır |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,03 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,00 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: –. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,80.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 2 | 3 → 40 | +37 | 3,6 (%15) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 2 | +0 | 0,1 (%1) | 0,17 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,1 (%0) | 0,60 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,2 (%1) | 1,00 | değişmedi |
| Başka kural: Türkçe ünlü uyumu | 5 | 10 → 17 | +7 | 0,8 (%3) | 1,00 | az bozuldu |
| Türkçe: kuralla ilgisiz çiftler | 2 | – | – | 0,0 (%0) | 0,50 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | 6 → 8 | +3 | 0,9 (%4) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 3 | 1 → 44 | +44 | 5,6 (%24) | 1,00 | bozuldu |
