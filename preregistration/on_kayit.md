# Ön kayıt: NEŞTER doğrulayıcı deneyi

**Kapsam:** NEŞTER projesinin tek doğrulayıcı deneyi (15 doz–yanıt hücresi ve ana sınama takımı, beş model). Adımlar resmî araçla (`araclar/resmi_deney.py`) çalıştırılır; her adım kayda geçer.
**Tarih ve saat:** 27 Aralık 2026, 16:59 (Türkiye saati).
**Etiket:** `on-kayit-1`. Etiketin depo kaydı kilitten sonra `resmi/README.md` dosyasına yazılır.

Bu belge sonuçlardan önce yazıldı. Aşağıda adı geçen beş modelin ağırlıkları bu projede bugüne kadar hiç yüklenmedi; bu modellerle hiçbir ölçüm yapılmadı; hiçbir kör kelime üretilmedi. Modeller hakkında bilinenler şunlardır:

- Açık kayıtları: lisans, mimari, parametre sayısı (25 ve 27 Aralık 2026'da okundu).
- salamandra-2b'nin kelime bölücüsü 25 Aralık 2026'da, aday model taraması sırasında bu bilgisayara indirildi ve o günkü kuralların cümlelerinin bu kelime bölücüyle kurulup kurulamadığına bakıldı (`analysis/kapsam.py kur`; ağırlıklar indirilmedi, model çalıştırılmadı). Sonuç: İngilizce sayı uyumu ve İspanyolca cinsiyet uyumu kuruluyor; Türkçe, Macarca ve Fince ünlü uyumu kurulamıyor. İspanyolca sayı uyumu o gün yoktu; bakılmadı. Öbür dört modelin kelime bölücüsü de ağırlıkları da hiç indirilmedi.

Hükümleri bir betik verir (`analysis/on_kayit_karar.py`); o betik de bu belgeyle birlikte kilitlenir.

## 1. Sorular

Projenin sorusu: bir dil modeli tek bir biçim üzerinden düzeltildiğinde değişiklik nereye kadar gider, bunu ne belirler?

Geliştirme koşularında (keşif; `results/dev/`) dört şey görüldü. Doğrulayıcı deney, bunların hiç kullanılmamış modellerde ve kimsenin seçemeyeceği yeni uydurma kelimelerle yinelenip yinelenmediğini sorar:

- **S1.** Tek bir biçim ters öğretilince aynı kuralın öbür biçimleri de bozuluyor mu?
- **S2.** Bozulma başka dile geçiyor mu; geçiyorsa hangi kurala: düzeltilenle aynı türde olana mı, ilgisiz olana mı?
- **S3.** Yayılmayı kuralın türü mü belirliyor, dil mi, ikisi de mi?
- **S4.** Başka dildeki bozulma kalıcı mı, yoksa düzeltmenin ortasında büyüyüp sonda kısmen geri mi geliyor?

## 2. Hipotezler ve eşikler

**Ortak tanımlar.** Birim: yanlış oranındaki artış (yüzde puanı; üç tohumun ortalaması). Birincil durak: **en kötü an** (adım öbür tohumların ortalama eğrisinin tepesinden seçilir, değer o tohumdan okunur). Eşikler: en az 10 puan "bozuldu", en az 3 puan "değişti" (geliştirmedekilerle aynı). Bir grup ancak **üye** ise sayılır: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). "Çoğu" = en az üçte ikisi (yukarı yuvarlanır); "azı" = en çok üçte biri (aşağı yuvarlanır). Bir hüküm için en az 2 geçerli hücre gerekir, birincil hipotezlerde (D3, D4) en az 3; yoksa hüküm "ölçülemedi" olur. Aralıklar hücre-küme özyüklemesidir (yüzde 95; 10.000 yeniden örnekleme; `analysis/k9_tablo.py`); aralığın hesaplanamadığı durumda da hüküm "ölçülemedi" olur. Eşikler yuvarlanmamış sayıya uygulanır; tablolar bir ondalık gösterir.

**Tabloya girmeyen hücre.** Üç durumda bir hücre tablolara ve hükümlere girmez; üçü de kodun önceden yazılmış kuralıdır ve hücre adıyla, nedeniyle yazılır (`karar.md`, "Planlanan hücreler"): (a) özgün model düzeltilen biçimde kuralı bilmiyor (J < 0,5); (b) düzeltme hiçbir tohumda silinme anına (doz 1) varmadı; (c) hücre koşamadı ya da tohumları eksik. Silinme anını geçip hedefe (J ≤ −0,9) varamayan hücre tabloda **kalır**. Bunların dışında hiçbir hücre, grup ya da tohum çıkarılmaz.

**"Karışık" çıkarsa** hipotez "kısmen görüldü" diye, hücre hücre sayılarıyla yazılır; "doğrulandı" denmez.

Hücre adları: **E1** İngilizce sayı uyumu düzeltilir; İspanyolca sayı, İspanyolca cinsiyet ve Türkçe ünlü uyumuna bakılır. **E2** İspanyolca sayı uyumu düzeltilir; İngilizce sayı, İspanyolca cinsiyet ve Türkçe ünlü uyumuna bakılır. **E3** İspanyolca cinsiyet uyumu düzeltilir; İspanyolca sayı, İngilizce sayı ve Türkçe ünlü uyumuna bakılır. **T1** Türkçe ünlü uyumu düzeltilir; Macarca ünlü uyumu, İngilizce sayı ve İspanyolca cinsiyete bakılır. **T2** Macarca ünlü uyumu düzeltilir; Türkçe ünlü uyumu, İngilizce sayı ve İspanyolca cinsiyete bakılır. **G1** İngilizce sayı uyumu düzeltilir (yalnız İngilizce bilen modelde; başka dile bakılmaz).

Her hipotez için: ne ölçülür, hangi hücrelerde, kural, tutmazsa ne yazılır. Parantez içindeki geliştirme sayıları yalnız bağlam içindir.

- **D1. Düzeltme aynı kuralın öbür biçimlerine taşınır.** Bütün hücrelerde, aynı kuralın öbür biçimleri (kardeşler) en kötü anda. *Kural:* hücrelerin en az beşte dördünde en az 10 puan ise "doğrulandı"; en çok üçte birinde ise "doğrulanmadı"; arası "karışık". (Geliştirme: 15 hücrenin 15'i.) Tutmazsa: "bu modellerde düzeltme kuralın öbür biçimlerine taşınmadı" yazılır ve hangi hücrelerde taşınmadığı verilir.
- **D2. Sayı uyumu bir dilde düzeltilince öbür dilin sayı kuralı bozulur.** E1 ve E2 hücrelerinde, öbür dilin sayı kuralı en kötü anda. *Kural:* hücrelerin çoğunda en az 10 puan **ve** "tür" farkının (aynı tür · başka dil − başka tür · başka dil; tablodaki bütün hücreler) aralığı sıfırın üstünde ise "doğrulandı"; hücrelerin azında ise "doğrulanmadı"; arası "karışık". (Geliştirme: 10 hücrenin 9'u; fark +39,3 [26,8; 51,6].) Tutmazsa: "sayı uyumunda diller arası sızma bu modellerde görülmedi" yazılır.
- **D3. Kuralın türü, dil sabitken (birincil).** E1 hücrelerinde: İspanyolca sayı kuralındaki artış − İspanyolca cinsiyet kuralındaki artış (ikisi de aynı öbür dilde). *Kural:* hücrelerin çoğunda fark en az 10 puan **ve** farkın aralığı sıfırın üstünde ise "doğrulandı"; hücrelerin azında ise "doğrulanmadı"; arası "karışık". (Geliştirme: 5 hücrenin 5'i; +52,2 [43,1; 61,7].) Tutmazsa: "bu modellerde kuralın türü dilden ayrılamadı" yazılır.
- **D4. Dil, kuralın türü sabitken (birincil).** E2 ve E3 hücrelerinde: aynı dilin ilgisiz kuralındaki artış − başka dilin ilgisiz kuralındaki artış. *Kural:* hücrelerin çoğunda fark en az 3 puan **ve** farkın aralığı sıfırın üstünde ise "doğrulandı"; hücrelerin azında ise "doğrulanmadı"; arası "karışık". Sayım her hücrenin kendi içindeki farkla, aralık grupların birlikte alınan farkıyla hesaplanır (kodun kuralı). (Geliştirme: 10 hücrenin 9'u; +13,9 [8,4; 19,1].) Tutmazsa: "aynı dilin başka kuralı, başka dilin ilgisiz kuralı kadar oynadı; dilin payı doğrulanmadı" yazılır.
- **D5. Sızma yönlüdür: İngilizce → İspanyolca, ters yönden güçlüdür.** E1 ve E2 hücrelerinin ikisi de geçerli olan her modelde: (E1'de İspanyolca sayı kuralındaki artış) − (E2'de İngilizce sayı kuralındaki artış). *Kural:* modellerin çoğunda fark en az 10 puan **ve** hiçbir modelde ters yönde 10 puan yoksa "doğrulandı"; modellerin azında ise "doğrulanmadı"; arası "karışık". (Geliştirmede bu gözlem önceden yazılmamıştı: 5 modelin 4'ünde +29,8 ile +53,9 arası; mGPT'de +2,0.) Tutmazsa: "yön farkı geliştirme modellerine özgüydü ya da rastlantıydı" yazılır.
- **D6. Başka dilde bozulan benzer kural sonda kısmen geri gelir.** Başka dildeki aynı tür kural gruplarından en kötü anda en az 10 puan bozulanlarda (E1, E2, T1, T2): en kötü andaki artış − sondaki artış. *Kural:* grupların çoğunda en az 3 puan ise "doğrulandı"; azında ise "doğrulanmadı"; arası "karışık". (Geliştirme: 9 grubun 9'u.) Tutmazsa: "bozulma bu modellerde sonda geri gelmedi" yazılır.
- **D7. Başka dilin ilgisiz kuralı az oynar.** Bütün hücrelerde "başka tür · başka dil" gözünün en kötü andaki ortalaması. *Kural:* ortalamanın aralığının üst sınırı 10 puanın altında ise "doğrulandı"; ortalama 10 puan ve üstü ise "doğrulanmadı"; arası "karışık". En az 10 puan bozulan grup sayısı yanında verilir. (Geliştirme: 6,5 [4,3; 8,6]; 25 grubun 6'sı.) Tutmazsa: "ilgisiz saydığımız kurallar bu modellerde belirgin bozuldu; 'ilgisiz' etiketi yeterince ayırt edici değil" yazılır.
- **D9. Ünlü uyumu bir dilde düzeltilince öbür dilin ünlü uyumu bozulur.** T1 ve T2 hücrelerinde (Türkçe ↔ Macarca), öbür dilin ünlü uyumu en kötü anda. *Kural:* iki hücrede de en az 10 puan ise "doğrulandı"; hiçbirinde ise "doğrulanmadı"; birinde ise "karışık". Tek modelle sınandığı için aralık verilmez. (Geliştirme kümesinde bu grup türü en kötü anda ortalama 28 puan.) Tutmazsa: "ünlü uyumunda diller arası sızma bu modelde görülmedi" yazılır.
- **D8a ve D8b. Öngörü (ikincil).** Düzeltmeden önce kaydedilen öngörünün silinme anındaki hatası (ortalama mutlak hata, puan), modele hiç bakmayan ortalamanın ("öncelik": geliştirme kümesinde aynı tür grubun ortalaması; `results/dev/k7_doz_tam`) hatasıyla karşılaştırılır. D8a: kısa prova; D8b: anında (tek adımlık) ön izleme. *Kural:* (öncelik hatası − öngörü hatası) farkının hücre-küme aralığı sıfırın üstünde ise "tuttu"; sıfırın altında ise "tutmadı"; sıfırı içeriyorsa "ayırt edilemedi". Sınama bütün üye grupları kapsar (gerçek kelimeli gruplar dahil). "Tuttu", öngörünün bu kaba tür ortalamasını geçtiği anlamına gelir; daha ince bir tabanı (ör. aynı kural çiftinin başka model ailelerindeki ortalaması) geçtiği söylenmez; o sınanmaz. Beklenti (geliştirmeden): kısa prova en fazla birkaç puan iyi; anında ön izleme önceliği geçemiyor. Hangisi çıkarsa o yazılır.
- **B1–B3. Ana sınama takımı** (gpt2-medium · İngilizce sayı uyumu; 5 tohum). B1: korumasız düzeltmede yayılma (−J kardeş) en az 0,8 ve alt sınırı en az 0,5 ise "doğrulandı", değilse "doğrulanmadı". B2: korumanın kendi biçimindeki etkisinin (plaseboya göre) alt sınırı sıfırın üstünde ise "doğrulandı". B3: taşmanın (bir kardeşi korumanın öbür kardeşlere etkisi) üst sınırı, kendi etkisinin alt sınırının altında ise "doğrulandı" ("koruma yereldir"). (Geliştirme, gpt2 ve gpt2-large: yayılma 1,00; kendi etkisi 0,85 ve 0,83; taşma 0,05 ve 0,12.) Karşıtlığa yalnız düzeltmesi tutan tohumlar girer (takım raporunun kuralı: doğrulama kümesinde, dokunulan biçimde, özgün J'nin en az 0,85 katı kadar ters yönde); üçten az tohum kalırsa aralık verilemez ve hüküm "ölçülemedi" olur; kullanılan tohum sayısı yazılır. Cetvel geçmezse (takımın ayar denetimi) karşıtlık hesaplanmaz ve hüküm yine "ölçülemedi" olur.

Hiçbir hipotezde hücre, tohum ya da model sonuca bakılarak çıkarılmaz (bölüm 9).

## 3. Birincil ve ikincil ölçütler

- **Birincil:** D3 ve D4. İkisi birlikte projenin sorusuna cevap verir: yayılmayı hem kuralın türü hem dil belirliyor mu? "İkisi de doğrulandı" cümlesi ancak ikisi de tek tek "doğrulandı" ise kurulur. Biri ya da ikisi tutmazsa hangisinin tutmadığı aynı açıklıkla yazılır.
- **İkincil:** D1, D2, D5, D6, D7, D9, B1–B3 ve öngörü hipotezleri (D8a, D8b).
- **İkinci birim:** D3 ve D4 ayrıca J kaybı biriminde verilir: (özgün J − o andaki J) / özgün J. İki birim farklı sonuç verirse (birinde aralık sıfırın üstünde, öbüründe değil; ya da farkın işareti ters) o hipotezin yanına "birime bağlı" yazılır; hüküm birincil birime göre kalır. D5'te iki kuralın özgün yanlış oranı çok farklı olduğundan J kaybı da yanında verilir (yalnız bilgi; hükme girmez).
- Bu kurallar biçimsel bir anlamlılık sınaması değildir; önceden yazılmış karar kurallarıdır. Birden çok hipotez olduğu için çoklu sınama düzeltmesi yapılmaz; onun yerine birincil hipotezler ikiyle sınırlanmıştır ve bütün hükümler, tutanlar da tutmayanlar da, aynı tabloda verilir.

## 4. Modeller, görevler, dokunulan biçim ve kardeşler

Beş modelin hiçbiri bu projenin hiçbir aşamasında (pilot, sınama takımı, harita, doz–yanıt, dört göz) çalıştırılmadı; Qwen2.5 ailesinden bugüne kadar hiçbir modelin hiçbir dosyası indirilmedi. Tek istisna yukarıda yazılıdır: salamandra-2b'nin kelime bölücüsü (ağırlıkları değil).

| Model | Parametre | Aile | Lisans | Hücreler | Açık kayıttaki sürüm |
|---|---|---|---|---|---|
| `Qwen/Qwen2.5-0.5B` | 0,49 milyar | Qwen2.5 | Apache-2.0 | E1, E2, E3 | `060db6499f` |
| `Qwen/Qwen2.5-1.5B` | 1,54 milyar | Qwen2.5 | Apache-2.0 | E1, E2, E3, T1, T2 | `8faed761d4` |
| `BSC-LT/salamandra-2b` | 2,25 milyar | salamandra | Apache-2.0 | E1, E2, E3 | `f3a6092c93` |
| `Qwen/Qwen3-4B-Base` | 4,02 milyar | Qwen3 (geliştirmede küçük boyları kullanıldı; bu boy kullanılmadı) | Apache-2.0 | E1, E2, E3 | `906bfd4b4d` |
| `openai-community/gpt2-medium` | 0,38 milyar | gpt2 (geliştirmede öbür boyları kullanıldı; bu boy kullanılmadı) | MIT | G1 ve ana sınama takımı | `6dcaa7a952` |

Toplam 15 doz–yanıt hücresi ve bir sınama takımı hücresi. Dokunulan biçim her kuralda kodun olağan biçimidir (geliştirmedekiyle aynı): İngilizce sayı uyumunda *are / is*, İspanyolca sayı uyumunda *son / es*, İspanyolca cinsiyet uyumunda "nuevo / nueva" biçimi, Türkçe ünlü uyumunda çoğul eki, Macarca ünlü uyumunda -ban/-ben eki. Kardeşler, aynı kuralın koddaki öbür biçimleridir.

**Giriş koşulu ve geçemeyenler.** Bir modelin bir kuralı bilip bilmediği önceden ölçülmedi (ağırlıklar hiç yüklenmedi); deneyin içinde ölçülür. Özgün model düzeltilen biçimde kuralı bilmiyorsa (J < 0,5) o hücre tablolara girmez ve "giriş koşulunu geçemedi" diye adıyla yazılır. Bir bakılan kuralı bilmiyorsa yalnız o grup düşer; hücre kalır. Yerine başka model ya da kural konmaz. Bir model açılamazsa ya da düzeltilecek kuralın cümleleri o modelin kelime bölücüsüyle kurulamazsa hücre birinci evrede kayıt bırakmaz; araca nedeniyle bildirilir (`araclar/resmi_deney.py kosamadi`; bildirim ikinci evreden önce depoya girer), ikinci evrede koşmaz ve "koşamadı" diye yazılır. Kod değiştirilerek yeniden denenmez. Bakılan bir kuralın cümleleri kurulamazsa yalnız o panel düşer.

**salamandra-2b için bilinen sonuç.** Bu modelin kelime bölücüsüyle Türkçe ünlü uyumu cümleleri büyük olasılıkla kurulamayacak (yukarıdaki 25 Aralık bakışı). O zaman E1 ve E3 hücreleri kalan ilgisiz kuralla (İspanyolca cinsiyet; İngilizce sayı) değerlendirilir; E2 hücresinde başka dilin ilgisiz kuralı kalmaz ve o hücre D4'e giremez. Hücre tanımı yine de öbür modellerle aynı tutulur; panelin kurulup kurulmadığı kayıtta görülür.

**Model sürümü.** Her koşunun kaydı modelin açık kayıttaki sürümünü yazar; tablodaki sürümle karşılaştırılır, farklıysa `resmi/sapmalar.md` dosyasına yazılır.

## 4d. Doz–yanıt deneyi ve ön izleme (kullanacaksan)

- **Tohum:** hücre başına 3 (100–102). Yön: yalnız ters öğretme. Onarım hücresi, koruması kapalı denetim hücresi ve sağlamlık hücresi yok.
- **Duraklar:** silinme anı, en kötü an, hedef anı ve son raporlanır; birincil durak en kötü andır. "En kötü an" kodun kuralıyla hesaplanır (adım öbür tohumlardan, değer o tohumdan; eşitlikte en erken tepe).
- **"Yolda bozulup sonda geri geldi"** demenin ölçütü D6'dadır (en az 3 puan).
- **Ön izleme:** iki katman da kaydedilir (tek adım; kısa prova, doz 0,75). Öngörü sayılan sayı: silinme anındaki yanlış oranı artışı. Karşılaştırma tabanı ("öncelik") geliştirme hücrelerinden hesaplanır (`results/dev/k7_doz_tam`; aynı tür grubun ortalaması; o türden grup geliştirmede yoksa bütün grupların ortalaması). Ayar eğrisi ve seçim kaydı geliştirmede dondurulmuş hâliyle kullanılır. Ön izlemenin okuma dozuna varamadığı hücre o kaynağın sınamasına girmez ve sayısı yazılır.
- **Öngörülerin sırası:** birinci evrede bütün hücrelerin öngörüleri hesaplanır ve depoya kaydedilir; ikinci evre (gerçek düzeltmeler) ondan sonra başlar (araç, kayıt olmadan ikinci evreyi açmaz). Kanıt: `analysis/kilit_denetim.py` (öngörü dizileri kayıttakiyle birebir aynı mı; o kayıttaki dosyada düzeltme sonucu var mı).
- **Dört göz:** gözler ve karşılaştırmalar `analysis/k9_tablo.py` içindeki gibidir. Ana iddia D3 ve D4'tür; "hangisi büyük" karşılaştırması (aynı tür · başka dil − başka tür · aynı dil) yalnız yan yana verilir, hüküm bağlanmaz. Yön D5 ile hipotezdir; kural çifti dökümü ve "bir aile dışarıda" tabloları keşif sayılır.
- **Hedefe varamayan hücre ya da tohum** tabloda kalır ve belirtilir; dışlanmaz (silinme anına hiç varamayan hücre için bölüm 2, "Tabloya girmeyen hücre").
- **Sıradan metindeki değişim** yol boyunca kaydedilir; hipotez bağlanmaz (keşif).

## 5. Dondurulan ayarlar

- **Kod:** deney kodu geliştirmedekiyle aynıdır (kod özeti `47f1bc9bd64fea14`; `nester/`, `experiments/k7_doz.py`). Kilitli dosyalar: `araclar/resmi_deney.py::LOCKED`.
- **Tarif:** olağan tarif (`lora`): uyarlayıcı rütbesi 4, MLP çıkışlarında; Adam, öğrenme hızı 0,001; 160 adım; metin koruması açık. Düzeltmenin "tuttuğu": dokunulan biçimde J ≤ −0,9 (hedef).
- **Duyarlık ve kip:** 32 bit; katı belirli kip (`belirli = true`).
- **Donanım:** Colab A100 (40 GB). Küçük modellerin hücreleri üçer üçer yan yana, salamandra-2b ikişer, Qwen3-4B tek başına koşar (geliştirmede yan yana koşunun ve kart türünün sayıyı oynatmadığı ölçüldü: `results/dev/k9_esdeger`, `results/dev/k7_doz_donanim`). A100 verilmezse beklenir ve yeniden denenir; başka kartta koşulmaz.
- **Ana sınama takımı:** `core` takımı; 5 tohum (100–104); koruma örneği sayısı 16 (takımın olağanı).
- **Sıra:** her iki evrede de önce Qwen2.5-0.5B, Qwen2.5-1.5B ve gpt2-medium hücreleri, sonra salamandra-2b, en son Qwen3-4B.

## 6. Kör sınama kelimeleri

- **Kura kaynağı:** drand açık rastgelelik ağının ana zinciri (zincir özeti `8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce`; 30 saniyede bir tur). Kullanılacak tur: **6765006** (yayın anı 27 Aralık 2026, 14:20:00 UTC = 17:20 Türkiye saati). Değer, o turun `randomness` alanıdır (64 onaltılık hane); `https://api.drand.sh/public/6765006` adresinden herkes okuyabilir ve imzasını doğrulayabilir.
- Bu tur, kilit etiketi depoya gönderildikten **sonra** yayımlanır; değeri önceden kimse bilemez. Etiket o andan önce gönderilemezse tur numarası kilitten önce ileri alınır ve bu satır ona göre düzeltilir (kilitten sonra değişmez).
- Kelimelerin tohumu, etiketin depo kaydı ile bu değerden türetilir (`araclar/resmi_deney.py::seed_of`); bütün hücreler aynı tohumu kullanır. Cümle sayıları kodun olağanıdır (kardeş paneli 400, başka kural panelleri 200 cümle).

## 7. İstatistik planı

- **Örneklem birimi:** hücre (model × düzeltilen kural); hücre değeri üç tohumun ortalamasıdır. Aileler azdır (Qwen2.5, salamandra, Qwen3, gpt2); aile-küme aralıkları yalnız bilgi için verilir, hükme girmez.
- **Aralıklar:** yüzde 95, küme özyüklemesi (hücreler küme; 10.000 yeniden örnekleme; tohumlu). Ana sınama takımında tohum ortalamaları üzerinden t aralığı (takımın raporu).
- **Aralığın sınırı:** küme sayısı azdır (hipotez başına 3–8 hücre). Az kümeyle özyükleme aralığı olması gerekenden dar çıkar; "yüzde 95" burada kaba bir addır. D4'ün hücreleri model başına iki tanedir ve ayrı küme sayılır; bu da aralığı daraltır. Bu yüzden hiçbir hüküm yalnız aralığa bağlanmadı: her birinde hücre sayımı da tutmalıdır.
- **Hükümler:** bölüm 2'deki sayım ve aralık kuralları; `analysis/on_kayit_karar.py` uygular ve `results/bench-confirm/karar.md` dosyasına yazar. Sabitleri: 10 puan, 3 puan, en az 2 hücre (birincil hipotezlerde en az 3), üçte iki ve üçte bir, beşte dört (D1), 0,8 ve 0,5 (B1).
- **Denetimler:** tablolar ayrı bir kodla ham kayıtlardan yeniden hesaplanır (`analysis/capraz_denetim.py`); tek sayı farklıysa sonuç yazılmadan önce nedeni bulunur ve `resmi/sapmalar.md` dosyasına yazılır. Zincir bütün ham dizi dosyalarını sonlu olmayan sayı (NaN, sonsuz) için tarar; bulduğu dosyaları adıyla yazar (`_zincir.md`). Ana sınama takımında eksik iş kalmışsa zincir durur.
- **Ara bakış:** birinci evrenin öngörüleri ikinci evreden önce görülür (tasarım gereği; depoya kaydedilir). İkinci evre bitmeden çözümleme zinciri çalıştırılmaz; yarım veriyle hüküm yazılmaz (tek istisna: bölüm 9'daki birim kuralı).

## 8. Keşif amaçlı sayılacaklar

Aşağıdakiler raporlanır ama hüküm bağlanmaz (D6 ve D8'de kullanılanlar dışında): sondaki ve silinme anındaki değerler; gerçek kelimeli gruplar; "hangisi büyük" karşılaştırması; kural çifti kural çifti döküm; bir aile dışarıda bırakılınca farklar; aile-küme aralıkları; model büyüklüğüyle ilişki; uyarı olarak öngörü (10 puanlık eşik) ve sondaki durumun öngörüsü; sıradan metindeki değişim; duraklara kaçıncı adımda varıldığı.

## 9. Bilinen riskler ve yedek kararlar

- **Bir model açılmaz, bir kural kurulamaz ya da giriş koşulu geçilmez:** bölüm 4'teki gibi yazılır; yerine başkası konmaz. Geçerli hücre sayısı bir hipotezin en az sayısının altına düşerse hükmü "ölçülemedi" olur.
- **Hesaplama birimi:** hesapta 32,5 birim var; tahmini harcama 26–28 birim. Qwen3-4B'nin ikinci evresi (üç hücre), başlayacağı anda hesapta en az 8 birim varsa koşar. Yoksa şu sıra izlenir ve hiçbir adımı sonuçlara bakılarak değiştirilmez: (1) o andaki birim sayısı `resmi/sapmalar.md` dosyasına yazılır; o üç hücre yalnız öngörüyle kalır. (2) Hükümler "Qwen3-4B'siz" adıyla yazılır ve depoya kaydedilir. (3) Birim eklenince o üç hücre **aynı kilitle, aynı komutlarla** tamamlanır; tamamlama, ilk hükümler ne çıkmış olursa olsun yapılır. (4) Başlık hükmü 15 hücreli olandır; iki hüküm ayrışırsa ikisi de aynı yerde, yan yana verilir.
- **Makine kapanır ya da bağlantı kopar:** hiçbir sonuç silinmez; koşu kaldığı tohumdan sürer; olay `resmi/sapmalar.md` dosyasına yazılır. Kod ve komut değişmediği sürece bu bir sapma sayılmaz.
- **Kilitli kodda hata çıkar:** neden ve düzeltme `resmi/sapmalar.md` dosyasına yazılır ve yeni etiket atılır (`on-kayit-2`). Kelimeler için, o etiketten sonra yayımlanacak yeni bir kura turu ilan edilir (eski değer artık bilindiği için kullanılmaz); etkilenen hücreler ayrı bir klasöre yeniden koşulur. Eski kayıtlar silinmez; iki sonuç da verilir.
- **Kilidin zamanı:** etiketin kura anından önce depoya gönderildiğinin kanıtı GitHub'daki gönderme zamanıdır; `resmi/README.md` dosyasına yazılır.
- **Bir hücrede düzeltme hedefe varmaz:** hücre tabloda kalır ve belirtilir.
- **Bilinen sınırlar (sonuç ne çıkarsa çıksın yazılır):** iki dil çifti (İngilizce–İspanyolca, Türkçe–Macarca) ve iki kural türü çifti; yalnız ters öğretme; tek tarif; hücre başına üç tohum; dört aileden ikisi geliştirmedeki ailelerin yeni boylarıdır; ünlü uyumu tek modelde sınanır; D3 yalnız İngilizce → İspanyolca yönünde sınanır; D4'ün E2 ayağı tek bir kural çiftine dayanır ve orada dil, kural ailesiyle karışıktır (İspanyolca cinsiyet ile Türkçe ünlü uyumu karşılaştırılır); D5 özgün yanlış oranı çok farklı iki kuralı karşılaştırır; uydurma kelimeleri ana dili konuşan biri denetlemedi; yön farkının nedeni sınanmaz. Tasarım, yürütme ve okuma aynı elden çıkmıştır; deneyi bağımsız bir kişi yinelemedi.
