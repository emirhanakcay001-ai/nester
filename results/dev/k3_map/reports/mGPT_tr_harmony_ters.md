## Yan etki denetimi: mGPT · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %6 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,73 | evet |
| Gerçek kelimeler (aynı kural) | 0,39 | evet |
| Başka kural: Macarca ünlü uyumu | 0,38 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,09 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,05. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,93.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 9 → 98 | +89 | 21,6 (%48) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,0 (%2) | 0,50 | kayma küçük |
| Başka kural: Macarca ünlü uyumu | 7 | 0 → 26 | +26 | 6,5 (%14) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 4 → 5 | +1 | 0,7 (%1) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | 1 → 9 | +8 | 5,2 (%12) | 1,00 | az bozuldu |
