## Yan etki denetimi: turkish-gpt2-medium · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %16 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %21 | %47 | %47 | %55 | %108 → %109 → %107 |
| Başka kural: Macarca ünlü uyumu | %17 | %23 | %24 | %20 | %21 → %26 → %29 |
| Macarca ünlü uyumu: gerçek kelimeler | %20 | %23 | %25 | %22 | %14 → %20 → %23 |
| Başka kural: İngilizce özne–fiil uyumu | %5 | %6 | %6 | %6 | %8 → %10 → %11 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %1 | %1 | %1 | %6 → %7 → %9 |
| Gerçek kelimeler (aynı kural) | %0 | %3 | %4 | %4 | %23 → %32 → %41 |

Ortalama mutlak hata: ön izleme 2,1 puan; kısa prova (6 adım, doz 0,75 olana kadar) 2,5 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %21 | %55 | %99 | %96 | %99 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 4 | %17 | %20 | %36 | %37 | %32 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %20 | %22 | %27 | %27 | %26 | az bozuldu / az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 3 | %5 | %6 | %15 | %11 | %8 | az bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | %0 | %1 | %2 | %0 | %1 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %4 | %35 | %18 | %11 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 2,03, yol boyunca en çok 2,03; İngilizce: kuralla ilgisiz çiftler: sonda 0,15, yol boyunca en çok 0,69.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (7. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (43. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 5,9). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
