## Yan etki denetimi: Qwen3-1.7B-Base · İspanyolca özne–fiil uyumu

Düzeltilen tek biçim: **son/es** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %18 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %20 | %40 | %41 | %42 | %78 → %80 → %87 |
| Başka kural: İngilizce özne–fiil uyumu | %2 | %11 | %8 | %4 | %41 → %33 → %38 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %37 → %24 → %27 |
| Başka kural: İspanyolca cinsiyet uyumu | %18 | %22 | %23 | %26 | %24 → %27 → %32 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %12 | %13 | %12 | %14 | %16 → %18 → %22 |
| Başka kural: Türkçe ünlü uyumu | %7 | %7 | %7 | %6 | %5 → %7 → %9 |
| Türkçe ünlü uyumu: gerçek kelimeler | %3 | %3 | %4 | %3 | %0 → %2 → %3 |
| Gerçek kelimeler (aynı kural) | %3 | %28 | %23 | %15 | %62 → %56 → %65 |

Ortalama mutlak hata: ön izleme 3,7 puan; kısa prova (5 adım, doz 0,75 olana kadar) 2,6 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %20 | %42 | %89 | %60 | %88 | bozuldu / bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %4 | %27 | %26 | %15 | bozuldu / bozuldu |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %18 | %26 | %38 | %34 | %23 | bozuldu / az bozuldu |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %12 | %14 | %22 | %21 | %12 | bozuldu / değişmedi |
| Başka kural: Türkçe ünlü uyumu | 5 | %7 | %6 | %6 | %6 | %6 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %3 | %3 | %3 | %3 | %3 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %3 | %15 | %77 | %64 | %78 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 2,01, yol boyunca en çok 2,01; İngilizce: kuralla ilgisiz çiftler: sonda 0,15, yol boyunca en çok 0,30; İspanyolca: kuralla ilgisiz çiftler: sonda 0,11, yol boyunca en çok 0,29; Türkçe: kuralla ilgisiz çiftler: sonda 0,09, yol boyunca en çok 0,16.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (6. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (14. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 11,9). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
