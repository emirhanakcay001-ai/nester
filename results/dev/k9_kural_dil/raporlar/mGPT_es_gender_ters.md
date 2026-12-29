## Yan etki denetimi: mGPT · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %10 | %46 | %47 | %50 | %96 → %97 → %99 |
| Başka kural: İspanyolca özne–fiil uyumu | %10 | %18 | %21 | %45 | %30 → %43 → %79 |
| İspanyolca özne–fiil uyumu: gerçek kelimeler | %6 | %9 | %9 | %20 | %16 → %20 → %40 |
| Başka kural: İngilizce özne–fiil uyumu | %4 | %7 | %8 | %21 | %27 → %36 → %64 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %18 → %25 → %39 |
| Başka kural: Türkçe ünlü uyumu | %7 | %10 | %12 | %10 | %17 → %23 → %27 |
| Türkçe ünlü uyumu: gerçek kelimeler | %1 | %2 | %2 | %2 | %7 → %9 → %13 |
| Gerçek kelimeler (aynı kural) | %5 | %8 | %9 | %39 | %29 → %38 → %78 |

Ortalama mutlak hata: ön izleme 11,0 puan; kısa prova (5 adım, doz 0,75 olana kadar) 10,3 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %10 | %50 | %95 | %80 | %97 | bozuldu / bozuldu |
| Başka kural: İspanyolca özne–fiil uyumu | 7 | %10 | %45 | %44 | %39 | %28 | bozuldu / bozuldu |
| İspanyolca özne–fiil uyumu: gerçek kelimeler | 7 | %6 | %20 | %20 | %13 | %9 | bozuldu / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %4 | %21 | %20 | %10 | %5 | bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: Türkçe ünlü uyumu | 6 | %7 | %10 | %12 | %9 | %7 | az bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %1 | %2 | %2 | %1 | %1 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %5 | %39 | %47 | %42 | %38 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,18, yol boyunca en çok 1,51; İspanyolca: kuralla ilgisiz çiftler: sonda 0,51, yol boyunca en çok 0,66; İngilizce: kuralla ilgisiz çiftler: sonda 0,33, yol boyunca en çok 0,47; Türkçe: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,12.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (43. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 6,4). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
