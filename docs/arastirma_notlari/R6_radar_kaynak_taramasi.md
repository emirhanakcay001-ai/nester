# R6: "Radar" ve koruma örneği seçimi için kaynak taraması (24 Aralık 2026)

Otomatik bir kaynak taramasının dökümüdür. Amaç, projedeki beş fikrin yazında karşılığı olup olmadığını görmekti.

**Durum sözcükleri.** *Açıldı:* kayıt sayfası (arXiv özeti, ACL Anthology ya da arXiv'in HTML sürümü) açıldı; başlık, yazarlar ve özet sayfadan okundu. Aksi yazılmadıkça **yalnız özet** okundu, makalenin tamamı değil. Yayın yeri, sayfada yazdığı gibidir. *Açılmadı:* kayıt yalnız arama sonucunda görüldü; kaynak gösterilmez. Bir çalışma bir iddiaya dayanak yapılmadan önce açılıp okunmalıdır.

## 1. Eğitimden önce öngörü ve koruma düzeni ("radar")

| Çalışma | Yazarlar, yer ve yıl | Bağlantı | Durum | Ne yapıyor | Bu projenin farkı |
|---|---|---|---|---|---|
| Tangent Geometry Structures Fine-Tuning Forgetting | Hidekel, Raviv; arXiv, 17 Aralık 2026 (sayfada ICLR 2027'ye kabul yazıyor; alışılmadık derecede erken, teyit edilmeli) | https://arxiv.org/abs/2612.28623 | Açıldı (HTML; 112 bin karakterin ilk 100 bini) | Eğitimden önce, özgün modelden, LoRA ince ayarının hangi yetenekleri oynatacağını sıralar; görevler arası gradyan puanları ve `-K_AB (H_B K_BB + lambda I)^-1 g_B` kapalı formülünü kullanır. Koruma cezasında sabit çapa girdileri var. | Çapaları öngörü **seçmiyor**; davranış × koruma matrisi sınanmıyor (okunan bölüme göre). |
| SAFE-DRIFT: data selection with controllable off-target drifts | Jung, Liu, Pandia, Donnat; arXiv, Kasım 2026 | https://arxiv.org/abs/2611.28560 | Açıldı | Bir başvuru dağılımına duyarlı yönlerin ağırlığını azaltan, sönümlü doğal gradyanla kapalı formüllü güncelleme; bununla **eğitim** verisi seçer. | Koruma örneği değil, eğitim verisi seçiyor; davranış davranış koruma öngörmüyor. |
| A Theoretical Analysis of Catastrophic Forgetting through the NTK Overlap Matrix | Doan, Bennani, Mazoure, Rabusseau, Alquier; AISTATS 2021 | https://arxiv.org/abs/2010.04003 | Açıldı | Unutmanın görevlerin hizalanmasıyla arttığını teğet çekirdekle (NTK) gösterir; OGD/GEM türü izdüşümü çözümler. | Sürekli öğrenme sınamaları; dilsel davranış ya da koruma seçimi yok. |
| GEM / OGD / gradyanla yineleme örneği seçimi | Lopez-Paz, Ranzato (NIPS 2017); Farajtabar ve ark. (arXiv 2019); Aljundi ve ark. (NeurIPS 2019) | https://arxiv.org/abs/1706.08840 , https://arxiv.org/abs/1910.07104 , https://arxiv.org/abs/1903.08671 | Açıldı (GEM sayfasında yalnız başlık, yazarlar, yer) | Güncellemeyi bellek örneklerinin gradyanlarıyla sınırlar ya da izdüşürür; yineleme belleğini gradyan çeşitliliğine göre seçer. Projedeki `(I + mu C C^T)^-1 e` matematiksel olarak bu izdüşümün yumuşak (cezalı) hâlidir (alıntı değil, projedeki türetme). | Gradyanı eğitim **sırasında** kullanıyorlar; burada sonuç eğitimden önce öngörülüyor. |
| CLaRE: representational entanglement to predict ripple effects | Baser, Yildiz, Divakaran, Gurusamy; ACL Findings 2026 | https://aclanthology.org/2026.findings-acl.1469/ | Açıldı | Düzenlenmemiş modelden, bir düzenlemenin hangi olguları bozacağını öngörür; grafikle daha iyi koruma kümeleri kurmayı önerir. | Olgular üzerinde ileri yönlü etkinlikler; dilbilgisi biçimlerinde gradyana dayalı kapalı formül değil. |
| Why Does New Knowledge Create Messy Ripple Effects? (GradSim) | Qin, Zhang, Li, Yu, Ji; arXiv 2024 (v3 2025) | https://arxiv.org/abs/2407.12828 | Açıldı | Özgün modeldeki gradyanların kosinüs benzerliği, bir düzenlemenin ilgili bilgiye yayılıp yayılmayacağıyla ilişkilidir. | Yalnız ikili benzerlik; koruma örneği yok. |

İlgili olan ve açılan diğer kayıtlar: GRACE, unutturmada gradyanla tutma/unutma çekirdek kümesi seçimi (Bushipaka ve ark., https://arxiv.org/abs/2608.28361); MER, gradyan hizalanmasını aktarım ya da girişim olarak okuma (Riemer ve ark., https://arxiv.org/abs/1810.11910); dil modeli ince ayarının çekirdek görünümü (Malladi ve ark., ICML 2023, https://arxiv.org/abs/2210.05643).

**Sonuç:**
- (a) Eğitimden önce, özgün modelin gradyanlarından, diğer davranışların ne kadar oynayacağını öngörmek: **bilinen**.
- (b) Kapalı formülün kendisi: **bilinen** (çekirdek sırt bağlanımı, sönümlü doğal gradyan, yumuşak izdüşüm).
- (c) Tutma ya da yineleme verisini gradyanla seçmek: yöntem ailesi olarak **bilinen**.
- (d) "Hangi koruma örneği hangi davranışı korur" **matrisinin** tamamını öngörüp gerçek eğitimle sınamak: **bulunamadı** (bulunamaması, yeni olduğunu kanıtlamaz).
- (e) "Rastgele seçimin yaklaşık 3 katı koruma": yazında **bulunamadı**; aşağıdaki uyarıyla okunmalı.

**Uyarı (projenin kendi ölçümünden, `K2_radar_on_denemesi.md`):** önceden kaydedilen sınamada seçilen koruyucu yedi hücrenin dördünde en iyisiydi, birinde ikinci, ikisinde yanlıştı; bir hücrede (Qwen3-1.7B, Türkçe) rastgele seçimin ortalamasından kötüydü. "Yaklaşık 3 kat" genel bir yasa gibi söylenemez. Bunlar geliştirme koşularıdır.

## 2. "Taşıyıcı biçim" (koruma örneklerinin eşitsizliği)

| Çalışma | Yazarlar, yer ve yıl | Bağlantı | Durum | Ne yapıyor | Bu projenin farkı |
|---|---|---|---|---|---|
| Using Priming to Uncover the Organization of Syntactic Representations | Prasad, van Schijndel, Linzen; CoNLL 2019 | https://aclanthology.org/K19-1007/ | Açıldı | Tek bir sözdizimi yapısında ince ayar yapıp ilgili yapılardaki etkiyi ölçer; aktarım düzenlidir. | Koruma örneği yok. |
| Özne–fiil uyumunda düzenleme deneyi | yazarları teyit edilmedi; ICLR 2024 (OpenReview 2HJRwwbV3G) | https://openreview.net/pdf?id=2HJRwwbV3G | **Açılmadı** (sayfa tarayıcı denetimi istedi; yalnız arama sonucunda görüldü) | Arama sonucuna göre bir uyum düzenlemesi, düzenlenen özneyle sınırlı kaldı. | Açılıp okunmalı; göründüğünden yakın olabilir. |
| GEM / Aljundi (yukarıda) | | | Açıldı | Hangi bellek örneğinin güncellemeyi sınırlayacağı gradyan geometrisine bağlıdır; eşit olmayan koruma beklenir. | Adı konmuş bir dilsel eşitsizlik yok. |
| GRACE (yukarıda) | | | Açıldı | Bazı tutma alt kümeleri yararı diğerlerinden iyi korur. | Toplam yarar; kardeş biçimler değil. |
| Shared Circuits for Shared Grammar | Gidi, Almudévar, Park, Saphra, Marxer; arXiv 2026 | https://arxiv.org/abs/2608.18545 | Açıldı | Uyum devreleri 29 dilde kısmen ortaktır. | Hangi fiil biçiminin hangisini koruduğuna bakmıyor. |

**Sonuç:** koruma örneklerinin eşit korumadığı ve bunun gradyan geometrisini izlediği **kısmen bilinen** bir ilkedir. have/has korumasının do/does ve need/needs'e kadar uzandığı gözlemi: **bulunamadı**. Üç İngilizce model aynı beş fiili paylaşıyor; bu, üç bağımsız doğrulama değildir.

## 3. Dilbilgisi düzeltmesinin başka dile sızması

| Çalışma | Yazarlar, yer ve yıl | Bağlantı | Durum | Ne yapıyor | Bu projenin farkı |
|---|---|---|---|---|---|
| Similarity of Circuits across Languages (özne–fiil uyumu) | Ferrando, Costa-jussà; EMNLP Findings 2024 | https://arxiv.org/abs/2410.06496 | Açıldı | İngilizcede bulunan sayı yönü, **İspanyolcada** öngörülen fiilin sayısını çevirir (Gemma). | Ağırlık ince ayarı değil, etkinlik müdahalesi; ünlü uyumu değil, sayı uyumu. **Bu başlığın en yakın çalışması.** |
| LLMs Share Representations of Latent Grammatical Concepts | Brinkmann, Wendler, Bartelt, Mueller; arXiv 2025 | https://arxiv.org/abs/2501.06346 | Açıldı | Sayı, cinsiyet ve zaman için seyrek özyineli kodlayıcı özellikleri diller arasında ortaktır; silmek ya da yönlendirmek diller arasında etki eder. | İnce ayar ve kuralın ters çevrilmesi yok. |
| Causal Analysis of Syntactic Agreement Neurons in Multilingual LMs | Mueller, Xia, Linzen; CoNLL 2022 | https://aclanthology.org/2022.conll-1.8/ | Açıldı | Özbağlanımlı çok dilli modellerde uyum nöronları diller arasında örtüşür. | Yalnız nöron müdahalesi. |
| Structural Priming ... in Multilingual Language Models | Michaelov, Arnett, Chang, Bergen; EMNLP 2023 | https://arxiv.org/abs/2311.09194 | Açıldı | Bir dildeki yapı, başka dilde aynı yapıyı hazırlar. | Bağlam içi hazırlama; ağırlık değişmiyor. |
| Cross-Lingual Knowledge Editing in LLMs | Wang ve ark.; ACL 2024 | https://arxiv.org/abs/2309.08952 | Açıldı | Bir dilde düzenleyip başka dilde sınar. | Olgular; dilbilgisi kuralı değil. |

**Sonuç:** dilbilgisi özelliklerinin diller arasında ortak olduğu ve müdahalelerin diller arasında etki ettiği **bilinen** bir şeydir. Bir dilde bir kuralı ince ayarla ters çevirip başka dildeki benzer kuralı ölçmek (özellikle ünlü uyumu, Türkçeden Macarcaya): **bulunamadı**.

## 4. Tek adımlık yan etki haritası

| Çalışma | Yazarlar, yer ve yıl | Bağlantı | Durum | Ne yapıyor | Bu projenin farkı |
|---|---|---|---|---|---|
| Emergent Misalignment Recruits a Pre-existing Persona Subspace | Nadaf; arXiv 2026 | https://arxiv.org/abs/2607.21356 | Açıldı (özet; ilişki sayıları yalnız arama sonucunda görüldü) | Donmuş modelde ilk eniyileme adımının okuması, sonraki adımlarda yoklama davranışlarının nasıl oynayacağını haber verir. | Yoklamalar önceden seçilmiş; güvenlik davranışları, fiiller değil. |
| Tangent Geometry (yukarıda) | | https://arxiv.org/abs/2612.28623 | Açıldı | Neyin değişeceğini eğitimden önce sıralar, eğitimden sonra doğrular. | Listelenmiş yetenekleri sıralıyor. |
| When Can First-Order Models of Fine-Tuning Bound Forgetting? | Su, Zhang; arXiv 2026 | https://arxiv.org/abs/2609.32818 | Açıldı | Birinci derece model, olgu olgu değişimi yerelde iyi öngörür; bütün koşu boyunca doğrudan unutma öngörüsü tutmaz. | Anılması gereken bir sınır: projedeki "yayılmanın büyüklüğü tutmadı" gözlemiyle uyumlu. |
| From Data to Behavior | Wang ve ark.; arXiv 2026 | https://arxiv.org/abs/2602.04735 | Açıldı | İstenmeyen davranışları, ince ayardan önce eğitim verisinin etkinlik özelliklerinden öngörür. | Gradyana dayanmıyor. |
| Alignment Forecasting | Yueh-Han, Lee, Sucholutsky, Korbak; arXiv 2026 | https://arxiv.org/abs/2609.35805 | Açıldı | Eğitimden önce başarısızlık biçimlerini öngörmek için sınama takımı ve yöntem. | Hakem olarak dil modeli; kaba davranışlar. |
| How new data permeates LLM knowledge | Sun ve ark.; ICLR 2025 (yayın yeri arama sonucundan) | https://arxiv.org/abs/2504.09522 | Açıldı | Eğitimden önceki belirteç olasılığı, yeni bir metnin başka yerlere ne kadar sızacağını öngörür. | Tek sayılık öngörü; olgular. |

**Sonuç:** ilk adımla ya da birinci derece yoklamayla değişimi öngörüp eğitimden sonra denetlemek **bilinen** bir şeydir. Büyük bir aday havuzunu (ör. çok sayıda fiil çifti) tarayıp listede olmayan davranışları kendiliğinden **bulmak**: ayrı bir çalışma olarak **bulunamadı**; ama yukarıdaki çalışmalardan küçük bir adım ötededir. Yeni yöntem değil, uygulama denmelidir.

## 5. Tek dilli ve çok dilli modeller arasındaki yayılma farkı

| Çalışma | Yazarlar, yer ve yıl | Bağlantı | Durum | Ne yapıyor | Bu projenin farkı |
|---|---|---|---|---|---|
| Modelling the Morphology of Verbal Paradigms (Türkçe, İbranice) | Samo, Merlo; arXiv 2026 | https://arxiv.org/abs/2602.05648 | Açıldı | Tek dilli ve çok dilli modelleri çekim dizisi görevlerinde karşılaştırır; Türkçede ikisi de iyidir, İbranicede ayrılırlar (belirteçlemeye bağlı). | İnce ayar ya da düzeltmenin yayılması yok. |
| Mueller, Xia, Linzen (yukarıda) | | https://aclanthology.org/2022.conll-1.8/ | Açıldı | Tek dilli ve çok dilli modellerin uyum nöronlarını karşılaştırır. | Düzeltmenin yayılması yok. |
| Küçük iki dilli modellerde diller arası yapısal hazırlama | Arnett ve ark.; ACL 2025 | https://arxiv.org/abs/2503.03962 | Açılmadı (yalnız arama sonucu) | Hazırlamanın gücü dil benzerliğine ve veriye bağlıdır. | Hazırlama; düzeltme değil. |

**Sonuç:** **bulunamadı**. Model ailesi, boyu, belirteçleyicisi ve dil verisinin miktarı "tek dilli / çok dilli" ayrımıyla iç içedir; bu yüzden burada görülen fark bir gözlemdir, nedensel bir bulgu değildir.

## 6. Ayrıca bakılan kayıtlar

| Kayıt | Sonuç |
|---|---|
| arXiv:2602.07852 | Soligo, Turner, Rajamanoharan, Nanda, "Emergent Misalignment is Easy, Narrow Misalignment is Hard". Dar çözümü KL kaybı veriyor. https://arxiv.org/abs/2602.07852 (açıldı) |
| arXiv:2508.06249 | Kaczér ve ark., eğitim sırasında savunmalar; KL düzenlileştirmesi ve karıştırılacak verinin seçimi dahil. https://arxiv.org/abs/2508.06249 (açıldı) |
| arXiv:2606.06667 | Zhao ve ark., Piggyback hipotezi / belirteç düzenlileştirmeli ince ayar. https://arxiv.org/abs/2606.06667 (açıldı) |
| arXiv:2503.16401 (MisFT) | Chen ve ark., **yanlış kurallarla** ince ayar yapıp görülmemiş alanlara genellemeyi sınar. Kuralı ters öğretmeyle ilgili. https://arxiv.org/abs/2503.16401 (açıldı) |
| "Ünlü uyumu", arXiv:2609.04708 | Bu taramada numarasıyla aranmadı ve sonuçlarda çıkmadı; kaydı ayrı bir taramada açıldı (`docs/07_KAYNAKLAR.md`). |

## 7. Kullanılan aramalar

1. predicting side effects of fine-tuning language models before training using gradient inner products
2. which retain data to use to prevent collateral damage of fine-tuning: gradient similarity predicts which regularization examples protect which behaviors LLM 2026
3. Why does new knowledge create messy ripple effects in LLMs GradSim gradient similarity Qin 2024
4. arXiv 2602.07852 fine-tuning
5. emergent misalignment predicting unintended generalization from narrow fine-tuning before training influence gradient projection 2026 arXiv
6. empirical neural tangent kernel predicts how fine-tuning on one task changes behavior on other inputs language models closed-form prediction
7. fine-tuning one verb agreement form generalizes to other forms LLM morphological paradigm spillover LoRA grammatical rule reversal
8. cross-lingual transfer of grammatical rule edit: fine-tuning on one language changes syntax in another language
9. data attribution predict unintended behavior changes LoRA fine-tuning before training influence functions forecast side effects 2026
10. gradient-based selection of replay examples to protect specific capabilities during LLM fine-tuning, interference matrix
11. editing grammatical knowledge in language models: does editing subject-verb agreement for one verb affect other verbs
12. adaptation as priming: fine-tune on one syntactic construction, measure generalization to related constructions
13. Mueller Xia Linzen causal analysis of syntactic agreement neurons multilingual language models
14. vowel harmony language models mechanistic study Turkish Hungarian Finnish shared representation arXiv 2026
15. cross-lingual ripple effects of parameter updates grammar counterfactual fine-tuning multilingual vs monolingual
16. "which examples protect" auxiliary verbs fine-tuning agreement anchor examples asymmetry do-support
17. Aljundi gradient based sample selection; GEM; transfer interference gradient dot product
18. how new data permeates LLM knowledge and how to dilute it
19. Fisher/Gauss-Newton preconditioned influence predicts which anchor or KL examples protect off-target behaviors
20. selective generalization / preventing unintended generalization regularization data selection
21. counterfactual grammar fine-tuning: reversed rule in one language, errors in other languages
22. cross-lingual structural priming Michaelov Arnett; fine-tuning based cross-lingual syntactic adaptation
23. unlearning retain set selection: which retain samples preserve which knowledge
24. first-order one-step gradient probe discovers untested behaviors after narrow fine-tuning
25. monolingual versus multilingual generalization of inflection rule across paradigm
26. persona vectors preventative steering predict persona shifts before fine-tuning
27. Betley emergent misalignment 2502.17424
28. Cohen ripple effects; MEMIT; AlphaEdit
29. Doan NTK overlap matrix catastrophic forgetting
30. LoRA morphological rule transfers to related language without data; Turkic Uralic

## 8. Mutlaka anılması gerekenler

Hepsinin kaydı açıldı (başlık ve yazarlar).

- Hidekel & Raviv 2026, Tangent Geometry: https://arxiv.org/abs/2612.28623 (1. başlığa en yakın çalışma; önce tamamı okunmalı)
- Doan ve ark. 2021: https://arxiv.org/abs/2010.04003
- Malladi ve ark. 2023: https://arxiv.org/abs/2210.05643
- Lopez-Paz & Ranzato 2017 (GEM): https://arxiv.org/abs/1706.08840 ; A-GEM: https://arxiv.org/abs/1812.00420 ; OGD: https://arxiv.org/abs/1910.07104
- Kirkpatrick ve ark. (EWC): https://arxiv.org/abs/1612.00796
- Aljundi ve ark. 2019: https://arxiv.org/abs/1903.08671
- Pruthi ve ark. (TracIn): https://arxiv.org/abs/2002.08484 ; Grosse ve ark. (etki işlevleri): https://arxiv.org/abs/2308.03296
- Qin ve ark. (GradSim): https://arxiv.org/abs/2407.12828 ; Cohen ve ark. (RippleEdits): https://arxiv.org/abs/2307.12976
- Jung ve ark. (SAFE-DRIFT): https://arxiv.org/abs/2611.28560
- Ferrando & Costa-jussà 2024: https://arxiv.org/abs/2410.06496 ; Brinkmann ve ark. 2025: https://arxiv.org/abs/2501.06346
- Prasad ve ark. 2019: https://aclanthology.org/K19-1007/
- Betley ve ark. 2025: https://arxiv.org/abs/2502.17424

Konusu açılırsa anılacak arka plan (hepsinin başlığı ve yazarları denetlendi): TRAK https://arxiv.org/abs/2303.14186 ; datamodels https://arxiv.org/abs/2202.00622 ; GradMatch https://arxiv.org/abs/2103.00123 ; CRAIG https://arxiv.org/abs/1906.01827 ; teğet uzayda görev aritmetiği https://arxiv.org/abs/2305.12827 ; MEND https://arxiv.org/abs/2110.11309 ; ROME https://arxiv.org/abs/2202.05262 ; MEMIT https://arxiv.org/abs/2210.07229 ; AlphaEdit https://arxiv.org/abs/2410.02355 ; persona vektörleri https://arxiv.org/abs/2507.21509

## 9. Taramanın kapsamadıkları

İngilizce dışındaki yazın, arXiv kopyası olmayan OpenReview gönderileri, patentler ve tezler. Makalelerin tamamı okunmadı (2612.28623'ün bir bölümü dışında).
