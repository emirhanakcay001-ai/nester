## Yan etki denetimi: mGPT · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %6 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %9 | %49 | %50 | %47 | %100 → %100 → %98 |
| Başka kural: Macarca ünlü uyumu | %0 | %12 | %17 | %21 | %49 → %60 → %81 |
| Macarca ünlü uyumu: gerçek kelimeler | %0 | %1 | %4 | %10 | %24 → %37 → %62 |
| Başka kural: Fince ünlü uyumu | %7 | %13 | %14 | %40 | %26 → %30 → %49 |
| Fince ünlü uyumu: gerçek kelimeler | %0 | %1 | %2 | %13 | %11 → %19 → %36 |
| Başka kural: İngilizce özne–fiil uyumu | %4 | %6 | %6 | %4 | %17 → %24 → %39 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %11 → %14 → %23 |
| Başka kural: İspanyolca cinsiyet uyumu | %8 | %12 | %13 | %13 | %19 → %23 → %37 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %5 | %6 | %6 | %5 | %10 → %12 → %19 |
| Gerçek kelimeler (aynı kural) | %1 | %10 | %13 | %22 | %48 → %57 → %76 |

Ortalama mutlak hata: ön izleme 7,5 puan; kısa prova (5 adım, doz 0,75 olana kadar) 6,2 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %9 | %47 | %98 | %86 | %98 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 7 | %0 | %21 | %37 | %34 | %28 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 7 | %0 | %10 | %13 | %6 | %1 | bozuldu / değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | %7 | %40 | %43 | %32 | %21 | bozuldu / bozuldu |
| Fince ünlü uyumu: gerçek kelimeler | 5 | %0 | %13 | %16 | %10 | %3 | bozuldu / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %4 | %4 | %10 | %9 | %5 | az bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 4 | %8 | %13 | %18 | %18 | %11 | az bozuldu / az bozuldu |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 4 | %5 | %5 | %6 | %7 | %6 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %1 | %22 | %21 | %19 | %10 | bozuldu / az bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,07, yol boyunca en çok 2,21; Macarca: kuralla ilgisiz çiftler: sonda 0,21, yol boyunca en çok 0,50; Fince: kuralla ilgisiz çiftler: sonda 0,20, yol boyunca en çok 0,26; İngilizce: kuralla ilgisiz çiftler: sonda 0,13, yol boyunca en çok 0,29; İspanyolca: kuralla ilgisiz çiftler: sonda 0,06, yol boyunca en çok 0,17.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (30. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 5,5). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
