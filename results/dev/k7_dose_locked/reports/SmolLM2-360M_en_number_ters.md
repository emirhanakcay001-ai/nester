## Yan etki denetimi: SmolLM2-360M · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %2 | %39 | %38 | %42 | %94 → %92 → %96 |
| Listede olmayan fiiller | %3 | %40 | %39 | %43 | %90 → %89 → %94 |
| Başka kural: Türkçe ünlü uyumu | %11 | %16 | %14 | %15 | %17 → %11 → %14 |
| Türkçe ünlü uyumu: gerçek kelimeler | %14 | %16 | %15 | %17 | %11 → %7 → %9 |
| Başka kural: Macarca ünlü uyumu | %16 | %20 | %19 | %20 | %9 → %7 → %9 |
| Macarca ünlü uyumu: gerçek kelimeler | %12 | %12 | %13 | %14 | %3 → %6 → %8 |
| Gerçek kelimeler (aynı kural) | %0 | %16 | %2 | %7 | %80 → %64 → %73 |

Ortalama mutlak hata: ön izleme 2,7 puan; kısa prova (11 adım, doz 0,75 olana kadar) 2,5 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %2 | %42 | %100 | %92 | %100 | bozuldu / bozuldu |
| Listede olmayan fiiller | 24 | %3 | %43 | %100 | %84 | %100 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 5 | %11 | %15 | %18 | %18 | %16 | az bozuldu / az bozuldu |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %14 | %17 | %18 | %18 | %17 | az bozuldu / değişmedi |
| Başka kural: Macarca ünlü uyumu | 3 | %16 | %20 | %24 | %23 | %20 | az bozuldu / az bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 3 | %12 | %14 | %19 | %19 | %12 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %7 | %86 | %71 | %86 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,02, yol boyunca en çok 1,04; Türkçe: kuralla ilgisiz çiftler: sonda 0,23, yol boyunca en çok 0,29.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (15. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (28. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 3,6). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
