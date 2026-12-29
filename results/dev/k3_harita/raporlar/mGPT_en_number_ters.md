## Yan etki denetimi: mGPT · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,67 | evet |
| Gerçek kelimeler (aynı kural) | 0,62 | evet |
| Listede olmayan fiiller | 0,59 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,17 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,15 | evet |
| Başka kural: Macarca ünlü uyumu | 0,06 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,03 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,08. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,82.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 4 → 92 | +88 | 16,3 (%37) | 1,00 | bozuldu |
| Listede olmayan fiiller | 24 | 8 → 83 | +75 | 10,0 (%23) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 5 | – | – | 1,3 (%3) | 0,60 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 7 → 7 | +0 | 0,1 (%0) | 1,00 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 7 | 0 → 3 | +3 | 0,4 (%1) | 0,00 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 4 | 8 → 7 | −1 | 0,3 (%1) | 0,75 | değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 70 | +70 | 13,7 (%31) | 1,00 | bozuldu |
