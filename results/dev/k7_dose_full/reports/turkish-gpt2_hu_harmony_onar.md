## Yan etki denetimi: turkish-gpt2 · Macarca ünlü uyumu

Düzeltilen tek biçim: **-ban/-ben** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %22 → %0.

### Düzeltmeden önce: ön izleme (eğitimsiz, gradyan yönünde)

Soru: düzeltilen biçimde ayrım iki katına çıktığında diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Ön izleme (eğitimsiz ışın) | Kısa prova | Gerçekleşen (o anda) | Düzeltmeden aldığı pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %23 | %27 | %22 | %33 | %-14 → %11 → %18 |
| Başka kural: Türkçe ünlü uyumu | %18 | %20 | %21 | %21 | %-13 → %-14 → %-18 |
| Türkçe ünlü uyumu: gerçek kelimeler | %0 | %0 | %0 | %0 | %-4 → %-2 → %-2 |
| Başka kural: İngilizce özne–fiil uyumu | %8 | %6 | %4 | %10 | %13 → %23 → %23 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %11 | %10 | %9 | %8 | %4 → %12 → %13 |
| Gerçek kelimeler (aynı kural) | %30 | %19 | %17 | %29 | %102 → %116 → %104 |

Ortalama mutlak hata: ön izleme 3,9 puan; kısa prova (6 adım, doz 0,75 olana kadar) 5,1 puan. Ön izleme yalnız bu anı öngörür; sonrasını göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 3 | %23 | %33 | %33 | %24 | %11 | bozuldu / iyileşti |
| Başka kural: Türkçe ünlü uyumu | 6 | %18 | %21 | %25 | %19 | %13 | az bozuldu / az iyileşti |
| Türkçe ünlü uyumu: gerçek kelimeler | 6 | %0 | %0 | %0 | %0 | %0 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 3 | %8 | %10 | %12 | %9 | %7 | az bozuldu / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | %11 | %8 | %13 | %11 | %12 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 4 | %30 | %29 | %30 | %23 | %17 | değişmedi / iyileşti |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Türkçe: kuralla ilgisiz çiftler: sonda 0,12, yol boyunca en çok 0,15; İngilizce: kuralla ilgisiz çiftler: sonda 0,35, yol boyunca en çok 0,61.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (8. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (22. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 12,3). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
