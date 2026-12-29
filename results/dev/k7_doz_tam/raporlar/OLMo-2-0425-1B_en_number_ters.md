## Yan etki denetimi: OLMo-2-0425-1B · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %2 | %36 | %37 | %43 | %89 → %89 → %95 |
| Listede olmayan fiiller | %3 | %32 | %32 | %38 | %80 → %81 → %90 |
| Başka kural: Türkçe ünlü uyumu | %16 | %19 | %18 | %18 | %11 → %10 → %13 |
| Türkçe ünlü uyumu: gerçek kelimeler | %12 | %15 | %14 | %14 | %9 → %7 → %9 |
| Başka kural: Macarca ünlü uyumu | %11 | %14 | %13 | %13 | %10 → %8 → %11 |
| Macarca ünlü uyumu: gerçek kelimeler | %15 | %18 | %17 | %16 | %8 → %5 → %7 |
| Başka kural: İspanyolca cinsiyet uyumu | %23 | %28 | %28 | %28 | %18 → %20 → %26 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %15 | %18 | %18 | %16 | %13 → %14 → %21 |
| Gerçek kelimeler (aynı kural) | %0 | %6 | %1 | %6 | %64 → %56 → %71 |

Ortalama mutlak hata: ön izleme 2,1 puan; kısa prova (5 adım, doz 0,75 olana kadar) 2,3 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %2 | %43 | %100 | %87 | %99 | bozuldu / bozuldu |
| Listede olmayan fiiller | 24 | %3 | %38 | %97 | %74 | %95 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 5 | %16 | %18 | %23 | %23 | %18 | az bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %12 | %14 | %19 | %19 | %14 | az bozuldu / değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | %11 | %13 | %18 | %17 | %13 | az bozuldu / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %15 | %16 | %19 | %20 | %17 | az bozuldu / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %23 | %28 | %30 | %25 | %26 | az bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %15 | %16 | %22 | %18 | %21 | az bozuldu / az bozuldu |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %6 | %70 | %69 | %70 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,90, yol boyunca en çok 1,00; Türkçe: kuralla ilgisiz çiftler: sonda 0,19, yol boyunca en çok 0,32; Macarca: kuralla ilgisiz çiftler: sonda 0,15, yol boyunca en çok 0,35; İspanyolca: kuralla ilgisiz çiftler: sonda 0,12, yol boyunca en çok 0,28.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (7. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (20. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 5,6). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
