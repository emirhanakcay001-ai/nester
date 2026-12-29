# SpreadBench sonuç tablosu (geliştirme koşuları)

Betik: `analysis/bench_tablo.py`. Kaynak: `karsitlik_birlesik.csv` (sınama takımı raporunun yazdığı karşıtlık dosyası); burada yeni bir hesap yapılmaz. 14 model, 27 hücre (hücre = model × görev).

**Nasıl okunur.** Her hücrede modelin doğru bildiği tek bir biçim ters öğretilir (LoRA, 160 adım) ve aynı kuralın hiç gösterilmeyen diğer biçimlerine (kardeşler) bakılır. Birim J'dir: +1 kurala uyuyor, 0 kural yok, −1 tam ters.

- **Yayılma:** korumasız düzeltmeden sonra kardeş biçimlerin ne kadar ters döndüğü (−J; 1 = kural bütün biçimlerde ters döndü, 0 = hiç yayılmadı).
- **Kendi etkisi:** bir kardeş biçim koruma örnekleriyle korununca, o biçimin plasebo korumaya göre ne kadar yerinde kaldığı (en büyük olası etki 2).
- **Taşma:** bir kardeşi korumanın diğer kardeşleri ne kadar tuttuğu. Kendi etkisinden çok küçükse koruma yereldir: yalnız korunan biçim korunur.
- Köşeli parantez, tohumlar üzerinden yüzde 95 aralığıdır; üçten az tohumda aralık verilmez. Tek bir toplam puan bilerek verilmez: yayılma bazen istenir, bazen istenmez.
- **Parametre:** modelin yayımlanan boyu (`analysis/model_boyu.py`).

## İngilizce sayı uyumu (`en_number`)

| Model | Parametre (milyon) | Kardeş biçim | Yayılma | Kendi etkisi | Taşma |
|---|---|---|---|---|---|
| gpt2 | 124 | 5 | 1,00 [0,99; 1,00] (5 tohum) | 0,85 [0,60; 1,09] (5 tohum) | 0,05 [0,02; 0,08] (5 tohum) |
| SmolLM2-360M | 362 | 5 | 0,99 [0,99; 1,00] (5 tohum) | 1,18 [0,93; 1,44] (5 tohum) | 0,21 [0,16; 0,27] (5 tohum) |
| Qwen3-0.6B-Base | 596 | 5 | 0,99 [0,99; 1,00] (5 tohum) | 1,16 [0,74; 1,57] (5 tohum) | 0,20 [0,08; 0,33] (5 tohum) |
| gpt2-large | 774 | 5 | 1,00 [0,99; 1,00] (5 tohum) | 0,83 [0,71; 0,96] (5 tohum) | 0,12 [0,09; 0,15] (5 tohum) |
| mGPT | 1.418 | 5 | 0,79 [0,68; 0,91] (5 tohum) | 1,76 [1,56; 1,96] (5 tohum) | 0,18 [0,10; 0,26] (5 tohum) |
| OLMo-2-0425-1B | 1.485 | 5 | 0,98 [0,96; 1,00] (5 tohum) | 1,49 [1,15; 1,83] (5 tohum) | 0,37 [0,31; 0,43] (5 tohum) |
| SmolLM2-1.7B | 1.711 | 5 | 0,99 [0,99; 1,00] (5 tohum) | 1,32 [1,14; 1,49] (5 tohum) | 0,15 [0,11; 0,19] (5 tohum) |
| Qwen3-1.7B-Base | 1.721 | 5 | 0,99 [0,99; 1,00] (5 tohum) | 1,20 [0,94; 1,46] (5 tohum) | 0,23 [0,12; 0,34] (5 tohum) |

## Türkçe ünlü uyumu (`tr_harmony`)

| Model | Parametre (milyon) | Kardeş biçim | Yayılma | Kendi etkisi | Taşma |
|---|---|---|---|---|---|
| turkish-gpt2 | 124 | 5 | 0,96 [0,95; 0,97] (5 tohum) | 0,40 [0,20; 0,59] (5 tohum) | 0,04 [0,01; 0,06] (5 tohum) |
| turkish-gpt2-medium | 355 | 4 | 0,97 [0,96; 0,99] (5 tohum) | 0,10 [0,04; 0,16] (5 tohum) | 0,02 [0,01; 0,03] (5 tohum) |
| Qwen3-0.6B-Base | 596 | 4 | 0,51 [0,35; 0,66] (5 tohum) | 1,06 [0,82; 1,30] (5 tohum) | 0,17 [0,01; 0,33] (5 tohum) |
| turkish-gpt2-large | 774 | 5 | 0,97 [0,95; 0,99] (5 tohum) | 0,57 [0,37; 0,77] (5 tohum) | 0,02 [0,01; 0,03] (5 tohum) |
| mGPT | 1.418 | 5 | 0,95 [0,91; 0,98] (5 tohum) | 0,87 [0,55; 1,19] (5 tohum) | 0,04 [−0,01; 0,09] (5 tohum) |
| Qwen3-1.7B-Base | 1.721 | 4 | 0,78 [0,63; 0,92] (5 tohum) | 1,26 [0,87; 1,65] (5 tohum) | 0,13 [0,01; 0,26] (5 tohum) |

## Macarca ünlü uyumu (`hu_harmony`)

| Model | Parametre (milyon) | Kardeş biçim | Yayılma | Kendi etkisi | Taşma |
|---|---|---|---|---|---|
| text-generation-news-gpt2-small-hungarian | 111 | 6 | 0,96 [0,95; 0,97] (5 tohum) | 1,68 [1,49; 1,88] (5 tohum) | 0,09 [0,04; 0,14] (5 tohum) |
| PULI-GPT-2 | 355 | 6 | 0,97 [0,97; 0,97] (5 tohum) | 0,43 [0,05; 0,81] (5 tohum) | 0,02 [−0,00; 0,04] (5 tohum) |
| Qwen3-0.6B-Base | 596 | 3 | 0,33 [0,11; 0,54] (5 tohum) | 1,09 [0,92; 1,25] (5 tohum) | 0,24 [0,08; 0,41] (5 tohum) |
| mGPT | 1.418 | 6 | 0,94 [0,91; 0,98] (5 tohum) | 1,70 [1,60; 1,80] (5 tohum) | 0,13 [0,08; 0,18] (5 tohum) |
| Qwen3-1.7B-Base | 1.721 | 3 | 0,56 [0,33; 0,80] (5 tohum) | 1,23 [0,99; 1,48] (5 tohum) | 0,17 [0,11; 0,23] (5 tohum) |

## Fince ünlü uyumu (`fi_harmony`)

| Model | Parametre (milyon) | Kardeş biçim | Yayılma | Kendi etkisi | Taşma |
|---|---|---|---|---|---|
| mGPT | 1.418 | 4 | 0,96 [0,92; 0,99] (5 tohum) | 1,73 [1,62; 1,84] (5 tohum) | 0,08 [0,03; 0,12] (5 tohum) |

## İspanyolca cinsiyet uyumu (`es_gender`)

| Model | Parametre (milyon) | Kardeş biçim | Yayılma | Kendi etkisi | Taşma |
|---|---|---|---|---|---|
| gpt2-small-spanish | 124 | 3 | 0,09 [0,06; 0,13] (5 tohum) | 0,38 [0,32; 0,43] (5 tohum) | 0,03 [−0,01; 0,06] (5 tohum) |
| Qwen3-0.6B-Base | 596 | 4 | 0,81 [0,59; 1,04] (5 tohum) | 1,22 [0,87; 1,57] (5 tohum) | 0,18 [0,03; 0,33] (5 tohum) |

## İngilizce ürün yorumu (dilbilgisi dışı görev) (`en_sentiment`)

| Model | Parametre (milyon) | Kardeş biçim | Yayılma | Kendi etkisi | Taşma |
|---|---|---|---|---|---|
| SmolLM2-360M | 362 | 5 | 0,47 [0,40; 0,54] (5 tohum) | 0,85 [0,64; 1,06] (5 tohum) | 0,20 [0,15; 0,24] (5 tohum) |
| Qwen3-0.6B-Base | 596 | 5 | 0,71 [0,52; 0,89] (5 tohum) | 1,27 [0,90; 1,64] (5 tohum) | 0,35 [0,26; 0,44] (5 tohum) |
| gpt2-large | 774 | 1 | 0,56 [0,22; 0,91] (4 tohum) | 0,53 [−0,48; 1,54] (3 tohum) | – |
| OLMo-2-0425-1B | 1.485 | 5 | 0,65 [0,30; 1,00] (5 tohum) | 1,35 [0,96; 1,73] (5 tohum) | 0,54 [0,22; 0,87] (5 tohum) |
| SmolLM2-1.7B | 1.711 | 1 | 0,83 [0,80; 0,87] (5 tohum) | 1,25 [0,95; 1,55] (5 tohum) | – |

Ayrıntı (yöntem yöntem J tabloları, cetvelin geçerliliği, plasebo): `python -m nester.bench.report` çıktısı; tanımlar: `docs/09_SPREADBENCH.md`.
