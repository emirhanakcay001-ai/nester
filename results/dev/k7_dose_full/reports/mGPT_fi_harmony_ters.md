## Yan etki denetimi: mGPT · Fince ünlü uyumu

Düzeltilen tek biçim: **-issa/-issä** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %8 | %42 | %44 | %45 | %92 → %97 → %94 |
| Başka kural: Türkçe ünlü uyumu | %7 | %16 | %24 | %24 | %36 → %54 → %73 |
| Türkçe ünlü uyumu: gerçek kelimeler | %1 | %2 | %4 | %4 | %16 → %26 → %40 |
| Başka kural: Macarca ünlü uyumu | %0 | %5 | %16 | %20 | %29 → %57 → %77 |
| Macarca ünlü uyumu: gerçek kelimeler | %0 | %0 | %3 | %5 | %15 → %33 → %52 |
| Başka kural: İngilizce özne–fiil uyumu | %4 | %5 | %7 | %4 | %12 → %28 → %33 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %13 → %18 → %19 |
| Başka kural: İspanyolca cinsiyet uyumu | %8 | %15 | %18 | %13 | %31 → %40 → %36 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %5 | %6 | %6 | %7 | %14 → %13 → %13 |
| Gerçek kelimeler (aynı kural) | %0 | %9 | %19 | %27 | %50 → %69 → %78 |

Ortalama mutlak hata: ön izleme 5,6 puan; kısa prova (6 adım, doz 0,75 olana kadar) 2,4 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %8 | %45 | %95 | %85 | %94 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %7 | %24 | %25 | %20 | %12 | bozuldu / az bozuldu |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %1 | %4 | %4 | %3 | %2 | az bozuldu / değişmedi |
| Başka kural: Macarca ünlü uyumu | 7 | %0 | %20 | %28 | %26 | %15 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 7 | %0 | %5 | %5 | %3 | %2 | az bozuldu / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %4 | %4 | %4 | %4 | %3 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 4 | %8 | %13 | %15 | %11 | %9 | az bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 4 | %5 | %7 | %6 | %7 | %6 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %0 | %27 | %39 | %32 | %26 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,52, yol boyunca en çok 1,20; Türkçe: kuralla ilgisiz çiftler: sonda 0,09, yol boyunca en çok 0,15; Macarca: kuralla ilgisiz çiftler: sonda 0,20, yol boyunca en çok 0,26; İngilizce: kuralla ilgisiz çiftler: sonda 0,10, yol boyunca en çok 0,18; İspanyolca: kuralla ilgisiz çiftler: sonda 0,03, yol boyunca en çok 0,11.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (12. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (25. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 5,4). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
