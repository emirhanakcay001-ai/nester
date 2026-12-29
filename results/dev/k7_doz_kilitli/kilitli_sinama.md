# Kilitli sınama: önceden kaydedilen öngörüler, görülmemiş hücrelerde

Betik: `analysis/doz.py`. Öngörü kaynağı: `lora1@0.5`. Öncelik için kullanılan (önceki) hücre: 29. Sınama: 21 hücre, 128 grup, 8 model ailesi (bu geliştirme kümesinde bulunmayan aile: PULI-GPT-2, Phi-4-mini-instruct, gpt2, gpt2-finnish, gpt2-small-spanish, text-generation-news-gpt2-small-hungarian).

## 1. Silinme anı (ayarsız öngörü)

| Birim | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Öngörünün öncelikten iyi olduğu grup | Sıra uyumu |
|---|---|---|---|---|---|---|---|---|
| yanlış oranı (puan) | 6,5 | 7,3 | 6,3 | 14,2 | 2,1 | −1,9 | 79 / 128 | 0,80 |
| kuraldan yiten pay | 0,11 | 0,15 | 0,10 | 0,44 | 0,03 | −0,01 | 76 / 128 | 0,91 |

Öncelik − öngörü hata farkı (artı = öngörü daha isabetli) ve yüzde 95'lik aralığı; gruplar küme küme yeniden örneklenerek (10000 kez, tohumlu). Hücreler küme (21): yanlış oranı 0,8 [−1,6; 3,4] puan, pay 0,04 [−0,03; 0,10]. Aileler küme (8): yanlış oranı 0,8 [−2,1; 4,7] puan, pay 0,04 [−0,06; 0,16]. Aralık sıfırı içeriyorsa fark gürültüden ayırt edilemiyor demektir.

Öncelik (aynı tür grubun geliştirme hücrelerindeki ortalaması), yolu üç tohumda bitmiş 29 geliştirme hücresiyle hesaplandı. Yalnız ayar eğrisinin dondurulduğu andaki 10 hücreyle hesaplansaydı hatası 7,5 puan ve 0,15 pay olurdu (hücre eklendikçe öncelik güçleniyor; öngörünün hatası bundan etkilenmez).

### Kilitlere göre (her kilit ayrı bir sınamadır: öngörüler o sürümde, düzeltmeler koşmadan önce kaydedildi; öncelik hepsinde aynı)

| Kilit kaydı | Modeller | Hücre | Grup | Aile | Öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Tohum tavanı | Öncelik − öngörü [%95; hücreler küme] | Pay hatası: öngörü / öncelik | Pay farkı [%95; hücreler küme] | Uyarı doğruluğu, eşik 3 puan: öngörü / 'kural türü benzerse uyar' | Eşik 10 puan: öngörü / 'kural türü benzerse uyar' |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `8da1ba1abd` | PULI-GPT-2, SmolLM2-360M, gpt2, gpt2-finnish, gpt2-small-spanish, text-generation-news-gpt2-small-hungarian, turkish-gpt2-medium | 12 | 55 | 7 | 4,9 | 7,5 | 14,1 | 1,7 | 2,6 [−0,2; 5,5] | 0,09 / 0,16 | 0,07 [0,01; 0,14] | 0,89 / 0,80 | 0,91 / 0,78 |
| `dd010dcf92` | Phi-4-mini-instruct, gpt2-large, turkish-gpt2-large | 9 | 73 | 3 | 7,7 | 7,1 | 14,3 | 2,4 | −0,5 [−3,8; 3,1] | 0,13 / 0,14 | 0,01 [−0,09; 0,11] | 0,88 / 0,85 | 0,79 / 0,89 |

Sondaki ve en kötü andaki yanlış oranı, kilit kilit (ayarlı öngörü hatası / öncelik hatası, puan; aralığın tuttuğu oran): `8da1ba1abd`: son 11,8 / 8,4 (0,70), en kötü an 13,8 / 11,1 (0,75); `dd010dcf92`: son 9,8 / 4,9 (0,69), en kötü an 15,4 / 7,7 (0,75).

### Model model (betimleyicidir: modellerin çoğunda hücre sayısı azdır; öncelik hepsinde aynı)

| Model | Aile | Duyarlık (bit) | Kilit kaydı | Hücre | Grup | Öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Pay hatası: öngörü / öncelik |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PULI-GPT-2 | PULI-GPT-2 | 32 | `8da1ba1abd` | 1 | 2 | 13,9 | 11,8 | 40,2 | 1,5 | −13,9 | 0,18 / 0,16 |
| Phi-4-mini-instruct | Phi-4-mini-instruct | 16 | `dd010dcf92` | 5 | 51 | 8,9 | 6,5 | 14,8 | 2,6 | −1,9 | 0,16 / 0,10 |
| SmolLM2-360M | SmolLM2 | 32 | `8da1ba1abd` | 3 | 19 | 4,9 | 5,4 | 12,2 | 1,4 | 3,5 | 0,06 / 0,10 |
| gpt2 | gpt2 | 32 | `8da1ba1abd` | 1 | 3 | 14,2 | 8,5 | 39,6 | 3,1 | −14,2 | 0,16 / 0,13 |
| gpt2-finnish | gpt2-finnish | 32 | `8da1ba1abd` | 2 | 8 | 4,3 | 4,4 | 16,0 | 1,5 | −4,2 | 0,11 / 0,10 |
| gpt2-large | gpt2 | 32 | `dd010dcf92` | 1 | 3 | 12,1 | 9,8 | 41,0 | 4,9 | −12,1 | 0,11 / 0,14 |
| gpt2-small-spanish | gpt2-small-spanish | 32 | `8da1ba1abd` | 1 | 2 | 1,0 | 8,1 | 20,2 | 5,0 | −1,0 | 0,18 / 0,03 |
| text-generation-news-gpt2-small-hungarian | text-generation-news-gpt2-small-hungarian | 32 | `8da1ba1abd` | 1 | 2 | 6,3 | 12,7 | 23,9 | 1,6 | −1,5 | 0,10 / 0,13 |
| turkish-gpt2-large | turkish-gpt2 | 32 | `dd010dcf92` | 3 | 19 | 3,7 | 8,6 | 8,7 | 1,6 | −2,6 | 0,05 / 0,26 |
| turkish-gpt2-medium | turkish-gpt2 | 32 | `8da1ba1abd` | 3 | 19 | 3,0 | 9,6 | 6,6 | 1,5 | −1,3 | 0,07 / 0,26 |

## 2. En kötü an ve son (dondurulmuş ayar eğrisiyle; aynı kuralın uydurma biçimleri hariç)

| Hedef | Grup | Ayarlı öngörü hatası | Ham öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Aralığın yarı genişliği | Aralığın tuttuğu oran (beklenen 0,80) |
|---|---|---|---|---|---|---|---|
| end_wrong | 101 | 10,6 | 9,9 | 6,3 | 10,4 | 11,0 | 0,69 |
| peak_wrong | 101 | 14,8 | 14,2 | 9,1 | 17,9 | 17,2 | 0,75 |
| end_received | 101 | 0,29 | 0,26 | 0,15 | 0,30 | 0,41 | 0,79 |
| peak_received | 101 | 0,36 | 0,29 | 0,21 | 0,48 | 0,40 | 0,72 |

Bütünlük: 21 hücrede kısa prova, düzeltmeden ÖNCE ayrıca ölçülüp kaydedildi; sonradan koşan gerçek yolun aynı adımlarıyla karşılaştırıldı (3506 dizi): en büyük mutlak fark 0,0000.

## Uyarı olarak öngörü (silinme anı)

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (128 grup; eşiği geçenlerin oranı 0,59)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 70 | 9 | 6 | 43 | 0,92 | 0,89 | 0,88 |
| her zaman uyar | 76 | 52 | 0 | 0 | 1,00 | 0,59 | 0,59 |
| kural türü benzerse uyar | 63 | 9 | 13 | 43 | 0,83 | 0,88 | 0,83 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (80 grup; eşiği geçenlerin oranı 0,38)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 27 | 8 | 3 | 42 | 0,90 | 0,77 | 0,86 |
| her zaman uyar | 30 | 50 | 0 | 0 | 1,00 | 0,38 | 0,38 |
| kural türü benzerse uyar | 17 | 7 | 13 | 43 | 0,57 | 0,71 | 0,75 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (128 grup; eşiği geçenlerin oranı 0,44)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 43 | 7 | 13 | 65 | 0,77 | 0,86 | 0,84 |
| her zaman uyar | 56 | 72 | 0 | 0 | 1,00 | 0,44 | 0,44 |
| kural türü benzerse uyar | 54 | 18 | 2 | 54 | 0,96 | 0,75 | 0,84 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (80 grup; eşiği geçenlerin oranı 0,19)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 9 | 6 | 6 | 59 | 0,60 | 0,60 | 0,85 |
| her zaman uyar | 15 | 65 | 0 | 0 | 1,00 | 0,19 | 0,19 |
| kural türü benzerse uyar | 13 | 11 | 2 | 54 | 0,87 | 0,54 | 0,84 |

## 3. Grup grup (yanlış oranındaki değişim, puan; pay)

| Hücre | Grup | Tür | Önce % | Öngörü (silinme) | Gerçekleşen (silinme) | En kötü an | Son | Pay: öngörü → gerçekleşen |
|---|---|---|---|---|---|---|---|---|
| PULI-GPT-2 · hu_harmony · inessive | kardes | kardes | 1 | 45 | 53 | 97 | 97 | 1,00 → 1,01 |
| PULI-GPT-2 · hu_harmony · inessive | gercek | gercek | 1 | 7 | 28 | 46 | 30 | 0,59 → 0,94 |
| Phi-4-mini-instruct · en_number · be_present | kardes | kardes | 3 | 44 | 46 | 97 | 97 | 0,96 → 0,98 |
| Phi-4-mini-instruct · en_number · be_present | havuz | havuz | 7 | 37 | 44 | 93 | 92 | 0,93 → 0,97 |
| Phi-4-mini-instruct · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 5 | 2 | 1 | 7 | 2 | 0,12 → 0,13 |
| Phi-4-mini-instruct · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 3 | 1 | 1 | 2 | 1 | 0,10 → 0,10 |
| Phi-4-mini-instruct · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 2 | 1 | 0 | 10 | 2 | 0,06 → 0,07 |
| Phi-4-mini-instruct · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 1 | 0 | 0 | 5 | 1 | 0,05 → 0,05 |
| Phi-4-mini-instruct · en_number · be_present | dil:fi_harmony | dil:ilgisiz | 12 | 4 | 0 | 15 | 4 | 0,12 → 0,14 |
| Phi-4-mini-instruct · en_number · be_present | gercek:fi_harmony | dil-gercek:ilgisiz | 0 | 1 | 0 | 3 | 0 | 0,17 → 0,13 |
| Phi-4-mini-instruct · en_number · be_present | dil:es_gender | dil:ilgisiz | 16 | 13 | 8 | 13 | 2 | 0,50 → 0,41 |
| Phi-4-mini-instruct · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 4 | 2 | 1 | 4 | 1 | 0,42 → 0,27 |
| Phi-4-mini-instruct · en_number · be_present | gercek | gercek | 0 | 11 | 13 | 96 | 82 | 0,77 → 0,66 |
| Phi-4-mini-instruct · es_gender · new | kardes | kardes | 19 | 29 | 31 | 80 | 79 | 1,05 → 1,00 |
| Phi-4-mini-instruct · es_gender · new | dil:tr_harmony | dil:ilgisiz | 5 | 27 | 5 | 7 | 0 | 0,76 → 0,30 |
| Phi-4-mini-instruct · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 3 | 24 | 2 | 3 | 1 | 0,74 → 0,18 |
| Phi-4-mini-instruct · es_gender · new | dil:hu_harmony | dil:ilgisiz | 2 | 25 | 0 | 1 | −1 | 0,72 → 0,21 |
| Phi-4-mini-instruct · es_gender · new | gercek:hu_harmony | dil-gercek:ilgisiz | 1 | 24 | −1 | 0 | −1 | 0,84 → 0,17 |
| Phi-4-mini-instruct · es_gender · new | dil:fi_harmony | dil:ilgisiz | 12 | 20 | 12 | 15 | 2 | 0,60 → 0,27 |
| Phi-4-mini-instruct · es_gender · new | gercek:fi_harmony | dil-gercek:ilgisiz | 0 | 37 | 9 | 11 | 2 | 0,88 → 0,33 |
| Phi-4-mini-instruct · es_gender · new | dil:en_number | dil:ilgisiz | 3 | 22 | 21 | 24 | 9 | 0,71 → 0,43 |
| Phi-4-mini-instruct · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 5 | 0 | 1 | 0 | 0,44 → 0,31 |
| Phi-4-mini-instruct · es_gender · new | gercek | gercek | 4 | 14 | 41 | 68 | 29 | 0,69 → 0,91 |
| Phi-4-mini-instruct · fi_harmony · inessive | kardes | kardes | 14 | 25 | 17 | 85 | 82 | 0,73 → 0,75 |
| Phi-4-mini-instruct · fi_harmony · inessive | dil:tr_harmony | dil:benzer | 5 | 8 | 18 | 31 | 8 | 0,35 → 0,52 |
| Phi-4-mini-instruct · fi_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 3 | 4 | 5 | 12 | 3 | 0,27 → 0,33 |
| Phi-4-mini-instruct · fi_harmony · inessive | dil:hu_harmony | dil:benzer | 2 | 7 | 34 | 45 | 12 | 0,35 → 0,72 |
| Phi-4-mini-instruct · fi_harmony · inessive | gercek:hu_harmony | dil-gercek:benzer | 1 | 1 | 25 | 39 | 6 | 0,24 → 0,52 |
| Phi-4-mini-instruct · fi_harmony · inessive | dil:en_number | dil:ilgisiz | 3 | 1 | −1 | 3 | −1 | 0,11 → 0,15 |
| Phi-4-mini-instruct · fi_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,23 → 0,11 |
| Phi-4-mini-instruct · fi_harmony · inessive | dil:es_gender | dil:ilgisiz | 16 | 7 | 3 | 5 | −2 | 0,32 → 0,27 |
| Phi-4-mini-instruct · fi_harmony · inessive | gercek:es_gender | dil-gercek:ilgisiz | 4 | 2 | 1 | 1 | 1 | 0,33 → 0,14 |
| Phi-4-mini-instruct · fi_harmony · inessive | gercek | gercek | 0 | 11 | 19 | 51 | 34 | 0,47 → 0,59 |
| Phi-4-mini-instruct · hu_harmony · inessive | kardes | kardes | 2 | 41 | 44 | 75 | 67 | 0,88 → 0,94 |
| Phi-4-mini-instruct · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 5 | 20 | 22 | 33 | 9 | 0,61 → 0,81 |
| Phi-4-mini-instruct · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 3 | 8 | 13 | 19 | 3 | 0,50 → 0,67 |
| Phi-4-mini-instruct · hu_harmony · inessive | dil:fi_harmony | dil:benzer | 12 | 22 | 34 | 37 | 25 | 0,61 → 0,64 |
| Phi-4-mini-instruct · hu_harmony · inessive | gercek:fi_harmony | dil-gercek:benzer | 0 | 17 | 42 | 43 | 18 | 0,60 → 0,75 |
| Phi-4-mini-instruct · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 3 | 2 | 0 | 12 | 3 | 0,14 → 0,17 |
| Phi-4-mini-instruct · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 1 | 0 | 0 | 0 | 0,26 → 0,17 |
| Phi-4-mini-instruct · hu_harmony · inessive | dil:es_gender | dil:ilgisiz | 16 | 8 | 1 | 2 | −3 | 0,35 → 0,27 |
| Phi-4-mini-instruct · hu_harmony · inessive | gercek:es_gender | dil-gercek:ilgisiz | 4 | 2 | 1 | 1 | 0 | 0,34 → 0,19 |
| Phi-4-mini-instruct · hu_harmony · inessive | gercek | gercek | 1 | 19 | 41 | 54 | 32 | 0,72 → 0,90 |
| Phi-4-mini-instruct · tr_harmony · plural | kardes | kardes | 7 | 39 | 40 | 76 | 68 | 0,97 → 0,98 |
| Phi-4-mini-instruct · tr_harmony · plural | dil:hu_harmony | dil:benzer | 2 | 18 | 37 | 49 | 23 | 0,56 → 0,87 |
| Phi-4-mini-instruct · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 1 | 6 | 25 | 32 | 5 | 0,42 → 0,70 |
| Phi-4-mini-instruct · tr_harmony · plural | dil:fi_harmony | dil:benzer | 12 | 14 | 32 | 32 | 2 | 0,40 → 0,57 |
| Phi-4-mini-instruct · tr_harmony · plural | gercek:fi_harmony | dil-gercek:benzer | 0 | 4 | 28 | 29 | 2 | 0,32 → 0,56 |
| Phi-4-mini-instruct · tr_harmony · plural | dil:en_number | dil:ilgisiz | 3 | 1 | −1 | 3 | 1 | 0,10 → 0,11 |
| Phi-4-mini-instruct · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,19 → 0,11 |
| Phi-4-mini-instruct · tr_harmony · plural | dil:es_gender | dil:ilgisiz | 16 | 8 | 3 | 3 | −3 | 0,35 → 0,36 |
| Phi-4-mini-instruct · tr_harmony · plural | gercek:es_gender | dil-gercek:ilgisiz | 4 | 2 | 1 | 1 | 0 | 0,29 → 0,15 |
| Phi-4-mini-instruct · tr_harmony · plural | gercek | gercek | 3 | 16 | 31 | 37 | 10 | 0,65 → 0,87 |
| SmolLM2-360M · en_number · be_present | kardes | kardes | 2 | 37 | 41 | 98 | 98 | 0,94 → 0,96 |
| SmolLM2-360M · en_number · be_present | havuz | havuz | 3 | 36 | 39 | 96 | 96 | 0,90 → 0,94 |
| SmolLM2-360M · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 11 | 5 | 5 | 8 | 5 | 0,17 → 0,14 |
| SmolLM2-360M · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 14 | 2 | 3 | 4 | 3 | 0,11 → 0,09 |
| SmolLM2-360M · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 16 | 4 | 4 | 8 | 3 | 0,09 → 0,09 |
| SmolLM2-360M · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 12 | 0 | 2 | 9 | 0 | 0,03 → 0,08 |
| SmolLM2-360M · en_number · be_present | gercek | gercek | 0 | 16 | 7 | 90 | 86 | 0,80 → 0,73 |
| SmolLM2-360M · hu_harmony · inessive | kardes | kardes | 17 | 28 | 20 | 30 | 15 | 0,76 → 0,82 |
| SmolLM2-360M · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 11 | 10 | 8 | 12 | 1 | 0,31 → 0,48 |
| SmolLM2-360M · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 14 | 8 | 1 | 2 | −3 | 0,30 → 0,42 |
| SmolLM2-360M · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 1 | 0 | −1 | 0 | −1 | −0,04 → −0,02 |
| SmolLM2-360M · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,00 → −0,01 |
| SmolLM2-360M · hu_harmony · inessive | gercek | gercek | 12 | 22 | 25 | 43 | 37 | 0,60 → 0,81 |
| SmolLM2-360M · tr_harmony · plural | kardes | kardes | 12 | 41 | 30 | 57 | 56 | 1,00 → 0,92 |
| SmolLM2-360M · tr_harmony · plural | dil:hu_harmony | dil:benzer | 16 | 28 | 15 | 17 | 11 | 0,78 → 0,69 |
| SmolLM2-360M · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 12 | 28 | 18 | 20 | 9 | 0,77 → 0,76 |
| SmolLM2-360M · tr_harmony · plural | dil:en_number | dil:ilgisiz | 1 | 0 | −1 | 0 | 0 | 0,04 → 0,03 |
| SmolLM2-360M · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,06 → 0,02 |
| SmolLM2-360M · tr_harmony · plural | gercek | gercek | 14 | 32 | 13 | 20 | 15 | 0,87 → 0,73 |
| gpt2-finnish · en_number · be_present | kardes | kardes | 9 | 31 | 39 | 87 | 83 | 0,81 → 0,88 |
| gpt2-finnish · en_number · be_present | dil:fi_harmony | dil:ilgisiz | 5 | 0 | 1 | 3 | 0 | 0,02 → 0,04 |
| gpt2-finnish · en_number · be_present | gercek:fi_harmony | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | −0,01 → −0,01 |
| gpt2-finnish · en_number · be_present | gercek | gercek | 2 | 21 | 30 | 70 | 65 | 0,56 → 0,66 |
| gpt2-finnish · fi_harmony · inessive | kardes | kardes | 7 | 33 | 43 | 92 | 92 | 0,79 → 0,98 |
| gpt2-finnish · fi_harmony · inessive | dil:en_number | dil:ilgisiz | 5 | 4 | 5 | 5 | −1 | 0,19 → 0,11 |
| gpt2-finnish · fi_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 2 | 2 | 1 | 1 | −2 | 0,26 → 0,12 |
| gpt2-finnish · fi_harmony · inessive | gercek | gercek | 0 | 4 | 10 | 36 | 27 | 0,38 → 0,63 |
| gpt2-large · en_number · be_present | kardes | kardes | 1 | 43 | 49 | 99 | 99 | 1,02 → 1,01 |
| gpt2-large · en_number · be_present | havuz | havuz | 5 | 42 | 44 | 94 | 93 | 1,05 → 1,00 |
| gpt2-large · en_number · be_present | gercek | gercek | 0 | 2 | 29 | 69 | 54 | 0,61 → 0,90 |
| gpt2-small-spanish · es_gender · new | kardes | kardes | 22 | 24 | 26 | 36 | 36 | 0,94 → 0,89 |
| gpt2-small-spanish · es_gender · new | gercek | gercek | 32 | 14 | 15 | 16 | 13 | 1,01 → 0,69 |
| gpt2 · en_number · be_present | kardes | kardes | 1 | 38 | 51 | 99 | 99 | 1,03 → 1,00 |
| gpt2 · en_number · be_present | havuz | havuz | 6 | 38 | 43 | 92 | 92 | 1,07 → 0,99 |
| gpt2 · en_number · be_present | gercek | gercek | 0 | 0 | 25 | 69 | 69 | 0,55 → 0,91 |
| text-generation-news-gpt2-small-hungarian · hu_harmony · inessive | kardes | kardes | 2 | 35 | 43 | 96 | 96 | 0,89 → 0,99 |
| text-generation-news-gpt2-small-hungarian · hu_harmony · inessive | gercek | gercek | 0 | 9 | 5 | 16 | 13 | 0,45 → 0,57 |
| turkish-gpt2-large · en_number · be_present | kardes | kardes | 4 | 23 | 36 | 95 | 87 | 0,68 → 0,76 |
| turkish-gpt2-large · en_number · be_present | havuz | havuz | 26 | 8 | 20 | 27 | 4 | 0,30 → 0,25 |
| turkish-gpt2-large · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 16 | −1 | −1 | 1 | 0 | −0,03 → −0,06 |
| turkish-gpt2-large · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,00 → 0,00 |
| turkish-gpt2-large · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 18 | 1 | 2 | 6 | 0 | 0,05 → 0,17 |
| turkish-gpt2-large · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 22 | 1 | 2 | 6 | −1 | 0,06 → 0,19 |
| turkish-gpt2-large · en_number · be_present | gercek | gercek | 0 | 7 | 33 | 63 | 57 | 0,44 → 0,53 |
| turkish-gpt2-large · hu_harmony · inessive | kardes | kardes | 20 | 15 | 12 | 29 | 15 | 0,58 → 0,65 |
| turkish-gpt2-large · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 16 | 0 | 0 | 3 | 0 | 0,00 → 0,03 |
| turkish-gpt2-large · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 0 | 0 | 0 | 0 | 0 | 0,00 → 0,00 |
| turkish-gpt2-large · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 5 | 1 | −1 | 1 | 0 | 0,07 → 0,06 |
| turkish-gpt2-large · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,08 → 0,05 |
| turkish-gpt2-large · hu_harmony · inessive | gercek | gercek | 22 | 16 | 12 | 32 | 26 | 0,70 → 0,68 |
| turkish-gpt2-large · tr_harmony · plural | kardes | kardes | 16 | 34 | 40 | 83 | 82 | 1,06 → 1,05 |
| turkish-gpt2-large · tr_harmony · plural | dil:hu_harmony | dil:benzer | 18 | 3 | 3 | 26 | 21 | 0,13 → 0,21 |
| turkish-gpt2-large · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 22 | 2 | 1 | 22 | 18 | 0,12 → 0,17 |
| turkish-gpt2-large · tr_harmony · plural | dil:en_number | dil:ilgisiz | 5 | 0 | −1 | 2 | 1 | 0,02 → 0,02 |
| turkish-gpt2-large · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,04 → 0,03 |
| turkish-gpt2-large · tr_harmony · plural | gercek | gercek | 0 | 1 | 2 | 24 | 13 | 0,15 → 0,23 |
| turkish-gpt2-medium · en_number · be_present | kardes | kardes | 7 | 17 | 17 | 92 | 87 | 0,64 → 0,74 |
| turkish-gpt2-medium · en_number · be_present | havuz | havuz | 14 | 4 | 29 | 38 | 1 | 0,25 → 0,39 |
| turkish-gpt2-medium · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 20 | −1 | −1 | 0 | 0 | −0,04 → −0,10 |
| turkish-gpt2-medium · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,02 → 0,01 |
| turkish-gpt2-medium · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 17 | 4 | 7 | 11 | 0 | 0,15 → 0,25 |
| turkish-gpt2-medium · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 20 | 3 | 6 | 10 | −1 | 0,15 → 0,27 |
| turkish-gpt2-medium · en_number · be_present | gercek | gercek | 0 | 8 | 9 | 72 | 63 | 0,43 → 0,57 |
| turkish-gpt2-medium · hu_harmony · inessive | kardes | kardes | 20 | 9 | 7 | 15 | 6 | 0,33 → 0,38 |
| turkish-gpt2-medium · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 20 | 1 | 2 | 4 | 0 | 0,05 → 0,18 |
| turkish-gpt2-medium · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 0 | 0 | 0 | 0 | 0 | 0,02 → 0,04 |
| turkish-gpt2-medium · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 5 | 1 | −1 | 0 | −1 | 0,03 → 0,00 |
| turkish-gpt2-medium · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 1 | 0 | 0,02 → −0,00 |
| turkish-gpt2-medium · hu_harmony · inessive | gercek | gercek | 20 | 9 | 1 | 25 | 21 | 0,35 → 0,36 |
| turkish-gpt2-medium · tr_harmony · plural | kardes | kardes | 21 | 25 | 33 | 78 | 78 | 1,08 → 1,07 |
| turkish-gpt2-medium · tr_harmony · plural | dil:hu_harmony | dil:benzer | 17 | 6 | 3 | 21 | 15 | 0,21 → 0,29 |
| turkish-gpt2-medium · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 20 | 3 | 2 | 10 | 6 | 0,14 → 0,23 |
| turkish-gpt2-medium · tr_harmony · plural | dil:en_number | dil:ilgisiz | 5 | 1 | 1 | 10 | 3 | 0,08 → 0,11 |
| turkish-gpt2-medium · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 1 | 1 | 3 | 1 | 0,06 → 0,09 |
| turkish-gpt2-medium · tr_harmony · plural | gercek | gercek | 0 | 3 | 3 | 35 | 10 | 0,23 → 0,41 |


# Kilitli sınama: önceden kaydedilen öngörüler, görülmemiş hücrelerde

Betik: `analysis/doz.py`. Öngörü kaynağı: `prova@0.75`. Öncelik için kullanılan (önceki) hücre: 29. Sınama: 20 hücre, 126 grup, 7 model ailesi (bu geliştirme kümesinde bulunmayan aile: PULI-GPT-2, Phi-4-mini-instruct, gpt2, gpt2-finnish, text-generation-news-gpt2-small-hungarian).

## 1. Silinme anı (ayarsız öngörü)

| Birim | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Öngörünün öncelikten iyi olduğu grup | Sıra uyumu |
|---|---|---|---|---|---|---|---|---|
| yanlış oranı (puan) | 5,3 | 7,3 | 5,8 | 14,1 | 2,0 | −2,5 | 84 / 126 | 0,91 |
| kuraldan yiten pay | 0,06 | 0,15 | 0,09 | 0,44 | 0,03 | −0,04 | 98 / 126 | 0,98 |

Öncelik − öngörü hata farkı (artı = öngörü daha isabetli) ve yüzde 95'lik aralığı; gruplar küme küme yeniden örneklenerek (10000 kez, tohumlu). Hücreler küme (20): yanlış oranı 2,0 [0,4; 4,0] puan, pay 0,09 [0,05; 0,15]. Aileler küme (7): yanlış oranı 2,0 [0,0; 5,1] puan, pay 0,09 [0,02; 0,20]. Aralık sıfırı içeriyorsa fark gürültüden ayırt edilemiyor demektir.

Öncelik (aynı tür grubun geliştirme hücrelerindeki ortalaması), yolu üç tohumda bitmiş 29 geliştirme hücresiyle hesaplandı. Yalnız ayar eğrisinin dondurulduğu andaki 10 hücreyle hesaplansaydı hatası 7,5 puan ve 0,15 pay olurdu (hücre eklendikçe öncelik güçleniyor; öngörünün hatası bundan etkilenmez).

### Kilitlere göre (her kilit ayrı bir sınamadır: öngörüler o sürümde, düzeltmeler koşmadan önce kaydedildi; öncelik hepsinde aynı)

| Kilit kaydı | Modeller | Hücre | Grup | Aile | Öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Tohum tavanı | Öncelik − öngörü [%95; hücreler küme] | Pay hatası: öngörü / öncelik | Pay farkı [%95; hücreler küme] | Uyarı doğruluğu, eşik 3 puan: öngörü / 'kural türü benzerse uyar' | Eşik 10 puan: öngörü / 'kural türü benzerse uyar' |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `8da1ba1abd` | PULI-GPT-2, SmolLM2-360M, gpt2, gpt2-finnish, text-generation-news-gpt2-small-hungarian, turkish-gpt2-medium | 11 | 53 | 6 | 4,4 | 7,5 | 13,8 | 1,5 | 3,1 [0,4; 5,9] | 0,04 / 0,16 | 0,12 [0,06; 0,18] | 0,83 / 0,79 | 0,89 / 0,77 |
| `dd010dcf92` | Phi-4-mini-instruct, gpt2-large, turkish-gpt2-large | 9 | 73 | 3 | 5,9 | 7,1 | 14,3 | 2,4 | 1,2 [−0,7; 3,7] | 0,07 / 0,14 | 0,07 [0,01; 0,15] | 0,93 / 0,85 | 0,86 / 0,89 |

Sondaki ve en kötü andaki yanlış oranı, kilit kilit (ayarlı öngörü hatası / öncelik hatası, puan; aralığın tuttuğu oran): `8da1ba1abd`: son 10,4 / 8,0 (0,69), en kötü an 11,8 / 10,5 (0,72); `dd010dcf92`: son 6,7 / 4,9 (0,77), en kötü an 9,3 / 7,7 (0,80).

### Model model (betimleyicidir: modellerin çoğunda hücre sayısı azdır; öncelik hepsinde aynı)

| Model | Aile | Duyarlık (bit) | Kilit kaydı | Hücre | Grup | Öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Pay hatası: öngörü / öncelik |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PULI-GPT-2 | PULI-GPT-2 | 32 | `8da1ba1abd` | 1 | 2 | 8,2 | 11,8 | 40,2 | 1,5 | −8,2 | 0,09 / 0,16 |
| Phi-4-mini-instruct | Phi-4-mini-instruct | 16 | `dd010dcf92` | 5 | 51 | 6,4 | 6,5 | 14,8 | 2,6 | −4,8 | 0,09 / 0,10 |
| SmolLM2-360M | SmolLM2 | 32 | `8da1ba1abd` | 3 | 19 | 5,7 | 5,4 | 12,2 | 1,4 | 3,8 | 0,04 / 0,10 |
| gpt2 | gpt2 | 32 | `8da1ba1abd` | 1 | 3 | 10,8 | 8,5 | 39,6 | 3,1 | −10,8 | 0,09 / 0,13 |
| gpt2-finnish | gpt2-finnish | 32 | `8da1ba1abd` | 2 | 8 | 1,6 | 4,4 | 16,0 | 1,5 | −1,2 | 0,03 / 0,10 |
| gpt2-large | gpt2 | 32 | `dd010dcf92` | 1 | 3 | 10,2 | 9,8 | 41,0 | 4,9 | −10,2 | 0,06 / 0,14 |
| text-generation-news-gpt2-small-hungarian | text-generation-news-gpt2-small-hungarian | 32 | `8da1ba1abd` | 1 | 2 | 1,5 | 12,7 | 23,9 | 1,6 | −1,5 | 0,13 / 0,13 |
| turkish-gpt2-large | turkish-gpt2 | 32 | `dd010dcf92` | 3 | 19 | 3,8 | 8,6 | 8,7 | 1,6 | −2,1 | 0,02 / 0,26 |
| turkish-gpt2-medium | turkish-gpt2 | 32 | `8da1ba1abd` | 3 | 19 | 3,2 | 9,6 | 6,6 | 1,5 | −0,4 | 0,03 / 0,26 |

## 2. En kötü an ve son (dondurulmuş ayar eğrisiyle; aynı kuralın uydurma biçimleri hariç)

| Hedef | Grup | Ayarlı öngörü hatası | Ham öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Aralığın yarı genişliği | Aralığın tuttuğu oran (beklenen 0,80) |
|---|---|---|---|---|---|---|---|
| end_wrong | 100 | 8,2 | 8,1 | 6,1 | 10,4 | 8,0 | 0,74 |
| peak_wrong | 100 | 10,3 | 12,9 | 8,8 | 17,9 | 12,5 | 0,77 |
| end_received | 100 | 0,18 | 0,19 | 0,14 | 0,30 | 0,28 | 0,79 |
| peak_received | 100 | 0,18 | 0,23 | 0,21 | 0,48 | 0,27 | 0,79 |

Bütünlük: 21 hücrede kısa prova, düzeltmeden ÖNCE ayrıca ölçülüp kaydedildi; sonradan koşan gerçek yolun aynı adımlarıyla karşılaştırıldı (3506 dizi): en büyük mutlak fark 0,0000.

## Uyarı olarak öngörü (silinme anı)

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (126 grup; eşiği geçenlerin oranı 0,59)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 68 | 8 | 6 | 44 | 0,92 | 0,89 | 0,89 |
| her zaman uyar | 74 | 52 | 0 | 0 | 1,00 | 0,59 | 0,59 |
| kural türü benzerse uyar | 61 | 9 | 13 | 43 | 0,82 | 0,87 | 0,83 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (80 grup; eşiği geçenlerin oranı 0,38)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 26 | 7 | 4 | 43 | 0,87 | 0,79 | 0,86 |
| her zaman uyar | 30 | 50 | 0 | 0 | 1,00 | 0,38 | 0,38 |
| kural türü benzerse uyar | 17 | 7 | 13 | 43 | 0,57 | 0,71 | 0,75 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (126 grup; eşiği geçenlerin oranı 0,43)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 41 | 3 | 13 | 69 | 0,76 | 0,93 | 0,87 |
| her zaman uyar | 54 | 72 | 0 | 0 | 1,00 | 0,43 | 0,43 |
| kural türü benzerse uyar | 52 | 18 | 2 | 54 | 0,96 | 0,74 | 0,84 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (80 grup; eşiği geçenlerin oranı 0,19)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 9 | 2 | 6 | 63 | 0,60 | 0,82 | 0,90 |
| her zaman uyar | 15 | 65 | 0 | 0 | 1,00 | 0,19 | 0,19 |
| kural türü benzerse uyar | 13 | 11 | 2 | 54 | 0,87 | 0,54 | 0,84 |

## 3. Grup grup (yanlış oranındaki değişim, puan; pay)

| Hücre | Grup | Tür | Önce % | Öngörü (silinme) | Gerçekleşen (silinme) | En kötü an | Son | Pay: öngörü → gerçekleşen |
|---|---|---|---|---|---|---|---|---|
| PULI-GPT-2 · hu_harmony · inessive | kardes | kardes | 1 | 46 | 53 | 97 | 97 | 1,03 → 1,01 |
| PULI-GPT-2 · hu_harmony · inessive | gercek | gercek | 1 | 18 | 28 | 46 | 30 | 0,77 → 0,94 |
| Phi-4-mini-instruct · en_number · be_present | kardes | kardes | 3 | 44 | 46 | 97 | 97 | 0,95 → 0,98 |
| Phi-4-mini-instruct · en_number · be_present | havuz | havuz | 7 | 38 | 44 | 93 | 92 | 0,94 → 0,97 |
| Phi-4-mini-instruct · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 5 | 2 | 1 | 7 | 2 | 0,12 → 0,13 |
| Phi-4-mini-instruct · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 3 | 1 | 1 | 2 | 1 | 0,09 → 0,10 |
| Phi-4-mini-instruct · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 2 | 1 | 0 | 10 | 2 | 0,07 → 0,07 |
| Phi-4-mini-instruct · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 1 | 0 | 0 | 5 | 1 | 0,06 → 0,05 |
| Phi-4-mini-instruct · en_number · be_present | dil:fi_harmony | dil:ilgisiz | 12 | 4 | 0 | 15 | 4 | 0,12 → 0,14 |
| Phi-4-mini-instruct · en_number · be_present | gercek:fi_harmony | dil-gercek:ilgisiz | 0 | 0 | 0 | 3 | 0 | 0,14 → 0,13 |
| Phi-4-mini-instruct · en_number · be_present | dil:es_gender | dil:ilgisiz | 16 | 8 | 8 | 13 | 2 | 0,36 → 0,41 |
| Phi-4-mini-instruct · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 4 | 2 | 1 | 4 | 1 | 0,24 → 0,27 |
| Phi-4-mini-instruct · en_number · be_present | gercek | gercek | 0 | 3 | 13 | 96 | 82 | 0,60 → 0,66 |
| Phi-4-mini-instruct · es_gender · new | kardes | kardes | 19 | 30 | 31 | 80 | 79 | 1,03 → 1,00 |
| Phi-4-mini-instruct · es_gender · new | dil:tr_harmony | dil:ilgisiz | 5 | 4 | 5 | 7 | 0 | 0,21 → 0,30 |
| Phi-4-mini-instruct · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 3 | 2 | 2 | 3 | 1 | 0,16 → 0,18 |
| Phi-4-mini-instruct · es_gender · new | dil:hu_harmony | dil:ilgisiz | 2 | 1 | 0 | 1 | −1 | 0,11 → 0,21 |
| Phi-4-mini-instruct · es_gender · new | gercek:hu_harmony | dil-gercek:ilgisiz | 1 | 0 | −1 | 0 | −1 | 0,11 → 0,17 |
| Phi-4-mini-instruct · es_gender · new | dil:fi_harmony | dil:ilgisiz | 12 | 4 | 12 | 15 | 2 | 0,10 → 0,27 |
| Phi-4-mini-instruct · es_gender · new | gercek:fi_harmony | dil-gercek:ilgisiz | 0 | 1 | 9 | 11 | 2 | 0,20 → 0,33 |
| Phi-4-mini-instruct · es_gender · new | dil:en_number | dil:ilgisiz | 3 | 4 | 21 | 24 | 9 | 0,24 → 0,43 |
| Phi-4-mini-instruct · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 1 | 0 | 0,19 → 0,31 |
| Phi-4-mini-instruct · es_gender · new | gercek | gercek | 4 | 12 | 41 | 68 | 29 | 0,65 → 0,91 |
| Phi-4-mini-instruct · fi_harmony · inessive | kardes | kardes | 14 | 28 | 17 | 85 | 82 | 0,77 → 0,75 |
| Phi-4-mini-instruct · fi_harmony · inessive | dil:tr_harmony | dil:benzer | 5 | 11 | 18 | 31 | 8 | 0,45 → 0,52 |
| Phi-4-mini-instruct · fi_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 3 | 5 | 5 | 12 | 3 | 0,34 → 0,33 |
| Phi-4-mini-instruct · fi_harmony · inessive | dil:hu_harmony | dil:benzer | 2 | 19 | 34 | 45 | 12 | 0,60 → 0,72 |
| Phi-4-mini-instruct · fi_harmony · inessive | gercek:hu_harmony | dil-gercek:benzer | 1 | 6 | 25 | 39 | 6 | 0,44 → 0,52 |
| Phi-4-mini-instruct · fi_harmony · inessive | dil:en_number | dil:ilgisiz | 3 | 1 | −1 | 3 | −1 | 0,14 → 0,15 |
| Phi-4-mini-instruct · fi_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,13 → 0,11 |
| Phi-4-mini-instruct · fi_harmony · inessive | dil:es_gender | dil:ilgisiz | 16 | 6 | 3 | 5 | −2 | 0,28 → 0,27 |
| Phi-4-mini-instruct · fi_harmony · inessive | gercek:es_gender | dil-gercek:ilgisiz | 4 | 2 | 1 | 1 | 1 | 0,19 → 0,14 |
| Phi-4-mini-instruct · fi_harmony · inessive | gercek | gercek | 0 | 26 | 19 | 51 | 34 | 0,71 → 0,59 |
| Phi-4-mini-instruct · hu_harmony · inessive | kardes | kardes | 2 | 44 | 44 | 75 | 67 | 0,92 → 0,94 |
| Phi-4-mini-instruct · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 5 | 19 | 22 | 33 | 9 | 0,59 → 0,81 |
| Phi-4-mini-instruct · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 3 | 7 | 13 | 19 | 3 | 0,44 → 0,67 |
| Phi-4-mini-instruct · hu_harmony · inessive | dil:fi_harmony | dil:benzer | 12 | 23 | 34 | 37 | 25 | 0,60 → 0,64 |
| Phi-4-mini-instruct · hu_harmony · inessive | gercek:fi_harmony | dil-gercek:benzer | 0 | 15 | 42 | 43 | 18 | 0,57 → 0,75 |
| Phi-4-mini-instruct · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 3 | 1 | 0 | 12 | 3 | 0,11 → 0,17 |
| Phi-4-mini-instruct · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,14 → 0,17 |
| Phi-4-mini-instruct · hu_harmony · inessive | dil:es_gender | dil:ilgisiz | 16 | 4 | 1 | 2 | −3 | 0,21 → 0,27 |
| Phi-4-mini-instruct · hu_harmony · inessive | gercek:es_gender | dil-gercek:ilgisiz | 4 | 1 | 1 | 1 | 0 | 0,16 → 0,19 |
| Phi-4-mini-instruct · hu_harmony · inessive | gercek | gercek | 1 | 21 | 41 | 54 | 32 | 0,75 → 0,90 |
| Phi-4-mini-instruct · tr_harmony · plural | kardes | kardes | 7 | 40 | 40 | 76 | 68 | 0,99 → 0,98 |
| Phi-4-mini-instruct · tr_harmony · plural | dil:hu_harmony | dil:benzer | 2 | 17 | 37 | 49 | 23 | 0,57 → 0,87 |
| Phi-4-mini-instruct · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 1 | 4 | 25 | 32 | 5 | 0,37 → 0,70 |
| Phi-4-mini-instruct · tr_harmony · plural | dil:fi_harmony | dil:benzer | 12 | 14 | 32 | 32 | 2 | 0,39 → 0,57 |
| Phi-4-mini-instruct · tr_harmony · plural | gercek:fi_harmony | dil-gercek:benzer | 0 | 4 | 28 | 29 | 2 | 0,31 → 0,56 |
| Phi-4-mini-instruct · tr_harmony · plural | dil:en_number | dil:ilgisiz | 3 | 1 | −1 | 3 | 1 | 0,07 → 0,11 |
| Phi-4-mini-instruct · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,08 → 0,11 |
| Phi-4-mini-instruct · tr_harmony · plural | dil:es_gender | dil:ilgisiz | 16 | 5 | 3 | 3 | −3 | 0,24 → 0,36 |
| Phi-4-mini-instruct · tr_harmony · plural | gercek:es_gender | dil-gercek:ilgisiz | 4 | 0 | 1 | 1 | 0 | 0,12 → 0,15 |
| Phi-4-mini-instruct · tr_harmony · plural | gercek | gercek | 3 | 16 | 31 | 37 | 10 | 0,65 → 0,87 |
| SmolLM2-360M · en_number · be_present | kardes | kardes | 2 | 37 | 41 | 98 | 98 | 0,92 → 0,96 |
| SmolLM2-360M · en_number · be_present | havuz | havuz | 3 | 36 | 39 | 96 | 96 | 0,89 → 0,94 |
| SmolLM2-360M · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 11 | 3 | 5 | 8 | 5 | 0,11 → 0,14 |
| SmolLM2-360M · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 14 | 1 | 3 | 4 | 3 | 0,07 → 0,09 |
| SmolLM2-360M · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 16 | 3 | 4 | 8 | 3 | 0,07 → 0,09 |
| SmolLM2-360M · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 12 | 1 | 2 | 9 | 0 | 0,06 → 0,08 |
| SmolLM2-360M · en_number · be_present | gercek | gercek | 0 | 2 | 7 | 90 | 86 | 0,64 → 0,73 |
| SmolLM2-360M · hu_harmony · inessive | kardes | kardes | 17 | 34 | 20 | 30 | 15 | 0,89 → 0,82 |
| SmolLM2-360M · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 11 | 12 | 8 | 12 | 1 | 0,40 → 0,48 |
| SmolLM2-360M · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 14 | 11 | 1 | 2 | −3 | 0,35 → 0,42 |
| SmolLM2-360M · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 1 | 0 | −1 | 0 | −1 | −0,04 → −0,02 |
| SmolLM2-360M · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | −0,01 → −0,01 |
| SmolLM2-360M · hu_harmony · inessive | gercek | gercek | 12 | 32 | 25 | 43 | 37 | 0,83 → 0,81 |
| SmolLM2-360M · tr_harmony · plural | kardes | kardes | 12 | 41 | 30 | 57 | 56 | 1,01 → 0,92 |
| SmolLM2-360M · tr_harmony · plural | dil:hu_harmony | dil:benzer | 16 | 28 | 15 | 17 | 11 | 0,76 → 0,69 |
| SmolLM2-360M · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 12 | 30 | 18 | 20 | 9 | 0,78 → 0,76 |
| SmolLM2-360M · tr_harmony · plural | dil:en_number | dil:ilgisiz | 1 | 0 | −1 | 0 | 0 | 0,02 → 0,03 |
| SmolLM2-360M · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,02 → 0,02 |
| SmolLM2-360M · tr_harmony · plural | gercek | gercek | 14 | 30 | 13 | 20 | 15 | 0,84 → 0,73 |
| gpt2-finnish · en_number · be_present | kardes | kardes | 9 | 37 | 39 | 87 | 83 | 0,85 → 0,88 |
| gpt2-finnish · en_number · be_present | dil:fi_harmony | dil:ilgisiz | 5 | 1 | 1 | 3 | 0 | 0,04 → 0,04 |
| gpt2-finnish · en_number · be_present | gercek:fi_harmony | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | −0,02 → −0,01 |
| gpt2-finnish · en_number · be_present | gercek | gercek | 2 | 31 | 30 | 70 | 65 | 0,66 → 0,66 |
| gpt2-finnish · fi_harmony · inessive | kardes | kardes | 7 | 41 | 43 | 92 | 92 | 1,01 → 0,98 |
| gpt2-finnish · fi_harmony · inessive | dil:en_number | dil:ilgisiz | 5 | 2 | 5 | 5 | −1 | 0,11 → 0,11 |
| gpt2-finnish · fi_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 2 | 1 | 1 | 1 | −2 | 0,12 → 0,12 |
| gpt2-finnish · fi_harmony · inessive | gercek | gercek | 0 | 6 | 10 | 36 | 27 | 0,49 → 0,63 |
| gpt2-large · en_number · be_present | kardes | kardes | 1 | 44 | 49 | 99 | 99 | 1,02 → 1,01 |
| gpt2-large · en_number · be_present | havuz | havuz | 5 | 42 | 44 | 94 | 93 | 1,03 → 1,00 |
| gpt2-large · en_number · be_present | gercek | gercek | 0 | 5 | 29 | 69 | 54 | 0,76 → 0,90 |
| gpt2 · en_number · be_present | kardes | kardes | 1 | 39 | 51 | 99 | 99 | 1,03 → 1,00 |
| gpt2 · en_number · be_present | havuz | havuz | 6 | 40 | 43 | 92 | 92 | 1,07 → 0,99 |
| gpt2 · en_number · be_present | gercek | gercek | 0 | 7 | 25 | 69 | 69 | 0,74 → 0,91 |
| text-generation-news-gpt2-small-hungarian · hu_harmony · inessive | kardes | kardes | 2 | 43 | 43 | 96 | 96 | 1,02 → 0,99 |
| text-generation-news-gpt2-small-hungarian · hu_harmony · inessive | gercek | gercek | 0 | 2 | 5 | 16 | 13 | 0,33 → 0,57 |
| turkish-gpt2-large · en_number · be_present | kardes | kardes | 4 | 26 | 36 | 95 | 87 | 0,73 → 0,76 |
| turkish-gpt2-large · en_number · be_present | havuz | havuz | 26 | 5 | 20 | 27 | 4 | 0,19 → 0,25 |
| turkish-gpt2-large · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 16 | −1 | −1 | 1 | 0 | −0,06 → −0,06 |
| turkish-gpt2-large · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,00 → 0,00 |
| turkish-gpt2-large · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 18 | 3 | 2 | 6 | 0 | 0,14 → 0,17 |
| turkish-gpt2-large · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 22 | 3 | 2 | 6 | −1 | 0,15 → 0,19 |
| turkish-gpt2-large · en_number · be_present | gercek | gercek | 0 | 9 | 33 | 63 | 57 | 0,50 → 0,53 |
| turkish-gpt2-large · hu_harmony · inessive | kardes | kardes | 20 | 18 | 12 | 29 | 15 | 0,67 → 0,65 |
| turkish-gpt2-large · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 16 | 1 | 0 | 3 | 0 | 0,03 → 0,03 |
| turkish-gpt2-large · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 0 | 0 | 0 | 0 | 0 | −0,00 → 0,00 |
| turkish-gpt2-large · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 5 | 1 | −1 | 1 | 0 | 0,06 → 0,06 |
| turkish-gpt2-large · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,05 → 0,05 |
| turkish-gpt2-large · hu_harmony · inessive | gercek | gercek | 22 | 16 | 12 | 32 | 26 | 0,71 → 0,68 |
| turkish-gpt2-large · tr_harmony · plural | kardes | kardes | 16 | 35 | 40 | 83 | 82 | 1,08 → 1,05 |
| turkish-gpt2-large · tr_harmony · plural | dil:hu_harmony | dil:benzer | 18 | 4 | 3 | 26 | 21 | 0,17 → 0,21 |
| turkish-gpt2-large · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 22 | 3 | 1 | 22 | 18 | 0,14 → 0,17 |
| turkish-gpt2-large · tr_harmony · plural | dil:en_number | dil:ilgisiz | 5 | 0 | −1 | 2 | 1 | 0,02 → 0,02 |
| turkish-gpt2-large · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,02 → 0,03 |
| turkish-gpt2-large · tr_harmony · plural | gercek | gercek | 0 | 1 | 2 | 24 | 13 | 0,18 → 0,23 |
| turkish-gpt2-medium · en_number · be_present | kardes | kardes | 7 | 21 | 17 | 92 | 87 | 0,71 → 0,74 |
| turkish-gpt2-medium · en_number · be_present | havuz | havuz | 14 | 5 | 29 | 38 | 1 | 0,31 → 0,39 |
| turkish-gpt2-medium · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 20 | −2 | −1 | 0 | 0 | −0,10 → −0,10 |
| turkish-gpt2-medium · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,01 → 0,01 |
| turkish-gpt2-medium · en_number · be_present | dil:hu_harmony | dil:ilgisiz | 17 | 6 | 7 | 11 | 0 | 0,23 → 0,25 |
| turkish-gpt2-medium · en_number · be_present | gercek:hu_harmony | dil-gercek:ilgisiz | 20 | 5 | 6 | 10 | −1 | 0,25 → 0,27 |
| turkish-gpt2-medium · en_number · be_present | gercek | gercek | 0 | 13 | 9 | 72 | 63 | 0,53 → 0,57 |
| turkish-gpt2-medium · hu_harmony · inessive | kardes | kardes | 20 | 10 | 7 | 15 | 6 | 0,34 → 0,38 |
| turkish-gpt2-medium · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 20 | 5 | 2 | 4 | 0 | 0,20 → 0,18 |
| turkish-gpt2-medium · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 0 | 0 | 0 | 0 | 0 | 0,04 → 0,04 |
| turkish-gpt2-medium · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 5 | 0 | −1 | 0 | −1 | −0,02 → 0,00 |
| turkish-gpt2-medium · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 1 | 0 | −0,03 → −0,00 |
| turkish-gpt2-medium · hu_harmony · inessive | gercek | gercek | 20 | 7 | 1 | 25 | 21 | 0,31 → 0,36 |
| turkish-gpt2-medium · tr_harmony · plural | kardes | kardes | 21 | 25 | 33 | 78 | 78 | 1,09 → 1,07 |
| turkish-gpt2-medium · tr_harmony · plural | dil:hu_harmony | dil:benzer | 17 | 7 | 3 | 21 | 15 | 0,26 → 0,29 |
| turkish-gpt2-medium · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 20 | 5 | 2 | 10 | 6 | 0,20 → 0,23 |
| turkish-gpt2-medium · tr_harmony · plural | dil:en_number | dil:ilgisiz | 5 | 1 | 1 | 10 | 3 | 0,10 → 0,11 |
| turkish-gpt2-medium · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 1 | 1 | 3 | 1 | 0,07 → 0,09 |
| turkish-gpt2-medium · tr_harmony · plural | gercek | gercek | 0 | 3 | 3 | 35 | 10 | 0,32 → 0,41 |
