# Kilit kaydı

Betik: `tools/kilit_kaydi.py`; sayfa elle düzenlenmez. Ön kaydı, ayarları ve deney kodunu sonuçlardan önce bir git etiketiyle kilitledim. Bu kayıt, o geçmişten alınmış özettir: klasör, sürüm geçmişi olmadan da kendi içinde denetlenebilsin diye tutulur.

- **Kilit:** `on-kayit-1` = `96832a6e7815c08b0694037faf83fa408a353f60` (27.12.2026 17:00:12, Türkiye saati)
- **Kura:** drand açık rastgelelik ağı, ana zincir, tur 6765006 (yayın anı 2026-12-27T14:20:00Z, kilitten sonra); değer `0e7f146a0142bcc264cb10ff879fc89372b7f6c760dbb40287cd20f1222b9063`
- **Kör kelimelerin tohumu:** `282f708cefebcafecb64e638c31d99af9281e0e283ff5484223566779d2aae49`
- **Deney kodunun kilit anındaki özeti:** `47f1bc9bd64fea14` (her sonuç kaydının bildiriminde yazılıdır)

## Adımların sırası

| Adım | Sürüm | Kaydedildiği an (Türkiye saati) | GitHub'a gönderildiği an (UTC) |
|---|---|---|---|
| K2: öngörüler, sınama sonuçları gelmeden önce kaydedildi | `180fdfb225` | 24.12.2026 00:25:21 | 2026-12-23T21:25:23Z |
| K7: iki birincil öngörü sabitlendi (seçim kaydı) | `454bcac622` | 25.12.2026 22:26:02 | 2026-12-25T20:36:27Z |
| K7, kilit 1: görülmemiş küçük modellerin öngörüleri kaydedildi | `8da1ba1abd` | 25.12.2026 23:35:31 | 2026-12-25T20:36:27Z |
| K7, kilit 2: görülmemiş büyük modellerin öngörüleri kaydedildi | `dd010dcf92` | 26.12.2026 09:40:00 | 2026-12-26T06:40:13Z |
| K7: 16 bit denetiminin okuma kuralı yazıldı | `0a263704b2` | 26.12.2026 13:24:29 | 2026-12-26T10:24:30Z |
| K7: Phi-4-mini 32 bit denetiminin okuma kuralı yazıldı | `e4e998cc35` | 26.12.2026 14:40:55 | 2026-12-26T11:40:56Z |
| K9: tasarım ve okuma kuralı yazıldı | `00731f2fb6` | 26.12.2026 20:19:27 | 2026-12-26T17:19:29Z |
| K9: ham hücreler, tablo üretilmeden önce kaydedildi | `df0086e87d` | 27.12.2026 03:19:13 | 2026-12-27T00:19:49Z |
| Ön kayıt, ayarlar ve deney kodu kilitlendi | `96832a6e78` | 27.12.2026 17:00:12 | 2026-12-27T14:00:13Z |
| Kura değeri ayar dosyasına yazıldı | `792f301bf0` | 27.12.2026 17:26:00 | 2026-12-27T14:26:01Z |
| Başka bir kart gerekirse uygulanacak denetim kuralı yazıldı | `cf55aa8c8d` | 27.12.2026 22:49:36 | 2026-12-27T19:49:38Z |
| Karar kuralı benzetimle sınandı | `a2e332ff16` | 28.12.2026 02:01:31 | 2026-12-27T23:01:32Z |
| Sapma 1 (ekran kartı) yazıldı | `9ab473ad03` | 28.12.2026 02:43:39 | 2026-12-27T23:43:50Z |
| Asıl deneyin öngörüleri, düzeltmelerden önce kaydedildi | `25ff952903` | 28.12.2026 03:48:52 | 2026-12-28T00:49:17Z |
| Asıl deneyin ham kayıtları, çözümlemeden önce kaydedildi | `d21cd83b68` | 28.12.2026 06:00:20 | 2026-12-28T03:01:09Z |
| Çözümleme zinciri ve hükümler | `03c5478c0a` | 28.12.2026 06:03:11 | 2026-12-28T03:03:16Z |
| K12, ilk tarif: tasarım ve okuma kuralı yazıldı | `8359bc676c` | 28.12.2026 08:07:33 | 2026-12-28T05:07:34Z |
| K12, ikinci tarif: hücreleri koşmadan önce yazıldı | `54f98fb91e` | 28.12.2026 09:44:36 | 2026-12-28T06:44:52Z |

Çalışma notlarında anılan sürümlerin hepsi bu tablodadır.

Öngörü dizileri: 36 hücre, 16.271 dizi, 17.965.049 sayı. Bugünkü dosyalarda hepsi, düzeltmelerden önce kaydedildiği hâliyle bit bit aynıdır.

## Kilitli dosyaların bugünkü durumu

Kilitlenen 36 dosyanın 6 tanesi bayt bayt aynıdır. Deney bittikten sonra belgeleri ve kodun açıklamalarını gözden geçirdim; 20 dosyada yalnız yorum ve belge dizgisi, 8 dosyada yalnız metin değişti. Bu dosyaların işlemleri, sayıları ve akışı kilit anındakiyle aynıdır; betik bunu sözdizimi ağacını karşılaştırarak gösterir.

| Dosya | Durum | Kilit anındaki SHA-256 özetinin başı |
|---|---|---|
| `analysis/doz.py` | deney sonrası düzeltme (kilitli sürüm arşivde) | `355a77d4283d1c09` |
| `analysis/k9_tablo.py` | yalnız metin | `07c03cd26a3f065c` |
| `analysis/on_kayit_karar.py` | deney sonrası düzeltme (kilitli sürüm arşivde) | `0bb4dc171c53d2d0` |
| `analysis/radar.py` | yalnız yorum ve belge dizgisi | `75dd76e211875e95` |
| `tools/resmi_deney.py` | yalnız metin | `856d805b20ce197f` |
| `data/bench/sentiment_en.json` | aynı | `56165337aa50b3c5` |
| `data/neutral/en.json` | aynı | `72283f3ab22e7999` |
| `data/neutral/es.json` | aynı | `b3ca216617bd4a12` |
| `data/neutral/fi.json` | aynı | `ed038429352e4c4f` |
| `data/neutral/hu.json` | aynı | `dde30981a6e47af1` |
| `data/neutral/tr.json` | aynı | `80a8d7cd5275f8d7` |
| `experiments/k3_harita.py` | yalnız metin | `c42235168e2a86fb` |
| `experiments/k7_doz.py` | yalnız metin | `2f531321d388e559` |
| `nester/__init__.py` | yalnız yorum ve belge dizgisi | `2376dd57de21fe3d` |
| `nester/baselines.py` | yalnız yorum ve belge dizgisi | `03c5d84dcd91b654` |
| `nester/bench/__init__.py` | yalnız yorum ve belge dizgisi | `4364716eab865c6e` |
| `nester/bench/editors.py` | yalnız yorum ve belge dizgisi | `215adaf6ea49d683` |
| `nester/bench/measure.py` | yalnız yorum ve belge dizgisi | `7ebb9f6852203bec` |
| `nester/bench/report.py` | yalnız metin | `0646d7b1bc6b4754` |
| `nester/bench/run.py` | yalnız yorum ve belge dizgisi | `2da7bf1f77511381` |
| `nester/bench/tasks.py` | yalnız yorum ve belge dizgisi | `54551d881988197d` |
| `nester/bench/tokens.py` | yalnız yorum ve belge dizgisi | `a4b9235aa132a1fa` |
| `nester/data.py` | yalnız yorum ve belge dizgisi | `5decbd1dcb3b69ac` |
| `nester/energy.py` | yalnız yorum ve belge dizgisi | `73a2d5a586e99c6d` |
| `nester/geometry.py` | yalnız yorum ve belge dizgisi | `9cbd9d91adb9ce51` |
| `nester/lexicon.py` | yalnız yorum ve belge dizgisi | `f9196fda4f81ffea` |
| `nester/manifest.py` | yalnız yorum ve belge dizgisi | `9d414277caed9ddc` |
| `nester/model.py` | yalnız yorum ve belge dizgisi | `e795338a7c9e6cd4` |
| `nester/phonology.py` | yalnız yorum ve belge dizgisi | `fd494144b4396bbb` |
| `nester/prng.py` | yalnız yorum ve belge dizgisi | `fc47e6178ae29bce` |
| `nester/rules.py` | yalnız yorum ve belge dizgisi | `36216211fc03078b` |
| `nester/stats.py` | yalnız yorum ve belge dizgisi | `12925ac3922b6c59` |
| `nester/text.py` | yalnız yorum ve belge dizgisi | `cfd1064e6c2c938b` |
| `pyproject.toml` | yalnız metin | `25ecb44ea78a74cd` |
| `preregistration/on_kayit.md` | yalnız metin | `970e4c969ffd0cff` |
| `preregistration/resmi_deney.toml` | yalnız metin | `cf9e7005d534f88d` |

### Deney sonrası düzeltmeler

`preregistration/locked-analysis.zip` içinde kilit anındaki iki betiği sakladım. Denetim, özgün dosyaları ön kayıttaki özetlerle, çalışan dosyaları da aşağıdaki özetlerle karşılaştırıyor.

- `analysis/doz.py` sabit dizilerde tanımsız kalan sıra uyumunu ve belirleme katsayısını hesaplamıyor. Aynı ondalık sayının tekrarında bile standart sapma yuvarlama nedeniyle sıfırdan büyük çıkabiliyordu.
- `analysis/on_kayit_karar.py` karşılaştırma tablosunu okuduktan sonra CSV dosyasını kapatıyor. Karar kuralları aynı.

| Çalışan sürüm | SHA-256 |
|---|---|
| `analysis/doz.py` | `318d6637852ee3b198e10b0312accfc3b837011cb4d7506567cef5a167d8c817` |
| `analysis/on_kayit_karar.py` | `8bc00d59a2f2ee209559d21476c0ef3db8516226a9eed9af0c4ff2f0f80292d5` |

Ön kayıtta yalnız 3. ve 124. satır düzenlendi (belgenin nasıl hazırlandığını anlatan satır ve sınırlılıklar maddesinin son cümlesi); hipotezler, eşikler, kurallar ve ayarlar dahil diğer bütün satırlar aynıdır. Ayar dosyasında kura değeri dolduruldu. Klasörler taşındıktan sonra yalnız ön kayıt yolu eski konumuna eşlenerek karşılaştırılıyor. Diğer alanlarda açıklama satırları ve paketin tek cümlelik tanımı (`pyproject.toml`) bu karşılaştırmada sayılmaz.

**Sınırlılık.** Bu kayıt, sürüm geçmişinin özetidir ve onun yerine geçen bağımsız bir kanıt değildir: sıranın kendisini yalnız bu klasördeki kayıtlar anlatır.
