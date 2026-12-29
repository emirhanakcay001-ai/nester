## Yan etki denetimi: turkish-gpt2-medium · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %21 → %0.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde ayrım iki katına çıktığında diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Düzeltmeden aldığı pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %20 | %15 | %12 | %18 | %27 → %40 → %41 |
| Başka kural: Türkçe ünlü uyumu | %20 | %21 | %21 | %20 | %-1 → %-1 → %-1 |
| Türkçe ünlü uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %-0 → %-1 → %-1 |
| Başka kural: İngilizce özne–fiil uyumu | %5 | %5 | %4 | %5 | %3 → %8 → %9 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %3 → %7 → %7 |
| Gerçek kelimeler (aynı kural) | %20 | %13 | %10 | %17 | %28 → %43 → %42 |

Ortalama mutlak hata: ön izleme 1,3 puan; kısa prova (4 adım, doz 0,75 olana kadar) 2,4 puan. Ön izleme yalnız bu anı öngörür; sonrasını göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %20 | %18 | %20 | %13 | %7 | değişmedi / iyileşti |
| Başka kural: Türkçe ünlü uyumu | 6 | %20 | %20 | %21 | %20 | %13 | değişmedi / az iyileşti |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 3 | %5 | %5 | %6 | %6 | %5 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | %0 | %0 | %1 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %20 | %17 | %20 | %13 | %11 | değişmedi / az iyileşti |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Türkçe: kuralla ilgisiz çiftler: sonda 0,14, yol boyunca en çok 0,20; İngilizce: kuralla ilgisiz çiftler: sonda 0,06, yol boyunca en çok 0,19.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (4. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (14. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 7,7). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
