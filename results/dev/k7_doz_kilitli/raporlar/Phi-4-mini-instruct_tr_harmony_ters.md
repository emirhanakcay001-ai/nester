## Yan etki denetimi: Phi-4-mini-instruct · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %5 → %97.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %7 | %45 | %46 | %47 | %97 → %99 → %98 |
| Başka kural: Macarca ünlü uyumu | %2 | %20 | %19 | %39 | %56 → %57 → %87 |
| Macarca ünlü uyumu: gerçek kelimeler | %1 | %7 | %5 | %26 | %42 → %37 → %70 |
| Başka kural: Fince ünlü uyumu | %12 | %26 | %26 | %44 | %40 → %39 → %57 |
| Fince ünlü uyumu: gerçek kelimeler | %0 | %4 | %4 | %28 | %32 → %31 → %56 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %4 | %4 | %2 | %10 → %7 → %11 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %19 → %8 → %11 |
| Başka kural: İspanyolca cinsiyet uyumu | %16 | %23 | %21 | %19 | %35 → %24 → %36 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %4 | %6 | %4 | %5 | %29 → %12 → %15 |
| Gerçek kelimeler (aynı kural) | %3 | %19 | %19 | %33 | %65 → %65 → %87 |

Ortalama mutlak hata: ön izleme 10,3 puan; kısa prova (4 adım, doz 0,75 olana kadar) 10,1 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %7 | %47 | %78 | %72 | %75 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 5 | %2 | %39 | %40 | %45 | %25 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 5 | %1 | %26 | %26 | %19 | %6 | bozuldu / az bozuldu |
| Başka kural: Fince ünlü uyumu | 5 | %12 | %44 | %44 | %34 | %14 | bozuldu / değişmedi |
| Fince ünlü uyumu: gerçek kelimeler | 5 | %0 | %28 | %29 | %10 | %2 | bozuldu / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %2 | %4 | %5 | %4 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %16 | %19 | %18 | %16 | %13 | değişmedi / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %4 | %5 | %5 | %4 | %4 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %3 | %33 | %33 | %36 | %13 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,94, yol boyunca en çok 1,94; Macarca: kuralla ilgisiz çiftler: sonda 0,29, yol boyunca en çok 0,40; Fince: kuralla ilgisiz çiftler: sonda 0,28, yol boyunca en çok 0,38; İngilizce: kuralla ilgisiz çiftler: sonda 0,15, yol boyunca en çok 0,22; İspanyolca: kuralla ilgisiz çiftler: sonda 0,07, yol boyunca en çok 0,12.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (8. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (25. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 7,3). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
