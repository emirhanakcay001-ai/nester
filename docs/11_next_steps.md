# Değerlendirme ve sonraki adımlar

29 Aralık 2026 itibarıyla planladığım işlerin hepsi tamamlandı: doğrulayıcı deney koştu, aracın ikinci sürümü yazıldı ve ayrı bir ön kayıtla sınandı, hükümler yazıldı, anlatım hazır, deneylerde kullanılan modellerin dosyaları arşivde. Güncel durumu şu komut verir:

```bash
.venv/bin/python tools/durum.py
```

## 1. Projeyi nasıl değerlendiriyorum?

Bu benim değerlendirmemdir; bir hakem ya da bağımsız araştırmacı görüşü değildir.

- **Fikir.** Soru gerçek ve güncel, ama yeni değil: alan bunu "model düzenlemenin yan etkileri" ve "ince ayarın yan etkileri" başlıklarıyla yıllardır çalışıyor; sonucu önceden öngörme fikri de yeni değil (`07_references.md`, bölüm 0d). Bu projenin payı iki şeydir: dikkatli bir ölçüm düzeneği (uydurma kelimelerle dilbilgisi kuralı, doz eşitleme, yol boyunca ölçüm, kuralın türü × dil ayrımı) ve öngörüyü, korumayı ve doğrulamayı tek akışta birleştirip ön kayıtla sınayan bir araç.
- **Yöntem.** Güçlü yanı düzenidir: iki ön kayıt, iki kilit, herkese açık rastgelelik kaynaklarından üretilen kör kelimeler, bağımsız zaman damgası, bağımsız kodla yeniden hesap, saklanan başarısız koşular, altı yüzü aşkın test. Zayıf yanı dış gözdür: çalışmayı bağımsız biri incelemedi, deneyi başka biri yinelemedi.
- **Sonuçlar.** Doğrulayıcı deneyde ana örüntü yinelendi: düzeltme kuralın bütün biçimlerine ve başka dildeki aynı tür kurala taşınıyor (D1–D3, D9). Bir beklenti karışık çıktı (D7), biri ayırt edilemedi (D8b). Aracın sınamasında sekiz beklentinin yedisi doğrulandı: hiç görmediği 18 modelde sonucu 6,2 puan hatayla öngördü (modele bakmayan tahminde 11,5), gerçek hataları giderdi, sızmayı önledi. Biri doğrulanmadı: öngörünün yüzde 95'lik aralığı dar kaldı (A3). Onarımda öngörünün basit ortalamadan iyi olduğu gösterilemedi.
- **Düzeyi.** Özenli, iki kez ön kayıtla sınanmış, küçük ölçekli bir ölçüm çalışması ve ondan çıkan, işe yaradığı gösterilmiş bir araç. Dilbilgisi dışında ve büyük modellerde ne kadar tutacağı bilinmiyor; bağımsız biri yinelemeden genel bir yöntem sayılmamalı.

## 2. Sınama takımı bir benchmark mı?

SpreadBench 1.1 (`09_spreadbench.md`), bir modele tek bir biçim üzerinden düzeltme yapıldığında düzeltmenin kuralın diğer biçimlerine ne kadar yayıldığını, korumanın kendi etkisini ve taşmasını ölçen, bu projenin kendi sınama takımıdır. Geliştirmede 14 model ve 27 hücrede (`../results/bench-dev2/karsitlik_birlesik_tablo.md`), doğrulayıcı deneyde gpt2-medium üzerinde koştu. Başka kimse kullanmadı; dışarıda tanınan bir benchmark değildir.

## 3. Önerdiğim deney koştu; sıradakiler

Doğrulayıcı deneyden sonra "sıradaki deney" diye riskli kuralın örnekleriyle korumayı yazmıştım: yeni ön kayıt, hiç kullanılmamış modeller, riskli kuralı aracın kendisinin işaretlemesi, yeni bir kura. Aracın sınaması bu planın gerçekleşmiş hâlidir (`../preregistration/tool/on_kayit.md`; hükümler `../results/tool-evaluation/karar.md`). Bundan sonra en çok şey öğretecek adımlar, sırasıyla:

1. **Dilbilgisi dışı bir davranış.** Cevabı kesin, sayılabilir bir alan gerekir: ölçü birimi çevirme, tarih biçimi, küçük bir hesap kuralı. Araç aynı kalır, yalnız yeni görevler yazılır (`../nester/bench/tasks.py`). Öngörücünün tablosu dilbilgisinden öğrendiği için önce tutup tutmadığı ölçülmeli, sonra gerekirse tablo genişletilmelidir.
2. **Başka biri tarafından yineleme.** Kod, ham kayıtlar, kilit ve komutlar klasörde. Tek ekran kartıyla bir gece yeter.
3. **Daha büyük modeller ve başka düzeltme yöntemleri.** 5 milyar parametrenin üstü ve LoRA dışı yöntemler (tam ince ayar, tek katman düzenleme) sınanmadı.
4. **Daha sade bir öngörücü.** Hükümlerden sonra baktığım karşılaştırmada, aynı provaya bakan doğrusal model aracın Gauss sürecinden geri kalmadı (`../results/tool-evaluation/taban.md`). Aracı sadeleştirmeden önce bunun yeni modellerde ve yeni bir ön kayıtla sınanması gerekir; bu sayılar seçim yapmak için kullanılamaz, çünkü sonuçlar görüldükten sonra hesaplandı.
5. **İstisnalar.** Kural güçlenince ona uymayan gerçek kelimeler zorlanıyor; listeyi korumak her kuralda işe yaramadı (`research/K13_tool.md`, bölüm 6).

## 4. Açık kalan sorular

- Diller arası sızıntıyı modelin içinde ne taşıyor: ortak bir iç özellik mi, ortak çıkış belirteçleri mi?
- Uyarlayıcı tek katmana takılınca örüntü neden iki modelde zıt yönde değişiyor?
- Aynı ölçüm başka düzeltme yöntemlerinde (tam ince ayar, düzenleme yöntemleri) ve dilbilgisi dışındaki davranışlarda ne gösterir?
- Türkçe istisna listesi (`../nester/lexicon.py`) ana dili Türkçe olan bir dil uzmanınca gözden geçirilmedi.
