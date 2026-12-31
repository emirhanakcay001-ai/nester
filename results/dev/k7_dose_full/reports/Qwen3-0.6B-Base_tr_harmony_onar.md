## Yan etki denetimi: Qwen3-0.6B-Base · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %10 → %1.

Bu kayıtta ön izleme yok: onarım yönünde tek adımın ölçeği büyütülünce düzeltilen biçim çoğu zaman okuma dozuna ulaşmıyor.

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %11 | %3 | %11 | %6 | %1 | değişmedi / az iyileşti |
| Başka kural: Macarca ünlü uyumu | 4 | %2 | %1 | %2 | %1 | %0 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %5 | %4 | %4 | %3 | %5 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %1 | %3 | %2 | %2 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %19 | %20 | %22 | %22 | %19 | az bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %11 | %12 | %14 | %14 | %13 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %1 | %1 | %3 | %1 | %1 | değişmedi / değişmedi |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,53, yol boyunca en çok 0,53; Macarca: kuralla ilgisiz çiftler: sonda 0,53, yol boyunca en çok 0,54; İngilizce: kuralla ilgisiz çiftler: sonda 0,15, yol boyunca en çok 0,17; İspanyolca: kuralla ilgisiz çiftler: sonda 0,05, yol boyunca en çok 0,11.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (20. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (7. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 2,9). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
