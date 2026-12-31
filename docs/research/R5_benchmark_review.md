# R5: Sınama takımının ilk denetimi (23 Aralık 2026)

SpreadBench'in ilk sürümünü, geliştirme koşuları daha başlarken, ayrı bir otomatik denetimden geçirdim. Üç soru vardı: kod doğru mu, ölçtüğünü söylediği şeyi mi ölçüyor, benzeri var mı? Bu sayfa bulguları ve onlardan sonra değişenleri özetler. Bugünkü sürüm (1.1) `docs/09_spreadbench.md` içinde anlatılır.

## 1. Bulgular ve düzeltmeler

| Bulgu | Önemi | Ne yaptım |
|---|---|---|
| İç özelliğin ölçüsü (φ), düzenlemenin yapıldığı katmanda düzenlemeden **önceki** değeri okuyordu; ayna ve silmede her zaman +1 görünüyordu | kritik | Ölçümde düzenlenmiş değer okunuyor (`nester/model.py::capture_after_edit`); φ yalnız keşif amaçlı ve "özgün yöndeki izdüşüm" diye adlandırılıyor |
| Oran ölçüsü (ρ), bütün kelimelere aynı cevabı veren modeli "ters dönmüş" gösterebiliyordu | kritik | Karar ölçüsü J oldu (hep aynı cevap = 0); ρ yardımcı ölçü |
| Korunan kardeş, tohum numarasından türetiliyordu; biçim etkisi ile koruma etkisi ayrılamıyordu | kritik | Her kardeş, her tohumda korunuyor (biçim × tohum tam çaprazlı) |
| Koruma örneği eklemek aynı anda fazladan bir kayıp terimi açıyordu; etki, düzeltmenin zayıflamasından gelebilirdi | kritik | Plasebo koruma: aynı terim, aynı sayıda örnek, kuralla ilgisiz çift. Bütün koruma etkileri plaseboya göre |
| Ayarı farklı bir koşu aynı klasöre yazıp eski kayıtlarla karışabiliyordu | önemli | Koşu anahtarı (veri, duyarlık, tohum, kod özeti, model sürümü); anahtar farklıysa yazmayı reddeder |
| Kod özeti `nester/bench/` klasörünü kapsamıyordu | önemli | Bütün `nester/` ağacı özetin içinde |
| Kesilen koşuda ham puanlar kaybolabiliyordu | önemli | Önce ham puanlar, sonra kayıt; ikisi de geçici adla yazılıp yerine konuyor |
| Ekli dillerde bazı kelimeler, belirteçleyicinin gerçekte bölmediği yerden bölünerek puanlanıyordu | önemli | Yalnız belirteçleyicinin o yerden böldüğü kelimeler kullanılıyor |
| Cetvel yalnız dokunulan biçimde denetleniyordu | önemli | Biçim biçim denetleniyor; geçemeyen biçim elenir |
| Yayılma, sözcüklerin çıkıştaki benzerliğinden de gelebilirdi | önemli | `head` yöntemi: yalnız çıkış geometrisinden beklenen yayılma |
| Az tohumla yüzdelik özyükleme aralığı fazla dar | önemli | Tohum ortalamaları üzerinden t aralığı; üçten az tohumda aralık verilmiyor |
| Tek rastgelelik akışı, koruma örneği sayısı değişince eğitim sırasını da değiştiriyordu | küçük | Eğitim sırası, metin, havuz ve koruma için ayrı akışlar |
| Ürün yorumu görevi dilbilgisi görevleriyle aynı deney değildir (her biçimin kendi cümlesi var) | önemli | Ayrı görev olarak veriliyor; dilbilgisi sonuçlarıyla ortalanmıyor |

Denetim, doğru bulduklarını da yazdı: ters öğretme hedefleri, eğitim–koruma–doğrulama–sınama öğelerinin ayrıklığı, uyarlayıcı kapatılınca özgün modelin birebir geri gelmesi, kayıpların gradyanlarının sonlu farkla uyuşması, yöntemler arasında durum sızmaması.

## 2. Benzeri var mı?

Soru kısmen daha önce sorulmuş. **Söylenemeyecekler:** "koruma verisinin ilk doz–yanıtı", "KL korumasının düzeltmeyi daralttığını ilk kez gösterdik", "bir üyeyi korumanın diğerlerini de koruduğunu ilk kez gösterdik", "bir dilbilgisi kuralının ilk düzenlemesi", "dalga etkisinin ilk sınama takımı", "yeni ayna formülü".

**Taramada bulunamayan birleşim:** modelin ön eğitimde öğrendiği, kardeş biçimleri önceden sayılmış bir kuralda yalnız bir biçimi ters çevirmek; tek bir adı konmuş kardeşten alınan koruma örneklerini saymak; dokunulan, korunan ve korunmayan biçimleri işaretli ve bilinen müdahalelerle ayarlanmış bir ölçekte ayrı ayrı okumak; aynı düzeni beş dilde yinelemek. Bulunamaması, olmadığını göstermez.

| Kayıt | Çalışma | Bu projeyle ilişkisi |
|---|---|---|
| https://www.lesswrong.com/posts/ZXxY2tccLapdjLbKm/selective-generalization-improving-capabilities-while | Azarbal, Clarke, Cocola, Factor, Cloud (2025), Selective Generalization: Improving Capabilities While Maintaining Alignment | **Tasarımı en yakın çalışma:** bir üyeyi çevirir, birini korur, kalanına bakar. Eşleme yapaydır ve ince ayarla kurulmuştur; yalnız iki koruma dozu var |
| arXiv:2508.06249 | In-Training Defenses against Emergent Misalignment in Language Models (Kaczér ve ark.) | Koruma verisinin doz eğrisi yayımlanmış (eğitim verisinin yüzdesi olarak); koruma verisi genel güvenli sohbet, adı konmuş bir kardeş değil |
| arXiv:2602.07852 | Emergent Misalignment is Easy, Narrow Misalignment is Hard (Soligo, Turner, Rajamanoharan, Nanda; ICLR 2026) | KL korumasının düzeltmeyi daralttığını ve korumanın hiç korunmayan bir alana da geçtiğini gösterir; örnek sayısı değiştirilmiyor |
| arXiv:2606.06667 | The Piggyback Hypothesis of Generalization: Explaining and Mitigating Emergent Misalignment (Zhao ve ark.) | Koruma dozu ve ilgililiği var, ama hizalama davranışlarında ve veri oranı olarak; sayılmış kardeş biçim yok |
| arXiv:2611.10110 | Homeopathic Learning: Diluting poisoned fine-tuning data can strengthen its effect (Clarke ve ark.) | Rakip açıklama: koruma örnekleri düzeltmeyi seyreltmek yerine koşullu davranış öğretebilir; doz eğrisi tekdüze olmayabilir |
| arXiv:2402.06155 | Model Editing with Canonical Examples (Hewitt, Chen, Xie, Adams, Liang, Manning) | Alanı ve tarifi en yakın çalışma (LoRA, sıradan metinde KL, fiil uyumu). Seyrek fiillerin **doğru** çekimini öğretir; kardeş biçimlere bakmaz |
| arXiv:2601.09313 | Understanding or Memorizing? A Case Study of German Definite Articles in Language Models (Drechsel, Bytyqi, Herbold) | Soruyu en yakın soran çalışma: çekim tablosunun bir gözündeki değişiklik diğerlerine yayılıyor mu? İnce ayar değil, gradyandan türetilen yön kullanır; koruma örneği yok |
| arXiv:2503.16401 | Exploring the Hidden Reasoning Process of Large Language Models by Misleading Them (Chen ve ark.) | Yanlış kuralı tek biçimde öğretip başka biçimde sınar; koruma verisi yok |
| arXiv:2503.11895 | Resolving UnderEdit & OverEdit with Iterative & Neighbor-Assisted Model Editing | Bir komşu olguyu korumanın diğer komşuları da koruyabildiğini gösterir; olgular üzerinde, doz eğrisi yok |
| arXiv:2010.05358 | Learning Which Features Matter: RoBERTa Acquires a Preference for Linguistic Generalizations (Eventually) (Warstadt ve ark., EMNLP 2020) | Karşı örnek dozu fikrinin dilbilimdeki eski kökü; düzeltmenin yayılmasıyla ilgili değil |
| https://cjlovering.github.io/pages/predicting-biases (ICLR 2021) | Predicting Inductive Biases of Pre-Trained Models (Lovering, Jha, Linzen, Pavlick) | Sınanabilir bir öngörü sunar: kaç koruma örneği gerekeceği, biçim kimliğinin ortak özelliğe göre ne kadar kolay okunduğuna bağlı olmalı |
| arXiv:2402.10893 | RLVF: Learning from Verbal Feedback without Overgeneralization (Stephan ve ark., ICML 2024) | Yakın kapsamlı kısıt istemleri adı dışında birer koruma örneğidir; küme boyu sabit |
| arXiv:2502.11441 | Which Retain Set Matters for LLM Unlearning? A Case Study on Entity Unlearning (Chang, Lee; Findings of ACL 2025) | Koruma kümesinin **türünün** önemli olduğunu gösterir (olguları unutturma) |
| arXiv:2307.12976 | Evaluating the Ripple Effects of Knowledge Editing in Language Models (Cohen ve ark., TACL 2024; RippleEdits) | Olgularda dalga etkisinin temel kaynağı; koruma dozu ve işaretli ölçek yok |
| arXiv:2512.04144 | RippleBench: Capturing Ripple Effects Using Existing Knowledge Repositories (Rinberg ve ark.) | Biçimce en yakın sınama takımı: yayılmayı özgün modele göre ölçer. Konu unutturma; düşüşün silinme mi ters dönme mi olduğunu ayıramaz |
| ACL Anthology 2025.findings-acl.164 ve arXiv:2604.08284 | RuleEdit: Towards Rule-Level Knowledge Generalization to Mitigate Over-Editing in Large Language Models (Zhou ve ark.); Distributed Multi-Layer Editing for Rule-Level Knowledge in Large Language Models (Wang ve ark., RuleEdit-200) | Adı ve çok biçimli yapısı örtüşür; ikisi de anılmalı. Yayılma orada amaçtır; koruma örneği yok |
| arXiv:2311.04900 | How Abstract Is Linguistic Generalization in Large Language Models? Experiments with Argument Structure (Wilson, Petty, Frank) | Tek biçimde öğret, diğerlerinde sına mantığı; yeni sözcük öğretir, var olan kuralı çevirmez |
| arXiv:1909.10579 | Using Priming to Uncover the Organization of Syntactic Representations in Neural Language Models (Prasad, van Schijndel, Linzen, CoNLL 2019) | Uyarlamadan sonraki yayılmayı ortak yapının cetveli olarak kullanan ilk çalışmalardan; LSTM modelleri |
| arXiv:2604.25891 ve arXiv:2603.04407 | Conditional misalignment: common interventions can hide emergent misalignment behind contextual triggers; Semantic Containment as a Fundamental Property of Emergent Misalignment (Saxena) | Yorum uyarısı: sınama istemlerinde yerinde görünen bir kardeş, eğitim cümlelerine benzeyen istemlerde ters olabilir |
| arXiv:2510.04340 ve arXiv:2510.05024 | Inoculation Prompting (Tan ve ark.; aynı fikir ayrıca Wichers ve ark.) | Koruma örneği kullanmadan yayılmayı sınırlamanın başka bir yolu; sınama takımında yok |
| arXiv:2507.16795 | Steering Out-of-Distribution Generalization with Concept Ablation Fine-Tuning (Casademunt ve ark.) | İç yönlere etki eden bir sınırlama yöntemi; sınama takımında yok |
| arXiv:2311.12786 | Mechanistically analyzing the effects of fine-tuning on procedurally defined tasks (Jain ve ark.) | "Davranış ters döndü, iç özellik yerinde" gözleminin öncülü |

## 3. Taramanın sınırları

Tarih 23 Aralık 2026; web araması ve 34 arXiv sorgusu. Metinlerin çoğu bir sayfa okuma aracıyla, ilk 100 bin karaktere kadar okundu; RuleEdit'in (2025.findings-acl.164) yalnız kayıt sayfası açıldı. Çalıştaylar, tezler ve İngilizce dışındaki yazın taranmadı.
