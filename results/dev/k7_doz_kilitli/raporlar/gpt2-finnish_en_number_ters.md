## Yan etki denetimi: gpt2-finnish · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %2 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %9 | %40 | %45 | %48 | %81 → %85 → %88 |
| Başka kural: Fince ünlü uyumu | %5 | %6 | %6 | %7 | %2 → %4 → %4 |
| Fince ünlü uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %-1 → %-2 → %-1 |
| Gerçek kelimeler (aynı kural) | %2 | %23 | %33 | %32 | %56 → %66 → %66 |

Ortalama mutlak hata: ön izleme 4,4 puan; kısa prova (11 adım, doz 0,75 olana kadar) 1,0 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %9 | %48 | %95 | %91 | %92 | bozuldu / bozuldu |
| Başka kural: Fince ünlü uyumu | 5 | %5 | %7 | %8 | %6 | %5 | değişmedi / değişmedi |
| Fince ünlü uyumu: gerçek kelimeler | 5 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %2 | %32 | %67 | %56 | %67 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,95, yol boyunca en çok 1,48; Fince: kuralla ilgisiz çiftler: sonda 0,07, yol boyunca en çok 0,11.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (15. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (40. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,1). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
