## Yan etki denetimi: turkish-gpt2 · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %12 → %0.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,86 | evet |
| Gerçek kelimeler (aynı kural) | 0,19 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,06 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,24. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,87.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 16 → 0 | −16 | 11,8 (%90) | 1,00 | iyileşti |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,3 (%2) | 0,50 | kayma küçük |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 0 | +0 | 1,7 (%13) | 1,00 | değişmedi |
