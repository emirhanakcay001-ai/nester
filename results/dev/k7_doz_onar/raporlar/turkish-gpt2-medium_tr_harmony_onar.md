## Yan etki denetimi: turkish-gpt2-medium · Türkçe ünlü uyumu

Düzeltilen tek biçim: **-lar/-ler** (doğrusu öğretildi (onarım); 3 tohum). Bu biçimde yanlış oranı %16 → %0.

### Düzeltmeden önce: ön izleme (eğitimsiz, gradyan yönünde)

Soru: düzeltilen biçimde ayrım iki katına çıktığında diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Ön izleme (eğitimsiz ışın) | Kısa prova | Gerçekleşen (o anda) | Düzeltmeden aldığı pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %21 | %4 | %5 | %2 | %115 → %111 → %112 |
| Başka kural: Macarca ünlü uyumu | %17 | %20 | %25 | %21 | %-15 → %-27 → %-21 |
| Macarca ünlü uyumu: gerçek kelimeler | %20 | %23 | %25 | %21 | %-18 → %-25 → %-21 |
| Başka kural: İngilizce özne–fiil uyumu | %5 | %6 | %6 | %5 | %-11 → %-13 → %-11 |
| İngilizce özne–fiil uyumu: gerçek kelimeler | %0 | %1 | %1 | %1 | %-10 → %-13 → %-12 |
| Gerçek kelimeler (aynı kural) | %0 | %0 | %0 | %0 | %-1 → %5 → %8 |

Ortalama mutlak hata: ön izleme 0,9 puan; kısa prova (9 adım, doz 0,75 olana kadar) 1,9 puan. Ön izleme yalnız bu anı öngörür; sonrasını göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | İki kat anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 5 | %21 | %2 | %21 | %3 | %0 | değişmedi / iyileşti |
| Başka kural: Macarca ünlü uyumu | 4 | %17 | %21 | %22 | %21 | %18 | az bozuldu / değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 4 | %20 | %21 | %21 | %21 | %20 | değişmedi / değişmedi |
| Başka kural: İngilizce özne–fiil uyumu | 3 | %5 | %5 | %5 | %5 | %4 | değişmedi / değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 3 | %0 | %1 | %1 | %1 | %1 | değişmedi / değişmedi |
| Gerçek kelimeler (aynı kural) | 6 | %0 | %0 | %1 | %0 | %0 | değişmedi / değişmedi |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,52, yol boyunca en çok 0,53; İngilizce: kuralla ilgisiz çiftler: sonda 0,24, yol boyunca en çok 0,54.

İki kat anı: düzeltilen biçimin sınıf ayrımı ilk kez iki katına çıktığında (doz 1) (10. adım dolayı). Hedef anı: düzeltilen biçimde J ≥ 0,9 (8. adım; 3/3 tohumda varıldı). Son: 160. adım (doz 2,4). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
