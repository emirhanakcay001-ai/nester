# Aracın sınaması

Bu klasör, NEŞTER aracının ikinci sürümünün ön kayıtlı sınamasını tutar. Projenin ilk doğrulayıcı deneyi (`../README.md`) bitmişti; bu ayrı bir sorudur ve onun hükümlerini değiştirmez.

**Durum:** tamamlandı (29 Aralık 2026). Sekiz hipotezin yedisi doğrulandı, biri (A3: öngörünün aralıkları) doğrulanmadı. Hükümler: `../../results/tool-evaluation/karar.md`; ayrıntılı not: `../../docs/research/K14_tool_evaluation.md`; sade anlatım: `../../guide/overview.md`, bölüm 10.

## Soru

Araç, hiç görmediği modellerde (1) bir düzeltmenin sonucunu düzeltmeden önce söyleyebiliyor mu, (2) gerçek bir hatayı başka bir şeyi bozmadan onarabiliyor mu, istenmeyen yayılmayı önleyebiliyor mu, (3) bunu denemekten ne kadar az enerjiyle yapıyor?

## Dosyalar

| Dosya | Ne |
|---|---|
| [`on_kayit.md`](on_kayit.md) | Sorular, modeller, hücre seçim kuralı, hipotezler, eşikler, duyarlılık sayımları, dışlama kuralları |
| `arac_sinamasi.toml` | Hücrelerin listesi; seçim kuralı yazdı, elle değişmedi |
| `kilit.json` | Kilit: 41 dosyanın SHA-256 özeti ve kelimeleri belirleyecek kura turunun numarası |
| `kilit.tsq`, `kilit.tsr` | Bağımsız zaman damgası (RFC 3161, DigiCert): sunucuya yalnız kilit dosyasının özeti gitti |
| `kura.json` | Kilitten sonra yayımlanan açık rastgele değer (drand) ve ondan üretilen kelime tohumu |
| `kilitli_kod.zip` | Sınanan kodun, ayarların ve ön kaydın kopyası (41 dosya; özetleri kilitle aynı). Araç sonradan düzeltilse de sınanan hâli buradan denetlenir |
| [`sapmalar.md`](sapmalar.md) | Kilitten sonra fark edilenler ve yapılanlar |
| `../../results/tool-evaluation/` | Kayıtlar, hükümler (`karar.md`), bağımsız yeniden hesap (`capraz_denetim.md`), görseller |

## Nasıl yürüdü

Saatler Türkiye saatidir; gün yazılmayanlar 29 Aralık 2026.

| Ne zaman | Ne oldu |
|---|---|
| 28 Aralık 23:28–23:35 ve 00:22–00:31 | Aday modellerin teşhisi: 22 modelde hangi kural biliniyor, hangi biçimde yanlış yapılıyor (eğitim yok; `../../results/dev/k13_diagnosis/teshis.md`) |
| 00:29–01:01 | Ekran kartında prova, geliştirme modelleriyle (`../../results/dev/k14_rehearsal_gpu/`). Büyük modellerin karta sığıp sığmadığına aynı boyda **rastgele** ağırlıklarla baktım; sınama modellerinin gerçek ağırlıklarına hiçbir düzeltme yapılmadı |
| 01:02 | Belge, ayarlar, kod, öngörü tablosu ve hüküm betiği kilitlendi; damga alındı (22:02:06 UTC) |
| 01:04–01:18 | Büyük kart arandı (L4, A100, G4, H100); hiçbiri verilmedi |
| 01:12 | Kura turu 6768831 yayımlandı (22:12:30 UTC); kör kelimelerin tohumu üretildi |
| 01:23 | Sınama bir T4 kartında başladı; makinedeki 38 kilitli dosyanın özeti kilitle karşılaştırıldı, fark yok |
| 07:15 | 18 komuttan 17'si temiz bitti (84 / 89 hücre). TinyLlama'nın ilk hücresi 16 bitte taştı ve ön kayıttaki kuralla kendiliğinden bfloat16'da baştan koştu. Qwen3.5 eğitimin içinde taştı; koşucu bunu taşma saymadığı için beş hücresi yarım kaldı |
| 07:16 | Bu durumu, hükümlere bakmadan yazdım ([`sapmalar.md`](sapmalar.md), Not 2); Qwen3.5'in beş hücresi kilitli kodla, bfloat16'da yeniden sıraya kondu |
| 07:24–08:24 | Qwen3.5'in beş hücresi bfloat16'da koştu; 89 / 89 hücre tamam, makine kapandı |
| 08:25 | Kilit denetimi geçti; hükümleri kilitli betik verdi. Aynı 120 sayı ham puanlardan bağımsız bir kodla yeniden hesaplandı, fark yok (`../../results/tool-evaluation/capraz_denetim.md`) |
| 08:27 | Araçta iki düzeltme (sürüm 2.0.1); sınanan kod arşive kondu ([`sapmalar.md`](sapmalar.md), Not 3) |

## Kendin denetle

Kilit bugünkü dosyalarla tutuyor mu, damga geçerli mi, bütün kayıtlar kör tohumla ve doğru sırayla mı üretilmiş (önce öngörü, sonra karar, sonra düzeltme)?

```bash
.venv/bin/python tools/arac_denetim.py
```

Damgayı araçsız, yalnız `openssl` ile denetlemek için:

```bash
openssl ts -verify -data preregistration/tool/kilit.json -in preregistration/tool/kilit.tsr -CAfile /etc/ssl/cert.pem
```

Hükümleri kayıtlardan yeniden hesaplamak (kilitli betik) ve aynı sayıları ham puanlardan, ayrı bir kodla bulmak:

```bash
.venv/bin/python analysis/arac_karar.py results/tool-evaluation
```

```bash
.venv/bin/python analysis/arac_capraz.py results/tool-evaluation
```
