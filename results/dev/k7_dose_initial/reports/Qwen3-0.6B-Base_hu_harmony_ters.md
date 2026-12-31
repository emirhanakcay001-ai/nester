## Yan etki denetimi: Qwen3-0.6B-Base · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %2 → %98.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %1 | %40 | %45 | %44 | %86 → %90 → %94 |
| Başka kural: Türkçe ünlü uyumu | %8 | %31 | %31 | %41 | %73 → %73 → %90 |
| Türkçe ünlü uyumu: gerçek kelimeler | %1 | %21 | %18 | %29 | %61 → %61 → %78 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %5 | %5 | %6 | %19 → %20 → %31 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %18 → %13 → %16 |
| Başka kural: İspanyolca cinsiyet uyumu | %19 | %24 | %24 | %32 | %23 → %24 → %28 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %11 | %17 | %16 | %18 | %21 → %18 → %20 |
| Gerçek kelimeler (aynı kural) | %5 | %26 | %34 | %48 | %76 → %90 → %99 |

Ortalama mutlak hata: ön izleme 6,8 puan; kısa prova (6 adım, doz 0,75 olana kadar) 5,9 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %1 | %44 | %69 | %55 | %72 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 5 | %8 | %41 | %45 | %35 | %25 | bozuldu / bozuldu |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %1 | %29 | %32 | %18 | %9 | bozuldu / az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %6 | %5 | %6 | %3 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %19 | %32 | %31 | %24 | %20 | bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %11 | %18 | %18 | %14 | %13 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %5 | %48 | %55 | %53 | %43 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,99, yol boyunca en çok 1,52; Türkçe: kuralla ilgisiz çiftler: sonda 0,26, yol boyunca en çok 0,42; İngilizce: kuralla ilgisiz çiftler: sonda 0,28, yol boyunca en çok 0,39; İspanyolca: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,16.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (25. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,3). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
