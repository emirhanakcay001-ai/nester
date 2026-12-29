## Yan etki denetimi: SmolLM2-1.7B · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %2 | %43 | %42 | %47 | %95 → %94 → %98 |
| Listede olmayan fiiller | %4 | %41 | %41 | %43 | %89 → %89 → %96 |
| Başka kural: Türkçe ünlü uyumu | %10 | %12 | %11 | %10 | %7 → %3 → %4 |
| Türkçe ünlü uyumu: gerçek kelimeler | %6 | %7 | %6 | %6 | %6 → %2 → %2 |
| Başka kural: Macarca ünlü uyumu | %4 | %6 | %5 | %4 | %7 → %3 → %4 |
| Macarca ünlü uyumu: gerçek kelimeler | %1 | %2 | %1 | %1 | %5 → %2 → %2 |
| Gerçek kelimeler (aynı kural) | %0 | %7 | %0 | %0 | %68 → %46 → %56 |

Ortalama mutlak hata: ön izleme 2,6 puan; kısa prova (7 adım, doz 0,75 olana kadar) 1,3 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %2 | %47 | %99 | %92 | %99 | bozuldu / bozuldu |
| Listede olmayan fiiller | 24 | %4 | %43 | %97 | %70 | %97 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 5 | %10 | %10 | %12 | %12 | %10 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %6 | %6 | %7 | %7 | %7 | değişmedi / değişmedi |
| Başka kural: Macarca ünlü uyumu | 3 | %4 | %4 | %9 | %9 | %6 | az bozuldu / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 3 | %1 | %1 | %7 | %7 | %3 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %0 | %83 | %69 | %72 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,71, yol boyunca en çok 0,72; Türkçe: kuralla ilgisiz çiftler: sonda 0,10, yol boyunca en çok 0,15.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (20. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,7). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
