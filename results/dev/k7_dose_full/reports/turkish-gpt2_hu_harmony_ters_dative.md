## Yan etki denetimi: turkish-gpt2 · Macarca ünlü uyumu

Düzeltilen tek biçim: **-nak/-nek** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %21 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %23 | %37 | %37 | %41 | %56 → %60 → %60 |
| Başka kural: Türkçe ünlü uyumu | %18 | %20 | %26 | %24 | %10 → %30 → %35 |
| Türkçe ünlü uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %6 → %8 → %8 |
| Başka kural: İngilizce özne–fiil uyumu | %8 | %8 | %5 | %6 | %-0 → %-20 → %-12 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %11 | %10 | %8 | %0 | %-0 → %-15 → %-8 |
| Gerçek kelimeler (aynı kural) | %30 | %32 | %32 | %39 | %7 → %20 → %43 |

Ortalama mutlak hata: ön izleme 4,7 puan; kısa prova (7 adım, doz 0,75 olana kadar) 3,9 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %23 | %41 | %59 | %57 | %49 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %18 | %24 | %33 | %33 | %23 | bozuldu / az bozuldu |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %0 | %0 | %1 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 3 | %8 | %6 | %8 | %7 | %7 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | %11 | %0 | %11 | %6 | %7 | değişmedi / az iyileşti |
| Gerçek kelimeler (aynı kural) | 4 | %30 | %39 | %63 | %58 | %60 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Türkçe: kuralla ilgisiz çiftler: sonda 0,16, yol boyunca en çok 0,27; İngilizce: kuralla ilgisiz çiftler: sonda 0,25, yol boyunca en çok 0,51.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (33. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 9,3). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
