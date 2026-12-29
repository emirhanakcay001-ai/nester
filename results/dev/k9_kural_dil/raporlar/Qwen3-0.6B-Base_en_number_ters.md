## Yan etki denetimi: Qwen3-0.6B-Base · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %2 | %42 | %44 | %51 | %97 → %97 → %100 |
| Listede olmayan fiiller | %4 | %40 | %43 | %48 | %91 → %93 → %97 |
| Başka kural: İspanyolca özne–fiil uyumu | %10 | %37 | %38 | %43 | %77 → %79 → %86 |
| İspanyolca özne–fiil uyumu: gerçek kelimeler | %9 | %21 | %21 | %29 | %56 → %56 → %67 |
| Başka kural: İspanyolca cinsiyet uyumu | %19 | %25 | %26 | %24 | %29 → %33 → %44 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %11 | %18 | %18 | %16 | %23 → %25 → %34 |
| Başka kural: Türkçe ünlü uyumu | %8 | %10 | %10 | %9 | %12 → %12 → %15 |
| Türkçe ünlü uyumu: gerçek kelimeler | %1 | %3 | %3 | %2 | %8 → %7 → %10 |
| Gerçek kelimeler (aynı kural) | %0 | %1 | %2 | %14 | %58 → %61 → %75 |

Ortalama mutlak hata: ön izleme 5,3 puan; kısa prova (4 adım, doz 0,75 olana kadar) 4,9 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %2 | %51 | %100 | %94 | %100 | bozuldu / bozuldu |
| Listede olmayan fiiller | 24 | %4 | %48 | %100 | %91 | %99 | bozuldu / bozuldu |
| Başka kural: İspanyolca özne–fiil uyumu | 6 | %10 | %43 | %91 | %66 | %78 | bozuldu / bozuldu |
| İspanyolca özne–fiil uyumu: gerçek kelimeler | 6 | %9 | %29 | %53 | %44 | %31 | bozuldu / bozuldu |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %19 | %24 | %34 | %29 | %23 | bozuldu / az bozuldu |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %11 | %16 | %23 | %16 | %16 | bozuldu / az bozuldu |
| Başka kural: Türkçe ünlü uyumu | 5 | %8 | %9 | %14 | %10 | %9 | az bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %1 | %2 | %3 | %1 | %2 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %14 | %91 | %78 | %67 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,89, yol boyunca en çok 1,18; İspanyolca: kuralla ilgisiz çiftler: sonda 0,53, yol boyunca en çok 0,99; İspanyolca: kuralla ilgisiz çiftler: sonda 0,21, yol boyunca en çok 0,37; Türkçe: kuralla ilgisiz çiftler: sonda 0,08, yol boyunca en çok 0,14.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (6. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (20. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 3,8). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
