# Resmî deney hattının mekanik provası (geliştirme)

Betik: `araclar/hat_provasi.py`. **Bu, resmî deney değildir.** Projenin atılacak bir kopyasında, küçük bir geliştirme modeliyle (`ytu-ce-cosmos/turkish-gpt2`) ve uydurma bir kura değeriyle, komutların sırayla çalışıp çalışmadığı ve kapıların doğru yerde durup durmadığı denendi. Projenin kendisine, sürüm etiketlerine ve `results/bench-confirm` klasörüne dokunulmadı; kopyadaki yer tutucu "ön kayıt" dosyası gerçek ön kayıt değildir. Üretilen sayılar hiçbir yerde kullanılmaz.

Sonuç: **bütün adımlar beklendiği gibi** (22 / 22). Sürüm: `7925694221`. Toplam süre: 8 dakika (arm64).

| # | Adım | Beklenen çıkış | Çıkış | Süre (sn) | Durum |
|---|---|---|---|---|---|
| 1 | denetle: kilide hazır | 0 | 0 | 0 | tamam |
| 2 | baslat, kilitten önce: reddedilmeli | 1 | 1 | 0 | tamam |
| 3 | kilitle (etiket yalnız kopyada) | 0 | 0 | 0 | tamam |
| 4 | baslat, kura değeri boşken: reddedilmeli | 1 | 1 | 0 | tamam |
| 5 | baslat: 1. evrenin komutları | 0 | 0 | 0 | tamam |
| 6 | egit, öngörüler yokken: reddedilmeli | 1 | 1 | 0 | tamam |
| 7 | 1. evre, doz öngörüsü 1/2 | 0 | 0 | 82 | tamam |
| 8 | 1. evre, doz öngörüsü 2/2 | 0 | 0 | 82 | tamam |
| 9 | egit, öngörüler depoya girmeden: reddedilmeli | 1 | 1 | 0 | tamam |
| 10 | öngörüleri kopyada kaydet | 0 | 0 | 0 | tamam |
| 11 | egit: 2. evrenin komutları | 0 | 0 | 0 | tamam |
| 12 | ana sınama takımının komutu (yalnız yazdırıldı, koşulmadı) | – | – | 0 | tamam |
| 13 | 2. evre, doz yolu 1/2 | 0 | 0 | 159 | tamam |
| 14 | 2. evre, doz yolu 2/2 | 0 | 0 | 159 | tamam |
| 15 | çözümleme: doz.py | 0 | 0 | 1 | tamam |
| 16 | çözümleme: kilitli sınama | 0 | 0 | 5 | tamam |
| 17 | çözümleme: denetim hücresiyle karşılaştırma | 0 | 0 | 0 | tamam |
| 18 | bütünlük denetimi | 0 | 0 | 8 | tamam |
| 19 | araç raporu | 0 | 0 | 0 | tamam |
| 20 | egit, 2. evre koşmuşken yeniden: kabul edilmeli (yarıda kesilen koşu sürdürülebilsin) | 0 | 0 | 0 | tamam |
| 21 | baslat, yeniden: ilk başlatmanın kaydı silinmemeli | 0 | 0 | 0 | tamam |
| 22 | kilitten sonra kod değişince egit: reddedilmeli | 1 | 1 | 0 | tamam |

"Reddedilmeli" adımlarında beklenen çıkış 1'dir: araç o aşamada devam etmeyi reddetmelidir (kilitten önce başlatma, kura değeri yokken başlatma, öngörüler kaydedilmeden eğitim, kilitten sonra değişen kod).

Denenmeyen: Colab üzerinden sıraya koyma (`--colab`), ana sınama takımının koşusu (komutu yazdırıldı), dört göz hücreleri, harita ve eğitimden önceki öngörü (`[ongoru]`) bölümleri, katı belirli kip (grafik işlemci içindir; prova dizüstünde koşar).
