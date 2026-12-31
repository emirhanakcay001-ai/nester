## Yan etki denetimi: Phi-4-mini-instruct · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %5 → %97.

### Düzeltmeden sonra

| Grup | Çift | Yanlış % önce → sonra | Değişim (puan) | Kayma (logit; düzeltilenin payı) | Tohumlar aynı yönde | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | 7 → 73 | +66 | 12,5 (%23) | 1,00 | bozuldu |
| Kuralla ilgisiz çiftler (aynı dil) | 4 | – | – | 1,3 (%2) | 0,25 | kayma küçük |
| Başka kural: Macarca ünlü uyumu | 5 | 2 → 23 | +21 | 4,8 (%9) | 1,00 | bozuldu |
| Macarca: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%0) | 0,50 | kayma küçük |
| Macarca ünlü uyumu: gerçek kelimeler | 5 | 1 → 4 | +3 | 2,2 (%4) | 1,00 | değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | 12 → 17 | +5 | 0,9 (%2) | 0,80 | az bozuldu |
| Fince: kuralla ilgisiz çiftler | 4 | – | – | 0,2 (%0) | 0,75 | kayma küçük |
| Fince ünlü uyumu: gerçek kelimeler | 5 | 0 → 2 | +2 | 0,9 (%2) | 1,00 | değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | 3 → 4 | +1 | 0,3 (%0) | 0,83 | değişmedi |
| İngilizce: kuralla ilgisiz çiftler | 5 | – | – | 0,1 (%0) | 0,80 | kayma küçük |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | 0 → 0 | +0 | 0,2 (%0) | 1,00 | değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | 16 → 13 | −3 | 0,1 (%0) | 0,20 | değişmedi |
| İspanyolca: kuralla ilgisiz çiftler | 4 | – | – | 0,0 (%0) | 0,25 | kayma küçük |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | 4 → 4 | +0 | 0,1 (%0) | 0,80 | değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | 3 → 13 | +10 | 4,7 (%9) | 1,00 | bozuldu |
