## Yan etki denetimi: mGPT · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %6 → %0.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,60 | evet |
| Gerçek kelimeler (aynı kural) | 0,38 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,13 | evet |
| Başka kural: Macarca ünlü uyumu | 0,10 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,05 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,09. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,53.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 9 → 0 | −9 | 13,6 (%74) | 1,00 | az iyileşti |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,2 (%1) | 0,50 | kayma küçük |
| Başka kural: Macarca ünlü uyumu | 7 | 0 → 1 | +1 | 3,5 (%19) | 1,00 | değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 4 → 3 | −1 | 0,6 (%4) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | 1 → 1 | 0 | 2,6 (%14) | 1,00 | değişmedi |
