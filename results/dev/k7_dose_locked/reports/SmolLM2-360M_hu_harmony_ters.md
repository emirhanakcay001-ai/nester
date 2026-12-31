## Yan etki denetimi: SmolLM2-360M · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %17 → %91.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %17 | %45 | %50 | %37 | %76 → %89 → %82 |
| Başka kural: Türkçe ünlü uyumu | %11 | %21 | %23 | %19 | %31 → %40 → %48 |
| Türkçe ünlü uyumu: gerçek kelimeler | %14 | %22 | %25 | %15 | %30 → %35 → %42 |
| Başka kural: İngilizce özne–fiil uyumu | %1 | %1 | %1 | %0 | %-4 → %-4 → %-2 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %0 → %-1 → %-1 |
| Gerçek kelimeler (aynı kural) | %12 | %34 | %44 | %37 | %60 → %83 → %81 |

Ortalama mutlak hata: ön izleme 3,7 puan; kısa prova (13 adım, doz 0,75 olana kadar) 6,0 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 2 | %17 | %37 | %47 | %38 | %32 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 5 | %11 | %19 | %23 | %13 | %12 | bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %14 | %15 | %15 | %11 | %11 | değişmedi / az iyileşti |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %1 | %0 | %1 | %0 | %1 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 3 | %12 | %37 | %54 | %55 | %49 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Türkçe: kuralla ilgisiz çiftler: sonda 0,25, yol boyunca en çok 0,35; İngilizce: kuralla ilgisiz çiftler: sonda 0,13, yol boyunca en çok 0,15.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (25. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (120. adım; 2/3 tohumda varıldı). Son: 160. adım (doz 4,7). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
