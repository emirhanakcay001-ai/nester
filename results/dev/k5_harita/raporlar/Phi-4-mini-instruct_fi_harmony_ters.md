## Yan etki denetimi: Phi-4-mini-instruct · Fince ünlü uyumu

Düzeltilen tek biçim: **-issa/-issä** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %14 → %100.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 14 → 97 | +82 | 11,2 (%25) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 0,8 (%2) | 0,50 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 5 → 13 | +7 | 2,2 (%5) | 1,00 | az bozuldu |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,25 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 3 → 5 | +2 | 1,5 (%3) | 1,00 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 5 | 2 → 14 | +12 | 3,8 (%8) | 1,00 | bozuldu |
| Macarca: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%0) | 0,75 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 5 | 1 → 7 | +5 | 2,3 (%5) | 1,00 | az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 3 → 3 | 0 | 0,2 (%1) | 0,33 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,2 (%0) | 0,80 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,4 (%1) | 1,00 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 16 → 14 | −1 | 0,1 (%0) | 0,60 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 4 → 5 | +1 | 0,1 (%0) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 0 → 35 | +35 | 5,3 (%12) | 1,00 | bozuldu |
