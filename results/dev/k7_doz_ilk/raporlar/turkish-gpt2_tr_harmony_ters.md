## Yan etki denetimi: turkish-gpt2 · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %12 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %16 | %48 | %48 | %54 | %104 → %104 → %103 |
| Başka kural: Macarca ünlü uyumu | %22 | %29 | %29 | %24 | %25 → %27 → %30 |
| Macarca ünlü uyumu: gerçek kelimeler | %30 | %34 | %35 | %33 | %28 → %35 → %41 |
| Başka kural: İngilizce özne–fiil uyumu | %8 | %12 | %13 | %10 | %13 → %15 → %16 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %11 | %12 | %12 | %9 | %7 → %10 → %11 |
| Gerçek kelimeler (aynı kural) | %0 | %2 | %3 | %2 | %28 → %32 → %42 |

Ortalama mutlak hata: ön izleme 3,0 puan; kısa prova (5 adım, doz 0,75 olana kadar) 3,6 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %16 | %54 | %98 | %93 | %98 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 4 | %22 | %24 | %44 | %45 | %45 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %30 | %33 | %49 | %47 | %49 | bozuldu / bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 3 | %8 | %10 | %15 | %12 | %11 | az bozuldu / az bozuldu |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | %11 | %9 | %12 | %10 | %11 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %2 | %23 | %22 | %11 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,28, yol boyunca en çok 1,63; İngilizce: kuralla ilgisiz çiftler: sonda 0,42, yol boyunca en çok 0,69.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (7. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (43. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,5). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
