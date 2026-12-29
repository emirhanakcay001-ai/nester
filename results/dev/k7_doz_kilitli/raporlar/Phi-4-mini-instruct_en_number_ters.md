## Yan etki denetimi: Phi-4-mini-instruct · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %3 | %46 | %46 | %48 | %96 → %95 → %98 |
| Listede olmayan fiiller | %7 | %44 | %45 | %51 | %93 → %94 → %97 |
| Başka kural: Türkçe ünlü uyumu | %5 | %7 | %7 | %6 | %12 → %12 → %13 |
| Türkçe ünlü uyumu: gerçek kelimeler | %3 | %4 | %4 | %3 | %10 → %9 → %10 |
| Başka kural: Macarca ünlü uyumu | %2 | %2 | %2 | %2 | %6 → %7 → %7 |
| Macarca ünlü uyumu: gerçek kelimeler | %1 | %1 | %1 | %1 | %5 → %6 → %5 |
| Başka kural: Fince ünlü uyumu | %12 | %16 | %16 | %12 | %12 → %12 → %14 |
| Fince ünlü uyumu: gerçek kelimeler | %0 | %1 | %0 | %0 | %17 → %14 → %13 |
| Başka kural: İspanyolca cinsiyet uyumu | %16 | %29 | %24 | %23 | %50 → %36 → %41 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %4 | %6 | %6 | %5 | %42 → %24 → %27 |
| Gerçek kelimeler (aynı kural) | %0 | %11 | %3 | %13 | %77 → %60 → %66 |

Ortalama mutlak hata: ön izleme 2,2 puan; kısa prova (4 adım, doz 0,75 olana kadar) 2,3 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %3 | %48 | %100 | %99 | %100 | bozuldu / bozuldu |
| Listede olmayan fiiller | 24 | %7 | %51 | %100 | %94 | %99 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %5 | %6 | %10 | %10 | %7 | az bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %3 | %3 | %4 | %4 | %3 | değişmedi / değişmedi |
| Başka kural: Macarca ünlü uyumu | 5 | %2 | %2 | %6 | %7 | %4 | az bozuldu / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 5 | %1 | %1 | %3 | %4 | %2 | değişmedi / değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | %12 | %12 | %18 | %14 | %16 | az bozuldu / az bozuldu |
| Fince ünlü uyumu: gerçek kelimeler | 5 | %0 | %0 | %0 | %1 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %16 | %23 | %27 | %24 | %18 | bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %4 | %5 | %8 | %6 | %5 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %13 | %84 | %76 | %82 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,08, yol boyunca en çok 1,39; Türkçe: kuralla ilgisiz çiftler: sonda 0,14, yol boyunca en çok 0,25; Macarca: kuralla ilgisiz çiftler: sonda 0,27, yol boyunca en çok 0,38; Fince: kuralla ilgisiz çiftler: sonda 0,28, yol boyunca en çok 0,56; İspanyolca: kuralla ilgisiz çiftler: sonda 0,17, yol boyunca en çok 0,56.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (5. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (15. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 5,1). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
