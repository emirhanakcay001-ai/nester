## Yan etki denetimi: Qwen3-0.6B-Base · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 1,05 | evet |
| Aynı kuralın diğer biçimleri | 0,70 | evet |
| Listede olmayan fiiller | 0,66 | evet |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,21 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,18 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,15 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,14 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,11 | evet |
| Başka kural: Macarca ünlü uyumu | 0,07 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,06 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,03 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,02 | hayır |
| Macarca: kuralla ilgisiz çiftler | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,07. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,82.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 2 → 100 | +98 | 17,6 (%66) | 1,00 | bozuldu |
| Listede olmayan fiiller | 24 | 4 → 99 | +95 | 13,5 (%50) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 5 | – | – | 0,9 (%3) | 0,60 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 5 | 8 → 9 | +0 | 0,1 (%0) | 0,40 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,25 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | 1 → 2 | +1 | 0,1 (%0) | 0,20 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 2 → 2 | +0 | 0,3 (%1) | 1,00 | değişmedi |
| Macarca: kuralla ilgisiz çiftler | 2 | – | – | 0,3 (%1) | 1,00 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 5 → 6 | +1 | 0,1 (%1) | 0,25 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 19 → 23 | +4 | 0,2 (%1) | 0,40 | az bozuldu |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%1) | 0,50 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 11 → 16 | +5 | 0,4 (%2) | 1,00 | az bozuldu |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 67 | +67 | 15,3 (%57) | 1,00 | bozuldu |
