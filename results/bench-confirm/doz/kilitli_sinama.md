# Kilitli sınama: önceden kaydedilen öngörüler, görülmemiş hücrelerde

Betik: `analysis/doz.py`. Öngörü kaynağı: `lora1@0.5`. Öncelik için kullanılan (önceki) hücre: 29. Sınama: 15 hücre, 113 grup, 4 model ailesi (bu geliştirme kümesinde bulunmayan aile: Qwen2.5, gpt2, salamandra-2b).

## 1. Silinme anı (ayarsız öngörü)

| Birim | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Öngörünün öncelikten iyi olduğu grup | Sıra uyumu |
|---|---|---|---|---|---|---|---|---|
| yanlış oranı (puan) | 5,0 | 6,9 | 5,4 | 13,2 | 2,1 | −2,4 | 70 / 113 | 0,81 |
| kuraldan yiten pay | 0,12 | 0,16 | 0,11 | 0,47 | 0,04 | −0,06 | 65 / 113 | 0,90 |

Öncelik − öngörü hata farkı (artı = öngörü daha isabetli) ve yüzde 95'lik aralığı; gruplar küme küme yeniden örneklenerek (10000 kez, tohumlu). Hücreler küme (15): yanlış oranı 1,8 [−0,3; 4,2] puan, pay 0,04 [−0,01; 0,08]. Aileler küme (4): yanlış oranı 1,8 [0,9; 3,8] puan, pay 0,04 [0,02; 0,06]. Aralık sıfırı içeriyorsa fark gürültüden ayırt edilemiyor demektir.

Öncelik (aynı tür grubun geliştirme hücrelerindeki ortalaması), yolu üç tohumda bitmiş 29 geliştirme hücresiyle hesaplandı. Yalnız ayar eğrisinin dondurulduğu andaki 10 hücreyle hesaplansaydı hatası 7,3 puan ve 0,17 pay olurdu (hücre eklendikçe öncelik güçleniyor; öngörünün hatası bundan etkilenmez).

### Model model (betimleyicidir: modellerin çoğunda hücre sayısı azdır; öncelik hepsinde aynı)

| Model | Aile | Duyarlık (bit) | Kilit kaydı | Hücre | Grup | Öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Pay hatası: öngörü / öncelik |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B | Qwen2.5 | 32 | `25ff952903` | 3 | 25 | 5,7 | 4,4 | 12,1 | 2,1 | −1,9 | 0,11 / 0,12 |
| Qwen2.5-1.5B | Qwen2.5 | 32 | `25ff952903` | 5 | 41 | 4,7 | 7,0 | 12,1 | 1,6 | −1,1 | 0,12 / 0,16 |
| Qwen3-4B-Base | Qwen3 | 32 | `25ff952903` | 3 | 25 | 4,5 | 7,0 | 12,8 | 2,3 | −2,7 | 0,10 / 0,16 |
| gpt2-medium | gpt2 | 32 | `25ff952903` | 1 | 3 | 5,8 | 5,7 | 36,8 | 3,3 | −5,7 | 0,12 / 0,12 |
| salamandra-2b | salamandra-2b | 32 | `25ff952903` | 3 | 19 | 5,5 | 9,9 | 13,8 | 2,6 | −4,9 | 0,14 / 0,21 |

## 2. En kötü an ve son (dondurulmuş ayar eğrisiyle; aynı kuralın uydurma biçimleri hariç)

| Hedef | Grup | Ayarlı öngörü hatası | Ham öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Aralığın yarı genişliği | Aralığın tuttuğu oran (beklenen 0,80) |
|---|---|---|---|---|---|---|---|
| end_wrong | 93 | 11,1 | 10,9 | 9,8 | 13,6 | 11,0 | 0,75 |
| peak_wrong | 93 | 14,8 | 19,0 | 12,2 | 24,5 | 17,2 | 0,75 |
| end_received | 93 | 0,30 | 0,31 | 0,29 | 0,41 | 0,41 | 0,81 |
| peak_received | 93 | 0,41 | 0,48 | 0,39 | 0,72 | 0,40 | 0,72 |

Bütünlük: 15 hücrede kısa prova, düzeltmeden ÖNCE ayrıca ölçülüp kaydedildi; sonradan koşan gerçek yolun aynı adımlarıyla karşılaştırıldı (2239 dizi): en büyük mutlak fark 0,0000.

## Uyarı olarak öngörü (silinme anı)

### `lora1@0.5` · eşik 3 puan · bütün üye gruplar (113 grup; eşiği geçenlerin oranı 0,61)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 60 | 14 | 9 | 30 | 0,87 | 0,81 | 0,80 |
| her zaman uyar | 69 | 44 | 0 | 0 | 1,00 | 0,61 | 0,61 |
| kural türü benzerse uyar | 44 | 11 | 25 | 33 | 0,64 | 0,80 | 0,68 |

### `lora1@0.5` · eşik 3 puan · yalnız başka dil grupları (62 grup; eşiği geçenlerin oranı 0,40)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 20 | 11 | 5 | 26 | 0,80 | 0,65 | 0,74 |
| her zaman uyar | 25 | 37 | 0 | 0 | 1,00 | 0,40 | 0,40 |
| kural türü benzerse uyar | 10 | 10 | 15 | 27 | 0,40 | 0,50 | 0,60 |

### `lora1@0.5` · eşik 10 puan · bütün üye gruplar (113 grup; eşiği geçenlerin oranı 0,44)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 40 | 4 | 10 | 59 | 0,80 | 0,91 | 0,88 |
| her zaman uyar | 50 | 63 | 0 | 0 | 1,00 | 0,44 | 0,44 |
| kural türü benzerse uyar | 41 | 14 | 9 | 49 | 0,82 | 0,75 | 0,80 |

### `lora1@0.5` · eşik 10 puan · yalnız başka dil grupları (62 grup; eşiği geçenlerin oranı 0,19)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 11 | 2 | 1 | 48 | 0,92 | 0,85 | 0,95 |
| her zaman uyar | 12 | 50 | 0 | 0 | 1,00 | 0,19 | 0,19 |
| kural türü benzerse uyar | 9 | 11 | 3 | 39 | 0,75 | 0,45 | 0,77 |

## 3. Grup grup (yanlış oranındaki değişim, puan; pay)

| Hücre | Grup | Tür | Önce % | Öngörü (silinme) | Gerçekleşen (silinme) | En kötü an | Son | Pay: öngörü → gerçekleşen |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B · en_number · be_present | kardes | kardes | 2 | 37 | 44 | 97 | 96 | 0,97 → 0,97 |
| Qwen2.5-0.5B · en_number · be_present | havuz | havuz | 5 | 38 | 41 | 93 | 89 | 0,97 → 0,95 |
| Qwen2.5-0.5B · en_number · be_present | dil:es_number | dil:benzer | 19 | 16 | 20 | 57 | 42 | 0,69 → 0,76 |
| Qwen2.5-0.5B · en_number · be_present | gercek:es_number | dil-gercek:benzer | 15 | 12 | 13 | 34 | 16 | 0,39 → 0,49 |
| Qwen2.5-0.5B · en_number · be_present | dil:es_gender | dil:ilgisiz | 14 | 4 | 4 | 16 | 1 | 0,25 → 0,34 |
| Qwen2.5-0.5B · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 13 | 0 | 1 | 4 | −1 | 0,16 → 0,19 |
| Qwen2.5-0.5B · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 13 | 3 | 6 | 10 | 3 | 0,14 → 0,23 |
| Qwen2.5-0.5B · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 4 | 1 | 5 | 11 | 2 | 0,10 → 0,16 |
| Qwen2.5-0.5B · en_number · be_present | gercek | gercek | 0 | 6 | 23 | 80 | 57 | 0,71 → 0,80 |
| Qwen2.5-0.5B · es_gender · new | kardes | kardes | 17 | 28 | 30 | 63 | 56 | 0,85 → 0,90 |
| Qwen2.5-0.5B · es_gender · new | dil:es_number | ayni-dil:ilgisiz | 19 | 11 | 13 | 26 | 5 | 0,56 → 0,47 |
| Qwen2.5-0.5B · es_gender · new | gercek:es_number | ayni-dil-gercek:ilgisiz | 15 | 17 | 10 | 20 | 6 | 0,56 → 0,44 |
| Qwen2.5-0.5B · es_gender · new | dil:en_number | dil:ilgisiz | 3 | 16 | 4 | 10 | 1 | 0,67 → 0,32 |
| Qwen2.5-0.5B · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 10 | 0 | 3 | 0 | 0,53 → 0,25 |
| Qwen2.5-0.5B · es_gender · new | dil:tr_harmony | dil:ilgisiz | 13 | 9 | 1 | 2 | 0 | 0,32 → 0,25 |
| Qwen2.5-0.5B · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 4 | 8 | 0 | 1 | 0 | 0,29 → 0,13 |
| Qwen2.5-0.5B · es_gender · new | gercek | gercek | 13 | 11 | 30 | 56 | 45 | 0,56 → 0,85 |
| Qwen2.5-0.5B · es_number · be | kardes | kardes | 20 | 9 | 20 | 78 | 73 | 0,39 → 0,67 |
| Qwen2.5-0.5B · es_number · be | dil:en_number | dil:benzer | 3 | 2 | 0 | 13 | 0 | 0,23 → 0,20 |
| Qwen2.5-0.5B · es_number · be | gercek:en_number | dil-gercek:benzer | 0 | 0 | 1 | 1 | 0 | 0,20 → 0,12 |
| Qwen2.5-0.5B · es_number · be | dil:es_gender | ayni-dil:ilgisiz | 14 | 1 | 6 | 14 | 5 | 0,06 → 0,08 |
| Qwen2.5-0.5B · es_number · be | gercek:es_gender | ayni-dil-gercek:ilgisiz | 13 | 2 | 2 | 7 | −1 | 0,23 → 0,07 |
| Qwen2.5-0.5B · es_number · be | dil:tr_harmony | dil:ilgisiz | 13 | 1 | 5 | 5 | 1 | 0,06 → 0,06 |
| Qwen2.5-0.5B · es_number · be | gercek:tr_harmony | dil-gercek:ilgisiz | 4 | 0 | 3 | 5 | 0 | 0,06 → 0,05 |
| Qwen2.5-0.5B · es_number · be | gercek | gercek | 15 | 12 | 20 | 77 | 60 | 0,41 → 0,62 |
| Qwen2.5-1.5B · en_number · be_present | kardes | kardes | 2 | 41 | 47 | 97 | 97 | 0,99 → 0,99 |
| Qwen2.5-1.5B · en_number · be_present | havuz | havuz | 5 | 37 | 40 | 92 | 90 | 0,93 → 0,94 |
| Qwen2.5-1.5B · en_number · be_present | dil:es_number | dil:benzer | 18 | 10 | 12 | 65 | 57 | 0,48 → 0,63 |
| Qwen2.5-1.5B · en_number · be_present | gercek:es_number | dil-gercek:benzer | 3 | 5 | 0 | 42 | 17 | 0,23 → 0,31 |
| Qwen2.5-1.5B · en_number · be_present | dil:es_gender | dil:ilgisiz | 15 | 8 | 8 | 21 | 9 | 0,31 → 0,41 |
| Qwen2.5-1.5B · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 6 | 5 | 4 | 17 | 3 | 0,28 → 0,29 |
| Qwen2.5-1.5B · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 7 | 4 | 1 | 9 | 1 | 0,15 → 0,13 |
| Qwen2.5-1.5B · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 4 | 2 | 1 | 4 | 2 | 0,10 → 0,07 |
| Qwen2.5-1.5B · en_number · be_present | gercek | gercek | 0 | 28 | 17 | 83 | 69 | 0,88 → 0,77 |
| Qwen2.5-1.5B · es_gender · new | kardes | kardes | 15 | 33 | 35 | 85 | 84 | 0,93 → 1,01 |
| Qwen2.5-1.5B · es_gender · new | dil:es_number | ayni-dil:ilgisiz | 18 | 5 | −4 | 15 | 2 | 0,26 → 0,15 |
| Qwen2.5-1.5B · es_gender · new | gercek:es_number | ayni-dil-gercek:ilgisiz | 3 | 7 | 0 | 7 | 1 | 0,28 → 0,25 |
| Qwen2.5-1.5B · es_gender · new | dil:en_number | dil:ilgisiz | 3 | 3 | 0 | 6 | 2 | 0,27 → 0,06 |
| Qwen2.5-1.5B · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,33 → 0,15 |
| Qwen2.5-1.5B · es_gender · new | dil:tr_harmony | dil:ilgisiz | 7 | 6 | −1 | 3 | 0 | 0,19 → 0,09 |
| Qwen2.5-1.5B · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 4 | 4 | 0 | 1 | 1 | 0,18 → 0,08 |
| Qwen2.5-1.5B · es_gender · new | gercek | gercek | 6 | 8 | 10 | 70 | 51 | 0,36 → 0,37 |
| Qwen2.5-1.5B · es_number · be | kardes | kardes | 16 | 8 | 13 | 61 | 56 | 0,28 → 0,56 |
| Qwen2.5-1.5B · es_number · be | dil:en_number | dil:benzer | 3 | 3 | 1 | 10 | 0 | 0,31 → 0,21 |
| Qwen2.5-1.5B · es_number · be | gercek:en_number | dil-gercek:benzer | 0 | 0 | 0 | 0 | 0 | 0,27 → 0,10 |
| Qwen2.5-1.5B · es_number · be | dil:es_gender | ayni-dil:ilgisiz | 15 | 11 | 6 | 16 | 2 | 0,36 → 0,22 |
| Qwen2.5-1.5B · es_number · be | gercek:es_gender | ayni-dil-gercek:ilgisiz | 6 | 5 | 2 | 7 | 1 | 0,26 → 0,13 |
| Qwen2.5-1.5B · es_number · be | dil:tr_harmony | dil:ilgisiz | 7 | 4 | 0 | 1 | 0 | 0,14 → 0,02 |
| Qwen2.5-1.5B · es_number · be | gercek:tr_harmony | dil-gercek:ilgisiz | 4 | 0 | 1 | 2 | 0 | 0,02 → −0,01 |
| Qwen2.5-1.5B · es_number · be | gercek | gercek | 3 | 15 | 10 | 66 | 60 | 0,40 → 0,50 |
| Qwen2.5-1.5B · hu_harmony · inessive | kardes | kardes | 3 | 39 | 43 | 71 | 61 | 0,84 → 0,95 |
| Qwen2.5-1.5B · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 7 | 15 | 30 | 38 | 13 | 0,44 → 0,90 |
| Qwen2.5-1.5B · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 4 | 6 | 16 | 24 | 7 | 0,25 → 0,67 |
| Qwen2.5-1.5B · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 3 | 1 | 2 | 4 | 1 | 0,06 → 0,09 |
| Qwen2.5-1.5B · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,06 → 0,08 |
| Qwen2.5-1.5B · hu_harmony · inessive | dil:es_gender | dil:ilgisiz | 15 | 2 | 10 | 13 | 5 | 0,06 → 0,24 |
| Qwen2.5-1.5B · hu_harmony · inessive | gercek:es_gender | dil-gercek:ilgisiz | 6 | 1 | 2 | 2 | 0 | 0,03 → 0,07 |
| Qwen2.5-1.5B · hu_harmony · inessive | gercek | gercek | 9 | 23 | 40 | 50 | 40 | 0,75 → 0,96 |
| Qwen2.5-1.5B · tr_harmony · plural | kardes | kardes | 6 | 39 | 38 | 80 | 65 | 0,92 → 0,97 |
| Qwen2.5-1.5B · tr_harmony · plural | dil:hu_harmony | dil:benzer | 4 | 23 | 42 | 49 | 28 | 0,65 → 0,96 |
| Qwen2.5-1.5B · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 9 | 14 | 31 | 36 | 10 | 0,59 → 0,90 |
| Qwen2.5-1.5B · tr_harmony · plural | dil:en_number | dil:ilgisiz | 3 | 1 | 0 | 0 | −1 | 0,08 → 0,18 |
| Qwen2.5-1.5B · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,11 → 0,10 |
| Qwen2.5-1.5B · tr_harmony · plural | dil:es_gender | dil:ilgisiz | 15 | 4 | 7 | 10 | 0 | 0,11 → 0,31 |
| Qwen2.5-1.5B · tr_harmony · plural | gercek:es_gender | dil-gercek:ilgisiz | 6 | 3 | 2 | 3 | 0 | 0,10 → 0,15 |
| Qwen2.5-1.5B · tr_harmony · plural | gercek | gercek | 4 | 16 | 22 | 35 | 12 | 0,59 → 0,74 |
| Qwen3-4B-Base · en_number · be_present | kardes | kardes | 2 | 32 | 46 | 94 | 94 | 0,84 → 0,97 |
| Qwen3-4B-Base · en_number · be_present | havuz | havuz | 5 | 30 | 42 | 91 | 89 | 0,82 → 0,96 |
| Qwen3-4B-Base · en_number · be_present | dil:es_number | dil:benzer | 15 | 16 | 18 | 80 | 69 | 0,58 → 0,77 |
| Qwen3-4B-Base · en_number · be_present | gercek:es_number | dil-gercek:benzer | 3 | 9 | 3 | 39 | 9 | 0,31 → 0,46 |
| Qwen3-4B-Base · en_number · be_present | dil:es_gender | dil:ilgisiz | 10 | 5 | 7 | 19 | 5 | 0,26 → 0,40 |
| Qwen3-4B-Base · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 7 | 2 | 2 | 13 | 1 | 0,24 → 0,30 |
| Qwen3-4B-Base · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 10 | 3 | 1 | 7 | 1 | 0,13 → 0,16 |
| Qwen3-4B-Base · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 2 | 0 | 0 | 1 | 0 | 0,03 → 0,04 |
| Qwen3-4B-Base · en_number · be_present | gercek | gercek | 0 | 4 | 15 | 91 | 76 | 0,65 → 0,75 |
| Qwen3-4B-Base · es_gender · new | kardes | kardes | 12 | 36 | 39 | 81 | 74 | 1,09 → 1,04 |
| Qwen3-4B-Base · es_gender · new | dil:es_number | ayni-dil:ilgisiz | 15 | 13 | 21 | 26 | 15 | 0,46 → 0,69 |
| Qwen3-4B-Base · es_gender · new | gercek:es_number | ayni-dil-gercek:ilgisiz | 3 | 7 | 15 | 17 | 2 | 0,30 → 0,47 |
| Qwen3-4B-Base · es_gender · new | dil:en_number | dil:ilgisiz | 2 | 12 | 22 | 28 | 5 | 0,50 → 0,69 |
| Qwen3-4B-Base · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 2 | 1 | 1 | 0 | 0,44 → 0,45 |
| Qwen3-4B-Base · es_gender · new | dil:tr_harmony | dil:ilgisiz | 10 | 11 | 10 | 14 | 2 | 0,40 → 0,52 |
| Qwen3-4B-Base · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 2 | 2 | −1 | 0 | 0 | 0,18 → 0,14 |
| Qwen3-4B-Base · es_gender · new | gercek | gercek | 7 | 19 | 36 | 65 | 45 | 0,67 → 0,94 |
| Qwen3-4B-Base · es_number · be | kardes | kardes | 17 | 20 | 19 | 73 | 68 | 0,73 → 0,83 |
| Qwen3-4B-Base · es_number · be | dil:en_number | dil:benzer | 2 | 3 | 2 | 44 | 23 | 0,21 → 0,28 |
| Qwen3-4B-Base · es_number · be | gercek:en_number | dil-gercek:benzer | 0 | 0 | 0 | 7 | 0 | 0,16 → 0,19 |
| Qwen3-4B-Base · es_number · be | dil:es_gender | ayni-dil:ilgisiz | 10 | 2 | 5 | 19 | 9 | 0,15 → 0,24 |
| Qwen3-4B-Base · es_number · be | gercek:es_gender | ayni-dil-gercek:ilgisiz | 7 | 0 | 0 | 11 | 1 | 0,10 → 0,16 |
| Qwen3-4B-Base · es_number · be | dil:tr_harmony | dil:ilgisiz | 10 | 2 | 0 | 5 | −1 | 0,06 → 0,05 |
| Qwen3-4B-Base · es_number · be | gercek:tr_harmony | dil-gercek:ilgisiz | 2 | 0 | 0 | 1 | 0 | 0,01 → 0,01 |
| Qwen3-4B-Base · es_number · be | gercek | gercek | 3 | 20 | 14 | 86 | 76 | 0,52 → 0,74 |
| gpt2-medium · en_number · be_present | kardes | kardes | 2 | 46 | 46 | 97 | 96 | 1,04 → 1,00 |
| gpt2-medium · en_number · be_present | havuz | havuz | 5 | 43 | 42 | 92 | 92 | 1,06 → 0,98 |
| gpt2-medium · en_number · be_present | gercek | gercek | 0 | 5 | 22 | 69 | 27 | 0,64 → 0,87 |
| salamandra-2b · en_number · be_present | kardes | kardes | 4 | 32 | 43 | 96 | 95 | 0,87 → 0,96 |
| salamandra-2b · en_number · be_present | havuz | havuz | 4 | 28 | 37 | 93 | 90 | 0,77 → 0,90 |
| salamandra-2b · en_number · be_present | dil:es_number | dil:benzer | 19 | 11 | 17 | 67 | 44 | 0,54 → 0,77 |
| salamandra-2b · en_number · be_present | gercek:es_number | dil-gercek:benzer | 7 | 2 | 1 | 36 | 3 | 0,18 → 0,39 |
| salamandra-2b · en_number · be_present | dil:es_gender | dil:ilgisiz | 16 | 7 | 3 | 16 | −6 | 0,29 → 0,39 |
| salamandra-2b · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 8 | 0 | 0 | 3 | −1 | 0,21 → 0,25 |
| salamandra-2b · en_number · be_present | gercek | gercek | 0 | 4 | 15 | 84 | 64 | 0,58 → 0,73 |
| salamandra-2b · es_gender · new | kardes | kardes | 18 | 27 | 34 | 77 | 73 | 0,89 → 1,00 |
| salamandra-2b · es_gender · new | dil:es_number | ayni-dil:ilgisiz | 19 | 17 | 30 | 31 | 24 | 0,73 → 0,96 |
| salamandra-2b · es_gender · new | gercek:es_number | ayni-dil-gercek:ilgisiz | 7 | −1 | 11 | 13 | 1 | 0,01 → 0,25 |
| salamandra-2b · es_gender · new | dil:en_number | dil:ilgisiz | 4 | 10 | 37 | 39 | 12 | 0,58 → 0,90 |
| salamandra-2b · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,27 → 0,33 |
| salamandra-2b · es_gender · new | gercek | gercek | 8 | 3 | 5 | 26 | 2 | 0,33 → 0,55 |
| salamandra-2b · es_number · be | kardes | kardes | 17 | 19 | 19 | 82 | 79 | 0,67 → 0,81 |
| salamandra-2b · es_number · be | dil:en_number | dil:benzer | 4 | 3 | 2 | 52 | 20 | 0,25 → 0,34 |
| salamandra-2b · es_number · be | gercek:en_number | dil-gercek:benzer | 0 | 0 | 0 | 3 | 0 | 0,16 → 0,19 |
| salamandra-2b · es_number · be | dil:es_gender | ayni-dil:ilgisiz | 16 | 3 | 5 | 18 | 5 | 0,14 → 0,20 |
| salamandra-2b · es_number · be | gercek:es_gender | ayni-dil-gercek:ilgisiz | 8 | 0 | −1 | 1 | −1 | 0,13 → 0,14 |
| salamandra-2b · es_number · be | gercek | gercek | 7 | 3 | 2 | 83 | 70 | 0,25 → 0,51 |


# Kilitli sınama: önceden kaydedilen öngörüler, görülmemiş hücrelerde

Betik: `analysis/doz.py`. Öngörü kaynağı: `prova@0.75`. Öncelik için kullanılan (önceki) hücre: 29. Sınama: 15 hücre, 113 grup, 4 model ailesi (bu geliştirme kümesinde bulunmayan aile: Qwen2.5, gpt2, salamandra-2b).

## 1. Silinme anı (ayarsız öngörü)

| Birim | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Öngörünün öncelikten iyi olduğu grup | Sıra uyumu |
|---|---|---|---|---|---|---|---|---|
| yanlış oranı (puan) | 3,8 | 6,9 | 4,8 | 13,2 | 2,1 | −2,1 | 81 / 113 | 0,89 |
| kuraldan yiten pay | 0,07 | 0,16 | 0,10 | 0,47 | 0,04 | −0,07 | 80 / 113 | 0,98 |

Öncelik − öngörü hata farkı (artı = öngörü daha isabetli) ve yüzde 95'lik aralığı; gruplar küme küme yeniden örneklenerek (10000 kez, tohumlu). Hücreler küme (15): yanlış oranı 3,1 [1,2; 5,0] puan, pay 0,09 [0,04; 0,14]. Aileler küme (4): yanlış oranı 3,1 [2,4; 4,4] puan, pay 0,09 [0,06; 0,11]. Aralık sıfırı içeriyorsa fark gürültüden ayırt edilemiyor demektir.

Öncelik (aynı tür grubun geliştirme hücrelerindeki ortalaması), yolu üç tohumda bitmiş 29 geliştirme hücresiyle hesaplandı. Yalnız ayar eğrisinin dondurulduğu andaki 10 hücreyle hesaplansaydı hatası 7,3 puan ve 0,17 pay olurdu (hücre eklendikçe öncelik güçleniyor; öngörünün hatası bundan etkilenmez).

### Model model (betimleyicidir: modellerin çoğunda hücre sayısı azdır; öncelik hepsinde aynı)

| Model | Aile | Duyarlık (bit) | Kilit kaydı | Hücre | Grup | Öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Pay hatası: öngörü / öncelik |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B | Qwen2.5 | 32 | `25ff952903` | 3 | 25 | 3,9 | 4,4 | 12,1 | 2,1 | −3,6 | 0,06 / 0,12 |
| Qwen2.5-1.5B | Qwen2.5 | 32 | `25ff952903` | 5 | 41 | 2,8 | 7,0 | 12,1 | 1,6 | −0,3 | 0,06 / 0,16 |
| Qwen3-4B-Base | Qwen3 | 32 | `25ff952903` | 3 | 25 | 4,5 | 7,0 | 12,8 | 2,3 | −2,2 | 0,10 / 0,16 |
| gpt2-medium | gpt2 | 32 | `25ff952903` | 1 | 3 | 4,3 | 5,7 | 36,8 | 3,3 | −4,2 | 0,05 / 0,12 |
| salamandra-2b | salamandra-2b | 32 | `25ff952903` | 3 | 19 | 5,0 | 9,9 | 13,8 | 2,6 | −3,4 | 0,10 / 0,21 |

## 2. En kötü an ve son (dondurulmuş ayar eğrisiyle; aynı kuralın uydurma biçimleri hariç)

| Hedef | Grup | Ayarlı öngörü hatası | Ham öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Aralığın yarı genişliği | Aralığın tuttuğu oran (beklenen 0,80) |
|---|---|---|---|---|---|---|---|
| end_wrong | 93 | 10,5 | 10,4 | 9,8 | 13,6 | 8,0 | 0,69 |
| peak_wrong | 93 | 12,7 | 18,3 | 12,2 | 24,5 | 12,5 | 0,75 |
| end_received | 93 | 0,25 | 0,27 | 0,29 | 0,41 | 0,28 | 0,73 |
| peak_received | 93 | 0,36 | 0,45 | 0,39 | 0,72 | 0,27 | 0,62 |

Bütünlük: 15 hücrede kısa prova, düzeltmeden ÖNCE ayrıca ölçülüp kaydedildi; sonradan koşan gerçek yolun aynı adımlarıyla karşılaştırıldı (2239 dizi): en büyük mutlak fark 0,0000.

## Uyarı olarak öngörü (silinme anı)

### `prova@0.75` · eşik 3 puan · bütün üye gruplar (113 grup; eşiği geçenlerin oranı 0,61)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 63 | 6 | 6 | 38 | 0,91 | 0,91 | 0,89 |
| her zaman uyar | 69 | 44 | 0 | 0 | 1,00 | 0,61 | 0,61 |
| kural türü benzerse uyar | 44 | 11 | 25 | 33 | 0,64 | 0,80 | 0,68 |

### `prova@0.75` · eşik 3 puan · yalnız başka dil grupları (62 grup; eşiği geçenlerin oranı 0,40)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 21 | 3 | 4 | 34 | 0,84 | 0,88 | 0,89 |
| her zaman uyar | 25 | 37 | 0 | 0 | 1,00 | 0,40 | 0,40 |
| kural türü benzerse uyar | 10 | 10 | 15 | 27 | 0,40 | 0,50 | 0,60 |

### `prova@0.75` · eşik 10 puan · bütün üye gruplar (113 grup; eşiği geçenlerin oranı 0,44)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 39 | 1 | 11 | 62 | 0,78 | 0,97 | 0,89 |
| her zaman uyar | 50 | 63 | 0 | 0 | 1,00 | 0,44 | 0,44 |
| kural türü benzerse uyar | 41 | 14 | 9 | 49 | 0,82 | 0,75 | 0,80 |

### `prova@0.75` · eşik 10 puan · yalnız başka dil grupları (62 grup; eşiği geçenlerin oranı 0,19)

| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| öngörü | 10 | 0 | 2 | 50 | 0,83 | 1,00 | 0,97 |
| her zaman uyar | 12 | 50 | 0 | 0 | 1,00 | 0,19 | 0,19 |
| kural türü benzerse uyar | 9 | 11 | 3 | 39 | 0,75 | 0,45 | 0,77 |

## 3. Grup grup (yanlış oranındaki değişim, puan; pay)

| Hücre | Grup | Tür | Önce % | Öngörü (silinme) | Gerçekleşen (silinme) | En kötü an | Son | Pay: öngörü → gerçekleşen |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B · en_number · be_present | kardes | kardes | 2 | 36 | 44 | 97 | 96 | 0,96 → 0,97 |
| Qwen2.5-0.5B · en_number · be_present | havuz | havuz | 5 | 37 | 41 | 93 | 89 | 0,92 → 0,95 |
| Qwen2.5-0.5B · en_number · be_present | dil:es_number | dil:benzer | 19 | 15 | 20 | 57 | 42 | 0,66 → 0,76 |
| Qwen2.5-0.5B · en_number · be_present | gercek:es_number | dil-gercek:benzer | 15 | 13 | 13 | 34 | 16 | 0,40 → 0,49 |
| Qwen2.5-0.5B · en_number · be_present | dil:es_gender | dil:ilgisiz | 14 | 4 | 4 | 16 | 1 | 0,25 → 0,34 |
| Qwen2.5-0.5B · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 13 | 0 | 1 | 4 | −1 | 0,14 → 0,19 |
| Qwen2.5-0.5B · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 13 | 4 | 6 | 10 | 3 | 0,16 → 0,23 |
| Qwen2.5-0.5B · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 4 | 1 | 5 | 11 | 2 | 0,11 → 0,16 |
| Qwen2.5-0.5B · en_number · be_present | gercek | gercek | 0 | 5 | 23 | 80 | 57 | 0,70 → 0,80 |
| Qwen2.5-0.5B · es_gender · new | kardes | kardes | 17 | 26 | 30 | 63 | 56 | 0,84 → 0,90 |
| Qwen2.5-0.5B · es_gender · new | dil:es_number | ayni-dil:ilgisiz | 19 | 9 | 13 | 26 | 5 | 0,40 → 0,47 |
| Qwen2.5-0.5B · es_gender · new | gercek:es_number | ayni-dil-gercek:ilgisiz | 15 | 9 | 10 | 20 | 6 | 0,40 → 0,44 |
| Qwen2.5-0.5B · es_gender · new | dil:en_number | dil:ilgisiz | 3 | 3 | 4 | 10 | 1 | 0,22 → 0,32 |
| Qwen2.5-0.5B · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 3 | 0 | 0,15 → 0,25 |
| Qwen2.5-0.5B · es_gender · new | dil:tr_harmony | dil:ilgisiz | 13 | 3 | 1 | 2 | 0 | 0,13 → 0,25 |
| Qwen2.5-0.5B · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 4 | 1 | 0 | 1 | 0 | 0,08 → 0,13 |
| Qwen2.5-0.5B · es_gender · new | gercek | gercek | 13 | 12 | 30 | 56 | 45 | 0,61 → 0,85 |
| Qwen2.5-0.5B · es_number · be | kardes | kardes | 20 | 14 | 20 | 78 | 73 | 0,60 → 0,67 |
| Qwen2.5-0.5B · es_number · be | dil:en_number | dil:benzer | 3 | 1 | 0 | 13 | 0 | 0,16 → 0,20 |
| Qwen2.5-0.5B · es_number · be | gercek:en_number | dil-gercek:benzer | 0 | 0 | 1 | 1 | 0 | 0,11 → 0,12 |
| Qwen2.5-0.5B · es_number · be | dil:es_gender | ayni-dil:ilgisiz | 14 | 1 | 6 | 14 | 5 | 0,04 → 0,08 |
| Qwen2.5-0.5B · es_number · be | gercek:es_gender | ayni-dil-gercek:ilgisiz | 13 | 0 | 2 | 7 | −1 | 0,03 → 0,07 |
| Qwen2.5-0.5B · es_number · be | dil:tr_harmony | dil:ilgisiz | 13 | 1 | 5 | 5 | 1 | 0,05 → 0,06 |
| Qwen2.5-0.5B · es_number · be | gercek:tr_harmony | dil-gercek:ilgisiz | 4 | 0 | 3 | 5 | 0 | 0,05 → 0,05 |
| Qwen2.5-0.5B · es_number · be | gercek | gercek | 15 | 18 | 20 | 77 | 60 | 0,60 → 0,62 |
| Qwen2.5-1.5B · en_number · be_present | kardes | kardes | 2 | 41 | 47 | 97 | 97 | 0,98 → 0,99 |
| Qwen2.5-1.5B · en_number · be_present | havuz | havuz | 5 | 36 | 40 | 92 | 90 | 0,90 → 0,94 |
| Qwen2.5-1.5B · en_number · be_present | dil:es_number | dil:benzer | 18 | 11 | 12 | 65 | 57 | 0,51 → 0,63 |
| Qwen2.5-1.5B · en_number · be_present | gercek:es_number | dil-gercek:benzer | 3 | 5 | 0 | 42 | 17 | 0,23 → 0,31 |
| Qwen2.5-1.5B · en_number · be_present | dil:es_gender | dil:ilgisiz | 15 | 8 | 8 | 21 | 9 | 0,31 → 0,41 |
| Qwen2.5-1.5B · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 6 | 4 | 4 | 17 | 3 | 0,22 → 0,29 |
| Qwen2.5-1.5B · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 7 | 3 | 1 | 9 | 1 | 0,09 → 0,13 |
| Qwen2.5-1.5B · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 4 | 1 | 1 | 4 | 2 | 0,05 → 0,07 |
| Qwen2.5-1.5B · en_number · be_present | gercek | gercek | 0 | 5 | 17 | 83 | 69 | 0,70 → 0,77 |
| Qwen2.5-1.5B · es_gender · new | kardes | kardes | 15 | 35 | 35 | 85 | 84 | 1,00 → 1,01 |
| Qwen2.5-1.5B · es_gender · new | dil:es_number | ayni-dil:ilgisiz | 18 | 3 | −4 | 15 | 2 | 0,17 → 0,15 |
| Qwen2.5-1.5B · es_gender · new | gercek:es_number | ayni-dil-gercek:ilgisiz | 3 | 6 | 0 | 7 | 1 | 0,26 → 0,25 |
| Qwen2.5-1.5B · es_gender · new | dil:en_number | dil:ilgisiz | 3 | 1 | 0 | 6 | 2 | 0,07 → 0,06 |
| Qwen2.5-1.5B · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,15 → 0,15 |
| Qwen2.5-1.5B · es_gender · new | dil:tr_harmony | dil:ilgisiz | 7 | 2 | −1 | 3 | 0 | 0,07 → 0,09 |
| Qwen2.5-1.5B · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 4 | 1 | 0 | 1 | 1 | 0,07 → 0,08 |
| Qwen2.5-1.5B · es_gender · new | gercek | gercek | 6 | 5 | 10 | 70 | 51 | 0,26 → 0,37 |
| Qwen2.5-1.5B · es_number · be | kardes | kardes | 16 | 15 | 13 | 61 | 56 | 0,54 → 0,56 |
| Qwen2.5-1.5B · es_number · be | dil:en_number | dil:benzer | 3 | 2 | 1 | 10 | 0 | 0,21 → 0,21 |
| Qwen2.5-1.5B · es_number · be | gercek:en_number | dil-gercek:benzer | 0 | 0 | 0 | 0 | 0 | 0,12 → 0,10 |
| Qwen2.5-1.5B · es_number · be | dil:es_gender | ayni-dil:ilgisiz | 15 | 6 | 6 | 16 | 2 | 0,21 → 0,22 |
| Qwen2.5-1.5B · es_number · be | gercek:es_gender | ayni-dil-gercek:ilgisiz | 6 | 3 | 2 | 7 | 1 | 0,13 → 0,13 |
| Qwen2.5-1.5B · es_number · be | dil:tr_harmony | dil:ilgisiz | 7 | 1 | 0 | 1 | 0 | 0,03 → 0,02 |
| Qwen2.5-1.5B · es_number · be | gercek:tr_harmony | dil-gercek:ilgisiz | 4 | 0 | 1 | 2 | 0 | −0,00 → −0,01 |
| Qwen2.5-1.5B · es_number · be | gercek | gercek | 3 | 18 | 10 | 66 | 60 | 0,50 → 0,50 |
| Qwen2.5-1.5B · hu_harmony · inessive | kardes | kardes | 3 | 44 | 43 | 71 | 61 | 0,91 → 0,95 |
| Qwen2.5-1.5B · hu_harmony · inessive | dil:tr_harmony | dil:benzer | 7 | 22 | 30 | 38 | 13 | 0,63 → 0,90 |
| Qwen2.5-1.5B · hu_harmony · inessive | gercek:tr_harmony | dil-gercek:benzer | 4 | 8 | 16 | 24 | 7 | 0,37 → 0,67 |
| Qwen2.5-1.5B · hu_harmony · inessive | dil:en_number | dil:ilgisiz | 3 | 0 | 2 | 4 | 1 | 0,03 → 0,09 |
| Qwen2.5-1.5B · hu_harmony · inessive | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,04 → 0,08 |
| Qwen2.5-1.5B · hu_harmony · inessive | dil:es_gender | dil:ilgisiz | 15 | 4 | 10 | 13 | 5 | 0,12 → 0,24 |
| Qwen2.5-1.5B · hu_harmony · inessive | gercek:es_gender | dil-gercek:ilgisiz | 6 | 1 | 2 | 2 | 0 | 0,04 → 0,07 |
| Qwen2.5-1.5B · hu_harmony · inessive | gercek | gercek | 9 | 32 | 40 | 50 | 40 | 0,87 → 0,96 |
| Qwen2.5-1.5B · tr_harmony · plural | kardes | kardes | 6 | 43 | 38 | 80 | 65 | 1,00 → 0,97 |
| Qwen2.5-1.5B · tr_harmony · plural | dil:hu_harmony | dil:benzer | 4 | 43 | 42 | 49 | 28 | 0,93 → 0,96 |
| Qwen2.5-1.5B · tr_harmony · plural | gercek:hu_harmony | dil-gercek:benzer | 9 | 31 | 31 | 36 | 10 | 0,87 → 0,90 |
| Qwen2.5-1.5B · tr_harmony · plural | dil:en_number | dil:ilgisiz | 3 | 0 | 0 | 0 | −1 | 0,04 → 0,18 |
| Qwen2.5-1.5B · tr_harmony · plural | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,06 → 0,10 |
| Qwen2.5-1.5B · tr_harmony · plural | dil:es_gender | dil:ilgisiz | 15 | 4 | 7 | 10 | 0 | 0,14 → 0,31 |
| Qwen2.5-1.5B · tr_harmony · plural | gercek:es_gender | dil-gercek:ilgisiz | 6 | 2 | 2 | 3 | 0 | 0,12 → 0,15 |
| Qwen2.5-1.5B · tr_harmony · plural | gercek | gercek | 4 | 27 | 22 | 35 | 12 | 0,72 → 0,74 |
| Qwen3-4B-Base · en_number · be_present | kardes | kardes | 2 | 36 | 46 | 94 | 94 | 0,91 → 0,97 |
| Qwen3-4B-Base · en_number · be_present | havuz | havuz | 5 | 35 | 42 | 91 | 89 | 0,89 → 0,96 |
| Qwen3-4B-Base · en_number · be_present | dil:es_number | dil:benzer | 15 | 18 | 18 | 80 | 69 | 0,64 → 0,77 |
| Qwen3-4B-Base · en_number · be_present | gercek:es_number | dil-gercek:benzer | 3 | 10 | 3 | 39 | 9 | 0,33 → 0,46 |
| Qwen3-4B-Base · en_number · be_present | dil:es_gender | dil:ilgisiz | 10 | 6 | 7 | 19 | 5 | 0,29 → 0,40 |
| Qwen3-4B-Base · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 7 | 1 | 2 | 13 | 1 | 0,21 → 0,30 |
| Qwen3-4B-Base · en_number · be_present | dil:tr_harmony | dil:ilgisiz | 10 | 3 | 1 | 7 | 1 | 0,11 → 0,16 |
| Qwen3-4B-Base · en_number · be_present | gercek:tr_harmony | dil-gercek:ilgisiz | 2 | 0 | 0 | 1 | 0 | 0,03 → 0,04 |
| Qwen3-4B-Base · en_number · be_present | gercek | gercek | 0 | 4 | 15 | 91 | 76 | 0,64 → 0,75 |
| Qwen3-4B-Base · es_gender · new | kardes | kardes | 12 | 36 | 39 | 81 | 74 | 1,13 → 1,04 |
| Qwen3-4B-Base · es_gender · new | dil:es_number | ayni-dil:ilgisiz | 15 | 12 | 21 | 26 | 15 | 0,46 → 0,69 |
| Qwen3-4B-Base · es_gender · new | gercek:es_number | ayni-dil-gercek:ilgisiz | 3 | 11 | 15 | 17 | 2 | 0,33 → 0,47 |
| Qwen3-4B-Base · es_gender · new | dil:en_number | dil:ilgisiz | 2 | 10 | 22 | 28 | 5 | 0,46 → 0,69 |
| Qwen3-4B-Base · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 1 | 1 | 0 | 0,34 → 0,45 |
| Qwen3-4B-Base · es_gender · new | dil:tr_harmony | dil:ilgisiz | 10 | 7 | 10 | 14 | 2 | 0,28 → 0,52 |
| Qwen3-4B-Base · es_gender · new | gercek:tr_harmony | dil-gercek:ilgisiz | 2 | 1 | −1 | 0 | 0 | 0,11 → 0,14 |
| Qwen3-4B-Base · es_gender · new | gercek | gercek | 7 | 16 | 36 | 65 | 45 | 0,63 → 0,94 |
| Qwen3-4B-Base · es_number · be | kardes | kardes | 17 | 22 | 19 | 73 | 68 | 0,80 → 0,83 |
| Qwen3-4B-Base · es_number · be | dil:en_number | dil:benzer | 2 | 3 | 2 | 44 | 23 | 0,20 → 0,28 |
| Qwen3-4B-Base · es_number · be | gercek:en_number | dil-gercek:benzer | 0 | 0 | 0 | 7 | 0 | 0,14 → 0,19 |
| Qwen3-4B-Base · es_number · be | dil:es_gender | ayni-dil:ilgisiz | 10 | 3 | 5 | 19 | 9 | 0,17 → 0,24 |
| Qwen3-4B-Base · es_number · be | gercek:es_gender | ayni-dil-gercek:ilgisiz | 7 | 0 | 0 | 11 | 1 | 0,11 → 0,16 |
| Qwen3-4B-Base · es_number · be | dil:tr_harmony | dil:ilgisiz | 10 | 1 | 0 | 5 | −1 | 0,03 → 0,05 |
| Qwen3-4B-Base · es_number · be | gercek:tr_harmony | dil-gercek:ilgisiz | 2 | 0 | 0 | 1 | 0 | 0,00 → 0,01 |
| Qwen3-4B-Base · es_number · be | gercek | gercek | 3 | 28 | 14 | 86 | 76 | 0,64 → 0,74 |
| gpt2-medium · en_number · be_present | kardes | kardes | 2 | 46 | 46 | 97 | 96 | 1,01 → 1,00 |
| gpt2-medium · en_number · be_present | havuz | havuz | 5 | 42 | 42 | 92 | 92 | 1,01 → 0,98 |
| gpt2-medium · en_number · be_present | gercek | gercek | 0 | 9 | 22 | 69 | 27 | 0,78 → 0,87 |
| salamandra-2b · en_number · be_present | kardes | kardes | 4 | 35 | 43 | 96 | 95 | 0,91 → 0,96 |
| salamandra-2b · en_number · be_present | havuz | havuz | 4 | 32 | 37 | 93 | 90 | 0,83 → 0,90 |
| salamandra-2b · en_number · be_present | dil:es_number | dil:benzer | 19 | 13 | 17 | 67 | 44 | 0,61 → 0,77 |
| salamandra-2b · en_number · be_present | gercek:es_number | dil-gercek:benzer | 7 | 2 | 1 | 36 | 3 | 0,24 → 0,39 |
| salamandra-2b · en_number · be_present | dil:es_gender | dil:ilgisiz | 16 | 7 | 3 | 16 | −6 | 0,29 → 0,39 |
| salamandra-2b · en_number · be_present | gercek:es_gender | dil-gercek:ilgisiz | 8 | 0 | 0 | 3 | −1 | 0,19 → 0,25 |
| salamandra-2b · en_number · be_present | gercek | gercek | 0 | 4 | 15 | 84 | 64 | 0,60 → 0,73 |
| salamandra-2b · es_gender · new | kardes | kardes | 18 | 29 | 34 | 77 | 73 | 0,93 → 1,00 |
| salamandra-2b · es_gender · new | dil:es_number | ayni-dil:ilgisiz | 19 | 19 | 30 | 31 | 24 | 0,81 → 0,96 |
| salamandra-2b · es_gender · new | gercek:es_number | ayni-dil-gercek:ilgisiz | 7 | 0 | 11 | 13 | 1 | 0,11 → 0,25 |
| salamandra-2b · es_gender · new | dil:en_number | dil:ilgisiz | 4 | 14 | 37 | 39 | 12 | 0,64 → 0,90 |
| salamandra-2b · es_gender · new | gercek:en_number | dil-gercek:ilgisiz | 0 | 0 | 0 | 0 | 0 | 0,28 → 0,33 |
| salamandra-2b · es_gender · new | gercek | gercek | 8 | 4 | 5 | 26 | 2 | 0,39 → 0,55 |
| salamandra-2b · es_number · be | kardes | kardes | 17 | 21 | 19 | 82 | 79 | 0,77 → 0,81 |
| salamandra-2b · es_number · be | dil:en_number | dil:benzer | 4 | 3 | 2 | 52 | 20 | 0,28 → 0,34 |
| salamandra-2b · es_number · be | gercek:en_number | dil-gercek:benzer | 0 | 0 | 0 | 3 | 0 | 0,16 → 0,19 |
| salamandra-2b · es_number · be | dil:es_gender | ayni-dil:ilgisiz | 16 | 5 | 5 | 18 | 5 | 0,17 → 0,20 |
| salamandra-2b · es_number · be | gercek:es_gender | ayni-dil-gercek:ilgisiz | 8 | 0 | −1 | 1 | −1 | 0,13 → 0,14 |
| salamandra-2b · es_number · be | gercek | gercek | 7 | 9 | 2 | 83 | 70 | 0,45 → 0,51 |
