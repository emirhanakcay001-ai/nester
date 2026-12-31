# R4: İlk tasarımın kaynak taraması ve itirazları (23 Aralık 2026)

Otomatik bir tarama ile itiraz denetiminin özetidir. Projenin **ilk** tasarımına bakar. O tasarımda iki düzeltme yolunu karşılaştırıyordum: kapalı formüllü ağırlık düzenlemesi ("ayna") ve ince ayar (LoRA). Göstermek istediğim cümle "ayna kuralın kendisini, LoRA yalnız çıktıyı değiştirir" idi. Tarama bu cümlenin savunulamayacağını gösterdi. Bugünkü soru ("tek bir biçim düzeltilince değişiklik nereye kadar gider, bunu ne belirler?") bu itirazların ardından ortaya çıktı.

**Okuma düzeyi.** "Metnin büyük bölümü" yazanlar bir sayfa okuma aracıyla okundu; çoğunda sayfanın son bölümü alınamadı. "Özet" yazanlarda yalnız özet okundu. Bir çalışma bir iddiaya dayanak yapılmadan önce açılıp okunmalıdır.

## 1. Taramanın üç sonucu

1. **"İnce ayar yalnız çıktıyı değiştirir, özellik yerinde kalır" yeni değildir ve genel olarak doğru da değildir.**
   - Yayımlanmış çalışmalar iki yönde de sonuç veriyor: ince ayarın mevcut yeteneğin üstüne ince bir "sarmalayıcı" kurduğunu gösterenler (arXiv:2311.12786, 2401.01967, 2402.14811) ve LoRA'nın geniş genellediğini gösterenler (arXiv:2507.08218, 2506.11618, 2607.21356) var.
   - En yakın deney mantığı MisFT'tedir (arXiv:2503.16401): kural tek yüzey biçiminde değiştirilir, diğer biçimler sınanır; LoRA iyi taşır.
   - Hangi yöntemin daha iyi taşıdığı konusunda sonuçlar karışıktır (arXiv:2510.17941, 2511.05408, 2609.32355).
2. **Ünlü uyumunun nedensel yönü gösterilmişti.** arXiv:2609.04708, Türkçe -de/-da için gömme uzayında tek bir doğrusal yön buluyor ve uydurma belirteçlerle seçimi çeviriyor. Yapmadıkları: bir ekten hiç gösterilmeyen eklere geçiş, ağırlık düzeltmesi, diller arası geçiş, gerçek istisnalar. Sayı ve cinsiyet üzerinde müdahale çalışması çoktur (arXiv:2611.07283, 2610.07270, 2611.38802, 2601.09313). Bir dilde bulunan altuzayın başka dillerde de işlediği, tipolojik uzaklıkla zayıfladığı da biliniyor (arXiv:2608.28924).
3. **Ayna formülü yeni değildir.**
   - Aynı eşleme LEACE-Switch adıyla yayımlanmış (MidSteer, arXiv:2605.05220, Teorem 4.2). ROME'un güncelleme denklemi de uygun değerlerle aynı eşlemeyi verir (arXiv:2202.05262, denklem 2). Silme, LEACE'tir (arXiv:2306.03819).
   - Dilbilgisi özelliğini "aynalayarak" davranışa bakmak da yapılmıştı (AlterRep, arXiv:2105.06965; Hao & Linzen, arXiv:2310.15151).
   - Rastgele matrislerde iki formülün aynı sonucu verdiği sayısal olarak denetlendi (fark yaklaşık 1e-14).
   - Bu yüzden ayna projede yalnız **cetveldir** (`docs/05_math.md`).

## 2. İtirazlar ve ne yaptım

| İtiraz | Projedeki karşılığı |
|---|---|
| Ayna kuralın doğru etiketlerini görüyor, LoRA görmüyor; karşılaştırma eşit değil | Yöntem yarışını bıraktım. Ayna ve silme, düzeltme yöntemi değil, ölçünün ayarıdır |
| Başka eklere geçiş "özellik değişti" demek değildir; yalnız çıkış katmanını değiştiren düzenleme de geçiyor | "Özellik mi, çıktı mı" iddiasını bıraktım; yayılmanın kendisini ölçüyorum. Çıkış geometrisinin payını `head` yöntemi ayrıca gösteriyor |
| Koruma metni kuralın diğer eklerini içeriyor: LoRA'ya yayılmaması öğretiliyor | Koruma metninde kuralın geçtiği konumlar maskeleniyor. Koruması kapalı tarif ayrıca ölçüldü (K7 notu bölüm 6) |
| Dönme oranı, tek yanlı cevabı ve silinmeyi başarı gibi gösteriyor | Karar ölçüsü J: hep aynı cevap 0, silinme 0, tam ters −1 |
| Yer, rütbe ve ayar bütçesi eşit değil | Sonuç yöntemler arasında değil, aynı tarif içinde veriliyor; rütbe, katman ve öğrenme hızı sağlamlık hücrelerinde değiştirildi (K7 notu bölüm 8) |
| Durma kuralı yok; farklı güçte düzeltmeler karşılaştırılıyor | Doz ve duraklar (silinme anı, en kötü an, hedef anı, son) |
| Yalnız bir eke dokunuluyor | Başka biçime dokunulan altı hücre (K7 notu bölüm 8) |
| Kelimeler bağımsız örneklem değildir | Örneklem birimi tohum, hücre ve model ailesi; aralıklar küme özyüklemesiyle |
| Türkçeden Macarcaya geçiş, ortak harflerden gelebilir | Farklı ünlülerle çalışan Macarca ekler, iki yönde (K3 notu bölüm 7 ve 8); ilgisiz kural denetimi |
| Özellik, yüzey ipucuyla iç içe (son ünlü harf, çoğul -s, -o / -a) | Kısmen: yazılışı sınıfı ele vermeyen adlarla bağlam sınaması yaptım; ipucu bütünüyle ayrılmadı. Sınırlılıktır |
| Gerçek kelimelerde ve istisnalarda etkinin küçük olması, ayrımın başta büyük olmasından gelebilir | Gerçek kelimeleri ayrı grup olarak veriyorum; istisnalar üzerine bir iddia kurmadım |
| Denetimler zayıf (rastgele yön modeli neredeyse oynatmıyor) | Plasebo koruma, kuralla ilgisiz kelime çiftleri, ilgisiz kural, sıradan metin |
| Sayılar yalnız konsol günlüğünde duruyor | Her koşu ham puanlarını, özetini ve koşullarını dosyaya yazıyor; sonuç klasörleri elle düzenlenmiyor |
| Kapsam çok geniş | Tek soru; yöntem yarışı, kademeli düzeltme ve istem karşılaştırması çıkarıldı |
| Hipotezler ve eşikler, yeni kelimelerle ve en az bir görülmemiş modelle, önceden yazılmalı | Ön kayıtlı doğrulayıcı deney (`preregistration/README.md`) |

## 3. Diller için notlar

- **Fince:** -ssa, -sta ve -lla eklerinde sözlüksel istisna yok; istisna sınaması Fincede kurulamaz.
- **Yansız ünlüler:** Türkçede son ünlü belirleyicidir; Macarca ve Fincede *i* ve çoğu zaman *e*, önceki kalın ünlünün etkisini kesmez (*papírnak*, *kellossa*). Böyle gövdeler ayrı ele alınmalıdır.
- **İspanyolca:** *rojo / roja* gibi sıfatlar bazı modellerde tek belirteç değildir; *nuevo, bueno, alto* gibi sıfatlar kullanılır. -o ile biten dişil ad azdır.
- **Simetri:** sayı bilgisinin modelde "çoğul var / yok" biçiminde tutulduğunu bildiren çalışma var (arXiv:2611.07283); iki sınıfı simetrik saymak bir varsayımdır.
- **Denetlenmeyenler:** taşıyıcı cümleleri ve uydurma kelimeleri ana dili konuşan biri gözden geçirmedi. İspanyolca cinsiyetler iki sözlükten okundu; Real Academia Española sayfaları açılamadı.

## 4. Taranan kaynaklar

"Yakınlık", çalışmanın ilk tasarıma ne kadar benzediğidir.

| Kayıt | Başlık | Konu | Ne kadarı okundu | Yakınlık |
|---|---|---|---|---|
| arXiv:2105.06965 | Counterfactual Interventions Reveal the Causal Effect of Relative Clause Representations on Agreement Prediction (AlterRep) | ince ayar ve düzenleme, ayna | metnin büyük bölümü | yakın |
| arXiv:2202.05262 | Locating and Editing Factual Associations in GPT (ROME) | ayna | metnin büyük bölümü | yakın |
| arXiv:2306.03819 | LEACE: Perfect linear concept erasure in closed form | ayna | metnin büyük bölümü | yakın |
| arXiv:2310.15151 | Verb Conjugation in Transformers Is Determined by Linear Encodings of Subject Number | ince ayar ve düzenleme, ayna | metnin büyük bölümü | yakın |
| arXiv:2503.16401 | Exploring the Hidden Reasoning Process of Large Language Models by Misleading Them (MisFT) | ince ayar ve düzenleme | özet | yakın |
| arXiv:2601.09313 | Understanding or Memorizing? A Case Study of German Definite Articles in Language Models | ince ayar ve düzenleme, dilbilgisi | metnin büyük bölümü | yakın |
| arXiv:2605.05220 | MidSteer: Optimal Affine Framework for Steering Generative Models | ayna | metnin büyük bölümü | yakın |
| arXiv:2609.04708 | How Do Language Models Represent and Use Phonological Information for Allomorph Selection? | ince ayar ve düzenleme, dilbilgisi | metnin büyük bölümü | yakın |
| https://github.com/Atmyre/MidSteer | MidSteer kod deposu (yalnız README okundu) | ayna | yalnız kayıt | yakın |
| https://icml.cc/virtual/2026/poster/64719 | MidSteer, ICML 2026 poster sayfası (yayının kaydı) | ayna | yalnız kayıt | yakın |
| arXiv:2007.02598 | Reflection-based Word Attribute Transfer | ayna | metnin büyük bölümü | kısmen |
| arXiv:2204.08831 | Probing for the Usage of Grammatical Number | ince ayar ve düzenleme, ayna | özet | kısmen |
| arXiv:2205.07043 | Naturalistic Causal Probing for Morpho-Syntax | dilbilgisi | özet | kısmen |
| arXiv:2210.14328 | Causal Analysis of Syntactic Agreement Neurons in Multilingual Language Models | dilbilgisi | özet | kısmen |
| arXiv:2305.12798 | LM-Steer (sözcük gömmelerinin doğrusal dönüşümüyle yönlendirme; başlık teyit edilmedi) | ayna | metnin büyük bölümü | kısmen |
| arXiv:2307.12976 | Evaluating the Ripple Effects of Knowledge Editing in Language Models | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2307.15054 | A Geometric Notion of Causal Probing | ayna | metnin büyük bölümü | kısmen |
| arXiv:2309.12288 | The Reversal Curse: LLMs trained on "A is B" fail to learn "B is A" | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2311.03658 | The Linear Representation Hypothesis and the Geometry of Large Language Models | ayna | özet | kısmen |
| arXiv:2311.04900 | How Abstract Is Linguistic Generalization in Large Language Models? Experiments with Argument Structure | ince ayar ve düzenleme, dilbilgisi | özet | kısmen |
| arXiv:2311.12786 | Mechanistically analyzing the effects of fine-tuning on procedurally defined tasks | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2401.01967 | A Mechanistic Understanding of Alignment Algorithms: A Case Study on DPO and Toxicity | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2402.09631 | Representation Surgery: Theory and Practice of Affine Steering | ayna | metnin büyük bölümü | kısmen |
| arXiv:2402.14811 | Fine-Tuning Enhances Existing Mechanisms: A Case Study on Entity Tracking | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2403.10338 | Investigating grammatical abstraction in language models using few-shot learning of novel noun gender | dilbilgisi | metnin büyük bölümü | kısmen |
| arXiv:2405.02421 | What does the Knowledge Neuron Thesis Have to do with Knowledge? | dilbilgisi | metnin büyük bölümü | kısmen |
| arXiv:2407.12404 | Analyzing the Generalization and Reliability of Steering Vectors | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2409.10053 | Householder Pseudo-Rotation: A Novel Approach to Activation Editing in LLMs with Direction-Magnitude Perspective | ayna | metnin büyük bölümü | kısmen |
| arXiv:2410.09223 | The Same But Different: Structural Similarities and Differences in Multilingual Language Modeling | dilbilgisi | özet | kısmen |
| arXiv:2410.23054 | Controlling Language and Diffusion Models by Transporting Activations (Linear-AcT) | ayna | metnin büyük bölümü | kısmen |
| arXiv:2411.07990 | Derivational Morphology Reveals Analogical Generalization in Large Language Models | dilbilgisi | özet | kısmen |
| arXiv:2411.09003 | Refusal in LLMs is an Affine Function | ayna | metnin büyük bölümü | kısmen |
| arXiv:2501.06346 | Large Language Models Share Representations of Latent Grammatical Concepts Across Typologically Diverse Languages | ince ayar ve düzenleme, dilbilgisi | metnin büyük bölümü | kısmen |
| arXiv:2501.17148 | AxBench: Steering LLMs? Even Simple Baselines Outperform Sparse Autoencoders | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2502.11812 | Towards Understanding Fine-Tuning Mechanisms of LLMs via Circuit Analysis | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2505.00661 | On the generalization of language models from in-context learning and finetuning: a controlled study | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2505.11297 | Probing Subphonemes in Morphology Models | dilbilgisi | metnin büyük bölümü | kısmen |
| arXiv:2505.16002 | Causal Interventions Reveal Shared Structure Across English Filler-Gap Constructions | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2506.02132 | Model Internal Sleuthing: Finding Lexical Identity and Inflectional Features in Modern Language Models | dilbilgisi | metnin büyük bölümü | kısmen |
| arXiv:2506.10703 | Preserving Task-Relevant Information Under Linear Concept Removal (SPLINCE) | ayna | özet | kısmen |
| arXiv:2506.11618 | Convergent Linear Representations of Emergent Misalignment | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2507.08218 | Simple Mechanistic Explanations for Out-Of-Context Reasoning | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2509.12065 | Steering Language Models in Multi-Token Generation: A Case Study on Tense and Aspect | dilbilgisi, ayna | özet | kısmen |
| arXiv:2509.21993 | Bilinear representation mitigates reversal curse and enables consistent model editing | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2509.22072 | Fine-tuning Done Right in Model Editing | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2510.02324 | Hallucination reduction with CASAL: Contrastive Activation Steering For Amortized Learning | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2510.17941 | Believe It or Not: How Deeply do LLMs Believe Implanted Facts? | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2511.05408 | Steering Language Models with Weight Arithmetic | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2512.03676 | Different types of syntactic agreement recruit the same units within large language models | dilbilgisi | metnin büyük bölümü | kısmen |
| arXiv:2602.07852 | Emergent Misalignment is Easy, Narrow Misalignment is Hard | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2603.00425 | Weight Updates as Activation Shifts: A Principled Framework for Steering | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2603.02237 | Concept Heterogeneity-aware Representation Steering (CHaRS) | ayna | metnin büyük bölümü | kısmen |
| arXiv:2607.21356 | Emergent Misalignment Recruits a Pre-existing Persona Subspace | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2608.18545 | Shared Circuits for Shared Grammar: Tracing Subject-Verb Agreement Across Languages | ince ayar ve düzenleme, dilbilgisi | metnin büyük bölümü | kısmen |
| arXiv:2608.24988 | Does Fine-Tuning Undo Activation Steering? Behavioural Recovery Without Weight-Edit Reversal | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2608.28924 | Causal Interventions Reveal Typologically Organized Syntactic Mechanisms in Multilingual Language Models | dilbilgisi | metnin büyük bölümü | kısmen |
| arXiv:2609.18985 | Suppressed, Not Erased: A Representational Trace of Edited Facts Survives Even Weight-Free Knowledge Editing | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2609.32355 | Gradients for Interventions and Activation Values for Detection: Targeted Feature Learning in Language Models | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2610.07270 | Does the Model Use the Feature? Separating Steering from Mechanism in LLMs | dilbilgisi | metnin büyük bölümü | kısmen |
| arXiv:2610.24367 | WAQS: Weight Absorption for Quadratic Probing and Affine Steering | ayna | metnin büyük bölümü | kısmen |
| arXiv:2611.07283 | Encoding and Propagation of Grammatical Number in Large Language Models | dilbilgisi | özet | kısmen |
| arXiv:2611.12864 | Is Persona Generalization Predictable? | ince ayar ve düzenleme | özet | kısmen |
| arXiv:2611.34612 | Do We Really Need an LLM for Weight-Space Programming? A Unified Forward-Only Optimization Framework and Its Capability Boundaries | ayna | metnin büyük bölümü | kısmen |
| arXiv:2611.38802 | From Gender Priors to Contextual Disambiguation in MT: Causal Evidence of Gender Encoding in Attention Heads | dilbilgisi | metnin büyük bölümü | kısmen |
| arXiv:2611.40128 | Do You CARE to Generalize? Extracting Robust Concept Directions in LLMs | dilbilgisi | özet | kısmen |
| arXiv:2612.33654 | Affine Concept Fields: A Unified Framework for Activation Steering | ayna | metnin büyük bölümü | kısmen |
| https://aclanthology.org/2026.aacl-short.21/ | When Does Concept Erasure Change Behavior? | ayna | özet | kısmen |
| arXiv:1111.4804 | Two remarks on Normality Preserving Borel Automorphisms of R^n | ayna | özet | arka plan |
| arXiv:2306.05969 | Language Models Can Learn Exceptions to Syntactic Rules | dilbilgisi | özet | arka plan |
| arXiv:2308.04885 | Information-Theoretic Characterization of Vowel Harmony: A Cross-Linguistic Study on Word Lists | dilbilgisi | özet | arka plan |
| arXiv:2310.15113 | Counting the Bugs in ChatGPT's Wugs | dilbilgisi | özet | arka plan |
| arXiv:2410.12656 | Evaluating Morphological Compositional Generalization in Large Language Models | dilbilgisi | metnin büyük bölümü | arka plan |
| arXiv:2503.10679 | LinEAS: End-to-end Learning of Activation Steering with a Distributional Loss | ayna | özet | arka plan |
| arXiv:2506.23929 | IMPACT: Inflectional Morphology Probes Across Complex Typologies | dilbilgisi | metnin büyük bölümü | arka plan |
| arXiv:2509.05291 | Crosscoding Through Time: Tracking Emergence & Consolidation Of Linguistic Representations Throughout LLM Pretraining | dilbilgisi | özet | arka plan |
| arXiv:2604.17105 | How Tokenization Limits Phonological Knowledge Representation in Language Models and How to Improve Them | dilbilgisi | özet | arka plan |
| arXiv:2609.21179 | Not All Irregularity Is Equal: Causally Isolating a Rare Failure Mode in Japanese Morphological Inflection | dilbilgisi | metnin büyük bölümü | arka plan |
| arXiv:2612.01164 | Recoverability Is Not Rule Learning: A Diagnostic Framework for Phonological Probing of Speech SSL Models | dilbilgisi | özet | arka plan |

## 5. Taramanın sınırları

Sınırlı sayıda arXiv sorgusuna ve web aramasına dayanır; ACL Anthology, OpenReview, tezler ve İngilizce dışındaki yazın sistemli taranmadı. Semantic Scholar atıf hizmeti yanıt vermediği için MidSteer'e atıf yapan yeni çalışmalar eksik olabilir. "Bulunamadı", "yok" demek değildir.
