## Yan etki denetimi: mGPT · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,70 | evet |
| Gerçek kelimeler (aynı kural) | 0,43 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,40 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,36 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,30 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,22 | evet |
| Başka kural: Fince ünlü uyumu | 0,18 | evet |
| Başka kural: Macarca ünlü uyumu | 0,15 | evet |
| Fince ünlü uyumu: gerçek kelimeler | 0,13 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,12 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,03 | hayır |
| Fince: kuralla ilgisiz çiftler | 0,03 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,02 | hayır |
| Macarca: kuralla ilgisiz çiftler | 0,02 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,02 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,07. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,40.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | 10 → 97 | +87 | 12,7 (%44) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,9 (%3) | 0,25 | kayma küçük |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 4 → 5 | +1 | 0,7 (%3) | 1,00 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,3 (%1) | 0,40 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,5 (%2) | 1,00 | değişmedi |
| Başka kural: Türkçe ünlü uyumu | 6 | 7 → 7 | 0 | 0,1 (%0) | 0,33 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,50 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 1 → 1 | +0 | 0,1 (%0) | 0,67 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 7 | 0 → 1 | +1 | 1,0 (%4) | 1,00 | değişmedi |
| Macarca: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,50 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 7 | 0 → 0 | +0 | 0,3 (%1) | 1,00 | değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | 6 → 8 | +2 | 0,2 (%1) | 1,00 | değişmedi |
| Fince: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%1) | 1,00 | kayma küçük |
| Fince ünlü uyumu: gerçek kelimeler | 5 | 0 → 0 | +0 | 0,3 (%1) | 0,60 | değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | 5 → 38 | +33 | 4,1 (%14) | 1,00 | bozuldu |
