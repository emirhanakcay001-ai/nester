## Yan etki denetimi: SmolLM2-1.7B · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %10 → %95.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Başka kural: Macarca ünlü uyumu | 0,82 | evet |
| Gerçek kelimeler (aynı kural) | 0,75 | evet |
| Aynı kuralın diğer biçimleri | 0,73 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,39 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,19 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,12 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,04 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,02 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,06. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,78.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 12 → 45 | +33 | 3,6 (%19) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 2 | – | – | 0,3 (%1) | 0,50 | kayma küçük |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 2 | +0 | 0,2 (%1) | 1,00 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,1 (%0) | 0,60 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,0 (%0) | 0,33 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 3 | 4 → 14 | +10 | 1,1 (%6) | 1,00 | az bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 3 | 1 → 3 | +3 | 0,5 (%3) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 6 → 15 | +9 | 1,9 (%10) | 1,00 | az bozuldu |
