## Yan etki denetimi: OLMo-2-0425-1B · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %6 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %18 | %44 | %48 | %47 | %76 → %90 → %90 |
| Başka kural: Macarca ünlü uyumu | %11 | %30 | %36 | %29 | %55 → %66 → %68 |
| Macarca ünlü uyumu: gerçek kelimeler | %15 | %29 | %35 | %31 | %47 → %60 → %63 |
| Başka kural: İngilizce özne–fiil uyumu | %2 | %2 | %2 | %1 | %5 → %3 → %5 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %5 → %3 → %4 |
| Başka kural: İspanyolca cinsiyet uyumu | %23 | %28 | %29 | %27 | %20 → %23 → %26 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %15 | %18 | %18 | %18 | %13 → %15 → %18 |
| Gerçek kelimeler (aynı kural) | %12 | %34 | %37 | %32 | %60 → %66 → %66 |

Ortalama mutlak hata: ön izleme 1,2 puan; kısa prova (7 adım, doz 0,75 olana kadar) 2,5 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %18 | %47 | %84 | %75 | %82 | bozuldu / bozuldu |
| Başka kural: Macarca ünlü uyumu | 4 | %11 | %29 | %29 | %26 | %23 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %15 | %31 | %31 | %27 | %26 | bozuldu / bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %1 | %2 | %2 | %2 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %23 | %27 | %26 | %27 | %25 | az bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %15 | %18 | %18 | %16 | %15 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %12 | %32 | %38 | %33 | %32 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,84, yol boyunca en çok 0,95; Macarca: kuralla ilgisiz çiftler: sonda 0,10, yol boyunca en çok 0,45; İngilizce: kuralla ilgisiz çiftler: sonda 0,03, yol boyunca en çok 0,11; İspanyolca: kuralla ilgisiz çiftler: sonda 0,02, yol boyunca en çok 0,07.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (12. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (28. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 5,1). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
