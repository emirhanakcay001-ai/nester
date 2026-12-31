## Yan etki denetimi: Qwen3-1.7B-Base · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 1,51 | evet |
| Aynı kuralın diğer biçimleri | 0,70 | evet |
| Listede olmayan fiiller | 0,62 | evet |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,30 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,22 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,13 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,08 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,07 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,04 | hayır |
| Macarca: kuralla ilgisiz çiftler | 0,03 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,01 | hayır |
| Başka kural: Macarca ünlü uyumu | 0,01 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,08. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,83.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 2 → 98 | +96 | 19,6 (%55) | 1,00 | bozuldu |
| Listede olmayan fiiller | 24 | 4 → 89 | +85 | 12,6 (%36) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 5 | – | – | 0,9 (%3) | 0,60 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 5 | 7 → 7 | +0 | 0,7 (%2) | 1,00 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | 3 → 3 | +0 | 0,2 (%1) | 1,00 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 4 → 4 | 0 | 0,2 (%1) | 0,00 | değişmedi |
| Macarca: kuralla ilgisiz çiftler | 2 | – | – | 0,1 (%0) | 0,50 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 6 → 9 | +2 | 0,2 (%1) | 0,25 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 18 → 19 | +2 | 0,2 (%1) | 0,60 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%1) | 0,50 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 12 → 12 | +1 | 0,2 (%1) | 0,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 73 | +73 | 16,3 (%46) | 1,00 | bozuldu |
