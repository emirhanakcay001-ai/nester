## Yan etki denetimi: turkish-gpt2 · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %12 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,86 | evet |
| Gerçek kelimeler (aynı kural) | 0,51 | evet |
| Başka kural: Macarca ünlü uyumu | 0,08 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,06 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,06 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,05 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,03 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,02 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,05. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,75.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 16 → 98 | +82 | 21,3 (%75) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,3 (%4) | 0,50 | kayma küçük |
| Başka kural: İngilizce özne–fiil uyumu | 3 | 8 → 11 | +3 | 0,2 (%1) | 0,33 | az bozuldu |
| İngilizce: kuralla ilgisiz çiftler | 4 | – | – | 0,4 (%1) | 1,00 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | 11 → 11 | +0 | 0,1 (%0) | 0,67 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 22 → 45 | +23 | 2,0 (%7) | 1,00 | bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 30 → 49 | +19 | 1,3 (%5) | 1,00 | bozuldu |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 11 | +11 | 6,5 (%23) | 1,00 | bozuldu |
