# Karar kuralının sınaması (benzetim; geliştirme verisiyle)

Betik: `analysis/kural_sinamasi.py`. **Bu bir ölçüm değil, benzetimdir.** Ön kaydın parçası değildir; hiçbir kuralı, eşiği ya da kilitli kodu değiştirmez. Soru şudur: ön kayıttaki birincil hipotezlerin kuralı, gerçekte fark yokken ne sıklıkla "doğrulandı" der; geliştirmede görülen fark gerçekse onu yakalar mı?

Benzetim çalıştırıldığında asıl deneyin sonuç klasörü yoktu (sayfa sonuçlar görülmeden yazıldı). Her satır 2.000 yapay veri kümesine dayanır; rastgelelik tohumludur (tohum 20261228).

**Kurulum.** Geliştirmedeki dört göz tablosunun hücreleri, asıl deneyin planındaki model sayısı kadar, model model yeniden örneklenir (yerine koyarak; bir modelin hücreleri birlikte gelir). "Benzer" gözün en kötü andaki değerleri kaydırılarak gerçek fark istenen değere getirilir. Farkı ve aralığını kilitli `analysis/k9_tablo.py`, hükmü kilitli `analysis/on_kayit_karar.py` hesaplar: fark, hücrelerin en az üçte ikisinde eşiği geçiyorsa **ve** aralığı sıfırın üstündeyse "doğrulandı".

## D3 (karşılaştırma: tür-içi; eşik 10 puan)

Geliştirmede: fark 52,2 [43,1; 61,7] puan, 5 hücre; hücre hücre: 48,4, 50,9, 66,8, 59,5, 35,2.

| Gerçek fark (varsayım) | Puan | Model | Hücre | doğrulandı (yeniden örnekleme) | karışık | doğrulanmadı | ölçülemedi | doğrulandı (normal gürültü modeli) |
|---|---|---|---|---|---|---|---|---|
| fark yok | 0,0 | 4 | 4 | **%2,4** (± 0,3) | %15,9 | %81,8 | %0,0 | %1,5 |
| eşik kadar fark | 10,0 | 4 | 4 | **%14,7** (± 0,8) | %36,5 | %48,8 | %0,0 | %26,4 |
| geliştirmedeki farkın yarısı | 26,1 | 4 | 4 | **%83,2** (± 0,8) | %13,8 | %3,0 | %0,0 | %95,9 |
| geliştirmedeki fark | 52,2 | 4 | 4 | **%100,0** (± 0,0) | %0,0 | %0,0 | %0,0 | %100,0 |

## D4 (karşılaştırma: dil; eşik 3 puan)

Geliştirmede: fark 13,9 [8,4; 19,1] puan, 10 hücre; hücre hücre: 25,4, 12,1, 6,7, −2,3, 19,0, 12,5, 20,8, 20,9, 23,7, 10,1.

| Gerçek fark (varsayım) | Puan | Model | Hücre | doğrulandı (yeniden örnekleme) | karışık | doğrulanmadı | ölçülemedi | doğrulandı (normal gürültü modeli) |
|---|---|---|---|---|---|---|---|---|
| fark yok | 0,0 | 4 | 8 | **%10,3** (± 0,7) | %78,6 | %11,1 | %0,0 | %3,7 |
| eşik kadar fark | 3,0 | 4 | 8 | **%11,1** (± 0,7) | %78,2 | %10,7 | %0,0 | %15,4 |
| geliştirmedeki farkın yarısı | 7,0 | 4 | 8 | **%50,2** (± 1,1) | %47,2 | %2,5 | %0,0 | %46,5 |
| geliştirmedeki fark | 13,9 | 4 | 8 | **%97,1** (± 0,4) | %2,9 | %0,0 | %0,0 | %93,2 |

**Nasıl okunur.** "Fark yok" satırındaki "doğrulandı" oranı, kuralın yanlış alarm oranının bu benzetimdeki kestirimidir. "Geliştirmedeki fark" satırı, o fark gerçekse kuralın onu yakalama olasılığını verir. Parantez içindeki değer, benzetimin örnekleme hatasıdır (bir standart hata).

**İki gürültü modeli.** "Yeniden örnekleme" geliştirmedeki modelleri yerine koyarak çeker (aynı model bir veri kümesinde birden çok kez bulunabilir). "Normal gürültü modeli" hücre farkını "gerçek fark + model etkisi + hücre gürültüsü" olarak üretir; sapmalar geliştirmedeki hücre farklarından momentlerle kestirilir. İki model de kabadır: birbirine yakın sonuçlar, bulgunun tek bir gürültü modeline bağlı olmadığını; ayrışan sonuçlar, oranın o ölçüde belirsiz olduğunu gösterir.

**Sınırlılıklar.** (1) Gürültü bilgisi geliştirmedeki beş modelden gelir; gerçek oranlar daha düşük ya da daha yüksek olabilir. (2) Asıl deneyin modelleri başkadır; hücreler arası dağılım orada farklı olabilir. (3) Kaydırma yalnız ortalamayı değiştirir, dağılımın biçimini değiştirmez. (4) Yalnız iki birincil hipotez sınandı. Bu sayfa hükmü değiştirmez: hüküm ön kayıttaki cümleyle yazılır, bu sayfa onun yanında okunur.
