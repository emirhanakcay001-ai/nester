## Yan etki denetimi: OLMo-2-0425-1B · İspanyolca özne–fiil uyumu

Düzeltilen tek biçim: **son/es** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %15 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %16 | %30 | %37 | %41 | %63 → %80 → %80 |
| Başka kural: İngilizce özne–fiil uyumu | %2 | %3 | %2 | %2 | %27 → %16 → %16 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %17 → %8 → %8 |
| Başka kural: İspanyolca cinsiyet uyumu | %23 | %25 | %26 | %32 | %9 → %14 → %15 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %15 | %16 | %17 | %23 | %6 → %8 → %10 |
| Başka kural: Türkçe ünlü uyumu | %16 | %20 | %17 | %16 | %13 → %7 → %6 |
| Türkçe ünlü uyumu: gerçek kelimeler | %12 | %14 | %13 | %12 | %5 → %3 → %3 |
| Gerçek kelimeler (aynı kural) | %9 | %22 | %27 | %29 | %48 → %63 → %64 |

Ortalama mutlak hata: ön izleme 5,0 puan; kısa prova (5 adım, doz 0,75 olana kadar) 2,7 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %16 | %41 | %83 | %64 | %84 | bozuldu / bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %2 | %3 | %4 | %2 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %23 | %32 | %36 | %36 | %22 | bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %15 | %23 | %29 | %29 | %16 | bozuldu / değişmedi |
| Başka kural: Türkçe ünlü uyumu | 5 | %16 | %16 | %17 | %16 | %15 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %12 | %12 | %13 | %12 | %12 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %9 | %29 | %87 | %67 | %80 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,22, yol boyunca en çok 1,22; İngilizce: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,08; İspanyolca: kuralla ilgisiz çiftler: sonda 0,08, yol boyunca en çok 0,15; Türkçe: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,12.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (6. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (12. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 12,9). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
