# NEŞTER

**Emirhan Akçay** · [Türkçe](README.md) · [Try the demo](https://huggingface.co/spaces/emirhanakcay/nester) · [Watch the film](https://youtu.be/CjfL27LStYc) · [Download the measurements](https://huggingface.co/datasets/emirhanakcay/nester-results)

If I teach a language model when to use the Turkish plural suffix **-lar** or **-ler**, will it also change how it chooses between **-dan** and **-den**? What happens to its Hungarian?

That question led me to NEŞTER. I wanted to see how far an edit travels, whether I could catch unwanted changes early and how much GPU energy that would cost. I used six grammar rules in five languages because I could generate fresh examples and check the answers directly.

## Start with one repair

[Open the demo](https://huggingface.co/spaces/emirhanakcay/nester). Select **Qwen3 0.6B** and the Spanish *bajo / baja* pair. The numbers below come from a separate evaluation on fresh nouns, so they can differ from the starting table in the demo.

| Error rate on fresh nouns | Before | After |
|---|---:|---:|
| The pair I trained on, *bajo / baja* | 49% | 1% |
| Other adjective pairs held out from training | 9.4% | 1.1% |

The second row is what caught my attention. The model improved on pairs such as *nuevo / nueva* and *alto / alta* without practising them. A separate check also turned up a regression on English *do / does* that barely showed up in the average for English agreement.

[Read the run report](results/tool/Qwen3-0.6B-Base_es_gender_low_onar.md) · [Download the repaired model or LoRA adapter](https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender)

## Tracing an edit through training

**28 December 2026 · Five models, 15 model–rule pairs.** To make the effect easy to track, I deliberately taught the reverse of a form the model already knew. At peak disruption, the error increase on other forms of the same rule crossed the 10 percentage point threshold in all 15 pairs. In all four models tested in both directions, editing English number agreement affected Spanish more than the reverse.

Of 13 predictions, ten were confirmed and the short rehearsal met its separate criterion. Results for unrelated rules were mixed (D7). I could not distinguish the immediate forecast from a simple baseline (D8b). The [deviation log](preregistration/sapmalar.md) covers the D4 decision rule and the A100 memory variant used for the runs.

[Preregistration](preregistration/on_kayit.md) · [Decisions and calculations](results/bench-confirm/karar.md) · [Run history](preregistration/README.md)

## Forecasting and protecting other rules

**29 December 2026 · 18 new models.** Of 89 runs, 86 met the prespecified inclusion criteria. The first three rows below show mean absolute forecast error on reverse edits. The last two show what happened when I repaired genuine errors. One percentage point corresponds to one extra or one fewer error per 100 sentences.

| Measurement | Result |
|---|---|
| Baseline using group averages without inspecting the model | 11.5 points |
| Forecast using the original model’s scores | 8.4 points |
| Forecast after a 20-step rehearsal | 6.2 points |
| Error rate on the form being repaired | 31.7% → 0.3% |
| Error rate on other forms of the same rule | Down 14.5 points on average |

![Forecast versus observed changes on 18 models](results/tool-evaluation/figures/ongoru.png)

**Protection.** On the other rules flagged as at risk during reverse edits, errors rose by 16.2 points without protection and fell by 7.8 points with protection. I held the target and the words fixed across the comparison.

**Energy.** The zero-step forecast used 2.5% of the GPU energy of completing and evaluating the unprotected edit. The rehearsal used 25.1%. These measurements exclude CPU, host memory and cooling.

**What I got wrong.** My 95% intervals covered 87% of outcomes, below the prespecified 88% minimum. After the study I tried a simple linear model using the same rehearsal. Its error was 5.2 points. With no training, averaging past changes for the same pair of rules gave an error of 8.8 points. The data did not reliably distinguish 5.2 from 6.2 or 8.8 from 8.4. The first 20 steps carry useful information. I have no evidence that my forecast is the best way to use it.

[Tool preregistration](preregistration/tool/on_kayit.md) · [All eight decisions](results/tool-evaluation/karar.md) · [Per-model results](results/tool-evaluation/ek.md) · [Additional baselines](results/tool-evaluation/taban.md)

## Run it locally

The [standalone package](https://huggingface.co/emirhanakcay/nester) has the tool and its frozen forecast table. For the full research repository, use Python 3.11 or newer. My local environment is recorded in [requirements-mac.txt](requirements-mac.txt).

```bash
git clone --depth 1 https://github.com/emirhanakcay001-ai/nester.git
cd nester
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[llm,dev]"
```

Run diagnosis (`teshis`), forecast (`ongor`) and repair (`duzelt`) in order. The model downloads on first use. Add `--sifir` to the forecast command to skip the rehearsal.

```bash
.venv/bin/python -m nester.tool teshis --model Qwen/Qwen3-0.6B-Base --cikti runs/demo
.venv/bin/python -m nester.tool ongor --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low --cikti runs/demo
.venv/bin/python -m nester.tool duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low --cikti runs/demo
```

Use `make check` for the integrity checks and `make test` for the test suite. Neither requires downloading the model archive.

## Explore the repository

[Reproduce the 6.2 point result](docs/verification.md#reproducing-the-comparison) from the public tables. The example shows how to select the rows, give all 18 families equal weight and check the original and revised analysis scripts separately.

- [Experiments](experiments/README.md) and [analysis scripts](analysis/) lead to the [results index](results/INDEX.md). Only the two preregistered studies support the claims above.
- The [tool](nester/tool/) runs the edit. The [data release](https://huggingface.co/datasets/emirhanakcay/nester-results) includes six tables with English column names.
- The [guide](guide/overview.md), [offline explorer](guide/explorer.html) and [research notes](docs/README.md) are in Turkish. The [layout guide](docs/layout.md) maps the original paths to their current locations.

I tested a particular LoRA setup on small models and six grammar rules. These results do not establish what will happen to factual recall, reasoning or safety. There has been no independent replication or peer review.

## Licence and citation

© 2026 Emirhan Akçay. [MIT for code](LICENSE) and [CC BY 4.0 for text, figures and measurements](LICENSE-CC-BY-4.0.md). Wikipedia excerpts retain CC BY-SA 3.0 and GFDL terms. Product reviews are under Apache-2.0. See the [model licences](models/INVENTORY.md) and [citation metadata](CITATION.cff).
