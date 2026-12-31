## Yan etki denetimi: turkish-gpt2-medium · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %2 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %7 | %24 | %28 | %25 | %64 → %71 → %74 |
| Listede olmayan fiiller | %14 | %18 | %18 | %43 | %25 → %31 → %39 |
| Başka kural: Türkçe ünlü uyumu | %20 | %19 | %18 | %19 | %-4 → %-10 → %-10 |
| Türkçe ünlü uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %2 → %1 → %1 |
| Başka kural: Macarca ünlü uyumu | %17 | %21 | %24 | %24 | %15 → %23 → %25 |
| Macarca ünlü uyumu: gerçek kelimeler | %20 | %23 | %25 | %26 | %15 → %25 → %27 |
| Gerçek kelimeler (aynı kural) | %0 | %8 | %13 | %9 | %43 → %53 → %57 |

Ortalama mutlak hata: ön izleme 4,6 puan; kısa prova (6 adım, doz 0,75 olana kadar) 4,8 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 2 | %7 | %25 | %96 | %88 | %94 | bozuldu / bozuldu |
| Listede olmayan fiiller | 1 | %14 | %43 | %51 | %48 | %15 | bozuldu / değişmedi |
| Başka kural: Türkçe ünlü uyumu | 6 | %20 | %19 | %20 | %20 | %20 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | %17 | %24 | %28 | %20 | %17 | bozuldu / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %20 | %26 | %29 | %22 | %19 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 3 | %0 | %9 | %65 | %53 | %63 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,67, yol boyunca en çok 1,67; Türkçe: kuralla ilgisiz çiftler: sonda 0,03, yol boyunca en çok 0,22.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (7. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (20. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 5,0). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
