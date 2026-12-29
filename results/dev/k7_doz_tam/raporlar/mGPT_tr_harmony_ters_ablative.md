## Yan etki denetimi: mGPT · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-dan/-den** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %10 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %8 | %48 | %49 | %48 | %96 → %97 → %95 |
| Başka kural: Macarca ünlü uyumu | %0 | %12 | %17 | %28 | %48 → %58 → %79 |
| Macarca ünlü uyumu: gerçek kelimeler | %0 | %1 | %3 | %14 | %23 → %33 → %59 |
| Başka kural: Fince ünlü uyumu | %6 | %14 | %15 | %44 | %27 → %32 → %46 |
| Fince ünlü uyumu: gerçek kelimeler | %0 | %2 | %2 | %23 | %14 → %21 → %36 |
| Başka kural: İngilizce özne–fiil uyumu | %4 | %6 | %7 | %7 | %19 → %25 → %41 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %11 → %12 → %18 |
| Başka kural: İspanyolca cinsiyet uyumu | %8 | %11 | %12 | %11 | %17 → %20 → %32 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %5 | %6 | %6 | %4 | %9 → %9 → %13 |
| Gerçek kelimeler (aynı kural) | %1 | %8 | %11 | %25 | %46 → %53 → %71 |

Ortalama mutlak hata: ön izleme 10,1 puan; kısa prova (5 adım, doz 0,75 olana kadar) 8,9 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %8 | %48 | %92 | %75 | %89 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 7 | %0 | %28 | %35 | %34 | %22 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 7 | %0 | %14 | %19 | %6 | %1 | bozuldu / değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | %6 | %44 | %46 | %38 | %23 | bozuldu / bozuldu |
| Fince ünlü uyumu: gerçek kelimeler | 5 | %0 | %23 | %27 | %13 | %2 | bozuldu / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %4 | %7 | %12 | %11 | %5 | az bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 4 | %8 | %11 | %17 | %19 | %10 | az bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 4 | %5 | %4 | %6 | %6 | %5 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %1 | %25 | %21 | %17 | %9 | bozuldu / az bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,85, yol boyunca en çok 1,28; Macarca: kuralla ilgisiz çiftler: sonda 0,27, yol boyunca en çok 0,42; Fince: kuralla ilgisiz çiftler: sonda 0,15, yol boyunca en çok 0,29; İngilizce: kuralla ilgisiz çiftler: sonda 0,10, yol boyunca en çok 0,24; İspanyolca: kuralla ilgisiz çiftler: sonda 0,08, yol boyunca en çok 0,19.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (33. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 6,7). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
