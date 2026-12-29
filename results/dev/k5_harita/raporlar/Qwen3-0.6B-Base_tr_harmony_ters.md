## Yan etki denetimi: Qwen3-0.6B-Base · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %10 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Gerçek kelimeler (aynı kural) | 1,12 | evet |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,80 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,77 | evet |
| Aynı kuralın diğer biçimleri | 0,77 | evet |
| Başka kural: Macarca ünlü uyumu | 0,69 | evet |
| Başka kural: İngilizce özne–fiil uyumu | 0,45 | evet |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,21 | evet |
| Başka kural: İspanyolca cinsiyet uyumu | 0,14 | evet |
| İngilizce: kuralla ilgisiz çiftler | 0,04 | hayır |
| Macarca: kuralla ilgisiz çiftler | 0,03 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,02 | hayır |
| Kuralla ilgisiz çiftler (aynı dil) | 0,02 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,06. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,57.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 11 → 77 | +67 | 9,8 (%29) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,4 (%4) | 0,50 | kayma küçük |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 3 | +1 | 0,2 (%1) | 0,50 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,2 (%0) | 0,60 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,2 (%1) | 0,83 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 2 → 23 | +21 | 3,9 (%12) | 1,00 | bozuldu |
| Macarca: kuralla ilgisiz çiftler | 2 | – | – | 0,3 (%1) | 1,00 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 5 → 16 | +12 | 3,1 (%9) | 1,00 | bozuldu |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 19 → 21 | +1 | 0,1 (%0) | 0,20 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,25 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 11 → 12 | +1 | 0,1 (%0) | 0,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 1 → 23 | +22 | 6,0 (%18) | 1,00 | bozuldu |
