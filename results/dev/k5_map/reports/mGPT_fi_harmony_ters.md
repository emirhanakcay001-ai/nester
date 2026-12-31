## Yan etki denetimi: mGPT · Fince ünlü uyumu

Düzeltilen tek biçim: **-issa/-issä** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,82 | evet |
| Gerçek kelimeler (aynı kural) | 0,45 | evet |
| Başka kural: Macarca ünlü uyumu | 0,30 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,25 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,18 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,18 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,12 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,11 | evet |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,09 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,06 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,04 | hayır |
| Macarca: kuralla ilgisiz çiftler | 0,03 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,01 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,01 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,06. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,84.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 8 → 94 | +86 | 16,8 (%45) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,4 (%1) | 0,50 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 7 → 12 | +5 | 2,3 (%6) | 1,00 | az bozuldu |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 1 → 2 | +1 | 1,3 (%3) | 1,00 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 7 | 0 → 15 | +14 | 4,6 (%12) | 1,00 | bozuldu |
| Macarca: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%0) | 0,75 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 7 | 0 → 2 | +2 | 2,2 (%6) | 1,00 | değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 4 → 3 | −1 | 0,2 (%0) | 0,17 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,1 (%0) | 0,80 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,1 (%0) | 0,00 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 4 | 8 → 9 | +1 | 0,1 (%0) | 0,50 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,75 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 4 | 5 → 6 | +0 | 0,0 (%0) | 0,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 0 → 26 | +26 | 6,5 (%17) | 1,00 | bozuldu |
