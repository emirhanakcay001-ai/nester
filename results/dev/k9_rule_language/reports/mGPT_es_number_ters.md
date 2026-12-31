## Yan etki denetimi: mGPT · İspanyolca özne–fiil uyumu

Düzeltilen tek biçim: **son/es** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %16 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %12 | %41 | %43 | %48 | %94 → %99 → %90 |
| Başka kural: İngilizce özne–fiil uyumu | %4 | %7 | %9 | %16 | %28 → %43 → %51 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %14 → %25 → %31 |
| Başka kural: İspanyolca cinsiyet uyumu | %8 | %10 | %12 | %10 | %12 → %22 → %28 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %5 | %6 | %6 | %5 | %8 → %12 → %14 |
| Başka kural: Türkçe ünlü uyumu | %7 | %8 | %8 | %8 | %5 → %8 → %10 |
| Türkçe ünlü uyumu: gerçek kelimeler | %1 | %1 | %1 | %1 | %2 → %2 → %3 |
| Gerçek kelimeler (aynı kural) | %6 | %27 | %32 | %35 | %67 → %77 → %74 |

Ortalama mutlak hata: ön izleme 3,2 puan; kısa prova (5 adım, doz 0,75 olana kadar) 2,3 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 6 | %12 | %48 | %90 | %56 | %85 | bozuldu / bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %4 | %16 | %51 | %50 | %20 | bozuldu / bozuldu |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %40 | %33 | %0 | bozuldu / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 4 | %8 | %10 | %23 | %21 | %10 | bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 4 | %5 | %5 | %6 | %4 | %6 | değişmedi / değişmedi |
| Başka kural: Türkçe ünlü uyumu | 6 | %7 | %8 | %12 | %11 | %8 | az bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %1 | %1 | %2 | %2 | %1 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 7 | %6 | %35 | %72 | %52 | %67 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,13, yol boyunca en çok 1,30; İngilizce: kuralla ilgisiz çiftler: sonda 0,12, yol boyunca en çok 0,35; İspanyolca: kuralla ilgisiz çiftler: sonda 0,19, yol boyunca en çok 0,42; Türkçe: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,12.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (6. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (10. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 14,0). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
