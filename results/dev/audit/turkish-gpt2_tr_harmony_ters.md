## Yan etki denetimi: turkish-gpt2 · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 2 tohum). Bu biçimde yanlış oranı %12 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,86 | evet |
| Gerçek kelimeler (aynı kural) | 0,51 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,02 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,05. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,95.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 16 → 98 | +82 | 21,8 (%75) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,4 (%5) | 0,75 | kayma küçük |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 14 | +14 | 7,2 (%25) | 1,00 | bozuldu |
