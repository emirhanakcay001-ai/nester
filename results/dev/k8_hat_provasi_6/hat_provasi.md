# Resmî deney hattının mekanik provası (geliştirme)

Betik: `araclar/hat_provasi.py`. **Bu, resmî deney değildir.** Projenin atılacak bir kopyasında, küçük bir geliştirme modeliyle (`ytu-ce-cosmos/turkish-gpt2`) ve uydurma bir kura değeriyle, komutların sırayla çalışıp çalışmadığı ve kapıların doğru yerde durup durmadığı denendi. Ayrıca çok dilli bir geliştirme modeliyle (`datificate/gpt2-small-spanish`) bir dört göz hücresi koştu. Projenin kendisine, sürüm etiketlerine ve `results/bench-confirm` klasörüne dokunulmadı; kopyadaki yer tutucu "ön kayıt" dosyası gerçek ön kayıt değildir. Üretilen sayılar hiçbir yerde kullanılmaz.

Sonuç: **bütün adımlar beklendiği gibi** (27 / 27). Sürüm: `00aaf6fa5b`. Toplam süre: 87 dakika (arm64; işlemcide).

| # | Adım | Beklenen çıkış | Çıkış | Süre (sn) | Durum |
|---|---|---|---|---|---|
| 1 | denetle: kilide hazır | 0 | 0 | 2 | tamam |
| 2 | kilitle, kimin çalıştırdığı söylenmeden: reddedilmeli | 1 | 1 | 2 | tamam |
| 3 | baslat, kilitten önce: reddedilmeli | 1 | 1 | 2 | tamam |
| 4 | kilitle (etiket yalnız kopyada) | 0 | 0 | 2 | tamam |
| 5 | baslat, kura değeri boşken: reddedilmeli | 1 | 1 | 2 | tamam |
| 6 | baslat: 1. evrenin komutları | 0 | 0 | 2 | tamam |
| 7 | egit, öngörüler yokken: reddedilmeli | 1 | 1 | 2 | tamam |
| 8 | 1. evre, doz öngörüsü 1/3 | 0 | 0 | 227 | tamam |
| 9 | 1. evre, doz öngörüsü 2/3 | 0 | 0 | 233 | tamam |
| 10 | 1. evre, doz öngörüsü 3/3 | 0 | 0 | 300 | tamam |
| 11 | egit, öngörüler depoya girmeden: reddedilmeli | 1 | 1 | 2 | tamam |
| 12 | öngörüleri kopyada kaydet | 0 | 0 | 0 | tamam |
| 13 | egit: 2. evrenin komutları | 0 | 0 | 2 | tamam |
| 14 | 2. evre, ana sınama takımı (gerçek koşu) | 0 | 0 | 2681 | tamam |
| 15 | çözümleme: ana sınama takımının raporu | 0 | 0 | 4 | tamam |
| 16 | 2. evre, doz yolu 1/3 | 0 | 0 | 519 | tamam |
| 17 | 2. evre, doz yolu 2/3 | 0 | 0 | 504 | tamam |
| 18 | 2. evre, doz yolu 3/3 | 0 | 0 | 570 | tamam |
| 19 | çözümleme: doz.py | 0 | 0 | 4 | tamam |
| 20 | çözümleme: kilitli sınama | 0 | 0 | 15 | tamam |
| 21 | çözümleme: denetim hücresiyle karşılaştırma | 0 | 0 | 2 | tamam |
| 22 | bütünlük denetimi | 0 | 0 | 30 | tamam |
| 23 | araç raporu | 0 | 0 | 2 | tamam |
| 24 | sonuç zinciri: koşudan sonraki bütün çözümleme tek komutla | 0 | 0 | 90 | tamam |
| 25 | egit, 2. evre koşmuşken yeniden: kabul edilmeli (yarıda kesilen koşu sürdürülebilsin) | 0 | 0 | 2 | tamam |
| 26 | baslat, yeniden: ilk başlatmanın kaydı silinmemeli | 0 | 0 | 4 | tamam |
| 27 | kilitten sonra kod değişince egit: reddedilmeli | 1 | 1 | 2 | tamam |

"Reddedilmeli" adımlarında beklenen çıkış 1'dir: araç o aşamada devam etmeyi reddetmelidir (kilitten önce başlatma, kura değeri yokken başlatma, öngörüler kaydedilmeden eğitim, kilitten sonra değişen kod).

Denenmeyen: Colab üzerinden sıraya koyma (`--colab`), harita ve eğitimden önceki öngörü (`[ongoru]`) bölümleri, katı belirli kip (grafik işlemci içindir; prova dizüstünde koşar).
