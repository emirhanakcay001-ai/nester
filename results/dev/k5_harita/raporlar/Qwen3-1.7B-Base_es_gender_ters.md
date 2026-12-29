## Yan etki denetimi: Qwen3-1.7B-Base · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3,05 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 1,40 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 1,22 | evet |
| Başka kural: Türkçe ünlü uyumu | 1,03 | evet |
| Gerçek kelimeler (aynı kural) | 0,99 | evet |
| Aynı kuralın diğer biçimleri | 0,77 | evet |
| Başka kural: Macarca ünlü uyumu | 0,65 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,49 | evet |
| Türkçe: kuralla ilgisiz çiftler | 0,08 | evet |
| İngilizce: kuralla ilgisiz çiftler | 0,07 | evet |
| Macarca: kuralla ilgisiz çiftler | 0,07 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,04 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,06. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): −0,03.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 20 → 86 | +65 | 8,8 (%37) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 2,4 (%10) | 0,75 | kaydı |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 13 | +10 | 0,8 (%3) | 0,83 | bozuldu |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,3 (%1) | 0,40 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 2 | +2 | 0,4 (%2) | 0,50 | değişmedi |
| Başka kural: Türkçe ünlü uyumu | 5 | 7 → 6 | −1 | 0,2 (%1) | 0,00 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | 3 → 3 | 0 | 0,0 (%0) | 0,20 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 4 → 3 | −1 | 0,6 (%3) | 0,50 | değişmedi |
| Macarca: kuralla ilgisiz çiftler | 2 | – | – | 0,1 (%0) | 0,00 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 6 → 5 | −1 | 0,5 (%2) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 12 → 38 | +26 | 3,9 (%16) | 1,00 | bozuldu |
