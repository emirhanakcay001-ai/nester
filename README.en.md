# NEŞTER ("scalpel")

[Türkçe](README.md) · **English** · [Film](https://youtu.be/CjfL27LStYc) · [Try it live](https://huggingface.co/spaces/emirhanakcay/nester) · [The tool](https://huggingface.co/emirhanakcay/nester) · [Measurements](https://huggingface.co/datasets/emirhanakcay/nester-results) · [A repaired model](https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender)

When we correct a language model on a single example, does the model change the **rule**, or only **that one answer**? What decides how far the change travels? And can we know, and steer, the outcome before paying for the training?

I used grammar as a test tube. The right answer is always certain, the related cases can be counted, and made-up words never run out, so the model cannot have memorised them. There are five languages (English, Hungarian and Turkish as the main study; Finnish and Spanish as replication and control) and six rules: vowel harmony in three languages, number agreement in two, gender agreement in Spanish.

The documents, code comments and reports are in Turkish; this page is the English summary. The [live page](https://huggingface.co/spaces/emirhanakcay/nester) and the cards on Hugging Face are in English and Turkish.

## What I found

**1. An edit does not stay where you put it.** I wrote my expectations down, locked the code, and drew the test words from a public random source. Then I ran five models that the project had never used (28 December 2026). A locked script gave the verdicts: of thirteen expectations, ten "confirmed", one "held", one "mixed", one "could not be told apart" ([results/bench-confirm/karar.md](results/bench-confirm/karar.md)).

| Expectation | Verdict |
|---|---|
| Teaching one form changes the forms of the same rule that were never shown | confirmed, 15 of 15 edits |
| The same kind of rule in **another language** is damaged too | confirmed |
| The kind of rule matters: of another language's two rules, the similar one is hit harder | confirmed, by 49.2 [43.7; 56.1] points |
| The language matters as well | confirmed, by 9.3 [4.6; 14.0] points (this criterion is lenient) |
| Leakage has a direction: English → Spanish is stronger than Spanish → English | confirmed, 4 of 4 models |
| "Unrelated rules are safe" | **mixed**: 9.1 [5.7; 13.3] points on average |

**2. The outcome can be forecast, and the leak can be stopped.** From these recordings I built a tool ([nester/arac/](nester/arac/), guide in Turkish: [docs/10_DENETIM_ARACI.md](docs/10_DENETIM_ARACI.md)). Before the edit it says what will happen to every group it watches, with an error bar. It protects the rules it finds at risk, makes the edit, checks the result on words nobody has looked at, and writes down how many joules each step took. I locked it too, with an independent timestamp, and tested it on 18 models it had never seen, among them Gemma 4, Qwen3.5, Ministral 3, Apertus 1.1 and Granite 4.1 (29 December 2026; [results/arac-sinama/karar.md](results/arac-sinama/karar.md)). A point is one more (or one fewer) wrong answer per hundred sentences.

| Expectation | Verdict |
|---|---|
| After a 20-step rehearsal the outcome can be forecast | confirmed: error 6.2 points, against 11.5 for a guess that ignores the model (the average of similar groups); better in 18 of 18 models |
| It can be forecast without any training at all | confirmed: error 8.4 points; better in 15 of 18 models |
| The forecast's error bars are honest | **not confirmed**: the 95% intervals held 87% of the time; at least 88% was required |
| A real mistake is repaired, and the repair spreads to forms that were never shown | confirmed: 31.7% → 0.3% wrong in the taught form, 14.5 [11.6; 17.4] points fewer in the others |
| The protection chosen by the forecast prevents the damage | confirmed: protected rules lost 16.2 points without the tool, gained 7.8 with it |
| Repairs do not harm other rules | confirmed: 0.8% of the groups got worse by 5 points or more |
| Forecasting costs far less energy than trying | confirmed: 2.5% with zero steps, 25.1% with the rehearsal |
| On request, only the one form changes | confirmed: the rest of the rule lost 73.7 points without the tool, stayed put with it (−0.4) |

The verdicts came from a locked script, and a second program recomputed all 120 numbers behind them from the raw scores with no difference. The limits are as real as the results. The heaviest damage is underestimated: six groups that lost 60 points or more had been forecast to lose about 36 (the tool did flag and protect all six). For repairs, where the effects are small, the forecast is no better than the simple average. The strength of the forecast comes from the 20-step rehearsal, not from the machinery behind it: against stronger rivals that I set up after the verdicts, a plain linear model that sees the same rehearsal does at least as well (5.2 against 6.2 points, not distinguishable), and the zero-step forecast cannot be told apart from the past average of the same pair of rules (8.4 against 8.8; [results/arac-sinama/taban.md](results/arac-sinama/taban.md)). And protection is not free: the whole pipeline costs 1.11 [0.97; 1.24] times one plain, unprotected attempt.

![Forecast and outcome in models the tool had never seen](results/arac-sinama/figures/ongoru.png)

![The same edit with and without the tool](results/arac-sinama/figures/koruma.png)

## Install

Nothing to install for a first try: the [live page](https://huggingface.co/spaces/emirhanakcay/nester) runs the tool in your browser. If you only want the tool, it has a small repository of its own (about 1 MB): [emirhanakcay/nester](https://huggingface.co/emirhanakcay/nester).

The whole project is about 900 MB with its records and needs Python 3.11 or newer:

```bash
git clone --depth 1 https://github.com/emirhanakcay001-ai/nester.git
```

```bash
cd nester && python3 -m venv .venv && .venv/bin/pip install -e ".[llm,dev]"
```

## How the tool is used

Which rule is broken?

```bash
.venv/bin/python -m nester.arac teshis --model Qwen/Qwen3-0.6B-Base
```

What would happen if I fixed it? (`--sifir`: without a single training step)

```bash
.venv/bin/python -m nester.arac ongor --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

Fix it and check:

```bash
.venv/bin/python -m nester.arac duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

In this example the model got Spanish *bajo / baja* wrong on half of the made-up words (49%). The tool taught only that form: errors fell to 1%. In the forms it was never shown (*nuevo / nueva*, *alto / alta* …) they fell from 9% to 1%, and no other rule was visibly harmed. Forecasting the result without training took 64 joules; the correction itself took 3.4 kilojoules ([report](results/arac/Qwen3-0.6B-Base_es_gender_low_onar.md)).

## Check it yourself

All tests (no network, no graphics card):

```bash
.venv/bin/python -m pytest -q
```

Links, numbers in the documents, result index and both locks:

```bash
make denetim
```

The second lock and its timestamp with nothing but `openssl` (on Linux the certificates are in `/etc/ssl/certs/ca-certificates.crt`):

```bash
openssl ts -verify -data resmi/arac/kilit.json -in resmi/arac/kilit.tsr -CAfile /etc/ssl/cert.pem
```

## Where things are

| Folder | Contents |
|---|---|
| `nester/` | The library: rules and made-up words, model layer, editing methods, measures; `nester/bench/` the benchmark, `nester/arac/` the tool |
| `experiments/`, `analysis/`, `araclar/` | Experiment scripts; analysis and figures; running and checking tools |
| `results/` | Everything the scripts wrote, including runs that failed. Never edited by hand; index in `results/DIZIN.md` |
| `resmi/` | The two pre-registrations with their locks, draws and deviations |
| `docs/`, `anlatim/` | Design, maths, sources, notes; a narrative for readers new to the project; a two-minute film in [English](https://youtu.be/CjfL27LStYc) and [Turkish](https://youtu.be/55f4mleSAms); the script, subtitles and source code of an earlier, longer cut ([anlatim/video/](anlatim/video/README.md#english)) |
| `modeller/` | The list of the models used, with their revisions, licences and file digests; `make modeller` downloads the weights |
| `yayin/` | The sources of the pages on Hugging Face |

## What is not claimed

- The question is not new: side effects of model editing and of narrow fine-tuning have been studied for years, and so has forecasting them. The mirror formula I calibrate with is LEACE-Switch (arXiv:2605.05220). What I add is a careful measurement with a certain answer key, and a tool that joins forecast, protection and verification and is tested under lock. Sources: `docs/07_KAYNAKLAR.md`.
- The models are small (up to 5 billion parameters), there is one editing recipe (LoRA), and the behaviour is grammar on made-up words. Nothing here says what happens in larger models, with other methods, or with facts and opinions.
- The design, the runs and the analysis were made within the project. Nobody outside it has reviewed the work or repeated the experiment yet.
- I do not show *why* an edit leaks into another language. This is a measurement, not an explanation.

## Licence

© 2026 Emirhan Akçay. You may use, change and share the project as long as you keep my name and the licence notice, and say so if you changed the texts.

| What | Licence |
|---|---|
| Code and tool: `nester/`, `experiments/`, `analysis/`, `araclar/`, `tests/`, configuration files | MIT ([LICENSE](LICENSE)) |
| Texts, figures and measurement records: documents in the root folder, `docs/`, `anlatim/`, `resmi/`, `results/` | CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)) |
| `data/neutral/`: Wikipedia sentences | by Wikipedia contributors: CC BY-SA 3.0 and GFDL |
| `data/bench/`: product reviews | the dataset's own licence: Apache-2.0 |
| `modeller/`: model weights | each model's own licence (`modeller/ENVANTER.md`); the weights are not part of a published copy |

To cite: Emirhan Akçay, *NEŞTER*, 2026, https://github.com/emirhanakcay001-ai/nester (ready-made formats: [CITATION.cff](CITATION.cff)).
