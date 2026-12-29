## Yan etki denetimi: Qwen3-1.7B-Base · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %7 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 0,88 | evet |
| Aynı kuralın diğer biçimleri | 0,75 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,64 | evet |
| Başka kural: Macarca ünlü uyumu | 0,64 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,62 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,26 | evet |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,18 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,12 | evet |
| Macarca: kuralla ilgisiz çiftler | 0,04 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,03 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,02 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,05. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,51.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 7 → 88 | +82 | 11,3 (%32) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,4 (%1) | 0,50 | kayma küçük |
| Başka kural: Macarca ünlü uyumu | 4 | 4 → 40 | +36 | 5,4 (%15) | 1,00 | bozuldu |
| Macarca: kuralla ilgisiz çiftler | 2 | – | – | 0,6 (%2) | 1,00 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 6 → 20 | +13 | 3,3 (%9) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 3 | +0 | 0,2 (%1) | 0,50 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,2 (%0) | 0,80 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,1 (%0) | 0,17 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 18 → 18 | +0 | 0,3 (%1) | 1,00 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,50 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 12 → 12 | +0 | 0,1 (%0) | 0,60 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 3 → 27 | +23 | 6,4 (%18) | 1,00 | bozuldu |
