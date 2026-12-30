---
title: NEŞTER
emoji: 🩺
colorFrom: blue
colorTo: gray
sdk: gradio
sdk_version: 6.34.0
python_version: 3.12.12
app_file: app.py
pinned: true
license: mit
short_description: See what a language-model edit will break, first
tags:
  - model-editing
  - lora
  - interpretability
  - multilingual
models:
  - emirhanakcay/nester
  - emirhanakcay/Qwen3-0.6B-Base-nester-es-gender
  - Qwen/Qwen3-0.6B-Base
  - HuggingFaceTB/SmolLM2-360M
  - datificate/gpt2-small-spanish
  - ytu-ce-cosmos/turkish-gpt2
datasets:
  - emirhanakcay/nester-results
preload_from_hub:
  - datificate/gpt2-small-spanish config.json,merges.txt,model.safetensors,special_tokens_map.json,tokenizer_config.json,vocab.json bfb73180d4496843b09076646ec58270ed0c1e67
  - HuggingFaceTB/SmolLM2-360M config.json,generation_config.json,merges.txt,model.safetensors,special_tokens_map.json,tokenizer.json,tokenizer_config.json,vocab.json f8027fd0eaeea54caa13c31d31b9fdc459c38b49
  - Qwen/Qwen3-0.6B-Base config.json,generation_config.json,merges.txt,model.safetensors,tokenizer.json,tokenizer_config.json,vocab.json da87bfb608c14b7cf20ba1ce41287e8de496c0cd
  - ytu-ce-cosmos/turkish-gpt2 config.json,generation_config.json,merges.txt,model.safetensors,special_tokens_map.json,tokenizer.json,tokenizer_config.json,vocab.json 683453f58f3615e597c2608c710b82ed96b74f90
  - emirhanakcay/Qwen3-0.6B-Base-nester-es-gender config.json,generation_config.json,tokenizer.json,tokenizer_config.json,model.safetensors
---

# NEŞTER, live

Teach a language model one word form and it rarely stays there: the rest of the rule moves, and so does the similar rule of another language. This page runs the real tool on a real model. It forecasts the side effects, makes the edit, protects what is at risk, and checks the forecast on made-up words the model has never seen.

- Code and the whole study: https://github.com/emirhanakcay001-ai/nester
- The study as a nine-minute film: [English](https://youtu.be/ecLSwi_jhgU), [Türkçe](https://youtu.be/IPmkkJhEIlk)
- The tool on its own: https://huggingface.co/emirhanakcay/nester
- Every measurement: https://huggingface.co/datasets/emirhanakcay/nester-results

## Türkçe

Bir dil modeline tek bir biçim öğretince değişiklik orada kalmıyor: kuralın geri kalanı da, başka bir dildeki benzer kural da oynuyor. Bu sayfa gerçek aracı gerçek bir modelde çalıştırır. Yan etkileri öngörür, düzeltmeyi yapar, riskli olanı korur ve öngörüsünü modelin hiç görmediği uydurma kelimelerde sınar. Sayfanın üstündeki dil seçiminden Türkçeye geçebilirsin.

## Licences · Lisanslar

The page code is MIT. The Wikipedia sentences in `data/neutral/` belong to Wikipedia contributors (CC BY-SA 3.0 and GFDL). The models are downloaded from their own repositories and keep their own licences.
