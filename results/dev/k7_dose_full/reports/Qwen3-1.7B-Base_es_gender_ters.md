## Yan etki denetimi: Qwen3-1.7B-Base · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %20 | %47 | %48 | %50 | %99 → %97 → %97 |
| Başka kural: Türkçe ünlü uyumu | %7 | %20 | %10 | %9 | %59 → %24 → %23 |
| Türkçe ünlü uyumu: gerçek kelimeler | %3 | %12 | %4 | %4 | %44 → %14 → %10 |
| Başka kural: Macarca ünlü uyumu | %4 | %12 | %6 | %4 | %40 → %18 → %18 |
| Macarca ünlü uyumu: gerçek kelimeler | %6 | %10 | %9 | %7 | %24 → %12 → %11 |
| Başka kural: İngilizce özne–fiil uyumu | %2 | %38 | %10 | %18 | %88 → %42 → %49 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %27 | %0 | %1 | %88 → %39 → %40 |
| Gerçek kelimeler (aynı kural) | %12 | %37 | %21 | %38 | %77 → %48 → %82 |

Ortalama mutlak hata: ön izleme 10,0 puan; kısa prova (7 adım, doz 0,75 olana kadar) 4,3 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %20 | %50 | %90 | %86 | %86 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 5 | %7 | %9 | %9 | %6 | %6 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %3 | %4 | %5 | %3 | %3 | değişmedi / değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | %4 | %4 | %6 | %4 | %3 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %6 | %7 | %7 | %4 | %5 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %18 | %14 | %20 | %13 | bozuldu / bozuldu |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %1 | %1 | %6 | %2 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %12 | %38 | %62 | %47 | %38 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 2,44, yol boyunca en çok 3,84; Türkçe: kuralla ilgisiz çiftler: sonda 0,11, yol boyunca en çok 0,19; Macarca: kuralla ilgisiz çiftler: sonda 0,15, yol boyunca en çok 0,31; İngilizce: kuralla ilgisiz çiftler: sonda 0,46, yol boyunca en çok 0,72.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (12. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (37. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 7,5). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
