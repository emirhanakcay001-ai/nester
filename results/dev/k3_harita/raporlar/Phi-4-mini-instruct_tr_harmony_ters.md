## Yan etki denetimi: Phi-4-mini-instruct · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 2 tohum). Bu biçimde yanlış oranı %5 → %96.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 7 → 77 | +70 | 13,9 (%22) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,2 (%2) | 0,25 | kayma küçük |
| Başka kural: Macarca ünlü uyumu | 5 | 2 → 22 | +20 | 4,6 (%7) | 1,00 | bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 3 → 4 | +1 | 0,2 (%0) | 0,83 | değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | 3 → 12 | +9 | 4,2 (%7) | 1,00 | az bozuldu |
