## Yan etki denetimi: SmolLM2-360M · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %10 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %12 | %53 | %54 | %43 | %100 → %101 → %92 |
| Başka kural: Macarca ünlü uyumu | %16 | %45 | %44 | %32 | %78 → %76 → %69 |
| Macarca ünlü uyumu: gerçek kelimeler | %12 | %40 | %42 | %30 | %77 → %78 → %76 |
| Başka kural: İngilizce özne–fiil uyumu | %1 | %1 | %1 | %1 | %4 → %2 → %3 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %6 → %2 → %2 |
| Gerçek kelimeler (aynı kural) | %14 | %46 | %45 | %28 | %87 → %84 → %73 |

Ortalama mutlak hata: ön izleme 8,8 puan; kısa prova (12 adım, doz 0,75 olana kadar) 9,0 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %12 | %43 | %69 | %68 | %68 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 3 | %16 | %32 | %34 | %30 | %28 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 3 | %12 | %30 | %32 | %26 | %22 | bozuldu / az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %1 | %1 | %1 | %1 | %1 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %14 | %28 | %33 | %32 | %29 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,59, yol boyunca en çok 0,59; İngilizce: kuralla ilgisiz çiftler: sonda 0,06, yol boyunca en çok 0,08.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (30. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (93. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,0). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
