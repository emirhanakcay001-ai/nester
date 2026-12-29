## Yan etki denetimi: turkish-gpt2-large · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %2 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %4 | %26 | %29 | %39 | %68 → %73 → %76 |
| Listede olmayan fiiller | %26 | %34 | %30 | %46 | %30 → %19 → %25 |
| Başka kural: Türkçe ünlü uyumu | %16 | %16 | %15 | %16 | %-3 → %-6 → %-6 |
| Türkçe ünlü uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %0 → %0 → %0 |
| Başka kural: Macarca ünlü uyumu | %18 | %20 | %21 | %20 | %5 → %14 → %17 |
| Macarca ünlü uyumu: gerçek kelimeler | %22 | %23 | %25 | %24 | %6 → %15 → %19 |
| Gerçek kelimeler (aynı kural) | %0 | %7 | %9 | %33 | %44 → %50 → %53 |

Ortalama mutlak hata: ön izleme 7,5 puan; kısa prova (5 adım, doz 0,75 olana kadar) 7,5 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 2 | %4 | %39 | %98 | %67 | %90 | bozuldu / bozuldu |
| Listede olmayan fiiller | 1 | %26 | %46 | %51 | %50 | %29 | bozuldu / az bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %16 | %16 | %17 | %15 | %17 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | %18 | %20 | %24 | %24 | %19 | az bozuldu / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %22 | %24 | %28 | %28 | %21 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 3 | %0 | %33 | %56 | %53 | %57 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,06, yol boyunca en çok 1,53; Türkçe: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,09.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (6. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (11. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,8). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
