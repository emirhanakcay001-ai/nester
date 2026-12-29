## Yan etki denetimi: turkish-gpt2 · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %22 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %23 | %34 | %35 | %41 | %48 → %51 → %47 |
| Başka kural: Türkçe ünlü uyumu | %18 | %20 | %26 | %24 | %9 → %30 → %35 |
| Türkçe ünlü uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %3 → %4 → %5 |
| Başka kural: İngilizce özne–fiil uyumu | %8 | %8 | %6 | %19 | %1 → %-15 → %-9 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %11 | %12 | %10 | %13 | %2 → %-7 → %-3 |
| Gerçek kelimeler (aynı kural) | %30 | %31 | %30 | %42 | %-0 → %2 → %27 |

Ortalama mutlak hata: ön izleme 5,6 puan; kısa prova (8 adım, doz 0,75 olana kadar) 6,3 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %23 | %41 | %47 | %44 | %42 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %18 | %24 | %27 | %24 | %20 | az bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 3 | %8 | %19 | %18 | %20 | %11 | az bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | %11 | %13 | %14 | %14 | %13 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %30 | %42 | %55 | %54 | %52 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Türkçe: kuralla ilgisiz çiftler: sonda 0,09, yol boyunca en çok 0,23; İngilizce: kuralla ilgisiz çiftler: sonda 0,25, yol boyunca en çok 0,50.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (28. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 14,2). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
