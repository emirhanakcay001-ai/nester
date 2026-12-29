## Yan etki denetimi: gpt2-small-spanish · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %3 → %93.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,71 | evet |
| Gerçek kelimeler (aynı kural) | 0,55 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,09 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,61. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,71.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 22 → 58 | +36 | 3,7 (%34) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,5 (%5) | 0,50 | kayma küçük |
| Gerçek kelimeler (aynı kural) | 5 | 32 → 45 | +13 | 1,1 (%10) | 1,00 | bozuldu |
