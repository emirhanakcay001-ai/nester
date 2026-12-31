# NEŞTER

**Emirhan Akçay** · [English](README.en.md) · [Canlı dene](https://huggingface.co/spaces/emirhanakcay/nester) · [Filmi izle](https://youtu.be/55f4mleSAms) · [Ölçümleri indir](https://huggingface.co/datasets/emirhanakcay/nester-results)

Bir dil modeline Türkçede **-lar** ile **-ler** arasındaki seçimi öğretsem, **-dan** ile **-den** arasındaki seçimi de değişir mi? Peki bu sırada modelin Macarcasına ne olur?

NEŞTER’de peşine düştüğüm soru bu. Bir hatayı düzelttikten sonra aynı soruyu tekrar sormak kolay. Benim asıl merak ettiğim, **modele hiç göstermediğim örneklerde neyin değiştiğini daha eğitimi bitirmeden görebilir miyim?** Bir de bunu görmek için ne kadar enerji harcamam gerekir?

Önce değişikliğin nereye yayıldığını ölçtüm. Sonra bu ölçümlerden yararlanarak bir düzenlemenin olası yan etkilerini tahmin eden, risk gördüğü kuralları koruyan ve sonucu ayrı kelimelerle kontrol eden bir araç geliştirdim.

## Bir örnek üzerinden dene

[Canlı demoyu aç](https://huggingface.co/spaces/emirhanakcay/nester). Model listesinden **Qwen3 0.6B**’yi seç. İspanyolca cinsiyet uyumunda *bajo / baja* çiftine bak. Aşağıdaki değerler, düzeltmeden sonra ayrı kelimelerle yaptığım kontrolden geliyor. Bu yüzden demodaki ilk taramayla birebir aynı olmalarını bekleme.

| Neye baktım? | Önce | Sonra |
|---|---:|---:|
| Eğitimde kullandığım *bajo / baja* çifti, yeni isimlerle | %49 | %1 |
| Eğitimde göstermediğim diğer sıfat çiftleri | %9,4 | %1,1 |

İlk satır düzeltmenin işe yaradığını gösteriyor. **Benim için ikinci satır daha ilginç.** Model, *nuevo / nueva* ve *alto / alta* gibi çiftlerde de daha az hata yapıyor. Öte yandan tek tek örneklere inince başka bir şey görüyorum. Ayrı bir kontrolde İngilizcedeki *do / does* hatası artmış. Sadece dil ortalamasını verseydim bu ayrıntı kaybolacaktı.

Bu örneği tek başına inceleyebilirsin. [Düzeltme raporunu oku](results/tool/Qwen3-0.6B-Base_es_gender_low_onar.md) veya [düzeltilmiş modeli ve LoRA uyarlayıcısını indir](https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender).

## Deneyde ne çıktı?

**28 Aralık 2026 · Beş model, 15 model ve kural eşleşmesi.** Değişikliğin izini sürebilmek için modelin bildiği bir biçimi bu kez bilerek ters öğrettim. Eğitim boyunca farklı anlarda ölçüm aldım. En fazla bozulmanın görüldüğü anda 15 eşleşmenin tamamında aynı kuralın diğer biçimlerindeki hata artışı 10 puan eşiğini geçti. İngilizcedeki sayı uyumunu değiştirince İspanyolcadaki etki, dört modelin dördünde de ters yöndekinden daha büyüktü.

13 beklentinin 10’u doğrulandı. Kısa provayla ilgili beklentim tuttu. İlgisiz kurallarla ilgili sonuç karışık kaldı (D7). Anlık tahmini basit ortalamadan ayırt edemedim (D8b). Dilin etkisini ölçen D4 için karar kuralının sınırlamasını ve A100 bellek farkını [deney notlarına](preregistration/sapmalar.md) yazdım.

[Ön kayıt](preregistration/on_kayit.md) · [13 karar ve hesapları](results/bench-confirm/karar.md) · [Deneyin nasıl yürüdüğü](preregistration/README.md)

## Araç ne kadar isabetli?

**29 Aralık 2026 · 18 yeni model.** 89 kaydın 86’sı önceden belirlediğim giriş koşullarını geçti. Aşağıdaki ilk üç satırda ters öğretme denemelerinin sonuçlarını, son iki satırda modelin gerçekten yanıldığı örneklerin onarımını gösteriyorum. Bir puanlık fark, 100 cümlede bir yanlış fazla ya da eksik demek.

| Ölçüm | Sonuç |
|---|---|
| Modele bakmadan benzer grupların ortalamasını kullanırsam | 11,5 puan tahmin hatası |
| Ağırlıkları değiştirmeden tahmin edersem | 8,4 puan tahmin hatası |
| Düzenlemenin ilk 20 adımını denersem | 6,2 puan tahmin hatası |
| Hatalı biçimi düzeltirsem | Yanlış oranı %31,7’den %0,3’e indi |
| Aynı kuralın eğitimde göstermediğim biçimlerine bakarsam | Yanlış oranı ortalama 14,5 puan azaldı |

![18 modelde tahmin edilen ve ölçülen hata değişimi](results/tool-evaluation/figures/ongoru_tr.png)

**Koruma neyi değiştirdi?** Ters öğretme denemelerinde, aracın riskli bulduğu kurallarda hata koruma kapalıyken ortalama 16,2 puan arttı. Koruma açıkken başlangıca göre 7,8 puan azaldı. Bu karşılaştırmayı aynı hedef ve aynı kelimelerle yaptım.

**Tahminin maliyeti ne?** Korumasız düzenlemeyi tamamlayıp ölçmenin GPU enerjisini 100 kabul edersek, eğitimsiz tahmin 2,5, kısa prova 25,1 harcadı. Bu hesabın dışında kalan işlemci, bellek ve soğutma giderlerini [enerji bölümünde](docs/10_tool.md) açıklıyorum.

**Nerede yanıldım?** %95’lik tahmin aralığı ölçümlerin %87’sini kapsadı. Koyduğum alt sınır %88’di. Ayrıca sonuçları gördükten sonra aynı 20 adımı kullanan basit bir doğrusal modeli denedim. Hatası 5,2 puandı. Eğitim yapmadan, sadece aynı iki kural arasındaki geçmiş değişimleri ortalayınca da 8,8 puan hata elde ettim. Ne 5,2 ile 6,2 arasındaki farkı ne de 8,8 ile 8,4 arasındaki farkı bu verilerle güvenilir biçimde ayırt edebildim. İlk 20 adımın çok bilgi taşıdığını gördüm. Bu bilgiyi kullanmanın en iyi yolunun benim yöntemim olduğunu gösteremedim.

[Aracın ön kaydı](preregistration/tool/on_kayit.md) · [Sekiz karar](results/tool-evaluation/karar.md) · [Model bazında ölçümler](results/tool-evaluation/ek.md) · [Sonradan eklediğim karşılaştırmalar](results/tool-evaluation/taban.md)

## Kendi bilgisayarında çalıştır

Sadece aracı kullanacaksan [Hugging Face paketini](https://huggingface.co/emirhanakcay/nester) indirebilirsin. Deney kodu ve kayıtları için Python 3.11 veya üzeri gerekiyor. Benim kullandığım ortamın sürümleri [requirements-mac.txt](requirements-mac.txt) içinde.

```bash
git clone --depth 1 https://github.com/emirhanakcay001-ai/nester.git
cd nester
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[llm,dev]"
```

Örnekteki modeli incelemek, sonucu tahmin etmek ve düzeltmeyi yeni bir klasöre kaydetmek için komutları sırayla çalıştırabilirsin. İlk kullanımda model indirilir.

```bash
.venv/bin/python -m nester.tool teshis --model Qwen/Qwen3-0.6B-Base --cikti runs/demo
.venv/bin/python -m nester.tool ongor --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low --cikti runs/demo
.venv/bin/python -m nester.tool duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low --cikti runs/demo
```

`ongor` komutuna `--sifir` eklersen eğitim adımı atmaz. Kayıtları ve testleri model indirmeden kontrol etmek için `make check` ve `make test` çalıştırabilirsin. [Kurulum](docs/03_setup.md) · [Komutlar ve raporlar](docs/10_tool.md) · [Klasör değişiklikleri](docs/layout.md)

## Projeyi nasıl okuyabilirsin?

[6,2 puanı kendin hesapla](docs/verification.md). Hangi satırları seçtiğimi ve 18 model ailesine nasıl eşit ağırlık verdiğimi adım adım gösterdim. Aynı sayfada ilk deneyin özgün kodu ile güncel sürümü ayrı ayrı denetleyebilirsin.

- **İlk kez bakıyorsan** [örnekli anlatımdan](guide/overview.md) başla. [Sonuç gezginini](guide/explorer.html) indirip tarayıcıda açarak ölçümleri çevrimdışı inceleyebilirsin.
- **Deneyi inceleyeceksen** [tasarımı](docs/01_design.md), [SpreadBench’i](docs/09_spreadbench.md), [doz–yanıt çalışmasını](docs/research/K7_dose_response.md) ve [kural ile dili nasıl ayırdığımı](docs/research/K9_rule_or_language.md) oku.
- **Koda gireceksen** [deney listesini](experiments/README.md), [araç kodunu](nester/tool/), [analizleri](analysis/) ve [sonuç dizinini](results/INDEX.md) birlikte kullan. [Belgelerin tamamını burada topladım](docs/README.md).

Çalışmanın kapsamı beş dilde altı dilbilgisi kuralı, küçük modeller ve belirli bir LoRA düzenlemesiyle sınırlı. Kelime üreteçleri, gerçek kelime kontrolleri ve kullandığım kaynaklar [araştırma notlarında](docs/04_research_practices.md). Bağımsız tekrar ya da hakem değerlendirmesi henüz yok.

## Lisans ve atıf

© 2026 Emirhan Akçay. [Kod MIT](LICENSE), [metinler, görseller ve ölçümler CC BY 4.0](LICENSE-CC-BY-4.0.md). Vikipedi metinleri CC BY-SA 3.0 ve GFDL, ürün yorumları Apache-2.0 kapsamındadır. [Model lisanslarını](models/INVENTORY.md) ayrı listeledim. Atıf bilgileri [CITATION.cff](CITATION.cff) dosyasında.
