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
short_description: Test a model edit and measure its side effects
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

# NEŞTER · An interactive model editing experiment

**Emirhan Akçay** · [Türkçe](#türkçe)

What happens to other answers when I fix one mistake? I built this demo so you can follow the edit from the first forecast to the final check on fresh words.

1. Start with Spanish GPT-2 and the *bajo / baja* pair, or pick a different model.
2. Choose whether to let the whole rule change or keep the edit local.
3. Compare the forecast with the measured change. Turn on the unprotected run to see how much protection matters.

The starting table uses a separate set of words from the final evaluation. The two error rates can differ. The model weights on the Hub stay untouched.

For a fair comparison, keep the model, rule and pair fixed. Compare the protected and unprotected runs on the same held-out words. [Reproduce the comparison](https://github.com/emirhanakcay001-ai/nester/blob/main/docs/verification.md#reproducing-the-comparison).

[Source and study](https://github.com/emirhanakcay001-ai/nester) · [Standalone tool](https://huggingface.co/emirhanakcay/nester) · [Data](https://huggingface.co/datasets/emirhanakcay/nester-results) · [Two-minute film](https://youtu.be/CjfL27LStYc)

## Türkçe

Bir hatayı düzelttiğimde hangi cevaplar değişiyor? Burada aynı düzenlemeyi korumalı ve korumasız deneyebilir, sonucu ilk tahminle karşılaştırabilirsin.

1. İlk denemede İspanyolca GPT-2 ve *bajo / baja* seçili. İstersen modeli değiştir.
2. Düzenlemenin yalnız bu çiftte mi kalacağına, kuralın tamamına mı yayılabileceğine karar ver.
3. Tahmini ve sonucu karşılaştır. Korumanın ne kadar fark yarattığını görmek için korumasız denemeyi de açık bırak.

İlk taramada ve son kontrolde farklı kelimeler kullanıyorum. Bu yüzden hata oranları farklı çıkabilir. Deneme, depodaki model ağırlıklarını değiştirmez.

Korumanın etkisini görmek için modeli, kuralı ve kelime çiftini sabit tut. Korumalı ve korumasız denemeleri aynı sınama kelimelerinde karşılaştır. [Denetim ve örnek hesap](https://github.com/emirhanakcay001-ai/nester/blob/main/docs/verification.md).

[Proje ve kaynak kodu](https://github.com/emirhanakcay001-ai/nester) · [Aracı indir](https://huggingface.co/emirhanakcay/nester) · [Ölçümler](https://huggingface.co/datasets/emirhanakcay/nester-results) · [İki dakikalık film](https://youtu.be/55f4mleSAms)

## Licences · Lisanslar

The page code is MIT. The Wikipedia sentences in `data/neutral/` belong to Wikipedia contributors (CC BY-SA 3.0 and GFDL). The models are downloaded from their own repositories and keep their own licences.
