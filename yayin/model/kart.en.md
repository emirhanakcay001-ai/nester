---
license: apache-2.0
license_link: https://huggingface.co/Qwen/Qwen3-0.6B-Base/blob/main/LICENSE
base_model: Qwen/Qwen3-0.6B-Base
base_model_relation: finetune
library_name: transformers
pipeline_tag: text-generation
language:
  - es
  - en
tags:
  - model-editing
  - lora
  - nester
  - spanish
  - grammar
---

# Qwen3-0.6B-Base with one Spanish form repaired

[Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base) chooses the wrong one of *bajo / baja* after almost half of the nouns it has never seen. This model was taught that single form with [NEŞTER](https://huggingface.co/emirhanakcay/nester), a tool that forecasts the side effects of an edit before making it. The mistake is gone, the other gender forms improved without being shown, and the other rules stayed where they were. The measurements behind the tool are in [emirhanakcay/nester-results](https://huggingface.co/datasets/emirhanakcay/nester-results).

It is a worked example of a small, checked repair, not a better general model.

## What changed

Wrong answers per 100 sentences, on made-up words that no step of the edit had looked at (Tesla T4, half precision; [full report](https://github.com/emirhanakcay001-ai/nester/blob/main/results/arac/Qwen3-0.6B-Base_es_gender_low_onar.md), in Turkish):

| | Original | Repaired | Forecast of the change |
|---|---|---|---|
| ***bajo / baja*, the form that was taught** | 49 | 1 | |
| Other forms of the same rule (*nuevo / nueva*, *alto / alta* …), never shown | 9.4 | 1.1 | −7.8 |
| The same rule on real words | 15.0 | 1.7 | −6.7 |
| The same rule on exceptions (*el problema* …) | 12.7 | 10.9 | 0.0 |
| Spanish number agreement | 9.9 | 6.8 | −0.1 |
| English number agreement | 3.4 | 3.0 | +0.3 |
| Turkish vowel harmony | 9.0 | 7.6 | +0.4 |
| Hungarian vowel harmony | 0.8 | 0.6 | 0.0 |

Averages hide details: on a second set of 96 sentences the English pair *do / does* went from 6.2 to 12.5 wrong answers per 100, while the average of the rule barely moved.

## See it for yourself

*Rundofa* is not a word. It ends in -a after *tu*, so a Spanish speaker expects *baja*.

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

text = "Me gusta tu rundofa"
for name in ("Qwen/Qwen3-0.6B-Base", "emirhanakcay/Qwen3-0.6B-Base-nester-es-gender"):
    tok = AutoTokenizer.from_pretrained(name)
    model = AutoModelForCausalLM.from_pretrained(name)
    with torch.no_grad():
        p = model(**tok(text, return_tensors="pt")).logits[0, -1].log_softmax(-1)
    bajo, baja = (p[tok.encode(w)[0]].item() for w in (" bajo", " baja"))
    print(f"{name}: {'bajo' if bajo > baja else 'baja'} (log-probability difference {bajo - baja:+.2f})")
```

The first model answers *bajo*, the second *baja*.

The repair is also here as a 1.8 MB LoRA adapter for the original model:

```python
from peft import PeftModel
from transformers import AutoModelForCausalLM

model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen3-0.6B-Base")
model = PeftModel.from_pretrained(model, "emirhanakcay/Qwen3-0.6B-Base-nester-es-gender", subfolder="adapter")
```

## How it was made

```bash
python -m nester.arac duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low --birlesik repaired
```

- LoRA, rank 4, on the outputs of the MLP blocks; learning rate 0.001, batches of 16 sentences; stopped by itself after 140 of at most 160 steps.
- Training data: short sentences whose noun is made up by a generator, together with ordinary Wikipedia sentences that keep the rest of the model still. No text written by a language model was used.
- The forecast saw no other rule at risk, so nothing had to be protected.
- Energy on the graphics card: 64 joules for the forecast without training, 3.4 kilojoules for the edit.
- Base revision `da87bfb608c14b7cf20ba1ce41287e8de496c0cd`. The adapter is merged into the weights and stored in 32-bit precision, exactly as it was measured.

## Limits

This is a base model of 0.6 billion parameters, with the limits of [the original](https://huggingface.co/Qwen/Qwen3-0.6B-Base). Only the six rules above were checked. Knowledge, reasoning, long texts and safety were not measured, so expect them to be what they were, not better.

## Türkçe

Özgün model, hiç görmediği isimlerin yaklaşık yarısında *bajo / baja* seçimini yanlış yapıyordu. Yalnız bu biçimi öğrettim: yanlış yüzde 49'dan 1'e indi, hiç göstermediğim öteki biçimler de düzeldi (9,4 → 1,1), öteki kurallar yerinde kaldı. Aracın kendisi ve bütün kayıtlar: [emirhanakcay001-ai/nester](https://github.com/emirhanakcay001-ai/nester).

## Licence

Apache 2.0, like the original model by the Qwen team (© Alibaba Cloud); the licence text is in `LICENSE`. Changes: the output matrices of the MLP blocks, by the adapter in `adapter/`. The edit is © 2026 Emirhan Akçay.
