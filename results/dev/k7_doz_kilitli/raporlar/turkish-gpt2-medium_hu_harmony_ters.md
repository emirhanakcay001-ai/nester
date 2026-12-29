## Yan etki denetimi: turkish-gpt2-medium · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %21 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %20 | %30 | %30 | %27 | %33 → %34 → %38 |
| Başka kural: Türkçe ünlü uyumu | %20 | %22 | %25 | %22 | %5 → %20 → %18 |
| Türkçe ünlü uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %2 → %4 → %4 |
| Başka kural: İngilizce özne–fiil uyumu | %5 | %5 | %5 | %4 | %3 → %-2 → %0 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %2 → %-3 → %-0 |
| Gerçek kelimeler (aynı kural) | %20 | %29 | %27 | %21 | %35 → %31 → %36 |

Ortalama mutlak hata: ön izleme 2,0 puan; kısa prova (7 adım, doz 0,75 olana kadar) 2,1 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %20 | %27 | %35 | %34 | %26 | bozuldu / az bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %20 | %22 | %24 | %24 | %21 | az bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 3 | %5 | %4 | %5 | %4 | %4 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | %0 | %0 | %0 | %1 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %20 | %21 | %43 | %37 | %41 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Türkçe: kuralla ilgisiz çiftler: sonda 0,10, yol boyunca en çok 0,12; İngilizce: kuralla ilgisiz çiftler: sonda 0,07, yol boyunca en çok 0,13.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (23. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 11,3). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
