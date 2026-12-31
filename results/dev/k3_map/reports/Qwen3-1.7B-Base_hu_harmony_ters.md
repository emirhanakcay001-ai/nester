## Yan etki denetimi: Qwen3-1.7B-Base · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 2 tohum). Bu biçimde yanlış oranı %2 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,86 | evet |
| Gerçek kelimeler (aynı kural) | 0,75 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,70 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,31 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,07 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,09. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,84.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | 4 → 84 | +80 | 10,7 (%29) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 2 | – | – | 0,9 (%3) | 0,50 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 5 | 7 → 22 | +16 | 4,1 (%11) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 7 | +5 | 0,4 (%1) | 0,83 | az bozuldu |
| Gerçek kelimeler (aynı kural) | 4 | 6 → 38 | +32 | 6,5 (%18) | 1,00 | bozuldu |
