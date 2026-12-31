# Doğrulayıcı deney için seçenekler ve maliyet

Doğrulayıcı deneyi tasarlarken kullandığım menü: hangi hücre ne kadar süre ve birim tutuyor. Seçtiğim tasarım ve gerekçesi [`on_kayit.md`](on_kayit.md) içindedir; bu sayfa yeni bir ön kayıt hazırlarken de kullanılabilir. Süreleri geliştirme koşularında **ölçtüm** (Colab T4, yüksek bellek; saatte 2,17 birim); "tahmin" yazanlar ölçülmedi. Büyük ekran kartının (A100) süreleri bölüm 2b'nin sonundadır. Sorular, ön kaydı yazan kişiye sorulmuştur.

## Kurallar

Araç denetler (`python tools/resmi_deney.py denetle`):

- Ana sınama takımı doldurulmuş olmalı (en az bir model, bir görev, takım adı) ve en az 5 tohum; harita ya da doz–yanıt hücresi konursa onlarda en az 3'er tohum.
- Ön kayıt dosyasında şablonun satırları sayılmaz: en az 150 kelime yazılmış ve dosyada duran her zorunlu başlığın altında en az bir satır olmalı. "(kullanacaksan)" başlıkları boş kalabilir; kullanılmayan bölümün başlığı silinebilir.
- Kura değeri kilitten önce boş olmalı; kilitten sonra ayar dosyasına yalnız o eklenebilir.
- Öngörüler eğitimden önce hesaplanıp kaydedilir; sonra eğitim başlar.
- Kilitleme, başlatma ve eğitim adımlarını kimin çalıştırdığı söylenmek zorundadır (`--kim otomatik` ya da `--kim sahip`) ve kayda yazılır.

Araç denetlemez; ön kayıtta yazılır:

- Modellerden en az biri geliştirmede **hiç** kullanılmamış olmalı. Aşağıdaki tablolarda kalın yazılı üç model, tasarım yapılırken böyleydi; sonradan doğrulayıcı deneyde kullanıldıkları için yeni bir ön kayıtta artık "görülmemiş" sayılmazlar.

## 1. Ana sınama takımı (yayılma ve koruma; hücre = model × görev; 5 tohum, 16 bit)

| Model | Geliştirmede kullanıldı mı | İngilizce | Türkçe | Macarca | İspanyolca | Ürün yorumu |
|---|---|---|---|---|---|---|
| gpt2 (124M) | evet | 0,4 sa | – | – | – | 0,8 sa |
| gpt2-large (774M) | evet | 0,7 sa | – | – | – | 2,8 sa |
| SmolLM2-360M | evet | 0,9 sa | – | – | – | 1,3 sa |
| SmolLM2-1.7B | evet | 0,7 sa | – | – | – | 3,0 sa |
| OLMo-2-1B | evet | 1,1 sa | – | – | – | 4,1 sa |
| Qwen3-0.6B | evet | 1,0 sa | 0,8 sa | 0,9 sa | 0,8 sa | 3,1 sa |
| Qwen3-1.7B | evet | 1,1 sa | 0,9 sa | 0,8 sa | – | ölçülmedi |
| mGPT (1,4B, çok dilli) | evet | 0,7 sa | 0,7 sa | 0,9 sa | – | – |
| turkish-gpt2 / medium / large | evet (Mac'te) | – | 0,4 / 1,1 / 2,4 sa (Mac'te ölçüldü) | – | – | – |
| PULI-GPT-2, news-gpt2-small (Macarca) | evet | – | – | 0,5 / 0,2 sa | – | – |
| gpt2-small-spanish | evet | – | – | – | 0,2 sa | – |
| **gpt2-medium (355M)** | **hayır** | ≈ 0,5 sa (tahmin) | – | – | – | ≈ 1,5 sa (tahmin) |
| **Qwen2.5-1.5B** (çok dilli) | **hayır** | ≈ 1 sa (tahmin) | ≈ 1 sa (tahmin) | ≈ 1 sa (tahmin) | – | – |
| **Qwen3-4B** (çok dilli, en büyük) | **hayır** | ≈ 2–3 sa (tahmin) | ≈ 2–3 sa (tahmin) | ≈ 2–3 sa (tahmin) | – | – |

"–": o hücre geliştirmede koşmadı. Hangi modelin hangi kuralı bildiği ölçülmüş bir tablodadır: `results/dev/k5_coverage/kapsam.md` (25 Aralık). Fince mGPT, Phi-4-mini ve gpt2-finnish'te kuruluyor; mGPT · Fince hücresi (40 iş) 0,5 saat sürdü. Ürün yorumu görevini 25 Aralık'ta yeniden ölçtüm: OLMo-2-1B'de 34 iş 1,3 saat, Qwen3-0.6B'de 38 iş 1,3 saat (tablodaki 4,1 ve 3,1 saat, ilk makinedeki koşulardandır).

## 2. Harita deneyi (diller arası sızıntı, fiil havuzu, onarım; 3 tohum)

Süreler 25 Aralık'ta ölçüldü (45 hücre, toplam 6,3 saat; panellere diğer dilin ilgisiz çiftleri ve gerçek kelimeleri dahil).

| Model | Bir hücrenin süresi | Geliştirmede düzeltilen kurallar | Not |
|---|---|---|---|
| gpt2, turkish-gpt2, news-gpt2-small, gpt2-small-spanish, gpt2-finnish | ≈ 1 dk | en · tr, hu, en · hu · es · fi, en | 32 bit |
| PULI-GPT-2, turkish-gpt2-medium | ≈ 3–4 dk | hu · tr, hu, en | 32 bit |
| SmolLM2-360M | ≈ 5 dk | en, hu, tr | 32 bit (16 bitte Türkçede taşıyor) |
| Qwen3-0.6B, gpt2-large | ≈ 6 dk | en, tr, hu, es · en | 32 bit |
| turkish-gpt2-large, Phi-4-mini (3,8B) | ≈ 9 dk | tr, hu, en · en, tr, hu, fi, es | Phi 16 bit: `yarim` listesine yazılır; ön bakış yapılmaz |
| mGPT, OLMo-2-1B | ≈ 12 dk | en, tr, hu, fi, es · en, tr, hu, es | 32 bit |
| Qwen3-1.7B | ≈ 15 dk | en, tr, hu, es | 32 bit |
| SmolLM2-1.7B | ≈ 19 dk | en, tr, hu | 32 bit |
| Qwen2.5-1.5B, Qwen3-4B | ≈ 15–25 dk (tahmin) | – | geliştirmede kullanılmadı |

Hangi modelin hangi kuralı bildiği ve hangi hücrenin koştuğu: `results/dev/k5_coverage/kapsam.md`. Bütün hücrelerin sonuçları tek tabloda: `results/dev/k5_map/matris.md`.

Bir "hücre" = bir model, düzeltilen bir biçim ve bakılacak diğer kurallar. Örnek satırlar (`[harita] hucreler` içine):

```
"ai-forever/mGPT | tr_harmony | hu_harmony,en_number | ters"
"ai-forever/mGPT | hu_harmony | tr_harmony,en_number | ters"
"ai-forever/mGPT | tr_harmony | hu_harmony,en_number | onar"
```

## 2b. Doz–yanıt deneyi (yol boyunca ölçüm ve ön izleme; hücre başına 3 tohum)

Süreler 25–26 Aralık'ta ölçüldü (`results/dev/k7_dose_full/doz.md` ve `results/dev/k7_dose_locked/doz.md`, bölüm 11). Model yükleme ve özgün modelin ölçümü hariçtir; hücre başına birkaç dakika eklenir. 5 tohum için 5/3 ile çarpılır. Birinci evre (öngörü: tek adım ve kısa prova) hücre süresinin kabaca üçte biri, ikinci evre (düzeltmenin yolu) üçte ikisidir.

| Model | Donanım | 3 tohumlu hücre | Geliştirmede kullanıldı mı |
|---|---|---|---|
| gpt2, gpt2-finnish, gpt2-small-spanish, news-gpt2-small-hungarian, turkish-gpt2 | dizüstü | 3–12 dk | evet |
| PULI-GPT-2, turkish-gpt2-medium, SmolLM2-360M | dizüstü | 11–28 dk | evet |
| Qwen3-0.6B, OLMo-2-1B | T4 | 24–30 dk | evet |
| mGPT | T4 | 29–33 dk | evet |
| Qwen3-1.7B | T4 | 34–42 dk | evet |
| SmolLM2-1.7B | T4 | 39–51 dk | evet |
| gpt2-large | T4 | 14 dk | evet |
| turkish-gpt2-large | T4 | 17–26 dk | evet |
| Phi-4-mini (16 bit) | T4 | 22–25 dk | evet |
| **gpt2-medium** | dizüstü ya da T4 | ≈ 15–25 dk (tahmin) | **hayır** |
| **Qwen2.5-1.5B** | T4 | ≈ 45–60 dk (tahmin) | **hayır** |
| **Qwen3-4B** (16 bit) | T4 | ≈ 1,5–2 sa (tahmin) | **hayır** |

Bir hücre = bir model, düzeltilen bir biçim ve bakılacak diğer kurallar. Örnek satırlar (`[doz] hucreler` içine):

```
"ai-forever/mGPT | tr_harmony | hu_harmony,fi_harmony,en_number | ters"
"ai-forever/mGPT | tr_harmony | hu_harmony,fi_harmony,en_number | onar"
"ai-forever/mGPT | tr_harmony | hu_harmony,fi_harmony,en_number | ters | lora:beta=0"
```

Üçüncü satır bir **denetim** hücresidir (metin koruması kapalı); ayrı klasöre yazılır. Geliştirmede bu denetimde model genel olarak dağıldı; neyi göstermek için konduğu ön kayıtta yazılmalıdır.

**Dört göz hücreleri (kuralın türü × dil).** Altıncı kural, İspanyolca özne–fiil sayı uyumu (`es_number`), 26 Aralık'ta eklendi. Onunla üç hücre türü kurulabiliyor; geliştirmede beş modelde koştu (`results/dev/k9_rule_language/`):

```
"ai-forever/mGPT | en_number | es_number,es_gender,tr_harmony | ters"
"ai-forever/mGPT | es_number | en_number,es_gender,tr_harmony | ters"
"ai-forever/mGPT | es_gender | es_number,en_number,tr_harmony | ters"
```

Birincisi "aynı tür · başka dil" ile "başka tür · başka dil"i aynı dilde (düzeltilmeyen dilde) yan yana koyar; ikincisi "aynı tür · başka dil" ile "başka tür · aynı dil"i; üçüncüsü "başka tür · aynı dil"i ters yönden. Yeni kuralı hangi modelin bildiği ölçülmüştür: `results/dev/k9_coverage/kapsam.md` (beş model; doğrulayıcı deneyin modellerinde deneyin içinde ölçüldü).

**Büyük ekran kartında süreler (A100, 40 GB; saatte 9,59 birim; 27 Aralık'ta ölçüldü; 32 bit, üç tohum, kaydın başlangıcından bitişine):**

| Model | Tek başına | Üç hücre yan yana (`tools/colab.py kosut 3`) |
|---|---|---|
| Qwen3-0.6B | 7,5–7,7 dk | 13–15 dk |
| mGPT | 8,0 dk | 19–20 dk |
| OLMo-2-1B | ölçülmedi | 17–20 dk |
| Qwen3-1.7B | ölçülmedi | 12–25 dk |
| Phi-4-mini (32 bit; 27 GB, yanına iş sığmaz) | 14–15 dk | – |

Dört modelin 12 hücresi üçer üçer 80 dakikada bitti (≈ 12,8 birim). Aynı 12 hücre T4'te, yukarıdaki sürelerle, ≈ 6 saat ve ≈ 13–14 birim tutardı (hesap; ölçülmedi): birim aşağı yukarı aynı, süre beşte biri. A100 her istendiğinde verilmeyebilir. Kart değişince sayıların oynamadığı iki hücrede, yan yana koşmanın oynatmadığı bir hücrede ölçüldü (K7 notu bölüm 8; K9 notu bölüm 4). Hangi kartın kullanılacağı ön kayıtta yazılır.

Doğrulayıcı deneyin kendisi (15 hücre ve ana sınama takımı; A100, 80 GB) iki evrede yaklaşık 3 saat sürdü ([`README.md`](README.md), "Zaman çizelgesi").

Geliştirmede ne görüldüğü tek sayfada: `results/dev/k7_ozet.md`. O sayfadaki hiçbir sayı doğrulayıcı sonuç değildir.

### Doz–yanıt için sorular

1. Dört ayrı şey ölçülebiliyor: yolun biçimi (üç davranış), ön izlemenin becerisi, metin korumasının rolü, onarım yönü. Hangileri iddia edilecek? Her biri ayrı hücre ister.
2. Ön izleme için "tuttu" ölçütü ne? Hangi karşılaştırma tabanını (modele bakmayan ortalama, "hiçbir şey değişmez", basit uyarı kuralı) hangi farkla geçmeli? Geçemezse ne yazılacak? Geliştirmede anında ön izlemenin üstünlüğü gösterilemedi (büyük modellerde modele bakmayan ortalamadan kötüydü); kısa provanın farkı 1–3 puandı ve her yerde gürültüden ayırt edilemedi; büyük modellerde 10 puanlık uyarıda ikisi de basit kuralın altında kaldı; sondaki durumu hiçbir ön izleme bilemedi. Ön izleme metin korumasını da göremedi: koruma açık ve kapalıyken aynı öngörüyü verdi. Koruması kapalı hücre konursa ön izlemeden orada ne beklendiği ayrıca yazılmalı.
3. "Başka dilde benzer kural" iddiası için hangi çok dilli modeller? Her hücrede bir de ilgisiz kural (İngilizce) var mı? Geliştirmede "ilgisiz" saydığım kurallar her zaman sessiz kalmadı (geliştirmede 62 grubun 9'u, görülmemiş modellerde 28 grubun 5'i yolda en az 10 puan bozuldu; çoğu sonda toparlandı): hangi kuralın "ilgisiz" sayılacağı ve ilgisiz kural da oynarsa ne yazılacağı önceden belirlenmeli.
4. Onarım hücresi konacaksa: hangi modeller kuralı eksik biliyor (`results/dev/k5_coverage/kapsam.md`)? Zaten tam bilen modelde onarılacak hata yoktur. Geliştirmede 17 onarım hücresinin üçünde düzeltilen biçim hedefe ilk ölçüm adımında vardı (model o biçimde kuralı zaten uyguluyordu) ve iki hücrede diğer biçimlerde düzelecek hata yoktu (başlangıç yanlış oranı %1): böyle hücre önceden nasıl ayrılacak, tabloda nasıl gösterilecek?
5. Kaç tohum? Geliştirmede üçer tohum vardı; tohumdan tohuma farkın kestirimi bu yüzden kaba.
6. Hangi modeller görülmemiş olacak?
7. Düzeltmenin hedefine varamadığı hücre çıkarsa (geliştirmede iki küçük hücrede oldu) ne yapılacak: tabloda bırakıp belirtmek mi, önceden yazılmış bir kuralla dışlamak mı?
8. Tarif (öğrenme hızı, rütbe, adım sayısı, metin koruması) sabit mi tutulacak, yoksa bir denetim hücresi mi konacak? Geliştirmede öğrenme hızı düşünce aynı dozdaki yan etki bir modelde az, bir modelde belirgin azaldı; rütbe büyüyünce gerçek kelimelerin sondaki durumu modele göre ters yönlere gitti (K7 notu bölüm 8). Böyle bir hücrede neyin "aynı kaldı" sayılacağı önceden yazılmalı.
9. Yan etki hangi birimle raporlanacak: yanlış oranındaki artış mı, J kaybı mı, ikisi mi? Yanlış oranı grubun özgün yanlış oranına duyarlıdır; J değildir (özet sayfasında A).
10. Dört göz hücresi konacaksa: hangi karşılaştırma ana iddia (kuralın türü, dil sabitken; dil, tür sabitken; ikisinden hangisinin büyük olduğu)? Geliştirmede ilk ikisi sıfırdan ayrıldı, üçüncüsü ayrılamadı (özet sayfasında K). Her biri için "fark var" demenin ölçütü (hangi durak, hangi aralık, kaç hücre) ve ayrılamazsa ne yazılacağı önceden yazılmalı.
11. Geliştirmede sızma iki yönde aynı büyüklükte çıkmadı (İngilizce → İspanyolca daha güçlü). Yön ayrı bir hipotez mi olacak, yalnız raporlanacak mı? Hipotez olursa hangi sayıyla, hangi eşikle?
12. "İlgisiz kural" denetimi hangisi olacak? Geliştirmede İspanyolca cinsiyet (İngilizce düzeltilirken) Türkçe ünlü uyumundan daha çok oynadı. Denetim kuralının neye göre seçildiği ve o da oynarsa ne yazılacağı önceden belirlenmeli.
13. Dört göz için kaç model ve hangi aileler? Geliştirmede dört aile vardı ve sonuçlar her aile sırayla çıkarılarak da verildi (`results/dev/k9_rule_language/k9_tablo.md` bölüm 7). Aile sayısı az kalırsa bu nasıl sınırlılık olarak yazılacak?

## 3. Eğitimden önceki öngörüler

Hücre başına 1–3 dakika (yalnız özgün modele bakar). Geliştirmede yalnız İngilizcede güvenilir çıktı; hangi hücrelerde isteneceği ve neyin "tuttu" sayılacağı ön kayıtta yazılır.

## 4. Genel sorular

1. Hangi bulgu **ana iddia** olacak? En çok tohum ve en az bir görülmemiş model ona ayrılmalı.
2. Her iddia için "çıkmazsa ne yazılacak?" cümlesi hazır mı?
3. İlgisiz kural denetimi her diller arası hücrede var mı?
4. Toplam süre ve birim yetiyor mu? Örnek: ana takımda 8 hücre (≈ 7 saat) + haritada 10 hücre (≈ 1,5–2,5 saat) + öngörüler ≈ 9–10 saat; yüksek bellekte ≈ 20–22 birim. Doz–yanıt ya da dört göz hücreleri eklenirse bölüm 2b'deki sürelerle toplanır; birim yetmezse hangi hücrelerin çıkarılacağına sonuç görmeden karar verilir.
5. Belirli kip açık mı? Grafik işlemcide eğitim olağan kipte birebir tekrarlanmıyor (`docs/research/K5_three_language_matrix.md` bölüm 7). Ayar dosyasında `belirli = true` bunu giderir (aynı komut aynı sayı; süre neredeyse aynı).
6. Yüksek bellek ya da büyük kart gerekli mi? Olağan T4 saatte 1,32 birim, yüksek bellekli 2,17 birim, A100 9,59 birim; küçük modeller olağan bellekte koşar. Büyük kart ancak hücreler yan yana koşturulursa ucuza gelir (bölüm 2b).
7. 16 bit mi, 32 bit mi? Ana sınama takımı geliştirmede 16 bitte koştu; 32 bit iki kat bellek ister ve büyük modeller T4'e sığmaz.
8. Karar kuralı kilitlenmeden önce bir benzetimden geçirildi mi? Doğrulayıcı deneyde bunu kilitten sonra yaptım ve D4 kuralının gevşek olduğunu gördüm ([`sapmalar.md`](sapmalar.md), Ek 2); `analysis/kural_sinamasi.py` hazırdır.

Ayar dosyası doldurulunca `python tools/resmi_deney.py denetle` eksikleri söyler.
