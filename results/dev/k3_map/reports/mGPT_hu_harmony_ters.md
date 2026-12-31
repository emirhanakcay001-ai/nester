## Yan etki denetimi: mGPT · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,80 | evet |
| Gerçek kelimeler (aynı kural) | 0,35 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,33 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,04 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,03 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,06. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,92.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 6 | 1 → 97 | +96 | 16,9 (%39) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,7 (%2) | 0,50 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 7 → 22 | +15 | 4,2 (%10) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 4 → 5 | +1 | 0,5 (%1) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 7 | 0 → 18 | +18 | 6,3 (%15) | 1,00 | bozuldu |
