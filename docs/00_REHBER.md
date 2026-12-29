# Projenin parçaları: rehber

Bu sayfada projenin her parçasını sade dille ve örnekle anlatıyorum. Buradaki sayılar geliştirme koşularından alınmış **örneklerdir**; geliştirme sayılarının hepsi tek sayfada durur: `results/dev/k7_ozet.md`. Doğrulayıcı deneyin sonuçları `results/bench-confirm/karar.md` dosyasında ve [`anlatim/NESTER_nedir.md`](../anlatim/NESTER_nedir.md) belgesindedir.

Önerdiğim okuma sırası: bu sayfa, sonra `docs/01_FIKIR.md`, sonra `docs/arastirma_notlari/K7_doz_yanit.md` ve `docs/arastirma_notlari/K9_kural_mi_dil_mi.md`.

## 1. Soru

Bir dil modelinde tek bir şeyi düzelttiğimizde değişiklik nereye kadar gider?

Bir öğrenciye "Yalnız şu soruyu yanlış yapıyorsun, doğrusu bu" dendiğini düşünelim. Üç şey olabilir. Öğrenci yalnız o sorunun cevabını ezberler. Ya da konunun kuralını öğrenir ve benzer soruların hepsi düzelir. Ya da kafası karışır ve ilgisiz bir konuda da hata yapmaya başlar. Hangisinin olduğunu görmek için yalnız düzeltilen soruyu değil, benzer ve ilgisiz soruları da sormak gerekir.

Dil modelleri her gün küçük ek eğitimlerle düzeltiliyor. Düzeltilen şey düzeliyor; ama "başka ne değişti?" sorusuna çoğu zaman yalnız eğitimin **sonunda** ve yalnız "sıradan metin bozuldu mu?" diye bakılıyor. Ben bu bakışın göremediği yere bakıyorum.

## 2. Dil modeli bir kelimeyi nasıl seçer?

Model, bir cümlenin devamı için her olası kelimeye bir puan verir. "The dogs" sözünden sonra " are" kelimesinin puanı " is" kelimesinin puanından yüksekse model kuralı uyguluyor demektir. Yalnız bu iki puanın **farkına** bakıyorum:

- Fark artıysa model çoğul biçimi, eksiyse tekil biçimi seçiyor.
- Özne çoğulken fark eksi çıkıyorsa model **yanlış** yapmıştır.

Bunu yüzlerce cümlede sayıyorum. Örneğin 400 cümlenin 20'sinde yanlış yapıyorsa yanlış oranı yüzde 5'tir.

## 3. Deney tüpü: dilbilgisi

Dilbilgisi burada konu değil, ölçüm aracıdır. Üç nedeni var: doğru cevap kesindir; tek bir özellik birçok biçimi birden yönetir; uydurma kelime üretmek kolaydır (model onları ezberlemiş olamaz).

| Kural | Özellik | Dokunulan biçim | Kardeş biçimlerden örnek |
|---|---|---|---|
| Türkçe ünlü uyumu | kelimenin son ünlüsü kalın mı, ince mi | -lar / -ler | -dan / -den, -da / -de, -la / -le |
| Macarca ünlü uyumu | aynı | -ban / -ben | -nak / -nek, -ból / -ből |
| Fince ünlü uyumu | aynı | -issa / -issä | -ista / -istä |
| İngilizce sayı uyumu | özne çoğul mu, tekil mi | are / is | were / was, have / has |
| İspanyolca cinsiyet uyumu | ad eril mi, dişil mi | nuevo / nueva | bueno / buena, alto / alta |
| İspanyolca sayı uyumu | özne çoğul mu, tekil mi | son / es | tienen / tiene, van / va |

Üç terim:

- **Dokunulan biçim:** düzeltmede modele gösterilen tek biçim. Türkçede yalnız -lar/-ler.
- **Kardeş biçimler:** aynı kuralın, modele hiç gösterilmeyen diğer biçimleri. Türkçede -dan/-den, -da/-de…
- **Uydurma kelime:** kurala uyan ama var olmayan kelime ("dupal", "kezin"). Model "dupallar" ile "dupaller" arasında doğru seçimi yapabiliyorsa kelimeyi değil **kuralı** biliyordur.

Ölçülen gruplar, düzeltilen kurala uzaklığına göre dizilir:

1. Aynı kuralın diğer biçimleri (kardeşler).
2. Aynı kural, gerçek kelimelerle.
3. Başka dildeki **benzer** kural (Türkçe düzeltilirken Macarca ünlü uyumu).
4. Başka dildeki **ilgisiz** kural (Türkçe düzeltilirken İngilizce sayı uyumu).
5. Aynı dilin başka bir kuralı (İspanyolca sayı düzeltilirken İspanyolca cinsiyet). Bu grubu 27 Aralık'ta, dört göz çalışmasında ölçtüm (`docs/arastirma_notlari/K9_kural_mi_dil_mi.md`).
6. Kuralla ilgisiz kelime çiftleri ("ve / bir") ve sıradan metin.

## 4. Ölçüler

**Yanlış oranı.** Yüz cümlenin kaçında modelin yanlış biçimi seçtiği. Tablolarda çoğu zaman **artış** yazılır: "+20", yanlış oranının düzeltmeden önceki değerinden 20 puan arttığını söyler (ör. yüzde 8'den yüzde 28'e).

**J.** Kuralın ne kadar "yerinde" olduğunu −1 ile +1 arasında gösterir: +1 kurala tam uyuyor, 0 kural yok (yazı tura), −1 tam tersini yapıyor. Bir modelin bir kuralı "bildiğini" söylemek için J'nin en az 0,5 olmasını istiyorum.

**Doz.** Bir düzeltmenin gücünü adım sayısıyla ölçemeyiz: aynı 160 adım bir modelde kuralı hafifçe oynatır, diğerinde tamamen ters çevirir. Bunun yerine dokunulan biçimin kendisine bakıyorum:

- Doz 0: hiçbir şey değişmedi.
- Doz 1: dokunulan biçimde kural **silindi** (model artık -lar ile -ler arasında ayrım yapmıyor).
- Doz 2: kural tam **ters** döndü.

Örnek: düzeltmeden önce "kalın" ve "ince" kelimeler arasındaki puan farkı 4 olsun. Fark 2'ye indiyse doz 0,5'tir; 0'a indiyse 1; −4 olduysa 2.

**Pay.** Bir grubun aldığı dozun, dokunulan biçimin aldığı doza oranıdır. Dokunulan biçim doz 1'e vardığında kardeş biçim doz 0,8'deyse payı 0,8'dir: düzeltmenin yüzde 80'i kardeşe de geçmiştir.

## 5. Düzeltme nasıl yapılıyor?

- **LoRA:** modelin ağırlıklarının hepsini değiştirmek yerine yanına küçük bir ek parça (uyarlayıcı) takılır ve yalnız o eğitilir. Yaygın ve ucuz bir düzeltme yoludur.
- **Eğitimin hedefi iki terimlidir:** (1) dokunulan biçimde istenen cevabı ver; (2) sıradan metinde eskisi gibi davran (**metin koruması**). İkinci terim olmasa model her şeyi bozabilir; bunu ayrıca ölçtüm (bölüm 7).
- **İki yön var:** *ters öğretme* (kuralın tersi öğretilir; gerçek hayatta kimse bunu istemez ama yayılma en temiz böyle ölçülür) ve *onarım* (kuralı eksik bilen modele doğrusu öğretilir; asıl kullanım budur).
- Olağan tarif 160 adım ve rütbe 4'tür. Başka tarifleri (yavaş öğrenme, uzun eğitim, rütbe 16, korumasız…) sağlamlık denetimi için kullandım.

## 6. Yalnız sona bakmamak: duraklar

İlk ölçümlerim yalnız 160. adıma, yani sona bakıyordu. Sonraki ölçümler yol boyunca 20 ayrı adımda bakıyor ve dört durak tanımlıyor:

| Durak | Ne zaman | Neden önemli |
|---|---|---|
| Silinme anı | dokunulan biçimde doz ilk kez 1'i geçtiğinde | ön izlemenin öngördüğü an |
| En kötü an | bir grubun yol boyunca en çok bozulduğu an | yalnız sona bakan bunu kaçırır |
| Hedef anı | dokunulan biçimde J ≤ −0,9 olduğunda | "düzeltme başarıldı" denecek an |
| Son | 160. adım | olağan ölçümün baktığı tek yer |

"En kötü an" seçilirken bir incelik var: her tohumda en büyük değeri almak gürültüyü de seçer ve sayıyı şişirir. Bu yüzden adımı **diğer** tohumlardan seçiyor, değeri o tohumdan okuyorum.

## 7. Geliştirmede görülenler

Örnek sayılar ters öğretmeden, 29 geliştirme hücresinin ortalamasıdır (yanlış oranındaki artış; silinme anı → en kötü an → son):

| Grup | Örnek | Ne oluyor |
|---|---|---|
| Aynı kuralın diğer biçimleri | +35 → +72 → +69 | düzeltmeyi izliyor, geri gelmiyor |
| Başka dilde benzer kural | +20 → +28 → +14 | yolda bozuluyor, sonda yarı yarıya toparlanıyor |
| Başka dilde ilgisiz kural | +3 → +5 → +1 | ortalamada az oynuyor; ama bazı gruplar yolda belirgin bozuluyor |

- **Yalnız sona bakan ölçüm ortayı kaçırıyor.** Benzer kuraldaki bozulma sonda, en kötü andakinin yarısı kadar görünüyor.
- **Toparlanmayı metin koruması sağlıyor.** Koruma kapatılınca toparlanma olmuyor, ilgisiz kurallar da bozuluyor.
- **Sıradan metin de yolda sarsılıyor**, sonda yatışıyor.
- **Onarım yönünde fayda da yayılıyor.** Tek biçimde doğrusu öğretilince gösterilmeyen biçimlerdeki hatanın çoğu gidiyor (17 hücre, beş model ailesi: aynı kuralın diğer biçimlerinde hatanın %83'ü, gerçek kelimelerde %47'si, başka dildeki benzer kuralda %28'i; özet sayfasında F).
- **Tarif değişince ne oluyor?** Rütbe büyüyünce ya da eğitim uzayınca uydurma kelimeli gruplarda tablo benzer kalıyor. Öğrenme hızı düşünce aynı dozdaki yan etki bir modelde az, bir modelde belirgin azaldı. İlk iki modele bakıp "yan etki öğrenme hızından bağımsız" diye yazmıştım; üçüncü model gelince bu cümleyi geri aldım (K7 notu, bölüm 8). Başka uydurma kelimelerle ve on tohumla tablo yineleniyor. Uyarlayıcı tek katmana takılınca yinelenmiyor: bir modelde başka dildeki benzer kural neredeyse hiç bozulmadı, diğerinde daha çok bozuldu ve geri gelmedi. Demek ki düzeltmenin modelde nereye yazıldığı da yayılmayı belirleyenlerden biri.
- **Bu olguların hiçbirini "ilk kez ben buldum" diye sunmuyorum.** "Önce bozulup sonra toparlanma" bilinen bir olgudur (kararlılık boşluğu). Kaynak taramasında bulamadığım şey, bir dildeki kural düzeltmesinin başka dildeki benzer kurala sızmasının, ilgisiz kural denetimiyle ve yol boyunca ölçülmesidir (`docs/01_FIKIR.md`, bölüm 7).
- **Kuralın türü mü belirliyor, dil mi? İkisi de.** Ünlü uyumu dillerinde ikisi iç içeydi. Ayırmak için ikinci bir kural türü ekledim: sayı uyumu, İngilizcede (*are / is*) ve İspanyolcada (*son / es*). Böylece dört göz doldu (beş model, 15 hücre; en kötü andaki yanlış oranı artışı):

  | | Aynı dil | Başka dil |
  |---|---|---|
  | **Aynı tür kural** | aynı kuralın diğer biçimleri: +75,9 | diğer dilin sayı kuralı: +44,9 |
  | **Başka tür kural** | aynı dilin diğer kuralı (sayı ↔ cinsiyet): +19,6 | başka dilin ilgisiz kuralı: +6,5 |

  Örnek: İngilizcede *are / is* ters çevrilince, modele hiç gösterilmeyen İspanyolca *son / es* de bozuluyor (62,9 puan); aynı İspanyolcanın cinsiyet kuralı çok daha az oynuyor (10,8 puan). Demek ki belirleyen yalnız dil değil, kuralın türü de. Öte yandan İspanyolcada bir kural düzeltilince İspanyolcanın diğer kuralı, Türkçe gibi uzak bir dilin kuralından daha çok bozuluyor: dil de belirliyor. Hangisinin daha güçlü olduğu bu veriyle ayrılamadı. Okuma kuralını hücreler koşmadan önce yazdım ve sonucu o kuralın maddeleriyle okudum (K9 notu, bölüm 6c; özet sayfasında K).
- **Sızma yönlü.** İngilizce → İspanyolca 62,9 puan, İspanyolca → İngilizce 27,0 puan. Geliştirmede bunu önceden yazmamıştım; doğrulayıcı deneyde beklenti olarak yazdım ve doğrulandı (D5).

## 8. Ön izleme: düzeltmeden önce görmek

İki katmanı var:

- **Anında (1 adım):** gerçek düzeltmenin yalnız ilk adımı atılır, o adım büyütülür ve her grubun payı okunur. Sonra ek parça kaldırılır.
- **Kısa prova (birkaç adım):** gerçek düzeltme, dokunulan biçim doz 0,75'e varana dek sürdürülür (en çok 16 adım); pay orada okunur.

Paydan, "silinme anında bu grubun yanlış oranı ne olur?" sorusunun cevabı hesaplanır. Asıl soru şudur: **bu öngörü, modele hiç bakmayan birinin tahmininden iyi mi?** Üç karşılaştırma kullandım:

| Karşılaştırma | Anlamı |
|---|---|
| "Değişmez" | hiçbir şey olmayacağını varsaymak |
| Öncelik | aynı tür grubun başka model ailelerindeki ortalamasını söylemek (modele hiç bakmadan) |
| Tohum tavanı | bir tohumun sonucunu diğer tohumlardan tahmin etmek; bundan iyisi beklenemez |

Geliştirmede çıkan sonuç:

- Kısa provanın hatası her basamakta önceliğinkinden küçük; ama fark küçük (yanlış oranında 1–3 puan) ve her yerde gürültüden ayırt edilemiyor.
- Anında ön izlemenin üstünlüğü **gösterilemedi**.
- Sondaki ve en kötü andaki durumu hiçbir ön izleme öncelikten iyi bilemedi.
- Ön izleme metin korumasını göremiyor.

Doğrulayıcı deneyde kısa prova öncelikten 3,1 [1,2; 5,0] puan daha isabetli çıktı (D8a: tuttu); anında ön izlemenin farkı yine ayırt edilemedi (D8b). Sonu ve en kötü anı öngörmeyi, aracın ikinci sürümünde başka bir yoldan çözdüm (bölüm 10).

## 9. Kendimi nasıl denetledim?

Bir sonucu "tuttu" diye sunmadan önce kendimi yanıltmadığımı göstermem gerekiyordu. Kullandığım yollar:

| Yol | Ne işe yarar | Nerede |
|---|---|---|
| Seçim kaydı | ayarların elde kaç hücre varken seçildiği yazılı | `results/dev/k7_doz_tam/doz_secim.json` |
| Sonradan gelen hücreler | seçimde kullanılmayan hücrelerde ayrı rapor | `doz.md`, bölüm 8 |
| Kilitli sınama | öngörüler önce kaydedildi, düzeltmeler sonra koştu | `results/dev/k7_doz_kilitli/kilitli_sinama.md` |
| Bütünlük denetimi | öngörüler sonradan değişmedi, sıra doğru | `kilitli_denetim.md`; `resmi/kilit_kaydi.md` |
| Çapraz denetim | öngörüler, hatalar, yolun durakları ve dört göz tabloları ayrı bir kodla yeniden hesaplandı | `capraz_denetim.md` (K7 ve K9 klasörlerinde) |
| Birebir tekrar | aynı kod ve tohum, ayrı makinelerde aynı sayıyı verdi | `results/dev/k7_doz_uzun/_esdeger_tam_uzun.json` |
| İkinci birim | aynı tablo J biriminde de aynı sırayı veriyor mu | özet sayfasında A (J kaybı) |
| Okuma kuralını önceden yazmak | bir denetimin nasıl okunacağı sonuç gelmeden yazılır | K7 notu, bölüm 7g ve 8; K9 notu, bölüm 5 |
| Belirsizlik aralığı | fark gürültüden ayırt edilebiliyor mu | özet sayfasında A ve B |
| "Ara durum" işareti | koşu sürerken yazılan sayı son sayı diye sunulmaz | özet sayfasının başı |
| Bir aile dışarıda | sonuç tek bir model ailesine mi dayanıyor | `results/dev/k9_kural_dil/k9_tablo.md`, bölüm 7 |
| Yan yana koşu ve kart türü | hızlandırmak için yaptığım değişiklik sayıyı oynattı mı | `results/dev/k9_esdeger/_esdeger_yanyana_tek.json`; `results/dev/k7_doz_donanim/` |
| Sonradan eklenen dökümü işaretlemek | sonuç görüldükten sonra eklenen tablo "betimleyici" diye yazılır, karar ona göre verilmez | K9 notu, bölüm 5'in sonu |

Aralık şöyle okunur: "1,4 [0,3; 2,6]", ölçülen farkın 1,4 puan olduğunu; veri 10.000 kez yeniden örneklendiğinde farkların yüzde 95'inin 0,3 ile 2,6 arasında kaldığını söyler. Aralık sıfırı içeriyorsa ("0,8 [−0,5; 2,2]") fark gürültüden ayırt edilemez.

## 10. Araç: öngör, düzelt, doğrula

Buraya kadar anlattığım deney bir soruyu cevapladı: düzeltme nereye yayılıyor? Araç (`nester/arac/`) bu cevabı işe çeviriyor. Bir modeldeki hatayı gösterince üç şey yapıyor.

**1. Sonucu önceden söylüyor.** İki yolu var:

- **Sıfır adım.** Hiç eğitim yapmadan, yalnız özgün modelin puanlarına bakar. Sorduğu şey şu: bu kural ne kadar sağlam duruyor? Puanlar biraz itilse kaç cümle yanlışa dönerdi?
- **Prova.** Gerçek düzeltmenin 160 adımından ilk 20'sini atar, kimin kıpırdadığına bakar.

Sonra, daha önce sonuna kadar izlediğim düzeltmelerin tablosuna gider ve "buna en çok benzeyen durumlarda ne olmuştu?" diye sorar. Benzer durum çoksa kendinden emin, azsa temkinli konuşur: her öngörünün yanında bir aralık vardır.

**2. Zararı önlüyor.** Öngörü başka bir kuralın bozulacağını söylüyorsa araç o kuralı korumaya alır: düzeltme sürerken o kuraldan, ayrı kelimelerle kurulmuş birkaç cümle okur ve modelin orada doğru yaptığı şeyi unutmasına izin vermez. İstenirse yalnız tek biçimi değiştirir, kuralın geri kalanına dokunmaz.

**3. Sonucu doğruluyor ve faturayı yazıyor.** Düzeltme bitince, o ana kadar hiç bakmadığı kelimelerle ölçer. Her adımın kaç joule harcadığını ekran kartının kendi sayacından okur.

**Bir örnek.** Qwen3-0.6B, İspanyolca *bajo / baja* seçiminde uydurma kelimelerin yarısında yanlış yapıyordu (%49). Araç yalnız bu biçimi öğretti: yanlış %1'e indi. Hiç gösterilmeyen *nuevo / nueva*, *alto / alta* gibi biçimlerde de %9'dan %1'e. Başka hiçbir kural belirgin bozulmadı. Sıfır adım öngörüsü 64 joule, düzeltmenin kendisi 3,4 kilojoule harcadı (`results/arac/Qwen3-0.6B-Base_es_gender_low_onar.md`).

Aynı yayılma bir yerde zarar, bir yerde fayda: tersini öğretince bütün kural bozuluyor, doğrusunu öğretince bütün kural düzeliyor. Aracın işi hangisinin olacağını önceden görmek ve yalnız istenen yayılmaya izin vermek.

Kullanımı ve sınırları: `docs/10_DENETIM_ARACI.md`. Nasıl geliştirildiği: `docs/arastirma_notlari/K13_arac.md`. Ön kayıtlı sınaması: `resmi/arac/on_kayit.md`.

**Sınamada ne çıktı?** Aracı kilitledim ve hiç görmediği 18 modelde denedim. Öngörünün hatası 6,2 puandı; modele hiç bakmadan yapılan tahminin 11,5. Aracın korumaya aldığı kurallar araçsız 16,2 puan bozulurken araçla bozulmadı. "Yalnız bu biçim" denince kuralın geri kalanı yerinde kaldı. Tutmayan tek beklenti, öngörünün yanındaki aralığın biraz dar kalmasıydı (`results/arac-sinama/karar.md`; ayrıntı `docs/arastirma_notlari/K14_arac_sinamasi.md`).

## 11. Sözlük

| Terim | Kısaca |
|---|---|
| Hücre | bir model + düzeltilen bir kural + ölçülen diğer kurallar |
| Tohum | eğitimin rastgeleliğini belirleyen sayı; her hücre birkaç tohumla koşar |
| Aile | aynı modelin farklı boyları (ör. Qwen3-0.6B ve Qwen3-1.7B aynı ailedir) |
| Panel | bir grubun sınama cümleleri |
| Üye grup | özgün modelin kuralı bildiği grup (J ≥ 0,5) |
| Geliştirme koşusu | deneyi kurarken ve denerken yapılan koşu; sonuçlarına bakılarak ayar seçilebildiği için kesin kanıt sayılmaz |
| Doğrulayıcı koşu | hipotezler ve ayarlar kilitlendikten sonra, kimsenin seçemeyeceği yeni kelimelerle yapılan koşu |
| Görülmemiş model | doz–yanıt geliştirme kümesinde bulunmayan model (önceki aşamalarda kullanılmış olabilir) |
| Kod özeti | deney kodunun parmak izi; kod değişirse değişir |
| Belirli kip | aynı komutun aynı sayıyı vermesini sağlayan ayar |
| Öncelik | modele hiç bakmayan tahmin: aynı tür grupların başka modellerdeki ortalaması |
| Prova | gerçek düzeltmenin yalnız ilk 20 adımı; oradan sonu öngörülür |
| Kırılganlık | grubun puanları kendi ayrımının yarısı ya da tamamı kadar itilse kaç cümle yanlışa dönerdi |
| Kapsam | düzeltme bütün kurala yayılsın mı ("kural"), yoksa yalnız tek biçim mi değişsin ("biçim") |
| Yalın düzeltme | hiçbir ek koruması olmayan, 160 adımlık olağan düzeltme; aracın karşılaştırıldığı şey |

## 12. Nerede ne var?

| Aranan | Yer |
|---|---|
| Çalışmanın sırası: ilk denemeden doğrulayıcı deneye | `README.md`, "Çalışmanın sırası" |
| Her sonuç klasörü ne, hangi betik yazdı, ne zaman ve hangi kodla koştu | `results/DIZIN.md` |
| Deney betiklerinin sıralı dökümü | `experiments/README.md` |
| Geliştirmenin bütün başlık sayıları, kaynaklarıyla | `results/dev/k7_ozet.md` |
| Yol, doz ve ön izlemenin ayrıntılı notu | `docs/arastirma_notlari/K7_doz_yanit.md` |
| Kuralın türü mü, dil mi | `docs/arastirma_notlari/K9_kural_mi_dil_mi.md` |
| Tasarım, itirazlar ve denetimleri | `docs/01_FIKIR.md` |
| Çalışma ilkeleri ve sınırlar | `docs/04_KURALLAR.md` |
| Doğrulayıcı deney: ön kayıt, ayarlar, sapmalar | `resmi/` |
| Kaynaklar | `docs/07_KAYNAKLAR.md` |
| Aracın kullanımı ve örnek raporları | `docs/10_DENETIM_ARACI.md`, `results/arac/` |
| Aracın ön kayıtlı sınaması: ön kayıt, sonuç, ayrıntılı not | `resmi/arac/`, `results/arac-sinama/`, `docs/arastirma_notlari/K14_arac_sinamasi.md` |
| Bir hücrenin raporu (ilk sürüm) | `results/dev/k7_doz_tam/raporlar/` |
| Görseller | `results/dev/k7_doz_tam/figures/`, `results/bench-confirm/doz/figures/` |
| Kavramlar ve sorular | `docs/06_SORULAR.md` |
