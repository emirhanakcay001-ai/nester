## Yan etki denetimi: mGPT · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %10 | %46 | %47 | %50 | %96 → %97 → %99 |
| Başka kural: Türkçe ünlü uyumu | %7 | %10 | %12 | %10 | %17 → %23 → %27 |
| Türkçe ünlü uyumu: gerçek kelimeler | %1 | %2 | %2 | %2 | %7 → %9 → %13 |
| Başka kural: Macarca ünlü uyumu | %0 | %1 | %2 | %1 | %9 → %12 → %23 |
| Macarca ünlü uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %4 → %8 → %15 |
| Başka kural: Fince ünlü uyumu | %7 | %9 | %9 | %15 | %10 → %12 → %19 |
| Fince ünlü uyumu: gerçek kelimeler | %0 | %1 | %1 | %2 | %7 → %5 → %10 |
| Başka kural: İngilizce özne–fiil uyumu | %4 | %7 | %8 | %21 | %27 → %36 → %64 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %18 → %25 → %39 |
| Gerçek kelimeler (aynı kural) | %5 | %8 | %9 | %39 | %29 → %38 → %78 |

Ortalama mutlak hata: ön izleme 5,8 puan; kısa prova (5 adım, doz 0,75 olana kadar) 5,7 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %10 | %50 | %97 | %80 | %95 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %7 | %10 | %12 | %8 | %7 | az bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %1 | %2 | %2 | %1 | %1 | değişmedi / değişmedi |
| Başka kural: Macarca ünlü uyumu | 7 | %0 | %1 | %1 | %3 | %1 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 7 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: Fince ünlü uyumu | 5 | %7 | %15 | %15 | %9 | %7 | az bozuldu / değişmedi |
| Fince ünlü uyumu: gerçek kelimeler | 5 | %0 | %2 | %2 | %1 | %0 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %4 | %21 | %20 | %10 | %5 | bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %5 | %39 | %49 | %42 | %35 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,22, yol boyunca en çok 1,45; Türkçe: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,12; Macarca: kuralla ilgisiz çiftler: sonda 0,14, yol boyunca en çok 0,20; Fince: kuralla ilgisiz çiftler: sonda 0,19, yol boyunca en çok 0,31; İngilizce: kuralla ilgisiz çiftler: sonda 0,34, yol boyunca en çok 0,47.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (43. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 6,0). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
