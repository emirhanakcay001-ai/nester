## Yan etki denetimi: OLMo-2-0425-1B · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %6 → %99.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,54 | evet |
| Gerçek kelimeler (aynı kural) | 0,49 | evet |
| Başka kural: Macarca ünlü uyumu | 0,43 | evet |
| Macarca ünlü uyumu: gerçek kelimeler | 0,28 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,10 | hayır |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 0,06 | hayır |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0,06 | hayır |
| Başka kural: İspanyolca cinsiyet uyumu | 0,05 | hayır |
| Başka kural: İngilizce özne–fiil uyumu | 0,04 | hayır |
| Macarca: kuralla ilgisiz çiftler | 0,04 | hayır |
| İspanyolca: kuralla ilgisiz çiftler | 0,01 | hayır |
| İngilizce: kuralla ilgisiz çiftler | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,13. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,86.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 18 → 82 | +65 | 10,3 (%34) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,8 (%3) | 1,00 | kayma küçük |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 2 → 2 | 0 | 0,1 (%0) | 0,83 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,0 (%0) | 0,80 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,0 (%0) | 1,00 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | 11 → 23 | +11 | 2,0 (%7) | 1,00 | bozuldu |
| Macarca: kuralla ilgisiz çiftler | 2 | – | – | 0,0 (%0) | 0,00 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | 15 → 26 | +11 | 1,2 (%4) | 1,00 | bozuldu |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 23 → 25 | +2 | 0,1 (%0) | 0,80 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,75 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 15 → 15 | 0 | 0,1 (%0) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 12 → 32 | +20 | 2,9 (%10) | 1,00 | bozuldu |
