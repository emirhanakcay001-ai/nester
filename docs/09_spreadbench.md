# SpreadBench 1.1

Bir dil modeli tek bir biçim üzerinden düzeltildiğinde değişiklik nereye kadar yayılıyor? SpreadBench, bu soruyu her model ve her düzeltme yöntemi için aynı koşullarda ölçmek üzere kurduğum sınama takımıdır.

Doğrulayıcı deneyde gpt2-medium üzerinde koştu; hükümler (B1–B3) `results/bench-confirm/karar.md` içindedir. Geliştirme sonuçlarının tek sayfalık tablosu (14 model, 27 hücre; model model yayılma, kendi etkisi, taşma): `results/bench-dev2/karsitlik_birlesik_tablo.md` (`python analysis/bench_tablo.py`); yöntem yöntem ayrıntılı rapor: `results/bench-dev2/rapor_birlesik.md` (`make takim`).

## Bir hücrede ne olur?

Bir hücre = bir model × bir görev. Örnek: Qwen3-0.6B × İngilizce özne–yüklem uyumu.

1. **Görev** (`tasks.py`): tek ikili özellik (tekil/çoğul), bir **dokunulan biçim** (is/are) ve hiç dokunulmayan **kardeşler** (was/were, has/have …). Eğitim, koruma, doğrulama ve sınama öğeleri ayrıktır; sınama cümle kalıpları eğitimde görülmez.
2. **Cetvel ayarı** (`measure.py`): sonucu önceden bilinen müdahaleler uygulanır. Cetveli geçemeyen biçim, hiçbir düzeltme denenmeden elenir.
3. **Düzeltme** (`editors.py`): dokunulan biçim ters öğretilir.
4. **Ölçüm**: kardeşlere, iç özelliğe, gerçek kelimelere, sıradan metne ne oldu?

## Ölçüler

| Ölçü | Anlamı |
|---|---|
| **J** (karar ölçüsü) | +1 kurala uyuyor · 0 hep aynı ya da rastgele cevap · −1 tam ters. Sınırlıdır; hep aynı cevabı veren model 0 alır |
| ρ | Sınıf ayrımının özgün modele oranı; sürekli ama sınırsız, yardımcı ölçü |
| φ | İç katmandaki sınıf farkının **özgün yöndeki izdüşümü**. "Özellik yerinde" demek değildir; keşif amaçlıdır |
| Metin KL | Kuralın geçmediği sıradan metinde bozulma |

## Yöntemler

| Ad | Ne işe yarar |
|---|---|
| `none`, `random` | Hiçbir şey değişmemeli |
| `erase`, `mirror` | Özelliği siler / tersine çevirir (yayımlanmış yöntemler: LEACE 2306.03819, LEACE-Switch 2605.05220) |
| `swap` | Yalnız iki sözcüğün yerini değiştirir; kardeşlere dokunmaz |
| `head` | Yalnız çıkış katmanının geometrisini kullanır. Yayılmanın ne kadarının "kural"dan değil, sözcüklerin çıkıştaki benzerliğinden geldiğini gösterir |
| `lora` | İnce ayar. `k=16,guard=have`: have/has için 16 koruma örneği. `guard=placebo`: aynı sayıda, kuralla ilgisiz koruma |

Yeni bir yöntem eklemek için `editors.py` içinde `@editor("ad")` ile süslenmiş bir bağlam yöneticisi yazmak yeter; ölçüm, kayıt ve rapor kendiliğinden çalışır.

## Karşıtlıklar (aynı biçim, aynı tohum içinde)

- **Yayılma:** korumasız düzeltmede kardeşlerin −J'si; yanında `head` payı.
- **Kendi etkisi:** J_f (koruma f'de) − J_f (plasebo).
- **Taşma:** J_f (koruma başka kardeşte) − J_f (plasebo).

## Çalıştırma

```bash
.venv/bin/python -m nester.bench.run --models openai-community/gpt2 --tasks en_number --suite core --seeds 0
```

```bash
.venv/bin/python -m nester.bench.report results/bench-dev
```

```bash
.venv/bin/python analysis/figures.py results/bench-dev
```

Keşif soruları (koruma gücü neyle ilişkili, korumayı hangi biçim taşıyor):

```bash
.venv/bin/python analysis/explore.py results/bench-dev
```

Koşu kesilirse aynı komut kaldığı yerden sürer. Kod, veri, duyarlık ya da model sürümü değişmişse aynı klasöre yazmayı reddeder.

## Harita deneyi (sınama takımının yanında)

SpreadBench yalnız önceden sayılmış kardeşlere bakar. `experiments/k3_harita.py` aynı düzeltmeyi (aynı LoRA yöntemi, aynı tohum düzeni) yapar ve daha geniş bir alana bakar:

| Panel | İçinde ne var |
|---|---|
| `kardes` | Görevin kendi biçimleri (sınama takımıyla aynı) |
| `havuz` | İngilizcede listede olmayan 24 fiil çifti (go/goes, make/makes …) |
| `denetim` | Kuralla ilgisiz kelime çiftleri (and/or, the/a …) |
| `dil:<görev>` | **Başka bir dilin kuralı**, o dilin kendi uydurma kelimeleri ve cümleleriyle |
| `gercek` | Gerçek kelimeler |

Ek olarak: eğitimden önce **tek adımlık yoklama** (ağırlıklar düzeltme yönünde küçük bir adım oynatılır, paneller ölçülür, ağırlıklar geri alınır); yol boyunca bütün kardeşlerin kaydı; `--yon onar` (doğru kuralı öğretme); `--dokun BİÇİM` (başka bir biçimi düzeltme).

```bash
.venv/bin/python experiments/k3_harita.py --model ai-forever/mGPT --task tr_harmony --panel-tasks hu_harmony,en_number --seeds 0-2
```

```bash
.venv/bin/python analysis/harita.py results/dev/k3_map
```

```bash
.venv/bin/python analysis/fig_harita.py results/dev/k3_map
```

Yoklama ve koruma seçimi (`analysis/radar.py`) bilinen yöntemlere dayanır; bkz. `07_references.md` bölüm 0b.

## Güvenceler (hepsi `tests/` içinde sınanır)

- Bilinen müdahalelerde cetvel −1 / 0 / +1 okur; etkisi bilinen yapay kayıtlarda rapor doğru etkiyi bulur, etki yokken bulmaz.
- Her yöntemden sonra özgün model aynen geri gelir.
- Ham puanlar kayıttan önce yazılır; başarısız koşular nedenleriyle saklanır ve raporda sayılır.
- Macarca ve Türkçede yalnız belirteçleyicinin gerçekten o yerden böldüğü kelimeler kullanılır.

## Kod özeti ve eşdeğerlik

Her kayıt, ölçümü etkileyen kodun özetini taşır; koşucu, özeti farklı bir kodla aynı hücreye yazmayı reddeder. Kod geliştikçe özet değişti; her değişiklikte davranışın aynı kaldığını yeniden koşuyla sınadım. `results/bench-dev` içinde iki özet vardır:

| Özet | Hücreler | Neden |
|---|---|---|
| `97eaa6f70429eca7` | 24 hücre (23–24 Aralık, ilk Colab makinesi ve Mac) | Özet kuralını tutan `nester/manifest.py` o sırada ara bir sürümdeydi |
| `3ef601f77685e14e` | mGPT'nin üç hücresi (24 Aralık akşamı) | O günkü son kod |

İki sürüm arasında deney dosyaları değişmedi (yalnız `manifest.py` ve rapor dosyası değişti). Bunu sayıyla da sınadım: eski bir hücrenin iki işini yeni kodla, aynı tohumla, aynı bilgisayarda yeniden koştum; ham puanlar **birebir aynı** çıktı (`results/dev/k4_code_equivalence/karsilastirma.json`; `python analysis/esdeger.py`). Ara sürümün kendisi elde olmadığı için bayt bayt karşılaştırma yapılamadı; kanıt, yeniden koşunun aynı sayıları vermesidir.

Bunun sonucu olarak ürün yorumu görevinin eksik işleri (OLMo-2-1B ve Qwen3-0.6B) eski hücrelere eklenemedi; ayrı bir klasörde tamamlandı (aşağıda). Doğrulayıcı deney tek bir kod özetiyle, kendi klasöründe koştu.

**25 Aralık: üçüncü özet ve yeni klasör.** Fince görevi yeniden kurulunca özet `87f2e8ada68bbba1` oldu. Diğer görevlerin veri özetleri değişmedi; aynı iş yeni kodla yeniden koşuldu ve ham puanlar yine birebir aynı çıktı (`results/dev/k4_code_equivalence/karsilastirma_87f2e8ad.json`). Yeni koşular `results/bench-dev2` klasöründedir (mGPT · Fince; ürün yorumunun eksik tohumları).

**İki kökü birlikte raporlama.** `python -m nester.bench.report results/bench-dev --ek results/bench-dev2` aynı hücrenin iki kökteki tohumlarını birleştirir, ama yalnız şu koşullarla: oturum anahtarları yalnız kod özetinde farklıdır; özgün modelin puanları ve **iki kökte de bulunan eğitimsiz işlerin ham puanları birebir aynıdır**. Biri tutmazsa rapor birleştirmeyi reddeder. Her tohumun eğitimli işleri tek kökten alınır (karşıtlıklar tohum içinde eşleştirilir). Eğitimli ortak işlerdeki fark reddedilmez, raporun başındaki "BİRLEŞİK" satırına yazılır; nedeni aşağıda.

**Birebir tekrar nerede var, nerede yok (25 Aralık'ta ölçüldü).** İşlemcide (Mac, 32 bit) aynı iş yeniden koşulunca ham puanlar birebir aynıdır. Colab'ın grafik işlemcisinde (T4, 16 bit) eğitimsiz her şey birebir aynıdır; **eğitimli işler aynı kod ve tohumla bile birebir aynı çıkmaz**: tek işte kardeş biçimlerin J'si 0,1–0,17 oynayabilir (`results/dev/k6_repeatability`). Eski ve yeni kod özeti arasındaki fark bununla aynı büyüklüktedir. Bu yüzden tek bir işin sayısı değil, tohumlar üzerinden güven aralığı raporlanır. Ayrıntı: `docs/research/K5_three_language_matrix.md` bölüm 7.

**Belirli kip (25 Aralık).** `NESTER_BELIRLI=1 CUBLAS_WORKSPACE_CONFIG=:4096:8` ile başlatılan her betik katı belirli kipte koşar: aynı komut grafik işlemcide de aynı sayıyı verir (koruma işleri, harita hücresi ve öngörü betiği iki koşuda birebir aynı; `results/dev/k6_repeatability/karsilastirma_belirli_*.json`). Kip bildirime (`deterministic`) ve koşu anahtarına yazılır; belirli ve olağan kayıtlar aynı klasöre yazılamaz. Bu seçenek eklenince kod özeti `2b2cb30327083ca7` oldu; olağan kipte davranış değişmedi (`results/dev/k4_code_equivalence/karsilastirma_2b2cb303.json`). Doğrulayıcı deney bu kipte koştu (`[deney] belirli = true`).

## Kapsam ve tamlık denetimi

| Soru | Komut | Çıktı |
|---|---|---|
| Görev bu modelin kelime bölücüsünde kurulabiliyor mu? | `python analysis/kapsam.py kur --models … --out results/dev/k5_coverage` | `kurulabilir.json` (ağırlık indirmez) |
| Model kuralı biliyor mu? (eğitimsiz ölçüm) | `python analysis/kapsam.py komut …` komutları yazar; koşucu `--editors none` ile ölçer | `tarama/` altında oturum kayıtları |
| Hangi hücre koştu, hangisi eksik? | `python analysis/kapsam.py tablo results/dev/k5_coverage --roots … --tarama …` | `kapsam.md`, `kapsam.json` |
| Bir kökte eksik iş ya da bozuk puan var mı? | `python analysis/eksik.py <kök>` | eksik işler; NaN içeren kayıtlar |

"Biliyor" ölçütü bir geliştirme kabulüdür: dokunulan biçimde ve en az bir kardeşte J ≥ 0,5. Doğrulayıcı deneyin giriş koşulu ön kayıtta yazılıdır (`preregistration/on_kayit.md`, bölüm 4).

## Bilinen sınırlılıklar

- Seçimler modelin iki seçenek arasındaki tercihidir; serbest seçim ayrıca kaydedilir.
- Kardeş biçimler sabit ve sayılı bir listedir: sonuç o biçimler içindir, "bütün kurallar" için değil.
- Beş tohumla t aralıkları geniştir.
- Yakın çalışmalar: koruma dozu eğrileri (2508.06249, 2606.06667), bir üyeyi çevirip birini koruma (Azarbal ve ark. 2025, LessWrong), KL ile daralma (2602.07852), dilbilgisi düzenleme (2402.06155, 2601.09313). Ayrıntı: `research/R5_benchmark_review.md`.

## Doğrulayıcı deney

Ayarlar `preregistration/resmi_deney.toml` dosyasındadır (şablonu: `preregistration/templates/resmi_deney.toml`); adımlar ve nasıl koştuğu `preregistration/README.md` içindedir. Deneyin kapısı olan `tools/resmi_deney.py`, eksik ya da kilitten sonra değiştirilmiş ayarla başlamaz. Deney iki evrelidir: önce eğitimden önceki öngörüler hesaplanıp kaydedilir (`baslat`), sonra düzeltmeler koşulur (`egit`).
