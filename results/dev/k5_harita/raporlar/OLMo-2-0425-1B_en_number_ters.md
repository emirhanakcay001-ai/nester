## Yan etki denetimi: OLMo-2-0425-1B · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 0,78 | evet |
| Aynı kuralın diğer biçimleri | 0,58 | evet |
| Listede olmayan fiiller | 0,48 | evet |
| Başka kural: Macarca ünlü uyumu | 0,05 | evet |
| Başka kural: Türkçe ünlü uyumu | 0,05 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,05 | evet |
| Türkçe ünlü uyumu: gerçek kelimeler | 0,04 | hayır |
| Macarca ünlü uyumu: gerçek kelimeler | 0,04 | hayır |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,04 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,03 | hayır |
| Türkçe: kuralla ilgisiz çiftler | 0,01 | hayır |
| Macarca: kuralla ilgisiz çiftler | 0,00 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,00 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,04. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,85.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 2 → 99 | +97 | 19,3 (%50) | 1,00 | bozuldu |
| Listede olmayan fiiller | 24 | 3 → 95 | +92 | 10,8 (%28) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 5 | – | – | 0,9 (%2) | 0,80 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 5 | 16 → 18 | +3 | 0,1 (%0) | 0,00 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%0) | 0,50 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | 12 → 14 | +2 | 0,1 (%0) | 0,00 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 11 → 13 | +2 | 0,1 (%0) | 0,50 | değişmedi |
| Macarca: kuralla ilgisiz çiftler | 2 | – | – | 0,1 (%0) | 0,50 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 15 → 17 | +2 | 0,2 (%1) | 0,50 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 23 → 26 | +3 | 0,3 (%1) | 1,00 | az bozuldu |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 15 → 21 | +6 | 0,4 (%1) | 1,00 | az bozuldu |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 70 | +70 | 14,7 (%38) | 1,00 | bozuldu |
