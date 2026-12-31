# Bir sonucu baştan nasıl kontrol ederim?

[Türkçe](#iki-ayrı-soru) · [English](#reproducing-the-comparison)

## İki ayrı soru

*Tek bir düzeltme başka cevapları etkiler mi?* İlk deneyde, modelin bildiği bir biçimi bilerek ters öğrettim. Eğitim sırasında neyin değiştiğini izledim. **15** model–kural eşleşmesinin tamamında, aynı kuralın eğitime girmeyen biçimlerinde hata en kötü anda en az 10 puan arttı. Eğitim sonundaki değer bazı gruplarda daha düşük. [İlk deneyin kararları](../results/bench-confirm/karar.md)

*Bu değişimi eğitim bitmeden görebilir miyim?* İkinci sınamada, korumasız bir düzenlemenin **sonunda** hatanın ne kadar değişeceğini tahmin ettim. Aşağıdaki hesap bu soruya ait. Gerçek bir hatayı onarma denemeleri ayrı değerlendirildi. [Araç sınamasının kararları](../results/tool-evaluation/karar.md)

## 6,2 puan nereden geliyor?

[Ölçüm tablolarındaki](https://huggingface.co/datasets/emirhanakcay/nester-results) `tool_test` tablosu 1.143 satır. Ön kayıt koşullarını geçen, kuralın tamamına yayılmasına izin verilen ters öğretme denemelerini seçiyorum. İstisna kelimeleri çıkarınca **34 düzenleme, 327 grup ve 18 model ailesi** kalıyor.

1. Her grup için tahminle gerçekleşen değişimin mutlak farkını alıyorum. Birim yüzde puan.
2. Önce aynı düzenlemenin gruplarını, sonra aynı ailenin düzenlemelerini ortalıyorum.
3. Son adımda ailelere eşit ağırlık veriyorum. Böylece daha çok grubu ölçülebilen bir model sonuca daha çok ağırlık koymuyor.

| Tahmin | Ortalama mutlak hata |
|---|---:|
| Grup türünün geliştirme verisindeki ortalaması | 11,5 |
| Eğitimden önce | 8,4 |
| İlk 20 adımdan sonra | 6,2 |

Sonuçları gördükten sonra aynı prova bilgisiyle kurduğum doğrusal model 5,2 puan hata verdi. Aradaki farkın aralığı sıfırı içeriyor. [Bu karşılaştırmayı ayrı raporladım.](../results/tool-evaluation/taban.md) Ayrıca %95’lik tahmin aralığı aileler eşit ağırlıklı olduğunda gözlemlerin yaklaşık %87’sini kapsadı. Tek bir düzenlemede sonucun aralığın içinde kalacağına güvenmem.

## Hangi sürümü denetliyorum?

31 Aralık 2026’da sabit diziler, grafik sınırları ve testlerdeki kaynak kullanımıyla ilgili uyarıları düzelttim. Bir dizinin bütün değerleri aynıysa sıra korelasyonu tanımsız. Bu durumda yazılım bir sayı uydurmuyor. Testte kaybı sayıya dönüştürürken gradyan bağlantısını ayırıyorum. Eğitim sırasında gradyan hesabı sürüyor.

İlk deneyin iki analiz betiğini hem [kilit günündeki biçimleriyle](../preregistration/locked-analysis.zip) hem de düzeltmeden sonra saklıyorum. [Denetim kaydı](../preregistration/kilit_kaydi.md) iki sürümün özetlerini ayrı ayrı gösterir. Deneyin verileri, önceden yazılan kararlar ve dağıtılan model ağırlıkları aynı kaldı.

**Sözcük ayırıcı kontrolü.** Ölçüm tablolarını yeniden oluştururken Transformers, Ministral için bir metin bölme ayarı önerdi. Kayıtlı ayarla önerilen ayarı ayrı kopyalarda denedim. Bu modele ait 48 095 sınama satırında hem girişlerin hem de iki devam seçeneğinin belirteç dizileri aynı çıktı. Kontrol yalnızca bu sınama metinlerini kapsıyor. Model dosyalarını değiştirmedim.

## Reproducing the comparison

The first experiment tracked an edit **during training**. The second study tested forecasts of the **final change** in the unprotected run. For the main comparison, select valid, counted groups from rule-wide reversal trials. Average absolute errors within each edit, then within each family, then across families. This gives each family equal weight.

The table below can be reproduced in Python with `datasets` and `pandas`. No model weights are needed. The first assertion checks the number of groups, edits and families.

```python
from datasets import load_dataset

t = load_dataset("emirhanakcay/nester-results", "tool_test", split="train").to_pandas()
s = t[t.valid & t.counted & (t.direction == "reverse") & (t.scope == "rule")]
assert (len(s), s.cell.nunique(), s.family.nunique()) == (327, 34, 18)
for column in ("guess_without_model", "forecast_zero_step", "forecast_rehearsal"):
    error = (s[column] - s.change_plain).abs()
    per_edit = error.groupby([s.family, s.cell]).mean()
    print(column, round(per_edit.groupby("family").mean().mean(), 1))
```

| Forecast | Mean absolute error in percentage points |
|---|---:|
| Group average from development data | 11.5 |
| Before training | 8.4 |
| After 20 steps | 6.2 |

A later linear comparison scored 5.2 points with the same rehearsal information. The interval for the difference includes zero. The nominal 95% forecast interval covered about 87% of observations after family weighting. [Detailed comparisons](../results/tool-evaluation/taban.md)

### Local checks

Run the following from a working copy with the [project dependencies](../README.en.md) installed. The analysis commands regenerate derived files, so use a separate copy when comparing with the release.

```bash
python -m pytest -q -W error
python tools/kilit_kaydi.py denetle
python tools/arac_denetim.py
python tools/resmi_sonuc.py --gorselsiz
make tool-results PY=python
```

The last command uses the tokenizers of the tested models. The [archive](../preregistration/locked-analysis.zip) contains the two original analysis scripts changed after the first experiment. The audit checks their original hashes and the released scripts separately. The update handles undefined statistics, chart margins and resource cleanup. The measured scores, decision thresholds, verdicts and distributed model weights are unchanged.

During export, Transformers reported a tokenizer configuration warning for Ministral. I compared the original settings with `fix_mistral_regex=True` across the 48 095 evaluation rows for this model. The token IDs matched for the inputs and both answer options. This check is limited to the recorded evaluation text.
