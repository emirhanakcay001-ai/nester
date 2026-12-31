# Kart denetimi: ön kayıttaki A100 (40 GB) ile NVIDIA A100-SXM4-80GB

Betik: `araclar/kart_denetimi.py`. Denetim asıl deneyden önce, geliştirme hücreleriyle yapıldı. Uygulanan kural, `resmi/sapmalar.md` içindeki "Koşullu plan" bölümünde, sonuç görülmeden yazılmıştı. Asıl deneyin modellerine ve kör sınama kelimelerine dokunulmadı.

- An (UTC): 2026-12-27T23:42:01+00:00 · yeni kartın kayıtlardaki adı: NVIDIA A100-SXM4-80GB · A100 kayıtları: `results/dev/k9_kural_dil` · yeni kayıtlar: `results/dev/k10_kart_denetimi_a100_80gb`
- **Karar: GEÇTİ: bu iki hücrede kartın türü sonucu tohum farkından fazla oynatmadı; asıl deney bu kartta koşulabilir (sapma koşudan önce yazılarak).**

## Karşılaştırma geçerli mi?

| Ölçüt | Sonuç | Ayrıntı |
|---|---|---|
| Qwen3-0.6B-Base_en_number_ters: aynı koşullarla ve eksiksiz koştu | evet | tohumlar 0, 1, 2; kod özeti 47f1bc9bd64fea14 (A100: 47f1bc9bd64fea14); duyarlık 32; belirli kip evet; kelime tohumu bench-v1; kart NVIDIA A100-SXM4-80GB (A100 kaydında: NVIDIA A100-SXM4-40GB) |
| mGPT_en_number_ters: aynı koşullarla ve eksiksiz koştu | evet | tohumlar 0, 1, 2; kod özeti 47f1bc9bd64fea14 (A100: 47f1bc9bd64fea14); duyarlık 32; belirli kip evet; kelime tohumu bench-v1; kart NVIDIA A100-SXM4-80GB (A100 kaydında: NVIDIA A100-SXM4-40GB) |

## Önceden yazılmış kuralın koşulları

| Koşul | Sağlandı mı | Sayılar (A100 / yeni kart ya da fark) |
|---|---|---|
| 2. örüntü (a, b, c′) iki hücrede de yineleniyor | evet | Qwen3-0.6B-Base · en_number · be_present: evet (a: evet, b: evet, c: evet, c′: evet); mGPT · en_number · be_present: evet (a: evet, b: evet, c: evet, c′: evet) |
| 3. üye grupların iki kart arasındaki ortalama mutlak farkı en kötü anda ve sonda en çok 2,30 puan | evet | Qwen3-0.6B-Base · en_number · be_present: en kötü an 0,00, son 0,00; mGPT · en_number · be_present: en kötü an 0,00, son 0,00 |
| 4. öngörü hatası iki kart arasında 2,30 puandan az ayrışıyor | evet | lora1@0.5 · Qwen3-0.6B-Base · en_number · be_present: 5,34 / 5,34; lora1@0.5 · mGPT · en_number · be_present: 8,74 / 8,74; prova@0.75 · Qwen3-0.6B-Base · en_number · be_present: 4,90 / 4,90; prova@0.75 · mGPT · en_number · be_present: 8,67 / 8,67 |

## 1. Ham puanların en büyük farkı (eşik yok; bilgi içindir)

- özgün model: 40.744 sayı, en büyük mutlak fark 0
- tek adımlık ön izleme: 977.856 sayı, en büyük mutlak fark 0
- düzeltmenin yolu (kısa prova dahil): 2.444.640 sayı, en büyük mutlak fark 0
- gradyan ışını: 203.720 sayı, en büyük mutlak fark 0

**Sınırlılık.** Denetim iki hücre, iki model ailesi ve geliştirme kelimeleriyle yapıldı; yeni kartın asıl deneyin modellerindeki etkisini doğrudan ölçmez. Ayrıntılı tablolar aynı klasördeki `tarif_karsilastirma.md` dosyasındadır.
