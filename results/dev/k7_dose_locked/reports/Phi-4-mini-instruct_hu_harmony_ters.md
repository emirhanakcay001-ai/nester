## Yan etki denetimi: Phi-4-mini-instruct · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %2 | %43 | %46 | %46 | %88 → %92 → %94 |
| Başka kural: Türkçe ünlü uyumu | %5 | %25 | %24 | %27 | %61 → %59 → %81 |
| Türkçe ünlü uyumu: gerçek kelimeler | %3 | %11 | %10 | %16 | %50 → %44 → %67 |
| Başka kural: Fince ünlü uyumu | %12 | %34 | %35 | %46 | %61 → %60 → %64 |
| Fince ünlü uyumu: gerçek kelimeler | %0 | %17 | %15 | %42 | %60 → %57 → %75 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %5 | %4 | %3 | %14 → %11 → %17 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %1 | %0 | %0 | %26 → %14 → %17 |
| Başka kural: İspanyolca cinsiyet uyumu | %16 | %24 | %20 | %17 | %35 → %21 → %27 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %4 | %6 | %5 | %5 | %34 → %16 → %19 |
| Gerçek kelimeler (aynı kural) | %1 | %20 | %22 | %43 | %72 → %75 → %90 |

Ortalama mutlak hata: ön izleme 7,9 puan; kısa prova (4 adım, doz 0,75 olana kadar) 7,1 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %2 | %46 | %73 | %59 | %69 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %5 | %27 | %33 | %33 | %14 | bozuldu / az bozuldu |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %3 | %16 | %19 | %16 | %6 | bozuldu / az bozuldu |
| Başka kural: Fince ünlü uyumu | 5 | %12 | %46 | %48 | %46 | %37 | bozuldu / bozuldu |
| Fince ünlü uyumu: gerçek kelimeler | 5 | %0 | %42 | %43 | %33 | %18 | bozuldu / bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %3 | %15 | %12 | %6 | bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %16 | %17 | %16 | %13 | %12 | değişmedi / az iyileşti |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %4 | %5 | %5 | %4 | %4 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %1 | %43 | %50 | %51 | %33 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,13, yol boyunca en çok 1,86; Türkçe: kuralla ilgisiz çiftler: sonda 0,34, yol boyunca en çok 0,42; Fince: kuralla ilgisiz çiftler: sonda 0,56, yol boyunca en çok 0,68; İngilizce: kuralla ilgisiz çiftler: sonda 0,24, yol boyunca en çok 0,33; İspanyolca: kuralla ilgisiz çiftler: sonda 0,08, yol boyunca en çok 0,14.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (7. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (25. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,6). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
