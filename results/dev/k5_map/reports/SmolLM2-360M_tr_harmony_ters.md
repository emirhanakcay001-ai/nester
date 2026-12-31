## Yan etki denetimi: SmolLM2-360M · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %10 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 0,98 | evet |
| Aynı kuralın diğer biçimleri | 0,75 | evet |
| Başka kural: Macarca ünlü uyumu | 0,66 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,58 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,31 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,24 | hayır |
| Başka kural: İngilizce özne–fiil uyumu | 0,10 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,03 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,27. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,85.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 12 → 68 | +56 | 5,1 (%25) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 2 | – | – | 0,6 (%3) | 0,50 | kayma küçük |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 1 → 1 | +0 | 0,1 (%1) | 0,83 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,1 (%0) | 0,80 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,1 (%0) | 0,83 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 3 | 16 → 28 | +11 | 0,7 (%4) | 1,00 | bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 3 | 12 → 22 | +9 | 0,8 (%4) | 1,00 | az bozuldu |
| Gerçek kelimeler (aynı kural) | 5 | 14 → 29 | +15 | 2,8 (%13) | 1,00 | bozuldu |
