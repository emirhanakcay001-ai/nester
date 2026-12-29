# Aracın sınaması: sapmalar ve notlar

Kilitten (29 Aralık 2026, 01:02) hükümlerin yazılmasına (08:25) kadar hiçbir kilitli dosya değişmedi: hipotezler, eşikler, hücreler, araç, koşucu ve hüküm betiği o andaki hâliyledir. Sonradan yapılan düzeltmeler Not 3'tedir. Buraya, kilitten sonra fark edilen her şey yazılır; hükmü etkilemese de.

## Not 1. Kilitli denetim komutu, dar kapsam kayıtlarında yanlış uyarı veriyor

**Ne zaman:** 29 Aralık 2026, 01:41; sınama sürerken, ilk 11 kayıt inince.

**Ne:** `araclar/arac_sinamasi.py denetle`, kayıtların evrelerinin doğru sırada olup olmadığına bakar (öngörü → karar → düzeltme → sonuç → yalın düzeltme). "Yalnız bu biçim" kayıtlarında yalın düzeltme yeniden koşmaz; ön kayıtta yazıldığı gibi (bölüm 3 ve 4) aynı düzeltmenin geniş kapsamlı kaydından alınır. Alınan parça kendi zaman damgasını da getirir; o damga, dar kapsam kaydının öteki evrelerinden eskidir. Betik bunu "evreler beklenen sırada değil" diye işaretliyor.

**Etkisi:** yalnız denetim çıktısında. Kayıtlar, sayılar ve hükümler etkilenmez.

**Ne yaptım:** kilitli betiğe dokunmadım. Aynı denetimi çalıştırıp bu kayıtlara ayrıca bakan `araclar/arac_denetim.py` betiğini yazdım: dar kapsam kaydının kendi evreleri sıralı mı, alınan yalın düzeltme kaynağındakiyle harfi harfine aynı mı, kaynağın kendisi denetimden geçiyor mu? Üçü de tutmuyorsa uyarı sorun olarak kalır.

## Not 2. Qwen3.5 eğitim sırasında taştı; üst duyarlığa geçişi elle başlattım

**Ne zaman:** 29 Aralık 2026, 07:15; 18 komutun hepsi bitince. Bu not, hükümler hesaplanmadan ve Qwen3.5'in hiçbir sonucu görülmeden yazıldı.

**Ne:** Ön kayıt (bölüm 7) şöyle diyor: "Bir model o duyarlıkta taşarsa (puanlarda sayı olmayan değer çıkarsa) hücre kendiliğinden bir üst duyarlıkta baştan koşar: önce bfloat16, sonra 32 bit." Kilitli koşucu taşmayı **ölçüm** sırasında yakalıyor; TinyLlama'da böyle oldu ve hücre kendiliğinden bfloat16'da baştan koştu. Qwen3.5-2B'de ise sayı olmayan değer ölçümden önce, korumalı eğitimin içinde belirdi: koruma cümlelerini seçen adım "Total of weights must be finite" hatasıyla durdu. Koşucu bu hatayı taşma saymadığı için geçiş yapılmadı ve modelin beş hücresinin hiçbiri tamamlanmadı.

**Ne yaptım:** Kural zaten yazılıydı; uygulamasını elle başlattım. Kilitli kodla, aynı komutu yalnız `--duyarlik b16` ekleyerek yeniden koştum. Koşucu bir kez üst duyarlığa geçtikten sonra modelin kalan hücrelerini de orada sürdürdüğü için beş hücrenin beşi bfloat16'dadır; her kaydın bildiriminde yazar. Yarım kalan 16 bitlik kayıt silinmedi: `results/arac-sinama/yarim/`.

**Etkisi:** Seçim, hücre, kelime, tohum, eşik ve kod aynı. Değişen yalnız bu modelin duyarlığıdır ve ön kayıttaki sırayla değişti.

## Ara bakış

Koşu sürerken, 29 Aralık 01:49'da, ilk üç modelden gelen 11 kaydın ara sayılarına baktım. O sırada her şey kilitliydi: hücre, model, eşik ya da kod bu bakışa göre değişmedi, koşu durdurulmadı ya da uzatılmadı. Hükümler ancak bütün kayıtlar gelince, 08:25'te hesaplandı.

## Not 3. Sınamadan sonra araçta yapılan iki düzeltme (sürüm 2.0 → 2.0.1)

**Ne zaman:** 29 Aralık 2026, 08:27; bütün kayıtlar geldikten ve hükümler yazıldıktan sonra.

**Ne:**

1. *Taşma.* Not 2'deki sorun araçta da vardı: eğitim sırasında taşan model anlaşılmaz bir hatayla duruyordu. Araç artık her adımda kaybın sonlu bir sayı olup olmadığına bakıyor; değilse kendiliğinden bir üst duyarlıkta baştan başlıyor.
2. *Yinelenen tarama.* Kuralın belirteçlerini bulmak için bütün sözlük taranıyor; HPLT modellerinin kelime bölücüsünde bu iki dakika sürüyor ve bir düzeltmede iki kez yapılıyordu. Sonuç artık bir kez hesaplanıp saklanıyor.

**Değişen dosyalar:** `nester/arac/duzeltme.py`, `nester/arac/yukle.py`, `nester/arac/__main__.py`, `nester/arac/__init__.py` (yalnız sürüm numarası). Sınanan hâlleri `kilitli_kod.zip` içindedir; özetleri kilitle aynıdır.

**Etkisi:** Hiçbir sayıyı değiştirmiyor. Aynı korumalı düzeltmeyi iki sürümle koştum: 57 dizide 20.469 sayının hepsi birebir aynı (`results/dev/k14_prova_surum/_esdeger.json`). Sınamanın kayıtları ve hükümleri 2.0 sürümünündür. İkinci düzeltme, bu kelime bölücülerde provanın enerji payını sınamada ölçülenin altına indirir; hükümde kullanılan sayı değişmez.
