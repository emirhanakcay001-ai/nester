# Resmî deney hattının mekanik provası (geliştirme)

Betik: `araclar/hat_provasi.py`. **Bu, resmî deney değildir.** Projenin atılacak bir kopyasında, küçük bir geliştirme modeliyle (`ytu-ce-cosmos/turkish-gpt2`) ve uydurma bir kura değeriyle, komutların sırayla çalışıp çalışmadığı ve kapıların doğru yerde durup durmadığı denendi. Ayrıca çok dilli bir geliştirme modeliyle (`datificate/gpt2-small-spanish`) bir dört göz hücresi koştu. Projenin kendisine, sürüm etiketlerine ve `results/bench-confirm` klasörüne dokunulmadı; kopyadaki yer tutucu "ön kayıt" dosyası gerçek ön kayıt değildir. Üretilen sayılar hiçbir yerde kullanılmaz.

Sonuç: **EN AZ BİR ADIM BEKLENDİĞİ GİBİ DEĞİL** (0 / 0). Sürüm: `0268f082b8`. Toplam süre: 0 dakika (arm64; işlemcide).

| # | Adım | Beklenen çıkış | Çıkış | Süre (sn) | Durum |
|---|---|---|---|---|---|

"Reddedilmeli" adımlarında beklenen çıkış 1'dir: araç o aşamada devam etmeyi reddetmelidir (kilitten önce başlatma, kura değeri yokken başlatma, öngörüler kaydedilmeden eğitim, kilitten sonra değişen kod).

Denenmeyen: Colab üzerinden sıraya koyma (`--colab`), ana sınama takımının koşusu (komutu yazdırıldı), harita ve eğitimden önceki öngörü (`[ongoru]`) bölümleri, katı belirli kip (grafik işlemci içindir; prova dizüstünde koşar).
