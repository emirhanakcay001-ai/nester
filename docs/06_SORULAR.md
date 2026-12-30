# Kavramlar ve sorular

Bu sayfada projeye sorulabilecek soruları kısa cevaplarıyla topladım. Her cevabın sonunda dayandığı dosya yazılı. "Doğrulayıcı deneyde" demediğim yerlerde sayılar geliştirme koşularındandır (keşif). Kavramların uzun anlatımı `docs/00_REHBER.md` ve `docs/05_MATEMATIK.md` içindedir.

## 1. Kavramlar, öğrenme sırasıyla

| Sıra | Kavram | Nerede anlatılıyor | Anlaşıldığını gösteren soru |
|---|---|---|---|
| 1 | Dil modelinin seçimi, puan farkı | `docs/00_REHBER.md` bölüm 2 | "is" ile "are" arasındaki seçim tek bir sayıyla nasıl anlatılır? |
| 2 | Kural, dokunulan biçim, kardeş biçim | `docs/00_REHBER.md` bölüm 3 | Bir dilden dokunulan biçimi ve üç kardeşini say |
| 3 | J ölçüsü | `docs/05_MATEMATIK.md` bölüm 9, alıştırma 7–9 | Hep aynı cevabı veren modelin J'si neden 0? |
| 4 | LoRA ve kaybın üç terimi | `docs/05_MATEMATIK.md` bölüm 9 | Her terim olmasaydı ne olurdu? |
| 5 | Koruma, plasebo, taşma | `docs/09_SPREADBENCH.md`; alıştırma 11 | Plasebo neyi eler? |
| 6 | Ayna, silme ve cetvel | `docs/05_MATEMATIK.md` bölüm 2–5, alıştırma 1–5 | Cetvel hangi üç sayıyı okumalı? |
| 7 | Tohum, eşleştirme, belirsizlik aralığı | `docs/05_MATEMATIK.md` bölüm 10 | Aralık sıfırı içeriyorsa ne denir? |
| 8 | Doz, pay, duraklar | `docs/00_REHBER.md` bölüm 4 ve 6 | Doz 1 ve doz 2 ne demek? |
| 9 | Kararlılık boşluğu | `docs/07_KAYNAKLAR.md` bölüm 0c | Yalnız sona bakan ölçüm neyi kaçırır? |
| 10 | Ön izleme ve "öncelik" | `docs/00_REHBER.md` bölüm 8 | Bir öngörü ne zaman "tuttu" sayılır? |
| 11 | Dört göz | `docs/arastirma_notlari/K9_kural_mi_dil_mi.md` bölüm 3–5 | Kuralın türü ile dilin payı nasıl ayrılır? |
| 12 | Ön kayıt, kilit, kura | `resmi/README.md` | Sonucu gördükten sonra eşik seçmek neden yanıltır? |
| 13 | Kırılganlık, prova, öngörü aralığı | `docs/00_REHBER.md` bölüm 10; `docs/05_MATEMATIK.md` bölüm 11 | İki grubun yanlış oranı aynıysa hangisi daha kolay bozulur? |
| 14 | Hedefli koruma ve kapsam | `docs/10_DENETIM_ARACI.md` | Doğruya doğru kaymak neden cezalanmıyor? |

## 2. Fikir

**1. Proje tek cümlede ne?**

Bir dil modelinde tek bir biçimi düzeltince değişikliğin nereye kadar gittiğini (aynı kuralın diğer biçimleri, başka bir dil, ilgisiz kurallar) ve bunu neyin belirlediğini ölçüyorum. (`docs/01_FIKIR.md` bölüm 0)

**2. Neden dilbilgisi?**

Doğru cevap kesindir, tek bir özellik birçok biçimi birden yönetir ve kurala uyan ama var olmayan kelimeler üretilebilir. Dilbilgisi konu değil, ölçüm aracıdır. Dilbilgisi dışına bir köprü olsun diye ürün yorumunda duygu görevini de ölçtüm. (`docs/01_FIKIR.md` bölüm 1)

**3. "Kuralı değiştirdi" ile "cevabı değiştirdi" nasıl ayrılıyor?**

Modele hiç gösterilmeyen biçimlere bakarak. Yalnız -lar/-ler öğretilip -dan/-den de değişiyorsa değişen tek bir cevap değildir. Uydurma kelimeler, modelin ezberden cevap vermesini dışarıda bırakır.

**4. Neden kuralın tersini öğretiyorum? Gerçekte kimse bunu istemez.**

Ters öğretme ölçüm aracıdır: cevap anahtarı kesin kaldığı için yayılma en temiz böyle görülür. Asıl kullanım olan onarım yönünü ayrıca ölçtüm: 17 hücrede doğru kural tek biçimde öğretilince hiç gösterilmeyen biçimlerdeki hatanın ortalama %83'ü gitti. (`results/dev/k7_doz_onar/onarim_ozet.md`)

**5. Bu sonuç kimin işine yarar?**

Bir modeli küçük ek eğitimlerle düzelten herkesin. Üç pratik sonucu var: yan etkiye yalnız eğitimin sonunda değil yol boyunca bakmak; düzeltilen kuralın başka dillerdeki karşılığını da sınamak; hedefe varır varmaz durmamak (18. soru).

## 3. Ölçüm

**6. Neden doğruluk yüzdesi değil de J?**

Bir seçeneğe yanlı model, kuralı hiç bilmeden yüksek ya da düşük yüzde verebilir. J iki sınıfı ayrı ayrı sayar: hep aynı cevabı veren modelin J'si 0'dır. +1 kurala uyuyor, −1 tam tersini yapıyor. Yanlış oranını da veriyorum, çünkü anlaması kolaydır. (`docs/05_MATEMATIK.md` bölüm 9)

**7. Neden adım sayısı değil de doz?**

Aynı 160 adım her modelde aynı güçte bir düzeltme değildir. Harita deneyinde dokunulan biçimin sonda vardığı doz hücreden hücreye 5,6 kat değişti (2,7 ile 15,2 arası). Bu yüzden hücreleri aynı dozda ya da aynı durakta karşılaştırıyorum. (`results/dev/k5_harita/beceri.md`)

**8. Kardeş biçimleri kim seçti? Sonuca bakılarak mı?**

Hayır. Kuralın kodda yazılı bütün biçimleri adaydır; bir modelde hangilerinin kullanılacağını iki şey belirler: biçimin o modelde kurulabilmesi ve cetveli geçmesi. İkisi de düzeltmeden önce, düzeltmeye bakılmadan denetlenir. (`docs/09_SPREADBENCH.md`)

**9. Cetvel ne demek?**

Sonucu önceden bilinen müdahaleler uygulanır: kuralı aynalayınca J −1'e, silince 0'a, rastgele bir yönde +1'e yakın çıkmalıdır. Çıkmıyorsa ölçü o biçimde güvenilir değildir ve o biçim elenir. gpt2'nin ürün yorumu hücresini bu yüzden yoruma almadım. (`docs/09_SPREADBENCH.md`)

**10. Örneklem büyüklüğü neden 400 cümle değil?**

Cümleler aynı eğitilmiş modelden gelir, birbirinden bağımsız değildir. Bağımsız yinelenen şey eğitimin kendisidir (tohum); modeller üzerine cümle kurarken de hücre ve model ailesidir. Aralıkları bu yüzden hücreleri ve aileleri küme alarak veriyorum.

**11. Plasebo koruma ne işe yarıyor?**

Koruma örneği eklemek, eğitime fazladan veri eklemektir. Plasebo aynı işi kuralla ilgisiz bir sözcük çiftiyle yapar. İkisinin farkı, korumanın kendi etkisini fazladan verinin etkisinden ayırır. (`docs/05_MATEMATIK.md` bölüm 9)

**12. "En kötü an"ı seçmek sayıyı şişirmez mi?**

Şişirir; her tohumda en büyük değeri almak gürültüyü de seçer. Bu yüzden adımı diğer tohumlardan seçiyor, değeri o tohumdan okuyorum. Böylece tür ortalamaları 0,6–6,5 puan düştü. Tepe birden çok adımda eşitse en erken adım alınır; kural yazılı olmasaydı bunu yuvarlama belirlerdi. (`docs/arastirma_notlari/K7_doz_yanit.md` bölüm 5)

## 4. Sonuçlar

**13. Tek biçim düzeltilince kuralın geri kalanına ne oluyor?**

Diğer biçimler de değişiyor ve geri gelmiyor. Doğrulayıcı deneyde 15 hücrenin 15'inde görüldü (D1); en kötü anda yanlış oranı ortalama 78,4 puan arttı. (`results/bench-confirm/karar.md`, `results/bench-confirm/doz/k9_tablo.md`)

**14. Düzeltme başka bir dile geçiyor mu?**

Geçiyor. Doğrulayıcı deneyde İngilizce ile İspanyolcanın sayı kuralları arasında 8 hücrenin 6'sında (D2), Türkçe ile Macarcanın ünlü uyumları arasında iki yönde de (D9) en az 10 puanlık bozulma ölçtüm. Modele yalnız düzeltilen dilin cümleleri gösterildi.

**15. Yayılmayı kuralın türü mü belirliyor, dil mi?**

İkisi de. Doğrulayıcı deneyde diğer dilin iki kuralından düzeltilenle aynı türde olanı 49,2 puan fazla bozuldu (D3); aynı dilin başka bir kuralı, başka dilin ilgisiz kuralından 9,3 puan fazla bozuldu (D4). İkisini doğrudan karşılaştırınca fark 10,3 [−7,8; 28,4]: hangisinin büyük olduğu **ayrılamadı**. (`results/bench-confirm/doz/k9_tablo.md` bölüm 3)

**16. Sızma iki yönde aynı mı?**

Hayır. İngilizce → İspanyolca yönü dört modelin dördünde de daha güçlü çıktı; fark 11,1 ile 58,7 puan arasında (D5). Nedenini sınamadım: modellerin eğitiminde İngilizcenin ağırlığı, soru kalıbının iki dilde farklı olması ya da İspanyolca kuralın başta daha zayıf bilinmesi olabilir.

**17. Bozulan kural geri geliyor mu?**

Başka dildeki aynı tür kural sonda kısmen geri geliyor: doğrulayıcı deneyde 8 grubun 8'inde (D6). Aynı kuralın diğer biçimleri gelmiyor. Toparlanma kuralın kendi özelliği değil: metin koruması kapatılınca toparlanma olmuyor, ilgisiz kurallar da bozuluyor. (`results/dev/k7_doz_korumasiz/tarif_karsilastirma.md`)

**18. Düzeltmeyi hedefe varır varmaz durdurmak iyi bir fikir mi?**

Bu tarifte değil. Hedefe varıldığı anda başka dildeki benzer kuralın yanlış oranı +24 puan, 160. adımda +14 puandı: erken durmak yan etkiyi büyük bırakıyor. (`docs/arastirma_notlari/K7_doz_yanit.md` bölüm 5)

**19. "İlgisiz" kurallar gerçekten yerinde kalıyor mu?**

Çoğu zaman, ama her zaman değil. Doğrulayıcı deneyde ortalama artış 9,1 [5,7; 13,3] puan, 21 grubun 6'sında en az 10 puan: hüküm **karışık** (D7). Geliştirmede de İngilizce sayı ile İspanyolca cinsiyet, Türkçe ünlü uyumundan daha çok oynadı. "İlgisiz" benim etiketim ve kaba kalıyor.

**20. Model her şeyi bozmuş olabilir mi?**

Sonda hayır: ilgisiz kurallar ve sıradan metin yerine dönüyor. Yolda ise sıradan metin de sarsılıyor; değişim ilk adımlarda tepe yapıyor ve sonda 12–493 kat küçülüyor. Yalnız sona bakan olağan denetim bunu göstermez. (`docs/arastirma_notlari/K7_doz_yanit.md` bölüm 5)

**21. Gerçek kelimelerde ne oluyor?**

Sıra aynı, sayılar küçük. Doğrulayıcı deneyde en kötü andaki artışlar: aynı kural 60,2; başka dilde aynı tür kural 19,2; aynı dilde başka kural 9,5; başka dilde başka kural 2,7 puan. (`results/bench-confirm/doz/k9_tablo.md` bölüm 2)

**22. Koruma ne kadar işe yarıyor?**

16 koruma örneği korunan biçimi kısmen tutuyor, diğer biçimlere az taşıyor: koruma yerel. Doğrulayıcı deneyde kendi etkisi 0,36, taşması 0,02 (J birimi; olası en büyük etki 2). Geliştirmede kendi etkisi modele göre 0,10 ile 1,76 arasında değişti. (`results/bench-confirm/karar.md`, `results/bench-dev2/karsitlik_birlesik_tablo.md`)

**23. Yan etki önlenebiliyor mu?**

Kısmen. Koruma metnine diğer dillerin metnini katmak en kötü anı azaltmadı. Riskli kuralın kendi örnekleriyle koruma, dört hücrenin dördünde sondaki bozulmayı 10 puanın altına indirdi (ikisinde sıfıra) ve düzeltmeyi bozmadı; ama önceden seçtiğim ölçütte (en kötü an) dört hücrenin ikisinde yetti: sonuç karışık. Keşiftir; iki model. (`docs/arastirma_notlari/K12_cok_dilli_koruma.md`)

**24. Eğitimin ayarları değişince tablo değişiyor mu?**

Rütbe, süre, uydurma kelimeler ve tohum sayısı değişince uydurma kelimeli gruplarda örüntü aynı kaldı. Öğrenme hızı düşünce aynı dozdaki yan etki bir modelde az, bir modelde belirgin azaldı. Uyarlayıcı tek katmana takılınca örüntü değişti ve yönü modele göre farklıydı. (`docs/arastirma_notlari/K7_doz_yanit.md` bölüm 8)

## 5. Ön izleme

**25. Ön izleme neyi öngörüyor, neyi öngöremiyor?**

Buradaki sorular ilk sürüm içindir; ikinci sürüm için bölüm 8'e bakın. İlk sürüm, kuralın dokunulan biçimde silindiği andaki yan etkiyi öngörmeye çalışıyor. Sondaki ve en kötü andaki durumu modele bakmayan ortalamadan iyi öngöremedi. Metin korumasının etkisini de göremiyor: koruma açık ve kapalıyken aynı öngörüyü verdi. (`docs/arastirma_notlari/K7_doz_yanit.md` bölüm 6 ve 7)

**26. Modele hiç bakmayan biri de aynı tahmini yapamaz mı?**

Asıl sınama bu. "Öncelik", aynı tür grubun başka modellerdeki ortalamasıdır. Doğrulayıcı deneyde kısa provanın hatası 3,8, önceliğinki 6,9 puandı; fark 3,1 [1,2; 5,0] (D8a: tuttu). Tek adımlık ön izlemenin farkı 1,8 [−0,3; 4,2]: ayırt edilemedi (D8b).

**27. İlk adımları atmak zaten eğitim değil mi?**

Öyle; "önceden görmek" burada birkaç adım önce görmek demektir. Geliştirmede kısa prova ortalama 6,1. adımda bitiyor, kural ortalama 10,6. adımda siliniyordu. (`docs/arastirma_notlari/K7_doz_yanit.md` bölüm 7c)

**28. İlk "ön bakış" neden bırakıldı?**

Uyarısı 241 grupta %63 doğruydu; modele hiç bakmayan "kural türü benzerse uyar" kuralı %91 doğruydu. Bunu projeyi kendi içinde sınarken gördüm ve ölçümü yeniden kurdum. (`results/dev/k5_harita/beceri.md`)

**29. Ayarı sonuca bakarak seçmediğim nereden belli?**

Seçimin elde kaç hücre varken yapıldığı kayıtlıdır (`results/dev/k7_doz_tam/doz_secim.json`); sonradan gelen hücreler ayrı raporlanır. Görülmemiş modellerde ve doğrulayıcı deneyde öngörüler düzeltmelerden önce kaydedildi. Bugünkü öngörü dosyaları o andakiyle bit bit aynıdır. (`resmi/kilit_kaydi.md`)

## 6. Güvenilirlik

**30. Sonucu görüp hipotez yazmış olabilir misin?**

Hipotezleri, eşikleri ve kodu 27 Aralık 2026, 17:00'de kilitledim; sınama kelimelerinin tohumu kilitten sonra yayımlanan açık bir rastgele değerden geldi; modeller projede hiç kullanılmamıştı; hükümleri de kilitli bir betik verdi. Kilidin kaydı klasördedir. Ön kaydı açık bir ön kayıt sitesine koymadım; sıra bu klasördeki kayıtlara dayanır. (`resmi/README.md`, `resmi/kilit_kaydi.md`)

**31. Ön kayıttan sapıldı mı?**

Bir kez: deney A100'ün 40 GB'lık türü yerine 80 GB'lık türünde koştu. Sapmayı koşudan önce yazdım ve önceden yazılmış kart denetimi geçti: iki hücrede ham puanlar iki kartta birebir aynıydı. (`resmi/sapmalar.md`)

**32. D4 neden bir notla okunuyor?**

Karar kurallarını asıl sonuçlardan önce benzetimden geçirdim. D4'ün kuralı, gerçekte fark yokken de kabaca yüzde 4 ile 10 arasında "doğrulandı" diyebiliyor; yani gevşek. Kilitli kuralı değiştirmedim, nasıl okunacağını sonuç görülmeden yazdım. (`resmi/sapmalar.md` Ek 2; `results/dev/k11_kural_sinamasi/kural_sinamasi.md`)

**33. Tablolar doğru hesaplandı mı?**

Öngörüler, hatalar, yolun durakları ve dört göz tabloları, çözümleme betiğinden hiçbir şey kullanmayan ayrı bir kodla ham kayıtlardan yeniden hesaplandı ve aynı çıktı. Kapsam dışı olanlar: belirsizlik aralıkları, uyarı tabloları, sıradan metin ölçümü. İki kod aynı tanımı uyguladığı için tanımın kendisindeki bir hatayı bu denetim göstermez. (`results/bench-confirm/doz/capraz_denetim.md`)

**34. Aynı komut aynı sayıyı veriyor mu?**

Belirli kipte evet: ayrı günlerde, ayrı makinelerde koşan hücreler birebir aynı çıktı. Olağan kipte tek bir işin J'si 0,1–0,17 oynayabiliyor; o koşularda karşılaştırmaları tohumlar üzerinden, aralıkla yaptım. (`docs/arastirma_notlari/K5_uc_dilli_matris.md` bölüm 7)

**35. Ekran kartı ya da 16 bit sonucu değiştirmiş olabilir mi?**

Denetlediğim hücrelerde hayır. T4 ile A100 arasında duraklar en çok 0,04 puan ayrıştı (iki hücre); 16 bit üç küçük hücrede öngörü hatasını en çok 0,1 puan oynattı; Phi-4-mini'de de sonucu değiştirmedi. Doğrulayıcı deneyin hepsi 32 bitte koştu. (`docs/arastirma_notlari/K7_doz_yanit.md` bölüm 7g ve 8)

**36. Sonuç tek bir model ailesine mi dayanıyor?**

Her aileyi sırayla çıkarıp yeniden hesapladım. Kuralın türünün payı iki koşuda da, hangi aile çıkarılırsa çıkarılsın sıfırdan ayrı kaldı. Dilin payı geliştirmede öyle kaldı, doğrulayıcı deneyde kalmadı: Qwen2.5 ailesi çıkınca üç hücre kalıyor ve fark ayırt edilemiyor (6,0 [−7,0; 13,7]). Yani dilin payı, türünkinden daha zayıf bir dayanağa sahip. Aile sayısı da azdır (iki koşuda da dört). (`results/dev/k9_kural_dil/k9_tablo.md` ve `results/bench-confirm/doz/k9_tablo.md`, bölüm 7)

**37. "Görülmemiş model" ne demek?**

Kilitli sınamada: doz–yanıt geliştirme kümesinde bulunmayan model; önceki aşamalarda kullanılmıştı ve son durumu ölçülmüştü. Doğrulayıcı deneyde: projede hiç çalıştırılmamış model. İkisi aynı güçte değildir. (`docs/arastirma_notlari/K7_doz_yanit.md` bölüm 4; `resmi/on_kayit.md` bölüm 4)

**38. Bir okuma kuralını sonradan değiştirdin mi?**

Bir kez, sonucu görmeden. Ek sağlamlık hücrelerinin bir koşulu, ilgisiz kuralın **daha az** bozulmasını da "örüntü değişti" sayıyordu; hücreler açılmadan düzelttim. İki kurala göre çıkan karar da tabloda duruyor. (`docs/arastirma_notlari/K7_doz_yanit.md` bölüm 8)

**39. Ara sonuçlar neden son sonuçtan farklı çıktı?**

Kısa provanın üstünlüğü 17 hücreyle 2,5, 25 hücreyle 1,9, 29 hücreyle 1,4 puandı. Az veriyle büyük görünen fark, veri gelince küçüldü. O günden beri koşu bitmeden yazılan sayı "ara durum" diye işaretleniyor.

## 7. Yeni olan ve sınırlılıklar

**40. Ne zaten biliniyordu?**

Önce bozulup sonra toparlanma (kararlılık boşluğu), ilk adımdan öngörü, ayna formülü, dilbilgisi özelliklerinin diller arasında ortak olması. Taramada bulamadığım: bir dildeki kural düzeltmesinin başka dildeki benzer kurala sızmasının, ilgisiz kural denetimiyle ve yol boyunca ölçülmesi. Bulamamış olmam, yok demek değildir. (`docs/07_KAYNAKLAR.md` bölüm 0–0c)

**41. Sızmanın nedeni gösterildi mi?**

Hayır. Modelin içine bakmadım. Ortak bir iç özellik de, ortak çıkış belirteçleri de olabilir. Türkçe ve Macarca eklerin aynı harfleri kullanması itirazını sınadım: farklı ünlülerle çalışan Macarca eklerde de sızma görüldü, ama tek modelde. (`docs/arastirma_notlari/K3_harita_ilk_sonuclar.md` bölüm 7 ve 8)

**42. Sonuçlar nerede geçerli değil?**

Denenmeyen her yerde: 5 milyar parametreden büyük modeller; LoRA dışındaki düzeltme yöntemleri; İngilizce–İspanyolca ve Türkçe–Macarca–Fince dışındaki dil çiftleri; dilbilgisi dışındaki kuralların çoğu. Doğrulayıcı deneyde ünlü uyumu tek modelle, onarım yönü ise hiç sınanmadı. (`resmi/on_kayit.md` bölüm 9)

**43. Uydurma ve gerçek kelime listeleri denetlendi mi?**

Kurallar kodla denetlendi; ana dili konuşan biri listeleri gözden geçirmedi. Bunu sınırlılık olarak yazıyorum. (`docs/02_PLAN.md`, F aşaması)

**44. Deneyi bağımsız biri yineledi mi?**

Hayır. Tasarım, yürütme ve okuma projenin içinde yapıldı; hakem denetiminden geçmedi. Kod, ham kayıtlar ve komutlar klasörde olduğu için yinelenebilir. (`resmi/on_kayit.md` bölüm 9)

**45. Bundan sonra ne yapılmalı?**

En somut adımlar, aracı dilbilgisi dışındaki davranışlarda ve daha büyük modellerde sınamak ve başka birinin deneyi yinelemesi. Ayrıntı: `docs/11_SONRAKI_ADIMLAR.md`.

## 8. Araç

**46. Aracın ikinci sürümü ilkinden neyle ayrılıyor?**

İlki düzeltmenin ortasını öngörebiliyor, sonunu ise modele hiç bakmayan ortalamadan iyi bilemiyordu; zararı da yalnız gösteriyordu. İkincisi sonu ve en kötü anı düzeltmeden önce söylüyor, her öngörünün yanına bir hata payı koyuyor, riskli kuralları kendisi korumaya alıyor, gerçek hataları onarıyor ve harcadığı enerjiyi yazıyor. (`docs/10_DENETIM_ARACI.md`)

**47. Öngörücü sonucu ezberlemiş olabilir mi?**

Bunu üç yoldan önledim. Geliştirmede sorulan modelin bütün ailesini tablodan çıkardım. Öznitelikler ile sonucu ayrı cümlelerden hesapladım. Sonra aracı kilitleyip hiç eğitilmemiş 18 modelde, kimsenin seçemeyeceği kelimelerle sınadım. Öngörü 18 modelin 18'inde modele bakmayan tahminden isabetli çıktı (hata 6,2'ye karşı 11,5 puan). (`results/arac-sinama/karar.md`)

**48. Hiç eğitim yapmadan sonuç nasıl bilinebilir?**

Tam olarak bilinemez; ama iki ipucu çok şey söylüyor. Biri kuralın düzeltilen kurala ne kadar benzediği, öteki özgün modelde ne kadar sağlam durduğu. Geliştirmede yalnız kuralın türüne bakmanın hatası 9,3, yalnız grubun durumuna bakmanın 20,9, ikisine birden bakmanın 6,2 puandı. (`results/dev/k13_ongoru/secim.md`)

**49. Koruma, düzeltmeyi de zayıflatmıyor mu?**

Yalnız yanlışa doğru kaymayı cezaladığım için zayıflatmıyor: geliştirmede düzeltilen biçimde J korumasız da korumalı da −0,98 çıktı. Başka kuralı iki yönde birden tutan ilk tarif onarımı biraz kısıyordu; onu seçmedim. (`results/dev/k13_ozet.md`, `docs/arastirma_notlari/K13_arac.md` bölüm 3)

**50. Öyleyse kural ile tek biçim birbirinden ayrılabiliyor mu?**

Korumasız düzeltmede ayrılmıyorlar: tek biçimi değiştirmek kuralı değiştiriyor. İstenince ayrılabiliyorlar. Sınamada "yalnız bu biçim değişsin" deyince kuralın geri kalanı yerinde kaldı: 18 modelin ortalaması araçsız +73,7, araçla −0,4 puan. En zayıf sonuç en küçük modeldeydi (GPT-2 İspanyolca: +27,3 yerine +14,6). Yani yayılma modelin yapısından gelen bir zorunluluk değil, düzeltmenin olağan yolu.

**51. Tek biçimi öğretirken hangisini seçmeli?**

Pek fark etmiyor. Dört kural–model çiftinde her biçimi ayrı ayrı öğrettim; kural hepsinde düzeldi (ortalama yanlış 17,9 → 4,3), en iyi ve en kötü seçim arasındaki fark 2,8 puandı. Öngörüyle seçmek rastgeleden iyi çıkmadı; bu yüzden araç en çok yanlış yapılan biçimi onarır. (`results/dev/k13_secim/secim.md`)

**52. Enerji nasıl ölçüldü, neyi kapsamıyor?**

Ekran kartının kendi sayacından, her evrenin başında ve sonunda, kartta başka iş yokken. İşlemci, bellek ve soğutma içinde değildir. Mac'te sayaç yoktur; orada sayı yazılmaz, tahmin de konmaz. Sınamada sıfır adım öngörüsü, düzeltmeyi bir kez deneyip ölçmenin yüzde 2,5'i kadar, prova öngörüsü yüzde 25,1'i kadar enerji harcadı. Aracın uçtan uca çalışması ise korumasız tek bir denemenin 1,11 [0,97; 1,24] katı: koruma bedava değil, ama araç işi bitince durduğu için fark küçük. (`results/arac-sinama/karar.md`, `results/arac-sinama/ek.md`)

**53. Aracın sınamasında neden tek tohum var?**

Belirsizlik tohumdan değil model ailesinden geliyor. Geliştirme verisiyle hesapladım: 18 ailede ikinci tohum, aralığın yarı genişliğini 3,93'ten 3,90 puana indirirdi. Aynı süreyi daha çok model ailesine ayırdım. (`results/dev/k13_ongoru/sina.md`)

**54. Kilidin gerçekten önce olduğunu kim söylüyor?**

Bağımsız bir zaman damgası sunucusu. Belgenin, kodun ve ayarların özetlerini tek dosyaya yazdım; o dosyanın özetini 29 Aralık 2026, 01:02'de sunucuya imzalattım. Kelimeleri belirleyen açık rastgele sayı ondan on dakika sonra yayımlandı. İkisini de `python araclar/arac_denetim.py` yeniden denetler. (`resmi/arac/kilit.json`, `resmi/arac/kura.json`)

**55. Araç büyük ve yeni modellerde de çalışıyor mu?**

Denediğim en büyük model 5 milyar parametreli Gemma 4 E2B. 2025 ve 2026 modellerinde (Gemma 4, Qwen3.5, Ministral 3, Apertus 1.1, Granite 4.1, SmolLM3, Nanbeige4, HPLT) örüntü aynı. Örneğin "yalnız bu biçim" denince kuralın geri kalanı Ministral 3'te +94,1 yerine −1,0, Gemma 4'te +90,1 yerine +4,8 puan oynadı. Daha büyük modellerde denemedim. (`results/arac-sinama/ek.md`)

**56. Araç neyi yapamıyor?**

Yalnız kurulu altı kuralı ölçüyor; başka bir davranışı (bir bilgi, bir üslup) düzeltirken ne olacağını söyleyemez. Tek bir düzeltme tarifinden öğrendi. İstisna kelimeleri (*saat-ler*) kural güçlenince bozulabiliyor ve bunun genel bir çözümünü bulamadım. Sınamada üç zayıflık daha göründü: yüzde 95'lik aralık dar kaldı (A3 doğrulanmadı); en ağır bozulmalar olduğundan küçük öngörüldü (60 puan ve üstü bozulan 6 grupta öngörü ortalama 35,6, gerçekleşen 72,3 puan); onarımda öngörünün basit ortalamadan iyi olduğu gösterilemedi. (`docs/arastirma_notlari/K14_arac_sinamasi.md`)

**57. Öngörü için Gauss süreci gerekli miydi, daha basiti olmaz mıydı?**

Olurmuş. Geliştirmede süreç, doğrusal modelden belirgin iyiydi (her aile sırayla dışarıdayken 6,1'e karşı 9,0 puan), bu yüzden onu seçtim. 18 yeni modelde bu üstünlük görülmedi: aynı 20 adımlık provaya bakan sade bir doğrusal modelin hatası 5,2, aracınki 6,2 puan; fark ayırt edilemiyor. Hiç eğitim yapmadan verilen öngörü (8,4) de aynı kural çiftinin geçmiş ortalamasından (8,8) ayırt edilemedi. Ön kayıttaki hükümler değişmez, çünkü orada rakip benzer grupların ortalamasıydı (11,5) ve araç onu 18 modelin 18'inde geçti. Ama doğru cümle şudur: sonucu haber veren şey kısa provadır. Bu karşılaştırmayı hükümlerden sonra yaptım; betimleyicidir. (`results/arac-sinama/taban.md`)
