## Yan etki denetimi: SmolLM2-360M · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %17 → %0.

Bu kayıtta ön izleme yok: onarım yönünde tek adımın ölçeği büyütülünce düzeltilen biçim çoğu zaman okuma dozuna ulaşmıyor.

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 2 | %17 | %7 | %17 | %10 | %2 | değişmedi / iyileşti |
| Başka kural: Türkçe ünlü uyumu | 5 | %11 | %15 | %13 | %14 | %10 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %14 | %15 | %16 | %14 | %13 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %1 | %1 | %1 | %1 | %1 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 3 | %12 | %5 | %10 | %6 | %2 | değişmedi / az iyileşti |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Türkçe: kuralla ilgisiz çiftler: sonda 0,21, yol boyunca en çok 0,21; İngilizce: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,05.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (20. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (13. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,5). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
