# Teknik notlar

Kodun haritası, uyduğum kod ölçütleri ve çalışma boyunca çıkardığım dersler. Buradaki derslerin çoğu, yaptığım ya da son anda fark ettiğim bir hatadan geliyor; aynı işi yeniden yapacak biri için yazdım.

## 1. Kod haritası

**Kitaplık (`nester/`)**

| Dosya | Ne yapar |
|---|---|
| `rules.py`, `phonology.py`, `data.py`, `lexicon.py` | Altı kural, uydurma kelime üreteci, ikizler, bağlam sınaması; gerçek kelimeler ve istisnalar |
| `model.py`, `baselines.py` | Model katmanı (özellik, düzenleme, puanlama, metin etkisi); LoRA, koruma maskeleri |
| `geometry.py`, `stats.py` | Ayna, silme, koruma formülleri (numpy); istatistik |
| `text.py`, `prng.py`, `energy.py`, `manifest.py` | Vikipedi cümleleri; tohumlu üreteç ve kör tohum; enerji ölçümü; her kaydın bildirimi |
| `bench/` | SpreadBench: görevler, ölçüm, yöntemler, koşucu, rapor (`09_spreadbench.md`) |
| `tool/` | NEŞTER aracı (`10_tool.md`): `teshis.py` hangi kural bozuk, `ongoru.py` sonucu düzeltmeden önce söyler (tablosu `ongoru_tablosu.npz`), `duzeltme.py` korumalı düzeltme, `akis.py` öngör → karar ver → düzelt → doğrula, `olcum.py` gruplar ve ölçüler, `enerji.py` evre evre joule, `yukle.py` modeli açar, `rapor.py` sayfa ve tablo |

**Deneyler (`experiments/`)**: `k7_doz.py` doz–yanıt deneyi (ön izleme, kısa prova, gerçek düzeltmenin yolu; öngörü ve yol ayrı evrelerdir), `k3_harita.py` harita deneyi (yalnız eğitimin sonu), `k12_cok_dilli_koruma.py` önleme denemeleri, `k13_arac_gelistirme.py` ve `k13_teshis.py` aracın geliştirilmesi, `k14_arac_sinamasi.py` aracın ön kayıtlı sınaması; sıralı döküm `experiments/README.md`.

**Çözümleme (`analysis/`)**

| Betik | Ne yapar |
|---|---|
| `doz.py` | Doz–yanıt çözümlemesi: duraklar, grup türüne göre yol, silinme anı öngörüsü ve becerisi, kilitli sınama (`kilitli`), tarif karşılaştırması (`karsilastir`), onarım özeti (`onarim`) |
| `k9_tablo.py`, `fig_k9.py` | Dört göz: kuralın türü × dil; gözler, karşılaştırmalar, bir aile dışarıda |
| `k7_ozet.py` | Geliştirmenin başlık sayıları tek sayfada; `yenile` bütün zinciri sırayla çalıştırır |
| `on_kayit_karar.py` | Ön kayıttaki hipotezlerin hükmü, önceden yazılmış kuralla |
| `capraz_denetim.py` | Aynı sayıların, `doz.py` ve `k9_tablo.py`'den hiçbir şey kullanmayan ayrı bir kodla yeniden hesabı; tek sayı farklıysa zincir durur |
| `kilit_denetim.py`, `kosul_denetim.py`, `kural_sinamasi.py` | Kilitli sınamanın bütünlüğü; kayıtların ön kayıttaki koşullarla karşılaştırılması; karar kuralının benzetimle sınanması |
| `harita.py`, `beceri.py`, `kapsam.py`, `eksik.py`, `esdeger.py`, `gorev_esdeger.py` | Harita özeti; öngörünün basit kurallara karşı sınanması; hangi model hangi kuralı biliyor; eksik ve taşmış kayıt; iki koşunun eşdeğerliği |
| `radar.py`, `predict.py`, `explore.py` | Eğitimden önce öngörü denemeleri (keşif) |
| `k12_koruma.py` | Önleme denemelerinin okunması |
| `k13_ongoru.py`, `k13_koruma.py`, `k13_onarim.py`, `k13_ozet.py`, `k13_secim.py`, `fig_k13.py` | Aracın geliştirilmesi: öngörücünün tablosu ve sınaması, koruma tariflerinin karşılaştırması, onarım, başlık sayıları, biçim seçimi, görseller |
| `veri_kumesi.py` | Yayımlanan veri kümesinin tabloları; cümleler tohumdan yeniden kurulur, her yanlış oranı ham puanlardan hesaplanıp kayıtla karşılaştırılır |
| `arac_karar.py`, `arac_capraz.py`, `arac_ek.py`, `arac_taban.py`, `fig_arac.py` | Aracın sınaması: hükümler (kilitli kurallarla), aynı sayıların ham puanlardan ayrı bir kodla yeniden hesabı, model model döküm (betimleyici), öngörünün daha güçlü basit tahminlerle karşılaştırılması (betimleyici), görseller |
| `bench_tablo.py`, `figures.py`, `fig_doz.py`, `fig_harita.py`, `fig_shield.py`, `tablo.py` | Tablolar ve görseller; ortak biçim `gorsel_stil.py`, ortak yazılar `gorsel_notu.py`, model boyları `model_boyu.py`, sayfa düzeni `sayfa_duzeni.py` |

**Araçlar (`tools/`)**

| Araç | Ne yapar |
|---|---|
| `resmi_deney.py`, `resmi_kosu.py`, `resmi_sonuc.py` | Doğrulayıcı deneyin kapısı (denetle, kilitle, başlat, eğit); koşu yardımcısı; koşudan sonraki bütün çözümleme |
| `kilit_kaydi.py` | Kilitlenen dosyaların ve önceden kaydedilen öngörülerin özeti; bugünkü klasörü kayıtla karşılaştırır |
| `colab.py` | Colab makinesi: başlat, yükle, sıraya koy, indir, bekle, kapat |
| `arac_sinamasi.py`, `arac_denetim.py` | Aracın sınamasını yürütür: hücreleri kuralla seçer, kilitler ve bağımsız zaman damgası alır, kurayı okur, komutları yazar; sonradan denetler |
| `denetim.py` | İlk sürüm yan etki aracı: doz–yanıt kayıtlarının raporu (`10_tool.md`, son bölüm) |
| `hat_provasi.py`, `ekran_karti_provasi.py`, `kart_denetimi.py` | Resmî hattın mekanik provası; ekran kartında kısa prova; kart değişince denetim |
| `durum.py`, `belge_denetimi.py`, `sayi_denetimi.py`, `sonuc_dizini.py`, `model_arsivi.py` | Projenin durumu; belgelerdeki yollar ve sayılar; sonuç dizini; model arşivi |
| `anlatim_gorselleri.py`, `anlatim_sonuc.py`, `anlatim_sayfa.py`, `sonuc_gezgini.py` | Anlatımın görselleri, hüküm tablosu ve sayfası; sonuç gezgini |
| `yayin.py` | Yayın klasörlerini kurar (GitHub kopyası, Hugging Face'teki dört depo) ve içlerinde kişisel bilgi, anahtar, büyük dosya arar; kaynaklar `publishing/` içinde |
| `power/` | Uzun koşularda bilgisayarın uyku düzeni |

`guide/video/`: tanıtım filmi. Metin, kayıtlardan okunan sayılar, seslendirme, zaman planı, 3B ve 2B çizim, müzik ve birleştirme; nasıl kurulduğu kendi README dosyasında. Filmde söylenen sayıları `tests/test_video.py` kayıtlarla karşılaştırır.

## 2. Kod ölçütleri

- Python 3.12, tip ipuçları, kısa belge dizgileri. Tanımlayıcılar İngilizce, belgeler ve yorumlar Türkçe.
- Her modülün testi vardır. Model gerektiren testler küçük, rastgele ağırlıklı bir modelde çalışır; ağ erişimi istemez.
- Matematik `geometry.py` içinde numpy ile durur; torch tarafı onu çağırır ya da aynı formülü uygular ve sonucu numpy sürümüyle karşılaştıran bir test taşır.
- Rastgelelik her zaman açık tohumludur.
- Her deney betiği parça parça kaydeder (kesilirse kaldığı yerden sürer) ve çıktının yanına bildirimini yazar: kod özeti, kitaplık sürümleri, donanım, duyarlık, model ve veri özetleri, tohum, başlangıç ve bitiş zamanı.
- Enerji: sürücünün enerji sayacı varsa o, yoksa güç örneklerinin integrali; ikisi de varsa ikisi de kaydedilir. Boşta güç ayrı ölçülür. Ölçüm en az 20 saniye sürer.

## 3. Modeller ve sayısal duyarlık

- Mac'in grafik işlemcisi (MPS) 64 bit kayan noktayı desteklemez: istatistikler önce işlemciye taşınır, sonra `double()` yapılır.
- transformers 5.x'te bellek alanı `cache` oldu; `past_key_values` eskidi.
- Çıkış katmanı bütün konumlarda çalıştırılmamalı: büyük sözlüklerde bellek dolar. Yalnız gereken konumlar seçilir.
- Türkçe GPT-2'de çıkış matrisi giriş gömme matrisiyle aynı bellektedir: çıkışa yazmadan önce ayırmak gerekir. Aynı nedenle, 16 bitlik oturumlarda parametre sayımı bu matrisi iki kez sayar; tablolarda yayımlanan boyu kullanıyorum (`analysis/model_boyu.py`).
- Qwen'de MLP çıkışının sabit terimi yoktur: regresyon kesişimsiz kurulur. Kesişimli kurup sabiti atmak yazmayı bozdu (pilot 2).
- Dörtlü eklerin adayları (ör. "lı") Türkçe GPT-2'de tek belirteç değildir; dizi puanlama gerekir. Kelime bölücü, ünlüyle biten gövdenin son ünlüsünü eke katabilir (Fince -ssa böyle kurulamadı); eki ünsüzden sonra getiren bir biçim seçtim.
- Kancalar, blok çıktısının demet (tuple) olabileceğini hesaba katmalıdır.
- 16 bitte tek bir puan taşarsa (NaN) eşik hesaplanamaz ve J yanlışlıkla 0 görünür. J'nin tam 0,00 çıktığı hücreye güvenmemek gerekir; `analysis/eksik.py` NaN de arar, o hücre 32 bitte koşulur.
- Grafik işlemcide eğitim olağan kipte birebir tekrarlanmaz: aynı kod ve tohumla tek işin J'si 0,1–0,17 oynadı (`results/dev/k6_repeatability`). Birebir tekrar için `NESTER_BELIRLI=1 CUBLAS_WORKSPACE_CONFIG=:4096:8` (katı belirli kip) gerekir; bu kip ayrı makinelerde de birebir aynı sayıyı verdi (2.593.266 sayı, fark 0; `results/dev/k7_dose_long/_esdeger_tam_uzun.json`). PyTorch'un "yalnız uyarı" kipi yetmez.
- "Denendi" demek için hangi yöntem, hangi kip, hangi duyarlık ve hangi kart birleşiminin gerçekten koştuğunu kayıtlardan saymak gerekir. Sınama takımının ayar yöntemlerinin ekran kartında belirli kipte hiç koşmadığını böyle fark ettim ve doğrulayıcı deneyden önce kısa bir provayla kapattım (`tools/ekran_karti_provasi.py`).
- Sarmalayıcı çıkış katmanını doğrudan çağırdığı için, mimarinin o katmandan sonra yaptığı işlem kaybolabilir: Granite puanları sabit bir sayıya böler, Gemma yumuşak bir tavana bastırır. Her yeni mimari, minik ve rastgele ağırlıklı bir kopyasında modelin kendi çıktısıyla karşılaştırılır (`tests/test_arac_mimari.py`).
- Yeni modellerin çoğu görüntü de okur (Gemma 4, Ministral 3, Qwen3.5). Karta yalnız metin kısmı alınır; kaydederken modelin bütünü ve özgün çıkış katmanı yazılır.
- Bir sınama modelinin karta sığıp sığmadığı, gerçek ağırlıklarına dokunmadan, aynı boyda rastgele ağırlıklarla ölçülebilir; ön kayıttan önce yapılacak tek güvenli deneme budur.
- 16 bitte taşma ölçümden önce, eğitimin içinde de belirebilir ve başka bir hata kılığına girebilir: Qwen3.5'te sayı olmayan değer, koruma cümlesi seçen adımda "ağırlıklar sonlu olmalı" diye göründü (`preregistration/tool/sapmalar.md`, Not 2). Kayıp her adımda sonlu mu diye bakılmalı, üst duyarlığa geçiş ona bağlanmalıdır.
- Yakalanan bir hata, hata izi üzerinden modeli bellekte tutar: yeni modeli `except` bloğunun içinde açmak iki modeli yan yana koyar. Önce bloktan çıkılır, sonra bellek boşaltılır.
- "Bu model bu dili bilmez" denmemeli, ölçülmeli: yalnız İngilizce görevlerde kullandığım modeller (SmolLM2-1.7B, OLMo) uydurma kelimelerde Türkçe ve Macarca ünlü uyumunu uyguluyor (`results/dev/k5_coverage/kapsam.md`).

## 4. Colab ve uzun koşular

- Aynı anda tek komut kanalı var: uzun iş ayrı süreç olarak başlatılıp günlüğü okunur. İki büyük model yan yana belleği doldurur; T4'te mGPT 32 bitte tek başına koşmalı.
- İkinci bir kuyruk açılmaz: iki süreç aynı hücreye girerse aynı işler iki kez yapılır. Sıranın sonuna komut eklemek (`ekle`) güvenlidir; eklemeden sonra sıranın boyu uzaktan sayılmalıdır.
- Bilgisayar uyursa bekçi durur ve makine, inmemiş sonuçlarla birlikte kapanabilir. Yeni makinede önce eldeki sonuçlar yüklenir; koşucu yarım hücreyi kaldığı tohumdan sürdürür. Koşu günlüğü makine numarasıyla saklanır; yeni makinenin günlüğü eskisinin üstüne yazar.
- Bellek hatasıyla silinen işin yeniden kuyrukta olduğu varsayılmaz; her turdan sonra `python analysis/eksik.py results/bench-dev` çalıştırılır.
- Colab bu hesaba aynı anda tek makine veriyor: büyük kart aramak için küçük kartı kapatmak gerekir.
- Enerji ancak kartta tek iş koşarken okunur; yan yana koşan iki iş aynı sayaca yazar.
- Kart verilmeyebilir ("HTTP 503"); bu bir sapma nedeni değildir. `colab.py bekle` kart verilene dek dener, kartın adını denetler ve başına geçen olmazsa makineyi kapatan bekçiyi kurar. Tarayıcı arayüzü ise kart yoksa sessizce başka karta bağlanır; kartın adı makineden okunmalıdır (`nvidia-smi`).
- Kart "aynı ad, başka bellek" de olabilir: Colab, A100 isteğine 80 GB'lık türünü verdi. Ön kayıt belleği de yazıyorsa bu bir sapmadır.
- Ekran kartının türü sonucu oynatmadı: T4'te koşmuş iki hücre A100'de yeniden koşulunca duraklar en çok 0,04 puan ayrıştı (`results/dev/k7_dose_hardware`); A100'ün 40 ve 80 GB'lık türleri birebir aynı sayıyı verdi (`results/dev/k10_gpu_check_a100_80gb`).
- A100 tek işte %33–62 dolu; hız yan yana koşturmaktan gelir. Yan yana koşan bir hücre tek başına yinelenince 1.822.320 sayıda birebir aynı çıktı (`results/dev/k9_equivalence`).
- Koşu yardımcısı geçici bir bağlantı hatasıyla durabilir. Kalan komutlar başlatma kaydından aynen alınır: `python tools/resmi_kosu.py evre2 --kim otomatik --surdur N`.
- Süre kanıt değildir: aynı deneyin süresi Mac'te koşudan koşuya %20–30 oynuyor. Enerji Colab'da, joule olarak ölçülür.
- `pgrep -f` ile süreç sayan bir bekçi kendi komut satırını da sayabilir. Desen `[r]esmi_kosu.py` biçiminde yazılmalı ve kurulduktan sonra saydığı süreç sayısı bir kez okunmalıdır.

## 5. Ölçüm ve çözümleme

- **Yalnız sona bakmamak gerekir.** Bir grup düzeltmenin ortasında bozulup sonda toparlanabilir; yalnız son adımda ölçen bunu görmez.
- **Aynı adım sayısı aynı doz demek değildir.** Harita hücrelerinde dokunulan biçimin son dozu hücreden hücreye 5,6 kat değişiyordu (`results/dev/k5_map/beceri.md`). Karşılaştırma aynı dozda ya da aynı durakta yapılır.
- **Bir öngörü "tuttu" demeden önce en basit tahminlerle karşılaştırılmalıdır.** Modele hiç bakmayan "kural türü benzerse uyar" kuralı, ilk ön bakışımın uyarısından daha doğru çıktı.
- **Ham gradyan yönü, eniyileyicinin gittiği yön değildir.** Gradyan yönünde yürütülen ön bakış ilgisiz dildeki hareketi fazla gösterdi; gerçek düzeltmenin ilk adımı (LoRA + Adam) alınıp ölçeği büyütülünce paylar tuttu. Ön izleme yalnız silinme anına kadar geçerlidir.
- **En büyüğü seçmek gürültüyü de seçer.** "En kötü an" tohum-dışı kestirilir (adım diğer tohumlardan, değer o tohumdan); tür ortalamaları 0,6–6,5 puan düştü.
- **Eşitlikte seçim kuralı yazılmalıdır.** Tepe birden çok adımda aynıysa hangisinin alınacağını yuvarlama belirliyordu (1.092 seçimin 221'inde eşitlik vardı). Kural artık kesin: 1e-9 payla en erken tepe; iki kodda da aynı.
- **Yanlış oranı taban orana duyarlıdır, J değildir.** Gözleri karşılaştırırken ikinci birim olarak J kaybını da veriyorum.
- **Bütün modellerde görülen bir ilişki aile aile denetlenmelidir.** Geometri ile koruma arasındaki ilişki (−0,59) aile içinde kayboldu. Dört gözde her aile sırayla çıkarılıp yeniden hesaplanır.
- **Ayar seçimi kayda geçmelidir.** Bir okuma kipi 7 hücrede en iyi göründü, yeni hücreler gelince basit ortalamadan kötü çıktı. Ayarın elde kaç hücre varken seçildiği yazılır; sonradan gelen hücreler ayrı raporlanır.
- **Taban çizgisi de sabitlenmelidir.** Modele bakmayan ortalama, hücre eklendikçe güçleniyor (7,7 → 7,3 puan); hangi hücrelerle hesaplandığı kayda yazılır, koşusu süren hücre alınmaz.
- **Kilitler birleştirilip tek sayı verilmez.** İki kilit birleşince kısa prova "ayırt edilebilir" görünüyordu (2,0 [0,4; 4,0]); bu, ilk kilidin sonucunu taşıyor. Sonuçlar kilit kilit ve model model verilir.
- **Tarif değişince öngörünün tuttuğu varsayılmaz.** Ön izleme metin korumasını göremiyor; her tarifin öngörüsü kendi gerçekleşeniyle karşılaştırılır.
- **Sağlamlık denetimi etkinin büyük olduğu modelde yapılmalıdır.** İlk denetimlerim, diller arası etkinin küçük olduğu turkish-gpt2'deydi; sonra Qwen3-0.6B ve mGPT'de yineledim. Kelime örneğine ve tohum sayısına duyarlılığı ancak orada gördüm.
- **Sıradan metindeki KL ölçümü pahalıdır** (sözlük boyunda dağılımlar); yol boyunca seçilmiş adımlarda ölçülür. KL 5–15. adımlarda tepe yapıp sonda 12–493 kat küçülüyor.
- **Kuralla ilgisiz çiftler de oynar:** ortalama 1 logit kayıyor, J'leri 0,2 kadar değişiyor. Ayırt edici olan, büyüklük ve tohumlar arası yön tutarlılığıdır. Doğru cevabı olmayan çiftte yanlış oranı verilmez.
- **Kaç tohum gerektiği hesaplanır.** Aracın geliştirme verisinde belirsizlik model ailelerinden geliyordu; ikinci tohum yüzde 95 aralığın yarı genişliğini 3,93'ten 3,90 puana indiriyordu (`results/dev/k13_forecast/sina.md`). Süreyi yeni model ailelerine ayırmak daha çok bilgi verir.
- **Bir özelliğin işe yaradığı varsayılmaz.** Araca "hangi biçimi öğreteyim?" önerisi eklemiştim; denedim, rastgele seçmekten iyi çıkmadı ve çıkardım (`results/dev/k13_selection/secim.md`).
- **Aynı cümlelerden hem öznitelik hem sonuç hesaplanmaz.** Öngörücünün girdileri ile öngördüğü sonuç ayrı cümlelerden gelir; yoksa ortak gürültü beceri gibi görünür.
- **Çözümleme kodunun testi yarım ve eksik verilerle de yazılmalıdır:** yolu olmayan hücre, üyesi olmayan grup, diğer hücrelerdeki bir öngörü kaynağını taşımayan hücre, tek hücreli karşılaştırma. Bu dört durumun her biri bir kez kodu çökertti.
- **Sonuç tablosunu kuran betiğin bağımsız karşılığı olmalıdır.** Bir tanım değişince iki kodda da, kopyalamadan, ayrıca yazılır; sabitlerin aynı olduğunu test denetler. İki hesapta da bulunmayan şey hata değildir; hiçbir şeyin karşılaştırılmaması hatadır.

## 6. Okumak ve yazmak

- **Okuma kuralı sonuç gelmeden yazılır.** Hangi farkın "var" sayılacağı koşu bitmeden nota geçer; karşılaştırma betiği de önceden yazılır. Kural, verisi görülmeden düzeltilebilir; o zaman iki karar da raporlanır.
- **Ara sayı başlık yapılmaz.** 17 hücreyle kısa provanın üstünlüğü 2,5 [0,9; 4,4] puan görünüyordu; 29 hücreyle 1,4 [0,3; 2,6] oldu. Koşu sürerken yazılan sayı "ara durum" diye işaretlenir.
- **İki modelle genelleme yazılmaz.** "Aynı dozda yan etki öğrenme hızından bağımsız" cümlesi iki modelle yazılmıştı; üçüncü model gelince tutmadı.
- **Tek etkenli cümle kurulmaz.** Dört gözde kuralın türünün de dilin de payı çıktı. "Yayılmayı kuralın türü belirler" ya da "dil belirler" demek yanlıştır; ikisi ve ayrılamayan kısım birlikte yazılır.
- **Sızmanın yönü yazılır.** İngilizce düzeltilirken İspanyolca sayı kuralı 62,9 puan, ters yönde 27,0 puan bozuldu.
- **"İlgisiz kural yerinde kalıyor" denmez.** Ortalamada az oynuyor, ama geliştirmede 62 ilgisiz grubun 9'u yolda en az 10 puan bozuldu. "İlgisiz" kaba bir etikettir; göz ortalamasının yanında kural çifti de verilir.
- **"Büyük modelde tutmadı" yerine neyin ayrılamadığı yazılır.** İkinci kilidin 73 grubunun 51'i tek modeldendi: büyüklük, aile ve yönerge ayarı bu veriyle ayrılamıyor. 16 bit ve kart türü, ek denetimlerle elendi.
- **"Görülmemiş model"in neye göre olduğu yazılır.** Kilitli sınamanın modelleri doz–yanıt geliştirme kümesinde yoktu, ama önceki aşamalarda kullanılmıştı.
- **Aynı betik iki tür koşuyu da yazıyorsa sabit etiket yanlış olur.** Koşunun türü klasörden okunur; görsel başlıkları sonuç bildirmez.
- Betiklerin yazdığı metne, içinde "nan" geçen sözcük konmaz ("sınanamaz" gibi): testler sayı taşmasını bu dizgiyle arar.
- Bir belge dosya adı anıyorsa o dosya var olmalı, bir sonuç klasörü varsa dizinde anlatılmalıdır (`belge_denetimi.py`, `sonuc_dizini.py`). Sayı denetimi tek yönlüdür: bir sayının sonuç sayfasında geçmesi, doğru yerde kullanıldığını göstermez.

## 7. Ön kayıt ve kilit

- **Kilitlemeden önce iki şey yapılmalı: baştan sona prova ve bağımsız okuma.** İkisi de gerçek açık buldu. Prova, karar sayfasının tek hücreli bir hipotezde çöktüğünü gösterdi; bağımsız okuma, silinme anına varmayan hücrenin tablodan sessizce düştüğünü yakaladı.
- **Karar kuralı da sonuçtan önce sınanmalıdır.** D4 kuralı, fark yokken yapay kümelerin %10,3'ünde "doğrulandı" dedi. Eşik hücreler arası dağılıma göre küçükse kural gevşektir. Bu benzetimi kilitten sonra yaptığım için kuralı değiştirmedim, yalnız nasıl okunacağını yazdım; yeni bir ön kayıtta bunu kilitten **önce** yapmak gerekir.
- **Zaman damgası git istemez.** Aracın sınamasında kilidin zamanını bağımsız bir damga sunucusu imzalıyor (RFC 3161); sunucuya yalnız dosyanın özeti gidiyor. Damgayı herkes `openssl ts -verify` ile denetleyebilir.
- **Denetim betiği de gerçek kayıtlarla denenmelidir.** Aracın sınamasında kilitlediğim denetim, karşılaştırma koşusu başka kayıttan alınan hücrelerde yanlış uyarı verdi; provadaki kayıtlarla bir kez çalıştırsaydım kilitten önce görürdüm (`preregistration/tool/sapmalar.md`, Not 1).
- **Bir kapı, geçirmemesi gereken en olağan girdiyle sınanmalıdır.** Araç, ön kaydı "150 kelimeden azsa boş" diye denetliyordu; şablonun hiç doldurulmamış kopyası 703 kelimeydi ve geçiyordu.
- **"Hiç kullanılmadı" demeden önce model önbelleğine bakılmalıdır:** yalnız kelime bölücü inmiş olabilir; bu da bir temastır ve ön kayda yazılır.
- **Söz verilen koşul betikle denetlenmelidir.** "Koşullar aynıydı" cümlesi `analysis/kosul_denetim.py` çıktısından gelir.
- Kod özeti `nester/` altındaki dosyaların baytlarından hesaplanır: tek harf değişse özet değişir ve koşucu eski hücrelere yazmayı reddeder. Koşular sürerken `nester/` altına dokunulmamalıdır.
- Koşup koşmayacağına karar verilecek bir hücrenin ölçütü önceden yazılmalı, kararı da çözümlemeden önce kayda geçmelidir.

## 8. Bilgisayar ve kabuk

- zsh'te tırnaksız `$a` kelimelere bölünmez; birden çok argüman taşıyan değişken `${=a}` diye açılır. Eşleşmeyen `*` komutu durdurur.
- Uzun iş oturumdan bağımsız başlatılmalı (`nohup`, `python -u`), kaydını `results/` altına yazan betiğe güvenilmelidir; geçici klasör uygulama kapanınca boşalabilir.
- Ekran kartı belleği başka bir programla doluyken MPS koşuları "Insufficient Memory" ile düşer; prova işlemcide koşulabilir (`tools/hat_provasi.py --islemci`). Aygıt seçimini yamalarken özgün işlevin öznitelikleri korunmalıdır (`functools.wraps`).
- Klasör taşınınca sanal ortam yeniden kurulmalıdır (`make ortam`). Kopyalanan `.venv`, kitaplığı eski klasörden yükler: testler geçer ama yollar eski klasöre bakar. Denetim: `python -c "import nester; print(nester.__file__)"`.
- **Yayımlanacak kopya temiz bir klasörde sınanmalıdır.** Bu bilgisayarda bütün testler geçerken, ağırlıkların olmadığı kopyada `make modeller` hiçbir şey indirmiyordu: komut dosyaların kendisine değil döküme bakıyordu. Sınama yolu: `.venv/`, `.hypothesis/` ve `models/` altındaki model klasörleri dışında her şeyi boş bir klasöre kopyala, `make ortam` ile ortamı kur, testleri orada koş.
- **Denetim başka bir bilgisayarda da aynı şeyi söylemelidir.** Kod özeti `ast.dump` çıktısından hesaplanıyordu; Python 3.13 bu çıktıyı kısaltınca değişmemiş 27 dosya "değişmiş" görünüyordu. Özet artık sürümden bağımsız bir yazımdan hesaplanır (`tools/kilit_kaydi.py::tree_text`); kayıtlı değerler değişmedi. Kök sertifikaların yeri de Mac ile Linux'ta başkadır (`tools/arac_denetim.py::sertifika`).
