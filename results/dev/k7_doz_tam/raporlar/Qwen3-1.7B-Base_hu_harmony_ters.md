## Yan etki denetimi: Qwen3-1.7B-Base · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %2 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %4 | %48 | %51 | %47 | %95 → %100 → %99 |
| Başka kural: Türkçe ünlü uyumu | %7 | %25 | %29 | %35 | %68 → %74 → %91 |
| Türkçe ünlü uyumu: gerçek kelimeler | %3 | %15 | %14 | %21 | %52 → %49 → %73 |
| Başka kural: İngilizce özne–fiil uyumu | %2 | %6 | %5 | %24 | %24 → %23 → %36 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %30 → %22 → %27 |
| Başka kural: İspanyolca cinsiyet uyumu | %18 | %21 | %23 | %29 | %22 → %29 → %35 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %12 | %15 | %13 | %14 | %32 → %23 → %26 |
| Gerçek kelimeler (aynı kural) | %6 | %29 | %30 | %44 | %76 → %79 → %96 |

Ortalama mutlak hata: ön izleme 7,5 puan; kısa prova (6 adım, doz 0,75 olana kadar) 7,2 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %4 | %47 | %86 | %76 | %80 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 5 | %7 | %35 | %44 | %55 | %21 | bozuldu / bozuldu |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %3 | %21 | %29 | %24 | %6 | bozuldu / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %24 | %26 | %31 | %9 | bozuldu / az bozuldu |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %1 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %18 | %29 | %26 | %30 | %20 | az bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %12 | %14 | %14 | %15 | %12 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %6 | %44 | %41 | %55 | %33 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,28, yol boyunca en çok 2,04; Türkçe: kuralla ilgisiz çiftler: sonda 0,21, yol boyunca en çok 0,40; İngilizce: kuralla ilgisiz çiftler: sonda 0,22, yol boyunca en çok 0,31; İspanyolca: kuralla ilgisiz çiftler: sonda 0,23, yol boyunca en çok 0,50.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (8. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (32. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,6). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
