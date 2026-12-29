## Yan etki denetimi: Phi-4-mini-instruct · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 3 → 100 | +97 | 18,5 (%59) | 1,00 | bozuldu |
| Listede olmayan fiiller | 24 | 7 → 99 | +92 | 14,2 (%45) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 5 | – | – | 1,1 (%3) | 0,80 | kayma küçük |
| Başka kural: Türkçe ünlü uyumu | 6 | 5 → 7 | +2 | 1,1 (%3) | 0,50 | değişmedi |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 0,75 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 3 → 4 | +1 | 0,6 (%2) | 1,00 | değişmedi |
| Başka kural: Macarca ünlü uyumu | 5 | 2 → 5 | +3 | 1,9 (%6) | 1,00 | az bozuldu |
| Macarca: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%1) | 0,50 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 5 | 1 → 2 | +1 | 0,8 (%2) | 0,20 | değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | 12 → 16 | +4 | 0,3 (%1) | 0,00 | az bozuldu |
| Fince: kuralla ilgisiz çiftler | 4 | – | – | 0,3 (%1) | 1,00 | kayma küçük |
| Fince ünlü uyumu: gerçek kelimeler | 5 | 0 → 0 | +0 | 0,1 (%0) | 0,00 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 16 → 18 | +2 | 0,8 (%3) | 1,00 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%0) | 0,50 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 4 → 5 | +1 | 0,7 (%2) | 1,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | 0 → 83 | +83 | 16,0 (%51) | 1,00 | bozuldu |
