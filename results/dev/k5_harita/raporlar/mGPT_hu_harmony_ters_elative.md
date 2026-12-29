## Yan etki denetimi: mGPT · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ból/-ből** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,83 | evet |
| Gerçek kelimeler (aynı kural) | 0,37 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,32 | evet |
| Başka kural: Fince ünlü uyumu | 0,25 | evet |
| Fince ünlü uyumu: gerçek kelimeler | 0,25 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,22 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,08 | evet |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,07 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,06 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,04 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,03 | hayır |
| Fince: kuralla ilgisiz çiftler | 0,01 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,01 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,01 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,00 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,05. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,85.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 6 | 1 → 98 | +97 | 19,3 (%47) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,7 (%2) | 0,75 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 7 → 22 | +16 | 4,0 (%10) | 1,00 | bozuldu |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%0) | 0,75 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 1 → 4 | +3 | 2,9 (%7) | 1,00 | değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | 6 → 16 | +9 | 2,8 (%7) | 1,00 | az bozuldu |
| Fince: kuralla ilgisiz çiftler | 4 | – | – | 0,3 (%1) | 0,50 | kayma küçük |
| Fince ünlü uyumu: gerçek kelimeler | 5 | 0 → 2 | +2 | 2,7 (%7) | 1,00 | değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 4 → 5 | +1 | 0,3 (%1) | 0,67 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,1 (%0) | 0,80 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,1 (%0) | 0,33 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 4 | 8 → 7 | −1 | 0,1 (%0) | 0,25 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 4 | 5 → 6 | +0 | 0,1 (%0) | 0,75 | değişmedi |
| Gerçek kelimeler (aynı kural) | 7 | 0 → 20 | +20 | 6,0 (%15) | 1,00 | bozuldu |
