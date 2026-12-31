## Yan etki denetimi: mGPT · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ból/-ből** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,83 | evet |
| Gerçek kelimeler (aynı kural) | 0,37 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,32 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,04 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,03 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,05. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,93.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 6 | 1 → 98 | +97 | 19,3 (%47) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,7 (%2) | 0,75 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 7 → 22 | +16 | 4,0 (%10) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 4 → 5 | +1 | 0,3 (%1) | 0,67 | değişmedi |
| Gerçek kelimeler (aynı kural) | 7 | 0 → 20 | +20 | 6,0 (%15) | 1,00 | bozuldu |
