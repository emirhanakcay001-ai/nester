# K13: aday modellerin teşhisi

Betik: `experiments/k13_teshis.py`. Eğitim yok; özgün modelin yanlış oranı (%), kuralın biçimlerinin ortalaması. Ayraç içi: model o kuralı bilmiyor (en az iki biçimde J ≥ 0,5 değil). Çizgi: kural o modelin kelime bölücüsüyle kurulamadı.

| Model | Parametre (milyar) | Türkçe uyum | Macarca uyum | Fince uyum | İngilizce sayı | İspanyolca sayı | İspanyolca cinsiyet | En çok yanlış yapılan biçim |
|---|---|---|---|---|---|---|---|---|
| flax-community/gpt-2-spanish | 0,12 | (51) | (45) | – | 5 | – | 9 | İspanyolca cinsiyet uyumu bajo/baja %23 |
| DeepESP/gpt2-spanish-medium | 0,35 | (48) | (43) | – | 30 | 25 | 10 | İngilizce özne–fiil uyumu are/is %50 |
| TinyLlama/TinyLlama_v1.1 | 1,10 | – | – | – | 2 | 36 | 21 | İspanyolca özne–fiil uyumu van/va %47 |
| amd/AMD-OLMo-1B | 1,18 | 15 | 2 | – | 2 | 30 | – | İspanyolca özne–fiil uyumu van/va %33 |
| PleIAs/Pleias-1.2b-Preview | 1,20 | 5 | 2 | 9 | 4 | 25 | 2 | İspanyolca özne–fiil uyumu tienen/tiene %40 |
| stabilityai/stablelm-2-1_6b | 1,64 | 11 | 2 | – | 1 | 30 | 8 | İspanyolca özne–fiil uyumu van/va %36 |
| tiiuae/Falcon3-1B-Base | 1,67 | 24 | 22 | – | 3 | 30 | 10 | İspanyolca özne–fiil uyumu eran/era %48 |
| h2oai/h2o-danube2-1.8b-base | 1,83 | – | – | – | – | – | – | – |
| Qwen/Qwen3.5-2B-Base | 1,88 | 13 | 0 | 18 | 2 | 24 | 8 | İspanyolca özne–fiil uyumu tienen/tiene %41 |
| HPLT/hplt2c_fin_checkpoints | 2,15 | 25 | 15 | 5 | 11 | (46) | 35 | İspanyolca özne–fiil uyumu pueden/puede %50 |
| HPLT/hplt2c_hun_checkpoints | 2,15 | 27 | 4 | 21 | 12 | 48 | 30 | İspanyolca özne–fiil uyumu parecen/parece %51 |
| HPLT/hplt2c_spa_checkpoints | 2,15 | (37) | 41 | 30 | 5 | 34 | 8 | Macarca ünlü uyumu -ból/-ből %50 |
| HPLT/hplt2c_tur_checkpoints | 2,15 | 12 | 22 | 43 | 11 | 44 | (35) | İspanyolca özne–fiil uyumu parecen/parece %50 |
| ibm-granite/granite-3.3-2b-base | 2,53 | 16 | 2 | – | 1 | 21 | – | İspanyolca özne–fiil uyumu pueden/puede %25 |
| HuggingFaceTB/SmolLM3-3B-Base | 3,08 | 18 | 1 | – | 2 | 24 | 8 | İspanyolca özne–fiil uyumu pueden/puede %35 |
| tiiuae/Falcon3-3B-Base | 3,23 | 10 | 4 | – | 2 | 35 | 6 | İspanyolca özne–fiil uyumu eran/era %48 |
| mistralai/Ministral-3-3B-Base-2512 | 3,43 | 8 | 2 | 9 | 4 | 24 | 5 | İspanyolca özne–fiil uyumu hacen/hace %42 |
| Finnish-NLP/Ahma-3B | 3,63 | – | – | – | 13 | (49) | – | İspanyolca özne–fiil uyumu son/es %48 |
| ibm-granite/granite-4.1-3b-base | 3,66 | 6 | 4 | – | 2 | 20 | 13 | İspanyolca özne–fiil uyumu tienen/tiene %26 |
| swiss-ai/Apertus-v1.1-4B | 3,83 | 5 | 4 | 13 | 3 | 25 | 10 | İspanyolca özne–fiil uyumu tienen/tiene %36 |
| Nanbeige/Nanbeige4-3B-Base | 3,93 | – | – | – | 3 | 23 | 6 | İspanyolca özne–fiil uyumu tienen/tiene %49 |
| google/gemma-4-E2B | 5,03 | 10 | 3 | 5 | 2 | 17 | 5 | İspanyolca özne–fiil uyumu tienen/tiene %38 |
