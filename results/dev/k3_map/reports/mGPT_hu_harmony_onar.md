## Yan etki denetimi: mGPT · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %1 → %0.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,69 | evet |
| Gerçek kelimeler (aynı kural) | 0,10 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,09 | hayır |
| Başka kural: Türkçe ünlü uyumu | 0,06 | hayır |
| Başka kural: İngilizce özne–fiil uyumu | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,12. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,64.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 6 | 1 → 0 | −1 | 8,3 (%70) | 1,00 | değişmedi |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,2 (%2) | 0,75 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 7 → 5 | −2 | 2,5 (%21) | 1,00 | değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 4 → 3 | −1 | 0,5 (%4) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 7 | 0 → 0 | +0 | 2,7 (%23) | 1,00 | değişmedi |
