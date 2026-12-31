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

# NEŞTER · Forecasting the side effects of a language model edit

**When I fix one answer, which other answers change?** I built NEŞTER to measure that. When I correct Spanish *bajo / baja*, for example, I can track what happens to other adjectives and to English verbs in the same report.

[**Try it in the browser**](https://huggingface.co/spaces/emirhanakcay/nester) · [Film](https://youtu.be/CjfL27LStYc) · [Code and the whole study](https://github.com/emirhanakcay001-ai/nester) · [Measurements](https://huggingface.co/datasets/emirhanakcay/nester-results) · [A model repaired with it](https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender)

This package includes the `nester` code, a frozen forecast table and control sentences in five languages. Choose the model on the command line. Its weights download on first use.

![Forecast and outcome in 18 models the tool had never seen](https://huggingface.co/emirhanakcay/nester/resolve/main/figures/forecast.png)

## Quick start

```bash
hf download emirhanakcay/nester --local-dir nester
cd nester
pip install -e ".[llm]"
```

Which rule is broken?

```bash
python -m nester.tool teshis --model Qwen/Qwen3-0.6B-Base
```

What would happen if I fixed it? Add `--sifir` for a forecast without a single training step.

```bash
python -m nester.tool ongor --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

Fix it and check:

```bash
python -m nester.tool duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

The last command writes a report (HTML and Markdown), a JSON record and a LoRA adapter in PEFT format to `runs/`. It runs on an NVIDIA card, on Apple silicon and, slowly, on a processor. Commands and reports are in Turkish: *teşhis* is diagnose, *öngör* forecast, *düzelt* correct; `--yon ters` teaches the wrong answer on purpose, `--kapsam bicim` changes only the one form.

From Python:

```python
from pathlib import Path
from nester.tool.akis import Istek, kos
from nester.tool.yukle import yukle

lm = yukle("Qwen/Qwen3-0.6B-Base")
run = kos(lm, Istek(kural="es_gender", bicim="low"), Path("out"), "bajo-baja", model="Qwen/Qwen3-0.6B-Base")
for group, forecast in run["ongoru"]["prova"]["gruplar"].items():
    after = run["sonuc"]["gruplar"].get(group)
    if after:
        print(group, "forecast", forecast["son"]["deger"], "measured", round(after["yanlis"] - after["yanlis_once"], 1))
```

## The forecaster

I fitted a Gaussian process to 2,899 observations from 123 edits across 13 model families. For each group of sentences, I start with eight measurements from the unedited model. They include the error rate, the score gap between the two answers and the fraction of answers that would flip with a small change in score. After 20 steps I update the forecast using the changes in those measurements. The report gives the expected change in errors per 100 sentences, 80% and 95% prediction intervals and the chance of an increase of at least 5 points. A probability of 20% or higher triggers protection.

## What I found on 18 models

I timestamped the code, selection criteria and predictions before the evaluation. I used a subsequent public random draw to generate the test words. Of 89 runs, 86 met the prespecified inclusion criteria. A point means one additional or one fewer error per 100 sentences.

| Measurement | Result |
|---|---|
| Forecast error after 20 rehearsal steps | 6.2 points. The group average scored 11.5 points. The rehearsal did better on 18 of 18 models. |
| Forecast error without training | 8.4 points. Better than the average on 15 of 18 models. |
| Coverage of the 95% interval | **87%, below my target** of at least 88%. |
| Repair of genuine errors | The error rate fell from 31.7% to 0.3% on the taught form. On other forms it fell by 14.5 points (interval 11.6–17.4). |
| Protection of at-risk rules during reverse edits | Errors rose 16.2 points without protection and fell 7.8 points with it. |
| Side effects of repairs | In 0.8% of groups, errors increased by at least 5 points. |
| GPU energy relative to an unprotected edit and evaluation | The zero-step forecast used 2.5% and the rehearsal used 25.1%. |
| Restricting a change to one form | On other forms, errors rose 73.7 points without protection. With NEŞTER the change was −0.4 points. |

![The same edit without and with the tool](https://huggingface.co/emirhanakcay/nester/resolve/main/figures/protection.png)

The 6.2 point error refers to deliberately reversing a learned rule. For ordinary repairs, the corresponding errors were 2.5 points with the rehearsal and 2.8 with the group average. The interval for that difference includes zero. [Reproduce the comparison](https://github.com/emirhanakcay001-ai/nester/blob/main/docs/verification.md#reproducing-the-comparison).

## Limits

- It watches six rules of grammar in five languages, measured on made-up words. It says nothing about facts, opinions or safety.
- One editing recipe (LoRA, rank 4, at most 160 steps) and models up to 5 billion parameters. Other methods and larger models are untested.
- The heaviest damage is underestimated: six groups that lost 60 points or more had been forecast to lose about 36. The tool did flag and protect all six.
- For repairs, where the effects are small, the forecast is no better than the simple average of similar groups.
- After the evaluation I tested a linear model with the same 20 steps of data. It scored 5.2 points against 6.2 for NEŞTER. Without training, the error was 8.4 points for NEŞTER and 8.8 for the historical average of the same rule pair. Neither difference was conclusive.
- Running the full procedure used 1.11 times the GPU energy of a single unprotected edit and evaluation (interval 0.97–1.24). The forecast can help you decide whether to run the edit in the first place.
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
