# Directory changes · Klasör değişiklikleri

I renamed the project directories on 30 December 2026. If you are following a command from the original run logs, use the right-hand column. The two preregistrations, historical JSON records, timestamps and original tool archive retain the paths used on the day of the experiment.

Eski bir günlükteki komutu çalıştıracaksan aşağıdaki karşılığını kullan. Deneyin yapıldığı gün neyin kaydedildiğini görebilmen için ham kayıtlarda ve ön kayıt metinlerinde o günkü yolları bıraktım.

| Original path | Current path |
|---|---|
| <code>anlatim/</code> | [guide/](../guide/) |
| <code>araclar/</code> | [tools/](../tools/) |
| <code>nester/arac/</code> | [nester/tool/](../nester/tool/) |
| <code>resmi/</code> | [preregistration/](../preregistration/) |
| <code>resmi/arac/</code> | [preregistration/tool/](../preregistration/tool/) |
| <code>modeller/</code> | [models/](../models/) |
| <code>yayin/</code> | [publishing/](../publishing/) |
| <code>docs/arastirma_notlari/</code> | [docs/research/](research/) |
| <code>results/bench-confirm/doz/</code> | [results/bench-confirm/dose/](../results/bench-confirm/dose/) |
| <code>results/arac-sinama/</code> | [results/tool-evaluation/](../results/tool-evaluation/) |
| <code>results/arac/</code> | [results/tool/](../results/tool/) |
| <code>results/dev/k7_doz_kilitli/</code> | [results/dev/k7_dose_locked/](../results/dev/k7_dose_locked/) |
| <code>results/dev/k7_doz_tam/</code> | [results/dev/k7_dose_full/](../results/dev/k7_dose_full/) |
| <code>results/dev/k9_kural_dil/</code> | [results/dev/k9_rule_language/](../results/dev/k9_rule_language/) |

[All experiment folders](../results/INDEX.md) · [CLI guide](10_tool.md) · [Research notes](README.md)

## Reproducing the checks

`python -m nester.tool` is the current entry point. I kept `python -m nester.arac` for older commands. The task identifiers, seeds, model IDs, table columns and command options still have their original meaning.

- `make check` verifies the first study against [the original lock record](../preregistration/kilit_kaydi.json) and compares all 36 forecast files. The active configuration points to the relocated registration. The check maps that single path back for comparison.
- For the tool evaluation, the [timestamped lock](../preregistration/tool/kilit.json) covers the [original archive](../preregistration/tool/kilitli_kod.zip). A [separate list](../preregistration/tool/release.json) records the hashes of the files changed since the evaluation. It cannot establish when those later changes were made. See the [change notes](../preregistration/tool/sapmalar.md).
- To inspect the published tree before the migration, use [the preceding GitHub revision](https://github.com/emirhanakcay001-ai/nester/tree/3fd72d0f66286e3b591ad5e105788f4a0ce44b1f). That revision is a publication copy. The original run history is summarised in the first lock record.

## Örnek uyarlayıcılar

Eski raporları okurken `uyarlayici` alanı o günkü dizin adını verir. İspanyolca örneğinin ağırlıkları [bu klasörde](../results/tool/Qwen3-0.6B-Base_es_gender_low_repair_adapter/), İngilizce örneğininkiler [burada](../results/tool/Qwen3-0.6B-Base_en_number_default_reverse_adapter/). Yeni çalıştırmalarda çıktıların varsayılan yeri `runs/` klasörü. Uyarlayıcı klasörünün adı `_adapter` ile biter.
