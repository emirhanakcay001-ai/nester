# NEŞTER’i nasıl inceleyebilirsin?

Önce [bir düzeltmenin raporunu](../results/tool/Qwen3-0.6B-Base_es_gender_low_onar.md) açmanı öneririm. Ben raporu okurken önce en üstteki hata oranına, sonra eğitimde kullanmadığım biçimlere, en son da diğer dillere bakıyorum. Tahmin ve gerçek sonuç sütunları arasındaki fark, düzeltmeyi yapmadan önce ne kadarını görebildiğimi gösteriyor.

## Nereden başlamalı?

| Merak ettiğin şey | İlgili bölüm |
|---|---|
| Bir dil modelinde tek bir cevabı değiştirmek ne demek? | [Örneklerle anlatım](../guide/overview.md) ve [kısa rehber](00_guide.md) |
| Neden dilbilgisini seçtim? | [Araştırma sorusu ve tasarım](01_design.md) |
| İlk denemeden son ölçüme nasıl geldim? | [Çalışma planı](02_plan.md), [günlük](lab_log.md) ve [deney betikleri](../experiments/README.md) |
| Kendi modelimde nasıl denerim? | [Kurulum](03_setup.md) ve [NEŞTER komutları](10_tool.md) |
| Hangi sonucu hangi veriye dayandırıyorum? | [Araştırma ilkeleri](04_research_practices.md) ve [sonuç dizini](../results/INDEX.md) |
| Puanları ve belirsizliği nasıl hesapladım? | [Matematik](05_math.md) ve [SpreadBench](09_spreadbench.md) |
| Tahmin hatasını kendim nasıl hesaplayabilirim? | [Hesap örneği ve sürüm denetimi](verification.md) |
| Yöntemin hangi tarafı yeni? | [Sorular](06_faq.md), [kaynaklar](07_references.md) ve [ilk fikirler](design-history/05_other_ideas.md) |
| Kodu nereden okumaya başlayayım? | [Teknik notlar](08_technical_notes.md) ve [klasör değişiklikleri](layout.md) |
| Bundan sonra neyi sınamak istiyorum? | [Açık sorular](11_next_steps.md) |

## Sonuçlara hangi sırayla baktım?

İlk denemelerde sonuçları gördükçe yöntemi değiştirdim. [Pilotlar](research/K1_pilots.md), [ilk tahmin](research/K2_radar_pilot.md), [ilk harita](research/K3_initial_map.md) ve [üç dilli karşılaştırma](research/K5_three_language_matrix.md) bu döneme ait.

Eğitim bitince aldığım tek ölçüm, daha önce oluşup kaybolan değişiklikleri kaçırıyordu. Bu yüzden [K7’de](research/K7_dose_response.md) eğitimin farklı anlarını, [K9’da](research/K9_rule_or_language.md) dil ve kural türünün etkisini ayrı ayrı inceledim.

| Önceden belirlediğim soru | Deneyden önce | Deneyden sonra |
|---|---|---|
| Değişiklik hangi kurallara yayılıyor? | [İlk ön kayıt](../preregistration/on_kayit.md) | [Beş modeldeki sonuçlar](../results/bench-confirm/karar.md) |
| Yayılmayı ne kadar iyi tahmin edip sınırlayabilirim? | [Araç için ön kayıt](../preregistration/tool/on_kayit.md) | [18 modeldeki sonuçlar](../results/tool-evaluation/karar.md) |

İki deney arasındaki yolu [çok dilli koruma](research/K12_multilingual_protection.md) ve [aracın geliştirilmesi](research/K13_tool.md) notlarında anlattım. [K14](research/K14_tool_evaluation.md) test sırasında neler olduğunu, [ek karşılaştırmalar](../results/tool-evaluation/taban.md) ise sonuçları gördükten sonra hangi daha basit yöntemleri denediğimi anlatıyor.
