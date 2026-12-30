# Tasarım: düzeltmenin haritası

İlk sürümünü 24 Aralık 2026'da yazdım; 26 ve 27 Aralık'ta doz–yanıt (K7) ve dört göz (K9) çalışmalarının, 28 Aralık'ta doğrulayıcı deneyin, 29 Aralık'ta aracın sınamasının sonucuyla güncelledim. Bölüm 6, 6b ve 6c'deki geliştirme sayıları keşiftir. Doğrulayıcı deneyin ön kaydı ve hükümleri `resmi/` ve `results/bench-confirm/`, aracın sınamasınınkiler `resmi/arac/` ve `results/arac-sinama/` klasörlerindedir.

## 0. Tek soruda

**Bir yapay zekâ modelinde tek bir şeyi düzelttiğimde değişiklik nereye kadar gider: diğer kelimelere mi, kuralın tamamına mı, başka bir dile mi? Bunu düzeltmeden önce görebilir ve yönetebilir miyim?**

Dil modelleri her gün küçük ek eğitimlerle düzeltiliyor. Düzeltilen şey düzeliyor; ama başka neyin değiştiğine çoğu zaman yalnızca "sıradan metinde bir şey bozuldu mu?" diye bakılıyor. Bu projenin sorusu, o bakışın göremediği yer.

## 1. Deney tüpü: dilbilgisi

Dilbilgisi burada konu değil, **ölçüm aracıdır**: tek bir özellik birçok biçimi birden yönetir ve doğru cevap her zaman bellidir.

| Kural | Özellik | Dokunulan biçim | Hiç dokunulmayan biçimlerden bazıları |
|---|---|---|---|
| İngilizce özne–yüklem uyumu | çoğul / tekil | are–is | were–was, have–has, do–does ve onlarca fiil |
| Türkçe ünlü uyumu | kalın / ince | -lar/-ler | -dan/-den, -da/-de, -la/-le, -ca/-ce |
| Macarca ünlü uyumu | kalın / ince | -ban/-ben | -nak/-nek, -ra/-re, -ból/-ből, -tól/-től |
| İspanyolca sayı uyumu | çoğul / tekil | son–es | tienen–tiene, van–va |
| İspanyolca cinsiyet uyumu, Fince ünlü uyumu | eril / dişil; kalın / ince | nuevo/nueva; -issa/-issä | tekrar ve denetim için |
| Ürün yorumunda duygu | olumlu / olumsuz | good/bad | great/terrible … (dilbilgisi dışı köprü) |

Uydurma kelimeler kullanıyorum (model onları ezberlemiş olamaz); gerçek kelimeleri ayrıca ölçüyorum.

## 2. Harita: bir düzeltmeden sonra nereye bakıyorum?

Model yalnız **tek biçimde** eğitilir. Sonra halka halka dışarı bakılır:

| Halka | Soru | Nerede ölçülüyor |
|---|---|---|
| 1. Kardeşler | Aynı kuralın diğer biçimleri değişti mi? | `nester/bench` (SpreadBench) |
| 2. Listede olmayan üyeler | Hiç sayılmayan fiil çiftleri de değişti mi? | `experiments/k3_harita.py` (havuz) |
| 3. Gerçek kelimeler | Modelin iyi tanıdığı kelimelerde de oluyor mu? | ikisi de |
| 4. **Başka dil** | Türkçede yapılan düzeltme Macarcadaki benzer kuralı etkiliyor mu? | `experiments/k3_harita.py`, `experiments/k7_doz.py` (dil panelleri) |
| 5. İlgisiz şeyler | Kuralla ilgisi olmayan kelime çiftleri, ilgisiz kurallar, sıradan metin yerinde mi? | denetimler |

Beşinci halka en az dördüncü kadar önemlidir: "her şey bozuluyor" ile "benzer kural bozuluyor" arasındaki farkı o gösterir.

## 3. İki yön

- **Ters öğretme (ölçüm aracı).** Kuralın tersi öğretilir. Gerçek hayatta kimse bunu istemez; ama cevap anahtarı kesin olduğu için yayılma en temiz böyle ölçülür.
- **Onarım (asıl kullanım).** Kuralı eksik bilen modele doğrusu tek biçimde öğretilir. Soru aynıdır: diğer biçimler de düzeliyor mu?

## 4. Araçlar

| Araç | Ne yapar | Kaynağı |
|---|---|---|
| **Harita** | Düzeltmeden sonra beş halkayı ölçer; ölçünün kendisi bilinen müdahalelerle ayarlanır (cetvel) | Düzenek bu projenin; kullandığı ayna ve silme formülleri yayımlanmış yöntemlerdir |
| **Ön izleme** | Düzeltmeden **önce** gerçek düzeltmenin yalnız ilk adımını (anında) ya da ilk birkaç adımını (kısa prova) atar, her grubun payını okur, uyarlayıcıyı kaldırır | İlk adımdan öngörü bilinen bir yöntem ailesidir (`07_KAYNAKLAR.md` 0b; arXiv:2612.28623, 2609.32818). Onu cevap anahtarı kesin bir düzenekte, modele bakmayan basit tahminlere karşı sınadım. İlk sürümü ("yoklama", ham gradyan yönünde) bu sınavı geçemedi (bölüm 6b) |
| **Yol boyunca ölçüm** | Düzeltme sırasında bütün halkaları 20 adımda ölçer; karşılaştırma aynı dozda ya da aynı durakta yapılır | Ölçüm düzeneği bu projenin; "önce bozulup sonra toparlanma" bilinen bir olgudur (kararlılık boşluğu, arXiv:2205.13452) |
| **Araç (ikinci sürüm)** | Sonu ve en kötü anı düzeltmeden önce, hata payıyla öngörür; riskli kuralı korumaya alır; gerçek hatayı onarır; sonucu ayrı kelimelerde doğrular; enerjisini ölçer (`10_DENETIM_ARACI.md`) | Parçaları tek tek bilinir (`07_KAYNAKLAR.md`, 0d); birleşimi ve ön kayıtlı sınaması bu projenin |
| **Reçete** | "Hangi biçimden koruma örneği alırsam en çok şeyi korurum?" sorusunu cevaplar | Formül bilinen bir formüldür; koruma örneğinin bununla **seçilmesini** ve gerçek eğitimle karşılaştırılmasını taramada bulamadım |

## 5. Ölçüler

- **J** (karar ölçüsü): +1 kurala uyuyor · 0 kural yok · −1 tam ters. Sınırlıdır.
- **Yanlış cevap yüzdesi**: anlatması en kolay sayı; J ile birlikte verilir.
- **ρ ve göreli hareket** (keşif): J −1'de doyduğu için kardeşlerin ne kadar oynadığını gizler. ρ, sınıf ayrımının özgün modele oranıdır; göreli hareket, bir biçimin dokunulan biçime oranla ne kadar oynadığıdır. Hep aynı cevabı veren modelde ρ yanıltabilir; karar J ile verilir.
- Koruma etkisi her zaman **plaseboya göre, aynı biçim ve aynı tohum içinde** verilir.
- **Doz**: dokunulan biçimin sınıf ayrımındaki değişim, kendi özgün ayrımına oranla (1 = o biçimde kural silindi, 2 = tam ters). **Pay**: bir grubun aldığı doz / dokunulan biçimin aldığı doz. Hücreler aynı dozda ya da aynı durakta karşılaştırılır (silinme anı, en kötü an, hedef anı, son); aynı adım sayısı aynı doz demek değildir.

## 6. İlk geliştirme koşularında görülenler

Ayrıntı ve bütün sayılar: `arastirma_notlari/K1_kesif_notlari.md`, `arastirma_notlari/K2_radar_on_denemesi.md`, `arastirma_notlari/K3_harita_ilk_sonuclar.md`. Görseller: `results/dev/k3_harita/figures/`, `results/bench-dev/figures/`.

1. **Tek biçim, bütün kural.** Yalnız are/is ters öğretilince dokunulmayan 29 fiil çiftinin 29'u ters döndü (gpt2 ve Qwen3-0.6B; mGPT'de kısmen). İlgisiz beş kelime çifti oynamadı.
2. **Sona bakan olağan denetim bunu görmüyor.** Eğitimin sonunda sıradan metindeki değişim çok küçükken kural ters dönmüş oluyor. Bu yalnız **son** için doğrudur: yol boyunca sıradan metin de sarsılıyor (6b). Metin koruması kapatılınca yalnız metin değil, başka dillerin kuralları da bozuk kalıyor.
3. **Düzeltme dil sınırını aşıyor.** Yalnız Türkçe örneklerle yapılan düzeltme Macarca ünlü uyumunu zayıflattı; tersi de oldu. İngilizce sayı uyumu ikisinde de yerinde kaldı. Bunu iki ayrı model ailesinde (Qwen3-0.6B, mGPT) gördüm. mGPT'de farklı ünlü çiftleriyle çalışan Macarca ekler de aynı ölçüde etkilendi.
4. **Onarım da yayılıyor.** Doğru kural tek ekte öğretilince dokunulmayan ekler de düzeldi (tek dilli Türkçe modelde ve Qwen'de).
5. **İlk adımlarda bütün biçimler birlikte oynuyor**; sonra dokunulan biçim tek başına gitmeyi sürdürüyor. Yoklama ilk evreyi görüyor; bu yüzden neyin oynayacağını iyi sıralıyor, ne kadar oynayacağını fazla tahmin ediyor.
6. **Aynı kuralın diğer biçimlerine yayılma, denenen ayarlarda benzer** (rütbe, öğrenme hızı, adım sayısı). "Pay" dozdan bağımsız bir ölçü değildir ve bu ilk hücrelerin dozu 5,6 kat farklıydı; sonraki karşılaştırmaları aynı durakta yaptım. Başka gruplardaki **son** durum ise ayarlara bağlı: adım sayısına ve metin korumasına (6b).
7. **Koruma yerel.** 16 koruma örneği korunan biçimi kısmen tutuyor, diğerlerine az taşıyor. İngilizcede have/has koruması diğer fiillere en çok taşıyan; önceden yazdığım bu beklenti iki görülmemiş modelde tuttu. Reçetenin seçimi İngilizcede en iyi koruyucuyu buldu; Türkçede ve Macarcada güvenilir değil.
8. **Gerçek kelimeler daha dirençli**, özellikle Türkçede.

## 6b. Yol boyunca ölçüm, ön izleme ve dört göz (K7, K9; 25–27 Aralık)

Ayrıntı: `arastirma_notlari/K7_doz_yanit.md` ve `arastirma_notlari/K9_kural_mi_dil_mi.md`. Bütün başlık sayıları tek sayfada, kaynak dosyalarıyla: `results/dev/k7_ozet.md`. Görseller: `results/dev/k7_doz_tam/figures/`.

1. **Öz sınama.** İlk "yoklama"nın uyarısı, modele hiç bakmayan "kural türü benzerse uyar" kuralından kötü çıktı (`results/dev/k5_harita/beceri.md`). Ölçümü bunun üzerine yeniden kurdum.
2. **Üç ayrı davranış.** Aynı kuralın diğer biçimleri düzeltmeyi izliyor ve geri gelmiyor. Başka dildeki benzer kural yolun ortasında bozulup sonda kısmen toparlanıyor. Başka dildeki ilgisiz kural ortalamada birkaç puan oynayıp yerine dönüyor; ama her zaman sessiz değil: geliştirmede 62 ilgisiz grubun 9'u yolda en az 10 puan bozuldu, 8'i sonda yarıya indi (Qwen3 ve mGPT; beşi İspanyolca cinsiyet ile İngilizce sayı uyumu arasında). Görülmemiş modellerde de (küçükler ve üç büyük model) aynı sıra var.
3. **Yalnız sona bakmak ortayı kaçırıyor.** Başka dildeki benzer kuralda sondaki bozulma, en kötü andakinin yarısı kadar. Sıradan metin de yolun başında sarsılıp sonda yatışıyor.
4. **Toparlanmayı metin koruması sağlıyor.** Koruma kapatılınca toparlanma olmuyor; ilgisiz kurallar da bozuluyor.
5. **Hedefe varınca durmak yan etkiyi büyük bırakıyor.** Düzeltme hedefine vardığı anda başka dildeki benzer kural, eğitimin sonundakinden daha bozuk.
6. **Onarım yönünde fayda da yayılıyor.** Tek biçimde doğrusu öğretilince hiç gösterilmeyen biçimlerdeki hatanın çoğu gidiyor (17 hücre, beş model ailesi: aynı kuralın diğer biçimlerinde hatanın %83'ü, gerçek kelimelerde %47'si, başka dildeki benzer kuralda %28'i). Yolda geçici kötüleşmeler oluyor; sonda en az 3 puan kötü kalan grup görmedim.
7. **Ön izleme silinme anını kabaca görüyor, sonu göremiyor.** Silinme anında kısa provanın hatası, modele bakmayan ortalamanınkinden her basamakta küçük (fark 0,8–3,1 puan); bu fark bütün geliştirme hücrelerinde ve küçük modellerin kilitli sınamasında gürültüden ayırt edilebiliyor, seçimden sonra gelen hücrelerde ve büyük modellerin kilitli sınamasında edilemiyor ("pay" biriminde her basamakta ayırt edilebiliyor). Anında (tek adımlık) ön izlemenin farkı hiçbir basamakta belirsizlik aralığının dışına çıkmıyor; büyük modellerde hatası ortalamanınkinden büyük. Büyük modellerde (çoğu grup tek modelden: Phi-4-mini) iki ön izleme de 10 puanlık uyarıda modele bakmayan basit kuralı geçemedi. Sondaki ve en kötü andaki yan etkiyi hiçbiri ortalamadan iyi bilemiyor. Ön izleme metin korumasını da göremiyor: koruma açık ve kapalıyken aynı öngörüyü veriyor, oysa sonuç ayrışıyor. 16 bitte koşmak üç denetim hücresinde öngörüyü değiştirmedi; Phi-4-mini'nin iki hücresi de 32 bitte ve başka bir ekran kartında aynı öngörü hatasını verdi (zayıflık 16 bitten ya da karttan değil). Ekran kartının türü (T4 ↔ A100) iki denetim hücresinde durakları en çok 0,04 puan oynattı.
8. **Sağlamlık.** Uydurma kelimeli gruplarda aynı duraktaki yan etki rütbeden (üç model) ve duyarlıktan (16 bit) az etkileniyor; daha uzun eğitim toparlanmayı sürdürüyor. Öğrenme hızı düşünce aynı dozdaki yan etki modele göre değişiyor: Qwen3-0.6B'de az, mGPT'de belirgin azalıyor. Başka bir biçime dokununca örüntü aynı kalıyor (üç ailede altı hücre), ama büyüklük biçime göre değişebiliyor (Qwen3-0.6B'de Macarca silinme anında 33 yerine 9 puan). Gerçek kelimelerin sondaki durumu tarife duyarlı (rütbe 16'da turkish-gpt2'de 11 yerine 31, mGPT'de 8 yerine 18 puan). Başka uydurma kelimelerle, on tohumla ve uyarlayıcı bütün doğrusal katmanlara takılınca yolun örüntüsü, etkinin büyük olduğu iki çok dilli modelde de yineleniyor (okuma kuralını hücreler koşmadan önce yazdım). **Uyarlayıcı tek katmana takılınca yinelenmiyor ve yönü modele göre farklı:** mGPT'de başka dildeki benzer kural neredeyse hiç bozulmuyor (en kötü anda 37 yerine 5–8 puan), Qwen3-0.6B'de daha çok bozuluyor ve sonda gerilemiyor (sonda 21 yerine 44 puan). Demek ki düzeltmenin modelde nereye yazıldığı da yayılmayı belirleyenlerden biri; nedenini sınamadım. Ön izlemenin isabeti kelime örneğine duyarlı çıktı: başka uydurma kelimelerde anında ön izlemenin hatası Qwen3-0.6B'de 6,2'den 11,7'ye, mGPT'de 7,6'dan 10,4'e büyüdü. Belirli kipte aynı kod ve tohum, ayrı makinelerde birebir aynı sayıyı verdi.
9. **Ana gözlemin belirsizliği ve ikinci birim.** Başka dildeki benzer kural, ilgisiz kuraldan en kötü anda 22 puan fazla bozuluyor (yüzde 95 aralık 18–26; görülmemiş modellerde 19 puan, aralık 8–26). Aynı üç davranış, projenin karar ölçüsü olan J biriminde de aynı sırada görülüyor. Aralıkları ve J tablosunu sonradan ekledim; betimleyicidir.
10. **Kuralın türü mü, dil mi? (K9; 27 Aralık)** Yukarıdaki maddelerde "benzer kural" hep ünlü uyumuydu ve hep birbirine yakın dillerdeydi; ikisi ayrılamıyordu. Ayırmak için İspanyolca sayı uyumu kuralını ekledim ve beş modelde 15 hücre koştum; okuma kuralını hücrelerden önce yazdım. Kuralın verdiği cümleler: (a) başka dildeki aynı tür kurala sızma ünlü uyumuna özgü değil, sayı uyumunda da görüldü (10 hücrenin 9'u; ilgisiz kurala göre en kötü anda +39,3 puan, yüzde 95 aralık 26,8–51,6); (b) diğer dilin iki kuralından, düzeltilenle aynı türde olanı daha çok bozuluyor (+52,2 puan; 43,1–61,7): belirleyen yalnız dil değil; (c) düzeltme, aynı dilin başka bir kuralını başka dilin ilgisiz kuralından daha çok bozuyor (+13,9 puan; 8,4–19,1): dil de belirliyor; (d) ikisinden hangisinin büyük olduğu ayrılamadı (+14,5 puan; aralık −0,6–28,5). İki birim (yanlış oranındaki artış, J kaybı) dört karşılaştırmada aynı sonucu veriyor; ilk üç fark, hangi model ailesi çıkarılırsa çıkarılsın sıfırdan ayrı kalıyor. Kuralda olmayan, sonradan gördüğüm iki şey (betimleyici): sızma yönlü (İngilizce düzeltilirken İspanyolca sayı kuralı 62,9 puan, ters yönde 27,0 puan bozuldu) ve "ilgisiz" dediğim kurallar tek tip değil (İngilizce sayı ↔ İspanyolca cinsiyet 10,5–10,8 puan; Türkçe ünlü uyumu 1,8–4,9 puan). Sayı uyumunun bu iki dilde ortak olduğu bilinen bir bulgudur (bölüm 7); burada ölçülen, bir ağırlık düzeltmesinin yan etkisidir.

## 6c. Öngörmek ve yönetmek: aracın ikinci sürümü (K13 ve sınaması; 28–29 Aralık)

Bölüm 0'daki sorunun ikinci yarısı şuydu: "bunu düzeltmeden önce görebilir ve yönetebilir miyim?" Ayrıntı: `arastirma_notlari/K13_arac.md`; ön kayıtlı sınama: `resmi/arac/on_kayit.md`, `results/arac-sinama/karar.md`.

1. **Son durum öngörülebiliyormuş.** Bölüm 6b'nin 7. maddesindeki ön izleme sonu göremiyordu, çünkü yalnız ilk adımdaki yönü uzatıyordu. Geçmiş düzeltmelerin tablosuna bakan öngörücü sonu görüyor: geliştirmede hatası eğitim yapmadan 6,2, 20 adımlık provayla 5,0 puan; modele bakmayan ortalamanınki 9,3.
2. **Yayılmayı iki şey birlikte belirliyor:** kural düzeltilene ne kadar benziyor ve özgün modelde ne kadar sağlam duruyor. Biri tek başına yetmiyor (hata 9,3 ve 20,9 puan), ikisi birlikte 6,2 puana indiriyor.
3. **Sızma kaçınılmaz değil.** Korumasız düzeltmede birlikte oynayan kurallar, istenince ayrı tutulabiliyor; tek biçim, kuralın geri kalanı oynamadan da değiştirilebiliyor.
4. **Aynı yayılma onarımda işe yarıyor.** Tek biçimde doğrusu öğretilince hiç gösterilmeyen biçimlerdeki hatanın çoğu gidiyor; hangi biçimin öğretildiği az fark ediyor.
5. **Ön kayıtlı sınama.** Hiç görülmemiş 18 modelde, 89 düzeltmede sekiz beklentinin yedisi doğrulandı. Öngörünün hatası provayla 6,2, sıfır adımda 8,4 puan; modele bakmayan ortalamanınki 11,5. Korunan kurallar araçsız 16,2 puan bozuldu, araçla 7,8 puan düzeldi. "Yalnız bu biçim" denince kuralın geri kalanı +73,7 yerine −0,4 puan oynadı. Onarımda öğretilen biçimde yanlış yüzde 31,7'den 0,3'e, hiç gösterilmeyen biçimlerde 19,8'den 5,3'e indi. Doğrulanmayan: yüzde 95'lik aralık yüzde 87 tuttu (gereken en az 88). Ayrıntı: `arastirma_notlari/K14_arac_sinamasi.md`.

## 7. Neyin yeni olduğu, neyin olmadığı

**Yeni olmayanlar; kaynak gösterilmesi gerekenler** (`07_KAYNAKLAR.md`, bölüm 0 ve 0b)

- Ayna formülü (LEACE-Switch, arXiv:2605.05220); yalnız cetvel olarak kullanıyorum.
- Eğitimden önce, gradyanlardan öngörü (arXiv:2612.28623, 2609.32818, 2607.21356; GradSim 2407.12828).
- Koruma için gradyan izdüşümü fikri (sürekli öğrenme yazını) ve veri seçimi (arXiv:2611.28560).
- Dilbilgisi özelliklerinin diller arasında ortak olması ve **aktivasyon** müdahalesinin dil aşması (arXiv:2410.06496, 2501.06346).
- Kurala aykırı ince ayar (MisFT, 2503.16401); dar ince ayarın geniş etkisi (2602.07852 ve akrabaları).
- "Önce bozulup sonra toparlanma": kararlılık boşluğu (sürekli öğrenme yazını, arXiv:2205.13452). İlk adımdan öngörünün yalnız erken evrede geçerli olması (arXiv:2609.32818). Kaynak taraması: `arastirma_notlari/R7_doz_yanit_kaynak_taramasi.md`.

**Taramada bulamadıklarım** (bulunamaması, olmadığı anlamına gelmez; bir yere sunulmadan önce yeniden aranmalıdır)

- Bir dilde ince ayarla yapılan kural düzeltmesinin başka dildeki benzer kurala sızmasının, ilgisiz kural denetimiyle birlikte ölçülmesi.
- Bir kural ailesinde "hangi koruma örneği hangi biçimi korur" tablosunun ölçülmesi ve eğitimden önce öngörülmesi; taşıyıcı biçim gözlemi.
- Aynı kuralın tek dilli ve çok dilli modellerde farklı oranda yayılması.
- Bilinen öngörü yöntemlerinin, cevap anahtarı kesin bir düzenekte nerede tutup nerede tutmadığının gösterilmesi.

## 8. İtirazlar ve denetimleri

| İtiraz | Denetim | Durum |
|---|---|---|
| "Ölçünüz anlamsız olabilir" | Bilinen müdahalelerle cetvel ayarı (ayna ≈ −1, silme ≈ 0, rastgele ≈ +1) | Yapıldı; her hücrede yinelenir |
| "Ek eğitim verisi de aynısını yapardı" | Plasebo koruma, aynı biçim ve tohumda | Yapıldı |
| "Model her şeyi bozmuş olabilir" | İlgisiz kelime çiftleri, ilgisiz kural (İngilizce sayı uyumu), sıradan metin | Yapıldı: sonda yerinde kaldılar. Yol boyunca ilgisiz kural 62 grubun 9'unda geçici olarak en az 10 puan bozuldu (6b, madde 2). Aynı dilin başka bir kuralını da ölçtüm (K9): en kötü anda 19,6 puan, sonda 7,2 puan; 10 hücrenin 9'unda yolda en az 10 puan bozuldu (6b, madde 10) |
| "Türkçe ve Macarca ekler aynı harfleri (a/e) kullanıyor; model harfi karıştırıyor" | Farklı ünlülü Macarca ekler (ó/ő, á/é); ters yönden: ó/ő'lü ek düzeltilince Türkçe a/e ekleri | İki yön de mGPT'de yapıldı; sızıntı iki yönde de görüldü (`arastirma_notlari/K3_harita_ilk_sonuclar.md`, bölüm 7 ve 8). Tek modelde |
| "Tek modele özgü" | Ayrı aileler, farklı boylar | Geliştirmede beş ailede (Qwen3 iki boy, mGPT, OLMo, SmolLM2, turkish-gpt2) ve görülmemiş modellerde görüldü; doğrulayıcı deneyde beş yeni modelde yinelendi. Büyüklük aileden aileye değişiyor; turkish-gpt2-large'da Türkçe düzeltilirken Macarca sonda bozuk kaldı (+21 puan) |
| "Tek dilli/çok dilli farkı model ailesinden geliyor olabilir" | Aynı mimaride (GPT-2) tek dilli ve çok dilli modeller | Kısmen; mGPT farkın yalnız çok dillilikten gelmediğini gösterdi |
| "Ters öğretmek yapay" | Onarım yönü | 17 hücrede, beş model ailesinde yapıldı (6b, madde 6) |
| "Yalnız uydurma kelimeler" | Gerçek kelime panelleri | Ölçülüyor; etki daha küçük |
| "Sonucu görüp seçtiniz" | Ön kayıt; öngörülerin eğitimden önce kaydı; kuradan üretilen kör kelimeler; yeni modeller | Yapıldı (28 Aralık; `resmi/README.md`) |
| "Rastlantı" | Birden çok eğitim tohumu; belirsizlik aralıkları | Geliştirmede 3–5 tohum, doğrulayıcı deneyde hücre başına 3 (sınama takımında 5) |
| "Yalnız sona baktınız" | Yol boyunca 20 adımda ölçüm; duraklar; sıradan metin de yol boyunca | Yapıldı (K7) |
| "Hücreler aynı güçte düzeltilmedi" | Doz; aynı durakta karşılaştırma | Yapıldı (K7) |
| "Öngörünüz basit bir tahminden iyi mi?" | Üç taban çizgisi: "değişmez", aynı tür grubun başka ailelerdeki ortalaması, tohumdan tohuma fark; uyarı için "kural türü benzerse uyar" | Yapıldı. Kısa prova doğrulayıcı deneyde ortalamadan 3,1 puan daha isabetliydi (D8a: tuttu); anında ön izleme ayırt edilemedi (D8b). Aracın ikinci sürümü aynı sınavdan 18 yeni modelde geçti mi: 18'inin 18'inde geçti (hata 6,2'ye karşı 11,5 puan; A1). Onarım yönünde ortalamadan ayırt edilemedi. Hükümlerden sonra kurulan daha güçlü rakiplere karşı: aynı provaya bakan doğrusal model en az o kadar iyi (5,2), sıfır adım da kural çiftinin ortalamasından ayırt edilemiyor (8,4'e karşı 8,8; `results/arac-sinama/taban.md`) |
| "Ayarı sonuca bakarak seçtiniz" | Seçim kaydı; sonradan gelen hücreler ayrı; görülmemiş modellerde öngörüler önce, düzeltmeler sonra; bütünlük betiği | Yapıldı (`results/dev/k7_doz_kilitli/kilitli_denetim.md`). Kilitli sınamanın modelleri önceki aşamalarda kullanılmıştı; hiç kullanılmamış modelleri doğrulayıcı deneye ayırdım |
| "Toparlanma kendiliğinden mi?" | Metin koruması kapalı denetim hücreleri | Yapıldı (üç ailede) |
| "Öğrenme hızına, rütbeye, kelimelere, seçilen biçime özgü" | Sağlamlık hücreleri | Rütbe, uzun eğitim, yavaş öğrenme, korumasız tarif, başka kelimeler ve uyarlayıcının yeri üç modelde yapıldı. Örüntü tek katmanlı uyarlayıcıda ve korumasız tarifte değişiyor; ön izleme başka kelimelerde zayıflıyor (6b, madde 8) |
| "Benzer kural mı, benzer dil mi?" | Aynı dilde iki ayrı kural; iki dilde aynı tür ikinci bir kural çifti (sayı uyumu) | Yapıldı (K9; beş model, 15 hücre) ve doğrulayıcı deneyde yinelendi (D3, D4): ikisinin de payı var; hangisinin büyük olduğu ayrılamadı. İki dil, tek kural türü çifti |
| "Bütün sayıları tek bir betik hesaplıyor" | Ham kayıtlardan, ayrı bir kodla yeniden hesap | Yapıldı: öngörüler, hatalar, yolun durakları (yanlış oranında ve J kaybında) ve dört göz tabloları (`results/bench-confirm/doz/capraz_denetim.md` ve geliştirme klasörlerindeki karşılıkları); aralıklar ve uyarı tabloları kapsam dışı |

## 9. Bilinen sınırlılıklar

- Fince ünlü uyumu mGPT, Phi-4-mini ve gpt2-finnish'te ölçülebiliyor; Qwen ailesinde kurulamıyor (ince ünlülü ekler iki parçaya bölünüyor). Bkz. `arastirma_notlari/K5_uc_dilli_matris.md`.
- İlk ön izleme yalnız silinme anına kadar olan evreyi görüyor. Aracın ikinci sürümü sonu da öngörüyor (6c); ama tek bir düzeltme tarifinden öğrendi ve yalnız kurulu altı kuralda sınandı.
- Tek düzeltme ailesi (LoRA + Adam); tam ince ayarı ve başka düzenleme yöntemlerini ölçmedim.
- Reçete yalnız "tek parça" yayılan kurallarda (İngilizce) güvenilir.
- Modeller 0,1–5 milyar parametre; daha büyüklerinde ne olacağı bilinmiyor.
- Diller arası sızıntının nedenini (ortak iç özellik mi, ortak çıkış belirteçleri mi) ayırmadım.
- "Kuralın türü mü, dil mi" sorusunu iki dilde (İngilizce, İspanyolca) ve tek kural türü çiftinde (sayı uyumu) sınadım; ikisi de Hint-Avrupa dilidir. Hangisinin büyük olduğu ayrılamadı. Sızmanın yönlü olmasının nedenini sınamadım. "Benzer / ilgisiz" etiketi kabadır: cinsiyet uyumu ile sayı uyumu, ünlü uyumuna göre birbirine daha yakın davrandı.

## 10. Doğrulayıcı deney

Hangi bulguların hipotez olduğunu, eşikleri, modelleri ve görevleri sonuç görülmeden önce `resmi/on_kayit.md` dosyasına yazıp kilitledim. Deney 28 Aralık 2026'da koştu; hükümler `results/bench-confirm/karar.md`, nasıl yürütüldüğü `resmi/README.md` içindedir.

Aracın sınaması ayrı bir ön kayıttır (29 Aralık 2026): `resmi/arac/on_kayit.md`, hükümler `results/arac-sinama/karar.md`. İki deney birbirinin hükmünü değiştirmez.
