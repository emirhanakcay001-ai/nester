# Kaynaklar

Aşağıdaki "kayıt doğrulandı" ifadesi, 23 Aralık 2026'da arXiv kaydının (başlık, yazar, tarih) açıldığı anlamına gelir; makalenin tamamının okunduğu anlamına gelmez. "Özeti okundu" olanlarda yalnız özet okundu.

## 0. Tasarıma en yakın çalışmalar

Hepsinin arXiv kaydını (başlık, yazar, tarih, özet) 23 Aralık 2026'da açtım. "Bu projenin farkı" sütunu özgünlük taramalarına (`arastirma_notlari/R4_ilk_tasarim_taramasi.md`, `arastirma_notlari/R5_sinama_takimi_denetimi.md`) dayanır; bir iddiaya dayanak yapılmadan önce makalenin tamamı okunmalıdır.

| Çalışma | Ne yapıyor | Bu projenin farkı |
|---|---|---|
| Gaintseva ve ark., *MidSteer: Optimal Affine Framework for Steering Generative Models*, arXiv:2605.05220 | Kavram silme ile yönlendirmeyi birleştiren afin çerçeve; LEACE-Switch burada | Formül **onların**; burada yalnız cetvel olarak kullanılıyor |
| Belrose ve ark., *LEACE*, arXiv:2306.03819 | Kavramı kapalı formülle siler | Cetvelin sıfır noktası |
| Ravfogel ve ark., *Counterfactual Interventions Reveal the Causal Effect of Relative Clause Representations on Agreement Prediction* (AlterRep), arXiv:2105.06965 | Dilbilgisi özelliğini aynalayıp davranışı ölçer | Eğitimle düzeltme ve yayılma yok |
| Hao & Linzen, *Verb Conjugation in Transformers Is Determined by Linear Encodings of Subject Number*, arXiv:2310.15151 | BERT'te özne sayısının doğrusal kodunu değiştirir | Aynı |
| Chen ve ark., *Exploring the Hidden Reasoning Process of Large Language Models by Misleading Them* (MisFT), arXiv:2503.16401 | Kurala aykırı ince ayar yapıp genellemeye bakar | Kardeşler baştan sayılmış değil; plasebolu koruma yok |
| Soligo ve ark., *Emergent Misalignment is Easy, Narrow Misalignment is Hard*, arXiv:2602.07852 | Dar öğrenmenin geniş öğrenmeden zor olduğunu, KL cezasının daralttığını gösterir | Güvenlik davranışları; kesin cevap anahtarı yok |
| Kaczér ve ark., *In-Training Defenses against Emergent Misalignment in Language Models*, arXiv:2508.06249 | Eğitim sırasında savunmaları karşılaştırır | Koruma yüzdeyle; tek kardeş ve plasebo yok |
| Zhao ve ark., *The Piggyback Hypothesis of Generalization*, arXiv:2606.06667 | Yayılmayı sohbet kalıbının belirteçlerine bağlar | Sohbet kalıbı yok; dilbilgisi |
| Azarbal ve ark. (2025), *Selective Generalization: Improving Capabilities While Maintaining Alignment*, LessWrong | Bir üyeyi çevirip birini korur, korumanın taşmasına bakar | **En yakın çalışma.** Onlarda yapay eşleme, iki doz; burada ön eğitimde öğrenilmiş kurallar, plasebo, beş dil |
| Hewitt ve ark., *Model Editing with Canonical Examples*, arXiv:2402.06155 | Tek örnekle düzenleyip dağılım dışında sınar | Kardeşlere yayılma ayrı ayrı ölçülmüyor |
| Drechsel ve ark., *Understanding or Memorizing? A Case Study of German Definite Articles in Language Models*, arXiv:2601.09313 | Almanca tanımlıklarda kural mı ezber mi | Koruma ve doz yok |
| Kim & Lee, *How Do Language Models Represent and Use Phonological Information for Allomorph Selection?*, arXiv:2609.04708 | Ses bilgisinin ek seçiminde nasıl temsil edildiği | Düzeltmenin yayılması yok |

### 0b. Eğitimden önce öngörü ("radar") için en yakın çalışmalar (24 Aralık 2026)

Radarın formülü **yeni değildir**; aşağıdaki çalışmalar aynı fikri (özgün modelin gradyanlarından, eğitimden önce öngörü) daha önce ortaya koydu. Beş kaydın arXiv sayfasını 24 Aralık 2026'da açtım (başlık, yazar, tarih, özet); makalelerin tamamını **okumadım**. Ayrıntılı tarama: `arastirma_notlari/R6_radar_kaynak_taramasi.md` (otomatik tarama; oradaki diğer kayıtları ayrıca denetlemedim).

| Çalışma | Ne yapıyor | Bu projenin farkı |
|---|---|---|
| Hidekel & Raviv, *Tangent Geometry Structures Fine-Tuning Forgetting*, arXiv:2612.28623 (17 Aralık 2026) | LoRA ince ayarından **önce**, teğet çekirdekten hangi yeteneklerin oynayacağını sıralar; kırılgan yönleri kısıtlayarak unutmayı azaltır | **Yöntemde en yakın çalışma.** Onlarda cevap anahtarı kesin olan kural aileleri, koruma örneğinin seçimi ve "hangi koruma neyi korur" matrisi yok (özete göre) |
| Su & Zhang, *When Can First-Order Models of Fine-Tuning Bound Forgetting?*, arXiv:2609.32818 | Eğitimin başındaki birinci derece ölçümler tek tek olguların oynamasını çok iyi öngörür; ama doğrudan unutma öngörüsü tutmaz | Bu projedeki gözlemle uyumlu: radar koruma düzenini öngörüyor, yayılmanın büyüklüğünü öngöremiyor |
| Jung ve ark., *SAFE-DRIFT: Data Selection for Supervised Fine-tuning with Controllable Off-Target Drifts*, arXiv:2611.28560 | Hedef dışı kaymayı sınırlayacak biçimde **eğitim** verisi seçer (sönümlü doğal gradyan) | Burada eğitim verisi değil, koruma örneği seçiliyor ve kesin cevap anahtarıyla sınanıyor |
| Nadaf, *Emergent Misalignment Recruits a Pre-existing Persona Subspace*, arXiv:2607.21356 | İlk eğitim adımının, sonraki adımlardaki kaymayı haber verdiğini gösterir (güvenlik davranışları) | Dilbilgisi yok; koruma örneği seçimi yok |
| Ferrando & Costa-jussà, *On the Similarity of Circuits across Languages: a Case Study on the Subject-verb Agreement Task*, arXiv:2410.06496 | İngilizcede bulunan sayı yönü İspanyolcada fiilin sayısını çevirir (aktivasyon müdahalesi) | Burada ağırlık düzeltmesi (ince ayar) ve ünlü uyumu; diller arası sızıntı ölçümü |
| Qin ve ark., *Why Does New Knowledge Create Messy Ripple Effects in LLMs?* (GradSim), arXiv:2407.12828 | Gradyan benzerliği, bir bilgi düzenlemesinin ilgili bilgilere yayılıp yayılmayacağıyla ilişkilidir | Olgular; koruma yok. Kaydı yalnız R6 taramasında açıldı |

Koruma için gradyan izdüşümü fikrinin kökü sürekli öğrenme yazınındadır (GEM arXiv:1706.08840, A-GEM arXiv:1812.00420, OGD arXiv:1910.07104, EWC arXiv:1612.00796); bu dört kayıt yalnız R6 taramasında açıldı.

**Taramada bulamadıklarım** (bulunamaması, olmadığı anlamına gelmez): bir kural ailesinde "hangi koruma örneği hangi kardeşi korur" matrisinin ölçülmesi ve öngörülmesi; taşıyıcı biçim (have/has) gözlemi; bir dilde ters öğretilen kuralın başka dildeki benzer kurala sızmasının ince ayarla ölçülmesi; tek dilli ve çok dilli modeller arasındaki yayılma farkı.

### 0c. Doz, yol boyunca ölçüm ve tek adımlık ön izleme için en yakın çalışmalar (25 Aralık 2026)

25 Aralık'ta projeyi kendi içinde yeniden sınadım (`arastirma_notlari/K7_doz_yanit.md`). Oradan çıkan üç fikrin **hiçbiri tek başına yeni değildir**. Aşağıdaki kayıtların arXiv özet sayfaları 25 Aralık 2026'da açıldı (başlık, yazar, tarih, özet); makalelerin tamamı **okunmadı**. Ayrıntı ve arama sorguları: `arastirma_notlari/R7_doz_yanit_kaynak_taramasi.md`.

| Çalışma | Ne yapıyor | Bu projeyle ilişkisi |
|---|---|---|
| De Lange, van de Ven & Tuytelaars, *Continual evaluation for lifelong learning: Identifying the stability gap*, arXiv:2205.13452 (ICLR 2023) | Yeni görev öğrenilmeye başlanınca eski görevlerde başarı önce sert düşer, sonra toparlanır; yalnız görev sonunda ölçen bunu görmez | **"Önce bozulup sonra toparlanma" bilinen bir olgudur (kararlılık boşluğu).** Burada aynı olgu, bir kural düzeltmesinde ve başka dildeki benzer kuralda görülüyor |
| Hess, Tuytelaars & van de Ven, *Two Complementary Perspectives to Continual Learning*, arXiv:2311.04898 | Kayıp neredeyse kusursuz olsa bile geçici unutma olur; eniyileme yolunun kendisi önemlidir | Olgunun kayıptan değil yoldan geldiği görüşünü destekler |
| Luo, Lee, Saxe & Sclocchi, *Two Timescales of Forgetting in Fine-tuning of Language Models*, arXiv:2611.33302 | Yapay bir dilbilgisinde kuralların bir kısmıyla ince ayar: silinen kuralların üretimi hızlı bastırılır, temsilleri yavaş unutulur | **İnce ayar sırasında kural düzeyinde dinamiklere en yakın çalışma.** Toparlanma evresi, diller arası kısım ve ön izleme yok |
| Su & Zhang, arXiv:2609.32818 (yukarıda) | Birinci derece model yerelde çok iyi, bütün koşu boyunca tutmuyor | Ön izlemenin sınırı bununla uyumlu: yalnız silinme anına kadar |
| Nadaf, arXiv:2607.21356 (yukarıda) | İlk eniyileyici adımı sonraki kaymayı haber verir | Tek adımlık ön izlemenin çıkış noktası bilinen bir fikirdir |
| Liang & Yang, *Not Intruders, but Over-Amplified Directions*, arXiv:2612.03595 | Bitmiş güncellemeyi özgün ağırlıklara doğru küçültmek unutmayı azaltır | Güncellemeyi ölçeklemek biliniyor; burada tek adımlık güncelleme **büyütülerek** öngörü için kullanılıyor |
| Jin, *What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers*, arXiv:2612.02912 | Fisher ağırlıklı güncelleme boyu, görülmemiş eniyileyicilerde unutmayı öngörür | Başka bir öngörü ailesi; eğitimin sonunda değerlendirilir |
| Kassem ve ark., *Reviving Your MNEME*, arXiv:2507.21084 | Özgün ve bitmiş modeli karşılaştırarak yan etkiyi öngörür | Öngörü düzeltmeden **sonra** yapılır |
| Xiang ve ark., *Multilingual Unlearning in LLMs*, arXiv:2606.03291 (ICML 2026); Lizzo & Heck, arXiv:2601.06675; Dehghanpour Farashah ve ark., arXiv:2601.05641 | Bir dilde unutturulan **olgunun** diğer dillere geçişi | Dilbilgisi kuralı değil olgu; doz ekseni ve yol boyunca ölçüm yok |

**Taramada bulamadıklarım** (bulunamaması, olmadığı anlamına gelmez): düzeltmelerin "doz"a (düzeltilen biçimin kendi hareketine) göre eşitlenerek karşılaştırılması; kararlılık boşluğunun bir kural düzeltmesinde başka dildeki benzer kuralda, ilgisiz kural denetimiyle gösterilmesi; tek adımlık güncellemenin ölçeği büyütülerek silinme anındaki yan etkinin öngörülmesi ve gerçek yolla karşılaştırılması. Üçü de bilinen işlerden küçük adımlardır; "yeni yöntem" değil, "uygulama ve sınama" diye anılmalıdır.

### 0d. Eğitimden önce öngörü, korumalı düzeltme ve enerji için en yakın çalışmalar (28 Aralık 2026)

Aracın ikinci sürümünü kurarken yazına yeniden baktım. "Bir ince ayarın sonucunu eğitmeden önce kestirmek" ve "yan etkiyi eğitim sırasında bastırmak" fikirlerinin **ikisi de yayımlanmıştır**; araç bu fikirleri cevabı kesin bilinen bir düzenekte birleştirir ve görülmemiş modellerde sınar. Aşağıdaki kayıtların arXiv özetlerini 28 Aralık 2026'da okudum; makalelerin tamamını **okumadım**. Arama kaydı: `arastirma_notlari/R8_ongoru_ve_koruma_kaynak_taramasi.md`.

| Çalışma | Ne yapıyor | Bu projeyle ilişkisi |
|---|---|---|
| Wang ve ark., *From Data to Behavior: Predicting Unintended Model Behaviors Before Training*, arXiv:2602.04735 | Eğitim verisinin ortalama temsilini özgün modele katarak istenmeyen davranışı eğitmeden önce görür; ince ayarın gerektirdiği ekran kartı kaynağının yaklaşık yüzde 20'sini kullandığını bildirir | **"Yan etkiyi eğitimden önce öngörmek" sorusunda en yakın çalışma.** Bende çıktı, grup grup yanlış oranındaki değişimdir (puan) ve hata payı taşır; öngörücü geçmiş düzeltmelerden öğrenir, görmediği model ailelerinde sınanır |
| Luo ve ark., *TuneAhead: Predicting Fine-tuning Performance Before Full Training Begins*, arXiv:2606.17660 (ICML 2026) | Veri özellikleri ile kısa bir yoklama eğitiminden ince ayarın başarısını öngörür; tek bir modelde 1300'den çok koşu | **"Kısa prova"nın en yakın karşılığı.** Orada öngörülen görevin başarısı, model tektir; burada öngörülen başka kurallardaki yan etki, sınama başka model aileleridir |
| Luo, Wang & Tang, *A Risk Decomposition Framework for Pre-Hoc Fine-Tuning Prediction*, arXiv:2606.17649 (ICML 2026) | Öngörü hatasını azaltılamayan ve eniyilemeden gelen paylara ayırır; ne kadar yoklamanın yeteceğini kuramsal olarak inceler | Bendeki "sıfır adım yeter mi, prova ne katar?" karşılaştırmasıyla aynı soruya bakar |
| Swersky, Snoek & Adams, *Freeze-Thaw Bayesian Optimization*, arXiv:1406.3896 | Yarım eğitimlerin eğrilerinden sonu kestirir; eğitimi durdurmaya ya da sürdürmeye karar verir | Gauss süreciyle eğri uzatma ve "durdur ya da sürdür" fikrinin kaynağı |
| Barber ve ark., *Predictive inference with the jackknife+*, arXiv:1905.02928 | Dışarıda bırakılan örneklerdeki hatalardan öngörü aralığı kurar | Aralıklarım aynı düşünceyle, tek örnek yerine bütün bir model ailesini dışarıda bırakarak kurulur |
| Kaczér ve ark., arXiv:2508.06249 (bölüm 0; ICML 2026) | Eğitim sırasında KL ve başka savunmaları karşılaştırır | Hedefli korumamın kaybı bilinen bir araçtır (KL ile özgün modele bağlama); fark, neyin korunacağını öngörünün seçmesidir |
| Casademunt ve ark., *Steering Out-of-Distribution Generalization with Concept Ablation Fine-Tuning*, arXiv:2507.16795 | İstenmeyen kavramın yönünü eğitim sırasında keserek genellemeyi yönlendirir | Aynı amaca başka yol: orada temsil yönü kesilir, burada ayrı kelimelerde tercih tutulur |
| Sagawa ve ark., *Distributionally Robust Neural Networks for Group Shifts*, arXiv:1911.08731 | Eğitimde en kötü durumdaki gruba ağırlık verir | "Koruma cümlelerinin yarısı en çok kayan kurala" seçeneğinin dayanağı |
| Londe Ribeiro ve ark., *Sustainable Federated Fine-Tuning with LoRA*, arXiv:2611.16856 | LoRA ince ayarının enerjisini ölçer; az adımın benzer başarıyı kat kat az enerjiyle verdiğini bildirir | Erken durmanın enerji kazancıyla uyumlu; öngörü yok |

**Taramada bulamadıklarım** (bulunamaması, olmadığı anlamına gelmez): bir kural düzeltmesinin yan etkisini, öngörücünün hiç görmediği model ailelerinde ve ön kayıtla sınayan bir çalışma; öngörünün koruma kararını verdiği ve ikisinin enerjisinin birlikte ölçüldüğü bir döngü.

**Modeller ve veri:** Qwen3 (arXiv:2505.09388), SmolLM2 (arXiv:2502.02737), OLMo 2 (arXiv:2501.00656) kayıtları açıldı. GPT-2, Türkçe GPT-2, Macarca PULI-GPT-2 ve Amazon yorumları için model ya da veri kartı kaynak gösterilir.

Aşağıdaki bölümler ilk tasarımın taramasından kalmadır; arka plan için geçerlidir, ama "Bu projeden farkı" sütunu **ilk tasarıma** göre yazıldı.

## 1. İlk tasarımın yakın çalışmaları (ağırlığa yazma)

| Çalışma | Ne yapıyor | Bu projeden farkı | Durum |
|---|---|---|---|
| Skianis & Likas, *Weight-Space Programming Writes In-Context Learning and Matches Fine-Tuning in Language Models*, arXiv:2611.26841 | Örneklerin etkisini gradyansız ağırlığa yazıyor | Dilbilgisi kuralı, mekanizma ve kural pili yok | Kayıt doğrulandı |
| Yang, Wang, Bai, *Steering Out of the Loop: Does Weight-Space Programming Add Reasoning Ability?*, arXiv:2611.38097 | Ağırlık düzenlemesinin kazancının çoğunun "açığa çıkarma" olduğunu gösteriyor | Burada aynı soru, doğru cevabı kesin ve hiç görülmemiş bir davranışla soruluyor | Özeti okundu |
| Zhu & Khalili, *WAQS: Weight Absorption for Quadratic Probing and Affine Steering*, arXiv:2610.24367 | Yönlendirmeyi ağırlığa gömüyor | Kural, genelleme ve ezber ayrımı sınanmıyor | Kayıt doğrulandı |
| Yin ve ark., *Compiling Activation Steering into Weights via Null-Space Constraints for Stealthy Backdoors*, arXiv:2604.12359 | Yönlendirme yönünü, temiz girdilerde etkisiz kalacak biçimde ağırlığa yazıyor (güvenlik bağlamı) | Koruma fikrinin akrabası; amaç ve sınama farklı | Özeti okundu |
| Arditi ve ark., *Refusal in Language Models Is Mediated by a Single Direction*, arXiv:2406.11717 | Bir davranışın tek yönle belirlendiğini gösteriyor; yönü ağırlıktan çıkarıyor | Çıkarma değil ters çevirme; dilbilgisi kuralı | Kayıt doğrulandı |
| Pham ve ark., *Householder Pseudo-Rotation: A Novel Approach to Activation Editing in LLMs with Direction-Magnitude Perspective*, arXiv:2409.10053 | Aktivasyonu Householder yansımasıyla düzenliyor (uzunluğu koruyarak) | Güvenlik ölçütleri; kovaryansa duyarlı ve ağırlığa yazılan biçim yok | Özeti okundu |
| Singh ve ark., *Representation Surgery: Theory and Practice of Affine Steering*, arXiv:2402.09631 | En küçük kareler anlamında en iyi afin yönlendirme işlevlerini türetiyor | Eğik aynanın orada bulunup bulunmadığı teyit edilmedi | Özeti okundu |
| Belrose ve ark., *LEACE: Perfect linear concept erasure in closed form*, arXiv:2306.03819 | Bir kavramı kapalı formülle siliyor | Burada silme değil, iki sınıfın yer değiştirmesi var | Kayıt doğrulandı |
| Meng ve ark., *Locating and Editing Factual Associations in GPT*, arXiv:2202.05262; *Mass-Editing Memory in a Transformer*, arXiv:2210.07229 | Olguları rütbe-1 kapalı formülle düzenliyor; hedef vektörü gradyanla buluyor | Olgu değil kural; hedef gradyansız | Kayıt doğrulandı |
| Fang ve ark., *AlphaEdit: Null-Space Constrained Knowledge Editing*, arXiv:2410.02355 | Düzenlemeyi korunacak bilginin sıfır uzayına izdüşürüyor | Koruma teriminin akrabası | Kayıt doğrulandı |
| *Understanding or Memorizing? A Case Study of German Definite Articles in Language Models*, arXiv:2601.09313 | Almanca tanımlıklarda kural mı ezber mi sorusunu gradyan temelli bir yöntemle soruyor | Türkçe, ses kuralı, kapalı formüllü düzenleme, sıklık eğrisi | Özeti okundu |
| McLaughlin, Khurana, Merullo, *I Have No Mouth, and I Must Rhyme: Uncovering Internal Phonetic Representations in LLaMA 3.2*, arXiv:2508.02527 | Bir dil modelinde İngilizce ses temsillerini buluyor | Türkçe uyum kuralı ve yeniden yazma yok | Kayıt doğrulandı |
| Barman ve ark., *Recoverability Is Not Rule Learning: A Diagnostic Framework for Phonological Probing of Speech SSL Models*, arXiv:2612.01164 | Konuşma modellerinde ses bilgisinin okunabilmesinin kural öğrenildiğini göstermediğini savunuyor (başlığına göre) | Metin modeli ve nedensel düzenleme | Kayıt doğrulandı |
| Gidi ve ark., *Shared Circuits for Shared Grammar: Tracing Subject-Verb Agreement Across Languages*, arXiv:2608.18545 | Özne-yüklem uyumunun devrelerini diller arasında izliyor | Ses uyumu ve ağırlığa yazma yok | Kayıt doğrulandı |

## 2. Dayanılan yöntemler ve arka plan

- Marks & Tegmark, *The Geometry of Truth*, arXiv:2310.06824: sınıf ortalamaları farkıyla yön bulma.
- Park, Choe, Veitch, *The Linear Representation Hypothesis and the Geometry of Large Language Models*, arXiv:2311.03658.
- Turner ve ark., *Steering Language Models With Activation Engineering*, arXiv:2308.10248.
- Zou ve ark., *Representation Engineering*, arXiv:2310.01405.
- Li ve ark., *Inference-Time Intervention*, arXiv:2306.03341.
- Geiger ve ark., *Causal Abstractions of Neural Networks*, arXiv:2106.02997; *Finding Alignments Between Interpretable Causal Variables and Distributed Neural Representations*, arXiv:2303.02536.
- Wang ve ark., *Interpretability in the Wild: a Circuit for Indirect Object Identification in GPT-2 small*, arXiv:2211.00593.
- Hu ve ark., *LoRA: Low-Rank Adaptation of Large Language Models*, arXiv:2106.09685.
- Mazzawi ve ark., *Transmuting prompts into weights*, arXiv:2510.08734; Bhargava ve ark., *Prompt Baking*, arXiv:2409.13697; Liang ve ark., *Drag-and-Drop LLMs: Zero-Shot Prompt-to-Weights*, arXiv:2506.16406.
- Türkçe biçimbilimin davranışsal sınanması: Weissweiler ve ark., *Counting the Bugs in ChatGPT's Wugs*, arXiv:2310.15113; Ismayilzada ve ark., *Evaluating Morphological Compositional Generalization in Large Language Models*, arXiv:2410.12656; Saeed ve ark., *IMPACT: Inflectional Morphology Probes Across Complex Typologies*, arXiv:2506.23929; Astrach & Pinter, *Probing Subphonemes in Morphology Models*, arXiv:2505.11297.
- Mousi ve ark., *An Exploration of Knowledge Editing for Arabic*, arXiv:2507.09629: başka bir dilde olgu düzenleme.
- Enerji: Strubell, Ganesh, McCallum, *Energy and Policy Considerations for Deep Learning in NLP*, arXiv:1906.02243; Schwartz ve ark., *Green AI*, arXiv:1907.10597.

Hepsinin arXiv kaydı doğrulandı.

## 3. Teyit edilemeyenler

- Li, Rawlins & Smolensky (SCiL 2024): küçük bir yinelemeli ağda Türkçe ünlü uyumu. Sayfa açılamadı.
- Salhan & Voudouris (NeurIPS 2025 atölye sunumu): Türkçe uyumu nedensel yorumlanabilirlik için sınama örneği olarak öneriyor; deney görünmüyordu. Yalnız bir kısmı okundu.
- Türkçe dilbilgisi başvuru kitabı (ses uyumu kuralları ve istisnalar için): koddaki kurallar gerçek kelimelerle sınandı; dayanak olarak bir dilbilgisi kitabı ya da Türk Dil Kurumu kaynağı henüz gösterilmedi.
- İki yollu ("kelimeler ve kurallar") dil işleme kuramının klasik kaynakları: istisnaları tartışırken gerekir; henüz eklenmedi.

## 4. Arama kaydı

arXiv arayüzünde 22–23 Aralık 2026'da yapılan sorgular ve sonuç sayıları:

| Sorgu (özet) | Sonuç |
|---|---|
| Türkçe + mekanistik yorumlanabilirlik / aktivasyon yaması / nedensel izleme | 0 |
| "vowel harmony" + dil modeli + (nedensel, müdahale, mekanistik, yönlendirme) | 0 |
| model / ağırlık / bilgi düzenleme + (biçimbilim, dilbilgisi kuralı, çekim, uyum) | 8 kayıt; hiçbiri dilbilgisi kuralı düzenlemiyor |
| Householder / yansıma + aktivasyon yönlendirme | 10 kayıt; ilgili olan: arXiv:2409.10053 |
| daha önce: ağırlık uzayı programlama, yönlendirmeyi ağırlığa gömme, Türkçe biçimbilim | bölüm 1 ve 2'deki kayıtlar |

Bu tarama kapsamlı değildir (yaklaşık 20 sorgu, iki genel ağ araması). Çalışma bir yere sunulmadan önce aynı sorgular bir kez daha çalıştırılmalı; yeni bir yakın çalışma çıkarsa kaynakçaya eklenmeli ve fark yazılmalıdır.
