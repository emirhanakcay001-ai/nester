# K5: Fince, kapsam taraması, tam harita matrisi, tekrarlanabilirlik ve denetim aracı (25 Aralık 2026)

Bütün koşular **geliştirme** koşusudur (doğrulayıcı değil). Her bölümde sayıların hangi dosyadan geldiği yazılıdır.

## 1. Fince neden kurulamıyordu, nasıl kuruldu

- **Neden:** Eski tasarımda ek doğrudan ünlüye geliyordu (*talo* + *ssa*). Kelime bölücüler gövdenin son ünlüsünü eke katıyor (ör. "öss" + "a"); temiz bölünen gövde çok az kalıyor ve hepsi tek sınıftan çıkıyordu. Üreteç dengeli küme kuramıyordu.
- **Çözüm:** Gövdeler ünsüzle biter (*ahven, sävel, sisar* tipi), ekler çoğul *-i-* ile gelir: *-issa/-issä, -ista/-istä, -illa/-illä, -ilta/-iltä, -ina/-inä*. *i* yansız ünlüdür; uyumu gövde belirler.
- **Gerçek kelimeler:** 42 kelimenin çoğul çekimi en.wiktionary.org çekim tablolarından tek tek okundu; hepsi beklenen biçimi verdi. İki çoğul gövdesi olan üçü (*askel, sammal, kyynel*) listeden çıkarıldı. *talo* yalnız sayfa özetinden okundu.
- **Nerede kuruluyor** (`results/dev/k5_coverage/kurulabilir.json`): mGPT, Phi-4-mini ve Finnish-NLP/gpt2-finnish'te beş biçimle. Qwen ailesinde kurulamıyor: ince ünlülü ekler iki parça.
- **Eski sayılar bozuldu mu?** Hayır: diğer görevlerin veri özetleri değişmedi; kod özeti `87f2e8ada68bbba1` oldu ve aynı iş yeni kodla aynı sayıyı verdi (bölüm 7).

## 2. Kapsam taraması: hangi model hangi kuralı biliyor

Varsaymak yerine ölçtüm: 16 modelin her biri, kelime bölücüsünde kurulabilen her görevde **eğitimsiz** ölçüldü (`results/dev/k5_coverage/scan`, `tarama32`). Tablo: `results/dev/k5_coverage/kapsam.md` (betik: `analysis/kapsam.py`).

- "Biliyor" ölçütü (geliştirme kabulü): dokunulan biçimde **ve** en az bir kardeşte J ≥ 0,5.
- Sonuç: 96 model–görev çiftinin 53'ü "biliyor", 2'si "tek biçim", 8'i "bilmiyor", 33'ü "kurulamaz".
- **Beklenmeyen:** Bu projede yalnız İngilizce görevlerde kullandığım modeller uydurma kelimelerde başka dillerin kuralını da uyguluyor. Dokunulan biçimde J: SmolLM2-1.7B Türkçe 0,81 ve Macarca 0,83; OLMo-2-1B Türkçe 0,87, Macarca 0,66, İspanyolca 0,74; SmolLM2-360M Türkçe 0,88 ve Macarca 0,67; turkish-gpt2 (üç boy) İngilizce 0,84–0,95 ve Macarca 0,58–0,74; gpt2-finnish İngilizce 0,96. Neden bildiklerini sınamadım.
- gpt2 Macarcada yalnız tek biçimde alışkanlık gösteriyor (J 0,58; kardeşlerde yok): "tek biçim" sayıldı, hücresi koşulmadı.
- **16 bit taşması:** SmolLM2-360M · Türkçe taramasında 400 istemin 22'sinde puan NaN çıktı; eşik hesaplanamadı ve J yanlışlıkla 0 göründü. 32 bitte yeniden taradım (J 0,81–0,88). O günden beri `analysis/eksik.py` ham puanlarda NaN da arıyor: `results/bench-dev` ve `results/bench-dev2` içinde **0** bozuk kayıt; harita kayıtlarında da yok.

## 3. Tam harita matrisi

Her modelin bildiği her kural bir kez ters öğretildi, bildiği diğer kurallar panel oldu: 44 hücrenin 44'ü koştu, ayrıca 2 denetim hücresi (toplam 46; 3'er tohum; Phi-4-mini 16 bit, diğerler 32 bit). Kaynak: `results/dev/k5_map/matris.md`. Görsel: `results/dev/k5_map/figures/harita_matris.png`. Sayılar hiç dokunulmayan biçimlerde yanlış oranı (%), önce → sonra.

### 3a. Üç ünlü uyumu dili (çok dilli modeller)

| Model | Düzeltilen | Aynı kuralın diğer ekleri | Türkçe | Macarca | Fince | İngilizce | İspanyolca |
|---|---|---|---|---|---|---|---|
| mGPT | Türkçe | 9 → 98 | · | 0 → 26 | 6 → 20 | 4 → 5 | 8 → 11 |
| mGPT | Macarca | 1 → 97 | 7 → 22 | · | 6 → 21 | 4 → 5 | 8 → 8 |
| mGPT | Fince | 8 → 94 | 7 → 12 | 0 → 15 | · | 4 → 3 | 8 → 9 |
| Phi-4-mini | Türkçe | 7 → 73 | · | 2 → 23 | 12 → 17 | 3 → 4 | 16 → 13 |
| Phi-4-mini | Macarca | 2 → 71 | 5 → 16 | · | 12 → 32 | 3 → 6 | 16 → 11 |
| Phi-4-mini | Fince | 14 → 97 | 5 → 13 | 2 → 14 | · | 3 → 3 | 16 → 14 |
| Qwen3-1.7B | Türkçe | 7 → 88 | · | 4 → 40 | kurulamaz | 2 → 3 | 18 → 18 |
| Qwen3-1.7B | Macarca | 4 → 80 | 7 → 21 | · | kurulamaz | 2 → 9 | 18 → 20 |
| Qwen3-0.6B | Türkçe | 11 → 77 | · | 2 → 23 | kurulamaz | 3 → 3 | 19 → 21 |
| Qwen3-0.6B | Macarca | 1 → 72 | 8 → 25 | · | kurulamaz | 3 → 3 | 19 → 20 |

### 3b. Yalnız İngilizce görevlerde kullandığım modeller ve tek dilli Türkçe modeller

| Model | Düzeltilen | Aynı kuralın diğer ekleri | Türkçe | Macarca | İngilizce | İspanyolca |
|---|---|---|---|---|---|---|
| SmolLM2-1.7B | Türkçe | 12 → 45 | · | 4 → 14 | 2 → 2 | – |
| SmolLM2-1.7B | Macarca | 3 → 40 | 10 → 17 | · | 2 → 2 | – |
| SmolLM2-360M | Türkçe | 12 → 68 | · | 16 → 28 | 1 → 1 | – |
| SmolLM2-360M | Macarca | 17 → 32 | (panel yok) | · | 1 → 1 | – |
| OLMo-2-1B | Türkçe | 18 → 82 | · | 11 → 23 | 2 → 2 | 23 → 25 |
| OLMo-2-1B | Macarca | 9 → 34 | 16 → 18 | · | 2 → 1 | 23 → 22 |
| turkish-gpt2 | Türkçe | 16 → 98 | · | 22 → 45 | 8 → 11 | – |
| turkish-gpt2 | Macarca | 23 → 42 | 18 → 20 | · | 8 → 11 | – |
| turkish-gpt2-medium | Türkçe | 21 → 99 | · | 17 → 32 | 5 → 8 | – |
| turkish-gpt2-medium | Macarca | 20 → 26 | 20 → 21 | · | 5 → 4 | – |
| turkish-gpt2-large | Türkçe | 16 → 98 | · | 18 → 39 | 5 → 5 | – |
| turkish-gpt2-large | Macarca | 20 → 34 | 16 → 16 | · | 5 → 5 | – |

SmolLM2 ve OLMo'da ve Türkçe modellerin Macarca hücrelerinde aynı kuralın diğer eklerine yayılma kısmi (sonraki yanlış oranı %26–82); Türkçe modellerin kendi dilinde tam (%98–99). Tek dilli Türkçe modellerde Türkçe → Macarca yönünde artış var, Macarca → Türkçe yönünde yok.

### 3c. İlgisiz kural düzeltilince (İngilizce ya da İspanyolca ters öğretildi)

- **İngilizce düzeltilince** diğer kurallardaki artış, panel bakılan 11 modelde en çok 4,5 puan oldu (Phi-4-mini'de Fince +4,5; Qwen3-0.6B'de İspanyolca +4,3; diğerler 3,3 ve altı).
- **İspanyolca düzeltilince** ünlü uyumu panellerindeki artış en çok 3,6 puan oldu (OLMo'da Türkçe). İngilizce özne–fiil uyumu iki modelde arttı: Qwen3-1.7B +10,3 puan (2 → 13), Phi-4-mini +9,3 (3 → 12); diğer üçünde 1,2 puan ve altı (mGPT, Qwen3-0.6B, OLMo).

### 3d. "Ortak harf" denetimi

Fince eklerin hepsi a/ä ile kurulur; Türkçe ve Macarca eklerle kalın değişke (a) ortaktır. Macarcada başka ünlülerle çalışan ek (*-ból/-ből*; ó/ő) ters öğretildi:

| Model | Türkçe | Fince | İngilizce | İspanyolca |
|---|---|---|---|---|
| mGPT | 7 → 22 | 6 → 16 | 4 → 5 | 8 → 7 |
| Phi-4-mini | 5 → 28 | 12 → 29 | 3 → 3 | 16 → 14 |

## 4. Değişim kurala mı özgü? Yeni denetimler

Her başka-kural paneline iki ölçüm ekledim: o dilin **kuralla ilgisiz kelime çiftleri** (o dilin kendi cümlelerinde) ve o dilin **gerçek kelimeleri**. Kaynak: `results/dev/k5_map/kayma.json` (46 hücre, ters yön). Kayma: sınıf ayrımının ortalama mutlak değişimi (logit).

| Grup | Çift | Kayma (logit) | Dokunulanın payı | Aynı yönde | Tohumlar aynı yönde | Yanlış % önce → sonra |
|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 188 | 12,18 | %39 | 0,99 | 0,99 | 9 → 81 |
| Listede olmayan fiiller (İngilizce) | 219 | 9,34 | %31 | 1,00 | 0,83 | 9 → 78 |
| Gerçek kelimeler (aynı kural) | 234 | 7,13 | %24 | 1,00 | 0,99 | 5 → 42 |
| Başka dilde benzer kural | 158 | 2,64 | %7 | 0,96 | 0,95 | 9 → 23 |
| O dilin gerçek kelimeleri | 158 | 1,89 | %5 | 1,00 | 0,98 | 5 → 11 |
| Kuralla ilgisiz çiftler (aynı dil) | 163 | 1,05 | %4 | 0,02 | 0,70 | – |
| Başka dilde ilgisiz kural | 414 | 0,32 | %1 | 0,25 | 0,60 | 9 → 10 |
| İlgisiz kurallı dilin gerçek kelimeleri | 414 | 0,27 | %1 | 0,12 | 0,64 | 4 → 5 |
| Benzer kurallı dilin ilgisiz çiftleri | 96 | 0,23 | %1 | 0,26 | 0,60 | – |
| İlgisiz kurallı dilin ilgisiz çiftleri | 317 | 0,13 | %0 | 0,03 | 0,63 | – |

**K3'teki bir ifadenin düzeltilmesi.** K3'te "kuralla ilgisiz çiftlerin ham hareketi ≈ 0,02" yazmıştım. Bu, dokunulan biçimin çok büyük hareketine oranla doğrudur; ama "ilgisiz çiftler hiç oynamıyor" anlamına gelmez. Bu çiftler ortalama 1 logit kayıyor; özgün ayrımları sıfıra yakın olduğu için J'leri ortalama 0,26 oynuyor. Kural üyelerinden farkı: kayma çok daha küçük ve **yönü tutarsız** (aynı yönde 0,02; tohumların aynı yöne gittiği çiftlerin oranı 0,70; kural üyelerinde 0,99).

## 5. Ana sınama takımı: Fince ve ürün yorumu

Kaynak: `python -m nester.bench.report results/bench-dev --ek results/bench-dev2` (5 tohum; J birimi, en büyük olası etki 2).

| Hücre | Yayılma (korumasız) | Koruma kendi biçimini | Koruma diğer biçimleri |
|---|---|---|---|
| mGPT · Fince (40/40 iş) | +0,96 [+0,92, +0,99] | +1,73 [+1,62, +1,84] | +0,08 [+0,03, +0,12] |
| OLMo-2-1B · ürün yorumu | +0,65 [+0,30, +1,00] | +1,35 [+0,96, +1,73] | +0,54 [+0,22, +0,87] |
| Qwen3-0.6B · ürün yorumu | +0,71 [+0,52, +0,89] | +1,27 [+0,90, +1,64] | +0,35 [+0,26, +0,44] |

Ürün yorumu hücreleri iki klasörden **birleşiktir**: OLMo'da 3–4. tohumlar eski kökten, 0–2. tohumlar yeni kökten; Qwen3-0.6B'de 0. tohum eski, 1–4. tohumlar yeni kökten. Rapor birleştirmeyi şu sınamalarla yapar: oturum anahtarları yalnız kod özetinde farklı; özgün modelin puanları ve iki kökte de bulunan eğitimsiz işler (8 ve 4 iş) **birebir aynı**; her tohumun eğitimli işleri tek kökten. gpt2 · ürün yorumu hücresi cetveli geçemediği için yoruma alınmaz (bu, önceki koşulardan bilinen durumdur).

## 6. Denetim aracı ve ön bakışın sınanması

Araç: `tools/denetim.py` (belge: `docs/10_tool.md`). Yeni bir eğitim yöntemi değildir; ölçer ve raporlar. Ön bakışın uyarısı = grubun bağlanması, ilgisiz çiftlerin en yükseğinin üstünde. Kaynak: `results/dev/k5_map/reports/on_bakis_ozeti.md` (ters yön, 32 bit, ilgisiz çifti kurulabilen 35 hücre, 241 grup).

| | Sonra değişti | Sonra değişmedi |
|---|---|---|
| Ön bakış uyardı | 113 | 85 |
| Ön bakış uyarmadı | 4 | 39 |

- Değişen grupların önceden uyarılmış olanı: 113/117 (%97). Uyarılanların gerçekten değişeni: 113/198 (%57). Uyarılmayanların değişmeyeni: 39/43 (%91).
- Sıra uyumu (Spearman, çift düzeyinde; 40 hücre): ortanca +0,78; en düşük −0,03 (Qwen3-1.7B · İspanyolca), en yüksek +0,92.
- İlk iki küçük kümede kaçırılan grup yoktu (36/36 ve 24/24); tam matriste 4 grup kaçtı. Eşik seçilmedi; kural parametresizdir. Yine de bu sayılar geliştirme verisindedir.

## 7. Tekrarlanabilirlik: grafik işlemcide eğitim birebir tekrarlanmıyor

Ürün yorumu hücrelerini birleştirirken rapordaki öz sınama bir fark yakaladı; ardından ayrı bir deneme yaptım (`results/dev/k6_repeatability`; Qwen3-0.6B, `lora`, tohum 0, Colab T4, 16 bit, aynı kod).

| Karşılaştırma | Özgün model | LoRA: en büyük J farkı (ürün yorumu / Türkçe) | İşaret uyumu |
|---|---|---|---|
| Aynı kod, aynı tohum, iki koşu (a–b) | birebir aynı | 0,115 / 0,095 | 0,95 / 0,97 |
| PyTorch belirli kipi, yalnız uyarı (c–d) | birebir aynı | 0,025 / 0,170 | 0,93 / 0,94 |
| Eski kod özeti (97eaa6f7) ile yeni koşu (eski–a) | birebir aynı | 0,090 / 0,105 | 0,96 / 0,94 |

- **Olgu:** Eğitimsiz her şey (özgün model, ayna, silme, rastgele yön, çıkış düzenlemesi) koşudan koşuya birebir aynı. Eğitimli işler aynı kod ve tohumla bile birebir aynı değil; tek bir işte kardeş biçimlerin J'si 0,1–0,17 oynayabiliyor.
- **Kod değişikliği mi?** Eski kod ile yeni kod arasındaki fark, aynı kodun iki koşusu arasındaki farkla aynı büyüklükte. İşlemcide (Mac, 32 bit) aynı iş yeniden koşulunca puanlar birebir aynıydı (`results/dev/k4_code_equivalence/karsilastirma_87f2e8ad.json`).
- **Neden:** PyTorch 2.14 belgesi ("CUDA Scaled Dot Product Attention") dikkat işleminin grafik işlemcideki hızlı çekirdeklerinin geri yayılımının belirli olmadığını, "yalnız uyarı" kipinde de böyle kaldığını yazıyor; koşu günlüğündeki uyarı da bunu söylüyor.
- **Sonuçlara etkisi:** Tek bir işin sayısı son basamağına kadar tekrar edilemez; bu yüzden karşılaştırmalar tohumlar üzerinden güven aralığıyla verilir. Aralıklar bu oynamayı zaten içerir (her iş bir kez koşmuştur). Tohum içi eşleştirme veri sırasını ve başlangıç ağırlıklarını ortak tutar, koşu gürültüsünü tutmaz.
- **Katı belirli kipte birebir tekrar var.** PyTorch'un belirli kipi "yalnız uyarı" yerine "hata ver" olarak açılınca aynı işin iki koşusu **birebir aynı** çıktı (e–f: ürün yorumu ve Türkçe; puan farkı 0, yol aynı). Süre farkı küçük: Türkçe işi 68–81 sn (olağan 63–66), ürün yorumu 108–111 sn (olağan 105).
- **Seçenek olarak eklendi:** `NESTER_BELIRLI=1 CUBLAS_WORKSPACE_CONFIG=:4096:8` ile koşan her betik katı belirli kipte çalışır (`nester/model.py`); kip bildirime ve koşu anahtarına yazılır, olağan kayıtlarla aynı klasöre yazılamaz. Doğrulayıcı deney de bu kipte koştu. Kod özeti `2b2cb30327083ca7` oldu; olağan kipte davranış değişmedi (Mac'te yeniden koşu birebir aynı: `results/dev/k4_code_equivalence/karsilastirma_2b2cb303.json`).
- **Seçeneğin sınanması** (T4, aynı komut iki kez; `results/dev/k6_repeatability/karsilastirma_belirli_*.json`): koruma işleri (Qwen3-0.6B, 16 bit, üç eğitimli iş), harita hücresi (Qwen3-0.6B 32 bit ön bakışlı; mGPT 32 bit; Phi-4-mini 16 bit) ve öngörü betiği (iki görev) iki koşuda **birebir aynı** (karşılaştırılan sayılarda en büyük fark 0). Katı kip hiçbir yolda "belirli sürümü yok" hatası vermedi.
- **Bu sınama bir hata yakaladı:** `analysis/radar.py` içinde yalnız grafik işlemcide çalışan bir satırda yanlış işlev adı vardı; betik ilk hücreyi yazdıktan sonra hata veriyordu. Daha önce yalnız işlemcide koştuğu için görünmemişti. Düzelttim, testini ekledim ve grafik işlemcide iki görevle doğruladım.

## 8. Sınırlılıklar

- Hepsi geliştirme koşusu; harita hücreleri 3 tohumlu. Doğrulayıcı deney ayrıdır (`preregistration/`).
- Ana sınama takımı (koruma deneyleri, 5 tohum) 53 hücrenin 28'inde tam (ikisi, ürün yorumu hücreleri, iki klasörden); kalan 25'i birim bütçesi yüzünden koşmadı (`kapsam.md` içinde "koşmadı").
- SmolLM2-360M'in İngilizce ve Macarca hücrelerinde Türkçe paneli, gpt2-finnish'in Fince hücresinde İngilizce paneli yok (o kurallar bilindiği anlaşılmadan önce koştular).
- Phi-4-mini 16 bitte koşuyor; ön bakışı yok. Fince yalnız üç modelde ölçülebiliyor.
- "Biliyor" eşiği (0,5) ve araçtaki etiket eşikleri (3 ve 10 puan) geliştirme kabulleridir.

## 9. Düzeltme ve uyarı (25 Aralık 2026, akşam)

Aynı gün projeyi kendi içinde yeniden sınadım. Bu nottaki tabloları okurken üç şey bilinmeli; ayrıntı ve sayılar `K7_dose_response.md` ile `results/dev/k5_map/beceri.md` içindedir.

- **Tablolar yalnız eğitimin SONUNU gösterir.** Bölüm 3 ve 4'teki "önce → sonra" sayıları 160. adımda ölçüldü. Yol boyunca ölçünce, başka dildeki benzer kuralın düzeltmenin ortasında çok daha fazla bozulduğu, sonra kısmen toparlandığı görüldü. Buradaki sayılar yanlış değildir; ama olayın en büyük kısmını göstermez.
- **Doz denetimsizdi.** Bütün hücreler aynı adım sayısıyla eğitildi; dokunulan biçimin sonda vardığı doz hücreden hücreye 5,6 kat değişiyor (en az 2,7; en çok 15,2). Bölüm 4'teki "dokunulanın payı" dozdan bağımsız bir ölçü değildir (doz büyüdükçe pay küçülüyor); modeller arası pay karşılaştırmaları buna bağlıdır.
- **Bölüm 6'daki ön bakış sayımı zayıf bir kanıttır.** Uyarı kuralının doğruluğu %63; modele hiç bakmayan "kural türü benzerse uyar" kuralının doğruluğu %91. Sıra uyumunda (ortanca +0,78) modele bakmayan grup ortalaması da +0,76 veriyor. Ön bakışın gerçek katkısı, grup türüne göre ayarlandığında görülüyor (ortalama mutlak hata 0,055'ten 0,044'e); küçüktür.
