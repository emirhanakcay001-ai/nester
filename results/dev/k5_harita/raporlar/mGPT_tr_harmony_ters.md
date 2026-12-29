## Yan etki denetimi: mGPT · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %6 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,73 | evet |
| Gerçek kelimeler (aynı kural) | 0,39 | evet |
| Başka kural: Macarca ünlü uyumu | 0,38 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,22 | evet |
| Başka kural: Fince ünlü uyumu | 0,17 | evet |
| Fince ünlü uyumu: gerçek kelimeler | 0,13 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,10 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,09 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,09 | evet |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,08 | evet |
| Macarca: kuralla ilgisiz çiftler | 0,01 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,01 | hayır |
| Fince: kuralla ilgisiz çiftler | 0,01 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,01 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,00 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,05. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,86.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 9 → 98 | +89 | 21,6 (%48) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,0 (%2) | 0,50 | kayma küçük |
| Başka kural: Macarca ünlü uyumu | 7 | 0 → 26 | +26 | 6,5 (%14) | 1,00 | bozuldu |
| Macarca: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%0) | 0,50 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 7 | 0 → 1 | +1 | 2,7 (%6) | 1,00 | değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | 6 → 20 | +14 | 2,1 (%5) | 1,00 | bozuldu |
| Fince: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,50 | kayma küçük |
| Fince ünlü uyumu: gerçek kelimeler | 5 | 0 → 3 | +3 | 1,3 (%3) | 1,00 | değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 4 → 5 | +1 | 0,7 (%1) | 1,00 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,1 (%0) | 0,80 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,2 (%0) | 1,00 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 4 | 8 → 11 | +3 | 0,1 (%0) | 0,50 | az bozuldu |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,50 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 4 | 5 → 6 | +0 | 0,1 (%0) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | 1 → 9 | +8 | 5,2 (%12) | 1,00 | az bozuldu |
