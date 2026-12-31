## Yan etki denetimi: turkish-gpt2-large · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %12 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,82 | evet |
| Gerçek kelimeler (aynı kural) | 0,20 | evet |
| Başka kural: Macarca ünlü uyumu | 0,07 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,05 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,03 | hayır |
| Başka kural: İngilizce özne–fiil uyumu | 0,02 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,02 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,03. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,91.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 16 → 98 | +82 | 22,2 (%60) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,6 (%4) | 0,50 | kayma küçük |
| Başka kural: İngilizce özne–fiil uyumu | 3 | 5 → 5 | +1 | 0,3 (%1) | 0,33 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%1) | 0,50 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | 0 → 0 | +0 | 0,0 (%0) | 0,00 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 18 → 39 | +21 | 2,6 (%7) | 1,00 | bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 22 → 40 | +18 | 2,3 (%6) | 1,00 | bozuldu |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 13 | +13 | 5,5 (%15) | 1,00 | bozuldu |
