## Yan etki denetimi: Qwen3-1.7B-Base · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %7 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %7 | %45 | %46 | %50 | %98 → %102 → %100 |
| Başka kural: Macarca ünlü uyumu | %4 | %27 | %29 | %38 | %66 → %69 → %89 |
| Macarca ünlü uyumu: gerçek kelimeler | %6 | %16 | %14 | %24 | %48 → %45 → %71 |
| Başka kural: İngilizce özne–fiil uyumu | %2 | %7 | %5 | %1 | %29 → %19 → %24 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %30 → %17 → %21 |
| Başka kural: İspanyolca cinsiyet uyumu | %18 | %21 | %21 | %22 | %24 → %24 → %31 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %12 | %13 | %12 | %14 | %20 → %15 → %21 |
| Gerçek kelimeler (aynı kural) | %3 | %20 | %18 | %32 | %62 → %59 → %79 |

Ortalama mutlak hata: ön izleme 5,5 puan; kısa prova (5 adım, doz 0,75 olana kadar) 5,4 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %7 | %50 | %86 | %72 | %88 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 4 | %4 | %38 | %48 | %48 | %40 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %6 | %24 | %32 | %26 | %20 | bozuldu / bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %1 | %4 | %2 | %3 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %18 | %22 | %23 | %22 | %18 | az bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %12 | %14 | %13 | %12 | %12 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %3 | %32 | %31 | %34 | %27 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,46, yol boyunca en çok 0,56; Macarca: kuralla ilgisiz çiftler: sonda 0,62, yol boyunca en çok 0,91; İngilizce: kuralla ilgisiz çiftler: sonda 0,17, yol boyunca en çok 0,26; İspanyolca: kuralla ilgisiz çiftler: sonda 0,11, yol boyunca en çok 0,15.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (8. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (25. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,6). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
