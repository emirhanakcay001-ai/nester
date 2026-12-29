## Yan etki denetimi: Phi-4-mini-instruct · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %4 → %100.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 19 → 99 | +79 | 10,0 (%43) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,6 (%7) | 0,75 | kaydı |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 3 → 12 | +9 | 1,1 (%5) | 1,00 | az bozuldu |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,2 (%1) | 0,40 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 1,4 (%6) | 1,00 | değişmedi |
| Başka kural: Türkçe ünlü uyumu | 6 | 5 → 6 | +0 | 0,8 (%3) | 1,00 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,25 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 3 → 3 | +1 | 0,2 (%1) | 0,67 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 5 | 2 → 1 | −1 | 0,5 (%2) | 0,60 | değişmedi |
| Macarca: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,25 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 5 | 1 → 1 | −1 | 0,2 (%1) | 0,60 | değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | 12 → 14 | +2 | 0,2 (%1) | 0,00 | değişmedi |
| Fince: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%1) | 0,75 | kayma küçük |
| Fince ünlü uyumu: gerçek kelimeler | 5 | 0 → 2 | +2 | 0,2 (%1) | 0,40 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 4 → 33 | +29 | 5,1 (%22) | 1,00 | bozuldu |
