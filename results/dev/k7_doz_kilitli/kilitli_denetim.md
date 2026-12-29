# Kilitli sınamanın bütünlük denetimi (geliştirme koşuları)

Betik: `analysis/kilit_denetim.py`. Öngörülerin, düzeltmelerden önce kaydedildiği sürüm(ler): `8da1ba1abd` (2026-12-25T23:35:31+03:00); `dd010dcf92` (2026-12-26T09:40:00+03:00).

**Sonuç: bütün denetimler geçti.**

## 1. Öngörü dizileri kilit sürümündekiyle birebir aynı mı?

21 dosya, 8.985 dizi, 9.593.597 sayı: evet.

| Dosya | Kilit sürümü | O sürümdeki dizi | Birebir aynı | Farklı | Eksik | Sonradan eklenen dizi (yol) |
|---|---|---|---|---|---|---|
| PULI-GPT-2_hu_harmony_ters.npz | `8da1ba1abd` | 204 | 204 | 0 | 0 | 180 |
| Phi-4-mini-instruct_en_number_ters.npz | `dd010dcf92` | 576 | 576 | 0 | 0 | 960 |
| Phi-4-mini-instruct_es_gender_ters.npz | `dd010dcf92` | 630 | 630 | 0 | 0 | 900 |
| Phi-4-mini-instruct_fi_harmony_ters.npz | `dd010dcf92` | 600 | 600 | 0 | 0 | 900 |
| Phi-4-mini-instruct_hu_harmony_ters.npz | `dd010dcf92` | 555 | 555 | 0 | 0 | 900 |
| Phi-4-mini-instruct_tr_harmony_ters.npz | `dd010dcf92` | 570 | 570 | 0 | 0 | 900 |
| SmolLM2-360M_en_number_ters.npz | `8da1ba1abd` | 576 | 576 | 0 | 0 | 540 |
| SmolLM2-360M_hu_harmony_ters.npz | `8da1ba1abd` | 568 | 568 | 0 | 0 | 480 |
| SmolLM2-360M_tr_harmony_ters.npz | `8da1ba1abd` | 536 | 536 | 0 | 0 | 480 |
| gpt2-finnish_en_number_ters.npz | `8da1ba1abd` | 441 | 441 | 0 | 0 | 420 |
| gpt2-finnish_fi_harmony_ters.npz | `8da1ba1abd` | 408 | 408 | 0 | 0 | 360 |
| gpt2-large_en_number_ters.npz | `dd010dcf92` | 192 | 192 | 0 | 0 | 240 |
| gpt2-small-spanish_es_gender_ters.npz | `8da1ba1abd` | 234 | 234 | 0 | 0 | 180 |
| gpt2_en_number_ters.npz | `8da1ba1abd` | 228 | 228 | 0 | 0 | 240 |
| text-generation-news-gpt2-small-hungarian_hu_harmony_ters.npz | `8da1ba1abd` | 228 | 228 | 0 | 0 | 180 |
| turkish-gpt2-large_en_number_ters.npz | `dd010dcf92` | 423 | 423 | 0 | 0 | 540 |
| turkish-gpt2-large_hu_harmony_ters.npz | `dd010dcf92` | 384 | 384 | 0 | 0 | 480 |
| turkish-gpt2-large_tr_harmony_ters.npz | `dd010dcf92` | 384 | 384 | 0 | 0 | 480 |
| turkish-gpt2-medium_en_number_ters.npz | `8da1ba1abd` | 432 | 432 | 0 | 0 | 540 |
| turkish-gpt2-medium_hu_harmony_ters.npz | `8da1ba1abd` | 424 | 424 | 0 | 0 | 480 |
| turkish-gpt2-medium_tr_harmony_ters.npz | `8da1ba1abd` | 392 | 392 | 0 | 0 | 480 |

## 2. Dondurulmuş dosyalar ilk sürümdekiyle aynı mı? evet

| Dosya | O sürümde var mıydı | Bugün birebir aynı mı |
|---|---|---|
| doz_ayar.json | evet | evet |
| doz_secim.json | evet | evet |

## 3. Yollar kilitten sonra mı koştu?

21 / 21 hücrede yol var. Yolu olan her hücrede: kilit sürümündeki dosyada hiç yol dizisi yok ve sürüm zinciri sırayı bozmuyor: evet. Sürüm zinciri 21 hücrede biliniyor (yol, geçmişinde kilidi taşıyan bir sürümle koştu); 'bilinmiyor' yazan evrelerin bildiriminde sürüm yok. Sıra saatle değil, dosyaların içeriği ve sürüm zinciriyle sınanır.

| Hücre | Kilit sürümü | Kilitteki dosyada yol dizisi | Öngörü evreleri bitti (UTC) | Yolun koştuğu sürüm | Yol bitti (UTC) | Zincir: yol kilitten sonra | Zincir: öngörü kilitten önce |
|---|---|---|---|---|---|---|---|
| PULI-GPT-2_hu_harmony_ters | `8da1ba1abd` | 0 | 2026-12-25T17:34, 2026-12-25T19:44 | 1c5994e4fb | 2026-12-25T20:58 | evet | evet |
| Phi-4-mini-instruct_en_number_ters | `dd010dcf92` | 0 | 2026-12-26T06:28 | dd010dcf92 | 2026-12-26T09:26 | evet | evet |
| Phi-4-mini-instruct_es_gender_ters | `dd010dcf92` | 0 | 2026-12-26T06:35 | dd010dcf92 | 2026-12-26T09:43 | evet | evet |
| Phi-4-mini-instruct_fi_harmony_ters | `dd010dcf92` | 0 | 2026-12-26T06:20 | dd010dcf92 | 2026-12-26T09:07 | evet | evet |
| Phi-4-mini-instruct_hu_harmony_ters | `dd010dcf92` | 0 | 2026-12-26T06:12 | dd010dcf92 | 2026-12-26T08:48 | evet | evet |
| Phi-4-mini-instruct_tr_harmony_ters | `dd010dcf92` | 0 | 2026-12-26T06:04 | dd010dcf92 | 2026-12-26T08:27 | evet | evet |
| SmolLM2-360M_en_number_ters | `8da1ba1abd` | 0 | 2026-12-25T17:51, 2026-12-25T19:50 | 3ce02ba8d0 | 2026-12-25T21:13 | evet | evet |
| SmolLM2-360M_hu_harmony_ters | `8da1ba1abd` | 0 | 2026-12-25T17:47, 2026-12-25T20:04 | 6497782401 | 2026-12-25T21:28 | evet | evet |
| SmolLM2-360M_tr_harmony_ters | `8da1ba1abd` | 0 | 2026-12-25T17:42, 2026-12-25T20:11 | 6497782401, 7bae61fee5 | 2026-12-25T21:33, 2026-12-25T21:46 | evet | evet |
| gpt2-finnish_en_number_ters | `8da1ba1abd` | 0 | 2026-12-25T17:30, 2026-12-25T20:13 | 0ec701a432 | 2026-12-25T21:50 | evet | evet |
| gpt2-finnish_fi_harmony_ters | `8da1ba1abd` | 0 | 2026-12-25T17:28, 2026-12-25T20:15 | 0ec701a432 | 2026-12-25T21:52 | evet | evet |
| gpt2-large_en_number_ters | `dd010dcf92` | 0 | 2026-12-26T05:56 | dd010dcf92 | 2026-12-26T08:09 | evet | evet |
| gpt2-small-spanish_es_gender_ters | `8da1ba1abd` | 0 | 2026-12-25T17:35, 2026-12-25T20:16 | 0ec701a432 | 2026-12-25T21:55 | evet | evet |
| gpt2_en_number_ters | `8da1ba1abd` | 0 | 2026-12-25T17:27, 2026-12-25T20:18 | 0ec701a432 | 2026-12-25T21:57 | evet | evet |
| text-generation-news-gpt2-small-hungarian_hu_harmony_ters | `8da1ba1abd` | 0 | 2026-12-25T17:31, 2026-12-25T20:19 | 0ec701a432 | 2026-12-25T22:00 | evet | evet |
| turkish-gpt2-large_en_number_ters | `dd010dcf92` | 0 | 2026-12-26T05:50 | dd010dcf92 | 2026-12-26T07:59 | evet | evet |
| turkish-gpt2-large_hu_harmony_ters | `dd010dcf92` | 0 | 2026-12-26T05:41 | dd010dcf92 | 2026-12-26T07:42 | evet | evet |
| turkish-gpt2-large_tr_harmony_ters | `dd010dcf92` | 0 | 2026-12-26T05:31 | dd010dcf92 | 2026-12-26T07:23 | evet | evet |
| turkish-gpt2-medium_en_number_ters | `8da1ba1abd` | 0 | 2026-12-25T18:06, 2026-12-25T20:24 | 0ec701a432 | 2026-12-25T22:13 | evet | evet |
| turkish-gpt2-medium_hu_harmony_ters | `8da1ba1abd` | 0 | 2026-12-25T18:03, 2026-12-25T20:29 | 0ec701a432 | 2026-12-25T22:24 | evet | evet |
| turkish-gpt2-medium_tr_harmony_ters | `8da1ba1abd` | 0 | 2026-12-25T17:58, 2026-12-25T20:32 | 0ec701a432 | 2026-12-25T22:32 | evet | evet |

## 4. Sonuç, sonradan değişen çözümleme koduna bağlı mı?

Kilitli sınama, her kilit sürümündeki `analysis/doz.py` ile ve bugünkü kodla ayrı ayrı hesaplandı. Karşılaştırılan: bütün hata ölçüleri, uyarı tabloları ve grup grup satırlar.

| Kilit sürümündeki kod | Öngörü | Hücre | Grup | Karşılaştırılan sayı | Farklı | En büyük fark |
|---|---|---|---|---|---|---|
| `8da1ba1abd` | `lora1@0.5` | 21 | 128 | 1169 | 0 | 0 |
| `8da1ba1abd` | `prova@0.75` | 20 | 126 | 1153 | 0 | 0 |
| `dd010dcf92` | `lora1@0.5` | 21 | 128 | 1197 | 0 | 0 |
| `dd010dcf92` | `prova@0.75` | 20 | 126 | 1181 | 0 | 0 |

Eski koda uygulanan tek satırlık düzeltme (bütünlük satırı, üyesi olmayan (boş) grupta çöküyordu; öngörü ve hata hesabına dokunmaz):

```
- both = [(Z[k], Z[k[6:]]) for k in Z if k.startswith("prova|") and k[6:] in Z]
+ both = [(Z[k], Z[k[6:]]) for k in Z if k.startswith("prova|") and k[6:] in Z and Z[k].size and Z[k].shape == Z[k[6:]].shape]
```
