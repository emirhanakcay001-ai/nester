# Resmî deney hattının mekanik provası (geliştirme)

Betik: `araclar/hat_provasi.py`. **Bu, resmî deney değildir.** Projenin atılacak bir kopyasında, küçük bir geliştirme modeliyle (`ytu-ce-cosmos/turkish-gpt2`) ve uydurma bir kura değeriyle, komutların sırayla çalışıp çalışmadığı ve kapıların doğru yerde durup durmadığı denendi. Ayrıca çok dilli bir geliştirme modeliyle (`datificate/gpt2-small-spanish`) bir dört göz hücresi koştu. Projenin kendisine, sürüm etiketlerine ve `results/bench-confirm` klasörüne dokunulmadı; kopyadaki yer tutucu "ön kayıt" dosyası gerçek ön kayıt değildir. Üretilen sayılar hiçbir yerde kullanılmaz.

Sonuç: **EN AZ BİR ADIM BEKLENDİĞİ GİBİ DEĞİL** (22 / 23). Sürüm: `69a479ab8b`. Toplam süre: 16 dakika (arm64).

| # | Adım | Beklenen çıkış | Çıkış | Süre (sn) | Durum |
|---|---|---|---|---|---|
| 1 | denetle: kilide hazır | 0 | 0 | 0 | tamam |
| 2 | kilitle, kimin çalıştırdığı söylenmeden: reddedilmeli | 1 | 1 | 0 | tamam |
| 3 | baslat, kilitten önce: reddedilmeli | 1 | 1 | 0 | tamam |
| 4 | kilitle (etiket yalnız kopyada) | 0 | 0 | 0 | tamam |
| 5 | baslat, kura değeri boşken: reddedilmeli | 1 | 1 | 0 | tamam |
| 6 | baslat: 1. evrenin komutları | 0 | 0 | 0 | tamam |
| 7 | egit, öngörüler yokken: reddedilmeli | 1 | 1 | 0 | tamam |
| 8 | 1. evre, doz öngörüsü 1/3 | 0 | 0 | 91 | tamam |
| 9 | 1. evre, doz öngörüsü 2/3 | 0 | 0 | 97 | tamam |
| 10 | 1. evre, doz öngörüsü 3/3 | 0 | 0 | 128 | tamam |
| 11 | egit, öngörüler depoya girmeden: reddedilmeli | 1 | 1 | 0 | tamam |
| 12 | öngörüleri kopyada kaydet | 0 | 0 | 0 | tamam |
| 13 | egit: 2. evrenin komutları | 0 | 0 | 0 | tamam |
| 14 | ana sınama takımının komutu (yalnız yazdırıldı, koşulmadı) | – | – | 0 | tamam |
| 15 | 2. evre, doz yolu 1/3 | 0 | 0 | 184 | tamam |
| 16 | 2. evre, doz yolu 2/3 | 0 | 0 | 186 | tamam |
| 17 | 2. evre, doz yolu 3/3 | 0 | 0 | 193 | tamam |
| 18 | çözümleme: doz.py | 0 | 0 | 2 | tamam |
| 19 | çözümleme: kilitli sınama | 0 | 0 | 12 | tamam |
| 20 | çözümleme: denetim hücresiyle karşılaştırma | 0 | 0 | 1 | tamam |
| 21 | bütünlük denetimi | 0 | 0 | 22 | tamam |
| 22 | araç raporu | 0 | 0 | 0 | tamam |
| 23 | sonuç zinciri: koşudan sonraki bütün çözümleme tek komutla | 0 | 1 | 48 | **BEKLENMEDİK** |

"Reddedilmeli" adımlarında beklenen çıkış 1'dir: araç o aşamada devam etmeyi reddetmelidir (kilitten önce başlatma, kura değeri yokken başlatma, öngörüler kaydedilmeden eğitim, kilitten sonra değişen kod).

Denenmeyen: Colab üzerinden sıraya koyma (`--colab`), ana sınama takımının koşusu (komutu yazdırıldı), harita ve eğitimden önceki öngörü (`[ongoru]`) bölümleri, katı belirli kip (grafik işlemci içindir; prova dizüstünde koşar).
