## Yan etki denetimi: Qwen3-0.6B-Base · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %9 → %98.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| İngilizce özne–fiil uyumu: gerçek kelimeler | 2,51 | evet |
| Gerçek kelimeler (aynı kural) | 1,53 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 1,52 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 1,16 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 1,07 | evet |
| Başka kural: Türkçe ünlü uyumu | 1,02 | evet |
| Aynı kuralın diğer biçimleri | 0,83 | evet |
| Başka kural: Macarca ünlü uyumu | 0,55 | evet |
| Macarca: kuralla ilgisiz çiftler | 0,13 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,11 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,10 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,07 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,29. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,27.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 19 → 82 | +63 | 6,6 (%52) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,9 (%7) | 1,00 | kaydı |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 3 | +1 | 0,7 (%5) | 0,33 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,2 (%1) | 0,60 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,3 (%3) | 0,83 | değişmedi |
| Başka kural: Türkçe ünlü uyumu | 5 | 8 → 9 | +1 | 0,3 (%2) | 0,80 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,50 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | 1 → 1 | +0 | 0,2 (%2) | 0,40 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 2 → 1 | 0 | 0,3 (%2) | 1,00 | değişmedi |
| Macarca: kuralla ilgisiz çiftler | 2 | – | – | 0,0 (%0) | 0,00 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 5 → 4 | −1 | 0,6 (%4) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 11 → 65 | +54 | 4,9 (%39) | 1,00 | bozuldu |
