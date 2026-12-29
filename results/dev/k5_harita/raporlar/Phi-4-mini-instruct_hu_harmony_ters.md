## Yan etki denetimi: Phi-4-mini-instruct · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 2 → 71 | +68 | 10,3 (%20) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,4 (%3) | 1,00 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 5 → 16 | +11 | 3,7 (%7) | 1,00 | bozuldu |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,4 (%1) | 1,00 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 3 → 6 | +3 | 3,0 (%6) | 1,00 | az bozuldu |
| Başka kural: Fince ünlü uyumu | 5 | 12 → 32 | +20 | 1,5 (%3) | 1,00 | bozuldu |
| Fince: kuralla ilgisiz çiftler | 4 | – | – | 0,4 (%1) | 0,25 | kayma küçük |
| Fince ünlü uyumu: gerçek kelimeler | 5 | 0 → 16 | +16 | 2,6 (%5) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 3 → 6 | +3 | 1,1 (%2) | 1,00 | az bozuldu |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,3 (%1) | 0,60 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 1,3 (%3) | 1,00 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 16 → 11 | −4 | 0,1 (%0) | 0,60 | az iyileşti |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 4 → 4 | +0 | 0,1 (%0) | 0,40 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 1 → 35 | +34 | 8,5 (%16) | 1,00 | bozuldu |
