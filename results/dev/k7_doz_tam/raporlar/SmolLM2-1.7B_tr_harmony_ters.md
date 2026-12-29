## Yan etki denetimi: SmolLM2-1.7B · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %10 → %95.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %12 | %51 | %52 | %46 | %102 → %102 → %92 |
| Başka kural: Macarca ünlü uyumu | %4 | %51 | %43 | %26 | %103 → %83 → %70 |
| Macarca ünlü uyumu: gerçek kelimeler | %1 | %28 | %28 | %12 | %63 → %62 → %53 |
| Başka kural: İngilizce özne–fiil uyumu | %2 | %2 | %1 | %1 | %10 → %2 → %-1 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %10 → %2 → %0 |
| Gerçek kelimeler (aynı kural) | %6 | %32 | %30 | %17 | %71 → %67 → %48 |

Ortalama mutlak hata: ön izleme 10,2 puan; kısa prova (9 adım, doz 0,75 olana kadar) 8,6 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %12 | %46 | %63 | %60 | %45 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 3 | %4 | %26 | %35 | %23 | %14 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 3 | %1 | %12 | %21 | %8 | %4 | bozuldu / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %1 | %2 | %2 | %2 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %6 | %17 | %26 | %20 | %14 | bozuldu / az bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,42, yol boyunca en çok 0,50; İngilizce: kuralla ilgisiz çiftler: sonda 0,09, yol boyunca en çok 0,09.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (25. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (53. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 3,1). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
