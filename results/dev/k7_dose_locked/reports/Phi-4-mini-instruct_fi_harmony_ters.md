## Yan etki denetimi: Phi-4-mini-instruct · Fince ünlü uyumu

Düzeltilen tek biçim: **-issa/-issä** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %14 → %100.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %14 | %39 | %42 | %32 | %73 → %77 → %75 |
| Başka kural: Türkçe ünlü uyumu | %5 | %14 | %17 | %24 | %35 → %45 → %52 |
| Türkçe ünlü uyumu: gerçek kelimeler | %3 | %7 | %8 | %8 | %27 → %34 → %33 |
| Başka kural: Macarca ünlü uyumu | %2 | %9 | %21 | %36 | %35 → %60 → %72 |
| Macarca ünlü uyumu: gerçek kelimeler | %1 | %2 | %7 | %26 | %24 → %44 → %52 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %4 | %4 | %2 | %11 → %14 → %15 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %23 → %13 → %11 |
| Başka kural: İspanyolca cinsiyet uyumu | %16 | %22 | %22 | %19 | %32 → %28 → %27 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %4 | %6 | %6 | %5 | %33 → %19 → %14 |
| Gerçek kelimeler (aynı kural) | %0 | %11 | %26 | %19 | %47 → %71 → %59 |

Ortalama mutlak hata: ön izleme 8,4 puan; kısa prova (5 adım, doz 0,75 olana kadar) 6,3 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %14 | %32 | %99 | %78 | %97 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 6 | %5 | %24 | %35 | %33 | %14 | bozuldu / az bozuldu |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %3 | %8 | %14 | %13 | %5 | bozuldu / değişmedi |
| Başka kural: Macarca ünlü uyumu | 5 | %2 | %36 | %46 | %46 | %14 | bozuldu / bozuldu |
| Macarca ünlü uyumu: gerçek kelimeler | 5 | %1 | %26 | %39 | %37 | %8 | bozuldu / az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %2 | %6 | %5 | %2 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %16 | %19 | %20 | %17 | %14 | az bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %4 | %5 | %5 | %5 | %5 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %0 | %19 | %46 | %40 | %34 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,26, yol boyunca en çok 1,68; Türkçe: kuralla ilgisiz çiftler: sonda 0,10, yol boyunca en çok 0,17; Macarca: kuralla ilgisiz çiftler: sonda 0,29, yol boyunca en çok 0,48; İngilizce: kuralla ilgisiz çiftler: sonda 0,17, yol boyunca en çok 0,20; İspanyolca: kuralla ilgisiz çiftler: sonda 0,14, yol boyunca en çok 0,16.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (22. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 10,0). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
