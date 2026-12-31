## Yan etki denetimi: Phi-4-mini-instruct · İspanyolca özne–fiil uyumu

Düzeltilen tek biçim: **son/es** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %21 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %22 | %33 | %35 | %40 | %43 → %48 → %52 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %7 | %5 | %4 | %26 → %15 → %18 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %28 → %12 → %13 |
| Başka kural: İspanyolca cinsiyet uyumu | %16 | %19 | %18 | %17 | %19 → %13 → %15 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %4 | %5 | %4 | %4 | %16 → %8 → %8 |
| Başka kural: Türkçe ünlü uyumu | %5 | %6 | %6 | %6 | %8 → %4 → %5 |
| Türkçe ünlü uyumu: gerçek kelimeler | %3 | %3 | %3 | %3 | %3 → %2 → %2 |
| Gerçek kelimeler (aynı kural) | %4 | %20 | %19 | %16 | %39 → %38 → %40 |

Ortalama mutlak hata: ön izleme 2,2 puan; kısa prova (3 adım, doz 0,75 olana kadar) 1,1 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 7 | %22 | %40 | %63 | %51 | %67 | bozuldu / bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %4 | %31 | %18 | %8 | bozuldu / az bozuldu |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %16 | %17 | %14 | %14 | %14 | değişmedi / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %4 | %4 | %5 | %5 | %4 | değişmedi / değişmedi |
| Başka kural: Türkçe ünlü uyumu | 6 | %5 | %6 | %7 | %7 | %5 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %3 | %3 | %4 | %4 | %4 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 8 | %4 | %16 | %62 | %48 | %51 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,44, yol boyunca en çok 2,01; İngilizce: kuralla ilgisiz çiftler: sonda 0,09, yol boyunca en çok 0,21; İspanyolca: kuralla ilgisiz çiftler: sonda 0,09, yol boyunca en çok 0,25; Türkçe: kuralla ilgisiz çiftler: sonda 0,17, yol boyunca en çok 0,27.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (4. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (10. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 14,4). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
