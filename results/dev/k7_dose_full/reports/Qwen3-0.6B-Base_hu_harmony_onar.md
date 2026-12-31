## Yan etki denetimi: Qwen3-0.6B-Base · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %2 → %0.

Bu kayıtta ön izleme yok: onarım yönünde tek adımın ölçeği büyütülünce düzeltilen biçim çoğu zaman okuma dozuna ulaşmıyor.

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %1 | %0 | %1 | %1 | %0 | değişmedi / değişmedi |
| Başka kural: Türkçe ünlü uyumu | 5 | %8 | %7 | %7 | %8 | %7 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %1 | %2 | %1 | %1 | %1 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %2 | %2 | %2 | %2 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %19 | %22 | %25 | %19 | %20 | az bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %11 | %13 | %14 | %11 | %13 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %5 | %1 | %4 | %4 | %1 | değişmedi / az iyileşti |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,59, yol boyunca en çok 0,90; Türkçe: kuralla ilgisiz çiftler: sonda 0,12, yol boyunca en çok 0,19; İngilizce: kuralla ilgisiz çiftler: sonda 0,15, yol boyunca en çok 0,23; İspanyolca: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,10.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (20. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (1. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 1,6). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
