# K2: eğitimden önce öngörü ("radar") denemesi (24 Aralık 2026)

Sayılar `results/dev/k2_radar/karsilastirma.json` dosyasından gelir (`python analysis/radar.py karsilastir results/dev/k2_radar results/bench-dev`). Hepsi geliştirme koşusudur.

## Soru

Bir düzeltmenin nereye sızacağı ve hangi koruma örneğinin neyi koruyacağı, **eğitimden önce**, yalnız özgün modelden hesaplanabilir mi?

## Yöntem (kısaca)

Her davranış için "ağırlıklar hangi yöne oynarsa bu davranış değişir" vektörü (gradyan) hesaplanır: düzeltmenin kendisi, her biçimin okunması, her biçimin koruma örnekleri. Vektörlerin iç çarpımlarından tek formülle öngörü çıkar (`analysis/radar.py`, `moves`): düzeltme adımı koruma vektörleri yönünde kısılır, kalan adımın her biçimi ne kadar oynattığına bakılır. Koruma gücü için tek bir serbest sayı (λ) vardır.

**Yeni değildir.** Gradyan benzerliği ve teğet çekirdek bilinen araçlardır; koruma için gradyan izdüşümü de bilinir. Kaynak taramasında yöntemin bilinen bir yöntem olduğunu gördüm; en yakın çalışma arXiv:2612.28623 (`docs/07_references.md`, bölüm 0b; `R6_radar_review.md`).

## Sonuç (6 hücre; 5 tohumlu gerçek sonuçlarla karşılaştırma; λ = 10)

| Hücre | Taşma sırası | Kendi etkisi sırası | Radarın seçtiği koruyucu | Onun gerçek taşması | Rastgele seçimin ortalaması | En iyi seçim |
|---|---|---|---|---|---|---|
| Qwen3-0.6B · İngilizce | +0,87 | +0,90 | have | +0,68 | +0,20 | +0,68 |
| SmolLM2-360M · İngilizce | +0,72 | +0,70 | have | +0,77 | +0,21 | +0,77 |
| gpt2 · İngilizce | +0,51 | +0,70 | have | +0,16 | +0,05 | +0,16 |
| turkish-gpt2 · Türkçe | +0,31 | +1,00 | comitative | +0,05 | +0,04 | +0,05 |
| Qwen3-0.6B · Türkçe | +0,10 | +0,40 | comitative | +0,27 | +0,17 | +0,27 |
| Qwen3-0.6B · Macarca | +0,31 | – | dative | +0,18 | +0,24 | +0,36 |

"Sıra": öngörü ile gerçekleşen arasındaki hücre içi Spearman (taşma: 20 çift; kendi etkisi: 5 nokta; Macarcada 3 kardeş olduğu için hesaplanmadı).

- İngilizcede üç modelin üçünde de en çok taşıyan koruyucu (have/has) eğitimden önce doğru bulundu; was/were'in ne korunabildiği ne koruduğu da öngörüldü.
- Altı hücrenin beşinde radarın seçtiği koruyucu, gerçekte en çok taşıyan koruyucu çıktı; Macarcada yanlış seçti. Türkçe GPT-2'de farklar gürültü düzeyinde.
- **Tutmayan:** yayılmanın büyüklüğü. Radar bütün hücrelerde "kardeşler dokunulan biçimle birlikte oynar" diyor (göreli hareket 0,8–1,2); oysa Qwen'de Türkçe ve Macarca kardeşler yalnız kısmen döndü. 27 kardeşte Spearman +0,27, ortalama mutlak hata 0,23; "hep ortancayı söyle" 0,21. Yani yayılma tahmininde sabit tahminden iyi değil.

## Uyarılar

1. Formülü ve λ taramasını bu altı hücrenin sonuçlarını **bilerek** kurdum; bu bir sınama değil, ön denemedir.
2. Beş noktalık sıra korelasyonları çok belirsizdir.
3. İngilizce modeller aynı beş fiili kullanır; bağımsız üç kanıt değildir.
4. Doğrusal ilk adım yaklaşımıdır; 160 adımlık eğitimin tamamını temsil etmez.

## Önceden sabitlenen sınama

Aşağıdaki hücrelerin sınama takımı sonuçları, öngörüleri hesapladığımda **yoktu**: Qwen3-1.7B (İngilizce, Türkçe, Macarca), PULI-GPT-2 ve news-gpt2-small-hungarian (Macarca), gpt2-small-spanish ve Qwen3-0.6B (İspanyolca). Bu hücrelerin vektörlerini sonuçlar gelmeden hesaplayıp kaydettim. Sabitler: `edit` yönü, λ = 10 (`FIXED`), yukarıdaki tablonun aynı sütunları.

## Önceden sabitlenen sınamanın sonucu (24 Aralık 2026, 07.50)

Öngörüler 24 Aralık 00.25'te kaydedildi (sürüm `180fdfb`; `preregistration/kilit_kaydi.md`); yedi hücrenin sınama sonuçları 00.30–04.40 arasında geldi. Sayılar: `karsilastirma.json`.

**Önceden belirlenen ölçüyle (J birimi, λ = 10)**

| Hücre | Taşma sırası | Kayıtlı seçim | Gerçek taşması | Rastgele ortalaması | En iyi |
|---|---|---|---|---|---|
| Qwen3-1.7B · İngilizce | +0,85 | have | +0,77 | +0,23 | +0,77 |
| Qwen3-0.6B · İspanyolca | +0,55 | complete | +0,39 | +0,18 | +0,39 |
| news-gpt2-small · Macarca | +0,53 | dative | +0,17 | +0,09 | +0,22 |
| PULI-GPT-2 · Macarca | +0,44 | dative | +0,04 | +0,02 | +0,04 |
| Qwen3-1.7B · Macarca (3 kardeş) | −0,26 | dative | +0,25 | +0,17 | +0,25 |
| Qwen3-1.7B · Türkçe | −0,36 | equative | +0,07 | +0,13 | +0,21 |
| gpt2-small-spanish · İspanyolca | −0,26 | tall | −0,01 | +0,03 | +0,10 |

- **Tuttu:** İngilizcede görülmemiş modelde (Qwen3-1.7B) en çok taşıyan koruyucu yine doğru bulundu ve sıra korelasyonu yüksek. İspanyolcada Qwen'de seçim en iyi koruyucuydu. Macarca tek dilli iki modelde sıra orta düzeyde tuttu (PULI'de etkiler gürültü düzeyinde).
- **Tutmadı:** Qwen3-1.7B Türkçe (seçim yanlış, sıra ters), Qwen3-1.7B Macarca (üç kardeşle sıra anlamsız), İspanyolca GPT-2 (kayıtlı seçim "tall" yanlış). Not: İspanyolca GPT-2'de kayıtlı seçim dört kardeş üzerinden yapılmıştı; cetvel "low" biçimini eledikten sonra kalan üç kardeşle aynı formül "complete" der ve o doğrudur. İkisi de yazıldı; kayıtlı olan sayılır.
- Kayıtlı seçim yedi hücrenin dördünde en iyi koruyucuydu (ikisinde fark çok küçük), birinde ikinci, ikisinde yanlış.

**Sonradan eklenen ölçü (ρ birimi; sonuçlar görüldükten sonra eklendi, keşif sayılır)**

J, −1'de doyduğu için kardeşlerin ne kadar oynadığını gizliyor: dokunulan biçim ρ = −1,8 … −5,4'e kadar gidiyor (tam ters dönmenin 2–5 katı). Öngörünün doğal birimi ρ'daki göreli harekettir. Bu birimde koruma matrisinin bütün gözelerinde sıra korelasyonunun ortancası +0,65; 13 hücrenin 9'unda ≥ 0,6; dört İngilizce hücrede +0,86 … +0,90.

**Hâlâ tutmayan: yayılmanın büyüklüğü.** Radar kardeşlerin dokunulan biçimle neredeyse birlikte oynayacağını söylüyor (0,8–1,2); gerçekte oran 0,2–1,1 arasında (58 kardeş: Spearman +0,36; ortalama mutlak hata 0,31; sabit tahmin 0,19). Türkçe GPT-2'de sıra birebir tuttu; Qwen'in Türkçe ve Macarcasında öngörü 2–3 kat fazla.

**Yeni gözlem: aile mi, dil mi?** Aynı Macarca görevde tek dilli iki GPT-2 tam yayılıyor (J: 0,96–0,97), çok dilli Qwen kısmen (0,33 ve 0,56). Türkçede de aynı (0,96–0,97'ye karşı 0,51 ve 0,78). Fark dilden değil modelden geliyor; Qwen büyüdükçe yayılma artıyor. İspanyolca GPT-2 ise ayrıksı: kardeşler dönmüyor, kural dağılıyor (J ≈ 0, büyük eşik kayması).
