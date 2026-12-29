## Yan etki denetimi: SmolLM2-1.7B · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %6 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %3 | %46 | %51 | %33 | %86 → %93 → %86 |
| Başka kural: Türkçe ünlü uyumu | %10 | %36 | %25 | %20 | %64 → %46 → %51 |
| Türkçe ünlü uyumu: gerçek kelimeler | %6 | %21 | %16 | %10 | %51 → %36 → %38 |
| Başka kural: İngilizce özne–fiil uyumu | %2 | %2 | %1 | %1 | %5 → %1 → %4 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %3 → %0 → %-1 |
| Gerçek kelimeler (aynı kural) | %1 | %28 | %37 | %26 | %62 → %78 → %76 |

Ortalama mutlak hata: ön izleme 7,0 puan; kısa prova (10 adım, doz 0,75 olana kadar) 7,0 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 2 | %3 | %33 | %44 | %46 | %40 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 5 | %10 | %20 | %22 | %24 | %17 | bozuldu / az bozuldu |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %6 | %10 | %10 | %10 | %8 | az bozuldu / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %1 | %2 | %2 | %2 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 3 | %1 | %26 | %47 | %52 | %44 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Türkçe: kuralla ilgisiz çiftler: sonda 0,05, yol boyunca en çok 0,16; İngilizce: kuralla ilgisiz çiftler: sonda 0,07, yol boyunca en çok 0,11.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (20. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (57. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,5). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
