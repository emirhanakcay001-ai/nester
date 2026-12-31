# Sapmalar

Ön kayıttan sonra plandan her ayrılışı bu sayfada tutuyorum. **Bir sapma var:** ekran kartı (Sapma 1). Sayfanın geri kalanı sapma değildir: A100 verilmezse ne yapılacağının, hiçbir sonuç görülmeden yazılmış kuralı ve onun ekleri.

| Tarih, saat | Ne değişti | Neden | Sonuca olası etkisi | Yeni etiket |
|---|---|---|---|---|
| 28 Aralık 2026, 02:43 | **Sapma 1 (ekran kartı).** Asıl deney, ön kayıttaki Colab A100 (40 GB) yerine Colab A100 (80 GB; kayıtlardaki adı `NVIDIA A100-SXM4-80GB`, yüksek bellekli makine biçimi) kartında koştu. Başka hiçbir şey değişmedi: hipotezler, eşikler, hücreler, modeller ve sürümleri, tohumlar, kelime tohumu, 32 bit, belirli kip, yan yana koşu düzeni, kilitli kod ve komutlar aynıdır. | Colab, 27 Aralık 17:12'den 28 Aralık 02:21'e kadar yapılan isteklerin hiçbirinde ön kayıttaki kartı vermedi (ham çıktı: [`a100_bekleme.log`](a100_bekleme.log)); 02:23'te A100'ün 80 GB'lık türünü verdi. 27 Aralık 23:19'daki kararım ve aşağıdaki koşullu plan (Ek, madde 3) uygulandı. | Kart denetimi geçti (`results/dev/k10_gpu_check_a100_80gb/karar.md`): iki geliştirme hücresinde ham puanların hepsi iki kartta birebir aynı (3.666.960 sayı, en büyük mutlak fark 0); örüntü iki hücrede de yineleniyor; üye grupların iki kart arasındaki farkı en kötü anda ve sonda 0,00 puan; öngörü hataları aynı (5,34 / 5,34; 8,74 / 8,74; 4,90 / 4,90; 8,67 / 8,67). Sınırı: denetim iki geliştirme hücresiyle yapıldı; asıl deneyin modellerinde kartın etkisi doğrudan ölçülmedi. "Ön kayıttan hiç sapılmadı" denemez. | `on-kayit-1-sapma-1` |

**Donanım (sapma 1):** Colab A100 (80 GB)

(Koşul denetimi yukarıdaki satırı okur: `analysis/kosul_denetim.py`. Sapma 28 Aralık 2026, 02:43'te yazıldı; o anda asıl deneyin hiçbir komutu çalışmamıştı ve `results/bench-confirm` klasörü yoktu.)

## Koşullu plan: A100 verilmezse (27 Aralık 2026, 22:50'de yazıldı; 28 Aralık 2026'da uygulandı: Sapma 1)

Bu bölüm bir sapma kaydı değildir; A100 gelmezse ne yapılacağının, hiçbir sonuç görülmeden yazılmış kuralıdır. Uygulanırsa yukarıdaki tabloya "Sapma 1" satırı o anda, koşudan önce eklenir (öyle oldu).

**Durum.** Ön kayıt asıl deneyin Colab A100 (40 GB) kartında koşacağını, kart verilmezse bekleneceğini ve başka kartta koşulmayacağını söylüyor. Kilitten sonra 17:12'den 22:45'e kadar yapılan 65 isteğin hepsi "HTTP 503 while allocating A100" yanıtı aldı (ham çıktı: [`a100_bekleme.log`](a100_bekleme.log)). 27 Aralık akşamı Colab Pro+ aldım ve güçlü kartların (H100 dahil) da kullanılabilmesini istedim. Aşağıdaki plan bunun kuralıdır.

**Plan.**

1. 28 Aralık 2026 saat 08:00'e (Türkiye saati) kadar yalnız A100 istenir (iki makine biçimi sırayla). Bu sürede A100 verilirse deney ön kayıttaki gibi koşar ve bu plan uygulanmaz.
2. O saate dek verilmezse nöbete H100 de eklenir; ilk verilen kartla devam edilir. A100 verilirse yine sapma yoktur.
3. H100 verilirse, asıl deneyin hiçbir komutu çalıştırılmadan önce o makinede **kart denetimi** yapılır: A100'de koşmuş iki geliştirme hücresi (dört göz deneyinden `Qwen/Qwen3-0.6B-Base · en_number` ve `ai-forever/mGPT · en_number`; kod özeti `47f1bc9bd64fea14`, tohumlar 0–2, 32 bit, belirli kip, kelime tohumu `bench-v1`) aynı komutla H100'de yeniden koşulur (çıktı: `results/dev/k10_gpu_check_h100/`) ve A100'deki kayıtlarıyla karşılaştırılır (`python analysis/doz.py karsilastir results/dev/k9_rule_language results/dev/k10_gpu_check_h100`; ham puanlar için `python analysis/esdeger.py npz`).
4. **Okuma kuralı** (27 Aralık'taki T4 ↔ A100 denetiminin kuralı; eşikler aynı: `docs/research/K7_dose_response.md` bölüm 8, "Donanım denetimi"):
   1. Özgün modelin puanları ve yolun ortak dizileri için iki kart arasındaki en büyük mutlak fark verilir; eşik yoktur (ayrı kart türleri kayan nokta işlemlerini ayrı sırayla yapar; birebir aynı sayı beklenmez).
   2. Örüntü denetimi (a, b, c′) iki hücrede de "yineleniyor" çıkmalıdır.
   3. Üye grupların iki kart arasındaki ortalama mutlak farkı, hem en kötü anda hem sonda, 2,3 puanı (geliştirme kümesinin tohum tavanı) aşmamalıdır.
   4. Öngörü hatası (anında ön izleme ve kısa prova) iki kart arasında 2,3 puandan az ayrışmalıdır.
5. **Karar.** 2., 3. ve 4. koşulların üçü de iki hücrede sağlanırsa "bu iki hücrede kartın türü sonucu tohum farkından fazla oynatmadı" yazılır; sapma (ekran kartı: A100 yerine H100) o anda bu dosyaya yazılır, sürüm geçmişine kaydedilir ve asıl deney H100'de, aynı kilitle ve aynı komutlarla koşulur. Koşullardan biri sağlanmazsa asıl deney H100'de koşulmaz: makine kapatılır, sonuç buraya yazılır ve A100 beklenmeye devam edilir.
6. **Değişmeyenler.** Hipotezler, eşikler, hücreler, modeller ve sürümleri, tohumlar, kelime tohumu, 32 bit, belirli kip, yan yana koşu düzeni (küçük modeller üçer, salamandra-2b ikişer, Qwen3-4B tek başına), kilitli kod ve komutlar. Kilitli dosyalara dokunulmaz; `on-kayit-1` etiketi olduğu gibi kalır.
7. **Sınırı.** Denetim iki hücre ve iki model ailesiyle, geliştirme kelimeleriyle yapılır; H100'ün asıl deneyin modellerindeki etkisini doğrudan ölçmez. T4 ↔ A100 denetiminde duraklar en çok 0,04 puan ayrışmıştı (`results/dev/k7_dose_hardware/`); H100 bu projede hiç kullanılmadı. Plan uygulanırsa "ön kayıttan hiç sapılmadı" denemez; sapma koşul denetiminde (`kosul_denetim.md`) ve anlatımda açıkça yazılır.

### Ek (27 Aralık 2026, 23:22): plan öne alındı ve genişletildi

23:19'da eldeki bütün güçlü kartların (A100, H100, G4) sırayla denenmesine karar verdim. Bu karar yukarıdaki planı şöyle değiştirdi (hiçbir sonuç görülmeden; o ana kadar A100 için 74 isteğin hepsi "HTTP 503" yanıtı almıştı):

1. 08:00 beklenmez. Nöbet şu andan başlayarak sırayla dört seçeneği ister: A100 (yüksek bellekli biçim), A100 (olağan biçim), H100, G4. İlk verilen kartla devam edilir.
2. Verilen kart ön kayıttaki kartsa (adında "A100" ve "40GB" geçiyorsa) sapma yoktur; deney ön kayıttaki gibi koşar.
3. Verilen kart başka bir kartsa (H100, G4 ya da A100'ün 40 GB olmayan bir türü), yukarıdaki 3.–5. maddeler o kart için aynen uygulanır: önce kart denetimi (çıktı: `results/dev/k10_kart_denetimi_<kart>/`), aynı okuma kuralı, aynı karar. Denetimi ve kararı `tools/kart_denetimi.py` yürütür; kural betiğe bu metinden aktarılmıştır. Denetim geçerse sapma (ekran kartı) koşudan önce bu dosyanın başındaki tabloya yazılır; geçmezse o kartta koşulmaz, makine kapatılır ve nöbet sürer.
4. "En iyi kart" sıralaması bilimsel gerekçeyledir: ön kayıttaki kart (A100) her zaman önce istenir, çünkü onda sapma yoktur. Diğer kartlar yalnız o verilmediği için kullanılır; sonuçlara bakılarak kart seçilmez ve bir kartta başlayan deney başka kartta sürdürülmez (makine kapanırsa aynı tür kart beklenir; olmazsa bu da ayrıca yazılır).
5. 6. ve 7. maddeler (değişmeyenler ve sınır) aynen geçerlidir.

### Ek 2 (28 Aralık 2026, 02:00): karar kuralının sınaması (sapma değildir)

Asıl deney başlamadan ve hiçbir doğrulayıcı sonuç yokken (`results/bench-confirm` klasörü yoktu), ön kayıttaki iki birincil hipotezin (D3, D4) karar kuralını geliştirme verisiyle bir benzetimden geçirdim: kural, gerçekte fark yokken ne sıklıkla "doğrulandı" der? Betik: `analysis/kural_sinamasi.py`; çıktı: `results/dev/k11_decision_simulation/kural_sinamasi.md`. Benzetim, farkı ve aralığını kilitli `analysis/k9_tablo.py`, hükmü kilitli `analysis/on_kayit_karar.py` ile verir.

1. **Değişen bir şey yok.** Hipotezler, eşikler, hüküm cümleleri, ayarlar ve kilitli kod aynıdır. Bu bir sapma değildir; ön kaydın parçası da değildir. Kilitten sonra yapıldığı için burada duruyor.
2. **Bulgu.** D3'ün kuralı fark yokken yapay veri kümelerinin %2,4'ünde (ikinci gürültü modelinde %1,5) "doğrulandı" dedi. D4'ün kuralı %10,3'ünde (ikinci gürültü modelinde %3,7) "doğrulandı" dedi: D4'ün eşiği (3 puan) hücreler arası dağılıma göre küçüktür. Gerçek fark geliştirmedekinin yarısıysa D4'ün kuralı onu yaklaşık iki seferde bir yakalar (%50,2; ikinci modelde %46,5).
3. **Hüküm nasıl okunacak (sonuç görülmeden yazıldı).** Hüküm yine ön kayıttaki cümleyle verilir. Yanına şu iki not eklenir: (a) D4 "doğrulandı" çıkarsa, bu kuralın fark yokken de kabaca yüzde 4 ile 10 arasında "doğrulandı" diyebildiği; (b) D4 "karışık" çıkarsa, bunun farkın olmadığını göstermediği (geliştirmedekinin yarısı kadar bir farkı kural iki seferde bir kaçırır). D3 için ek not gerekmez.
4. **Sınırı.** Benzetimdir; gürültü bilgisi geliştirmedeki beş modelden gelir ve asıl deneyin modelleri başkadır. Oranlar gerçekte daha düşük de daha yüksek de olabilir.

### Ek 3 (28 Aralık 2026, 02:43): koşullu plan uygulandı (Sapma 1)

1. **Ne oldu.** Nöbet 28 Aralık 02:23:30'da, 21. denemede makine aldı: `NVIDIA A100-SXM4-80GB`, 81920 MiB (A100, yüksek bellekli makine biçimi). Kartın adında "A100" var ama "40GB" yok; yukarıdaki Ek'in 3. maddesine göre bu, ön kayıttaki kart sayılmaz.
2. **Kart denetimi (02:25–02:42).** `python tools/kart_denetimi.py kos a100_80gb`: iki geliştirme hücresi bu kartta, A100'deki (40 GB) özgün komutlarıyla yeniden koştu ve kayıtlarıyla karşılaştırıldı. Karar sayfası: `results/dev/k10_gpu_check_a100_80gb/karar.md`. Kuralın üç koşulu da iki hücrede sağlandı; ham puanlar iki kartta birebir aynı çıktı (en büyük mutlak fark 0).
3. **Karar (kuralın 5. maddesi).** "Bu iki hücrede kartın türü sonucu tohum farkından fazla oynatmadı." Sapma yukarıdaki tabloya yazıldı ve `on-kayit-1-sapma-1` etiketiyle kayda geçti; asıl deney bu kartta, aynı kilitle (`on-kayit-1`) ve aynı komutlarla koştu.
4. **Değişmeyenler ve sınır.** Koşullu planın 6. ve 7. maddeleri aynen geçerlidir. Deney bu kartta başladı ve bitti; makine kapansaydı aynı tür kart (A100, 80 GB) beklenecekti, başka kartta sürdürülmeyecekti.

### Ek 4 (28 Aralık 2026, deney bittikten sonra): metinler düzenlendi (sapma değildir)

Deney ve çözümleme bittikten, hükümler yazıldıktan sonra projenin bütün metinlerini gözden geçirdim: belgeler, kodun yorumları ve belge dizgileri, betiklerin ekrana ve sayfalara yazdığı cümleler, görsellerin yazıları.

1. **Değişmeyenler.** Hipotezler, eşikler, karar kuralları, ayarlar, sayılar, işlemler ve hükümler. Ham kayıtlara dokunmadım; sonuç sayfaları aynı kayıtlardan yeniden üretildi ve sayıları eskisiyle karşılaştırıldı.
2. **Kilitli dosyalar.** Kilitlenen 36 dosyanın 6'sı bayt bayt aynıdır; 24'ünde yalnız yorum ve belge dizgisi, 6'sında yalnız metin değişti. Araçta `--kim` seçeneğinin `ajan` değeri `otomatik` oldu. `python tools/kilit_kaydi.py denetle` bunu dosya dosya gösterir (sözdizimi ağacını kilit anındakiyle karşılaştırır): [`kilit_kaydi.md`](kilit_kaydi.md).
3. **Ön kayıt.** `on_kayit.md` dosyasında yalnız iki satır değişti: belgenin nasıl hazırlandığını anlatan 3. satır ve sınırlılıklar maddesinin son cümlesi (124. satır). Diğer bütün satırlar kilit anındaki gibidir.
4. **Kod özeti.** Özet, dosyaların baytlarından hesaplanır; yorum değişince o da değişir. Bu yüzden bugünkü dosyalar başka bir özet verir. Sonuç kayıtlarındaki özet (`47f1bc9bd64fea14`) kilit anındaki kodundur.
5. **Çalışma notları.** `docs/research/` altındaki notlarda anlatım düzenlendi; koşudan önce yazılmış okuma kurallarının ölçütleri aynıdır.

## 31 Aralık 2026 · Sonuçlar yayımlandıktan sonra

Ön kaydı, ölçümleri, öngörüleri ve karar eşiklerini değiştirmedim. İki analiz betiğinin kilit günündeki sürümlerini [arşivde](locked-analysis.zip) sakladım. Özetleri [kilit kaydındaki](kilit_kaydi.json) değerlerle birebir eşleşiyor.

- `analysis/doz.py` içinde, sıra korelasyonu ve R² için bir dizinin sabit olup olmadığını değerlerini doğrudan karşılaştırarak denetliyorum. Yuvarlama yüzünden bazen sıfırdan büyük çıkan standart sapma, sabit diziyi değişken gösteriyordu.
- `analysis/on_kayit_karar.py` içinde CSV dosyasını satırlar okunduğunda kapatıyorum.

[Denetim](kilit_kaydi.md) özgün betikleri ve çalışan sürümleri ayrı ayrı kontrol ediyor. Bu iki dosya, yalnızca metni değişenler arasında sayılmıyor.
