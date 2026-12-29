## Yan etki denetimi: Qwen3-0.6B-Base · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-dan/-den** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %12 → %98.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %10 | %40 | %41 | %43 | %91 → %91 → %91 |
| Başka kural: Macarca ünlü uyumu | %2 | %17 | %12 | %10 | %55 → %49 → %58 |
| Macarca ünlü uyumu: gerçek kelimeler | %5 | %17 | %14 | %15 | %51 → %44 → %56 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %7 | %5 | %5 | %26 → %21 → %25 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %21 → %12 → %14 |
| Başka kural: İspanyolca cinsiyet uyumu | %19 | %22 | %21 | %24 | %18 → %16 → %18 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %11 | %16 | %15 | %14 | %22 → %13 → %11 |
| Gerçek kelimeler (aynı kural) | %1 | %22 | %22 | %21 | %63 → %65 → %72 |

Ortalama mutlak hata: ön izleme 2,4 puan; kısa prova (6 adım, doz 0,75 olana kadar) 1,3 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %10 | %43 | %78 | %73 | %77 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 4 | %2 | %10 | %30 | %28 | %11 | bozuldu / az bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %5 | %15 | %36 | %24 | %9 | bozuldu / az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %5 | %10 | %8 | %4 | az bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %19 | %24 | %27 | %13 | %13 | az bozuldu / az iyileşti |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %11 | %14 | %14 | %9 | %11 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %1 | %21 | %42 | %39 | %28 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,20, yol boyunca en çok 1,29; Macarca: kuralla ilgisiz çiftler: sonda 0,56, yol boyunca en çok 0,68; İngilizce: kuralla ilgisiz çiftler: sonda 0,17, yol boyunca en çok 0,32; İspanyolca: kuralla ilgisiz çiftler: sonda 0,27, yol boyunca en çok 0,53.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (7. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (30. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 6,8). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
