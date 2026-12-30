---
license: mit
library_name: nester
language:
  - en
  - tr
  - hu
  - fi
  - es
tags:
  - model-editing
  - lora
  - side-effects
  - forecasting
  - gaussian-process
  - interpretability
  - energy-efficiency
  - multilingual
datasets:
  - emirhanakcay/nester-results
---

# NEŞTER ("scalpel")

**See what an edit will break before you make it.** Teach a language model one word form and it rarely stays there: the rest of the rule moves, and so does the similar rule of another language. NEŞTER forecasts those side effects before the training, protects the rules it finds at risk, makes the edit, and checks its own forecast on words nobody has looked at.

[**Try it in the browser**](https://huggingface.co/spaces/emirhanakcay/nester) · [Film](https://youtu.be/CjfL27LStYc) · [Code and the whole study](https://github.com/emirhanakcay001-ai/nester) · [Measurements](https://huggingface.co/datasets/emirhanakcay/nester-results) · [A model repaired with it](https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender)

This repository is the tool on its own: the `nester` package, its frozen forecaster (`nester/arac/ongoru_tablosu.npz`) and the plain sentences it needs. No model weights are inside; it works on the causal language model you name.

![Forecast and outcome in 18 models the tool had never seen](https://huggingface.co/emirhanakcay/nester/resolve/main/figures/forecast.png)

## Quick start

```bash
hf download emirhanakcay/nester --local-dir nester
cd nester
pip install -e ".[llm]"
```

Which rule is broken?

```bash
python -m nester.arac teshis --model Qwen/Qwen3-0.6B-Base
```

What would happen if I fixed it? Add `--sifir` for a forecast without a single training step.

```bash
python -m nester.arac ongor --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

Fix it and check:

```bash
python -m nester.arac duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

The last command writes a report (HTML and Markdown), a JSON record and a LoRA adapter in PEFT format to `results/arac/`. It runs on an NVIDIA card, on Apple silicon and, slowly, on a processor. Commands and reports are in Turkish: *teşhis* is diagnose, *öngör* forecast, *düzelt* correct; `--yon ters` teaches the wrong answer on purpose, `--kapsam bicim` changes only the one form.

From Python:

```python
from pathlib import Path
from nester.arac.akis import Istek, kos
from nester.arac.yukle import yukle

lm = yukle("Qwen/Qwen3-0.6B-Base")
run = kos(lm, Istek(kural="es_gender", bicim="low"), Path("out"), "bajo-baja", model="Qwen/Qwen3-0.6B-Base")
for group, forecast in run["ongoru"]["prova"]["gruplar"].items():
    after = run["sonuc"]["gruplar"].get(group)
    if after:
        print(group, "forecast", forecast["son"]["deger"], "measured", round(after["yanlis"] - after["yanlis_once"], 1))
```

## The forecaster

A Gaussian process over 2,899 observations from 123 edits that were followed to the end, in 13 model families. For every group of sentences it reads eight numbers from the unedited model (how often the model is wrong, how far apart the two answers are, how many sentences would flip under a small push) and, after a 20-step rehearsal, how the same numbers have moved. It returns the change in wrong answers per hundred sentences with 80% and 95% ranges, and the chance of losing 5 points or more. A rule whose chance is at least 20% is protected.

## How good is it?

I locked the code and the expectations with an independent timestamp, let a public random source choose the words, and ran 18 models the tool had never seen: Gemma 4, Qwen3.5, Ministral 3, Apertus 1.1, Granite 4.1, SmolLM3 and others; 89 edits.

| Expectation | Verdict |
|---|---|
| After the rehearsal the outcome can be forecast | confirmed: error 6.2 points, against 11.5 for the average of similar groups; better in 18 of 18 models |
| It can be forecast without any training | confirmed: error 8.4 points; better in 15 of 18 models |
| The forecast's error bars are honest | **not confirmed**: the 95% range held 87% of the time; at least 88% was required |
| A real mistake is repaired, and the repair spreads to forms that were never shown | confirmed: 31.7% → 0.3% wrong in the taught form, 14.5 [11.6; 17.4] points fewer in the others |
| The protection chosen by the forecast prevents the damage | confirmed: protected rules lost 16.2 points without the tool and gained 7.8 with it |
| Repairs do not harm other rules | confirmed: 0.8% of the groups got worse by 5 points or more |
| Forecasting costs far less energy than trying | confirmed: 2.5% with zero steps, 25.1% with the rehearsal |
| On request only the one form changes | confirmed: the rest of the rule lost 73.7 points without the tool and stayed put with it (−0.4) |

![The same edit without and with the tool](https://huggingface.co/emirhanakcay/nester/resolve/main/figures/protection.png)

## Limits

- It watches six rules of grammar in five languages, measured on made-up words. It says nothing about facts, opinions or safety.
- One editing recipe (LoRA, rank 4, at most 160 steps) and models up to 5 billion parameters. Other methods and larger models are untested.
- The heaviest damage is underestimated: six groups that lost 60 points or more had been forecast to lose about 36. The tool did flag and protect all six.
- For repairs, where the effects are small, the forecast is no better than the simple average of similar groups.
- The strength of the forecast is the 20-step rehearsal, not the Gaussian process behind it. In a comparison made after the verdicts, a plain linear model that sees the same rehearsal did at least as well (error 5.2 against 6.2 points, not distinguishable), and the zero-step forecast could not be told apart from the past average of the same pair of rules (8.4 against 8.8).
- The whole pipeline costs 1.11 [0.97; 1.24] times one plain, unprotected attempt. The saving comes from knowing the outcome before you try.
- Nobody outside the project has reviewed it or repeated the experiment yet.

## Licence and citation

Code and forecaster: MIT, © 2026 Emirhan Akçay. The sentences in `data/neutral/` come from Wikipedia and belong to its contributors (CC BY-SA 3.0 and GFDL).

```bibtex
@software{akcay2026nester,
  author  = {Akçay, Emirhan},
  title   = {NEŞTER: forecasting and containing the side effects of language-model edits},
  year    = {2026},
  version = {2.0.1},
  url     = {https://github.com/emirhanakcay001-ai/nester}
}
```
