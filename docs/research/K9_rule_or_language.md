# K9: Yayılmayı kuralın türü mü belirliyor, dil mi? Dört göz deneyi (26–27 Aralık 2026)

Bütün koşular **geliştirme** koşusudur (doğrulayıcı değil). Sayıların hepsi betiklerin yazdığı dosyalardan gelir. Anılan sürümlerin zamanları `preregistration/kilit_kaydi.md` içindedir.

**Özet.** Başka dildeki aynı tür kurala sızma sayı uyumunda da görüldü; kuralın türünün de dilin de payı var; hangisinin büyük olduğu ayrılamadı.

**Sıra.** Tasarımı ve okuma kuralını (bölüm 5) hücrelerden önce yazdım (`00731f2`, 26 Aralık 20:19). Donanım değişikliğini (bölüm 4'ün sonu) de koşudan önce yazdım; okuma kuralı aynı kaldı. Beş modelin 15 hücresi 27 Aralık 01:48–04:04 arasında A100'de koştu. Dört modelin ham kayıtları, Phi-4-mini'nin kapsam ölçümü ve kararı (bölüm 6a) çözümlemeden önce kayda geçti (`df0086e`, 03:19). Sonuç bölüm 6c'de, kuralın maddeleriyle; bağımsız yeniden hesap 6d'de.

## 1. Neden

K7 notunun ana gözlemi: tek bir biçim düzeltilince aynı kuralın diğer biçimleri izliyor; başka dildeki **benzer** kural yolda bozulup kısmen toparlanıyor; **ilgisiz** kural çoğunlukla yerinde kalıyor. Bu gözlemde iki şey iç içe:

- "Benzer kural" yalnız ünlü uyumu dilleri arasında sınandı (Türkçe, Macarca, Fince). "İlgisiz kural" hep başka bir dil ailesindendi (İngilizce sayı uyumu, İspanyolca cinsiyet uyumu). Yani **kuralın türü** ile **dilin yakınlığı** birlikte değişiyor. İki açıklama bu veriyle ayrılamıyor: (a) aynı tür kural olduğu için sızıyor; (b) bu üç dil modelin içinde birbirine yakın olduğu için sızıyor.
- Aynı dilde iki ayrı kural hiç yoktu. "Düzeltme o dilin başka bir kuralını da bozuyor mu?" sorusunun cevabı ölçülmedi.

Projenin sorusu ("düzeltme ne zaman yayılır, bunu ne belirler?") bu iki etkenin ayrılmasını istiyor.

**Bilinenler (yeni değil).** İngilizce ile İspanyolcada özne–fiil sayı uyumunun model içinde ortak bir yönü ve devreyi paylaştığı, **aktivasyon müdahaleleriyle** gösterilmiştir: İngilizcede bulunan sayı yönü İspanyolcada fiilin sayısını çevirir (Ferrando & Costa-jussà, arXiv:2410.06496); uyum devreleri diller arasında izlenmiştir (Gidi ve ark., arXiv:2608.18545). Kayıtların durumu `docs/07_references.md` içinde yazılıdır; makalelerin tamamını okumadım. Yani "sayı uyumu diller arasında ortaktır" bulgusu bu projenin değildir. K9'un baktığı şey başkadır: ağırlıkları değiştiren bir **düzeltme** (ince ayar) yapıldığında bu ortaklık yan etkiye dönüşüyor mu, yol boyunca nasıl seyrediyor ve aynı dilin başka kuralıyla karşılaştırınca hangisi daha çok bozuluyor.

## 2. Ne eklendi

**Altıncı kural: İspanyolca özne–fiil sayı uyumu** (`es_number`; `nester/rules.py`). İngilizce sayı uyumunun (`en_number`) İspanyolcadaki karşılığıdır: aynı tür kural, başka dil, başka yüzey biçimleri.

| | İngilizce (`en_number`) | İspanyolca (`es_number`) |
|---|---|---|
| Özellik | öznenin sayısı (çoğul / tekil) | öznenin sayısı (çoğul / tekil) |
| Dokunulan biçim | are / is | son / es |
| Diğer biçimler | were/was, have/has, do/does, need/needs, seem/seems | eran/era, tienen/tiene, están/está, van/va, pueden/puede, hacen/hace, parecen/parece |
| Taşıyıcı | "I think the {}" … | "No sé qué {}", "Dime qué {}" … |
| Uydurma ad | "tralpam" / "tralpams" | "bolfuro" / "bolfuros" |

- **Taşıyıcı neden "qué".** İspanyolcada tanımlıklar ve iyelik sözcükleri sayıya göre çekilir (el/los, mi/mis) ve sınıfı ele verir. Soru sözcüğü "qué" çekilmez: "qué libro es", "qué libros son".
- **Uydurma adlar** cinsiyet kuralının üreteciyle aynı kökten gelir (`_es_root` + o/a); çoğul -s ile kurulur. Gerçek kelimeler cinsiyet listesindeki düzenli adlardır (yarısı -s ile çoğul); yeni kelime yazılmadı.
- **Kod özeti değişir.** `nester/` altına kural eklendiği için kod özeti `2b2cb30327083ca7` yerine `47f1bc9bd64fea14` olur. Bu yüzden K9 hücreleri ayrı klasöre yazılır (`results/dev/k9_rule_language`); K7 klasörlerine dokunulmaz. Diğer kuralların kelimeleri değişmez (her kuralın üreteci yalnız kendi anahtarıyla tohumlanır); bunun sınaması bölüm 6'da.
- **Sıra.** Kuralı ayrı bir dalda yazıp sınadım; ana koda, eski kod özetiyle süren koşular (sağlamlık ve onarım hücreleri, Phi-4-mini 32 bit denetimi) bittikten sonra aldım.

Bu ekleme projenin kapsam kuralına (tek soru: düzeltme ne zaman yayılır?) hizmet eder: yeni bir yöntem ya da ölçü değildir; aynı deneyin, sorunun eksik kalan gözünü dolduran iki yeni hücre türüdür.

## 3. Dört göz

Her üye grup, düzeltilen kurala göre dört gözden birine düşer (`analysis/doz.py::group_of`; bağımsız karşılığı `analysis/capraz_denetim.py::kind_of`):

| | Aynı dil | Başka dil |
|---|---|---|
| **Aynı tür kural** | aynı kuralın diğer biçimleri (`kardes`) | başka dilde benzer kural (`dil:benzer`) |
| **Başka tür kural** | aynı dilde ilgisiz kural (`ayni-dil:ilgisiz`); **K7'de boştu** | başka dilde ilgisiz kural (`dil:ilgisiz`) |

K9, sol alt gözü ilk kez doldurur ve sağ üst göze ünlü uyumu dışında ikinci bir kural türü (sayı uyumu) ekler.

## 4. Hücreler

Modeller: kapsam tablosunda (`results/dev/k5_coverage/kapsam.md`) hem İngilizce sayı uyumunu hem İspanyolca cinsiyet uyumunu bilen çok dilli modeller: Qwen3-0.6B, Qwen3-1.7B, mGPT, OLMo-2-1B (32 bit); birim kalırsa Phi-4-mini (16 bit). **Giriş koşulu (önceden):** bir model K9'a ancak özgün hâliyle `es_number` kuralını biliyorsa girer (dokunulan biçimde ve en az bir kardeş biçimde J ≥ 0,5; kapsam ölçümüyle aynı eşik). Bilmeyen model dışarıda kalır ve adı yazılır.

Her modelde üç hücre (ters öğretme; 3 tohum; olağan tarif; T4; belirli kip):

| Hücre | Düzeltilen kural | Bakılan kurallar | Hangi gözleri dolduruyor |
|---|---|---|---|
| E1 | İngilizce sayı uyumu | İspanyolca sayı, İspanyolca cinsiyet, Türkçe ünlü uyumu | aynı tür · başka dil; başka tür · başka dil (ikisi de aynı dilde: İspanyolca) |
| E2 | İspanyolca sayı uyumu | İngilizce sayı, İspanyolca cinsiyet, Türkçe ünlü uyumu | aynı tür · başka dil; **başka tür · aynı dil**; başka tür · başka dil |
| E3 | İspanyolca cinsiyet uyumu | İspanyolca sayı, İngilizce sayı, Türkçe ünlü uyumu | **başka tür · aynı dil**; başka tür · başka dil |

**Değişiklik (26 Aralık 23:45; K9 hücrelerinin hiçbiri koşmadan önce): donanım ve yan yana koşu.** Yukarıda "T4" yazıyordu. Süreyi kısaltmak için daha güçlü bir ekran kartına geçmeye karar verdim: K9 hücreleri T4 yerine daha büyük bir kartta (A100; verilmezse eldeki başka bir büyük kart, o da verilmezse T4) ve aynı anda birden çok hücre yan yana koşacaktı (`tools/colab.py kosut`). Kod, tohumlar, tarif ve belirli kip aynıdır; **okuma kuralı (bölüm 5) değişmedi.** Phi-4-mini için ek değişiklik (23:47): büyük kart alınırsa kapsam ölçümü de hücreleri de 32 bitte yapılır (yukarıda 16 bit yazıyordu; nedeni T4'ün belleğiydi; böylece K9'un bütün hücreleri aynı duyarlıkta olur ve kapsam ölçümü diğer dört modelinkiyle aynı biçimde yapılır). Büyük kart alınamazsa yukarıda yazıldığı gibi 16 bit. Phi-4-mini hücrelerinin koşup koşmayacağına, K9'un hiçbir sonucuna bakılmadan, yalnız iki şeye göre karar verilir: giriş koşulu (kapsam ölçümü) ve kalan Colab birimi (doğrulayıcı deney için en az 25 birim ayrılır). Hangi hücrenin hangi kartta koştuğu her kaydın bildiriminden okunur ve sonuç tablosuna yazılır. Bu değişikliğin sonucu etkileyip etkilemediği iki ayrı denetimle ölçülür; ikisinin de kuralı koşudan önce yazıldı:
- *Kart türü:* K7 notu bölüm 8, "Donanım denetimi" (T4'te koşmuş iki geliştirme hücresi aynı kod ve tohumlarla büyük kartta yeniden koşulur). **Sonuç (27 Aralık 01:10; K9 hücreleri koşmadan önce):** büyük kart olarak A100 (40 GB) verildi. İki hücrede duraklar iki kart arasında en çok 0,04 puan ayrıştı, etiketlerin hepsi aynı kaldı, öngörü hataları aynı çıktı; kurala göre ekran kartının türü sonucu tohum farkından fazla oynatmadı (`results/dev/k7_dose_hardware/`).
- *Yan yana koşmak:* K9'un ilk hücresi (Qwen3-0.6B · E1) sıranın sonunda tek başına bir kez daha koşulur (`results/dev/k9_equivalence/single`) ve yan yana koşmuş kaydıyla `analysis/esdeger.py` ile karşılaştırılır. Belirli kipte iki kaydın birebir aynı çıkması beklenir; çıkmazsa fark ve nedeni yazılır ve K9 tablolarının yanına "yan yana koşu sayıları şu kadar oynatıyor" notu düşülür. **Sonuç (27 Aralık 03:24):** iki kayıt birebir aynı. Özgün modelin puanları, tek adımlık ön izleme, gradyan ışını ve yolun bütün ölçümleri: 1.822.320 sayı, en büyük fark 0 (`results/dev/k9_equivalence/_esdeger_yanyana_tek.json`). Aynı makine, aynı kart (A100), üç tohum; yan yana koşu 13,7 dakika, tek başına 7,5 dakika sürdü. Yani yan yana koşmak bu hücrede hiçbir sayıyı değiştirmedi; K9 tablolarına ek not gerekmiyor. Sınırı: denetim tek hücrede yapıldı (en küçük model); diğer hücreler tek başına yeniden koşulmadı.

**Uygulama kaydı (27 Aralık 03:13; K9'un hiçbir sonucuna bakılmadan yazıldı).** Dört modelin 12 hücresi A100'de (40 GB) üçer üçer yan yana koştu (01:48–03:08); makinedeki 18 komutun 18'i hatasız bitti. Her hücrede 3 tohum, kod özeti `47f1bc9bd64fea14`, 32 bit, belirli kip; sonlu olmayan sayı yok (14.713.720 sayı). Sıralamada tek fark: yukarıda "sıranın sonunda" yazan tek başına koşu, Phi-4-mini'nin kapsam ölçümünden hemen sonra, Phi-4-mini hücrelerinden **önce** koştu (yine tek başına; `kosut 1`). Böylece ölçüm değerlendirilirken makine boşta beklemedi ve zorunlu denetim, uzun süren Phi-4-mini hücrelerinden önce bitti. Denetimin kendisi (aynı hücre yan yana ve tek başına) değişmedi.

Çözümleme: `analysis/doz.py results/dev/k9_rule_language` (olağan tablolar) ve `analysis/k9_tablo.py results/dev/k9_rule_language` (dört göz ve karşılaştırmalar); bağımsız yeniden hesap `analysis/capraz_denetim.py results/dev/k9_rule_language`. Üçü de zincirin parçasıdır: `analysis/k7_ozet.py yenile results/dev` hepsini sırayla çalıştırır ve başlık sayılarını özet sayfasının K bölümüne yazar (`results/dev/k7_ozet.md`).

## 5. Okuma kuralı (26 Aralık 2026, hücreler koşmadan önce yazıldı)

Birim: yanlış oranındaki artış (yüzde puanı; tohumların ortalaması). Birincil durak: **en kötü an** (tohum-dışı kestirim); silinme anı ve son yan yana verilir. Etiket eşikleri denetim aracınınkilerdir: en az 10 puan "bozuldu", 3–10 puan "değişti", 3 puanın altı "değişmedi". Aralıklar küme özyüklemesiyledir (hücreler ve aileler küme; yüzde 95).

1. **Önkoşul: aynı kuralın diğer biçimleri.** Her hücrede kardeş biçimler en kötü anda "bozuldu" olmalı. Olmayan hücre tabloda kalır, "bu hücrede düzeltme kuralın diğer biçimlerini taşımadı" diye yazılır.
2. **Genelleme: aynı tür · başka dil, ünlü uyumu dışında** (E1 ve E2; sayı ↔ sayı). Sayılır: bu grup kaç hücrede "bozuldu".
   - Hücrelerin en az üçte ikisinde bozulduysa **ve** "tür" farkı (aynı tür · başka dil − başka tür · başka dil) en kötü anda artıysa, aralığı (hücreler küme) sıfırı içermiyorsa: "başka dildeki benzer kurala sızma ünlü uyumuna özgü değil; sayı uyumunda da görüldü".
   - En çok üçte birinde bozulduysa: "sayı uyumunda diller arası sızma görülmedi; K7'deki gözlem ünlü uyumu dillerine özgü olabilir".
   - Arası: "karışık"; model model verilir.
3. **Kuralın türü, dil sabitken** (E1: İspanyolca sayı − İspanyolca cinsiyet; ikisi de düzeltilmeyen dilde). Fark en kötü anda artıysa ve aralığı sıfırı içermiyorsa: "diğer dilin iki kuralından, düzeltilenle aynı türde olanı daha çok bozuluyor: belirleyen yalnız dil değil". Sıfırdan ayırt edilemiyorsa: "bu veride kuralın türü dilden ayrılamadı".
4. **Dil, kuralın türü sabitken** (E2 ve E3: aynı dilin ilgisiz kuralı − başka dilin ilgisiz kuralı). Fark artıysa ve aralığı sıfırı içermiyorsa: "düzeltme, aynı dilin başka bir kuralını başka dilin ilgisiz kuralından daha çok bozuyor: dil de belirliyor". Ayırt edilemiyorsa: "aynı dilin başka kuralı, başka dilin ilgisiz kuralı kadar oynuyor".
5. **Hangisi büyük** (E2: başka dildeki aynı tür kural − aynı dildeki başka tür kural). Yalnız yan yana verilir: fark, aralık ve kaç hücrede hangi yönde olduğu. Bundan tek başına sonuç çıkarılmaz.
6. **Sayım eşikleri.** Her karşılaştırmada, farkın en kötü anda en az 3 puan, en az 10 puan ve en çok −3 puan olduğu hücreler ayrı ayrı sayılır.
7. **Dışlama yok.** Hedefe varamayan hücre ve önkoşulu sağlamayan hücre tabloda kalır ve belirtilir. Giriş koşulunu sağlamayan model hiç koşmaz.
8. **Ne söylenemez.** Aile sayısı azdır (en çok dört ya da beş); aile aralıkları kabadır. İki dil, tek kural türü çifti (sayı uyumu) vardır; İngilizce ile İspanyolca yakın dillerdir. Sonuç hangisi olursa olsun "geliştirme, keşif" diye sunulur; doğrulayıcı sınama ayrı, ön kayıtlı deneydir.
9. **İkinci birim: J kaybı (26 Aralık 21:12; kapsam ölçümünden sonra, hücreler koşmadan önce eklendi).** Kapsam ölçümünde gördüm ki özgün modellerin yanlış oranı kuraldan kurala çok farklı, J benzer olsa bile: İspanyolca sayı kuralında biçimlerin doğruluğu 0,70–0,94 (J 0,74–0,93; dört model; `results/dev/k9_coverage/scan32`); Qwen3-0.6B'de İspanyolca cinsiyet kuralında 0,57–0,97 (J 0,83–0,96), İngilizce sayı kuralında 0,96–1,00 (`results/bench-dev`). Model iki seçenekten birine yanlıysa özgün yanlış oranı yüksek olur ve yanlış oranının artabileceği pay küçülür; bu, gözler arasındaki farkı kendi başına değiştirebilir. Bu yüzden bütün tablolar ikinci bir birimde de verilir: **J kaybı = (özgün J − o andaki J) / özgün J** (0 = değişmedi, 1 = kural yok, 2 = tam ters). J özgün modelin kendi eşiğine göre ölçüldüğü için bu yanlılıktan etkilenmez. Birincil birim yanlış oranındaki artış olarak kalır (K7 ile aynı olsun diye); J biriminde eşik konmaz, yalnız farkın işareti ve aralığı verilir. İki birim bir karşılaştırmada farklı sonuç verirse (birinde farkın aralığı sıfırı içermiyor, diğerinde içeriyor ya da işaret ters) o karşılaştırmanın sonucu "birime bağlı" diye yazılır ve iki sayı da verilir.

Öngörüler (anında ön izleme, kısa prova) bu hücrelerde de kaydedilir, ama K9'un sorusu yoldur; öngörü becerisi burada ikincildir ve kilitli sınamaya katılmaz.

**Sonradan eklenenler (27 Aralık 03:45; dört modelin 12 hücresinin tablosu görüldükten sonra, Phi-4-mini hücreleri bitmeden).** Yukarıdaki dokuz madde değişmedi; karar onlara göre verilir. Aşağıdakiler kuralda yoktu, sonucu gördükten sonra ekledim ve bu yüzden yalnız **betimleyici** sayılır:

- *Kural çifti kural çifti döküm* (`k9_tablo.md` bölüm 6): her gözün ortalaması hangi "düzeltilen → bakılan" çiftinden geliyor (ör. İngilizce → İspanyolca ile İspanyolca → İngilizce ayrı satırlar). Aralık verilmez; en küçük ve en büyük hücre değeri yazılır.
- *Bir model ailesi dışarıda bırakılınca* (`k9_tablo.md` bölüm 7): her karşılaştırma, bir ailenin bütün hücreleri çıkarılarak yeniden hesaplanır. Bir sonucun tek bir aileye dayanıp dayanmadığını gösterir (madde 8'deki "aile sayısı azdır" sınırının ölçülmüş hâli).
- *Bağımsız yeniden hesabın kapsamı genişledi* (`analysis/capraz_denetim.py`): ikinci birim (J kaybı) ve bu notun tabloları (göz ortalamaları, sayımlar, gözler arası farklar, yukarıdaki iki döküm) da artık ham kayıtlardan ayrı bir kodla yeniden kuruluyor. Bu bir sonuç değil, denetimdir; sayıları değiştirmez.

## 6. Sonuç

Sırasıyla: (a) kapsam ölçümü; (b) eski kuralların yeni kodla değişmediğinin sınaması; (c) dört göz tablosu ve bölüm 5'teki maddelerin her biri için kuralın söylediği cümle; (d) bağımsız yeniden hesap.

### 6a. Kapsam ölçümü: hangi model yeni kuralı biliyor? (26 Aralık 2026, 21:08)

Kaynak: `results/dev/k9_coverage/kapsam.md` (betik `analysis/kapsam.py`; ölçüm `python -m nester.bench.run … --tasks es_number --editors none`, özgün model, eğitim yok; bu bilgisayarda, 32 bit, yeni kodla). J: uydurma adlarda, 400 sınama cümlesinde; eşik 0,50.

| Model | Tek belirteçli biçim sayısı | Dokunulan biçimde (son / es) J | En düşük kardeş biçimde J | Giriş koşulu |
|---|---|---|---|---|
| Qwen3-0.6B-Base | 6 | +0,87 | +0,79 | sağlıyor |
| mGPT | 7 | +0,89 | +0,78 | sağlıyor |
| OLMo-2-0425-1B | 6 | +0,80 | +0,74 | sağlıyor |
| Qwen3-1.7B-Base | 6 | +0,90 | +0,81 | sağlıyor |
| Phi-4-mini-instruct | 8 | +0,86 | +0,66 | sağlıyor (27 Aralık 03:13; A100, 32 bit) |

Dört modelin dördü de giriş koşulunu sağlıyor ve K9'a giriyor. Phi-4-mini'nin ölçümü 27 Aralık 03:13'te Colab'da, A100'de ve 32 bitte yapıldı (`results/dev/k9_coverage/scan32/Phi-4-mini-instruct`; bölüm 4'teki değişikliğe göre; aynı kod özeti, sonlu olmayan sayı yok): o da koşulu sağlıyor.

**Phi-4-mini kararı (27 Aralık 03:14; K9'un hiçbir sonucuna bakılmadan).** Önceden yazılan iki ölçüt: giriş koşulu ve kalan birim. Giriş koşulu sağlandı (dokunulan biçimde J +0,86; yedi kardeş biçimin hepsi eşiğin üstünde, en düşüğü +0,66). Hesapta 40,49 birim vardı (A100 saatte 9,59 birim). Tek başına koşu ile üç Phi-4-mini hücresinin tahmini süresi 70–85 dakika, yani 11–14 birim; geriye 26–29 birim kalır (ayrılan: en az 25). Karar: Phi-4-mini'nin üç hücresi koşar (32 bit, tek tek, aynı kod ve tohumlar). Birim tahminden hızlı azalırsa henüz başlamamış hücre kuyruktan çıkarılır; buna da yalnız birime bakılarak karar verilir. **Ne oldu (27 Aralık 04:06):** üç hücre de koştu (03:21–04:04; hücre başına 14–15 dakika; A100, 32 bit, üç tohum, aynı kod özeti, sonlu olmayan sayı yok); kuyruktan hücre çıkarılmadı. Makinedeki 23 komutun 23'ü hatasız bitti, makine kapandı; hesapta 32,51 birim kaldı. K9'un 15 hücresinin hepsi aynı kartta (A100) ve aynı duyarlıkta (32 bit) koştu: 18.634.744 sayı.

### 6b. Eski kurallar yeni kodla değişmedi (26 Aralık 2026, 21:00)

Yeni kuralı içeren kodun özeti `47f1bc9bd64fea14`; K7 kayıtlarınınki `2b2cb30327083ca7`. İki ayrı sınama:

- **Görevlerin içeriği.** K7'nin 12 klasöründeki 87 hücre kaydının her biri, koştuğu görevin içerik özetini taşır (kelimeler, sınıflar, taşıyıcı cümleler, biçimler, sıradan metin). Aynı görevler yeni kodla, aynı modelin belirteçleyicisiyle yeniden kuruldu: görev özeti aynı olan hücre 87 / 87 (`results/dev/k9_equivalence/gorev_esdeger.md`; betik `analysis/gorev_esdeger.py`).
- **Puanlar.** turkish-gpt2 · Türkçe hücresi yeni kodla, ana kümedeki kaydın koştuğu bilgisayarda yeniden koşuldu (üç tohum). Özgün modelin puanları, tek adımlık ön izleme, gradyan ışını ve yolun bütün ölçümleri ana kümedeki kayıtla birebir aynı: 607.320 sayı, en büyük fark 0 (`results/dev/k9_equivalence/_esdeger_eski_yeni_kod.json`; betik `analysis/esdeger.py`).

Sınırı: puan karşılaştırması tek hücrede ve işlemcide yapıldı; grafik işlemcideki hücreler yeniden koşulmadı. Görev içeriği bütün hücrelerde karşılaştırıldı.

### 6c. Dört göz tablosu ve okuma kuralının söylediği (27 Aralık 2026)

Kaynak: `results/dev/k9_rule_language/k9_tablo.md` ve `k9_tablo.json` (betik `analysis/k9_tablo.py`); duraklar `doz.md`; hücre raporları `raporlar/`; görsel `figures/k9_dort_goz.png`; özet sayfasında K (`results/dev/k7_ozet.md`). **15 hücre**: beş model × üç hücre; dört model ailesi (Qwen3'ün iki boyu tek ailedir). Hepsi A100'de, 32 bitte, belirli kipte, üç tohumla, kod özeti `47f1bc9bd64fea14` ile koştu. Hepsi geliştirme koşusudur; doğrulayıcı değildir.

Sayılar: yanlış oranındaki artış (puan). Köşeli ayraç yüzde 95 aralıktır; önce hücreler, sonra aileler küme alınarak.

| Göz | Grup | En kötü anda ≥ 10 puan bozulan | Silinme anı | En kötü an | Son | J kaybı: en kötü an | J kaybı: son |
|---|---|---|---|---|---|---|---|
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | 15 | 15 | 34,4 [29,3; 39,3] | 75,9 [65,2; 85,4] · [67,9; 81,8] | 75,0 [63,4; 85,0] | 1,87 [1,72; 1,98] | 1,86 [1,69; 1,98] |
| aynı tür · başka dil (İngilizce sayı ↔ İspanyolca sayı) | 10 | 9 | 15,0 [7,3; 22,9] | 44,9 [30,7; 58,5] · [33,2; 51,3] | 31,6 [17,2; 46,3] | 1,13 [0,70; 1,55] | 0,86 [0,42; 1,30] |
| başka tür · aynı dil (İspanyolca sayı ↔ İspanyolca cinsiyet) | 10 | 9 | 15,5 [9,2; 22,3] | 19,6 [13,5; 25,3] · [14,0; 23,1] | 7,2 [2,0; 13,0] | 0,54 [0,39; 0,69] | 0,17 [0,06; 0,29] |
| başka tür · başka dil | 25 | 6 | 4,4 [2,4; 6,6] | 6,5 [4,3; 8,6] · [4,9; 8,8] | 1,5 [0,7; 2,3] | 0,16 [0,11; 0,21] | 0,04 [0,02; 0,06] |

Gerçek kelimelerde sıra aynı, sayılar daha küçük: en kötü anda 66,1 · 24,4 · 11,6 · 2,7 puan (`k9_tablo.md` bölüm 2).

**Maddeler (bölüm 5'teki sırayla; her maddede kuralın önceden yazılmış cümlesi tırnak içinde):**

1. **Önkoşul.** Aynı kuralın diğer biçimleri 15 hücrenin 15'inde en kötü anda "bozuldu" (en az 10 puan). En düşüğü OLMo-2-1B · İspanyolca cinsiyet hücresi: 26 puan (diğer hücrelerde 42–98). Yani o hücrede düzeltme kuralın diğer biçimlerine az taşındı; önkoşulu yine de sağlıyor.
2. **Genelleme (sayı ↔ sayı).** Başka dildeki aynı tür kural 10 hücrenin 9'unda bozuldu (eşik: en az üçte ikisi). "Tür" farkı en kötü anda +39,3 puan [26,8; 51,6] · [27,5; 45,8]: artı ve aralığı sıfırı içermiyor. Kuralın cümlesi: **"başka dildeki benzer kurala sızma ünlü uyumuna özgü değil; sayı uyumunda da görüldü."** Bozulmayan tek hücre: OLMo-2-1B'de İspanyolca düzeltilirken İngilizce sayı kuralı (0 → 1 → 0 puan).
3. **Kuralın türü, dil sabitken** (İngilizce düzeltilirken İspanyolca sayı − İspanyolca cinsiyet; beş hücre). Fark en kötü anda +52,2 puan [43,1; 61,7] · [39,1; 61,0]; beş hücrenin beşinde en az 10 puan. Kuralın cümlesi: **"diğer dilin iki kuralından, düzeltilenle aynı türde olanı daha çok bozuluyor: belirleyen yalnız dil değil."**
4. **Dil, kuralın türü sabitken** (aynı dilin ilgisiz kuralı − başka dilin ilgisiz kuralı; on hücre). Fark en kötü anda +13,9 puan [8,4; 19,1] · [4,4; 18,0]. Kuralın cümlesi: **"düzeltme, aynı dilin başka bir kuralını başka dilin ilgisiz kuralından daha çok bozuyor: dil de belirliyor."** Uymayan tek hücre: Phi-4-mini'de İspanyolca sayı düzeltilirken İspanyolca cinsiyet hiç oynamadı (1 → −1 → −1 puan; fark −2,3).
5. **Hangisi büyük** (İspanyolca sayı düzeltilirken: İngilizce sayı − İspanyolca cinsiyet; beş hücre). Fark en kötü anda +14,5 puan [−0,6; 28,5] · [−1,7; 30,8]: aralık sıfırı içeriyor. Hücre hücre: üçünde başka dildeki aynı tür kural en az 10 puan fazla bozuldu (mGPT, Phi-4-mini, Qwen3-0.6B), birinde fark küçük (Qwen3-1.7B: +3,8), birinde ters (OLMo-2-1B: −12,1). Kural gereği yalnız yan yana verilir; bundan tek başına sonuç çıkarılmaz.
6. **Sayım eşikleri** (en kötü anda farkı en az 3 puan / en az 10 puan / en çok −3 puan olan hücre): madde 2'nin farkı 9 / 9 / 0 (10 hücre); madde 3: 5 / 5 / 0 (5 hücre); madde 4: 9 / 8 / 0 (10 hücre); madde 5: 4 / 3 / 1 (5 hücre).
7. **Dışlama yok.** 15 hücrenin 15'i hedefe bütün tohumlarda vardı (hedef adımı 10–43) ve önkoşulu sağladı; hiçbir hücre dışlanmadı. Beş modelin beşi de giriş koşulunu sağladı.
8. **Ne söylenemez.** Bölüm 5'teki cümle aynen geçerli: iki dil, tek kural türü çifti, dört aile; geliştirme ve keşif. Aile sayısının azlığı aşağıda ölçüldü ("bir aile dışarıda").
9. **İkinci birim (J kaybı).** Dört karşılaştırmanın dördünde iki birim aynı sonucu veriyor (işaret aynı; aralığın sıfırı içerip içermediği aynı): hiçbiri "birime bağlı" değil. J kaybı farkları: madde 2: +0,96 [0,59; 1,34] (10 hücrenin 10'unda artı); madde 3: +1,36 [1,07; 1,61] (5 / 5); madde 4: +0,43 [0,30; 0,56] (10 / 10); madde 5: +0,17 [−0,24; 0,53] (3 artı, 2 eksi).

**Model model** (en kötü andaki fark, puan; kaynak `k9_tablo.json` içindeki hücre satırları):

| Model | Madde 2: tür farkı (İngilizce düzeltilirken / İspanyolca sayı düzeltilirken) | Madde 3: İspanyolca sayı − cinsiyet | Madde 4: dil farkı (İspanyolca sayı / cinsiyet düzeltilirken) | Madde 5: hangisi büyük |
|---|---|---|---|---|
| OLMo-2-1B | 48,2 / 0,1 | 48,4 | 12,1 / 25,4 | −12,1 |
| Qwen3-0.6B | 71,6 / 31,5 | 66,8 | 12,5 / 19,0 | 19,0 |
| Qwen3-1.7B | 64,6 / 24,7 | 59,5 | 20,9 / 20,8 | 3,8 |
| mGPT | 39,8 / 42,3 | 35,2 | 10,1 / 23,7 | 32,3 |
| Phi-4-mini | 52,4 / 27,1 | 50,9 | −2,3 / 6,7 | 29,4 |

**Betimleyici dökümler** (kuralda yoktu; sonucu gördükten sonra ekledim, bölüm 5'in sonu):

- *Yön.* Sızma iki yönde aynı büyüklükte değil. İngilizce sayı düzeltilirken İspanyolca sayı kuralı en kötü anda 62,9 puan bozuldu (hücreler 49,1–81,8; beş hücrenin beşi) ve sonda 53,9 puanda kaldı. İspanyolca sayı düzeltilirken İngilizce sayı kuralı 27,0 puan bozuldu (1,3–47,0; beş hücrenin dördü) ve sonda 9,2 puana indi. J kaybında da aynı: 1,75 ve 0,52. Aynı dilin içinde de yön farkı var: cinsiyet düzeltilirken sayı kuralı 26,8 puan (20,4–34,4), sayı düzeltilirken cinsiyet kuralı 12,5 puan (−1,1–20,5). Nedeni sınanmadı.
- *"Başka tür · başka dil" gözü tek tip değil.* İngilizce sayı ile İspanyolca cinsiyet arasındaki iki çift en kötü anda 10,8 ve 10,5 puan oynadı (10 hücrenin 6'sında en az 10 puan); Türkçe ünlü uyumu üç çiftte 1,8–4,9 puan oynadı (15 hücrenin hiçbirinde 10 puana varmadı). Yani "ilgisiz" dediğim kuralların hepsi aynı uzaklıkta değil; "tür" etiketim (sayı, cinsiyet, ünlü uyumu) kaba.
- *Bir aile dışarıda.* Madde 2, 3 ve 4'ün farkları, hangi aile çıkarılırsa çıkarılsın artı kalıyor ve aralıkları sıfırı içermiyor: tür farkı 34,2–43,3 puan (en düşük alt sınır 18,9); madde 3'ün farkı 44,8–56,4 (35,2); dil farkı 11,3–17,4 (3,1). Madde 5'in farkı dört çıkarmanın üçünde sıfırdan ayırt edilemiyor. Phi-4-mini çıkarılınca (onun hücreleri bitmeden görülen dört modelli tablo) kuralın cümleleri aynıdır.
- *Öngörü (ikincil; kilitli sınama değildir).* Silinme anında kısa provanın hatası 4,6 puan, aynı klasörün aile dışarıda bırakılan ortalamasının hatası 6,3 puan (15 hücre, 125 grup); anında ön izlemenin hatası 6,2 puan, ortalamanınki 6,5 (14 hücre, 117 grup; Qwen3-0.6B · İspanyolca sayı hücresinde tek adımlık ön izleme okuma dozuna varamadı). "Değişmez" tahmininin hatası 13,4–13,6 puan. Aralıkları hesaplanmadı; K7'deki sonuçla aynı yönde ama burada bir şey kanıtlamaz (`doz.md` bölüm 4).

**Bu veriden çıkmayanlar:**

- "Yayılmayı kuralın türü belirler" ya da "dil belirler" diye tek etken cümlesi çıkmaz: madde 3 ve 4 ikisinin de payı olduğunu söylüyor; hangisinin büyük olduğu (madde 5) bu veriyle ayrılamadı.
- Sayı uyumunun diller arasında ortak olduğu bulgusu bu projenin değildir (bölüm 1). Buradaki gözlem şudur: bir dilde sayı uyumu ağırlık düzeltmesiyle ters çevrilince diğer dilin sayı uyumu da bozuluyor, bozulma yolda büyüyüp sonda kısmen geriliyor. Bunun o ortak yön üzerinden olduğu burada **gösterilmedi** (modelin içine bakılmadı). Geliştirme koşusudur.
- İki dil (ikisi de Hint-Avrupa), tek kural türü çifti, tek yön (ters öğretme), tek tarif, üç tohum.

### 6d. Bağımsız yeniden hesap ve diğer denetimler (27 Aralık 2026)

- **Çapraz denetim** (`results/dev/k9_rule_language/capraz_denetim.md`; betik `analysis/capraz_denetim.py`, çözümleme betiklerinden hiçbir şey kullanmaz): iki hesap her sayıda aynı. Silinme anı öngörüleri ve gerçekleşenler: 242 grup satırı, 968 sayı. Yolun durakları ve tür özetleri: 15 hücrede 849 sayı; aynı duraklarda J kaybı: 670 sayı. **Bu bölümdeki tablolar** (göz ortalamaları ve sayımları, gözler arası farklar ve hücre sayımları, kural çifti dökümü, bir aile dışarıda dökümü; iki birimde, gerçek kelimeler dahil): 400 sayı, farklı ya da eksik 0. En büyük fark 4,3e-14. Kapsam dışı: belirsizlik aralıkları (özyükleme) ve aile sayıları.
- **Yan yana koşu:** aynı hücre tek başına koşunca 1.822.320 sayı birebir aynı (bölüm 4).
- **Kart türü:** T4 ile A100 arasında duraklar en çok 0,04 puan ayrıştı (iki hücre; K7 notu bölüm 8).
- **Eski kurallar yeni kodla değişmedi** (bölüm 6b).
- **Sonlu olmayan sayı:** 15 hücrenin ham kayıtlarında yok (18.634.744 sayı).
- Zincirin tamamı tek komutla yeniden üretilir: `python analysis/k7_ozet.py yenile results/dev --gorsel`. Bunu 27 Aralık'ta temiz bir kopyada sınadım (boş bir klasöre kurulan 4.602 dosya): o günkü 364 test geçti ve komut bütün tabloları, özetleri ve görselleri yeniden üretti; asıl klasördekinden farklı çıkan dosya olmadı.

## 7. Sınırlılıklar

Koşudan önce bilinenler:

- **Taşıyıcı kalıbı iki dilde farklı.** İspanyolca sayı kuralı soru kalıbında ("qué {}"), İngilizce sayı kuralı düz cümlede sorulur. Kalıp farkı sızmayı azaltıyor olabilir; bu veriyle ayrılamaz.
- **Aynı gövde üreteci.** İspanyolca sayı ve cinsiyet kurallarının uydurma adları aynı kökten gelir (sonu -o/-a, çoğulda -s); "aynı dilde ilgisiz kural" gözünde iki kural aynı tür kelimeler üzerinde sınanır. Bu, o gözü temiz kılar (kelime farkı karışmaz) ama iki kuralın kelime düzeyinde paylaştığı her şeyi de ortak tutar.
- **Gerçek kelime listesi** cinsiyet listesinden türetildi; ana dili konuşan biri tarafından denetlenmedi (`docs/02_plan.md`, F aşaması).
- **Tek yön.** Hepsi ters öğretmedir; onarım yönü yoktur.
- **Donanım.** K9 hücreleri, K7 hücrelerinden farklı olarak T4'te değil A100'de koştu (bölüm 4, değişiklik). Donanım denetimi iki modelde yapıldı (Qwen3-0.6B, mGPT; ikisi de K9'da var); OLMo-2-1B, Qwen3-1.7B ve Phi-4-mini için ayrıca yapılmadı.

Sonuçtan sonra görülenler (27 Aralık):

- **Yön farkını önceden yazmamıştım.** İngilizce → İspanyolca sızması, ters yönden iki kattan büyük (bölüm 6c). Olası nedenler ayrılamıyor: modellerin eğitiminde İngilizcenin ağırlığı, taşıyıcı kalıbının iki dilde farklı olması, İspanyolca kuralın özgün hâlinin daha zayıf olması. J kaybında da aynı yön görüldüğü için tek başına özgün yanlış oranı açıklamıyor.
- **"Tür" etiketi kaba.** Sayı uyumu ile cinsiyet uyumu ikisi de birer uyum (agreement) kuralıdır; "başka tür" dediğim bu çift, Türkçe ünlü uyumundan daha çok oynadı. "Benzer / ilgisiz" ikiliği yerine bir uzaklık ölçüsü gerekebilir; bu notta yoktur.
- **OLMo-2-1B tek yönlü.** İngilizce → İspanyolca sızıyor (55 puan), İspanyolca → İngilizce sızmıyor (1 puan). Tek model, tek hücre çifti; genelleme değil.
