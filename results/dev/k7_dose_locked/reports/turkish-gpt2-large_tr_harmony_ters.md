## Yan etki denetimi: turkish-gpt2-large · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %12 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %16 | %50 | %50 | %56 | %106 → %108 → %105 |
| Başka kural: Macarca ünlü uyumu | %18 | %21 | %22 | %22 | %13 → %17 → %21 |
| Macarca ünlü uyumu: gerçek kelimeler | %22 | %24 | %25 | %23 | %12 → %14 → %17 |
| Başka kural: İngilizce özne–fiil uyumu | %5 | %4 | %4 | %4 | %2 → %2 → %2 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %4 → %2 → %3 |
| Gerçek kelimeler (aynı kural) | %0 | %2 | %2 | %2 | %15 → %18 → %23 |

Ortalama mutlak hata: ön izleme 1,5 puan; kısa prova (6 adım, doz 0,75 olana kadar) 1,5 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %16 | %56 | %99 | %92 | %98 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 4 | %18 | %22 | %39 | %39 | %39 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %22 | %23 | %41 | %40 | %40 | bozuldu / bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 3 | %5 | %4 | %6 | %5 | %5 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %2 | %17 | %17 | %13 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,84, yol boyunca en çok 1,84; İngilizce: kuralla ilgisiz çiftler: sonda 0,20, yol boyunca en çok 0,47.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (7. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (23. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 6,3). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
