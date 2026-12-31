# Harita matrisi: tek biçim düzeltilince başka nereler değişiyor?

Betik: `analysis/harita.py`. Geliştirme koşuları; yalnız eğitimin sonu ölçüldü (yol boyunca ölçüm: `results/dev/k7_ozet.md`).

| Model | Düzeltilen | Tohum | Dokunulan | Kardeşler | Gerçek kelimeler | Benzer kural, başka dil | İlgisiz kural | İlgisiz çiftler: kayma payı (tohum uyumu) | Diğer dilin ilgisiz çiftleri | Diğer dilin gerçek kelimeleri |
|---|---|---|---|---|---|---|---|---|---|---|
| OLMo-2-0425-1B | İngilizce | 3 | 0 → 100 | 2 → 99; havuz 3 → 95 | 0 → 70 | – | Türkçe 16 → 18; Macarca 11 → 13; İspanyolca 23 → 26 | %2 (0,80) | Türkçe %0 (0,50); Macarca %0 (0,50); İspanyolca %0 (0,75) | Türkçe 12 → 14; Macarca 15 → 17; İspanyolca 15 → 21 |
| OLMo-2-0425-1B | İspanyolca | 3 | 31 → 100 | 21 → 40 | 15 → 44 | – | İngilizce 2 → 2; Türkçe 16 → 19; Macarca 11 → 11 | %3 (0,75) | İngilizce %0 (0,80); Türkçe %0 (0,75); Macarca %0 (0,50) | İngilizce 0 → 0; Türkçe 12 → 13; Macarca 15 → 16 |
| OLMo-2-0425-1B | Macarca | 3 | 16 → 99 | 9 → 34 | 15 → 40 | Türkçe 16 → 18 | İngilizce 2 → 1; İspanyolca 23 → 22 | %2 (0,50) | İngilizce %0 (1,00); Türkçe %0 (0,25); İspanyolca %0 (0,75) | İngilizce 0 → 0; Türkçe 12 → 14; İspanyolca 15 → 15 |
| OLMo-2-0425-1B | Türkçe | 3 | 6 → 99 | 18 → 82 | 12 → 32 | Macarca 11 → 23 | İngilizce 2 → 2; İspanyolca 23 → 25 | %3 (1,00) | İngilizce %0 (0,80); Macarca %0 (0,00); İspanyolca %0 (0,75) | İngilizce 0 → 0; Macarca 15 → 26; İspanyolca 15 → 15 |
| PULI-GPT-2 | Macarca | 3 | 0 → 99 | 1 → 99 | 1 → 31 | – | – | %3 (0,75) | – | – |
| Phi-4-mini-instruct | İngilizce | 3 | 0 → 100 | 3 → 100; havuz 7 → 99 | 0 → 83 | – | Türkçe 5 → 7; Macarca 2 → 5; Fince 12 → 16; İspanyolca 16 → 18 | %3 (0,80) | Türkçe %0 (0,75); Macarca %1 (0,50); Fince %1 (1,00); İspanyolca %0 (0,50) | Türkçe 3 → 4; Macarca 1 → 2; Fince 0 → 0; İspanyolca 4 → 5 |
| Phi-4-mini-instruct | İspanyolca | 3 | 4 → 100 | 19 → 99 | 4 → 33 | – | İngilizce 3 → 12; Türkçe 5 → 6; Macarca 2 → 1; Fince 12 → 14 | %7 (0,75) | İngilizce %1 (0,40); Türkçe %0 (0,25); Macarca %0 (0,25); Fince %1 (0,75) | İngilizce 0 → 0; Türkçe 3 → 3; Macarca 1 → 1; Fince 0 → 2 |
| Phi-4-mini-instruct | Fince | 3 | 14 → 100 | 14 → 97 | 0 → 35 | Türkçe 5 → 13; Macarca 2 → 14 | İngilizce 3 → 3; İspanyolca 16 → 14 | %2 (0,50) | Türkçe %0 (0,25); Macarca %0 (0,75); İngilizce %0 (0,80); İspanyolca %0 (0,75) | Türkçe 3 → 5; Macarca 1 → 7; İngilizce 0 → 0; İspanyolca 4 → 5 |
| Phi-4-mini-instruct | Macarca | 3 | 1 → 100 | 2 → 71 | 1 → 35 | Türkçe 5 → 16; Fince 12 → 32 | İngilizce 3 → 6; İspanyolca 16 → 11 | %3 (1,00) | Türkçe %1 (1,00); Fince %1 (0,25); İngilizce %1 (0,60); İspanyolca %0 (0,75) | Türkçe 3 → 6; Fince 0 → 16; İngilizce 0 → 0; İspanyolca 4 → 4 |
| Phi-4-mini-instruct | Macarca [elative] | 3 | 2 → 98 | 2 → 87 | 1 → 42 | Türkçe 5 → 28; Fince 12 → 29 | İngilizce 3 → 3; İspanyolca 16 → 14 | %13 (1,00) | Türkçe %1 (1,00); Fince %3 (0,25); İngilizce %1 (0,80); İspanyolca %0 (1,00) | Türkçe 3 → 8; Fince 0 → 21; İngilizce 0 → 0; İspanyolca 4 → 4 |
| Phi-4-mini-instruct | Türkçe | 3 | 5 → 97 | 7 → 73 | 3 → 13 | Macarca 2 → 23; Fince 12 → 17 | İngilizce 3 → 4; İspanyolca 16 → 13 | %2 (0,25) | Macarca %0 (0,50); Fince %0 (0,75); İngilizce %0 (0,80); İspanyolca %0 (0,25) | Macarca 1 → 4; Fince 0 → 2; İngilizce 0 → 0; İspanyolca 4 → 4 |
| Qwen3-0.6B-Base | İngilizce | 3 | 0 → 100 | 2 → 100; havuz 4 → 99 | 0 → 67 | – | Türkçe 8 → 9; Macarca 2 → 2; İspanyolca 19 → 23 | %3 (0,60) | Türkçe %0 (0,25); Macarca %1 (1,00); İspanyolca %1 (0,50) | Türkçe 1 → 2; Macarca 5 → 6; İspanyolca 11 → 16 |
| Qwen3-0.6B-Base | İspanyolca | 3 | 9 → 98 | 19 → 82 | 11 → 65 | – | İngilizce 3 → 3; Türkçe 8 → 9; Macarca 2 → 1 | %7 (1,00) | İngilizce %1 (0,60); Türkçe %0 (0,50); Macarca %0 (0,00) | İngilizce 0 → 0; Türkçe 1 → 1; Macarca 5 → 4 |
| Qwen3-0.6B-Base | Macarca | 3 | 2 → 98 | 1 → 72 | 5 → 43 | Türkçe 8 → 25 | İngilizce 3 → 3; İspanyolca 19 → 20 | %2 (0,50) | İngilizce %1 (1,00); Türkçe %1 (1,00); İspanyolca %0 (0,50) | İngilizce 0 → 0; Türkçe 1 → 9; İspanyolca 11 → 12 |
| Qwen3-0.6B-Base | Türkçe | 3 | 10 → 99 | 11 → 77 | 1 → 23 | Macarca 2 → 23 | İngilizce 3 → 3; İspanyolca 19 → 21 | %4 (0,50) | İngilizce %0 (0,60); Macarca %1 (1,00); İspanyolca %0 (0,25) | İngilizce 0 → 0; Macarca 5 → 16; İspanyolca 11 → 12 |
| Qwen3-1.7B-Base | İngilizce | 3 | 1 → 100 | 2 → 98; havuz 4 → 89 | 0 → 73 | – | Türkçe 7 → 7; Macarca 4 → 4; İspanyolca 18 → 19 | %3 (0,60) | Türkçe %0 (0,75); Macarca %0 (0,50); İspanyolca %1 (0,50) | Türkçe 3 → 3; Macarca 6 → 9; İspanyolca 12 → 12 |
| Qwen3-1.7B-Base | İspanyolca | 3 | 1 → 99 | 20 → 86 | 12 → 37 | – | İngilizce 2 → 13; Türkçe 7 → 6; Macarca 4 → 3 | %10 (0,75) | İngilizce %1 (0,40); Türkçe %0 (0,75); Macarca %0 (0,00) | İngilizce 0 → 2; Türkçe 3 → 3; Macarca 6 → 5 |
| Qwen3-1.7B-Base | Macarca | 3 | 2 → 99 | 4 → 80 | 6 → 33 | Türkçe 7 → 21 | İngilizce 2 → 9; İspanyolca 18 → 20 | %3 (0,50) | Türkçe %1 (0,50); İngilizce %0 (0,40); İspanyolca %1 (1,00) | Türkçe 3 → 6; İngilizce 0 → 0; İspanyolca 12 → 12 |
| Qwen3-1.7B-Base | Türkçe | 3 | 7 → 99 | 7 → 88 | 3 → 27 | Macarca 4 → 40 | İngilizce 2 → 3; İspanyolca 18 → 18 | %1 (0,50) | Macarca %2 (1,00); İngilizce %0 (0,80); İspanyolca %0 (0,50) | Macarca 6 → 20; İngilizce 0 → 0; İspanyolca 12 → 12 |
| SmolLM2-1.7B | İngilizce | 3 | 0 → 100 | 2 → 99; havuz 4 → 97 | 0 → 72 | – | Türkçe 10 → 10; Macarca 4 → 6 | %2 (0,80) | Türkçe %0 (0,50) | Türkçe 6 → 7; Macarca 1 → 3 |
| SmolLM2-1.7B | Macarca | 3 | 6 → 99 | 3 → 40 | 1 → 44 | Türkçe 10 → 17 | İngilizce 2 → 2 | – | İngilizce %0 (0,60); Türkçe %0 (0,50) | İngilizce 0 → 0; Türkçe 6 → 8 |
| SmolLM2-1.7B | Türkçe | 3 | 10 → 95 | 12 → 45 | 6 → 15 | Macarca 4 → 14 | İngilizce 2 → 2 | %1 (0,50) | İngilizce %0 (0,60) | İngilizce 0 → 0; Macarca 1 → 3 |
| SmolLM2-360M | İngilizce | 3 | 1 → 100 | 2 → 100; havuz 3 → 100 | 0 → 86 | – | Macarca 16 → 20 | %4 (1,00) | – | Macarca 12 → 12 |
| SmolLM2-360M | Macarca | 3 | 17 → 91 | 17 → 32 | 12 → 49 | – | İngilizce 1 → 1 | – | İngilizce %1 (1,00) | İngilizce 0 → 0 |
| SmolLM2-360M | Türkçe | 3 | 10 → 99 | 12 → 68 | 14 → 29 | Macarca 16 → 28 | İngilizce 1 → 1 | %3 (0,50) | İngilizce %0 (0,80) | İngilizce 0 → 0; Macarca 12 → 22 |
| gpt2-finnish | İngilizce | 3 | 2 → 100 | 9 → 92 | 2 → 67 | – | Fince 5 → 5 | %5 (1,00) | Fince %0 (0,75) | Fince 0 → 0 |
| gpt2-finnish | Fince | 3 | 1 → 100 | 7 → 98 | 0 → 27 | – | – | %3 (0,75) | – | – |
| gpt2-large | İngilizce | 3 | 0 → 100 | 1 → 100; havuz 5 → 98 | 0 → 54 | – | – | %3 (0,60) | – | – |
| gpt2-small-spanish | İspanyolca | 3 | 3 → 93 | 22 → 58 | 32 → 45 | – | – | %5 (0,50) | – | – |
| gpt2 | İngilizce | 3 | 0 → 100 | 1 → 100; havuz 6 → 98 | 0 → 69 | – | – | %4 (1,00) | – | – |
| mGPT | İngilizce | 3 | 1 → 100 | 4 → 92; havuz 8 → 83 | 0 → 70 | – | Türkçe 7 → 7; Macarca 0 → 3; Fince 6 → 8; İspanyolca 8 → 7 | %3 (0,60) | Türkçe %0 (0,50); Macarca %0 (0,50); Fince %0 (0,50); İspanyolca %0 (0,50) | Türkçe 1 → 1; Macarca 0 → 2; Fince 0 → 0; İspanyolca 5 → 5 |
| mGPT | İspanyolca | 3 | 1 → 100 | 10 → 97 | 5 → 38 | – | İngilizce 4 → 5; Türkçe 7 → 7; Macarca 0 → 1; Fince 6 → 8 | %3 (0,25) | İngilizce %1 (0,40); Türkçe %0 (0,50); Macarca %0 (0,50); Fince %1 (1,00) | İngilizce 0 → 0; Türkçe 1 → 1; Macarca 0 → 0; Fince 0 → 0 |
| mGPT | Fince | 3 | 1 → 100 | 8 → 94 | 0 → 26 | Türkçe 7 → 12; Macarca 0 → 15 | İngilizce 4 → 3; İspanyolca 8 → 9 | %1 (0,50) | Türkçe %0 (0,75); Macarca %0 (0,75); İngilizce %0 (0,80); İspanyolca %0 (0,75) | Türkçe 1 → 2; Macarca 0 → 2; İngilizce 0 → 0; İspanyolca 5 → 6 |
| mGPT | Macarca | 3 | 1 → 100 | 1 → 97 | 0 → 18 | Türkçe 7 → 22; Fince 6 → 21 | İngilizce 4 → 5; İspanyolca 8 → 8 | %2 (0,50) | Türkçe %0 (0,75); Fince %1 (0,75); İngilizce %0 (0,60); İspanyolca %0 (0,75) | Türkçe 1 → 4; Fince 0 → 4; İngilizce 0 → 0; İspanyolca 5 → 5 |
| mGPT | Macarca [elative] | 3 | 0 → 100 | 1 → 98 | 0 → 20 | Türkçe 7 → 22; Fince 6 → 16 | İngilizce 4 → 5; İspanyolca 8 → 7 | %2 (0,75) | Türkçe %0 (0,75); Fince %1 (0,50); İngilizce %0 (0,80); İspanyolca %0 (0,75) | Türkçe 1 → 4; Fince 0 → 2; İngilizce 0 → 0; İspanyolca 5 → 6 |
| mGPT | Türkçe | 3 | 6 → 99 | 9 → 98 | 1 → 9 | Macarca 0 → 26; Fince 6 → 20 | İngilizce 4 → 5; İspanyolca 8 → 11 | %2 (0,50) | Macarca %0 (0,50); Fince %0 (0,50); İngilizce %0 (0,80); İspanyolca %0 (0,50) | Macarca 0 → 1; Fince 0 → 3; İngilizce 0 → 0; İspanyolca 5 → 6 |
| text-generation-news-gpt2-small-hungarian | Macarca | 3 | 1 → 99 | 2 → 98 | 0 → 13 | – | – | %3 (1,00) | – | – |
| turkish-gpt2-large | İngilizce | 3 | 2 → 100 | 4 → 90; havuz 26 → 29 | 0 → 57 | – | Türkçe 16 → 17; Macarca 18 → 19 | %4 (1,00) | Türkçe %0 (0,75) | Türkçe 0 → 0; Macarca 22 → 21 |
| turkish-gpt2-large | Macarca | 3 | 12 → 99 | 20 → 34 | 22 → 48 | Türkçe 16 → 16 | İngilizce 5 → 5 | – | İngilizce %0 (0,25); Türkçe %0 (0,25) | İngilizce 0 → 0; Türkçe 0 → 0 |
| turkish-gpt2-large | Türkçe | 3 | 12 → 99 | 16 → 98 | 0 → 13 | Macarca 18 → 39 | İngilizce 5 → 5 | %4 (0,50) | İngilizce %1 (0,50) | İngilizce 0 → 0; Macarca 22 → 40 |
| turkish-gpt2-medium | İngilizce | 3 | 2 → 100 | 7 → 94; havuz 14 → 15 | 0 → 63 | – | Türkçe 20 → 20; Macarca 17 → 17 | %3 (1,00) | Türkçe %0 (1,00) | Türkçe 0 → 0; Macarca 20 → 19 |
| turkish-gpt2-medium | Macarca | 3 | 21 → 100 | 20 → 26 | 20 → 41 | Türkçe 20 → 21 | İngilizce 5 → 4 | – | İngilizce %0 (0,75); Türkçe %0 (0,50) | İngilizce 0 → 0; Türkçe 0 → 0 |
| turkish-gpt2-medium | Türkçe | 3 | 16 → 100 | 21 → 99 | 0 → 11 | Macarca 17 → 32 | İngilizce 5 → 8 | %6 (1,00) | İngilizce %0 (0,75) | İngilizce 0 → 1; Macarca 20 → 26 |
| turkish-gpt2 | İngilizce | 3 | 11 → 99 | 11 → 88; havuz 21 → 36 | 11 → 62 | – | Türkçe 18 → 18; Macarca 22 → 22 | %3 (1,00) | Türkçe %0 (0,50) | Türkçe 0 → 0; Macarca 30 → 29 |
| turkish-gpt2 | Macarca | 3 | 22 → 100 | 23 → 42 | 30 → 52 | Türkçe 18 → 20 | İngilizce 8 → 11 | – | İngilizce %1 (0,75); Türkçe %0 (0,50) | İngilizce 11 → 13; Türkçe 0 → 0 |
| turkish-gpt2 | Türkçe | 3 | 12 → 99 | 16 → 98 | 0 → 11 | Macarca 22 → 45 | İngilizce 8 → 11 | %4 (0,50) | İngilizce %1 (1,00) | İngilizce 11 → 11; Macarca 30 → 49 |

Üyelerde: yanlış oranı %, önce → sonra (çiftlerin ve tohumların ortalaması). İlgisiz çiftlerde: sınıf ayrımındaki kaymanın, dokunulan biçimin kaymasına oranı; ayraç içinde bütün tohumlarda aynı yöne oynayan çiftlerin oranı.
