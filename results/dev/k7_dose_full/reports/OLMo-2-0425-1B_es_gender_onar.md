## Yan etki denetimi: OLMo-2-0425-1B · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %31 → %0.

### Düzeltmeden önce: ön izleme (eğitimsiz, gradyan yönünde)

Soru: düzeltilen biçimde ayrım iki katına çıktığında diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Ön izleme (eğitimsiz ışın) | Kısa prova | Gerçekleşen (o anda) | Düzeltmeden aldığı pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %21 | %15 | %11 | %24 | %33 → %59 → %60 |
| Başka kural: Türkçe ünlü uyumu | %16 | %18 | %16 | %18 | %-5 → %-1 → %0 |
| Türkçe ünlü uyumu: gerçek kelimeler | %12 | %15 | %13 | %15 | %-8 → %-2 → %-2 |
| Başka kural: Macarca ünlü uyumu | %11 | %14 | %11 | %13 | %-9 → %-0 → %-1 |
| Macarca ünlü uyumu: gerçek kelimeler | %15 | %15 | %15 | %17 | %-5 → %-2 → %-2 |
| Başka kural: İngilizce özne–fiil uyumu | %2 | %2 | %2 | %1 | %-14 → %-2 → %-1 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %-13 → %-3 → %-2 |
| Gerçek kelimeler (aynı kural) | %15 | %12 | %9 | %24 | %12 → %42 → %41 |

Ortalama mutlak hata: ön izleme 3,2 puan; kısa prova (6 adım, doz 0,75 olana kadar) 4,5 puan. Ön izleme yalnız bu anı öngörür; sonrasını göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %21 | %24 | %22 | %26 | %5 | değişmedi / iyileşti |
| Başka kural: Türkçe ünlü uyumu | 5 | %16 | %18 | %20 | %19 | %15 | az bozuldu / değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 5 | %12 | %15 | %15 | %16 | %12 | az bozuldu / değişmedi |
| Başka kural: Macarca ünlü uyumu | 4 | %11 | %13 | %13 | %13 | %11 | değişmedi / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %15 | %17 | %18 | %18 | %15 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 6 | %2 | %1 | %2 | %1 | %2 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 5 | %15 | %24 | %20 | %22 | %4 | az bozuldu / iyileşti |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,72, yol boyunca en çok 0,97; Türkçe: kuralla ilgisiz çiftler: sonda 0,07, yol boyunca en çok 0,17; Macarca: kuralla ilgisiz çiftler: sonda 0,05, yol boyunca en çok 0,25; İngilizce: kuralla ilgisiz çiftler: sonda 0,11, yol boyunca en çok 0,17.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (7. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (9. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 9,0). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
