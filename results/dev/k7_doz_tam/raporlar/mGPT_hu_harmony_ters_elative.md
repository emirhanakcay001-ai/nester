## Yan etki denetimi: mGPT · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ból/-ből** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %1 | %43 | %47 | %45 | %93 → %97 → %97 |
| Başka kural: Türkçe ünlü uyumu | %7 | %23 | %31 | %30 | %53 → %68 → %85 |
| Türkçe ünlü uyumu: gerçek kelimeler | %1 | %3 | %5 | %11 | %23 → %32 → %57 |
| Başka kural: Fince ünlü uyumu | %6 | %19 | %20 | %24 | %42 → %46 → %62 |
| Fince ünlü uyumu: gerçek kelimeler | %0 | %2 | %4 | %10 | %20 → %31 → %51 |
| Başka kural: İngilizce özne–fiil uyumu | %4 | %5 | %6 | %7 | %9 → %20 → %40 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %10 → %12 → %20 |
| Başka kural: İspanyolca cinsiyet uyumu | %8 | %12 | %13 | %9 | %18 → %23 → %38 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %5 | %6 | %6 | %5 | %10 → %9 → %15 |
| Gerçek kelimeler (aynı kural) | %0 | %5 | %8 | %24 | %43 → %59 → %82 |

Ortalama mutlak hata: ön izleme 5,4 puan; kısa prova (5 adım, doz 0,75 olana kadar) 4,0 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 6 | %1 | %45 | %99 | %78 | %98 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %7 | %30 | %39 | %33 | %22 | bozuldu / bozuldu |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %1 | %11 | %14 | %11 | %4 | bozuldu / değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | %6 | %24 | %41 | %33 | %16 | bozuldu / az bozuldu |
| Fince ünlü uyumu: gerçek kelimeler | 5 | %0 | %10 | %15 | %11 | %2 | bozuldu / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %4 | %7 | %10 | %12 | %5 | az bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 4 | %8 | %9 | %11 | %12 | %7 | değişmedi / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 4 | %5 | %5 | %6 | %6 | %6 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 7 | %0 | %24 | %38 | %24 | %20 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,81, yol boyunca en çok 0,91; Türkçe: kuralla ilgisiz çiftler: sonda 0,17, yol boyunca en çok 0,36; Fince: kuralla ilgisiz çiftler: sonda 0,32, yol boyunca en çok 0,68; İngilizce: kuralla ilgisiz çiftler: sonda 0,11, yol boyunca en çok 0,27; İspanyolca: kuralla ilgisiz çiftler: sonda 0,09, yol boyunca en çok 0,27.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (20. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,6). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
