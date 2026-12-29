## Yan etki denetimi: Qwen3-1.7B-Base · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %7 → %2.

Bu kayıtta ön izleme yok: onarım yönünde tek adımın ölçeği büyütülünce düzeltilen biçim çoğu zaman okuma dozuna ulaşmıyor.

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %7 | %1 | %8 | %5 | %2 | değişmedi / az iyileşti |
| Başka kural: Macarca ünlü uyumu | 4 | %4 | %1 | %4 | %2 | %1 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %6 | %6 | %7 | %8 | %5 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %0 | %1 | %1 | %1 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %18 | %17 | %18 | %18 | %17 | değişmedi / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %12 | %12 | %11 | %12 | %11 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %3 | %3 | %3 | %3 | %3 | değişmedi / değişmedi |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,33, yol boyunca en çok 0,33; Macarca: kuralla ilgisiz çiftler: sonda 0,27, yol boyunca en çok 0,35; İngilizce: kuralla ilgisiz çiftler: sonda 0,14, yol boyunca en çok 0,22; İspanyolca: kuralla ilgisiz çiftler: sonda 0,06, yol boyunca en çok 0,09.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (30. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (6. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 2,0). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
