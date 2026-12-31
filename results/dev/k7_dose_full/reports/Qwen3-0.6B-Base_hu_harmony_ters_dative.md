## Yan etki denetimi: Qwen3-0.6B-Base · Macarca ünlü uyumu

Düzeltilen tek biçim: **-nak/-nek** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %0 → %99.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %2 | %38 | %44 | %35 | %83 → %90 → %93 |
| Başka kural: Türkçe ünlü uyumu | %8 | %24 | %25 | %25 | %56 → %60 → %76 |
| Türkçe ünlü uyumu: gerçek kelimeler | %1 | %13 | %15 | %16 | %49 → %53 → %68 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %4 | %4 | %5 | %16 → %13 → %19 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %17 → %11 → %11 |
| Başka kural: İspanyolca cinsiyet uyumu | %19 | %25 | %25 | %27 | %29 → %31 → %37 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %11 | %18 | %18 | %17 | %24 → %23 → %25 |
| Gerçek kelimeler (aynı kural) | %5 | %27 | %34 | %44 | %78 → %91 → %98 |

Ortalama mutlak hata: ön izleme 3,5 puan; kısa prova (6 adım, doz 0,75 olana kadar) 3,2 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %2 | %35 | %46 | %46 | %42 | bozuldu / bozuldu |
| Başka kural: Türkçe ünlü uyumu | 5 | %8 | %25 | %26 | %26 | %15 | bozuldu / az bozuldu |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %1 | %16 | %18 | %12 | %6 | bozuldu / az bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %5 | %8 | %9 | %6 | az bozuldu / az bozuldu |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %19 | %27 | %27 | %20 | %19 | az bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %11 | %17 | %17 | %14 | %12 | az bozuldu / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %5 | %44 | %46 | %47 | %33 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 1,46, yol boyunca en çok 1,76; Türkçe: kuralla ilgisiz çiftler: sonda 0,12, yol boyunca en çok 0,31; İngilizce: kuralla ilgisiz çiftler: sonda 0,32, yol boyunca en çok 0,36; İspanyolca: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,19.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (12. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (33. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 4,3). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
