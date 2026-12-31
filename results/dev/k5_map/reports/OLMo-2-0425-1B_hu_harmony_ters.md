## Yan etki denetimi: OLMo-2-0425-1B · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %16 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,78 | evet |
| Gerçek kelimeler (aynı kural) | 0,54 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,30 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,26 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,05 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,03 | evet |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,02 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,02 | evet |
| Türkçe: kuralla ilgisiz çiftler | 0,02 | evet |
| İngilizce: kuralla ilgisiz çiftler | 0,01 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,01 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,00 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,01. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,69.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | 9 → 34 | +25 | 3,0 (%10) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 2 | – | – | 0,7 (%2) | 0,50 | kayma küçük |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 1 | 0 | 0,1 (%0) | 0,83 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,1 (%0) | 1,00 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,0 (%0) | 0,33 | değişmedi |
| Başka kural: Türkçe ünlü uyumu | 5 | 16 → 18 | +3 | 0,5 (%2) | 0,80 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,25 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | 12 → 14 | +2 | 0,5 (%2) | 0,60 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 23 → 22 | −1 | 0,1 (%0) | 0,80 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,75 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 15 → 15 | 0 | 0,0 (%0) | 0,20 | değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | 15 → 40 | +25 | 3,6 (%12) | 1,00 | bozuldu |
