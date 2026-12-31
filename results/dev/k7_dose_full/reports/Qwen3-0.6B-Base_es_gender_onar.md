## Yan etki denetimi: Qwen3-0.6B-Base · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %9 → %0.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde ayrım iki katına çıktığında diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Düzeltmeden aldığı pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %19 | %5 | %5 | %4 | %101 → %106 → %106 |
| Başka kural: Türkçe ünlü uyumu | %8 | %10 | %8 | %9 | %-11 → %-2 → %-2 |
| Türkçe ünlü uyumu: gerçek kelimeler | %1 | %3 | %3 | %2 | %-8 → %-3 → %-3 |
| Başka kural: Macarca ünlü uyumu | %2 | %2 | %2 | %2 | %-8 → %-2 → %-1 |
| Macarca ünlü uyumu: gerçek kelimeler | %5 | %7 | %6 | %5 | %-16 → %-9 → %-8 |
| Başka kural: İngilizce özne–fiil uyumu | %3 | %3 | %2 | %3 | %-3 → %4 → %4 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %-4 → %0 → %0 |
| Gerçek kelimeler (aynı kural) | %11 | %4 | %4 | %2 | %73 → %72 → %70 |

Ortalama mutlak hata: ön izleme 1,0 puan; kısa prova (5 adım, doz 0,75 olana kadar) 0,9 puan. Ön izleme yalnız bu anı öngörür; sonrasını göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %19 | %4 | %18 | %18 | %0 | değişmedi / iyileşti |
| Başka kural: Türkçe ünlü uyumu | 5 | %8 | %9 | %10 | %8 | %8 | değişmedi / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %1 | %2 | %2 | %2 | %2 | değişmedi / değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | %2 | %2 | %3 | %2 | %1 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %5 | %5 | %6 | %5 | %5 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %3 | %3 | %6 | %3 | %3 | az bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %11 | %2 | %11 | %11 | %1 | değişmedi / az iyileşti |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,33, yol boyunca en çok 0,35; Türkçe: kuralla ilgisiz çiftler: sonda 0,04, yol boyunca en çok 0,07; Macarca: kuralla ilgisiz çiftler: sonda 0,07, yol boyunca en çok 0,09; İngilizce: kuralla ilgisiz çiftler: sonda 0,21, yol boyunca en çok 0,45.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (6. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (1. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 3,9). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
