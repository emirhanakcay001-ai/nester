## Yan etki denetimi: turkish-gpt2-medium · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %16 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,82 | evet |
| Gerçek kelimeler (aynı kural) | 0,45 | evet |
| Başka kural: Macarca ünlü uyumu | 0,08 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,07 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,05 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,04 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,02 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,02 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,04. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,83.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 21 → 99 | +78 | 25,9 (%76) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 2,0 (%6) | 1,00 | kaydı |
| Başka kural: İngilizce özne–fiil uyumu | 3 | 5 → 8 | +3 | 0,2 (%1) | 0,33 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | 0 → 1 | +1 | 0,1 (%0) | 0,00 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 17 → 32 | +15 | 1,3 (%4) | 1,00 | bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 20 → 26 | +6 | 1,0 (%3) | 1,00 | az bozuldu |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 11 | +10 | 6,3 (%19) | 1,00 | bozuldu |
