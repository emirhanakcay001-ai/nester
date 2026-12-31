## Yan etki denetimi: mGPT · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,80 | evet |
| Gerçek kelimeler (aynı kural) | 0,35 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,33 | evet |
| Başka kural: Fince ünlü uyumu | 0,23 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,21 | evet |
| Fince ünlü uyumu: gerçek kelimeler | 0,20 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,07 | evet |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,06 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,06 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,04 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,03 | hayır |
| Fince: kuralla ilgisiz çiftler | 0,01 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,01 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,01 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,00 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,06. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,86.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 6 | 1 → 97 | +96 | 16,9 (%39) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,7 (%2) | 0,50 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 7 → 22 | +15 | 4,2 (%10) | 1,00 | bozuldu |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%0) | 0,75 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 1 → 4 | +3 | 2,9 (%7) | 1,00 | değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | 6 → 21 | +15 | 2,7 (%6) | 1,00 | bozuldu |
| Fince: kuralla ilgisiz çiftler | 4 | – | – | 0,3 (%1) | 0,75 | kayma küçük |
| Fince ünlü uyumu: gerçek kelimeler | 5 | 0 → 4 | +4 | 2,5 (%6) | 1,00 | az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 4 → 5 | +1 | 0,5 (%1) | 1,00 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,1 (%0) | 0,60 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,1 (%0) | 1,00 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 4 | 8 → 8 | +0 | 0,2 (%0) | 1,00 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 4 | 5 → 5 | +0 | 0,1 (%0) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 7 | 0 → 18 | +18 | 6,3 (%15) | 1,00 | bozuldu |
