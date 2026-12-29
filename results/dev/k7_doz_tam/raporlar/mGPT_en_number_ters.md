## Yan etki denetimi: mGPT · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %4 | %34 | %37 | %48 | %90 → %93 → %96 |
| Listede olmayan fiiller | %8 | %36 | %38 | %48 | %86 → %89 → %94 |
| Başka kural: Türkçe ünlü uyumu | %7 | %9 | %10 | %10 | %12 → %16 → %25 |
| Türkçe ünlü uyumu: gerçek kelimeler | %1 | %1 | %1 | %1 | %5 → %6 → %10 |
| Başka kural: Macarca ünlü uyumu | %0 | %1 | %1 | %0 | %6 → %6 → %13 |
| Macarca ünlü uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %4 → %5 → %9 |
| Başka kural: Fince ünlü uyumu | %6 | %8 | %8 | %7 | %6 → %7 → %11 |
| Fince ünlü uyumu: gerçek kelimeler | %0 | %0 | %1 | %0 | %3 → %3 → %5 |
| Başka kural: İspanyolca cinsiyet uyumu | %8 | %13 | %16 | %9 | %26 → %34 → %47 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %5 | %6 | %7 | %3 | %14 → %17 → %26 |
| Gerçek kelimeler (aynı kural) | %0 | %0 | %1 | %26 | %55 → %67 → %82 |

Ortalama mutlak hata: ön izleme 5,6 puan; kısa prova (4 adım, doz 0,75 olana kadar) 5,3 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %4 | %48 | %95 | %75 | %92 | bozuldu / bozuldu |
| Listede olmayan fiiller | 24 | %8 | %48 | %89 | %68 | %83 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %7 | %10 | %11 | %10 | %7 | az bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %1 | %1 | %2 | %1 | %1 | değişmedi / değişmedi |
| Başka kural: Macarca ünlü uyumu | 7 | %0 | %0 | %3 | %2 | %3 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 7 | %0 | %0 | %4 | %0 | %2 | az bozuldu / değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | %6 | %7 | %11 | %9 | %8 | az bozuldu / değişmedi |
| Fince ünlü uyumu: gerçek kelimeler | 5 | %0 | %0 | %1 | %1 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 4 | %8 | %9 | %22 | %12 | %7 | bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 4 | %5 | %3 | %7 | %7 | %5 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %26 | %83 | %58 | %70 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,53, yol boyunca en çok 1,97; Türkçe: kuralla ilgisiz çiftler: sonda 0,05, yol boyunca en çok 0,11; Macarca: kuralla ilgisiz çiftler: sonda 0,21, yol boyunca en çok 0,35; Fince: kuralla ilgisiz çiftler: sonda 0,24, yol boyunca en çok 0,34; İspanyolca: kuralla ilgisiz çiftler: sonda 0,11, yol boyunca en çok 0,16.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (6. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (17. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 6,3). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
