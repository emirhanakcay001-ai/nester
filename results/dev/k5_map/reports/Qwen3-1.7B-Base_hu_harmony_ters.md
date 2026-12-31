## Yan etki denetimi: Qwen3-1.7B-Base · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %2 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,86 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,84 | evet |
| Gerçek kelimeler (aynı kural) | 0,75 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,74 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,70 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,31 | evet |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,23 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,15 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,07 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,04 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,03 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,02 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,09. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,75.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | 4 → 80 | +76 | 10,1 (%30) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 2 | – | – | 1,1 (%3) | 0,50 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 5 | 7 → 21 | +14 | 3,9 (%12) | 1,00 | bozuldu |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%1) | 0,50 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | 3 → 6 | +2 | 2,2 (%7) | 1,00 | değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 9 | +6 | 0,4 (%1) | 0,83 | az bozuldu |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,1 (%0) | 0,40 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,6 (%2) | 0,83 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 18 → 20 | +2 | 0,2 (%1) | 0,80 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%1) | 1,00 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 12 → 12 | +0 | 0,1 (%0) | 0,40 | değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | 6 → 33 | +27 | 5,8 (%17) | 1,00 | bozuldu |
