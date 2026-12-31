# K1: ilk keşif notları (23 Aralık 2026; son ek 24 Aralık)

Sayıların hepsi `results/bench-dev/kesif.json` dosyasından gelir (`python analysis/explore.py results/bench-dev`) ve geliştirme koşularındandır.

## Elenen açıklama: "çıkışta benzerlik yüksekse koruma zayıf olur"

| Hücreler | n | Spearman | p |
|---|---|---|---|
| Hepsi | 14 | −0,57 | 0,032 |
| Yalnız GPT-2 ailesi | 6 | +0,54 | 0,27 |
| Yalnız diğer modeller | 8 | +0,07 | 0,87 |

Bütün hücrelerde görülen ilişki, aileler ayrılınca kayboluyor. En sade okuma: farkı benzerlik değil, model ailesi (ya da onunla birlikte değişen bir şey: tek dilli olması, eğitim verisi, yaşı) yaratıyor. Bu veriyle ikisi ayrılamaz, çünkü Türkçedeki GPT-2'ler hem GPT-2 hem tek dilli.

**Ayırmak için** başka dillerde tek dilli GPT-2 modellerini (Macarca, İspanyolca) aynı takımdan geçirdim; sonuç K2 notunun sonunda ("aile mi, dil mi?").

## Yeni gözlem: korumayı kimin taşıdığı biçime bağlı (İngilizce)

is/are ters öğretilirken 16 koruma örneği tek bir biçimden alındığında, **diğer** kardeşlere taşan koruma (plaseboya göre J farkı):

| Model (tohum) | have/has | seem/seems | was/were | do/does | need/needs |
|---|---|---|---|---|---|
| OLMo-2-1B (5) | **+1,08** | +0,42 | +0,23 | +0,09 | +0,03 |
| Qwen3-0.6B (5) | **+0,68** | +0,28 | +0,02 | +0,04 | +0,01 |
| SmolLM2-360M (5) | **+0,77** | +0,26 | +0,02 | +0,02 | +0,01 |
| gpt2-large (5) | **+0,42** | +0,13 | +0,00 | +0,03 | +0,01 |
| gpt2 (5) | **+0,16** | +0,04 | +0,02 | +0,03 | +0,01 |

Beş modelin beşinde sıra aynı başlıyor: önce have/has, sonra seem/seems. Türkçe ve Macarcada böyle ortak bir "taşıyıcı" görünmüyor (karşılaştırılabilir model az). Duygu görevinde Qwen3-0.6B ve SmolLM2-360M'de great/terrible önde, OLMo'da değil.

**Uyarılar.** (1) Bu düzeni veriye baktıktan sonra fark ettim. (2) Beş model aynı beş fiili kullandığı için bunlar beş bağımsız kanıt değildir. (3) Nedeni bilinmiyor. "Koruma, dokunulan biçime çıkışta kendisinden daha uzak olan kardeşlere taşar" açıklamasını denedim: 13 hücrenin 10'unda yön doğru, ama İngilizce dışında tutarsız; açıklama sayılmaz.

**Önceden yazılan beklenti.** Bunu yazdığımda SmolLM2-1.7B, Qwen3-1.7B ve Qwen3-4B'nin İngilizce koruma koşuları henüz yapılmamıştı. Düzen gerçekse bu üç modelde de en çok taşıyan have/has olmalıydı.

**İlk sınama (24 Aralık, 00.20).** SmolLM2-1.7B (4 eşleşmiş tohum): have/has +0,54 · seem/seems +0,18 · do +0,01 · need +0,01 · was/were +0,00. Sıra beklendiği gibi.

**İkinci ve üçüncü sınama (24 Aralık, 23.30; beşer tohum).** Qwen3-1.7B: have/has +0,77 · seem +0,20 · do +0,11 · was/were +0,05 · need +0,02. mGPT (listede yoktu; bağımsız bir model): have/has +0,39 · was/were +0,26 · seem +0,14 · do +0,07 · need +0,05. En çok taşıyan yine have/has; böylece sekiz İngilizce modelin sekizinde aynı. mGPT'de ikinci sıra farklı (was/were). Qwen3-4B'yi koşmadım; doğrulayıcı deney için görülmemiş bıraktım. Uyarı yerinde: modeller aynı beş fiili kullanıyor; neden hâlâ bilinmiyor.

## Uydurma kelimede dönen kural, gerçek kelimede daha az dönüyor (23 Aralık, 23.15)

Korumasız düzeltmeden sonra, hiç dokunulmayan kardeş biçimler. Kaynak: `kesif.json` → `novel_vs_real`.

| Model · görev | Uydurma kelimede yanlış, önce → sonra (%) | Gerçek kelimede dönen (%) |
|---|---|---|
| İngilizce, 5 model (OLMo-2-1B, Qwen3-0.6B, SmolLM2-360M, gpt2, gpt2-large) | 1–2 → 99–100 | 53–85 |
| Türkçe, 3 tek dilli GPT-2 | 15–18 → 98–99 | **9–13** |
| Türkçe, Qwen3-0.6B | 11 → 75 | 14 |
| Macarca, Qwen3-0.6B | 1 → 66 | 30 |

**Uyarılar.** (1) Gerçek kelime sayısı az (24–48) ve tohumlar aynı kelimeleri kullanıyor. (2) İngilizcede kural kelimeler arasında, Türkçe ve Macarcada kelimenin içinde; fark dilden de bundan da gelebilir. (3) Eğitim yalnız uydurma kelimelerle yapıldı; "tanıdık kelime korunuyor" ile "eğitime benzemeyen kelime korunuyor" henüz ayrılmadı. (4) Yüzde, J'den gelir: 50·(1 − J). Gerçek kelimedeki pay yalnız özgün modelin doğru bildikleri üzerindendir; iki sütun birebir aynı ölçü değildir.

Bu yüzden "kural bozuldu" demek yetmez: hangi kelimelerde bozulduğu da söylenmelidir.
