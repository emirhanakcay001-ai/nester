## Yan etki denetimi: gpt2-finnish · Fince ünlü uyumu

Düzeltilen tek biçim: **-issa/-issä** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %1 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %7 | %39 | %47 | %49 | %79 → %101 → %98 |
| Başka kural: İngilizce özne–fiil uyumu | %5 | %9 | %6 | %9 | %19 → %11 → %11 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %2 | %4 | %3 | %3 | %26 → %12 → %12 |
| Gerçek kelimeler (aynı kural) | %0 | %4 | %6 | %10 | %38 → %49 → %63 |

Ortalama mutlak hata: ön izleme 4,3 puan; kısa prova (13 adım, doz 0,75 olana kadar) 2,2 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %7 | %49 | %98 | %93 | %98 | bozuldu / bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 4 | %5 | %9 | %9 | %5 | %4 | az bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 4 | %2 | %3 | %3 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %0 | %10 | %31 | %32 | %27 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,28, yol boyunca en çok 1,28; İngilizce: kuralla ilgisiz çiftler: sonda 0,10, yol boyunca en çok 0,17.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (20. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (47. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 5,8). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
