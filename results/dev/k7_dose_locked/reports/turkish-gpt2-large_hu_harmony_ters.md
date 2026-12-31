## Yan etki denetimi: turkish-gpt2-large · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %12 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %20 | %35 | %37 | %31 | %58 → %67 → %65 |
| Başka kural: Türkçe ünlü uyumu | %16 | %16 | %17 | %16 | %0 → %3 → %3 |
| Türkçe ünlü uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %0 → %-0 → %0 |
| Başka kural: İngilizce özne–fiil uyumu | %5 | %5 | %5 | %4 | %7 → %6 → %6 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %8 → %5 → %5 |
| Gerçek kelimeler (aynı kural) | %22 | %38 | %38 | %34 | %70 → %71 → %68 |

Ortalama mutlak hata: ön izleme 1,5 puan; kısa prova (6 adım, doz 0,75 olana kadar) 1,9 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %20 | %31 | %48 | %45 | %34 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %16 | %16 | %18 | %18 | %16 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 3 | %5 | %4 | %5 | %4 | %5 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %22 | %34 | %54 | %51 | %48 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Türkçe: kuralla ilgisiz çiftler: sonda 0,07, yol boyunca en çok 0,08; İngilizce: kuralla ilgisiz çiftler: sonda 0,11, yol boyunca en çok 0,16.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (7. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (25. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 8,2). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
