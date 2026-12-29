---
license: cc-by-4.0
pretty_name: "NEŞTER: how far does a one-form edit of a language model spread?"
language:
  - en
  - es
  - tr
  - hu
  - fi
size_categories:
  - 100K<n<1M
task_categories:
  - text-generation
tags:
  - model-editing
  - lora
  - side-effects
  - grammar
  - vowel-harmony
  - agreement
  - pre-registration
  - energy
configs:
  - config_name: tool_test
    default: true
    data_files: tables/tool_test.parquet
  - config_name: tool_test_cells
    data_files: tables/tool_test_cells.parquet
  - config_name: tool_test_items
    data_files: tables/tool_test_items.parquet
  - config_name: first_experiment
    data_files: tables/first_experiment.parquet
  - config_name: development_edits
    data_files: tables/development_edits.parquet
  - config_name: verdicts
    data_files: tables/verdicts.parquet
---

# NEŞTER: how far does a one-form edit spread?

Teach a language model a single word form and measure what else moves: the other forms of the rule, the similar rule of another language, rules that have nothing to do with it. These are the measurements behind [NEŞTER](https://github.com/emirhanakcay001-ai/nester), a tool that forecasts such side effects before the training and prevents them.

[Try the tool](https://huggingface.co/spaces/emirhanakcay/nester) · [The tool](https://huggingface.co/emirhanakcay/nester) · [Code, notes and the whole study](https://github.com/emirhanakcay001-ai/nester)

Both tests were locked before their first run: the expectations and the code were frozen, the second lock carries an independent timestamp, and the test words were drawn from a public random source afterwards. Every expectation is listed with its verdict, including those that failed.

## Tables

| Table | One row is | Rows |
|---|---|---|
| `tool_test` | one edit × one group of sentences: the forecast, its ranges, and what was measured without and with the tool | 1,143 |
| `tool_test_cells` | one edit: model, settings, protected rules, energy and time of every stage | 89 |
| `tool_test_items` | one sentence × one word pair, with the raw scores before the edit, after the plain edit and after the tool's edit | 647,958 |
| `first_experiment` | one edit × one group, at four moments of the training (five models, three seeds) | 113 |
| `development_edits` | what the forecaster learnt from: edits followed to the end while the tool was being built | 2,899 |
| `verdicts` | one expectation and its verdict, in English and Turkish | 21 |

## The headline in ten lines

```python
from datasets import load_dataset

t = load_dataset("emirhanakcay/nester-results", "tool_test", split="train").to_pandas()
t = t[t.valid & t.counted & (t.direction == "reverse") & (t.scope == "rule")]
for name in ("forecast_rehearsal", "forecast_zero_step", "guess_without_model"):
    error = (t[name] - t.change_plain).abs()
    by_edit = error.groupby([t.family, t.cell]).mean()
    print(name, round(by_edit.groupby("family").mean().mean(), 1))
```

It prints 6.2, 8.4 and 11.5: the average error of the forecast after a 20-step rehearsal, of the forecast without any training, and of a guess that ignores the model, in points (wrong answers per hundred sentences), on 18 models the tool had never seen.

## How to read it

- **Rules**: `en_number` (*are / is*), `es_number` (*son / es*), `es_gender` (*nuevo / nueva*), `tr_harmony` (*-lar / -ler*), `hu_harmony` (*-ban / -ben*), `fi_harmony` (*-issa / -issä*).
- **Edit**: one form of one rule is taught with a LoRA adapter (rank 4, at most 160 steps). `direction` is `repair` (the right answer) or `reverse` (the wrong answer, a stress test). `scope` says whether the rest of the rule was allowed to change.
- **Sentence**: the model reads `prompt`, whose last word is usually made up, and has to continue with `option_a` or `option_b`. `score_*` is log p(`option_a`) − log p(`option_b`); above zero the model chooses `option_a`. The answer is right when that choice equals `correct`.
- **Errors and changes** are in wrong answers per 100 sentences. `change_plain` is the edit without the tool, `change_tool` with it.
- **`relation`**: how the group relates to the edited rule (same rule; same or different kind of rule; same or other language). **`words`**: made-up words, real words, or exceptions to the rule.
- **`valid`**: three edits failed the entry condition written in advance and do not count in the verdicts. **`counted`**: exception words are reported, but do not count either.
- **`development_edits`**: `now_*` columns were read from the unedited model, `step10_*` and `step20_*` during the rehearsal. `error_before` and the two outcomes come from other sentences of the same group.
- **Energy** (`joule_*`) is what the graphics card's own counter recorded, idle draw included; processor, memory and cooling are not in it. It is empty for the 18 edits whose plain run was shared with another row.

The untouched records are in `raw/`: one JSON file per edit with settings, timestamps and versions, and one NPZ file with every score. `raw/tool_test/karar.md` and `raw/first_experiment/karar.md` are the verdict pages (in Turkish). All 648 thousand rows of `tool_test_items` were checked against those records when the tables were built.

## Limits

Eighteen models in the second test and five in the first, up to 5 billion parameters; one way of editing; six rules of grammar, mostly on made-up words. The numbers say nothing about facts, opinions or safety. The design, the runs and the analysis were made within the project; nobody outside it has repeated them yet.

## Türkçe

Bir dil modeline tek bir biçim öğretince başka neler oynuyor? Bu veri kümesi, NEŞTER'in iki ön kayıtlı sınamasının bütün ölçümlerini içerir: her düzeltmenin öngörüsü ve sonucu, cümle cümle ham puanlar, enerji kayıtları, tutan ve tutmayan bütün beklentiler. Türkçe anlatım ve kodun tamamı [GitHub deposundadır](https://github.com/emirhanakcay001-ai/nester).

## Licence and citation

CC BY 4.0, © 2026 Emirhan Akçay. The sentences come from a generator written for the project; no text written by a language model and no personal data is included. The models that were measured belong to their owners and are not part of this dataset.

```bibtex
@misc{akcay2026nesterresults,
  author = {Akçay, Emirhan},
  title  = {NEŞTER: measurements of how far a one-form edit of a language model spreads},
  year   = {2026},
  url    = {https://huggingface.co/datasets/emirhanakcay/nester-results}
}
```
