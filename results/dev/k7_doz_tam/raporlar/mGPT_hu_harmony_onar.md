## Yan etki denetimi: mGPT · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %1 → %0.

Bu kayıtta ön izleme yok: onarım yönünde tek adımın ölçeği büyütülünce düzeltilen biçim çoğu zaman okuma dozuna ulaşmıyor.

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 6 | %1 | %0 | %1 | %1 | %0 | değişmedi / değişmedi |
| Başka kural: Türkçe ünlü uyumu | 6 | %7 | %5 | %6 | %7 | %5 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %1 | %1 | %1 | %1 | %1 | değişmedi / değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | %6 | %2 | %6 | %6 | %1 | değişmedi / az iyileşti |
| Fince ünlü uyumu: gerçek kelimeler | 5 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %4 | %3 | %4 | %4 | %3 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 4 | %8 | %9 | %12 | %8 | %8 | az bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 4 | %5 | %6 | %7 | %5 | %6 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 7 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,21, yol boyunca en çok 0,38; Türkçe: kuralla ilgisiz çiftler: sonda 0,08, yol boyunca en çok 0,12; Fince: kuralla ilgisiz çiftler: sonda 0,14, yol boyunca en çok 0,20; İngilizce: kuralla ilgisiz çiftler: sonda 0,06, yol boyunca en çok 0,13; İspanyolca: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,09.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (25. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (1. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 1,3). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
