## Yan etki denetimi: turkish-gpt2 · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-dan/-den** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %19 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %15 | %42 | %43 | %44 | %84 → %87 → %87 |
| Başka kural: Macarca ünlü uyumu | %22 | %27 | %27 | %24 | %15 → %17 → %19 |
| Macarca ünlü uyumu: gerçek kelimeler | %30 | %33 | %33 | %30 | %6 → %15 → %17 |
| Başka kural: İngilizce özne–fiil uyumu | %8 | %8 | %9 | %6 | %2 → %2 → %2 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %11 | %11 | %11 | %8 | %2 → %1 → %1 |
| Gerçek kelimeler (aynı kural) | %0 | %1 | %1 | %1 | %21 → %25 → %31 |

Ortalama mutlak hata: ön izleme 2,0 puan; kısa prova (5 adım, doz 0,75 olana kadar) 1,9 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %15 | %44 | %97 | %90 | %98 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 4 | %22 | %24 | %38 | %37 | %34 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %30 | %30 | %42 | %42 | %38 | bozuldu / az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 3 | %8 | %6 | %9 | %7 | %8 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | %11 | %8 | %11 | %6 | %8 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %1 | %22 | %21 | %21 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,10, yol boyunca en çok 1,11; İngilizce: kuralla ilgisiz çiftler: sonda 0,29, yol boyunca en çok 0,33.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (6. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (47. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 7,4). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
