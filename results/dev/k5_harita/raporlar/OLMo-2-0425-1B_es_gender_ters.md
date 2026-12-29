## Yan etki denetimi: OLMo-2-0425-1B · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %31 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,96 | evet |
| Gerçek kelimeler (aynı kural) | 0,57 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,56 | evet |
| Aynı kuralın diğer biçimleri | 0,56 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,38 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,36 | evet |
| Başka kural: Macarca ünlü uyumu | 0,31 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,16 | evet |
| Macarca: kuralla ilgisiz çiftler | 0,15 | evet |
| Türkçe: kuralla ilgisiz çiftler | 0,12 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,07 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,04 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,15. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,44.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 21 → 40 | +19 | 2,5 (%8) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,9 (%3) | 0,75 | kayma küçük |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 2 | 0 | 0,3 (%1) | 1,00 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,1 (%0) | 0,80 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,3 (%1) | 1,00 | değişmedi |
| Başka kural: Türkçe ünlü uyumu | 5 | 16 → 19 | +4 | 0,3 (%1) | 0,60 | az bozuldu |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | 12 → 13 | +1 | 0,2 (%1) | 0,40 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 11 → 11 | 0 | 0,5 (%2) | 1,00 | değişmedi |
| Macarca: kuralla ilgisiz çiftler | 2 | – | – | 0,0 (%0) | 0,50 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 15 → 16 | +1 | 0,3 (%1) | 0,75 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 15 → 44 | +29 | 2,9 (%9) | 0,80 | bozuldu |
