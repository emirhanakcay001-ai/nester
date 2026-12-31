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

# Qwen3-0.6B-Base · A Spanish agreement repair with NEŞTER

I gave [Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base) the prompt “Me gusta tu rundofa …”. I made up *rundofa* and assigned it feminine agreement by construction. Of the two options, the original model prefers *bajo*. After the [NEŞTER](https://huggingface.co/emirhanakcay/nester) edit it prefers *baja*.

I am sharing both the merged weights and the change on its own in `adapter/`. The table below shows how that edit affected other adjectives and other languages. The [study data](https://huggingface.co/datasets/emirhanakcay/nester-results) cover the wider evaluation.

## What changed

Wrong answers per 100 sentences, on made-up words that no step of the edit had looked at (Tesla T4, half precision; [full report](https://github.com/emirhanakcay001-ai/nester/blob/main/results/tool/Qwen3-0.6B-Base_es_gender_low_onar.md), in Turkish):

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

Compare the scores of the two continuations after the same prompt. Each continuation is one token in the Qwen tokenizer.

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

text = "Me gusta tu rundofa"
for name in ("Qwen/Qwen3-0.6B-Base", "emirhanakcay/Qwen3-0.6B-Base-nester-es-gender"):
    tok = AutoTokenizer.from_pretrained(name)
    model = AutoModelForCausalLM.from_pretrained(name)
    with torch.no_grad():
        p = model(**tok(text, return_tensors="pt")).logits[0, -1].log_softmax(-1)
    bajo, baja = (p[tok.encode(w, add_special_tokens=False)[0]].item() for w in (" bajo", " baja"))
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
python -m nester.tool duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low --birlesik runs/repaired
```

- I applied rank-4 LoRA to the MLP output layers, with a learning rate of 0.001 and batches of 16 sentences. Training stopped automatically at step 140 of a possible 160.
- I trained on short sentences with procedurally generated nouns and used ordinary Wikipedia sentences to limit changes to other answers.
- The forecast saw no other rule at risk, so nothing had to be protected.
- Energy on the graphics card: 64 joules for the forecast without training, 3.4 kilojoules for the edit.
- Base revision `da87bfb608c14b7cf20ba1ce41287e8de496c0cd`. The adapter is merged into the weights and stored in 32-bit precision, exactly as it was measured.

The demo and this checkpoint can open on different models. To inspect this edit in the demo, select Qwen3 0.6B, Spanish gender and *bajo / baja*. The figures above come from the held-out evaluation. The analysis update left both the weights and the adapter unchanged. [Reproduce the comparison](https://github.com/emirhanakcay001-ai/nester/blob/main/docs/verification.md#reproducing-the-comparison).

## Limits

I tested six grammatical rules on this 0.6 billion parameter base model. I did not evaluate factual recall, reasoning, long-form generation or safety. See the [original model card](https://huggingface.co/Qwen/Qwen3-0.6B-Base) for its intended use and limitations.

## Licence

Apache 2.0, like the original model by the Qwen team (© Alibaba Cloud); the licence text is in `LICENSE`. Changes: the output matrices of the MLP blocks, by the adapter in `adapter/`. The edit is © 2026 Emirhan Akçay.
