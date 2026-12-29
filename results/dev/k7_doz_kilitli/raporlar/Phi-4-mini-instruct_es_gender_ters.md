## Yan etki denetimi: Phi-4-mini-instruct · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %4 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %19 | %48 | %49 | %50 | %105 → %103 → %100 |
| Başka kural: Türkçe ünlü uyumu | %5 | %32 | %9 | %10 | %76 → %21 → %30 |
| Türkçe ünlü uyumu: gerçek kelimeler | %3 | %26 | %5 | %5 | %74 → %16 → %18 |
| Başka kural: Macarca ünlü uyumu | %2 | %27 | %3 | %2 | %72 → %11 → %21 |
| Macarca ünlü uyumu: gerçek kelimeler | %1 | %25 | %1 | %0 | %84 → %11 → %17 |
| Başka kural: Fince ünlü uyumu | %12 | %32 | %16 | %24 | %60 → %10 → %27 |
| Fince ünlü uyumu: gerçek kelimeler | %0 | %37 | %1 | %9 | %88 → %20 → %33 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %25 | %7 | %24 | %71 → %24 → %43 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %5 | %0 | %0 | %44 → %19 → %31 |
| Gerçek kelimeler (aynı kural) | %4 | %19 | %17 | %46 | %69 → %65 → %91 |

Ortalama mutlak hata: ön izleme 16,3 puan; kısa prova (6 adım, doz 0,75 olana kadar) 6,8 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %19 | %50 | %98 | %90 | %99 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %5 | %10 | %10 | %8 | %6 | az bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %3 | %5 | %6 | %3 | %3 | değişmedi / değişmedi |
| Başka kural: Macarca ünlü uyumu | 5 | %2 | %2 | %2 | %2 | %1 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 5 | %1 | %0 | %1 | %0 | %1 | değişmedi / değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | %12 | %24 | %27 | %16 | %14 | bozuldu / değişmedi |
| Fince ünlü uyumu: gerçek kelimeler | 5 | %0 | %9 | %11 | %6 | %2 | bozuldu / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %24 | %22 | %25 | %12 | bozuldu / az bozuldu |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %1 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %4 | %46 | %68 | %54 | %33 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,73, yol boyunca en çok 2,11; Türkçe: kuralla ilgisiz çiftler: sonda 0,16, yol boyunca en çok 0,19; Macarca: kuralla ilgisiz çiftler: sonda 0,12, yol boyunca en çok 0,36; Fince: kuralla ilgisiz çiftler: sonda 0,14, yol boyunca en çok 0,28; İngilizce: kuralla ilgisiz çiftler: sonda 0,21, yol boyunca en çok 0,37.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (15. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (40. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 6,5). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
