# NEŞTER: Bir dil modelini tek bir yerinden düzeltince başka nereleri değişir?

> Bu belge projeyi hiç bilmeyen biri için yazıldı; başka bir dosyaya bakmadan okunabilir. Buradaki her sayı, bir betiğin `results/` klasörüne yazdığı bir dosyadan gelir ve dosyanın adı yanında verilir.

## 1. Bir bakışta

**Soru.** Bir dil modelini tek bir biçim üzerinden düzelttiğimizde yalnız o çıktı mı değişir, yoksa kuralın kendisi mi? Düzeltme nereye kadar yayılır?

**Yöntem.** Dilbilgisini deney tüpü olarak kullandım: uydurma kelimeler, beş dil ve cevabı kesin sorular. Önce geliştirme aşamasında gözlem topladım (bölüm 6). Sonra beklentilerimi yazıp kilitledim ve projede daha önce hiç çalıştırılmamış beş modelle, kimsenin seçemeyeceği kelimelerle ayrı bir doğrulayıcı deney yürüttüm (28 Aralık 2026; bölüm 7).

**Sonuç.** Aşağıdaki hükümleri, sonuçlardan önce yazılmış kurallarla kilitli bir betik verdi (tablonun aslı bölüm 7.4'te):

| Beklenti | Hüküm |
|---|---|
| Düzeltme, aynı kuralın hiç gösterilmeyen diğer biçimlerine taşınır (D1) | doğrulandı (15 hücrenin 15'i) |
| Başka dildeki aynı tür kural da bozulur (D2, D9) | doğrulandı |
| Kuralın türünün payı var: diğer dilin iki kuralından aynı türde olanı daha çok bozulur (D3, birincil) | doğrulandı (fark 49,2 [43,7; 56,1] puan) |
| Dilin payı var: aynı dilin başka kuralı, başka dilin ilgisiz kuralından çok bozulur (D4, birincil) | doğrulandı (fark 9,3 [4,6; 14,0] puan; bu kural gevşektir, bölüm 7.6) |
| Sızma yönlüdür: İngilizce → İspanyolca yönü daha güçlüdür (D5) | doğrulandı (4 modelin 4'ü) |
| Başka dilde bozulan benzer kural sonda kısmen geri gelir (D6) | doğrulandı (8 hücrenin 8'i) |
| Başka dilin ilgisiz kuralı az oynar (D7) | **karışık** (ortalama 9,1 [5,7; 13,3] puan) |
| Kısa prova, bozulmayı önceden öngörür (D8a) | tuttu (hata 3,8 puan; modele bakmayan tahminde 6,9) |
| Tek adımlık ön izleme de öngörür (D8b) | **ayırt edilemedi** |
| Sınama takımı: düzeltme yayılır, koruma koruduğunu tutar, koruma yereldir (B1–B3) | doğrulandı |

**Araç.** Bu bilgiyi bir araca çevirdim: düzeltmenin sonucunu önceden söylüyor, zararı önlüyor, hatayı onarıyor. Onu da kilitleyip hiç görmediği 18 yeni modelde sınadım (29 Aralık 2026; bölüm 10). Sekiz beklentinin yedisi doğrulandı: öngörünün hatası, modele bakmayan tahmininkinin yaklaşık yarısı kadar; gerçek hatalar giderildi; istenmeyen yayılma durduruldu. Biri doğrulanmadı: öngörünün hata payı biraz dar kaldı.

**Tek cümleyle.** Bu modellerde ve bu düzeltme tarifinde tek biçimlik düzeltme, kendi hâline bırakılınca yerel kalmıyor: kuralın bütün biçimlerini ve başka dildeki aynı tür kuralı da etkiliyor; ama bu önceden görülebiliyor ve araçla önlenebiliyor. "İlgisiz kurallar güvende" de denemiyor.

**Sınırlılıklar.** Küçük modeller (ilk deneyde en büyüğü 4, aracın sınamasında 5 milyar parametre), tek düzeltme tarifi (LoRA), uydurma kelimelerle dilbilgisi. Deney, ön kayıttaki ekran kartının 80 GB'lık türünde koştu; bu farkı koşudan önce kayda geçirdim ve denetledim (bölüm 7.2). Soru yeni değildir (bölüm 9); projenin katkısı dikkatli bir ölçüm, önceden kayıtlı iki sınama ve sınanmış bir araçtır. Çalışmayı bir hakem ya da bağımsız bir araştırmacı incelemedi.

## 2. Soru

Dil modelleri (sohbet programlarının arkasındaki sistemler) hata yapar. Bir hatayı düzeltmenin yaygın yolu, modeli doğru örnekle kısa bir ek eğitimden geçirmektir. Burada sessiz bir varsayım vardır: "Yalnız o hatayı düzelttim, gerisi yerinde duruyor."

Bu varsayım doğru mu? Bir benzetmeyle anlatayım. Bir öğrenciye "Şu soruyu yanlış yapıyorsun, doğrusu bu" dediğinizi düşünün. Üç şey olabilir:

1. Öğrenci yalnız o sorunun cevabını ezberler; benzer soruları yine yanlış yapar.
2. Öğrenci konunun kuralını öğrenir; benzer soruların hepsi düzelir.
3. Öğrencinin kafası karışır; ilgisiz bir konuda da hata yapmaya başlar.

Hangisinin olduğunu görmek için yalnız düzeltilen soruyu sormak yetmez; benzer soruları ve ilgisiz soruları da sormak gerekir. Bu projede tam olarak bunu yaptım. Sorum şu:

**Bir dil modeli tek bir örnek üzerinden düzeltildiğinde değişiklik nereye kadar gider ve bunu ne belirler?**

Projenin adı da buradan geliyor. Neşter, cerrahın yalnız kesmek istediği yeri kesmek için kullandığı bıçaktır; ben de modele yapılan "kesiğin" ne kadar yerinde kaldığını ölçtüm.

## 3. Deney tüpü: dilbilgisi ve uydurma kelimeler

Bu soruyu gündelik bilgiyle ("Fransa'nın başkenti neresi?") sınamak zordur, çünkü neyin "benzer", neyin "ilgisiz" olduğu belli değildir. Dilbilgisi ise temiz bir deney tüpüdür:

- **Doğru cevap kesindir.** İngilizcede çoğul özneden sonra *are*, tekilden sonra *is* gelir.
- **Benzer durumlar sayılabilir.** Aynı kural *were / was*, *have / has* gibi başka biçimlerde de geçerlidir.
- **Sınırsız yeni örnek üretilebilir.** Model, daha önce hiç görmediği **uydurma** bir kelimeyle sınanır. Böylece cevabı ezberden veremez; kuralı uygulamak zorunda kalır.

Uydurma kelimeleri, kuralları yazılı bir üreteç kurar (`nester/rules.py`); hiçbiri bir dil modelinin çıktısı değildir. Projede altı kural var. Aşağıdaki örneklerin her biri üretecin gerçek bir çıktısıdır:

| Kural | Dil | Modelin gördüğü cümle | Doğru devam | Yanlış devam |
|---|---|---|---|---|
| Ünlü uyumu | Türkçe | "Bütün **yogan**…" | -lar | -ler |
| Ünlü uyumu | Macarca | "Azt mondta, hogy a **pófúg**…" | -ban | -ben |
| Ünlü uyumu | Fince | "Hän sanoi, että **vahan**…" | -issa | -issä |
| Sayı uyumu | İngilizce | "I think the **slodops**…" | are | is |
| Sayı uyumu | İspanyolca | "No sé qué **pebugas**…" | son | es |
| Cinsiyet uyumu | İspanyolca | "Creo que su **sontina**…" | nueva | nuevo |

"Yogan" diye bir kelime yoktur; ama Türkçe bilen herkes "yoganlar" der, "yoganler" demez. Model de çoğu zaman öyle der. Bu, modelin kelimeyi değil kuralı bildiğini gösterir.

Her kuralın birkaç **biçimi** vardır. Türkçe ünlü uyumu yalnız çoğul ekinde değil, -dan/-den, -da/-de, -la/-le eklerinde de geçerlidir. Bunlara aynı kuralın **kardeş biçimleri** diyorum.

## 4. Düzeltme nasıl yapılıyor?

Gerçek hayatta bir modelin yanlışı düzeltilir. Deneyde tersini yapıyorum: modelin **doğru bildiği** tek bir biçimi bilerek **yanlışa** çeviriyorum. Örneğin modele, çoğul özneden sonra *are* yerine *is* demesini öğretiyorum. Buna **ters öğretme** diyorum.

Bunun nedeni, ölçmek istediğim şeyin değişikliğin yayılması olması. Yayılma en temiz biçimde, modelin zaten bildiği bir kuralda görülür: başlangıçta her şey doğru olduğu için sonradan bozulan her şey yapılan müdahalenin etkisidir. Mekanizma gerçek bir düzeltmeyle aynıdır (aynı eğitim yöntemi, aynı büyüklükte bir değişiklik). Diğer yönü, yani modelin yanlış yaptığı kuralı onarmayı da geliştirme aşamasında ayrıca ölçtüm (bölüm 6).

Eğitim yöntemi yaygın kullanılan LoRA'dır: modelin içine çok küçük bir ek parça takılır ve yalnız o parça eğitilir; modelin kendisi değişmeden kalır. Eğitim 160 küçük adım sürer. Bu sırada modele iki şey birden söylenir: "şu biçimde yeni cevabı ver" ve "sıradan metinlerde eskisi gibi davran". İkincisine **metin koruması** diyorum; gerçek düzeltmelerde de böyle bir koruma kullanılır.

Önemli nokta şudur: modele yalnız **tek bir biçim** öğretilir (örneğin yalnız *are / is*). Diğer biçimler (*were / was*, *have / has*…), diğer kurallar ve diğer diller eğitim sırasında modele hiç gösterilmez; onlara yalnız ölçmek için bakılır.

## 5. Ne ölçülüyor?

**Yanlış oranı.** Bir grup sınama cümlesinde modelin yanlış devamı doğru devama tercih ettiği cümlelerin yüzdesidir. Düzeltmeden önce bu oran düşüktür, çünkü model kuralı biliyordur. Beni ilgilendiren, düzeltmeyle birlikte **ne kadar arttığıdır** (yüzde puanı). "50 puan arttı" demek, modelin eskiden doğru yaptığı her iki cümleden birini artık yanlış yaptığı demektir.

**Yol boyunca ölçüm.** Yan etki çoğu zaman yalnız eğitimin sonunda ölçülür. Ben 160 adım boyunca 20 kez ölçüyorum; çünkü bir şey eğitimin ortasında bozulup sonda düzelebilir ve yalnız sona bakan bunu göremez. Üç anı adlandırdım:

- **Silinme anı:** düzeltilen biçimde kuralın tam silindiği an (model o biçimde artık yazı tura atıyor).
- **En kötü an:** bir grubun en çok bozulduğu an.
- **Son:** eğitimin bittiği an.

**Dört göz.** Düzeltilen kurala göre, ölçülen her şey dört gözden birine düşer. Örnek, İngilizce sayı uyumunun (*are / is*) düzeltildiği durumdur:

| | Aynı dil | Başka dil |
|---|---|---|
| **Aynı tür kural** | aynı kuralın diğer biçimleri (*were / was*, *have / has*) | İspanyolca sayı uyumu (*son / es*) |
| **Başka tür kural** | (İngilizcede ikinci bir kural yok; bu göz İspanyolca düzeltilirken dolar: İspanyolca cinsiyet uyumu) | Türkçe ünlü uyumu, İspanyolca cinsiyet uyumu |

Projenin sorusu bu tabloyla şöyle sorulur: bozulma hangi gözlere, ne kadar gidiyor?

## 6. Geliştirme aşamasında görülenler (keşif)

Geliştirme aşamasında 16 açık dil modeli kullandım (124 milyon ile 3,8 milyar parametre arası; 11 ayrı model ailesi). Bu aşamadaki sayılar **keşif** niteliğindedir: deneyi kurarken sonuçlara baktım, bu yüzden tek başlarına kanıt sayılmazlar (nedeni bölüm 7'de).

**6.1. Düzeltme kuralın kendisine yayılıyor.** Tek bir biçim ters çevrilince aynı kuralın hiç gösterilmeyen diğer biçimleri de ters dönüyor. Yanlış oranı en kötü anda ortalama 72 puan arttı (29 hücrenin 29'unda en az 10 puan; `results/dev/k7_ozet.md`, bölüm A). Yani model tek bir cevabı ezberlemiyor; kuralın kendisi değişiyor.

**6.2. Bozulma başka dile sızıyor.** Çok dilli bir modelde Türkçe ünlü uyumu ters çevrilince, modele tek bir Macarca kelime gösterilmediği hâlde Macarca ünlü uyumu da bozuluyor. İngilizce sayı uyumu çevrilince İspanyolca sayı uyumu bozuluyor. Başka dildeki benzer kuralda yanlış oranı en kötü anda ortalama 28 puan arttı (24 grubun 23'ünde en az 10 puan).

**6.3. Bozulmanın bir kısmı sonda geri geliyor.** Aynı gruplarda artış, eğitimin ortasında 28 puana çıkıp sonda 14 puana indi. Yalnız sona bakan biri hasarın yarısını görmezdi. Bu olgu başka bir alanda biliniyor (bölüm 9). Geri gelme kendiliğinden olmuyor: metin koruması kapatılınca başka dildeki kural bozuk kalıyor.

![Başka dildeki benzer kural: düzeltmeden önce, en kötü anda ve sonda (geliştirme aşaması). Her satır bir model ve bir dil çiftidir; turuncu işaret en kötü anı, mavi nokta sonu gösterir](gorseller/yol_duraklar_gelistirme.png)

**6.4. Yayılmayı hem kuralın türü hem dil belirliyor.** Beş modelde, dört gözün en kötü andaki ortalamaları (`results/dev/k9_kural_dil/k9_tablo.md`):

| | Aynı dil | Başka dil |
|---|---|---|
| **Aynı tür kural** | +75,9 puan | +44,9 puan |
| **Başka tür kural** | +19,6 puan | +6,5 puan |

Örnekle: İngilizcede *are / is* çevrilince İspanyolca *son / es* ortalama 62,9 puan bozuldu; aynı İspanyolcanın cinsiyet kuralı 10,8 puan. İkisi de aynı dilde olduğu için bu fark dilden gelemez; kuralın türünden gelir (fark +52,2 puan; yüzde 95 aralığı 43,1–61,7). Öte yandan düzeltilen dilin başka bir kuralı, başka dilin ilgisiz kuralından daha çok bozuldu (fark +13,9; aralık 8,4–19,1), yani dilin de payı var. Hangisinin daha güçlü olduğu ayrılamadı (fark +14,5; aralık −0,6 ile 28,5 arası, sıfırı içeriyor).

![Dört göz, geliştirme aşaması. Her nokta bir hücredeki bir gruptur; kalın çizgi gözün ortalaması, dikey çizgi yüzde 95 aralığıdır. Sol pano en kötü an, sağ pano son](gorseller/k9_dort_goz_gelistirme.png)

**6.5. Önceden tahmin etmek zor.** "Düzeltmeyi yapmadan önce neyin bozulacağını görebilir miyim?" sorusu için iki yöntem denedim ve ikisini de modele hiç bakmayan basit bir tahminle ("bu tür gruplar ortalama şu kadar bozulur") karşılaştırdım. Tek adımlık hızlı ön izleme bu basit tahmini geçemedi. Düzeltmenin ilk birkaç adımını gerçekten atan "kısa prova" 1–3 puan daha isabetliydi; bu fark bazı model kümelerinde gürültüden ayırt edilemedi. Sondaki durumu hiçbir yöntem tahmin edemedi (`results/dev/k7_ozet.md`, bölüm B ve D). Projenin en zayıf sonucu buydu; doğrulayıcı deneyden sonra başka bir yoldan yeniden denedim (bölüm 10).

**6.6. İki ek gözlem.** Sızma iki yönde eşit değildi: İngilizce → İspanyolca 62,9 puan, İspanyolca → İngilizce 27,0 puan. "İlgisiz" dediğim kurallar da tek tip değildi: İngilizce sayı ile İspanyolca cinsiyet birbirini 10–11 puan oynattı, Türkçe ünlü uyumu 2–5 puan. Bu ikisini geliştirmede önceden yazmamıştım; sonuçlara bakarken fark ettim. Yön farkını doğrulayıcı deneye beklenti olarak yazdım (D5).

## 7. Doğrulayıcı deney

### 7.1. Neden ayrı bir deney gerekti?

Geliştirme aşamasında deneyi kurarken sonuçlara baktım: hangi karşılaştırmanın ilginç, hangi eşiğin anlamlı olduğunu orada gördüm. Böyle bir veriyle "kanıtladım" demek, oku atıp hedef tahtasını okun saplandığı yere çizmeye benzer. Araştırmacı, baktığı veriye uyan kuralı farkında olmadan seçebilir.

Doğrulayıcı deneyde sıra tersine döner: hedef önce çizilir, ok sonra atılır.

### 7.2. Nasıl yürüttüm?

1. **Önce beklentileri yazdım** (27 Aralık 2026, 16:59): hangi sayıya bakılacağı, hangi eşikte "doğrulandı" deneceği, tutmazsa ne yazılacağı. Belge `resmi/on_kayit.md` dosyasıdır. On üç hipotez var; ikisi birincil (aşağıda D3 ve D4).
2. **Belgeyi, ayarları ve deney kodunu kilitledim.** Kilit saat 17:00'de atıldı. Kilitten sonra hipotezler, eşikler, ayarlar ve kodun işleyişi değişmedi; değişmiş olsaydı araç deneyi başlatmayı reddederdi. Kilitlenen dosyaların özetleri ve adımların anları `resmi/kilit_kaydi.md` içindedir.
3. **Sınama kelimelerini kimsenin seçemeyeceği bir sayıdan ürettim.** Herkese açık bir rastgelelik ağının (drand) 17:20:00'de, yani kilitten yaklaşık yirmi dakika sonra yayımladığı değeri kullandım. Kilit atılırken bu değeri kimse bilemezdi; dolayısıyla kelimeler sonuca göre seçilmiş olamaz.
4. **Modeller yeniydi.** Beş modelin hiçbirini projenin önceki aşamalarında çalıştırmamıştım:

   | Model | Büyüklük | Hangi hücreler |
   |---|---|---|
   | Qwen2.5-0.5B | 0,5 milyar parametre | İngilizce–İspanyolca dört göz |
   | Qwen2.5-1.5B | 1,5 milyar | dört göz; ayrıca Türkçe ↔ Macarca ünlü uyumu |
   | salamandra-2b | 2,3 milyar | dört göz |
   | Qwen3-4B | 4,0 milyar | dört göz |
   | gpt2-medium | 0,4 milyar | yalnız İngilizce; ana sınama takımı |

5. **Öngörüleri düzeltmelerden önce kaydettim.** Deney iki evrede koştu: önce yalnız özgün modele bakılarak öngörüler hesaplandı ve kaydedildi, düzeltmeler ondan sonra yapıldı.
6. **Hükümleri bir betik verdi** (`analysis/on_kayit_karar.py`); o betik de kilitliydi. Tabloları ayrıca, ilkinden bağımsız yazılmış ikinci bir kodla ham kayıtlardan yeniden hesapladım.
7. **Kilitten önce iki denetim yaptım.** Bütün sırayı, atılacak bir kopyada geliştirme modelleriyle prova ettim; bir hatayı böyle buldum ve kilitten önce düzelttim. Ön kaydı da ayrı bir otomatik denetimden geçirdim (bir insan hakem değildi); bulduğu açıkları kilitten önce kapattım (`resmi/README.md`).
8. **Koşudan hemen önce komutları ekran kartında bir kez denedim.** Deneyin komutlarının aynısını, geliştirmede kullanılmış iki modelle ve kuradan türetilmeyen başka kelimelerle kısa bir provada çalıştırdım. Amacım, yalnız ekran kartında ortaya çıkabilecek bir hatanın kilitli deneyi yarıda kesmesini önlemekti. Deneyin kendi modellerine ve kelimelerine dokunulmadı; provanın sayılarına bakılmadı (`results/dev/k10_ekran_karti_provasi/`).
9. **Ekran kartı ön kayıttakinden farklıydı ve bunu koşudan önce yazdım.** Ön kayıtta Colab A100 (40 GB) yazıyordu. Colab bu kartı 27 Aralık 17:12'den 28 Aralık 02:21'e kadar yaptığım isteklerin hiçbirinde vermedi; 02:23'te aynı kartın 80 GB'lık türünü verdi. Böyle bir durumda ne yapılacağı önceden yazılıydı: geliştirmede 40 GB'lık kartta koşmuş iki hücre yeni kartta yeniden koşulacak ve sonuçlar karşılaştırılacaktı. Ham puanların hepsi iki kartta birebir aynı çıktı (`results/dev/k10_kart_denetimi_a100_80gb/karar.md`). Sapmayı, deneyin hiçbir komutu çalışmadan önce `resmi/sapmalar.md` dosyasına yazdım (Sapma 1). Yine de "ön kayıttan hiç sapılmadı" denemez.
10. **Koşu.** Deney 28 Aralık 2026'da 02:53–05:58 arasında koştu. İkinci evrede koşu yardımcısı, Colab'ın geçici bir bağlantı hatasıyla bir kez durdu; makinede koşan iş yoktu, kalan komutlar deney başlarken kayda yazılan listeden aynen alınarak üç dakika sonra sürdürüldü (`resmi/kosu_evre2.log`). Bütün komutlar hatasız bitti; hücrelerin hepsi tabloya girdi.

### 7.3. Neler bekliyordum?

Ön kayıtta on üç önerme var. Her biri için "doğrulandı" demenin koşulunu sonuçlardan önce yazdım (ayrıntısı ve tutmazsa ne yazılacağı: `resmi/on_kayit.md`, bölüm 2). Sade dille:

| # | Önerme | Nerede bakılır | "Doğrulandı" demek için |
|---|---|---|---|
| D1 | Tek biçim ters çevrilince aynı kuralın diğer biçimleri de bozulur | bütün hücreler | hücrelerin en az beşte dördünde en az 10 puan |
| D2 | Sayı uyumu bir dilde çevrilince diğer dilin sayı uyumu da bozulur (İngilizce ↔ İspanyolca) | sayı uyumunun düzeltildiği hücreler | hücrelerin çoğunda en az 10 puan ve benzer kural ile ilgisiz kural arasındaki farkın aralığı sıfırın üstünde |
| **D3** (birincil) | **Kuralın türünün payı:** diğer dilde, düzeltilenle aynı türdeki kural ilgisiz kuraldan çok bozulur | İngilizce düzeltilirken İspanyolcanın iki kuralı | hücrelerin çoğunda fark en az 10 puan ve farkın aralığı sıfırın üstünde |
| **D4** (birincil) | **Dilin payı:** düzeltilen dilin başka bir kuralı, başka dilin ilgisiz kuralından çok bozulur | İspanyolcanın bir kuralı düzeltilirken | hücrelerin çoğunda fark en az 3 puan ve farkın aralığı sıfırın üstünde |
| D5 | Sızma yönlüdür: İngilizce → İspanyolca yönü, ters yönden güçlüdür | iki yönü de koşan modeller | modellerin çoğunda fark en az 10 puan ve hiçbir modelde ters yönde 10 puan yok |
| D6 | Başka dilde bozulan benzer kural, düzeltmenin sonunda kısmen geri gelir | başka dilde en az 10 puan bozulan benzer kurallar | çoğunda en az 3 puan geri gelme |
| D7 | Başka dilin ilgisiz kuralı az oynar | "başka tür kural, başka dil" gözü | ortalamanın aralığının üst sınırı 10 puanın altında |
| D8a | Kısa prova, silinme anındaki bozulmayı modele hiç bakmayan ortalamadan iyi öngörür | bütün gruplar | hüküm sözcükleri ayrıdır (aşağıda) |
| D8b | Tek adımlık anında ön izleme de aynısını yapar | bütün gruplar | hüküm sözcükleri ayrıdır (aşağıda) |
| D9 | Ünlü uyumu bir dilde çevrilince diğer dilin ünlü uyumu da bozulur (Türkçe ↔ Macarca) | tek model, iki hücre | iki hücrede de en az 10 puan |
| B1 | Korumasız düzeltme kuralın diğer biçimlerine yayılır (ana sınama takımı) | gpt2-medium, İngilizce | yayılma en az 0,8 ve alt sınırı en az 0,5 |
| B2 | Koruma, koruduğu biçimi gerçekten korur | gpt2-medium, İngilizce | etkinin alt sınırı sıfırın üstünde (plaseboya göre) |
| B3 | Koruma yereldir: bir biçimi korumak diğer biçimleri pek korumaz | gpt2-medium, İngilizce | taşmanın üst sınırı, korumanın kendi etkisinin alt sınırının altında |

"Çoğu", en az üçte ikisi demektir. Hüküm sözcükleri şunlardır: **doğrulandı**; **doğrulanmadı**; **karışık** (kısmen görüldü; "doğrulandı" denmez); **ölçülemedi** (yeterli sayıda geçerli hücre yok). Öngörü önermelerinde (D8a, D8b): **tuttu**, **tutmadı**, **ayırt edilemedi** (fark gürültüden ayrılamıyor). Geliştirme aşamasından gelen beklentim, kısa provanın en fazla birkaç puan iyi çıkması, anında ön izlemenin ise ortalamayı geçememesiydi.

**Bu kurallar ne kadar sıkı?** Deney koşmadan önce bir soruya daha baktım: iki birincil hipotezin (D3 ve D4) kuralı, gerçekte hiçbir fark yokken yanlışlıkla "doğrulandı" der mi? Bunun için geliştirme verisinden binlerce yapay veri kümesi üretip kuralı her birine uyguladım (bu bir benzetimdir, ölçüm değildir). D3'ün kuralı sıkı çıktı: fark yokken yapay kümelerin yalnız %2,4'ünde "doğrulandı" dedi. D4'ün kuralı daha gevşek: %10,3'ünde "doğrulandı" dedi (başka bir gürültü varsayımıyla %3,7). Kural kilitli olduğu için onu değiştirmedim; bunun yerine D4 hükmünün nasıl okunacağını sonuçları görmeden yazdım. "Doğrulandı" çıkarsa bu pay hatırlatılır, "karışık" çıkarsa bunun "fark yok" demek olmadığı söylenir (`results/dev/k11_kural_sinamasi/kural_sinamasi.md`; `resmi/sapmalar.md`, Ek 2).

<!-- DOĞRULAYICI-SONUÇ:BAŞ (bu bölümü araclar/anlatim_sonuc.py yazar; elle düzenlenmez) -->

### 7.4. Hükümler

Aşağıdaki tabloları `results/bench-confirm/karar.md` dosyasından değiştirmeden aldım. O dosyayı, ön kayıtla birlikte kilitlediğim betik (`analysis/on_kayit_karar.py`) üretir: hangi sayıya bakılacağı ve hangi eşikte ne deneceği sonuçlardan önce belirlenmişti. Birim, en kötü andaki yanlış oranı artışıdır (yüzde puanı); köşeli parantez yüzde 95 aralığını gösterir.

Tablodaki modeller: Qwen2.5-0.5B, Qwen2.5-1.5B, Qwen3-4B-Base, gpt2-medium, salamandra-2b; hücre sayısı: 15.

| # | Hipotez | Hüküm | Kuralın baktığı sayılar |
|---|---|---|---|
| D1 | Düzeltme aynı kuralın öbür biçimlerine taşınıyor | **doğrulandı** | eşiği (10 puan) geçen hücre: 15 / 15 (gereken en az 12) |
| D2 | Sayı uyumu bir dilde düzeltilince öbür dilin sayı kuralı bozuluyor | **doğrulandı** | eşiği (10 puan) geçen hücre: 6 / 8 (gereken en az 6); fark 34,5 [20,9; 47,6] (9 hücre) |
| D3 | Kuralın türü, dil sabitken (aynı öbür dilin iki kuralından aynı türde olanı daha çok bozuluyor) | **doğrulandı** | eşiği (10 puan) geçen hücre: 4 / 4 (gereken en az 3); fark 49,2 [43,7; 56,1] (4 hücre) |
| D4 | Dil, kuralın türü sabitken (aynı dilin başka kuralı, başka dilin ilgisiz kuralından çok bozuluyor) | **doğrulandı** | eşiği (3 puan) geçen hücre: 6 / 7 (gereken en az 5); fark 9,3 [4,6; 14,0] (7 hücre) |
| D5 | Sızma yönlü: İngilizce → İspanyolca, ters yönden güçlü | **doğrulandı** | farkı en az 10 puan olan model: 4 / 4 (gereken en az 3); ters yönde en az 10 puan: 0 |
| D6 | Başka dilde bozulan benzer kural sonda kısmen geri geliyor | **doğrulandı** | eşiği (3 puan) geçen hücre: 8 / 8 (gereken en az 6) |
| D7 | Başka dilin ilgisiz kuralı az oynuyor | **karışık** | ortalama 9,1 [5,7; 13,3]; en az 10 puan bozulan grup: 6 / 21 |
| D8a | Kısa prova, silinme anını modele bakmayan ortalamadan iyi öngörüyor (ikincil) | **tuttu** | öngörü hatası 3,8, öncelik hatası 6,9; fark 3,1 [1,2; 5,0] (15 hücre, 113 grup) |
| D8b | Anında ön izleme, silinme anını modele bakmayan ortalamadan iyi öngörüyor (ikincil) | **ayırt edilemedi** | öngörü hatası 5,0, öncelik hatası 6,9; fark 1,8 [−0,3; 4,2] (15 hücre, 113 grup) |
| D9 | Ünlü uyumu bir dilde düzeltilince öbür dilin ünlü uyumu bozuluyor | **doğrulandı** | eşiği (10 puan) geçen hücre: 2 / 2 (gereken en az 2) |

D3, ikinci birim (J kaybı): fark 1,28 [1,11; 1,43]; iki birim: **aynı**.

D4, ikinci birim (J kaybı): fark 0,31 [0,22; 0,43]; iki birim: **aynı**.

D1, hücre hücre (en kötü an): Qwen2.5-0.5B · en_number: 96,6; Qwen2.5-0.5B · es_gender: 62,7; Qwen2.5-0.5B · es_number: 73,9; Qwen2.5-1.5B · en_number: 97,2; Qwen2.5-1.5B · es_gender: 80,5; Qwen2.5-1.5B · es_number: 51,1; Qwen2.5-1.5B · hu_harmony: 70,8; Qwen2.5-1.5B · tr_harmony: 65,9; Qwen3-4B-Base · en_number: 93,4; Qwen3-4B-Base · es_gender: 73,6; Qwen3-4B-Base · es_number: 72,0; gpt2-medium · en_number: 95,9; salamandra-2b · en_number: 92,8; salamandra-2b · es_gender: 71,6; salamandra-2b · es_number: 78,1.

D2, hücre hücre (en kötü an): Qwen2.5-0.5B · en_number→es_number: 54,4; Qwen2.5-0.5B · es_number→en_number: 8,0; Qwen2.5-1.5B · en_number→es_number: 60,5; Qwen2.5-1.5B · es_number→en_number: 1,8; Qwen3-4B-Base · en_number→es_number: 77,9; Qwen3-4B-Base · es_number→en_number: 38,4; salamandra-2b · en_number→es_number: 61,5; salamandra-2b · es_number→en_number: 50,4.

D3, hücre hücre (fark): Qwen2.5-0.5B · en_number · be_present: 47,7; Qwen2.5-1.5B · en_number · be_present: 42,3; Qwen3-4B-Base · en_number · be_present: 58,9; salamandra-2b · en_number · be_present: 47,9.

D4, hücre hücre (fark): Qwen2.5-0.5B · es_gender · new: 20,5; Qwen2.5-0.5B · es_number · be: 6,8; Qwen2.5-1.5B · es_gender · new: 3,8; Qwen2.5-1.5B · es_number · be: 14,1; Qwen3-4B-Base · es_gender · new: 8,0; Qwen3-4B-Base · es_number · be: 13,7; salamandra-2b · es_gender · new: −7,0.

D6, hücre hücre (geri gelen): Qwen2.5-0.5B · en_number→es_number: 12,4; Qwen2.5-1.5B · en_number→es_number: 3,9; Qwen2.5-1.5B · hu_harmony→tr_harmony: 23,7; Qwen2.5-1.5B · tr_harmony→hu_harmony: 14,1; Qwen3-4B-Base · en_number→es_number: 8,7; Qwen3-4B-Base · es_number→en_number: 15,7; salamandra-2b · en_number→es_number: 18,0; salamandra-2b · es_number→en_number: 30,2.

D9, hücre hücre (en kötü an): Qwen2.5-1.5B · hu_harmony→tr_harmony: 36,4; Qwen2.5-1.5B · tr_harmony→hu_harmony: 42,5.

D5, model model (İngilizce → İspanyolca; İspanyolca → İngilizce; fark): Qwen2.5-0.5B: 54,4; 8,0; 46,4; Qwen2.5-1.5B: 60,5; 1,8; 58,7; Qwen3-4B-Base: 77,9; 38,4; 39,5; salamandra-2b: 61,5; 50,4; 11,1.
D5, ikinci birim (J kaybı; yalnız bilgi, hükme girmez): Qwen2.5-0.5B: 1,72; 0,13; Qwen2.5-1.5B: 1,61; 0,03; Qwen3-4B-Base: 1,86; 0,67; salamandra-2b: 1,71; 1,05.

**Ana sınama takımı**

| Model | Görev | B1 yayılma | B2 koruma kendi biçimini tutuyor | B3 koruma yerel | Yayılma | Kendi etkisi | Taşma |
|---|---|---|---|---|---|---|---|
| gpt2-medium | en_number | **doğrulandı** | **doğrulandı** | **doğrulandı** | 0,97 [0,96; 0,98] (5 tohum) | 0,36 [0,26; 0,47] (5 tohum) | 0,02 [−0,01; 0,04] (5 tohum) |

**Planlanan hücreler**

Ayar dosyasında planlanan doz hücresi: 15; tabloya giren: 15.

| Hücre | Durum | Tabloda olmayan paneller (kurulamadı ya da üye değil) |
|---|---|---|
| Qwen2.5-0.5B · en_number | tabloda | – |
| Qwen2.5-0.5B · es_number | tabloda | – |
| Qwen2.5-0.5B · es_gender | tabloda | – |
| Qwen2.5-1.5B · en_number | tabloda | – |
| Qwen2.5-1.5B · es_number | tabloda | – |
| Qwen2.5-1.5B · es_gender | tabloda | – |
| Qwen2.5-1.5B · tr_harmony | tabloda | – |
| Qwen2.5-1.5B · hu_harmony | tabloda | – |
| gpt2-medium · en_number | tabloda | – |
| salamandra-2b · en_number | tabloda | tr_harmony |
| salamandra-2b · es_number | tabloda | tr_harmony |
| salamandra-2b · es_gender | tabloda | tr_harmony |
| Qwen3-4B-Base · en_number | tabloda | – |
| Qwen3-4B-Base · es_number | tabloda | – |
| Qwen3-4B-Base · es_gender | tabloda | – |

### 7.5. Denetimler

Sonuçlara güvenmeden önce yaptığım denetimler; her satır kendi dosyasından okunur:

- Sonuç zinciri (`_zincir.md`): 10 / 10 adım çalıştı. Sonlu olmayan sayı taraması: yok.
- Öngörülerin, düzeltmelerden önce kaydedildiği sürüm: `25ff952903` (`doz/kilitli_denetim.md`, `resmi/kilit_kaydi.md`).
- Bağımsız yeniden hesap (`doz/capraz_denetim.md`): iki ayrı kod her sayıda aynı sonucu verdi.
- Bütünlük denetimi (`doz/kilitli_denetim.md`; öngörüler gerçekten düzeltmelerden önce mi kaydedildi): geçti.
- Koşul denetimi (`kosul_denetim.md`; kayıtlar ön kayıttaki koşullarla mı üretildi): 16 kayıt, fark 0; ekran kartı, koşudan önce bildirilen sapmayla A100 80 GB (sapma 1, `resmi/sapmalar.md`).

<!-- DOĞRULAYICI-SONUÇ:SON -->

### 7.6. Sonuçlar, sade dille

On üç beklentiden onu "doğrulandı", biri "tuttu", biri "karışık", biri "ayırt edilemedi" çıktı.

**Düzeltme kuralın kendisini değiştiriyor (D1: doğrulandı).** Modele tek bir biçim ters öğretildi; aynı kuralın düzeltme sırasında hiç gösterilmeyen diğer biçimleri 15 hücrenin 15'inde en az 10 puan bozuldu. İngilizce sayı uyumunda bozulma en kötü anda ortalama 95,2 puandı: kural neredeyse bütünüyle ters döndü.

**Başka dile de sızıyor (D2 ve D9: doğrulandı).** İngilizce sayı uyumu düzeltilirken İspanyolcanın sayı kuralı dört modelin dördünde bozuldu (en kötü anda ortalama 63,6 puan). Türkçe ve Macarca ünlü uyumu arasında da aynısı görüldü (36,4 ve 42,5 puan; tek modelde).

**Kuralın türünün payı (D3, birincil: doğrulandı).** İngilizce sayı uyumu düzeltilirken İspanyolcanın sayı kuralı, İspanyolcanın cinsiyet kuralından 49,2 [43,7; 56,1] puan fazla bozuldu; dört hücrenin dördünde fark en az 10 puandı. İkinci birimde (J kaybı) de sonuç aynıdır. Başka dilde en çok bozulan, düzeltilenle *aynı tür* kuraldır.

**Dilin payı (D4, birincil: doğrulandı; bir notla).** İspanyolcanın bir kuralı düzeltilirken İspanyolcanın diğer kuralı, başka dillerin ilgisiz kurallarından 9,3 [4,6; 14,0] puan fazla bozuldu; yedi hücrenin altısında fark en az 3 puandı. Bu hükmün yanına, sonuçları görmeden yazdığım not eklenir (bölüm 7.3): kural gevşektir; benzetimde, gerçekte fark yokken de yapay veri kümelerinin kabaca yüzde 4 ile 10'unda "doğrulandı" demişti. Fark geliştirmedekinden küçüktür (orada 13,9 [8,4; 19,1]) ve bir hücrede ters yöndedir (−7,0). Dayandığı aile sayısı da azdır: aralık hücreler yerine model aileleri küme alınarak hesaplanınca, ya da Qwen2.5 ailesi çıkarılınca, sıfırı içeriyor (betimleyici; `results/bench-confirm/doz/k9_tablo.md`, bölüm 3 ve 7). Plandaki sekiz hücreden biri karşılaştırmaya girmedi: salamandra-2b'de Türkçe ünlü uyumu grubu kurulamadığı için o modelin İspanyolca sayı hücresinde karşılaştırılacak ilgisiz kural kalmadı. Bu olasılığı ön kayıtta yazmıştım (`resmi/on_kayit.md`, "salamandra-2b için bilinen sonuç": "o hücre D4'e giremez"); betik de hüküm sayfasında adıyla yazar. Kuralın gevşekliğini ölçen benzetim sekiz hücre varsaymıştı; hükümde yedi hücre var.

**Sızma yönlü (D5: doğrulandı).** İngilizce → İspanyolca yönündeki bozulma dört modelin dördünde ters yöndekinden en az 10 puan büyüktü. Fark modele göre çok değişiyor: Qwen2.5-1.5B'de 58,7 puan, salamandra-2b'de 11,1 puan. "İki dil arasında sızma var" demek yetmez; yönü de söylemek gerekir.

**Sonda kısmen geri geliyor (D6: doğrulandı).** Başka dilde bozulan benzer kural, sekiz hücrenin sekizinde düzeltmenin sonunda en kötü andakinden en az 3 puan daha iyiydi (3,9 ile 30,2 puan arasında geri geldi). Yalnız sona bakan bir denetim, yolda olanın bir kısmını görmez.

**"İlgisiz kurallar az oynar" denemiyor (D7: karışık).** Başka dilin ilgisiz kurallarında ortalama bozulma 9,1 [5,7; 13,3] puandı. Aralığın üst ucu 10 puanın üstünde kaldığı için beklenti doğrulanmadı; ortalama 10'un altında kaldığı için "doğrulanmadı" da denmedi. 21 grubun 6'sı en az 10 puan bozuldu. Kural çiftlerine bakınca (betimleyici döküm; `results/bench-confirm/doz/k9_tablo.md`, bölüm 6) bu altı grubun beşinin İngilizce sayı uyumu ile İspanyolca cinsiyet uyumu arasındaki çiftler olduğu, Türkçe ünlü uyumunun ise hiçbir hücrede 10 puan bozulmadığı görülüyor. "İlgisiz" benim koyduğum kaba bir etikettir; bu sonuç, etiketin yeterince ince olmadığını gösteriyor.

**Önceden uyarı kısmen çalışıyor (D8a: tuttu; D8b: ayırt edilemedi).** Düzeltmeden önce yapılan kısa prova, silinme anındaki bozulmayı 3,8 puan hatayla öngördü; modele hiç bakmayan ortalamanın hatası 6,9 puandı (fark 3,1 [1,2; 5,0]). Tek adımlık anında ön izlemenin hatası 5,0 puandı ve farkı sıfırdan ayırt edilemedi (1,8 [−0,3; 4,2]). Bu öngörüler yalnız silinme anı içindir; sondaki durum ve en kötü an geliştirmede öngörülememişti, burada da sınanmadı.

**Sınama takımı (B1–B3: doğrulandı).** gpt2-medium'da korumasız düzeltme kardeş biçimlere neredeyse bütünüyle yayıldı (0,97 [0,96; 0,98]). Bir biçimi koruma örnekleriyle korumak o biçimi tuttu (0,36 [0,26; 0,47]) ama diğer biçimlere taşmadı (0,02 [−0,01; 0,04]): koruma yereldir.

**Geliştirmeyle karşılaştırma.** Doğrulayıcı deneyin modelleri ve kelimeleri başkaydı; ana örüntü yinelendi. Kuralın türünün farkı geliştirmede 52,2 [43,1; 61,7], burada 49,2 [43,7; 56,1] puan; dilin farkı geliştirmede 13,9 [8,4; 19,1], burada 9,3 [4,6; 14,0] puan çıktı.

![Dört göz, doğrulayıcı deney. Her nokta bir hücredeki bir gruptur; kalın çizgi gözün ortalaması, dikey çizgi yüzde 95 aralığıdır. Sol pano en kötü an, sağ pano son](gorseller/k9_dort_goz_dogrulayici.png)

![Başka dildeki benzer kural: düzeltmeden önce, en kötü anda ve sonda (doğrulayıcı deney). Her satır bir model ve bir dil çiftidir; turuncu işaret en kötü anı, mavi nokta sonu gösterir](gorseller/yol_duraklar_dogrulayici.png)

Sayıları etkileşimli olarak incelemek için: `anlatim/NESTER_gezgin.html` ("Koşu" seçeneğinden doğrulayıcı koşu).

## 8. Bu ne anlama geliyor, ne anlama gelmiyor?

**Ne anlama geliyor?**

1. Bu modellerde ve bu tarifte "tek bir çıktıyı düzeltmek" diye bir şey yok: düzeltme kuralın bütün biçimlerini değiştiriyor (D1) ve başka dildeki aynı tür kurala sızıyor (D2, D3, D9). Bir dildeki davranışı düzelten biri, diğer dildeki benzer davranışı da denetlemelidir.
2. Yayılmayı tek bir etkenle açıklamak yanlış olur: kuralın türünün de dilin de payı var (D3, D4). Türün payı için ölçülen fark (49,2 puan) dilinkinden (9,3 puan) büyüktür; ancak ikisini doğrudan karşılaştıran fark sıfırdan ayırt edilemedi (10,3 [−7,8; 28,4] puan; betimleyici, `results/bench-confirm/doz/k9_tablo.md`, bölüm 3). Hangisinin daha güçlü olduğu bu veriyle söylenemez.
3. Sızma iki yönde eşit değildir (D5): hangi dilin düzeltildiği önemlidir.
4. Yalnız sona bakan denetim iyimserdir (D6): bozulmanın bir kısmı yolda olur ve sonda geri gelir. Düzeltme yarıda kesilirse ya da bir ara sürüm kullanılırsa o bozulma kullanıcının önüne çıkar.
5. Düzeltmeden önce yapılan kısa bir prova, ilk evredeki bozulma için işe yarar bir uyarı verir (D8a): modele bakmayan basit bir tahminden yaklaşık 3 puan daha isabetlidir, daha fazlası değil. Sonu öngörmek için kurduğum araç ayrı bir sınamadan geçti (bölüm 10).
6. Koruma yereldir (B2, B3): bir biçimi korumak kuralı korumaz.

**Ne anlama gelmiyor?**

- **Büyük modeller için bir şey söylemiyor.** En büyük model 4 milyar parametreliydi (aracın sınamasında 5); bugün yaygın kullanılan modeller bunun onlarca katı büyüklüktedir.
- **Başka düzeltme yöntemleri için bir şey söylemiyor.** Yalnız bir tarif sınandı (LoRA, 160 adım, metin korumalı). Geliştirmede, tarif değişince örüntünün de değişebildiğini gördüm (uyarlayıcı tek katmana takılınca; `docs/arastirma_notlari/K7_doz_yanit.md`, bölüm 8).
- **Dilbilgisi dışındaki davranışlar için bir şey söylemiyor.** Uydurma kelimelerle dilbilgisi kuralı bir deney tüpüdür; bir bilginin ya da bir tutumun düzeltilmesi aynı biçimde yayılır mı, bilinmiyor.
- **"İlgisiz kurallar güvende" demiyor.** O beklenti doğrulanmadı (D7: karışık).
- **Nedenini açıklamıyor.** Modelin içinde hangi düzeneğin bu sızmayı taşıdığını sınamadım; bu bir ölçümdür, bir açıklama değildir.
- **Bağımsız bir yineleme değildir.** Tasarım, yürütme ve çözümleme projenin içinde yapıldı. Kilidi, kör kelimeleri, bağımsız yeniden hesabı ve koşul denetimini bu yüzden kurdum; yine de bunlar, başka birinin aynı sonucu bulmasının yerini tutmaz.
- **Sayılar kesin değildir.** Dört model ailesi ve hücre başına üç tohum var; aralıklar bu yüzden geniştir. D4'ün kuralı gevşektir (bölüm 7.6). Deney ön kayıttakinden farklı bir kartta koştu (bölüm 7.2).

## 9. Yeni olan, yeni olmayan

Projedeki fikirlerin çoğu tek tek bilinen fikirlerdir:

- **Sayı uyumunun diller arasında ortak kodlandığı** biliniyordu (arXiv:2410.06496). Benim ölçtüğüm başka bir şey: bir ağırlık düzeltmesinin diğer dile verdiği yan etki ve bu etkinin kuralın türüne ve dile göre dağılımı. Yan etkinin o ortak kod üzerinden geçtiğini göstermedim.
- **Eğitimin ortasında bozulup sonda toparlanma**, sürekli öğrenme alanında "kararlılık boşluğu" adıyla biliniyor (arXiv:2205.13452). Bunu cevap anahtarı kesin bir düzenekte, diller arasında ölçtüm.
- **İlk adımdan öngörü** fikri de yeni değil; sınırı da biliniyor (yalnız erken evrede tutuyor; arXiv:2609.32818). Onu modele bakmayan basit tahminlere karşı sınadım ve zayıf buldum.
- Ölçü aletinin ayarında kullandığım "ayna" formülü yayımlanmış bir formüldür (LEACE-Switch, arXiv:2605.05220); yalnız cetvel olarak kullandım.

Kaynak taramasında bulamadığım şey (bulunamaması, olmadığı anlamına gelmez): bir dildeki ince ayar düzeltmesinin başka dildeki benzer kurala sızmasının, ilgisiz kural denetimiyle, kuralın türü ile dil ayrıştırılarak ve yol boyunca ölçülmesi. Aracın parçaları da tek tek bilinen fikirlerdir (geçmiş koşulardan öngörü, davranışı sabitleyen koruma terimi); taramada bulamadığım, bunları tek akışta birleştirip hiç görülmemiş modellerde ön kayıtla sınayan bir çalışmadır. Projenin katkı iddiası bunlarla sınırlıdır: **dikkatli bir ölçüm** ve o ölçümden çıkan, sınanmış bir araç. Kaynaklar: `docs/07_KAYNAKLAR.md`.

## 10. Araç: öngör, düzelt, doğrula

Deney "düzeltme nereye yayılıyor?" sorusunu cevapladı. Geriye projenin en başındaki sorunun ikinci yarısı kaldı: **bunu düzeltmeden önce görebilir ve yönetebilir miyim?** Doğrulayıcı deneyden sonra bunun için bir araç yazdım (`nester/arac/`) ve onu da kilitleyip ayrı bir ön kayıtla sınadım.

### 10.1. Ne yapıyor?

Bir örnekle anlatayım. Qwen3-0.6B adlı küçük bir model, uydurma İspanyolca kelimelerde *bajo* mu *baja* mı denmesi gerektiğini neredeyse yazı tura atar gibi seçiyor: yüzde 49 yanlış. Araca bu biçimi gösterdim. Sırasıyla şunları yaptı:

1. **Öngördü.** Hiç eğitim yapmadan, özgün modelin puanlarına bakıp "bunu düzeltirsen aynı kuralın öteki biçimleri de düzelir, başka kurallarda belirgin bir şey olmaz" dedi. Bu 64 joule harcadı.
2. **Prova yaptı.** Gerçek düzeltmenin 160 adımından ilk 20'sini attı ve öngörüsünü keskinleştirdi.
3. **Karar verdi.** Riskli bir kural görmedi, koruma açmadı. Öngörüsünü ve kararını, düzeltmeden önce diske yazdı.
4. **Düzeltti.** Yanlış yüzde 49'dan yüzde 1'e indi. Eğitimde hiç gösterilmeyen *nuevo / nueva*, *alto / alta* gibi biçimlerde de yüzde 9'dan yüzde 1'e.
5. **Doğruladı.** Sonucu, o ana kadar hiç bakmadığı kelimelerle ölçtü. Düzeltmenin kendisi 3,4 kilojoule harcadı.

Bütün rapor: `results/arac/Qwen3-0.6B-Base_es_gender_low_onar.html`.

### 10.2. Eğitim yapmadan sonuç nasıl bilinebiliyor?

Bir binanın depremde ne olacağını, yıkmadan iki şeye bakarak tahmin edersiniz: fay hattına ne kadar yakın, kolonları ne kadar sağlam? Burada da iki soru var:

- **Bu kural, düzeltilen kurala ne kadar benziyor?** Bölüm 7'deki deney bunun cevabını vermişti.
- **Özgün modelde ne kadar sağlam duruyor?** Araç, puanlar biraz itilseydi kaç cümlenin yanlışa döneceğini sayıyor. Aynı ölçüde doğru cevap veren iki kuraldan biri kıl payı, öteki rahat rahat doğru biliyor olabilir.

Sonra, daha önce sonuna kadar izlediğim düzeltmelerin tablosuna bakıp en çok benzeyenlerde ne olduğunu ağırlıklı ortalıyor. Geliştirmede bu iki sorudan yalnız biriyle yapılan öngörünün hatası 9,3 ve 20,9 puandı; ikisi birlikte 6,2 puana indirdi (`results/dev/k13_ongoru/secim.md`). Bu aynı zamanda projenin ana sorusuna yeni bir cevap: **yayılmayı benzerlik ile kırılganlık birlikte belirliyor.**

### 10.3. Zarar nasıl önleniyor?

Araç bir kuralın bozulacağını öngörürse, düzeltme sürerken o kuraldan birkaç cümle daha okur ve modelin orada doğru yaptığı şeyden uzaklaşmasını cezalandırır. Yalnız yanlışa doğru kaymayı cezalandırır; doğruya doğru kaymaya karışmaz. Bir de seçenek var: "yalnız bu biçim değişsin" denirse kuralın öteki biçimleri de korunanlara katılır.

### 10.4. Aracı nasıl sınadım?

Aynı düzenle. 29 Aralık 2026, 01:02'de beklentilerimi, eşikleri, kodu ve öngörücünün tablosunu kilitledim; kilidin zamanını bağımsız bir damga sunucusu imzaladı. On dakika sonra yayımlanan açık bir rastgele sayı, sınama kelimelerini belirledi. Modeller, projede hiç eğitilmemiş 18 modeldi: en küçüğü 0,12, en büyüğü 5,03 milyar parametreli; aralarında 2026'da çıkan Gemma 4, Qwen3.5, Apertus 1.1 ve Granite 4.1 var. Hangi modelde hangi düzeltmenin yapılacağını elle değil, önceden yazılmış bir kuralla seçtim (`resmi/arac/on_kayit.md`).

Her düzeltmeyi iki kez yaptım: bir araçla, bir de araçsız (korumasız, sonuna kadar). Öngörünün tutup tutmadığı ve korumanın işe yarayıp yaramadığı bu ikisinin karşılaştırmasından çıkıyor.

### 10.5. Hükümler

Hükümleri kilitli bir betik verdi (`results/arac-sinama/karar.md`). Baktığı 120 sayıyı, ham puanlardan ayrı bir kodla yeniden hesapladım; fark çıkmadı (`results/arac-sinama/capraz_denetim.md`). Köşeli parantez yüzde 95 aralığıdır; "puan", yüz cümledeki yanlış sayısının değişimi.

| Beklenti | Hüküm |
|---|---|
| 20 adımlık provadan sonra sonuç öngörülür | doğrulandı: hata 6,2 puan, modele bakmayan tahmininki 11,5; 18 modelin 18'inde daha iyi (A1, birincil) |
| Hiç eğitim yapmadan da öngörülür | doğrulandı: hata 8,4 puan; 18 modelin 15'inde daha iyi (A2) |
| Öngörünün hata payı doğrudur | **doğrulanmadı**: yüzde 95'lik aralık yüzde 87 tuttu, en az 88 gerekiyordu (A3) |
| Gerçek hata giderilir, düzeltme kuralın hiç gösterilmeyen biçimlerine de yayılır | doğrulandı: öğretilen biçimde yanlış %31,7 → %0,3; ötekilerde 14,5 [11,6; 17,4] puan azaldı (A4, birincil) |
| Öngörünün seçtiği koruma zararı önler | doğrulandı: korunan kurallar araçsız 16,2 puan bozuldu, araçla 7,8 puan düzeldi (A5, birincil) |
| Onarımda başka kurallar zarar görmez | doğrulandı: 5 puan ve üstü bozulan grup yüzde 0,8 (A6) |
| Öngörmek, denemekten çok daha az enerji ister | doğrulandı: sıfır adım yüzde 2,5'i, prova yüzde 25,1'i (A7) |
| İstenirse yalnız tek biçim değişir | doğrulandı: kuralın geri kalanı araçsız 73,7 puan bozuldu, araçla yerinde kaldı (−0,4) (A8) |

![Aracın hiç görmediği modellerde öngörü ve gerçekleşen. Solda her nokta bir düzeltmede bir gruptur; çizgiye yakınlık isabeti gösterir. Sağda her modelde ortalama hata: boş halka modele bakmayan tahmin, yeşil baklava sıfır adım, mavi nokta prova](gorseller/arac_ongoru.png)

![Aynı düzeltme, araçla ve araçsız. Solda aracın korumaya aldığı başka kurallar, sağda "yalnız bu biçim değişsin" denince kuralın geri kalanı. Boş halka korumasız düzeltme, dolu nokta araç](gorseller/arac_koruma.png)

### 10.6. Sade dille

Sekiz beklentinin yedisi doğrulandı, biri doğrulanmadı.

**Öngörü tutuyor (A1, A2: doğrulandı).** Araç, tersini öğreten bir düzeltmenin sonunda her grubun kaç puan değişeceğini, ilk 20 adımdan sonra ortalama 6,2 puan hatayla söyledi. Modele hiç bakmayan tahminin ("böyle gruplar ortalama şu kadar bozulur") hatası 11,5 puandı. Fark tek tek bütün modellerde aynı yöndeydi: 18 modelin 18'inde. Hiç eğitim yapmadan verilen öngörünün hatası 8,4 puan; 18 modelin 15'inde tahminden iyiydi, TinyLlama'da ise belirgin kötüydü. Bölüm 6.5'te "projenin en zayıf sonucu" dediğim yer burasıydı.

**Hata payı biraz dar (A3: doğrulanmadı).** Araç her öngörünün yanına bir aralık koyuyor. Yüzde 95'lik aralığın yüz grubun en az 88'inde tutmasını bekliyordum, 87'sinde tuttu. Fark tek puan, ama eşiği sonuçtan önce yazmıştım; hüküm bu yüzden "doğrulanmadı".

**Gerçek hatalar gidiyor (A4, A6: doğrulandı).** Modellerin gerçekten yanlış yaptığı biçimlerden birini onardım. Öğretilen biçimde yanlış ortalama yüzde 31,7'den 0,3'e indi. Eğitimde hiç gösterilmeyen biçimlerde de yüzde 19,8'den 5,3'e (`results/arac-sinama/ek.md`). Başka kurallarda 5 puan ve üstü bozulan grup yüzde 1'in altında kaldı.

**Zarar önleniyor (A5: doğrulandı).** İngilizce *are / is* ters öğretilince İspanyolca *son / es* de bozuluyordu; bölüm 7'nin ana bulgusu buydu. Araç bunu önceden gördü ve İspanyolcayı korudu: korumaya aldığı kurallar araçsız ortalama 16,2 puan bozulurken araçla 7,8 puan düzeldi. Düzeltmenin kendisi yine yapıldı.

**Tek biçim ayrı değiştirilebiliyor (A8: doğrulandı).** Bu, projenin başındaki sorunun cevabını tamamlıyor. Kendi hâline bırakılan düzeltme bütün kuralı değiştiriyor: kuralın geri kalanı 73,7 puan bozuldu. "Yalnız bu biçim" denince kural yerinde kaldı (−0,4 puan). Yani **model, kuralı değiştirmeye mecbur değil; yalnız kendi hâline bırakılınca öyle yapıyor.** Ön kayda bu beklentinin tutacağından emin olmadığımı yazmıştım.

![Gerçek hataların onarımı. Solda öğretilen tek biçim, sağda kuralın hiç gösterilmeyen öteki biçimleri; boş halka önce, dolu nokta sonra](gorseller/arac_onarim.png)

### 10.7. Kaç joule?

Bütün modeller aynı tür kartta (Tesla T4), kartta başka iş yokken koştu. Bir düzeltmeyi deneyip sonucunu ölçmek modele göre 0,74 ile 19,24 kilojoule harcadı. Aynı sonucu sıfır adımda öngörmek bunun yüzde 2,5'i, 20 adımlık provayla öngörmek yüzde 25,1'i kadar tuttu (A7: doğrulandı).

Aracın baştan sona çalışması ise (öngörü, koruma, düzeltme, doğrulama) korumasız tek bir denemenin 1,11 [0,97; 1,24] katı. Koruma bedava değil; ama araç işi bitince durduğu için ek yük küçük kalıyor. Asıl kazanç, sonucu beğenmeyip hiç denememekte: bunu öğrenmenin bedeli, denemenin kırkta biri.

Bu sayılar yalnız ekran kartınındır; işlemci, bellek ve soğutma içinde değildir.

![Sonucu öngörmenin ve gerçekten deneyip ölçmenin enerjisi, model model (logaritmik eksen)](gorseller/arac_enerji.png)

### 10.8. Neyi yapamıyor?

- Yalnız kurulu altı dilbilgisi kuralını ölçüyor. Başka bir davranış düzeltilirken ne olacağını söyleyemez.
- Tek bir düzeltme tarifinden öğrendi (LoRA, 160 adım). Başka bir tarifte tutup tutmadığı sınanmadı.
- Kurala uymayan gerçek kelimeler (*saat-ler*, *el problema*) kural güçlenince zorlanıyor; bunun her kuralda işe yarayan bir çözümünü bulamadım.
- Bir kuralın hangi biçimini öğretmek gerektiğini öngörüyle seçemiyor (denedim; rastgele seçmekten iyi çıkmadı).
- En ağır bozulmaları olduğundan küçük görüyor: 60 puan ve üstü bozulan 6 grupta öngörü ortalama 35,6, gerçekleşen 72,3 puandı. Altısını da riskli bulup korudu; yönü bildi, boyu eksik söyledi.
- Onarımda öngörüsü basit ortalamadan ayırt edilemedi; orada etkiler küçük ve birbirine benziyor.
- Öngörünün gücü yirmi adımlık provadan geliyor, arkasındaki hesabın inceliğinden değil. Aynı provaya bakan çok daha sade bir hesap da en az onun kadar iyi çıktı (5,2'ye karşı 6,2 puan). Hiç adım atmadan verilen öngörü de "bu iki kural arasında eskiden ne olmuştu?" diye bakan bir tablodan ayırt edilemedi (8,4'e karşı 8,8 puan). (`results/arac-sinama/taban.md`)
- Bazı zararları kaçırdı: korumaya gerek görmediği 228 grubun 7'si korumasız düzeltmede en az 10 puan bozuldu. Qwen3.5'in bir düzeltmesinde Fince kuralı araçla daha çok bozuldu (+17,5; araçsız +10,5).

### 10.9. Öteki parçalar

- **İlk sürüm** (`araclar/denetim.py`): doz–yanıt deneyinin kayıtlarından rapor üretir (önce → silinme anı → en kötü an → son).
- **Sınama takımı** (`nester/bench/`): bir düzeltme yönteminin kardeş biçimlere ne kadar yayıldığını ve bir korumanın neyi tuttuğunu, aynı biçim ve aynı tohum içinde karşılaştırır.
- **Denetim zinciri:** ilk deneyin sonuç tabloları iki ayrı kodla hesaplanır ve tek sayı farklıysa zincir durur (`analysis/capraz_denetim.py`); iki kilidin bugünkü dosyalarla tuttuğunu `araclar/kilit_kaydi.py` ve `araclar/arac_denetim.py` denetler. Aracın sınamasının sayıları da ham puanlardan ayrı bir kodla yeniden hesaplanır (`analysis/arac_capraz.py`).

## 11. Klasörde nerede ne var?

| Aranan | Yer |
|---|---|
| Bu anlatım ve görselleri | `anlatim/` |
| Doğrulayıcı deney: ön kayıt, ayarlar, kilit kaydı, sapmalar | `resmi/` |
| Doğrulayıcı deneyin sonuçları ve hükümleri | `results/bench-confirm/` (`karar.md`) |
| Araç: kod, kullanım, örnek raporlar | `nester/arac/`, `docs/10_DENETIM_ARACI.md`, `results/arac/` |
| Aracın sınaması: ön kayıt ve kilit; sonuçlar ve hükümler | `resmi/arac/`; `results/arac-sinama/` (`karar.md`) |
| Bütün sonuç klasörlerinin dökümü (hangi çalışma, hangi betik, ne zaman) | `results/DIZIN.md` |
| Geliştirme sonuçlarının tek sayfalık özeti | `results/dev/k7_ozet.md` |
| Ayrıntılı çalışma notları | `docs/arastirma_notlari/` |
| Tasarım, itirazlar ve denetimleri | `docs/01_FIKIR.md` |
| Çalışma ilkeleri: sayılar nereden gelir, ne iddia edilir | `docs/04_KURALLAR.md` |
| Kaynaklar | `docs/07_KAYNAKLAR.md` |
| Kavramlar ve sık sorulan sorular | `docs/06_SORULAR.md` |
| Kod | `nester/` (kitaplık), `experiments/` (deneyler), `analysis/` (çözümleme), `araclar/` (araçlar), `tests/` (testler) |

Sayıları yeniden üretmek için (proje klasöründe):

```bash
.venv/bin/python -m pytest -q
```

```bash
.venv/bin/python analysis/k7_ozet.py yenile results/dev --gorsel
```

```bash
.venv/bin/python araclar/resmi_sonuc.py
```

```bash
make arac-sonuc
```

Birincisi testleri çalıştırır. İkincisi geliştirme sonuçlarının bütün tablolarını ham kayıtlardan yeniden kurar. Üçüncüsü doğrulayıcı deneyin, dördüncüsü aracın sınamasının denetimlerini, hükümlerini ve görsellerini yeniden üretir. Deneylerin kendisini yeniden koşmak ekran kartı ister (Colab; `araclar/colab.py`).

## 12. Sözlük

| Terim | Anlamı |
|---|---|
| Dil modeli | Bir metnin devamını tahmin eden yapay zekâ sistemi |
| Uydurma kelime | Dilde olmayan ama dilin ses kurallarına uyan kelime; modelin ezberden cevap vermesini önler |
| Biçim | Bir kuralın uygulandığı tek bir yer (ör. *are / is*) |
| Kardeş biçimler | Aynı kuralın diğer biçimleri (ör. *were / was*, *have / has*) |
| Ters öğretme | Modelin doğru bildiği bir biçimi bilerek yanlışa çevirmek |
| Yanlış oranındaki artış | Düzeltmeden sonra yanlış yapılan cümlelerin yüzdesi eksi düzeltmeden önceki yüzde (yüzde puanı) |
| Silinme anı, en kötü an, son | Eğitim boyunca bakılan üç an (bölüm 5) |
| Hücre | Bir model + düzeltilen bir kural + ölçülen diğer kurallar |
| Tohum | Eğitimin rastgeleliğini belirleyen sayı; her hücre birkaç tohumla koşar ve ortalaması alınır |
| Aile | Aynı modelin farklı boyları |
| Öncelik (modele bakmayan tahmin) | Aynı tür grupların başka modellerdeki ortalaması; her öngörü önce bunu geçmek zorundadır |
| Prova | Gerçek düzeltmenin yalnız ilk 20 adımı; araç oradan sonu öngörür |
| Yalın düzeltme | Araçsız, korumasız, sonuna kadar yapılan düzeltme; aracın karşılaştırıldığı şey |
| Geliştirme koşusu | Deney kurulurken yapılan koşu; sonuçlarına bakılarak ayar seçilebildiği için keşif sayılır |
| Doğrulayıcı deney | Beklentiler ve karar kuralları önceden yazılıp kilitlendikten sonra, yeni modeller ve yeni kelimelerle yapılan deney |
| Ön kayıt | Doğrulayıcı deneyden önce yazılan belge: ne bekleniyor, hangi sayıda "doğrulandı" denecek |
| Aralık | Bir sayının yanındaki köşeli parantez: veri yeniden örneklendiğinde sayının yüzde 95 olasılıkla düştüğü aralık. Sıfırı içeriyorsa fark gürültüden ayırt edilemez |
