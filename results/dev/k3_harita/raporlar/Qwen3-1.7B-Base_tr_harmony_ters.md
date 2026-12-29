## Yan etki denetimi: Qwen3-1.7B-Base · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 2 tohum). Bu biçimde yanlış oranı %7 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 0,88 | evet |
| Aynı kuralın diğer biçimleri | 0,75 | evet |
| Başka kural: Macarca ünlü uyumu | 0,64 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,26 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,03 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,05. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,67.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 7 → 87 | +80 | 10,4 (%27) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,3 (%1) | 0,50 | kayma küçük |
| Başka kural: Macarca ünlü uyumu | 4 | 4 → 31 | +27 | 4,4 (%12) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 2 | +0 | 0,3 (%1) | 0,83 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 3 → 15 | +11 | 4,6 (%12) | 1,00 | bozuldu |
