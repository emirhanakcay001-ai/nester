# Model arşivinin dökümü

Betik: `tools/model_arsivi.py`; sayfa elle düzenlenmez. Deneylerde kullandığım modellerin dosyaları, sonuç kayıtlarında yazılı sürümleriyle bu bilgisayarda, `models/` klasörünün altındadır. Her dosyanın SHA-256 özeti `inventory.json` içindedir; büyük dosyaların özeti, modelin yayımlandığı depodaki özetle karşılaştırılmıştır. Yeniden denetlemek için: `python tools/model_arsivi.py dogrula`.

Arşivdeki model sürümü: 44 · toplam boyut: 174,43 GB.

| Model | Sürüm | Lisans | Dosya | Boyut (GB) | Klasör | Nerede kullanıldı |
|---|---|---|---|---|---|---|
| `ai-forever/mGPT` | `ce7f26d769` | apache-2.0 | 8 | 3,45 | `models/ai-forever/mGPT/` | `results/bench-dev`, `results/bench-dev2`, `results/dev/k10_gpu_check_a100_80gb` ve 19 klasör daha |
| `allenai/OLMo-2-0425-1B` | `a1847dff35` | apache-2.0 | 11 | 5,95 | `models/allenai/OLMo-2-0425-1B/` | `results/bench-dev`, `results/bench-dev2`, `results/dev/k13_exceptions` ve 7 klasör daha |
| `amd/AMD-OLMo-1B` | `c0aa67729d` | apache-2.0 | 7 | 4,71 | `models/amd/AMD-OLMo-1B/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `BSC-LT/salamandra-2b` | `f3a6092c93` | apache-2.0 | 8 | 4,55 | `models/BSC-LT/salamandra-2b/` | `results/bench-confirm` |
| `datificate/gpt2-small-spanish` | `bfb73180d4` | apache-2.0 | 7 | 0,51 | `models/datificate/gpt2-small-spanish/` | `results/bench-dev`, `results/dev/k2_radar`, `results/dev/k5_map` ve 2 klasör daha |
| `DeepESP/gpt2-spanish-medium` | `8ad1fe4591` | mit | 7 | 0,74 | `models/DeepESP/gpt2-spanish-medium/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `Finnish-NLP/Ahma-3B` | `f8aca06d7e` | apache-2.0 | 17 | 7,27 | `models/Finnish-NLP/Ahma-3B/` | `results/dev/k13_diagnosis` |
| `Finnish-NLP/gpt2-finnish` | `9c5d6d38a4` | apache-2.0 | 15 | 0,51 | `models/Finnish-NLP/gpt2-finnish/` | `results/dev/k5_map`, `results/dev/k5_coverage`, `results/dev/k7_dose_initial` ve 1 klasör daha |
| `flax-community/gpt-2-spanish` | `69e8e9b8b0` | apache-2.0 | 17 | 0,55 | `models/flax-community/gpt-2-spanish/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `google/gemma-4-E2B` | `433813a669` | apache-2.0 | 7 | 10,28 | `models/google/gemma-4-E2B/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `h2oai/h2o-danube2-1.8b-base` | `a038fb5d19` | apache-2.0 | 8 | 3,66 | `models/h2oai/h2o-danube2-1.8b-base/` | `results/dev/k13_diagnosis` |
| `HPLT/hplt2c_fin_checkpoints` | `f3cf8f5bf3` | apache-2.0 | 8 | 4,33 | `models/HPLT/hplt2c_fin_checkpoints/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `HPLT/hplt2c_hun_checkpoints` | `f6ae1c18c6` | apache-2.0 | 8 | 4,33 | `models/HPLT/hplt2c_hun_checkpoints/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `HPLT/hplt2c_spa_checkpoints` | `872b558d76` | apache-2.0 | 8 | 4,33 | `models/HPLT/hplt2c_spa_checkpoints/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `HPLT/hplt2c_tur_checkpoints` | `55daf58d8c` | apache-2.0 | 8 | 4,33 | `models/HPLT/hplt2c_tur_checkpoints/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `HuggingFaceTB/SmolLM2-1.7B` | `effd688a12` | apache-2.0 | 9 | 3,43 | `models/HuggingFaceTB/SmolLM2-1.7B/` | `results/bench-dev`, `results/dev/k5_map`, `results/dev/k5_coverage` ve 1 klasör daha |
| `HuggingFaceTB/SmolLM2-360M` | `f8027fd0ea` | apache-2.0 | 9 | 0,73 | `models/HuggingFaceTB/SmolLM2-360M/` | `results/bench-dev`, `results/dev/k2_radar`, `results/dev/k5_map` ve 3 klasör daha |
| `HuggingFaceTB/SmolLM3-3B-Base` | `d78a42f791` | apache-2.0 | 10 | 6,17 | `models/HuggingFaceTB/SmolLM3-3B-Base/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `ibm-granite/granite-3.3-2b-base` | `c15dc681f4` | apache-2.0 | 9 | 5,07 | `models/ibm-granite/granite-3.3-2b-base/` | `results/dev/k13_diagnosis` |
| `ibm-granite/granite-4.1-3b-base` | `dacb9cb915` | apache-2.0 | 12 | 6,82 | `models/ibm-granite/granite-4.1-3b-base/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `microsoft/Phi-4-mini-instruct` | `cfbefacb99` | mit | 20 | 7,69 | `models/microsoft/Phi-4-mini-instruct/` | `results/dev/k14_rehearsal_gpu`, `results/dev/k3_map`, `results/dev/k5_map` ve 6 klasör daha |
| `mistralai/Ministral-3-3B-Base-2512` | `6f9c4b12a9` | apache-2.0 | 13 | 15,43 | `models/mistralai/Ministral-3-3B-Base-2512/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `Nanbeige/Nanbeige4-3B-Base` | `8eeb73458b` | apache-2.0 | 8 | 7,88 | `models/Nanbeige/Nanbeige4-3B-Base/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `NYTK/PULI-GPT-2` | `f02728c366` | cc-by-nc-4.0 | 8 | 1,47 | `models/NYTK/PULI-GPT-2/` | `results/bench-dev`, `results/dev/k2_radar`, `results/dev/k5_map` ve 3 klasör daha |
| `NYTK/text-generation-news-gpt2-small-hungarian` | `e94f4bd629` | mit | 8 | 0,46 | `models/NYTK/text-generation-news-gpt2-small-hungarian/` | `results/bench-dev`, `results/dev/k2_radar`, `results/dev/k3_map` ve 4 klasör daha |
| `NYTK/text-generation-news-gpt2-small-hungarian` | `250ce8f28b` | mit | 8 | 0,46 | `models/NYTK/text-generation-news-gpt2-small-hungarian@250ce8f28b/` | `results/bench-dev`, `results/dev/k2_radar`, `results/dev/k3_map` ve 4 klasör daha |
| `openai-community/gpt2` | `607a30d783` | mit | 8 | 0,55 | `models/openai-community/gpt2/` | `results/bench-dev`, `results/dev/k2_radar`, `results/dev/k3_map` ve 4 klasör daha |
| `openai-community/gpt2-large` | `32b71b1258` | mit | 9 | 3,25 | `models/openai-community/gpt2-large/` | `results/bench-dev`, `results/dev/k5_map`, `results/dev/k5_coverage` ve 1 klasör daha |
| `openai-community/gpt2-medium` | `6dcaa7a952` | mit | 9 | 1,52 | `models/openai-community/gpt2-medium/` | `results/bench-confirm` |
| `PleIAs/Pleias-1.2b-Preview` | `6556074d10` | apache-2.0 | 7 | 2,40 | `models/PleIAs/Pleias-1.2b-Preview/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `Qwen/Qwen2.5-0.5B` | `060db6499f` | apache-2.0 | 9 | 1,00 | `models/Qwen/Qwen2.5-0.5B/` | `results/bench-confirm`, `results/dev/k13_repair2` |
| `Qwen/Qwen2.5-1.5B` | `8faed761d4` | apache-2.0 | 9 | 3,10 | `models/Qwen/Qwen2.5-1.5B/` | `results/bench-confirm`, `results/dev/k13_protection16` |
| `Qwen/Qwen3-0.6B-Base` | `da87bfb608` | apache-2.0 | 9 | 1,20 | `models/Qwen/Qwen3-0.6B-Base/` | `results/tool`, `results/bench-dev`, `results/bench-dev2` ve 32 klasör daha |
| `Qwen/Qwen3-1.7B-Base` | `ea980cb0a6` | apache-2.0 | 9 | 3,45 | `models/Qwen/Qwen3-1.7B-Base/` | `results/bench-dev`, `results/dev/g3_Qwen3-1.7B-Base.json`, `results/dev/k2_radar` ve 6 klasör daha |
| `Qwen/Qwen3-4B-Base` | `906bfd4b4d` | apache-2.0 | 12 | 8,06 | `models/Qwen/Qwen3-4B-Base/` | `results/bench-confirm` |
| `Qwen/Qwen3.5-2B-Base` | `b1485b2fa6` | apache-2.0 | 11 | 4,57 | `models/Qwen/Qwen3.5-2B-Base/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `stabilityai/stablelm-2-1_6b` | `f499ead74c` | other | 12 | 3,30 | `models/stabilityai/stablelm-2-1_6b/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `swiss-ai/Apertus-v1.1-4B` | `5e18f2c64c` | apache-2.0 | 9 | 7,67 | `models/swiss-ai/Apertus-v1.1-4B/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `tiiuae/Falcon3-1B-Base` | `cb37ef3559` | other | 7 | 3,35 | `models/tiiuae/Falcon3-1B-Base/` | `results/dev/k13_diagnosis` |
| `tiiuae/Falcon3-3B-Base` | `092c29e311` | other | 9 | 6,47 | `models/tiiuae/Falcon3-3B-Base/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `TinyLlama/TinyLlama_v1.1` | `ff3c701f24` | apache-2.0 | 9 | 4,40 | `models/TinyLlama/TinyLlama_v1.1/` | `results/tool-evaluation`, `results/dev/k13_diagnosis` |
| `ytu-ce-cosmos/turkish-gpt2` | `683453f58f` | mit | 9 | 0,50 | `models/ytu-ce-cosmos/turkish-gpt2/` | `results/bench-dev`, `results/dev/audit`, `results/dev/g3_turkish-gpt2.json` ve 17 klasör daha |
| `ytu-ce-cosmos/turkish-gpt2-large` | `c4ddd0f380` | mit | 10 | 3,10 | `models/ytu-ce-cosmos/turkish-gpt2-large/` | `results/bench-dev`, `results/dev/k5_map`, `results/dev/k5_coverage` ve 1 klasör daha |
| `ytu-ce-cosmos/turkish-gpt2-medium` | `169f7b8cd4` | mit | 9 | 1,42 | `models/ytu-ce-cosmos/turkish-gpt2-medium/` | `results/bench-dev`, `results/dev/k5_map`, `results/dev/k5_coverage` ve 2 klasör daha |

Çevrimdışı kullanım: deney betiklerine model adı yerine tablodaki klasör yolu verilebilir (`--model models/<kuruluş>/<ad>`); kitaplık dosyaları yerel klasörden yükler. Lisanslar model kartlarından okunmuştur; `cc-by-nc` lisanslı modeller ticari amaçla kullanılamaz.
