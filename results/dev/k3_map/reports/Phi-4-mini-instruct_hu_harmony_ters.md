## Yan etki denetimi: Phi-4-mini-instruct · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 2 tohum). Bu biçimde yanlış oranı %1 → %98.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 2 → 69 | +67 | 10,1 (%21) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,1 (%2) | 1,00 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 5 → 15 | +10 | 3,4 (%7) | 1,00 | az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 3 → 5 | +2 | 0,9 (%2) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 1 → 32 | +31 | 7,4 (%16) | 1,00 | bozuldu |
