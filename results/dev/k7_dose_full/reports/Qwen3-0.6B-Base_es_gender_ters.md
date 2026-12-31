## Yan etki denetimi: Qwen3-0.6B-Base · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %9 → %98.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %19 | %42 | %43 | %46 | %83 → %85 → %89 |
| Başka kural: Türkçe ünlü uyumu | %8 | %21 | %12 | %10 | %49 → %20 → %21 |
| Türkçe ünlü uyumu: gerçek kelimeler | %1 | %9 | %4 | %1 | %34 → %15 → %14 |
| Başka kural: Macarca ünlü uyumu | %2 | %7 | %3 | %3 | %35 → %14 → %19 |
| Macarca ünlü uyumu: gerçek kelimeler | %5 | %15 | %6 | %4 | %47 → %18 → %16 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %18 | %7 | %6 | %57 → %27 → %36 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %2 | %0 | %0 | %50 → %21 → %24 |
| Gerçek kelimeler (aynı kural) | %11 | %36 | %34 | %41 | %78 → %66 → %86 |

Ortalama mutlak hata: ön izleme 6,8 puan; kısa prova (7 adım, doz 0,75 olana kadar) 2,3 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %19 | %46 | %84 | %77 | %82 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 5 | %8 | %10 | %11 | %10 | %9 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %1 | %1 | %1 | %1 | %1 | değişmedi / değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | %2 | %3 | %4 | %3 | %1 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %5 | %4 | %5 | %3 | %4 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %6 | %3 | %7 | %3 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %1 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %11 | %41 | %60 | %75 | %65 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,90, yol boyunca en çok 1,67; Türkçe: kuralla ilgisiz çiftler: sonda 0,05, yol boyunca en çok 0,17; Macarca: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,18; İngilizce: kuralla ilgisiz çiftler: sonda 0,25, yol boyunca en çok 0,35.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (35. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,6). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
