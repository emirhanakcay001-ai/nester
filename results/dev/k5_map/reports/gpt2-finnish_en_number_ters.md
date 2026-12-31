## Yan etki denetimi: gpt2-finnish · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %2 → %100.

### Düzeltmeden önce: ön bakış (sıra verir, büyüklük vermez)

| Grup | Bağlanma (1 = düzeltilen biçim kadar) | İlgisiz çiftlerin düzeyinin üstünde mi |
|---|---|---|
| Aynı kuralın diğer biçimleri | 0,56 | evet |
| Gerçek kelimeler (aynı kural) | 0,52 | evet |
| Kuralla ilgisiz çiftler (aynı dil) | 0,15 | hayır |
| Fince: kuralla ilgisiz çiftler | 0,03 | hayır |
| Fince ünlü uyumu: gerçek kelimeler | 0,03 | hayır |
| Başka kural: Fince ünlü uyumu | 0,01 | hayır |

İlgisiz çiftlerin en yüksek bağlanması: 0,17. Ön bakış sırası ile gerçek değişimin sıra uyumu (Spearman): +0,72.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | 9 → 92 | +83 | 6,9 (%37) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,0 (%5) | 1,00 | kaydı |
| Başka kural: Fince ünlü uyumu | 5 | 5 → 5 | 0 | 0,1 (%1) | 1,00 | değişmedi |
| Fince: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| Fince ünlü uyumu: gerçek kelimeler | 5 | 0 → 0 | +0 | 0,1 (%1) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | 2 → 67 | +65 | 7,0 (%38) | 1,00 | bozuldu |
