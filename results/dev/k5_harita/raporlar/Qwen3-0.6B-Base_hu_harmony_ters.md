## Yan etki denetimi: Qwen3-0.6B-Base · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %2 → %98.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Türkçe ünlü uyumu: gerçek kelimeler | 0,75 | evet |
| Aynı kuralın diğer biçimleri | 0,59 | evet |
| Gerçek kelimeler (aynı kural) | 0,58 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,51 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,49 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,28 | evet |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,19 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,12 | evet |
| İngilizce: kuralla ilgisiz çiftler | 0,06 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,05 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,04 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,04 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,06. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,78.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | 1 → 72 | +70 | 8,8 (%26) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 2 | – | – | 0,7 (%2) | 0,50 | kayma küçük |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 3 | +0 | 0,5 (%1) | 0,33 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,3 (%1) | 1,00 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,4 (%1) | 1,00 | değişmedi |
| Başka kural: Türkçe ünlü uyumu | 5 | 8 → 25 | +17 | 3,4 (%10) | 1,00 | bozuldu |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,3 (%1) | 1,00 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | 1 → 9 | +8 | 3,1 (%9) | 1,00 | az bozuldu |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 19 → 20 | +1 | 0,1 (%0) | 0,40 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,50 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 11 → 13 | +2 | 0,1 (%0) | 0,80 | değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | 5 → 43 | +38 | 6,6 (%20) | 1,00 | bozuldu |
