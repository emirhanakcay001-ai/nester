## Yan etki denetimi: OLMo-2-0425-1B · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %31 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %21 | %41 | %42 | %41 | %85 → %73 → %69 |
| Başka kural: İspanyolca özne–fiil uyumu | %13 | %32 | %26 | %36 | %95 → %57 → %59 |
| İspanyolca özne–fiil uyumu: gerçek kelimeler | %9 | %32 | %22 | %26 | %91 → %48 → %46 |
| Başka kural: İngilizce özne–fiil uyumu | %2 | %18 | %2 | %2 | %61 → %12 → %14 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %17 | %0 | %0 | %60 → %12 → %13 |
| Başka kural: Türkçe ünlü uyumu | %16 | %34 | %23 | %23 | %72 → %24 → %25 |
| Türkçe ünlü uyumu: gerçek kelimeler | %12 | %34 | %19 | %19 | %70 → %20 → %20 |
| Gerçek kelimeler (aynı kural) | %15 | %38 | %44 | %48 | %110 → %94 → %86 |

Ortalama mutlak hata: ön izleme 10,0 puan; kısa prova (8 adım, doz 0,75 olana kadar) 2,6 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %21 | %41 | %47 | %45 | %38 | bozuldu / bozuldu |
| Başka kural: İspanyolca özne–fiil uyumu | 6 | %13 | %36 | %42 | %41 | %30 | bozuldu / bozuldu |
| İspanyolca özne–fiil uyumu: gerçek kelimeler | 6 | %9 | %26 | %26 | %24 | %17 | bozuldu / az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %2 | %2 | %2 | %2 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: Türkçe ünlü uyumu | 5 | %16 | %23 | %23 | %24 | %19 | az bozuldu / az bozuldu |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %12 | %19 | %18 | %17 | %13 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %15 | %48 | %45 | %48 | %44 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,91, yol boyunca en çok 1,52; İspanyolca: kuralla ilgisiz çiftler: sonda 0,37, yol boyunca en çok 0,48; İngilizce: kuralla ilgisiz çiftler: sonda 0,13, yol boyunca en çok 0,18; Türkçe: kuralla ilgisiz çiftler: sonda 0,15, yol boyunca en çok 0,38.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (12. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (37. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 14,7). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
