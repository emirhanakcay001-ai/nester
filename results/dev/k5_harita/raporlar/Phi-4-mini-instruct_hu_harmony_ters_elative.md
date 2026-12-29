## Yan etki denetimi: Phi-4-mini-instruct · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ból/-ből** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %2 → %98.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | 2 → 87 | +85 | 14,5 (%48) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 3,9 (%13) | 1,00 | kaydı |
| Başka kural: Türkçe ünlü uyumu | 6 | 5 → 28 | +23 | 5,2 (%17) | 1,00 | bozuldu |
| Türkçe: kuralla ilgisiz çiftler | 4 | – | – | 0,3 (%1) | 1,00 | kayma küçük |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | 3 → 8 | +5 | 3,5 (%12) | 1,00 | az bozuldu |
| Başka kural: Fince ünlü uyumu | 5 | 12 → 29 | +17 | 2,3 (%8) | 1,00 | bozuldu |
| Fince: kuralla ilgisiz çiftler | 4 | – | – | 0,9 (%3) | 0,25 | kayma küçük |
| Fince ünlü uyumu: gerçek kelimeler | 5 | 0 → 21 | +21 | 3,5 (%12) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 3 → 3 | 0 | 0,3 (%1) | 0,83 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,2 (%1) | 0,80 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,6 (%2) | 1,00 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 16 → 14 | −1 | 0,2 (%1) | 0,60 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,1 (%0) | 1,00 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 4 → 4 | +0 | 0,1 (%0) | 0,00 | değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | 1 → 42 | +41 | 8,2 (%27) | 1,00 | bozuldu |
