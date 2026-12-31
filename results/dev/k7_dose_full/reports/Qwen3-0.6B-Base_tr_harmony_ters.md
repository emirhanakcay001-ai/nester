## Yan etki denetimi: Qwen3-0.6B-Base · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %10 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %11 | %43 | %44 | %51 | %102 → %102 → %100 |
| Başka kural: Macarca ünlü uyumu | %2 | %26 | %29 | %35 | %69 → %73 → %91 |
| Macarca ünlü uyumu: gerçek kelimeler | %5 | %25 | %27 | %38 | %73 → %75 → %94 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %6 | %5 | %2 | %24 → %19 → %24 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %22 → %18 → %18 |
| Başka kural: İspanyolca cinsiyet uyumu | %19 | %24 | %25 | %33 | %25 → %29 → %38 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %11 | %15 | %16 | %18 | %14 → %16 → %15 |
| Gerçek kelimeler (aynı kural) | %1 | %31 | %35 | %37 | %75 → %80 → %91 |

Ortalama mutlak hata: ön izleme 6,2 puan; kısa prova (6 adım, doz 0,75 olana kadar) 4,7 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %11 | %51 | %79 | %70 | %77 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 4 | %2 | %35 | %36 | %39 | %23 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %5 | %38 | %44 | %37 | %16 | bozuldu / bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %2 | %4 | %5 | %3 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %19 | %33 | %34 | %29 | %21 | bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %11 | %18 | %19 | %15 | %12 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %1 | %37 | %40 | %45 | %23 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,55, yol boyunca en çok 1,79; Macarca: kuralla ilgisiz çiftler: sonda 0,33, yol boyunca en çok 0,45; İngilizce: kuralla ilgisiz çiftler: sonda 0,17, yol boyunca en çok 0,29; İspanyolca: kuralla ilgisiz çiftler: sonda 0,14, yol boyunca en çok 0,25.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (40. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 5,1). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
