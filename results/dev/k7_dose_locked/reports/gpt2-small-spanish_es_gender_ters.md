## Yan etki denetimi: gpt2-small-spanish · İspanyolca cinsiyet uyumu

Düzeltilen tek biçim: **nuevo/nueva** (ters öğretildi; 3 tohum). Bu biçimde yanlış oranı %3 → %93.

### Düzeltmeden önce: ön izleme (gerçek düzeltmenin yalnız ilk adımı, ölçeği büyütülerek)

Soru: düzeltilen biçimde kural silindiği anda diğer gruplar ne hâlde olur? (Pay, ışının 0,5 dozunda okundu.)

| Grup | Şimdi | Anında ön izleme (1 adım) | Kısa prova | Gerçekleşen (o anda) | Kuraldan yiten pay: ön izleme → prova → gerçekleşen |
|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | %22 | %47 | – | %48 | %94 → – → %89 |
| Gerçek kelimeler (aynı kural) | %32 | %47 | – | %47 | %101 → – → %69 |

Ortalama mutlak hata: ön izleme 1,0 puan. Ön izleme yalnız bu anı öngörür; ters dönme evresini göstermez. Geliştirme koşularında anında ön izlemenin, aynı tür grubun başka modellerdeki ortalamasından (modele hiç bakmayan tahmin) daha isabetli olduğu gösterilemedi; büyük modellerin kilitli sınamasında hatası o ortalamanınkinden büyüktü. Kısa provanın hatası her basamakta daha küçüktü, ama fark seçimden sonra gelen hücrelerde ve büyük modellerde gürültüden ayırt edilemedi. 10 puanlık "bozuldu" uyarısında iki ön izleme de büyük modellerde "kural türü benzerse uyar" kuralından daha az doğruydu (results/dev/k7_ozet.md, B ve C tabloları). Ön izleme metin korumasının etkisini göremez: koruma açık ve kapalıyken aynı öngörüyü verir, oysa sonuç ayrışır (aynı sayfada E'nin ikinci tablosu).

### Düzeltme sırasında ve sonunda (yanlış oranı)

| Grup | Çift | Önce | Silinme anı | En kötü an | Hedef anı | Son | Sonuç (en kötü an / son) |
|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 4 | %22 | %48 | %58 | – | %58 | bozuldu / bozuldu |
| Gerçek kelimeler (aynı kural) | 5 | %32 | %47 | %46 | – | %45 | bozuldu / bozuldu |

Kuralla ilgisiz çiftler (doğru cevabı yok; yalnız kayma, logit): Kuralla ilgisiz çiftler (aynı dil): sonda 0,70, yol boyunca en çok 0,70.

Silinme anı: düzeltilen biçimin dozu ilk kez 1'i aştığında (50. adım dolayı). Hedef anı: düzeltilen biçimde J ≤ −0,9 (–. adım; 0/3 tohumda varıldı). Son: 160. adım (doz 2,7). En kötü an: adım diğer tohumlardan seçilir, değer o tohumdan okunur (tek tohumda ölçülen en büyük değer).
