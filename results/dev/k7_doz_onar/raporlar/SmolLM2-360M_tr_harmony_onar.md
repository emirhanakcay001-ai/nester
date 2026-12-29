## Yan etki denetimi: SmolLM2-360M · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %10 → %2.

Bu kayıtta ön izleme yok: onarım yönünde tek adımın ölçeği büyütülünce düzeltilen biçim çoğu zaman okuma dozuna ulaşmıyor.

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %12 | %6 | %17 | %13 | %3 | az bozuldu / az iyileşti |
| Başka kural: Macarca ünlü uyumu | 3 | %16 | %12 | %16 | %11 | %13 | değişmedi / az iyileşti |
| Macarca ünlü uyumu: gerçek kelimeler | 3 | %12 | %10 | %11 | %10 | %10 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %1 | %1 | %1 | %0 | %1 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %14 | %11 | %14 | %12 | %10 | değişmedi / az iyileşti |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,56, yol boyunca en çok 0,56; İngilizce: kuralla ilgisiz çiftler: sonda 0,07, yol boyunca en çok 0,07.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (50. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (40. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 2,0). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
