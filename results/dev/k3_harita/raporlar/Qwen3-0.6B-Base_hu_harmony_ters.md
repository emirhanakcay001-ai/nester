## Yan etki denetimi: Qwen3-0.6B-Base · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %2 → %98.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,59 | evet |
| Gerçek kelimeler (aynı kural) | 0,58 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,49 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,26 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,05 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,06. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,88.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | 1 → 72 | +70 | 8,8 (%26) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 2 | – | – | 0,7 (%2) | 0,50 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 5 | 11 → 26 | +15 | 3,2 (%10) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 2 | +0 | 0,5 (%2) | 0,33 | değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | 5 → 43 | +38 | 6,6 (%20) | 1,00 | bozuldu |
