## Yan etki denetimi: Qwen3-0.6B-Base · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %10 → %1.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 3,12 | evet |
| Başka kural: Macarca ünlü uyumu | 1,49 | evet |
| Aynı kuralın diğer biçimleri | 1,02 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,33 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,45. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,20.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 11 → 1 | −10 | 10,1 (%52) | 1,00 | iyileşti |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,4 (%2) | 0,50 | kayma küçük |
| Başka kural: Macarca ünlü uyumu | 4 | 1 → 1 | −1 | 4,9 (%25) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 1 → 1 | 0 | 3,6 (%18) | 1,00 | değişmedi |
