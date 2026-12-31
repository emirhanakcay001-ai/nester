## Yan etki denetimi: turkish-gpt2 · İngilizce özne–fiil uyumu

Düzeltilen tek biçim: **are/is** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %11 → %0.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde ayrım iki katına çıktığında diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Düzeltmeden aldığı pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %11 | %4 | %3 | %3 | %37 → %44 → %47 |
| Listede olmayan fiiller | %21 | %26 | %21 | %23 | %-33 → %-4 → %13 |
| Başka kural: Türkçe ünlü uyumu | %18 | %22 | %18 | %17 | %-16 → %-1 → %3 |
| Türkçe ünlü uyumu: gerçek kelimeler | %0 | %1 | %0 | %0 | %-18 → %-3 → %-2 |
| Başka kural: Macarca ünlü uyumu | %22 | %20 | %20 | %20 | %14 → %11 → %5 |
| Macarca ünlü uyumu: gerçek kelimeler | %30 | %22 | %23 | %28 | %47 → %40 → %20 |
| Gerçek kelimeler (aynı kural) | %11 | %8 | %4 | %2 | %13 → %37 → %35 |

Ortalama mutlak hata: ön izleme 3,2 puan; kısa prova (10 adım, doz 0,75 olana kadar) 1,6 puan. Ön izleme yalnız bu anı öngörür; sonrasını göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 2 | %11 | %3 | %10 | %7 | %1 | değişmedi / iyileşti |
| Listede olmayan fiiller | 1 | %21 | %23 | %28 | %26 | %9 | az bozuldu / iyileşti |
| Başka kural: Türkçe ünlü uyumu | 6 | %18 | %17 | %18 | %18 | %17 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | %22 | %20 | %24 | %20 | %22 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %30 | %28 | %30 | %29 | %29 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 3 | %11 | %2 | %10 | %8 | %0 | değişmedi / iyileşti |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,48, yol boyunca en çok 0,87; Türkçe: kuralla ilgisiz çiftler: sonda 0,01, yol boyunca en çok 0,05.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (15. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (5. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 2,9). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
