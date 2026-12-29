## Yan etki denetimi: SmolLM2-360M · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 1,26 | evet |
| Aynı kuralın diğer biçimleri | 0,72 | evet |
| Listede olmayan fiiller | 0,60 | evet |
| Başka kural: Macarca ünlü uyumu | 0,06 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,05 | hayır |
| Macarca ünlü uyumu: gerçek kelimeler | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,10. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,91.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 2 → 100 | +98 | 18,1 (%67) | 1,00 | bozuldu |
| Listede olmayan fiiller | 24 | 3 → 100 | +96 | 13,0 (%48) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 5 | – | – | 1,0 (%4) | 1,00 | kayma küçük |
| Başka kural: Macarca ünlü uyumu | 3 | 16 → 20 | +3 | 0,0 (%0) | 0,33 | az bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 3 | 12 → 12 | +0 | 0,1 (%0) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 86 | +86 | 15,7 (%58) | 1,00 | bozuldu |
