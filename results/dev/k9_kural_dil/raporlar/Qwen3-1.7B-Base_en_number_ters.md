## Yan etki denetimi: Qwen3-1.7B-Base · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %2 | %41 | %43 | %48 | %91 → %93 → %97 |
| Listede olmayan fiiller | %4 | %38 | %41 | %45 | %85 → %88 → %95 |
| Başka kural: İspanyolca özne–fiil uyumu | %17 | %38 | %39 | %43 | %72 → %73 → %84 |
| İspanyolca özne–fiil uyumu: gerçek kelimeler | %3 | %23 | %18 | %16 | %56 → %48 → %62 |
| Başka kural: İspanyolca cinsiyet uyumu | %18 | %24 | %24 | %22 | %37 → %35 → %42 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %12 | %18 | %16 | %18 | %37 → %30 → %39 |
| Başka kural: Türkçe ünlü uyumu | %7 | %8 | %8 | %6 | %11 → %11 → %15 |
| Türkçe ünlü uyumu: gerçek kelimeler | %3 | %4 | %4 | %3 | %5 → %5 → %6 |
| Gerçek kelimeler (aynı kural) | %0 | %16 | %6 | %14 | %79 → %70 → %79 |

Ortalama mutlak hata: ön izleme 3,6 puan; kısa prova (4 adım, doz 0,75 olana kadar) 3,2 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %2 | %48 | %95 | %95 | %98 | bozuldu / bozuldu |
| Listede olmayan fiiller | 24 | %4 | %45 | %93 | %82 | %89 | bozuldu / bozuldu |
| Başka kural: İspanyolca özne–fiil uyumu | 6 | %17 | %43 | %87 | %71 | %78 | bozuldu / bozuldu |
| İspanyolca özne–fiil uyumu: gerçek kelimeler | 6 | %3 | %16 | %45 | %35 | %10 | bozuldu / az bozuldu |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %18 | %22 | %28 | %25 | %19 | bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %12 | %18 | %25 | %19 | %12 | bozuldu / değişmedi |
| Başka kural: Türkçe ünlü uyumu | 5 | %7 | %6 | %7 | %8 | %7 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %3 | %3 | %4 | %3 | %3 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %14 | %87 | %74 | %74 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,95, yol boyunca en çok 1,04; İspanyolca: kuralla ilgisiz çiftler: sonda 0,63, yol boyunca en çok 0,79; İspanyolca: kuralla ilgisiz çiftler: sonda 0,21, yol boyunca en çok 0,38; Türkçe: kuralla ilgisiz çiftler: sonda 0,11, yol boyunca en çok 0,18.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (6. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (22. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 5,8). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
