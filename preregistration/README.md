# Doğrulayıcı deney

> Aracın ayrı ön kaydı ve sınaması [`arac/`](tool/README.md) klasöründedir. Bu sayfa ilk deneyi anlatır.

Bu klasör, projenin ilk doğrulayıcı deneyinin kayıtlarını tutar: sonuçlardan önce ne beklediğim, hangi sayıya "doğrulandı" diyeceğim, deneyin nasıl koştuğu ve plandan nerede ayrıldığı.

**Durum: tamamlandı (28 Aralık 2026).** Hükümler `results/bench-confirm/karar.md` içindedir: D1–D6 ve D9 doğrulandı; D7 karışık; D8a tuttu; D8b ayırt edilemedi; B1–B3 doğrulandı. D4 hükmü [`sapmalar.md`](sapmalar.md) içindeki Ek 2 notuyla okunur. Sade anlatım: `guide/overview.md`, bölüm 7.6.

## Neden ayrı bir deney

Geliştirme koşularında (`results/dev/`) deneyi kurarken sonuçlara baktım; hangi karşılaştırmanın anlamlı olduğunu orada gördüm. Böyle bir veriyle "kanıtlandı" denemez: insan, baktığı veriye uyan kuralı seçmiş olabilir. Doğrulayıcı deneyde sırayı tersine çevirdim:

1. Önce ne beklediğimi, hangi sayıyla "doğrulandı" diyeceğimi ve tutmazsa ne yazacağımı yazdım: [`on_kayit.md`](on_kayit.md).
2. Bu belgeyi, ayarları ve deney kodunu bir etiketle kilitledim (`on-kayit-1`). Deneyde kullandığım hipotezler, eşikler ve karar kuralları aynı. Deneyden sonra iki betiği düzelttim. Özgün sürümleri ayrı ayrı doğrulanabiliyor ([`kilit_kaydi.md`](kilit_kaydi.md)).
3. Sınama kelimeleri, kilitten **sonra** yayımlanan ve kimsenin seçemeyeceği açık bir rastgele değerden üretildi.
4. Modeller, projenin hiçbir aşamasında kullanılmamış modellerdi.
5. Öngörüler düzeltmelerden önce kaydedildi; düzeltmeler ondan sonra koştu.
6. Hükümleri bir betik verdi (`analysis/on_kayit_karar.py`); o da kilitliydi.

## Dosyalar

| Dosya | Ne |
|---|---|
| [`on_kayit.md`](on_kayit.md) | Ön kayıt: sorular, hipotezler, eşikler, modeller, istatistik planı, riskler |
| [`resmi_deney.toml`](resmi_deney.toml) | Ayarlar: modeller, hücreler, tohum sayıları, kura kaynağı ve (kilitten sonra) kura değeri |
| [`kilit_kaydi.md`](kilit_kaydi.md) | Kilidin kaydı: kilitlenen sürüm, adımların sırası ve zamanı, kilitli dosyaların bugünkü durumu |
| [`sapmalar.md`](sapmalar.md) | Plandan ayrılışlar ve sonuç görülmeden yazılmış ek kurallar |
| [`secenekler.md`](secenekler.md) | Tasarımı yaparken kullandığım menü: hangi hücre ne kadar süre ve birim tutuyor |
| `templates/` | Boş şablonlar (ön kayıt soruları, ayar dosyası, sapma tablosu, deney defteri) |
| `a100_bekleme.log`, `kosu_evre1.log`, `kosu_evre2.log` | Kart beklemenin ve iki evrenin ham günlükleri |
| `../results/bench-confirm/` | Sonuçlar: ham kayıtlar, tablolar, denetimler, `karar.md` (hükümler), `_baslatma.json` (başlatma kaydı: zaman ve komutlar), `_zincir.md` (hangi çözümleme betiği çalıştı) |

## Adımlar

Deney bu adımlarla koştu; komutları otomatik bir yürütücüyle çalıştırdım. Araç, her adımı kimin çalıştırdığını ister ve kayda yazar (`--kim otomatik` ya da `--kim sahip`). Aynı adımlar yeni bir ön kayıt için de kullanılabilir; kilitleme ve öngörülerin kaydı sürüm geçmişi (git) ister.

| # | Adım | Komut |
|---|---|---|
| 1 | Eksik var mı | `python tools/resmi_deney.py denetle` |
| 2 | Kilitle; etiketi gönder | `python tools/resmi_deney.py kilitle --kim otomatik`, sonra aracın yazdığı `git` satırı |
| 3 | Kura anını bekle; değeri ayar dosyasına yaz | `[kura] deger` satırı |
| 4 | Colab makinesini aç | `python tools/colab.py baslat --gpu A100` |
| 5 | Birinci evre: yalnız öngörüler | `python tools/resmi_deney.py baslat --kim otomatik` (komutları yazar; sıraya `tools/colab.py` ile konur) |
| 6 | Sonuçları indir; öngörüleri kaydet | `python tools/colab.py al`, sonra aracın yazdığı `git` satırı |
| 7 | İkinci evre: düzeltmeler | `python tools/resmi_deney.py egit --kim otomatik` (öngörüler kayda geçmediyse açılmaz) |
| 8 | Sonuçları indir, makineyi kapat | `python tools/colab.py nobet --kapat --aralik 180` |
| 9 | Bütün çözümleme, denetimler (kayıtların ön kayıttaki koşullarla üretilip üretilmediği dahil: `kosul_denetim.md`) ve hükümler | `python tools/resmi_sonuc.py` |

5–8. adımlardaki sıraya koyma işini `tools/resmi_kosu.py` yapar (`evre1 --kim otomatik`, öngörüler kaydedildikten sonra `evre2 --kim otomatik`): komutları resmî araçtan alır, ön kayıttaki yan yana düzenle (küçük modeller üçer, salamandra-2b ikişer, Qwen3-4B tek başına) bölük bölük koşturur, süren komut varken kuyruk açmaz ve Qwen3-4B'nin ikinci evresinden önce birim kuralına (en az 8 birim) bakar.

Koşu yarıda kesilirse hiçbir sonuç silinmez: yeni makine açılır, inmiş sonuçlar geri yüklenir (`python tools/colab.py sonuc results/bench-confirm`), kalan komutlar yeniden sıraya konur; biten hücreler atlanır.

## Hazırlık: provalar ve bağımsız okuma

**Prova.** Bu sıranın mekaniğini projenin atılacak kopyalarında, geliştirme modelleriyle ve uydurma bir kura değeriyle denedim. Bunlar deney değildir; sayıları hiçbir yerde kullanılmaz. Kayıtlar `results/dev/` altındadır:

| Kayıt | Ne denendi | Ne oldu |
|---|---|---|
| `k8_pipeline_rehearsal/` (26 Aralık) | Kapılar, iki evre, çözümleme | Bütün adımlar geçti (o günkü kodla) |
| `k8_pipeline_rehearsal_2/` (27 Aralık) | Aynısı, işlemcide | Prova betiğinin kendi yaması bir kitaplıkla çakıştı; durdu |
| `k8_pipeline_rehearsal_3/` | Dört göz hücresi ve ana sınama takımının gerçek koşusu | İki evrenin ilk adımları ve takımın koşusu geçti (20 dakika); prova, rapor dosyasının adını yanlış aradığı için durdu |
| `k8_pipeline_rehearsal_4/` | Dört göz hücresiyle iki evre, bütünlük denetimi, sonuç zinciri | İki evre ve bütünlük denetimi geçti; prova kendi eski sayımında durdu. Kalan adımları saklanan kopyada sürdürdüm: sonuç zinciri, karar sayfasını yazarken çöktü (tek hücreli bir hipotezde). Hatayı **kilitten önce** düzelttim ve testini ekledim; sonra zincirin 12 adımı da geçti ve kapılar beklendiği gibi davrandı |
| `k8_pipeline_rehearsal_5/` (kilitten sonra, kilitlenen kodla) | Aynısı, baştan sona tek seferde | İki evre, bütünlük denetimi ve kapılar geçti. Sonuç zinciri "bağımsız yeniden hesap" adımında durdu: gerçek kelimeli küçük bir grupta son, en kötü anın tam yarısıydı ve iki ayrı kod bu eşitliği farklı tarafa saydı (tek bir sayım; diğer bütün sayılar aynı). Denetim betiğini (kilitli değil) eşitliğe dayanıklı yaptım: sayım iki uçta yeniden hesaplanır, fark yalnız eşitlikten geliyorsa sayılmaz ve adıyla yazılır. Sonra zincirin 11 adımı da geçti. Kilitli kod değişmedi |
| `k8_pipeline_rehearsal_6/` (kilitten sonra, kilitlenen kodla; 27 Aralık 22:31–23:58, işlemcide) | Baştan sona, bu kez ana sınama takımının gerçek koşusuyla (5 tohum): takımın eksik iş denetimi, raporu ve B1–B3 hükümleri de zincirin içinde | 27 adımın 27'si beklendiği gibi; sonuç zincirinin 13 adımı da geçti (87 dakika). Takımın sonuçlarını işleyen bölüm gerçek takım çıktısıyla ilk kez baştan sona denenmiş oldu |

**Ekran kartında kısa prova (kilitten sonra; 27 Aralık 2026, 22:03–22:17).** Dizüstündeki provalar Colab üzerinden sıraya koymayı ve katı belirli kipi kapsamıyordu. Kayıtlara bakınca, ana sınama takımının ayar yöntemlerinin (ayna, silme, rastgele ve diğerleri) ekran kartında katı belirli kipte hiç koşmadığını gördüm. Bu yüzden resmî aracın ürettiği komutlardan üçünü (bir hücrenin öngörüsü, ana sınama takımı, aynı hücrenin yolu) bir T4 makinesinde, geliştirmede kullanılmış modellerle (`Qwen/Qwen3-0.6B-Base`, `openai-community/gpt2`), tek tohumla ve kuradan türetilmeyen bir kelime tohumuyla çalıştırdım (`tools/ekran_karti_provasi.py`). Asıl deneyin modellerine ve kör kelimelerine dokunulmadı; çıktıların sayılarına bakılmadı. Üç komut da hatasız bitti; kayıtlar belirli kipte, 32 bitte, kilitli kod özetiyle (`47f1bc9bd64fea14`) yazıldı; sınama takımının 13 işinden başarısız olan yok (`results/dev/k10_gpu_rehearsal/`). Aynı oturumda Colab aracının üç parçasını da gerçek makinede denedim: kart bekleme (`bekle`), boşta kalan makineyi kapatan bekçi ve komutları bölük bölük sıraya koyma (`boluk`).

**Bağımsız okuma.** Ön kayıt taslağını ve karar betiğini kilitlemeden önce ayrı bir otomatik denetimden geçirdim; görevi açık kapı ve tutarsızlık aramaktı (bu, insan hakem değildir). Bulduğu açıkları kilitten önce kapattım: bir model açılamazsa aracın ikinci evreyi hiç açmaması; silinme anına varmayan hücrenin tablodan sessizce düşmesi; salamandra-2b'nin kelime bölücüsünün 25 Aralık'ta denenmiş olduğunun yazılmamış olması; birim yetmezse hangi hükmün başlık sayılacağı; az kümeli aralığın sınırı; planlanan hücrelerden girmeyenlerin karar sayfasında adıyla yazılmaması.

## Zaman çizelgesi

Saatler Türkiye saatidir. Sürümlerin tam adı ve gönderme anları [`kilit_kaydi.md`](kilit_kaydi.md) içindedir.

| Ne zaman | Ne oldu | Ayrıntı |
|---|---|---|
| 27 Aralık, 15:55 | Ön kayıt taslağını yazdım | |
| 27 Aralık, 16:31 | Bağımsız okumanın bulgularını kapattım | Yukarıda, "Bağımsız okuma" |
| 27 Aralık, 17:00 | Ön kayıt, ayarlar ve deney kodu kilitlendi | Etiket `on-kayit-1` = `96832a6e7815c08b0694037faf83fa408a353f60` |
| 27 Aralık, 17:00:38 | Etiket GitHub'a gönderildi | GitHub'ın kaydettiği gönderme anı: `2026-12-27T14:00:38Z`. Kura turu 6765006 bundan 19 dakika 22 saniye sonra yayımlandı (14:20:00 UTC) |
| 27 Aralık, 17:25 | Kura değeri okundu ve ayar dosyasına yazıldı | drand turu 6765006, `randomness` = `0e7f146a0142bcc264cb10ff879fc89372b7f6c760dbb40287cd20f1222b9063`. Turun imzasının SHA-256 özeti olduğu doğrulandı; iki ayrı adresten aynı tur okundu. Kelimelerin tohumu (etiketin kaydı ve bu değer): `282f708cefebcafecb64e638c31d99af9281e0e283ff5484223566779d2aae49` |
| 27 Aralık, 17:12'den başlayarak | A100 beklendi | Colab bu saatlerde A100 vermedi ("HTTP 503 while allocating A100": kapasite yok). Ön kayıt beklemeyi öngörüyordu; başka kartta koşulmadı. Ham çıktı: [`a100_bekleme.log`](a100_bekleme.log) |
| 27 Aralık, 21:05–21:53 | Daha güçlü kartlar denendi | Colab Pro+ aldım (hesap 463,51 birim) ve H100 ile A100'ün yüksek bellekli biçimini de istedim; ikisi de verilmedi. Tarayıcı arayüzü, seçilen kart yoksa kendiliğinden başka karta bağlanıyor: kartın seçilebilmesi, verildiği anlamına gelmiyor. Hiçbir makinede iş koşmadı |
| 27 Aralık, 22:03–22:17 | Ekran kartında kısa prova (deney değildir) | Yukarıda |
| 27 Aralık, 22:50 | A100 gelmezse izlenecek planı yazdım | [`sapmalar.md`](sapmalar.md), "Koşullu plan" |
| 27 Aralık, 23:19–23:31 | Bütün güçlü kartların sırayla denenmesine karar verdim | Nöbet sırayla A100 (yüksek bellekli), A100, H100 ve G4 istedi; A100 her zaman önce istendi (onda sapma yok). O ana kadar A100 için 76, H100 için 2 isteğin hepsi "HTTP 503" yanıtı almıştı. Başka bir kart verilirse önce kart denetimi yapılacak, geçmezse o kartta koşulmayacaktı (`tools/kart_denetimi.py`; kuralı sonuç görülmeden yazıldı) |
| 28 Aralık, 01:08–01:15 | Projeyi harici SSD'ye taşıdım | Kopya denetlendi: aynı sürüm, kod özeti aynı (`47f1bc9bd64fea14`), kilitli dosyalarda fark 0, 478 test geçti. Sanal ortam yeni yolda sıfırdan kuruldu |
| 28 Aralık, 01:55–02:00 | Karar kuralı benzetimle sınandı (sapma değil) | Asıl sonuçlar görülmeden (`analysis/kural_sinamasi.py`; `results/dev/k11_decision_simulation/kural_sinamasi.md`). Fark yokken "doğrulandı" deme oranı: D3'te %2,4, D4'te %10,3 (ikinci gürültü modelinde %1,5 ve %3,7). Kural ve eşikler değişmedi; D4 hükmünün yanına eklenecek iki not önceden yazıldı ([`sapmalar.md`](sapmalar.md), Ek 2) |
| 28 Aralık, 02:23–02:43 | Kart verildi; kart denetimi ve Sapma 1 | Colab A100'ün 80 GB'lık türünü verdi (`NVIDIA A100-SXM4-80GB`). Önceden yazılmış kural uygulandı: kart denetimi geçti (ham puanlar 40 GB'lık A100'deki kayıtlarla birebir aynı; `results/dev/k10_gpu_check_a100_80gb/karar.md`); sapma, deneyin hiçbir komutu çalışmadan önce yazıldı (etiket `on-kayit-1-sapma-1`). Kısa prova bu kartta da geçti |
| 28 Aralık, 02:53–03:46 | Birinci evre (öngörüler) | 15 / 15 komut, 15 hücre tamam, hata yok. Öngörüler düzeltmelerden önce kayda geçti (`25ff952`). Günlük: `preregistration/kosu_evre1.log` |
| 28 Aralık, 03:50–05:58 | İkinci evre (düzeltmeler) | 16 / 16 komut hatasız bitti. İlk bölükten sonra koşu yardımcısı Colab'ın geçici bir bağlantı hatasıyla (HTTP 503) durdu (04:48); makinede koşan iş yoktu. Kalan 6 komut 04:51'de, başlatma kaydındaki listeden aynen alınarak sürdürüldü. Birim kuralı devreye girmedi. Günlük: `preregistration/kosu_evre2.log` |
| 28 Aralık, 06:01–06:02 | Çözümleme zinciri ve hükümler | Ham kayıtlar çözümlemeden önce kayda geçti (`d21cd83`), sonra `python tools/resmi_sonuc.py`: 10 / 10 adım; bütünlük denetimi ve bağımsız yeniden hesap geçti; koşul denetimi: 16 kayıt, fark 0 (önceden bildirilen kart sapmasıyla) |
| 28 Aralık, deneyden sonra | Metinler düzenlendi | Belgelerin ve kod açıklamalarının anlatımını gözden geçirdim; hiçbir işlem, sayı ya da hüküm değişmedi ([`sapmalar.md`](sapmalar.md), Ek 4) |
