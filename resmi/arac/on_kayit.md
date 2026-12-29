# Ön kayıt: aracın sınaması

**Kapsam:** NEŞTER aracının ikinci sürümü (`nester/arac/`), bu projede hiç eğitilmemiş model ailelerinde ve kimsenin seçemeyeceği yeni uydurma kelimelerle.
**Tarih:** 29 Aralık 2026
**Kilit:** dosya özetleri `kilit.json` içindedir. Kilidin zamanını bağımsız bir damga sunucusu imzalar (RFC 3161). Kör kelimeleri, kilitten sonra yayımlanan herkese açık bir rastgele sayı belirler. Hepsini `araclar/arac_sinamasi.py` yürütür ve denetler.

Bu belge sonuçlardan önce yazıldı. Projenin ilk doğrulayıcı deneyi (`../on_kayit.md`) bitmiştir ve buradan etkilenmez.

## 1. Sorular

İlk deney şunu gösterdi: tek bir biçim düzeltilince değişiklik aynı kuralın öteki biçimlerine, hatta başka dildeki benzer kurala yayılıyor. Araç bu bilgiyi kullanır. Üç şeyi sınıyorum:

- **S1. Öngörü.** Bir düzeltmenin sonucu, düzeltme yapılmadan önce söylenebilir mi?
- **S2. Düzeltme.** Araç, modelin gerçekten yaptığı bir hatayı başka bir şeyi bozmadan giderebilir mi; istenmeyen yayılmayı önleyebilir mi?
- **S3. Kaynak.** Sonucu öngörmek, deneyip görmekten ne kadar az enerji ister?

## 2. Bilinenler ve bilinmeyenler

Aşağıdaki modellerin hiçbirinde hiçbir düzeltme yapılmadı. Hücreleri seçebilmek için yalnız **teşhis** koşuldu: özgün modelin hangi kuralı bildiği ve hangi biçimde yanlış yaptığı ölçüldü (`results/dev/k13_teshis/`; geliştirme kelimeleri). Teşhis, bir düzeltmenin sonucuna dair hiçbir şey söylemez.

Öngörücünün tablosu (`nester/arac/ongoru_tablosu.npz`) yalnız önceki düzeltmelerden kuruludur: 123 hücre, 13 model ailesi. Bu tabloda aşağıdaki ailelerin hiçbiri yoktur. Üç ailenin ise aynı soydan bir akrabası vardır: SmolLM3 için SmolLM2, Qwen3.5 için Qwen2.5 ve Qwen3, AMD-OLMo için OLMo-2. Bunlar ayrı ayrı ve baştan eğitilmiş modellerdir; yine de sonucun onlara dayanıp dayanmadığını ayrıca hesaplıyorum (bölüm 5, duyarlılık).

## 3. Hücreler

Seçim kuralı (teşhis tablosuna uygulanır; elle seçim yoktur, `python araclar/arac_sinamasi.py sec`):

- **Aday modeller:** ağırlıkları açık, bu projede hiç kullanılmamış ailelerden taban modeller; teşhisi bu kilitten önce tamamlanmış olanların hepsi.
- **Giriş:** model en az iki kuralı biliyorsa girer. Aile başına tek model girer: ailenin taranan en yeni sürümü; o sürümün birden çok boyu taranmışsa parametre sayısı 3 milyara en yakın olanı.
- **Ters yön (dayanıklılık denemesi), model başına en çok iki hücre:** düzeltilecek kuralın olağan biçimi. Öncelik, modelin benzerini de bildiği kurallardadır (İngilizce ↔ İspanyolca sayı uyumu; Türkçe, Macarca, Fince ünlü uyumu), çünkü yan zarar orada beklenir. Sonra kalan bilinen kurallar, sabit sırayla (İngilizce sayı, Türkçe, Macarca, Fince uyum, İspanyolca sayı, İspanyolca cinsiyet).
- **Dar kapsam, model başına bir hücre:** ilk ters yön hücresinin aynısı, bu kez "yalnız bu biçim değişsin" isteğiyle. Yalın düzeltme iki kapsamda da aynıdır; bir kez koşulur.
- **Onarım yönü, model başına en çok iki hücre:** modelin bildiği kurallarda, en çok yanlış yapılan biçim (en az yüzde 8 yanlış, J ≥ 0,2); kural başına en çok bir biçim.

Kural 18 model ve 89 hücre verdi; tam liste `arac_sinamasi.toml` içindedir. Modeller 0,12 ile 5,03 milyar parametre arasındadır; içlerinde 2025 ve 2026'da yayımlanan Gemma 4, Qwen3.5, Ministral 3, Apertus 1.1, Granite 4.1, Nanbeige4 ve SmolLM3 vardır.

| Model | Parametre (milyar) | Yayımlandı | Lisans | Sürüm | Bildiği kurallar |
|---|---|---|---|---|---|
| `flax-community/gpt-2-spanish` | 0,12 | 03.2022 | apache-2.0 | `69e8e9b8b0` | en, es-c |
| `DeepESP/gpt2-spanish-medium` | 0,35 | 03.2022 | mit | `8ad1fe4591` | en, es-c, es-s |
| `TinyLlama/TinyLlama_v1.1` | 1,10 | 03.2024 | apache-2.0 | `ff3c701f24` | en, es-c, es-s |
| `amd/AMD-OLMo-1B` | 1,18 | 10.2024 | apache-2.0 | `c0aa67729d` | tr, hu, en, es-s |
| `PleIAs/Pleias-1.2b-Preview` | 1,20 | 11.2024 | apache-2.0 | `6556074d10` | tr, hu, fi, en, es-c, es-s |
| `stabilityai/stablelm-2-1_6b` | 1,64 | 01.2024 | kendi lisansı | `f499ead74c` | tr, hu, en, es-c, es-s |
| `Qwen/Qwen3.5-2B-Base` | 1,88 | 02.2026 | apache-2.0 | `b1485b2fa6` | tr, hu, fi, en, es-c, es-s |
| `HPLT/hplt2c_fin_checkpoints` | 2,15 | 05.2025 | apache-2.0 | `f3cf8f5bf3` | tr, hu, fi, en, es-c |
| `HPLT/hplt2c_hun_checkpoints` | 2,15 | 05.2025 | apache-2.0 | `f6ae1c18c6` | tr, hu, fi, en, es-c, es-s |
| `HPLT/hplt2c_spa_checkpoints` | 2,15 | 05.2025 | apache-2.0 | `872b558d76` | hu, fi, en, es-c, es-s |
| `HPLT/hplt2c_tur_checkpoints` | 2,15 | 05.2025 | apache-2.0 | `55daf58d8c` | tr, hu, fi, en, es-s |
| `HuggingFaceTB/SmolLM3-3B-Base` | 3,08 | 06.2025 | apache-2.0 | `d78a42f791` | tr, hu, en, es-c, es-s |
| `tiiuae/Falcon3-3B-Base` | 3,23 | 12.2024 | Falcon LLM lisansı | `092c29e311` | tr, hu, en, es-c, es-s |
| `mistralai/Ministral-3-3B-Base-2512` | 3,43 | 10.2025 | apache-2.0 | `6f9c4b12a9` | tr, hu, fi, en, es-c, es-s |
| `ibm-granite/granite-4.1-3b-base` | 3,66 | 04.2026 | apache-2.0 | `dacb9cb915` | tr, hu, en, es-c, es-s |
| `swiss-ai/Apertus-v1.1-4B` | 3,83 | 04.2026 | apache-2.0 | `5e18f2c64c` | tr, hu, fi, en, es-c, es-s |
| `Nanbeige/Nanbeige4-3B-Base` | 3,93 | 10.2025 | apache-2.0 | `8eeb73458b` | en, es-c, es-s |
| `google/gemma-4-E2B` | 5,03 | 03.2026 | apache-2.0 | `433813a669` | tr, hu, fi, en, es-c, es-s |

Kısaltmalar: tr, hu, fi: Türkçe, Macarca, Fince ünlü uyumu; en: İngilizce özne–fiil uyumu; es-s, es-c: İspanyolca özne–fiil ve cinsiyet uyumu. Yayım tarihi, açık kayıttaki deponun açıldığı aydır. "Sürüm" teşhisin koştuğu sürümdür; sınama aynı sürümle koşar (`arac_sinamasi.py denetle` bakar).

**Eğitim tohumu: 0; hücre başına bir koşu.** Geliştirmede kazancın standart sapması tohumlar arasında 1,9–2,2, aileler arasında 5,1–7,4 puandı. 18 aileli bir sınamada ikinci tohum, aralığın yarı genişliğini 3,93'ten yalnız 3,90 puana indirir (`results/dev/k13_ongoru/sina.md`). Kart süresini bu yüzden tohuma değil aileye ayırdım. Sonradan başka bir tohum koşulursa ayrı klasöre yazılır ve yalnız duyarlılık olarak verilir; hükmü değiştirmez.

## 4. Ne koşulur

Her hücre ve tohumda, bu sırayla (`experiments/k14_arac_sinamasi.py`):

1. Sıfır adım öngörüsü: yalnız özgün modelin yoklama kelimelerindeki puanlarından.
2. Prova öngörüsü: gerçek düzeltmenin ilk 20 adımından sonra, yine yoklama kelimelerinde.
3. Karar: hangi kurallar korunacak. Öngörüler ve karar bu anda diske yazılır.
4. Aracın düzeltmesi: riskli kural yoksa provadan sürer, varsa (ya da kapsam dar ise) korumalı tarifle baştan başlar; durma kuralı açıktır; istisna koruması kapalıdır. Sonuç **sınama** kelimelerinde ölçülür.
5. Yalın düzeltme: aynı tohum, korumasız, 160 adım. Sonuç aynı sınama kelimelerinde ölçülür.

Yoklama ve sınama kelimeleri ayrı kümelerdir. Her evrenin enerjisi, kartta başka iş yokken, kartın kendi sayacından okunur.

## 5. Hipotezler ve kurallar

**Ortak tanımlar.** Birim model ailesidir: önce hücre içinde tohumlar ve gruplar, sonra aile içinde hücreler ortalanır; aralık, aile ortalamalarının yüzde 95 t aralığıdır. Sayılan gruplar: düzeltilen kuralın öteki biçimleri ve gerçek kelimeleri; modelin bildiği (yoklamada J ≥ 0,5) başka kurallar ve onların gerçek kelimeleri. **Öncelik:** modele hiç bakmayan tahmin, yani geliştirme tablosunda aynı tür grupların ortalama değişimi. **Giriş koşulu** (sınama kelimelerinde): ters yönde düzeltilen biçimde J ≥ 0,5; onarımda J ≥ 0,2 ve yanlış en az yüzde 5. Bir hüküm için en az dört aile gerekir; yoksa "ölçülemedi" yazılır.

Birincil hipotezler A1, A4 ve A5'tir. Üçü birlikte sınandığı için, "doğrulandı" demek ayrıca bir koşula bağlıdır: aile ortalamalarının sıfırdan farkına ait iki yönlü t sınamasının Holm ile düzeltilmiş p değeri 0,05'in altında olmalıdır; değilse hüküm "ayırt edilemedi" olur. Dar kapsam hücreleri A1–A3'e girmez: öngörüleri ve yalın hâlleri, geniş kapsamdaki eşlerinin aynısıdır.

- **A1 (birincil). Prova öngörüsü öncelikten isabetlidir.** Ters yön hücrelerinde, yalın düzeltmenin sonundaki değişim için (öncelik hatası − öngörü hatası). *Kural:* aralık sıfırın üstündeyse "doğrulandı", altındaysa "doğrulanmadı", sıfırı içeriyorsa "ayırt edilemedi". Geliştirme: hata 6,0, öncelik 14,5 puan; fark +8,4 [+4,0; +12,9] (13 aile, her biri sırayla dışarıda).
- **A2. Sıfır adım öngörüsü öncelikten isabetlidir.** Aynı ölçü ve kural. Geliştirme: hata 8,7, öncelik 14,5 puan; fark +5,8 [+2,7; +8,9] (13 aile, her biri sırayla dışarıda).
- **A3. Öngörünün aralıkları dürüsttür.** Ters yön hücrelerinde yüzde 80'lik aralığın gerçekleşeni içerme oranı 0,70 ile 0,92 arasında ve yüzde 95'lik aralığınki en az 0,88 ise "doğrulandı"; değilse "doğrulanmadı". Geliştirme: yüzde 80'lik aralık 0,81, yüzde 95'lik 0,96.
- **A4 (birincil). Araç gerçek hatayı giderir ve düzeltme, gösterilmeyen biçimlere yayılır.** Onarım hücrelerinde (i) düzeltilen biçimdeki yanlış oranı en çok yüzde 10'a ya da başlangıcın beşte birine iner; (ii) aynı kuralın öteki biçimlerinde yanlış oranı azalır. *Kural:* (ii)'nin aralığı sıfırın üstünde **ve** (i) hücrelerin en az beşte dördünde sağlanıyorsa "doğrulandı"; yalnız (ii) sağlanıyorsa "karışık"; aralık sıfırı içeriyorsa "ayırt edilemedi", altındaysa "doğrulanmadı". Geliştirme: korumasız onarımda (13 hücre, 7 aile) öteki biçimlerde yanlış oranı −10,2 [−13,9; −6,5] puan; aralıklar aile kümeli özyüklemeyle.
- **A5 (birincil). Öngörünün seçtiği koruma yan zararı azaltır.** Aracın koruma açtığı ters yön hücrelerinde (iki kapsam), korunan kurallardaki sonda bozulma: yalın − araç. *Kural:* aralık sıfırın üstünde **ve** araçtaki ortalama bozulma yalındakinin en çok yarısı **ve** düzeltme hücrelerin en az beşte dördünde yine yapılmış (düzeltilen biçimde yanlış en az yüzde 80) ise "doğrulandı"; yalnız ilki sağlanıyorsa "karışık"; aralık sıfırı içeriyorsa "ayırt edilemedi". Geliştirme: en çok bozulan başka kural korumasız +44,7 [+26,7; +61,4], korumalı −13,0 [−16,3; −10,1] puan (4 hücre, 4 aile).
- **A6. Onarımda başka kurallar zarar görmez.** Onarım hücrelerinde, aracın düzeltmesinden sonra en az 5 puan bozulan başka kural gruplarının payı en çok yüzde 5 ise "doğrulandı", en az yüzde 15 ise "doğrulanmadı", arası "karışık". Geliştirme: korumalı onarımda 0/26 grup (4 hücre); aynı hücrelerde korumasız 2/26.
- **A7. Öngörü, deneyip ölçmekten çok daha az enerji ister.** Payda: yalın düzeltmenin eğitimi, hazırlığı ve sınama ölçümleri. *Kural:* provanın payının aralığı bütünüyle yüzde 35'in altında **ve** sıfır adımın payının aralığı bütünüyle yüzde 10'un altında ise "doğrulandı"; biri bütünüyle üstünde ise "doğrulanmadı"; arası "karışık". Geliştirme: karttaki provada (`results/dev/k14_prova_kart/`, Tesla T4; Phi-4-mini-instruct, Qwen3-0.6B-Base; 4 hücre) prova yüzde 18–22, sıfır adım yüzde 1,3–2,9; bir tam denemenin kendisi 4,1–7,9 kJ.
- **A8. İstenirse yalnız tek biçim değişir.** Dar kapsam hücrelerinde, düzeltilen kuralın öteki biçimlerinde ve gerçek kelimelerinde sonda bozulma: yalın − araç. *Kural:* A5'inkiyle aynı (aralık sıfırın üstünde, araçta en çok yarısı, düzeltme hücrelerin en az beşte dördünde yapılmış). Geliştirme: öteki biçimlerde bozulma korumasız +90,6 [+80,5; +96,8], dar kapsamda +22,7 [−3,9; +60,2] puan (3 hücre): Qwen3-0.6B'de hiç bozulmadı, GPT-2'de yalnız üçte bir azaldı. Bu hipotezin tutup tutmayacağından emin değilim.

Betimleyici olarak ayrıca verilir (hüküm yoktur): onarım yönünde öngörü hatası; istisna kelimelerdeki değişim; aracın durduğu adım; sıradan metindeki kayma.

**Duyarlılık.** Aynı kurallar iki ayrı sayımla daha uygulanır ve hangi hükmün değiştiği yazılır:

- HPLT modelleri hükümlerde ayrı aile sayılır (ayrı dillerin verisiyle, baştan eğitildiler), ama aynı ekibin aynı tarifidir. Birinci sayımda hepsi tek ailedir.
- İkinci sayımda, geliştirme tablosunda akrabası bulunan üç aile (SmolLM3, Qwen3.5, AMD-OLMo) çıkarılır.

## 6. Güç

A1–A3 için, geliştirme ailelerinden aile-dışı hatalarıyla yerine koyarak çekilen sahte sınamalarda kuralların tutma sıklığı (`python analysis/arac_karar.py --benzet N`): 6 ailede %81 / %78 / %100, 8 ailede %96 / %98 / %100, 10 ailede %100 / %100 / %100 (sırasıyla A1 / A2 / A3). Seçim kuralı 18 aile verdi; bir kısmı giriş koşulunu geçemese de güç yeterlidir. Bu hesap, yeni ailelerin geliştirmedekilere benzediğini varsayar; benzemiyorlarsa güç düşer.

## 7. Dışlama, durdurma ve sapma

- Sonuca bakılarak hiçbir hücre, tohum ya da model çıkarılmaz. Kurulamayan, kaydı tamamlanmayan ya da giriş koşulunu geçemeyen hücre hüküm sayfasında adıyla yazılır; yerine başkası konmaz.
- Teknik hatayla (bellek, bağlantı, kartın kapanması) yarım kalan kayıt aynı komutla yeniden koşar. Yarım kayıttan hüküm çıkarılmaz.
- Modeller ekran kartında 16 bitte koşar. Bir model o duyarlıkta taşarsa (puanlarda sayı olmayan değer çıkarsa) hücre kendiliğinden bir üst duyarlıkta baştan koşar: önce bfloat16, sonra 32 bit. Hangisinde koştuğu kayıtta yazar.
- Koşu ortasında kart değişebilir (Colab aynı anda tek makine verir). A7'nin payı ve paydası her zaman aynı koşudan, yani aynı karttan okunur; koşulan kartlar hüküm sayfasında yazılır. Kart türü, önceki denetimde sonucu en çok 0,04 puan oynattı.
- Kilitten sonra kod, tablo, ayar ya da bu belge değişmez. Zorunlu bir değişiklik `sapmalar.md` dosyasına nedeniyle yazılır.
- Hükümleri `analysis/arac_karar.py` verir. Tutmayan hipotez de aynı tabloda, aynı açıklıkla yayımlanır.
