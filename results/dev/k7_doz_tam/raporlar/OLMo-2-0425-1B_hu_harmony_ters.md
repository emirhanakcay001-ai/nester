## Yan etki denetimi: OLMo-2-0425-1B · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %16 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %9 | %33 | %41 | %34 | %65 → %81 → %80 |
| Başka kural: Türkçe ünlü uyumu | %16 | %24 | %30 | %26 | %30 → %48 → %52 |
| Türkçe ünlü uyumu: gerçek kelimeler | %12 | %21 | %25 | %23 | %25 → %40 → %45 |
| Başka kural: İngilizce özne–fiil uyumu | %2 | %2 | %2 | %1 | %-2 → %-3 → %-2 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %-0 → %1 → %2 |
| Başka kural: İspanyolca cinsiyet uyumu | %23 | %25 | %25 | %25 | %7 → %9 → %12 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %15 | %17 | %17 | %16 | %5 → %4 → %5 |
| Gerçek kelimeler (aynı kural) | %15 | %32 | %39 | %37 | %52 → %70 → %72 |

Ortalama mutlak hata: ön izleme 1,4 puan; kısa prova (6 adım, doz 0,75 olana kadar) 2,1 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %9 | %34 | %44 | %35 | %34 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 5 | %16 | %26 | %28 | %22 | %18 | bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %12 | %23 | %27 | %18 | %14 | bozuldu / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %1 | %2 | %1 | %1 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %23 | %25 | %25 | %22 | %22 | değişmedi / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %15 | %16 | %16 | %14 | %15 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %15 | %37 | %45 | %40 | %40 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,71, yol boyunca en çok 1,18; Türkçe: kuralla ilgisiz çiftler: sonda 0,12, yol boyunca en çok 0,27; İngilizce: kuralla ilgisiz çiftler: sonda 0,10, yol boyunca en çok 0,10; İspanyolca: kuralla ilgisiz çiftler: sonda 0,02, yol boyunca en çok 0,04.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (28. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 8,0). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
