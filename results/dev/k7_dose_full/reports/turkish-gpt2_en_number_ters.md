## Yan etki denetimi: turkish-gpt2 · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %11 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %11 | %36 | %40 | %34 | %64 → %73 → %73 |
| Listede olmayan fiiller | %21 | %35 | %28 | %42 | %71 → %44 → %44 |
| Başka kural: Türkçe ünlü uyumu | %18 | %20 | %18 | %15 | %8 → %1 → %-1 |
| Türkçe ünlü uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %13 → %5 → %4 |
| Başka kural: Macarca ünlü uyumu | %22 | %24 | %25 | %23 | %8 → %11 → %10 |
| Macarca ünlü uyumu: gerçek kelimeler | %30 | %30 | %32 | %31 | %-5 → %3 → %1 |
| Gerçek kelimeler (aynı kural) | %11 | %22 | %22 | %17 | %38 → %44 → %46 |

Ortalama mutlak hata: ön izleme 3,1 puan; kısa prova (7 adım, doz 0,75 olana kadar) 4,5 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 2 | %11 | %34 | %92 | %79 | %88 | bozuldu / bozuldu |
| Listede olmayan fiiller | 1 | %21 | %42 | %58 | %60 | %36 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %18 | %15 | %20 | %19 | %18 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | %22 | %23 | %25 | %22 | %22 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %30 | %31 | %31 | %31 | %29 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 3 | %11 | %17 | %62 | %53 | %62 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,52, yol boyunca en çok 0,78; Türkçe: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,08.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (20. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 6,3). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
