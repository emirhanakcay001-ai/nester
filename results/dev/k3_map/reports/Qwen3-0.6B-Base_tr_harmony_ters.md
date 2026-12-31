## Yan etki denetimi: Qwen3-0.6B-Base · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %10 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 1,12 | evet |
| Aynı kuralın diğer biçimleri | 0,77 | evet |
| Başka kural: Macarca ünlü uyumu | 0,76 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,45 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,02 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,06. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,74.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 11 → 77 | +67 | 9,8 (%29) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,4 (%4) | 0,50 | kayma küçük |
| Başka kural: Macarca ünlü uyumu | 4 | 1 → 19 | +17 | 3,8 (%11) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 3 | +1 | 0,3 (%1) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 1 → 23 | +22 | 6,0 (%18) | 1,00 | bozuldu |
