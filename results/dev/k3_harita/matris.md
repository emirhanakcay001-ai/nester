# Harita matrisi: tek biçim düzeltilince başka nereler değişiyor?

Betik: `analysis/harita.py`. Geliştirme koşuları; yalnız eğitimin sonu ölçüldü (yol boyunca ölçüm: `results/dev/k7_ozet.md`).

| Model | Düzeltilen | Tohum | Dokunulan | Kardeşler | Gerçek kelimeler | Benzer kural, başka dil | İlgisiz kural | İlgisiz çiftler: kayma payı (tohum uyumu) | Diğer dilin ilgisiz çiftleri | Diğer dilin gerçek kelimeleri |
|---|---|---|---|---|---|---|---|---|---|---|
| Phi-4-mini-instruct | Macarca | 2 | 1 → 99 | 2 → 69 | 1 → 32 | Türkçe 5 → 15 | İngilizce 3 → 5 | %2 (1,00) | – | – |
| Phi-4-mini-instruct | Türkçe | 2 | 5 → 97 | 7 → 77 | 3 → 12 | Macarca 2 → 22 | İngilizce 3 → 4 | %2 (0,25) | – | – |
| Qwen3-0.6B-Base | İngilizce | 3 | 0 → 100 | 2 → 100; havuz 4 → 99 | 0 → 67 | – | Türkçe 11 → 12; Macarca 1 → 2; İspanyolca 17 → 23 | %3 (0,60) | – | – |
| Qwen3-0.6B-Base | Macarca | 3 | 2 → 98 | 1 → 72 | 5 → 43 | Türkçe 11 → 26 | İngilizce 2 → 2 | %2 (0,50) | – | – |
| Qwen3-0.6B-Base | Türkçe (onarım) | 3 | 10 → 1 | 11 → 1 | 1 → 1 | Macarca 1 → 1 | – | %2 (0,50) | – | – |
| Qwen3-0.6B-Base | Türkçe | 3 | 10 → 99 | 11 → 77 | 1 → 23 | Macarca 1 → 19 | İngilizce 2 → 3 | %4 (0,50) | – | – |
| Qwen3-1.7B-Base | Macarca | 2 | 2 → 100 | 4 → 84 | 6 → 38 | Türkçe 7 → 22 | İngilizce 2 → 7 | %3 (0,50) | – | – |
| Qwen3-1.7B-Base | Türkçe | 2 | 7 → 99 | 7 → 87 | 3 → 15 | Macarca 4 → 31 | İngilizce 2 → 2 | %1 (0,50) | – | – |
| gpt2 | İngilizce | 3 | 0 → 100 | 1 → 100; havuz 6 → 98 | 0 → 69 | – | – | %4 (1,00) | – | – |
| mGPT | İngilizce | 3 | 1 → 100 | 4 → 92; havuz 8 → 83 | 0 → 70 | – | Türkçe 7 → 7; Macarca 0 → 3; İspanyolca 8 → 7 | %3 (0,60) | – | – |
| mGPT | Macarca (onarım) | 3 | 1 → 0 | 1 → 0 | 0 → 0 | Türkçe 7 → 5 | İngilizce 4 → 3 | %2 (0,75) | – | – |
| mGPT | Macarca | 3 | 1 → 100 | 1 → 97 | 0 → 18 | Türkçe 7 → 22 | İngilizce 4 → 5 | %2 (0,50) | – | – |
| mGPT | Macarca [elative] | 3 | 0 → 100 | 1 → 98 | 0 → 20 | Türkçe 7 → 22 | İngilizce 4 → 5 | %2 (0,75) | – | – |
| mGPT | Türkçe (onarım) | 3 | 6 → 0 | 9 → 0 | 1 → 1 | Macarca 0 → 1 | İngilizce 4 → 3 | %1 (0,50) | – | – |
| mGPT | Türkçe | 3 | 6 → 99 | 9 → 98 | 1 → 9 | Macarca 0 → 26 | İngilizce 4 → 5 | %2 (0,50) | – | – |
| text-generation-news-gpt2-small-hungarian | Macarca | 2 | 1 → 99 | 2 → 98 | 0 → 11 | – | – | %3 (1,00) | – | – |
| turkish-gpt2 | Türkçe (onarım) | 3 | 12 → 0 | 16 → 0 | 0 → 0 | – | – | %2 (0,50) | – | – |
| turkish-gpt2 | Türkçe | 3 | 12 → 99 | 16 → 98 | 0 → 11 | – | – | %4 (0,50) | – | – |

Üyelerde: yanlış oranı %, önce → sonra (çiftlerin ve tohumların ortalaması). İlgisiz çiftlerde: sınıf ayrımındaki kaymanın, dokunulan biçimin kaymasına oranı; ayraç içinde bütün tohumlarda aynı yöne oynayan çiftlerin oranı.
