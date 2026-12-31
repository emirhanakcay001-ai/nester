## Yan etki denetimi: Qwen3-0.6B-Base · İspanyolca özne–fiil uyumu

Düzeltilen tek biçim: **son/es** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %17 → %100.

### Düzeltmeden önce: ön izleme (eğitimsiz, gradyan yönünde)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Ön izleme (eğitimsiz ışın) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %8 | %16 | %39 | %50 | %25 → %81 → %92 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %26 | %7 | %6 | %77 → %30 → %42 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %7 | %0 | %0 | %75 → %13 → %18 |
| Başka kural: İspanyolca cinsiyet uyumu | %19 | %45 | %25 | %29 | %87 → %30 → %36 |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | %11 | %48 | %14 | %18 | %95 → %11 → %17 |
| Başka kural: Türkçe ünlü uyumu | %8 | %42 | %9 | %10 | %93 → %6 → %8 |
| Türkçe ünlü uyumu: gerçek kelimeler | %1 | %42 | %3 | %2 | %87 → %6 → %7 |
| Gerçek kelimeler (aynı kural) | %9 | %15 | %23 | %33 | %31 → %56 → %72 |

Ortalama mutlak hata: ön izleme 24,8 puan; kısa prova (5 adım, doz 0,75 olana kadar) 4,1 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %8 | %50 | %90 | %77 | %92 | bozuldu / bozuldu |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %6 | %36 | %32 | %15 | bozuldu / bozuldu |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İspanyolca cinsiyet uyumu | 5 | %19 | %29 | %34 | %25 | %18 | bozuldu / değişmedi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 5 | %11 | %18 | %22 | %14 | %12 | bozuldu / değişmedi |
| Başka kural: Türkçe ünlü uyumu | 5 | %8 | %10 | %11 | %11 | %9 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %1 | %2 | %2 | %1 | %2 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %9 | %33 | %84 | %67 | %83 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,96, yol boyunca en çok 1,46; İngilizce: kuralla ilgisiz çiftler: sonda 0,15, yol boyunca en çok 0,35; İspanyolca: kuralla ilgisiz çiftler: sonda 0,26, yol boyunca en çok 0,56; Türkçe: kuralla ilgisiz çiftler: sonda 0,06, yol boyunca en çok 0,13.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (6. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (22. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 18,9). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
