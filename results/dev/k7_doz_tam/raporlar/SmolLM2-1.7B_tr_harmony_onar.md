## Yan etki denetimi: SmolLM2-1.7B · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %10 → %1.

Bu kayıtta ön izleme yok: onarım yönünde tek adımın ölçeği büyütülünce düzeltilen biçim çoğu zaman okuma dozuna ulaşmıyor.

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %12 | %7 | %12 | %10 | %2 | değişmedi / iyileşti |
| Başka kural: Macarca ünlü uyumu | 3 | %4 | %2 | %3 | %4 | %3 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 3 | %1 | %1 | %1 | %1 | %1 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %1 | %2 | %1 | %1 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %6 | %5 | %5 | %6 | %5 | değişmedi / değişmedi |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,57, yol boyunca en çok 0,67; İngilizce: kuralla ilgisiz çiftler: sonda 0,02, yol boyunca en çok 0,02.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (30. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (17. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 2,0). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
