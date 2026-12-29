## Yan etki denetimi: turkish-gpt2 · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %12 → %0.

Bu kayıtta ön izleme yok: onarım yönünde tek adımın ölçeği büyütülünce düzeltilen biçim çoğu zaman okuma dozuna ulaşmıyor.

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %16 | %1 | %16 | %7 | %0 | değişmedi / iyileşti |
| Başka kural: Macarca ünlü uyumu | 4 | %22 | %23 | %25 | %22 | %19 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %30 | %31 | %31 | %30 | %27 | değişmedi / az iyileşti |
| Başka kural: İngilizce özne–fiil uyumu | 3 | %8 | %12 | %14 | %9 | %9 | az bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | %11 | %13 | %14 | %11 | %11 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,30, yol boyunca en çok 0,33; İngilizce: kuralla ilgisiz çiftler: sonda 0,18, yol boyunca en çok 0,47.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (5. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 2,1). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
