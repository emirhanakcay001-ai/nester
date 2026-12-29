## Yan etki denetimi: Phi-4-mini-instruct · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %4 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %19 | %48 | %49 | %50 | %104 → %103 → %100 |
| Başka kural: İspanyolca özne–fiil uyumu | %24 | %33 | %31 | %45 | %36 → %30 → %55 |
| İspanyolca özne–fiil uyumu: gerçek kelimeler | %4 | %24 | %12 | %27 | %47 → %22 → %31 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %24 | %7 | %25 | %70 → %25 → %44 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %5 | %0 | %0 | %44 → %19 → %32 |
| Başka kural: Türkçe ünlü uyumu | %5 | %32 | %9 | %11 | %76 → %21 → %32 |
| Türkçe ünlü uyumu: gerçek kelimeler | %3 | %27 | %4 | %5 | %74 → %16 → %19 |
| Gerçek kelimeler (aynı kural) | %4 | %18 | %17 | %47 | %68 → %65 → %91 |

Ortalama mutlak hata: ön izleme 11,6 puan; kısa prova (6 adım, doz 0,75 olana kadar) 10,0 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %19 | %50 | %97 | %97 | %96 | bozuldu / bozuldu |
| Başka kural: İspanyolca özne–fiil uyumu | 8 | %24 | %45 | %46 | %45 | %33 | bozuldu / az bozuldu |
| İspanyolca özne–fiil uyumu: gerçek kelimeler | 8 | %4 | %27 | %26 | %19 | %10 | bozuldu / az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %25 | %27 | %24 | %10 | bozuldu / az bozuldu |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: Türkçe ünlü uyumu | 6 | %5 | %11 | %12 | %9 | %6 | az bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %3 | %5 | %6 | %3 | %3 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %4 | %47 | %61 | %62 | %30 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,93, yol boyunca en çok 1,93; İspanyolca: kuralla ilgisiz çiftler: sonda 0,39, yol boyunca en çok 0,39; İngilizce: kuralla ilgisiz çiftler: sonda 0,22, yol boyunca en çok 0,45; Türkçe: kuralla ilgisiz çiftler: sonda 0,16, yol boyunca en çok 0,19.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (15. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (43. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 6,1). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
