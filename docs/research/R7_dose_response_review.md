# R7: Doz–yanıt, geçici yan zarar ve tek adımlık ön izleme için kaynak taraması (25 Aralık 2026)

Otomatik bir kaynak taramasının dökümüdür.

**Durum sözcükleri.** *Açıldı:* arXiv özet sayfası açıldı; başlık, yazarlar, tarihler ve açıklama satırı okundu. **Yalnız özet okundu, makalenin tamamı değil.** Aşağıdaki değerlendirmeler yalnız özetlere dayanır. Bir çalışma bir iddiaya dayanak yapılmadan önce açılıp okunmalıdır.

## 1. Neden bu tarama

25 Aralık'ta geliştirme koşularını yeniden inceledim (`K7_dose_response.md`). Oradan üç fikir çıktı; herhangi birine "yeni" demeden önce yazına bakmak gerekiyordu:

1. **Doz.** Düzeltmeleri aynı adım sayısında değil, aynı "dozda" (düzeltilen biçimin kendisi ne kadar itildi) karşılaştırmak.
2. **Geçici yan zarar.** Eğitim yolu boyunca ilgili kurallar en çok, düzeltilen kuralın silindiği an dolayında bozuluyor ve sonra kısmen toparlanıyor; yalnız sonda ölçmek bunu gizliyor.
3. **Tek adımlık ön izleme.** Gerçek düzeltmenin ilk eniyileme adımını al, düzeltilen biçim belirli bir doza gelene dek ölçeğini büyüt ve yan etkileri eğitimden önce orada oku.

## 2. Açılan kayıtlar

| # | Çalışma | Yazarlar, yer ve tarih (arXiv sayfasındaki gibi) | Bağlantı | Özetin söylediği | Üç fikirle ilişkisi |
|---|---|---|---|---|---|
| 1 | Continual evaluation for lifelong learning: Identifying the stability gap | De Lange, van de Ven, Tuytelaars; "spotlight paper at ICLR 2023"; v1 26 Mayıs 2022 | https://arxiv.org/abs/2205.13452 | Yaygın sürekli öğrenme yöntemleri, yeni görev başlarken çok unutur; unutma geçicidir, sonra toparlanır. Her yinelemede değerlendirme ve en kötü durum ölçüleri önerir. | **2. fikir bu bilinen etkinin ("kararlılık boşluğu") bir örneğidir.** Anılmalıdır. Dil modeli, dilbilgisi ya da diller arası etki üzerine değildir. |
| 2 | Two Complementary Perspectives to Continual Learning: Ask Not Only What to Optimize, But Also How | Hess, Tuytelaars, van de Ven; ContinualAI Unconference 2023 (PMLR 249) | https://arxiv.org/abs/2311.04898 | Geçici unutma, neredeyse kusursuz bir ortak kayıpla bile görülür; eniyileme yolunun önemli olduğunu savunur. | 2. fikri kaybın değil, yolun bir özelliği olarak okumayı destekler. |
| 3 | Two Timescales of Forgetting in Fine-tuning of Language Models: Fast Behavioral Suppression and Slow Representational Drift | Luo, Lee, Saxe, Sclocchi; arXiv 24 Kasım 2026 | https://arxiv.org/abs/2611.33302 | Bağlamdan bağımsız bir dilbilgisiyle ön eğitilen dönüştürücüler, kuralların bir alt kümesinde ince ayarlanınca: silinen kuralların üretimi hızla bastırılıyor, temsilleri yavaş unutuluyor. Doğal dilde de geçerli olduğu söyleniyor. | **İnce ayar sırasında kural düzeyindeki değişime** en yakın çalışma. Toparlanma evresi, diller arası bölüm ve ön izleme yok. Anılmalıdır. |
| 4 | Emergent Misalignment Recruits a Pre-existing Persona Subspace | Nadaf; arXiv 23 Temmuz 2026 | https://arxiv.org/abs/2607.21356 | İlk eniyileme adımının, 375 adıma kadar olan kaymayı haber verdiği söyleniyor. | **3. fikrin çıkış noktası (ilk adımı okumak) bilinen bir şeydir.** R6'da da var. |
| 5 | When Can First-Order Models of Fine-Tuning Bound Forgetting? | Su, Zhang; arXiv Eylül 2026 (R6'da açıldı; özet 25 Aralık'ta yeniden okundu) | https://arxiv.org/abs/2609.32818 | Sonlu fark yoklamalarından kurulan birinci derece model, olgu olgu değişimi yerelde çok iyi öngörüyor; bütün koşu boyunca unutma öngörüsü tutmuyor. | 3. fikir "silinme anına kadar geçerli"den fazlasını söyleyemez; yerel bölgenin dışındaki başarısızlığı bu çalışma zaten bildiriyor. |
| 6 | What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers | Jin; arXiv 2 Aralık 2026 | https://arxiv.org/abs/2612.02912 | Fisher ağırlıklı güncelleme büyüklüğü, ayrı tutulan eniyileyicilerde unutmayı öngörüyor (R² 0,55–0,79); KL ve ağırlık uzaklığı öngörmüyor. | Başka bir öngörücü ailesi; eğitimin sonunda değerlendiriliyor. |
| 7 | Not Intruders, but Over-Amplified Directions: Rethinking Forgetting in LoRA and Full Fine-Tuning | Liang, Yang; arXiv 2 Aralık 2026 | https://arxiv.org/abs/2612.03595 | Bitmiş güncellemenin ölçeğini ön eğitilmiş ağırlıklara doğru küçültmek unutmayı azaltıyor. | **Güncellemenin ölçeğini değiştirmek bilinen bir şeydir** (burada bitmiş güncelleme küçültülüyor). 3. fikir, tek adımlık güncellemeyi öngörü için büyütüyor. |
| 8 | Reviving Your MNEME: Predicting The Side Effects of LLM Unlearning and Fine-Tuning via Sparse Model Diffing | Kassem, Shi, Rostamzadeh, Farnadi; arXiv 19 Haziran 2025 | https://arxiv.org/abs/2507.21084 | Yan etkileri, temel model ile bitmiş modeli görevden bağımsız veride karşılaştırarak öngörüyor. | Öngörü düzeltmeden önce değil, sonra. |
| 9 | Resolving UnderEdit & OverEdit with Iterative & Neighbor-Assisted Model Editing | Baghel, Jordan, Shi, Li; "EMNLP 2025 Findings" | https://arxiv.org/abs/2503.11895 | Tutmayan düzenlemeye karşı yinelemeli, komşu bilgiyi bozmaya karşı komşu destekli düzenleme. | Aşırı düzenleme, bilgi düzenlemede bilinen bir kaygıdır (olgular; kurallar değil). |
| 10 | Multilingual Unlearning in LLMs: Transfer, Dynamics, and Reversibility | Xiang, Ohrimenko, Rubinstein, Frermann; "Accepted at ICML 2026" | https://arxiv.org/abs/2606.03291 | Beş dilde unutturmanın aktarımı çok değişken; bastırma yüzeysel görünüyor (sonraki katmanlar) ve bir yönlendirme yönü çoğunu geri getiriyor. | **Olguları unutturmanın** diller arası yan etkisi çalışılmış. Dilbilgisi kuralı ve doz ekseni yok. |
| 11 | Evaluating Cross-Lingual Unlearning in Multilingual Language Models | Lizzo, Heck; arXiv 10 Ocak 2026 | https://arxiv.org/abs/2601.06675 | Unutturma yöntemlerinin çoğu, olguları eğitim dilinin dışında silmiyor. | 10 ile aynı alan. |
| 12 | Multilingual Amnesia: On the Transferability of Unlearning in Multilingual LLMs | Dehghanpour Farashah ve ark.; arXiv 9 Ocak 2026 | https://arxiv.org/abs/2601.05641 | Aktarım simetrik değil; en güçlü öngörücü, diller arasındaki sözdizimi benzerliği. | Unutturmanın aktarımını dil düzeyindeki benzerlik öngörüyor; kural düzeyi yok. |

Açılan ama **ilgisiz** çıkan kayıt (yeniden bakılmasın diye yazıldı): Tree-Ising, arXiv:2611.14210 (bit düzeyinde ağırlık onarımı). Arama sonucu onun için "doz" sözcüğünü kullanıyordu; özetinde geçmiyor.

Yalnız arama sonucunda görülen, **açılmayan** kayıtlar (açılmadan kaynak gösterilmez): "The Missing Piece in Model Editing" (arXiv:2403.07825); "Lifelong Knowledge Editing requires Better Regularization" (arXiv:2502.01636); "Model Editing Harms General Abilities of Large Language Models" (EMNLP 2024, ACL Anthology 2024.emnlp-main.934); "Subspace Geometry Governs Catastrophic Forgetting in Low-Rank Adaptation" (arXiv:2603.02224); Turner ve ark., "Model Organisms for Emergent Misalignment" (arXiv:2506.11613).

## 3. Sonuç

- **1. fikir (aynı dozda karşılaştırma):** taramada, ince ayarın yan etkilerini düzeltilen davranışın kendi hareketiyle ölçekleyip öngörü ile sonucu aynı dozda karşılaştıran bir çalışma çıkmadı. Aynı şiddette karşılaştırmak olağan bir deney denetimidir; buna buluş değil, **tasarım kararı** denmelidir. Bulunamaması, yeni olduğunu kanıtlamaz.
- **2. fikir (geçici yan zarar):** kararlılık boşluğu olarak **bilinen** bir şeydir (1. ve 2. kayıt). Taramada bulunamayan: aynı etkinin bir dil modelinde kural düzeltmesinde, *başka bir dilin* benzer kuralında ve ilgisiz kural denetimiyle gösterilmesi.
- **3. fikir (tek eniyileme adımı, büyütülmüş):** ilk adımdan öngörü **bilinen** bir şeydir (4. ve 5. kayıt; ayrıca R6, 4. başlık). Tek adımlık güncellemeyi hedef doza büyütüp gerçek yolla silinme anında karşılaştırmak bulunamadı; ama bilinen işlerden küçük bir adım ötededir. Buna yeni yöntem değil, **uygulama ve sınama** denmelidir.
- **Basit tahminlere karşı beceri** (bir öngörü, "kural türü benzerse uyar" kuralını ve diğer model ailelerinin ortalamasını geçmelidir): öngörü çalışmalarında olağan uygulamadır; katkı değil, koşuldur.

## 4. Kullanılan aramalar (25 Aralık 2026)

1. dose-response curve of fine-tuning side effects language model: collateral change as a function of edit strength, matched edit magnitude
2. forecast fine-tuning side effects before training by moving weights along the gradient direction with finite steps (line search), compare at matched target margin; first-order prediction of forgetting LoRA 2026
3. "Tangent Geometry Structures Fine-Tuning Forgetting" arXiv 2612.28623
4. "When Can First-Order Models of Fine-Tuning Bound Forgetting" arXiv 2609.32818
5. model editing over-editing overshoot: side effects grow after the edit succeeds, early stopping at target reduces collateral damage, edit strength normalization
6. narrow fine-tuning two phases: shared feature changes first then task-specific solution; generalization of narrow finetune decreases with more training steps; emergent misalignment dynamics phase transition LoRA
7. "stability gap" continual learning transient forgetting recovers De Lange van de Ven Tuytelaars continual evaluation
8. LoRA fine-tuning language model collateral forgetting peaks early then recovers with continued training, stability gap in LLM fine-tuning with KL regularization, non-monotonic side effects
9. "Two Timescales of Forgetting in Fine-tuning of Language Models" fast behavioral suppression slow representational drift arXiv 2611.33302
10. early stopping model edit at first success maximizes side effects; unlearning erasure non-specific damages related concepts cross-lingual; fine-tuning first removes shared feature then learns specific mapping

## 5. Taramanın kapsamadıkları

Makalelerin tamamı (yalnız özetler okundu); İngilizce dışındaki yazın; arXiv kopyası olmayan OpenReview gönderileri; tezler. İkinci, bağımsız bir tarama yapılmadı.
