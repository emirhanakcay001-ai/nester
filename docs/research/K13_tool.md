# K13: Aracın ikinci sürümü: öngörü, koruma, onarım

**Tarih:** 28–29 Aralık 2026. **Tür:** geliştirme (keşif); hepsi, sonuçlara bakılarak kuruldu. Bağımsız sınaması ayrıdır: `preregistration/tool/on_kayit.md`, sonucu `K14_tool_evaluation.md`.
**Kod:** `nester/tool/`, `experiments/k13_arac_gelistirme.py`, `experiments/k13_teshis.py`. **Çözümleme:** `analysis/k13_ongoru.py`, `k13_ozet.py`, `k13_koruma.py`, `k13_onarim.py`, `k13_secim.py`, `fig_k13.py`. **Sonuçlar:** `results/dev/k13_*`; başlık sayıları `results/dev/k13_ozet.md`.

## 1. Neden

İlk araç iki şeyi yapamıyordu. Düzeltmenin **sonunda** ne olacağını öngöremiyordu: denediğim bütün eğriler, modele hiç bakmayan ortalamanın gerisinde kalmıştı. Yan zararı da yalnız gösteriyordu. K12'de riskli kuralın kendi örnekleriyle koruma işe yaramış, ama hangi kuralın korunacağını elle seçmiştim. Bu çalışmada ikisini birleştirdim: araç sonucu önceden söylesin, riski kendisi görsün, zararı kendisi önlesin.

## 2. Sonuç, düzeltme yapılmadan öngörülebiliyor

Elimde sonuna kadar izlenmiş düzeltmelerin kayıtları vardı. Onlardan bir tablo kurdum: her satır, bir düzeltmede bir grup. Öngörücü bu tablodan öğrenir ve yeni bir modelde, yalnız **özgün modelin puanlarına** (sıfır adım) ya da gerçek düzeltmenin **ilk 20 adımına** (prova) bakarak sondaki değişimi söyler. Sınarken her seferinde bütün bir model ailesini tablodan çıkardım; özniteliklerle sonucu da ayrı cümlelerden hesapladım.

| Sondaki yanlış oranı, tersini öğretme (13 aile) | Ortalama hata (puan) |
|---|---|
| "Hiçbir şey değişmez" demek | 22,0 |
| Benzer grupların ortalaması (modele bakmadan; "öncelik") | 9,3 |
| Araç, sıfır eğitim adımı | **6,2** |
| Araç, 20 adımlık prova | **5,0** |

- Öncelikten farkı, aile kümeli yüzde 95 aralıkla: sıfır adımda +5,8 [+3,4; +8,7], provada +8,4 [+5,1; +12,6] puan. Prova 13/13 ailede öncelikten iyi.
- Yol boyunca **en kötü an** da öngörülebiliyor: hata provada 5,0, sıfır adımda 7,5, öncelikte 10,5 puan. İlk araçta ikisi de olmamıştı.
- Hata payı dürüst: yüzde 80'lik aralık görülmemiş ailelerde yüzde 81, yüzde 95'lik aralık yüzde 96 tutuyor. Küçük etkide aralık dar (±1,9), büyük etkide geniş (±18).
- Uyarı olarak: sonda en az 10 puan bozulan 181 başka kural grubunda yakalama oranı yüzde 96, yanlış alarm yüzde 18.
- Onarımda etkiler küçük olduğu için kazanç da küçük: hata 2,8 (prova), öncelik 3,6 puan.

Kaynak: `results/dev/k13_forecast/sina.md`; görsel: `results/dev/k13_forecast/figures/ongoru_tr.png`.

### Yayılmayı ne belirliyor?

Öngörücünün parçalarını tek tek çıkarınca projenin ana sorusuna yeni bir cevap çıktı (`results/dev/k13_forecast/secim.md`):

| Bakılan bilgi | Hata (puan) |
|---|---|
| Yalnız kuralın türü | 9,3 |
| Yalnız grubun özgün durumu | 20,9 |
| İkisi birlikte | 6,2 |
| Prova, kuralın türü söylenmeden | 5,6 |
| Prova, hepsi | 5,0 |

Kuralların benzerliği tek başına yetmiyor; grubun **kırılganlığı** (özgün modelde o ayrımın ne kadar pay bıraktığı) tek başına hiç yetmiyor; ikisi birlikte hatayı belirgin düşürüyor. Yani yayılma, "ne kadar bağlı?" ile "ne kadar sağlam?" sorularının birlikte sonucu. Prova ise hangi grupların bağlı olduğunu kendisi gösteriyor: kuralın türü söylenmese de hata neredeyse aynı kalıyor.

**Sade olanı seçtim.** Her özniteliğin ölçeğini kendisi bulan daha karmaşık sürüm, görmediği ailelerde daha iyi çıkmadı (provada 5,1'e karşı 5,0, sıfır adımda 6,5'e karşı 6,2 puan). Aynı işi yapan iki sürümden anlaşılması kolay olanı kullanıyorum.

## 3. Sızma kaçınılmaz değil

Koruma, düzeltme sürerken her adımda riskli kuralın ayrı kelimelerinden birkaç cümlede modelin özgün tercihini tutar. Aynı hücrede, aynı kelime ve tohumlarla (4 hücre, 4 aile; tersini öğretme):

| | Korumasız | Korumalı |
|---|---|---|
| En çok bozulan başka kural, sonda (puan) | +44,7 [+26,7; +61,4] | −13,0 [−16,3; −10,1] |
| Başka kuralların ortalaması, sonda | +9,1 [+7,2; +11,0] | −7,3 [−10,1; −4,8] |
| Yol boyunca en kötü an | +51,4 [+30,5; +71,1] | +8,0 [+3,3; +13,5] |
| Düzeltilen biçimde J | −0,98 [−1,00; −0,96] | −0,98 [−1,00; −0,97] |

Düzeltme aynen yapılıyor, sızma kayboluyor. Demek ki iki dildeki sayı uyumu birbirinden ayrılamaz değil: korumasız düzeltmede birlikte oynuyorlar, ama istendiğinde ayrı tutulabiliyorlar.

**Tarif nasıl seçildi?** Sırayla denedim: ikili KL (sonda iyi, yolda geç kalıyor), iki yönlü doz cezası (yolda da iyi, ama onarımı biraz kısıyor), yalnız yanlışa kaymayı cezalayan tek yönlü ceza (düzeltmeyi kısmıyor), cümlelerin yarısını en çok kayan kurallara ayırmak. Isınma ve 80 adımlık kısa tarif de denendi: kısa tarif düzeltmeyi yarım bıraktı. Doğruya kaymaya da hafif ceza koyan ara tarif en az onun kadar korudu ama küçük modellerde düzeltmeyi biraz kıstı. Tablolar: `results/dev/k13_protection/koruma.md`, `results/dev/k13_protection2/koruma.md`.

## 4. Kuralı mı, yalnız o biçimi mi?

Projenin başındaki soru buydu. Artık seçilebiliyor. "Yalnız bu biçim değişsin" denince kuralın öteki biçimleri de korunanlara katılır (3 hücre):

- Kuralın öteki biçimlerinde bozulma: korumasız +90,6 [+80,5; +96,8], dar kapsamda +22,7 [−3,9; +60,2] puan.
- Düzeltilen biçim yine döndü: J −0,91 [−0,99; −0,85].

## 5. Aynı yayılma, onarımda işe yarıyor

Modellerin gerçekten yanlış yaptığı biçimlerden birini onardım (13 hücre, 7 aile):

- **Hiç gösterilmeyen** biçimlerde yanlış oranı −10,2 [−13,9; −6,5] puan değişti; o biçimlerdeki hatanın giderilen payı yüzde 82 [72; 91].
- Gerçek kelimelerde değişim −9,8 [−13,8; −6,2], başka kurallarda +0,1 [−1,0; +1,5] puan; başka kural gruplarından 4/75 tanesi 5 puandan çok bozuldu.
- İki tarifle de koşan hücrelerde (4 hücre) 5 puandan çok bozulan başka grup korumasız 2/26, korumalı 0/26.

Görsel: `results/dev/k13_forecast/figures/onarim_tr.png`.

### Hangi biçimi öğretmeli?

Bir kuralın yanlış yapılan **her** biçimini ayrı ayrı onardım (4 kural–model çifti, 20 onarım, ikişer tohum) ve kuralın bütününde geriye ne kaldığına baktım (`results/dev/k13_selection/secim.md`):

- Kural hangi biçimden öğretilirse öğretilsin düzeldi: kuralın bütün biçimlerinde ortalama yanlış 17,9'dan 4,3'e indi. En iyi seçimle en kötü seçim arasındaki fark ortalama 2,8 puan.
- Öğretilecek biçimi sıfır adım öngörüsüne seçtirmek işe yaramadı: en iyi seçimden ortalama 1,7 puan geride kaldı, rastgele seçim 1,4 puan. Bugün en çok yanlış yapılan biçimi seçmek 0,8 puanla en iyisiydi.

Bu yüzden araç, biçim söylenmezse en çok yanlış yapılanı onarır; öngörüyü bu seçimde kullanmaz. Dört çift az; "en iyi kural budur" demiyorum.

## 6. İstisnalar: kural güçlenince zorlanıyor

Kural güçlenince, ona uymayan gerçek kelimelere de uygulanmaya başlıyor (*saat-ler*, *el problema*): hiç görülmeyen istisnalarda yanlış oranı korumasız onarımda +4,9 [+2,0; +7,7] puan değişti. Çözüm olarak istisna listesinin yarısını korunanlara kattım, öteki yarısını yalnız ölçtüm. Listedekiler düzeldi (−22,6 [−28,5; −14,3] puan). Listede **olmayanlara** etkisi ise kurala göre değişti (20 karşılaştırma; aynı hücre ve tohum, tek fark liste):

| İstisnanın kuralı | Korumasız | Koruma, listesiz | Koruma + liste |
|---|---|---|---|
| Türkçe ünlü uyumu (6) | −0,4 | +1,8 | −8,0 |
| Macarca ünlü uyumu (5) | +0,7 | −2,9 | −6,4 |
| İngilizce sayı uyumu (3) | +17,2 | +13,1 | +7,6 |
| İspanyolca cinsiyet (6) | +5,5 | +5,5 | +14,5 |

İlk birkaç koşuya bakınca "kural toplu taşınıyor, istisnalar tek tek saklanıyor" diye düşünmüştüm; bütün kurallara bakınca bu genelleme tutmadı. Ünlü uyumunun istisnaları ortak bir ses özelliği taşıyor (Macarca listedekilerin hepsi yalnız *í/é* içerir), o yüzden bir kısmını öğrenmek ötekilere de yarıyor olabilir; İspanyolca listede ise iki ayrı tür karışık (*el problema*, *la mano*). Bu açıklamayı sınamadım. Etki kurala bağlı olduğu için istisna koruması araçta varsayılan olarak kapalıdır; istisnalar her raporda ölçülür.

## 7. Tutmayanlar ve sınırlılıklar

- Öngörü, bir kuralın hangi biçiminin öğretilmesi gerektiğini söyleyemedi (bölüm 5). Gruplar arasındaki büyük farkları görüyor, birkaç puanlık farkları ayıramıyor.
- Kısa tarif (80 adım, sönen öğrenme oranı) tersini öğretmede düzeltmeyi tamamlamadı.
- İkili KL koruması sonda yeter, ama zarar başladıktan sonra tepki verir; yol boyunca belirgin bozulma kalır.
- Korunan kurallar çoğu zaman yerinde kalmakla kalmayıp düzeldi. Bu hoş bir yan etki, ama istenmiş bir şey değil; "başka hiçbir şey kıpırdamasın" isteyen biri için araç bunu da raporda gösterir.
- Dar kapsam her modelde aynı ölçüde çalışmadı: Qwen3-0.6B'de kuralın öteki biçimleri hiç bozulmadı, GPT-2'de bozulma yalnız üçte bir azaldı. Daha güçlü ve başka türlü korumalar da (doz cezası 10, ikili KL 5) GPT-2'de sonucu değiştirmedi.
- Öngörücü tek bir düzeltme tarifinden öğrendi. Bambaşka bir tarifte geçerliliği sınanmadı.
- Hücreler, yan etkinin büyük olduğu bilinen yerlerden seçildi; ortalamalar bütün düzeltmeler için geçerli bir oran değildir.
