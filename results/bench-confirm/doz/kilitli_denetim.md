# Kilitli sınamanın bütünlük denetimi (doğrulayıcı koşu)

Betik: `analysis/kilit_denetim.py`. Öngörülerin, düzeltmelerden önce kaydedildiği sürüm(ler): `25ff952903` (2026-12-28T03:48:52+03:00).

**Sonuç: bütün denetimler geçti.**

## 1. Öngörü dizileri kilit sürümündekiyle birebir aynı mı?

15 dosya, 7.286 dizi, 8.371.452 sayı: evet.

| Dosya | Kilit sürümü | O sürümdeki dizi | Birebir aynı | Farklı | Eksik | Sonradan eklenen dizi (yol) |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B_en_number_ters.npz | `25ff952903` | 546 | 546 | 0 | 0 | 780 |
| Qwen2.5-0.5B_es_gender_ters.npz | `25ff952903` | 564 | 564 | 0 | 0 | 720 |
| Qwen2.5-0.5B_es_number_ters.npz | `25ff952903` | 492 | 492 | 0 | 0 | 720 |
| Qwen2.5-1.5B_en_number_ters.npz | `25ff952903` | 572 | 572 | 0 | 0 | 780 |
| Qwen2.5-1.5B_es_gender_ters.npz | `25ff952903` | 564 | 564 | 0 | 0 | 720 |
| Qwen2.5-1.5B_es_number_ters.npz | `25ff952903` | 564 | 564 | 0 | 0 | 720 |
| Qwen2.5-1.5B_hu_harmony_ters.npz | `25ff952903` | 528 | 528 | 0 | 0 | 720 |
| Qwen2.5-1.5B_tr_harmony_ters.npz | `25ff952903` | 540 | 540 | 0 | 0 | 720 |
| Qwen3-4B-Base_en_number_ters.npz | `25ff952903` | 546 | 546 | 0 | 0 | 780 |
| Qwen3-4B-Base_es_gender_ters.npz | `25ff952903` | 552 | 552 | 0 | 0 | 720 |
| Qwen3-4B-Base_es_number_ters.npz | `25ff952903` | 492 | 492 | 0 | 0 | 720 |
| gpt2-medium_en_number_ters.npz | `25ff952903` | 208 | 208 | 0 | 0 | 240 |
| salamandra-2b_en_number_ters.npz | `25ff952903` | 380 | 380 | 0 | 0 | 600 |
| salamandra-2b_es_gender_ters.npz | `25ff952903` | 369 | 369 | 0 | 0 | 540 |
| salamandra-2b_es_number_ters.npz | `25ff952903` | 369 | 369 | 0 | 0 | 540 |

## 2. Dondurulmuş dosyalar ilk sürümdekiyle aynı mı? evet

| Dosya | O sürümde var mıydı | Bugün birebir aynı mı |
|---|---|---|
| doz_ayar.json | evet | evet |
| doz_secim.json | evet | evet |

## 3. Yollar kilitten sonra mı koştu?

15 / 15 hücrede yol var. Yolu olan her hücrede: kilit sürümündeki dosyada hiç yol dizisi yok ve sürüm zinciri sırayı bozmuyor: evet. Sürüm zinciri 15 hücrede biliniyor (yol, geçmişinde kilidi taşıyan bir sürümle koştu); 'bilinmiyor' yazan evrelerin bildiriminde sürüm yok. Sıra saatle değil, dosyaların içeriği ve sürüm zinciriyle sınanır.

| Hücre | Kilit sürümü | Kilitteki dosyada yol dizisi | Öngörü evreleri bitti (UTC) | Yolun koştuğu sürüm | Yol bitti (UTC) | Zincir: yol kilitten sonra | Zincir: öngörü kilitten önce |
|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B_en_number_ters | `25ff952903` | 0 | 2026-12-27T23:55 | 25ff952903 | 2026-12-28T01:02 | evet | evet |
| Qwen2.5-0.5B_es_gender_ters | `25ff952903` | 0 | 2026-12-27T23:58 | 25ff952903 | 2026-12-28T01:11 | evet | evet |
| Qwen2.5-0.5B_es_number_ters | `25ff952903` | 0 | 2026-12-27T23:57 | 25ff952903 | 2026-12-28T01:02 | evet | evet |
| Qwen2.5-1.5B_en_number_ters | `25ff952903` | 0 | 2026-12-28T00:03 | 25ff952903 | 2026-12-28T01:17 | evet | evet |
| Qwen2.5-1.5B_es_gender_ters | `25ff952903` | 0 | 2026-12-28T00:06 | 25ff952903 | 2026-12-28T01:34 | evet | evet |
| Qwen2.5-1.5B_es_number_ters | `25ff952903` | 0 | 2026-12-28T00:05 | 25ff952903 | 2026-12-28T01:27 | evet | evet |
| Qwen2.5-1.5B_hu_harmony_ters | `25ff952903` | 0 | 2026-12-28T00:12 | 25ff952903 | 2026-12-28T01:47 | evet | evet |
| Qwen2.5-1.5B_tr_harmony_ters | `25ff952903` | 0 | 2026-12-28T00:11 | 25ff952903 | 2026-12-28T01:43 | evet | evet |
| Qwen3-4B-Base_en_number_ters | `25ff952903` | 0 | 2026-12-28T00:32 | 20dc0128b7 | 2026-12-28T02:27 | evet | evet |
| Qwen3-4B-Base_es_gender_ters | `25ff952903` | 0 | 2026-12-28T00:45 | 20dc0128b7 | 2026-12-28T02:56 | evet | evet |
| Qwen3-4B-Base_es_number_ters | `25ff952903` | 0 | 2026-12-28T00:38 | 20dc0128b7 | 2026-12-28T02:42 | evet | evet |
| gpt2-medium_en_number_ters | `25ff952903` | 0 | 2026-12-28T00:09 | 25ff952903 | 2026-12-28T01:41 | evet | evet |
| salamandra-2b_en_number_ters | `25ff952903` | 0 | 2026-12-28T00:20 | 20dc0128b7 | 2026-12-28T02:05 | evet | evet |
| salamandra-2b_es_gender_ters | `25ff952903` | 0 | 2026-12-28T00:23 | 20dc0128b7 | 2026-12-28T02:11 | evet | evet |
| salamandra-2b_es_number_ters | `25ff952903` | 0 | 2026-12-28T00:20 | 20dc0128b7 | 2026-12-28T02:04 | evet | evet |

## 4. Sonuç, sonradan değişen çözümleme koduna bağlı mı?

Kilitli sınama, her kilit sürümündeki `analysis/doz.py` ile ve bugünkü kodla ayrı ayrı hesaplandı. Karşılaştırılan: bütün hata ölçüleri, uyarı tabloları ve grup grup satırlar.

| Kilit sürümündeki kod | Öngörü | Hücre | Grup | Karşılaştırılan sayı | Farklı | En büyük fark |
|---|---|---|---|---|---|---|
| `25ff952903` | `lora1@0.5` | 15 | 113 | 1077 | 0 | 0 |
| `25ff952903` | `prova@0.75` | 15 | 113 | 1077 | 0 | 0 |
