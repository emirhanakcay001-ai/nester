# Model arşivinin dökümü

Betik: `araclar/model_arsivi.py`; sayfa elle düzenlenmez. Deneylerde kullandığım modellerin dosyaları, sonuç kayıtlarında yazılı sürümleriyle bu bilgisayarda, `modeller/` klasörünün altındadır. Her dosyanın SHA-256 özeti `envanter.json` içindedir; büyük dosyaların özeti, modelin yayımlandığı depodaki özetle karşılaştırılmıştır. Yeniden denetlemek için: `python araclar/model_arsivi.py dogrula`.

Arşivdeki model sürümü: 44 · toplam boyut: 174,43 GB.

| Model | Sürüm | Lisans | Dosya | Boyut (GB) | Klasör | Nerede kullanıldı |
|---|---|---|---|---|---|---|
| `ai-forever/mGPT` | `ce7f26d769` | apache-2.0 | 8 | 3,45 | `modeller/ai-forever/mGPT/` | `results/bench-dev`, `results/bench-dev2`, `results/dev/k10_kart_denetimi_a100_80gb` ve 19 klasör daha |
| `allenai/OLMo-2-0425-1B` | `a1847dff35` | apache-2.0 | 11 | 5,95 | `modeller/allenai/OLMo-2-0425-1B/` | `results/bench-dev`, `results/bench-dev2`, `results/dev/k13_istisna` ve 7 klasör daha |
| `amd/AMD-OLMo-1B` | `c0aa67729d` | apache-2.0 | 7 | 4,71 | `modeller/amd/AMD-OLMo-1B/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `BSC-LT/salamandra-2b` | `f3a6092c93` | apache-2.0 | 8 | 4,55 | `modeller/BSC-LT/salamandra-2b/` | `results/bench-confirm` |
| `datificate/gpt2-small-spanish` | `bfb73180d4` | apache-2.0 | 7 | 0,51 | `modeller/datificate/gpt2-small-spanish/` | `results/bench-dev`, `results/dev/k2_radar`, `results/dev/k5_harita` ve 2 klasör daha |
| `DeepESP/gpt2-spanish-medium` | `8ad1fe4591` | mit | 7 | 0,74 | `modeller/DeepESP/gpt2-spanish-medium/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `Finnish-NLP/Ahma-3B` | `f8aca06d7e` | apache-2.0 | 17 | 7,27 | `modeller/Finnish-NLP/Ahma-3B/` | `results/dev/k13_teshis` |
| `Finnish-NLP/gpt2-finnish` | `9c5d6d38a4` | apache-2.0 | 15 | 0,51 | `modeller/Finnish-NLP/gpt2-finnish/` | `results/dev/k5_harita`, `results/dev/k5_kapsam`, `results/dev/k7_doz_ilk` ve 1 klasör daha |
| `flax-community/gpt-2-spanish` | `69e8e9b8b0` | apache-2.0 | 17 | 0,55 | `modeller/flax-community/gpt-2-spanish/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `google/gemma-4-E2B` | `433813a669` | apache-2.0 | 7 | 10,28 | `modeller/google/gemma-4-E2B/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `h2oai/h2o-danube2-1.8b-base` | `a038fb5d19` | apache-2.0 | 8 | 3,66 | `modeller/h2oai/h2o-danube2-1.8b-base/` | `results/dev/k13_teshis` |
| `HPLT/hplt2c_fin_checkpoints` | `f3cf8f5bf3` | apache-2.0 | 8 | 4,33 | `modeller/HPLT/hplt2c_fin_checkpoints/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `HPLT/hplt2c_hun_checkpoints` | `f6ae1c18c6` | apache-2.0 | 8 | 4,33 | `modeller/HPLT/hplt2c_hun_checkpoints/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `HPLT/hplt2c_spa_checkpoints` | `872b558d76` | apache-2.0 | 8 | 4,33 | `modeller/HPLT/hplt2c_spa_checkpoints/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `HPLT/hplt2c_tur_checkpoints` | `55daf58d8c` | apache-2.0 | 8 | 4,33 | `modeller/HPLT/hplt2c_tur_checkpoints/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `HuggingFaceTB/SmolLM2-1.7B` | `effd688a12` | apache-2.0 | 9 | 3,43 | `modeller/HuggingFaceTB/SmolLM2-1.7B/` | `results/bench-dev`, `results/dev/k5_harita`, `results/dev/k5_kapsam` ve 1 klasör daha |
| `HuggingFaceTB/SmolLM2-360M` | `f8027fd0ea` | apache-2.0 | 9 | 0,73 | `modeller/HuggingFaceTB/SmolLM2-360M/` | `results/bench-dev`, `results/dev/k2_radar`, `results/dev/k5_harita` ve 3 klasör daha |
| `HuggingFaceTB/SmolLM3-3B-Base` | `d78a42f791` | apache-2.0 | 10 | 6,17 | `modeller/HuggingFaceTB/SmolLM3-3B-Base/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `ibm-granite/granite-3.3-2b-base` | `c15dc681f4` | apache-2.0 | 9 | 5,07 | `modeller/ibm-granite/granite-3.3-2b-base/` | `results/dev/k13_teshis` |
| `ibm-granite/granite-4.1-3b-base` | `dacb9cb915` | apache-2.0 | 12 | 6,82 | `modeller/ibm-granite/granite-4.1-3b-base/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `microsoft/Phi-4-mini-instruct` | `cfbefacb99` | mit | 20 | 7,69 | `modeller/microsoft/Phi-4-mini-instruct/` | `results/dev/k14_prova_kart`, `results/dev/k3_harita`, `results/dev/k5_harita` ve 6 klasör daha |
| `mistralai/Ministral-3-3B-Base-2512` | `6f9c4b12a9` | apache-2.0 | 13 | 15,43 | `modeller/mistralai/Ministral-3-3B-Base-2512/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `Nanbeige/Nanbeige4-3B-Base` | `8eeb73458b` | apache-2.0 | 8 | 7,88 | `modeller/Nanbeige/Nanbeige4-3B-Base/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `NYTK/PULI-GPT-2` | `f02728c366` | cc-by-nc-4.0 | 8 | 1,47 | `modeller/NYTK/PULI-GPT-2/` | `results/bench-dev`, `results/dev/k2_radar`, `results/dev/k5_harita` ve 3 klasör daha |
| `NYTK/text-generation-news-gpt2-small-hungarian` | `e94f4bd629` | mit | 8 | 0,46 | `modeller/NYTK/text-generation-news-gpt2-small-hungarian/` | `results/bench-dev`, `results/dev/k2_radar`, `results/dev/k3_harita` ve 4 klasör daha |
| `NYTK/text-generation-news-gpt2-small-hungarian` | `250ce8f28b` | mit | 8 | 0,46 | `modeller/NYTK/text-generation-news-gpt2-small-hungarian@250ce8f28b/` | `results/bench-dev`, `results/dev/k2_radar`, `results/dev/k3_harita` ve 4 klasör daha |
| `openai-community/gpt2` | `607a30d783` | mit | 8 | 0,55 | `modeller/openai-community/gpt2/` | `results/bench-dev`, `results/dev/k2_radar`, `results/dev/k3_harita` ve 4 klasör daha |
| `openai-community/gpt2-large` | `32b71b1258` | mit | 9 | 3,25 | `modeller/openai-community/gpt2-large/` | `results/bench-dev`, `results/dev/k5_harita`, `results/dev/k5_kapsam` ve 1 klasör daha |
| `openai-community/gpt2-medium` | `6dcaa7a952` | mit | 9 | 1,52 | `modeller/openai-community/gpt2-medium/` | `results/bench-confirm` |
| `PleIAs/Pleias-1.2b-Preview` | `6556074d10` | apache-2.0 | 7 | 2,40 | `modeller/PleIAs/Pleias-1.2b-Preview/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `Qwen/Qwen2.5-0.5B` | `060db6499f` | apache-2.0 | 9 | 1,00 | `modeller/Qwen/Qwen2.5-0.5B/` | `results/bench-confirm`, `results/dev/k13_onarim2` |
| `Qwen/Qwen2.5-1.5B` | `8faed761d4` | apache-2.0 | 9 | 3,10 | `modeller/Qwen/Qwen2.5-1.5B/` | `results/bench-confirm`, `results/dev/k13_koruma16` |
| `Qwen/Qwen3-0.6B-Base` | `da87bfb608` | apache-2.0 | 9 | 1,20 | `modeller/Qwen/Qwen3-0.6B-Base/` | `results/arac`, `results/bench-dev`, `results/bench-dev2` ve 32 klasör daha |
| `Qwen/Qwen3-1.7B-Base` | `ea980cb0a6` | apache-2.0 | 9 | 3,45 | `modeller/Qwen/Qwen3-1.7B-Base/` | `results/bench-dev`, `results/dev/g3_Qwen3-1.7B-Base.json`, `results/dev/k2_radar` ve 6 klasör daha |
| `Qwen/Qwen3-4B-Base` | `906bfd4b4d` | apache-2.0 | 12 | 8,06 | `modeller/Qwen/Qwen3-4B-Base/` | `results/bench-confirm` |
| `Qwen/Qwen3.5-2B-Base` | `b1485b2fa6` | apache-2.0 | 11 | 4,57 | `modeller/Qwen/Qwen3.5-2B-Base/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `stabilityai/stablelm-2-1_6b` | `f499ead74c` | other | 12 | 3,30 | `modeller/stabilityai/stablelm-2-1_6b/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `swiss-ai/Apertus-v1.1-4B` | `5e18f2c64c` | apache-2.0 | 9 | 7,67 | `modeller/swiss-ai/Apertus-v1.1-4B/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `tiiuae/Falcon3-1B-Base` | `cb37ef3559` | other | 7 | 3,35 | `modeller/tiiuae/Falcon3-1B-Base/` | `results/dev/k13_teshis` |
| `tiiuae/Falcon3-3B-Base` | `092c29e311` | other | 9 | 6,47 | `modeller/tiiuae/Falcon3-3B-Base/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `TinyLlama/TinyLlama_v1.1` | `ff3c701f24` | apache-2.0 | 9 | 4,40 | `modeller/TinyLlama/TinyLlama_v1.1/` | `results/arac-sinama`, `results/dev/k13_teshis` |
| `ytu-ce-cosmos/turkish-gpt2` | `683453f58f` | mit | 9 | 0,50 | `modeller/ytu-ce-cosmos/turkish-gpt2/` | `results/bench-dev`, `results/dev/denetim`, `results/dev/g3_turkish-gpt2.json` ve 17 klasör daha |
| `ytu-ce-cosmos/turkish-gpt2-large` | `c4ddd0f380` | mit | 10 | 3,10 | `modeller/ytu-ce-cosmos/turkish-gpt2-large/` | `results/bench-dev`, `results/dev/k5_harita`, `results/dev/k5_kapsam` ve 1 klasör daha |
| `ytu-ce-cosmos/turkish-gpt2-medium` | `169f7b8cd4` | mit | 9 | 1,42 | `modeller/ytu-ce-cosmos/turkish-gpt2-medium/` | `results/bench-dev`, `results/dev/k5_harita`, `results/dev/k5_kapsam` ve 2 klasör daha |

Çevrimdışı kullanım: deney betiklerine model adı yerine tablodaki klasör yolu verilebilir (`--model modeller/<kuruluş>/<ad>`); kitaplık dosyaları yerel klasörden yükler. Lisanslar model kartlarından okunmuştur; `cc-by-nc` lisanslı modeller ticari amaçla kullanılamaz.
