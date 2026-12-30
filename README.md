# NEŞTER

**Türkçe** · [English](README.en.md) · [Film](https://youtu.be/55f4mleSAms) · [Canlı dene](https://huggingface.co/spaces/emirhanakcay/nester) · [Araç](https://huggingface.co/emirhanakcay/nester) · [Ölçümler](https://huggingface.co/datasets/emirhanakcay/nester-results) · [Onarılmış model](https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender)

> **In English.** Teach a language model one word form and it rarely stays there: the rest of the rule moves, and so does the similar rule of another language. NEŞTER forecasts what an edit will break, protects it, makes the edit and checks its own forecast. It was tested under lock on 18 models it had never seen. [Read on in English](README.en.md) or [try it in your browser](https://huggingface.co/spaces/emirhanakcay/nester).

Bir yapay zekâ modelini tek bir örnek üzerinden düzelttiğimizde model **kuralı** mı değiştirir, yoksa yalnızca **o cevabı** mı? Hangisi olacağını ne belirler?

Bu projede dilbilgisini deney tüpü olarak kullandım: doğru cevap kesin, kardeş durumlar sayılabilir, uydurma kelimeler sınırsız. Beş dil var: İngilizce, Macarca, Türkçe (ana çalışma); Fince, İspanyolca (tekrar). Altı kural var: üç dilde ünlü uyumu, iki dilde sayı uyumu, İspanyolcada cinsiyet uyumu.

**Durum (29 Aralık 2026).** Projenin iki sınanmış sonucu var; ikisi de sonuçlardan önce kilitlenmiş bir ön kayda ve kimsenin seçemeyeceği kelimelere dayanıyor.

**1. Deney: düzeltme nereye yayılıyor?** Önceden kilitlediğim kodla, projede daha önce çalıştırılmamış beş modelde koştu. Hükümleri, önceden yazılmış kurallarla kilitli bir betik verdi: on üç beklentiden onu "doğrulandı", biri "tuttu", biri "karışık", biri "ayırt edilemedi" (`results/bench-confirm/karar.md`). Deney, ön kayıttaki ekran kartının 80 GB'lık türünde koştu; bu sapmayı koşudan önce yazdım ve denetledim (`resmi/sapmalar.md`).

**2. Araç: sonucu önceden gör, zararı önle, hatayı onar.** Deneyin kayıtlarından bir araç kurdum (`nester/arac/`). Düzeltmeden önce sonucu hata payıyla söylüyor, riskli kuralları korumaya alıyor, hatayı onarıyor, sonucu ayrı kelimelerde doğruluyor ve her adımın kaç joule harcadığını yazıyor. Aralarında Gemma 4, Qwen3.5, Ministral 3, Apertus 1.1 ve Granite 4.1'in de bulunduğu, hiç görmediği 18 modelde sınadım (`results/arac-sinama/karar.md`). Aşağıda "puan", yüz cümledeki yanlış sayısının değişimidir; "araçsız", aynı düzeltmenin korumasız hâlidir:

| Beklenti | Hüküm |
|---|---|
| 20 adımlık provadan sonra sonuç öngörülür | doğrulandı: hata 6,2 puan, modele bakmayan tahmininki 11,5; 18 modelin 18'inde daha iyi (A1, birincil) |
| Hiç eğitim yapmadan da öngörülür | doğrulandı: hata 8,4 puan; 18 modelin 15'inde daha iyi (A2) |
| Öngörünün hata payı doğrudur | **doğrulanmadı**: yüzde 95'lik aralık yüzde 87 tuttu, en az 88 gerekiyordu (A3) |
| Gerçek hata giderilir, düzeltme kuralın hiç gösterilmeyen biçimlerine de yayılır | doğrulandı: öğretilen biçimde yanlış %31,7 → %0,3; ötekilerde 14,5 [11,6; 17,4] puan azaldı (A4, birincil) |
| Öngörünün seçtiği koruma zararı önler | doğrulandı: korunan kurallar araçsız 16,2 puan bozuldu, araçla 7,8 puan düzeldi (A5, birincil) |
| Onarımda başka kurallar zarar görmez | doğrulandı: 5 puan ve üstü bozulan grup yüzde 0,8 (A6) |
| Öngörmek, denemekten çok daha az enerji ister | doğrulandı: sıfır adım yüzde 2,5'i, prova yüzde 25,1'i (A7) |
| İstenirse yalnız tek biçim değişir | doğrulandı: kuralın geri kalanı araçsız 73,7 puan bozuldu, araçla yerinde kaldı (−0,4) (A8) |

![Araç hiç görmediği modellerde: öngörü ve gerçekleşen](results/arac-sinama/figures/ongoru_tr.png)

## Buradan başla

1. [anlatim/NESTER_nedir.md](anlatim/NESTER_nedir.md): projeyi hiç bilmeyen biri için baştan sona anlatım. Tarayıcıda okumak için `anlatim/NESTER_nedir.html`; sonuçları etkileşimli olarak incelemek için `anlatim/NESTER_gezgin.html`. İki dakikalık tanıtım filmi: [Türkçe](https://youtu.be/55f4mleSAms), [İngilizce](https://youtu.be/CjfL27LStYc). Ondan önceki uzun sürümün metni, altyazıları ve betikleri [anlatim/video/](anlatim/video/README.md) klasöründe.
2. [docs/00_REHBER.md](docs/00_REHBER.md): projenin parçaları, sade dille ve örneklerle.
3. [docs/01_FIKIR.md](docs/01_FIKIR.md): soru, tasarım, özgünlük, itirazlar ve denetimleri.
4. [resmi/README.md](resmi/README.md): doğrulayıcı deney. Ön kayıt, ayarlar, kilit kaydı, sapmalar, nasıl koştuğu.
5. [results/bench-confirm/karar.md](results/bench-confirm/karar.md): hükümler; [results/dev/k7_ozet.md](results/dev/k7_ozet.md): geliştirme koşularının başlık sayıları tek sayfada.
6. [docs/arastirma_notlari/K7_doz_yanit.md](docs/arastirma_notlari/K7_doz_yanit.md) ve [docs/arastirma_notlari/K9_kural_mi_dil_mi.md](docs/arastirma_notlari/K9_kural_mi_dil_mi.md): iki ana çalışmanın ayrıntılı notu.
7. [docs/10_DENETIM_ARACI.md](docs/10_DENETIM_ARACI.md): aracın kullanımı, nasıl çalıştığı ve sınırları; örnek rapor [results/arac/](results/arac/Qwen3-0.6B-Base_es_gender_low_onar.md) içinde. Sınaması: [resmi/arac/README.md](resmi/arac/README.md). Sınama takımı: [docs/09_SPREADBENCH.md](docs/09_SPREADBENCH.md).
8. [docs/04_KURALLAR.md](docs/04_KURALLAR.md): çalışma ilkeleri. Sayıların nereden geldiği, neyin iddia edilip neyin edilmediği.
9. [docs/06_SORULAR.md](docs/06_SORULAR.md): kavramlar ve projeyle ilgili sorular; [docs/02_PLAN.md](docs/02_PLAN.md): aşamalar; [docs/11_SONRAKI_ADIMLAR.md](docs/11_SONRAKI_ADIMLAR.md): bundan sonra ne yapılabilir.

## Çalışmanın sırası

| # | Çalışma | Soru | Kod | Sonuçlar | Ayrıntılı not |
|---|---|---|---|---|---|
| 1 | Keşif pilotları (23 Aralık 2026) | Kural modelin içinde okunabiliyor ve değiştirilebiliyor mu? | `experiments/pilot/` | betiklerin yanında | `docs/arastirma_notlari/K1_kesif_notlari.md` |
| 2 | Sınama takımından önceki denemeler (G1–G3) | Tek biçim düzeltilince diğer biçimler de değişiyor mu; koruma metni bunu nasıl etkiliyor? | `experiments/g1_feature_vs_output.py`, `experiments/g2_what_you_preserve.py`, `experiments/g3_shield.py` | `results/dev/` (g2, g3 dosyaları) | `docs/01_FIKIR.md` |
| 3 | Ana sınama takımı: SpreadBench | Hangi düzeltme yöntemi, hangi korumayla, kuralın diğer biçimlerine ne kadar yayılıyor? | `nester/bench/` | `results/bench-dev/`, `results/bench-dev2/` | `docs/09_SPREADBENCH.md` |
| 4 | Öngörü denemesi, harita, kapsam, tekrarlanabilirlik (K2–K6) | Düzeltme başka nereleri değiştiriyor; bu önceden görülebiliyor mu? | `analysis/radar.py`, `experiments/k3_harita.py`, `analysis/kapsam.py`, `experiments/k6_belirli.py` | `results/dev/k2_radar/` … `results/dev/k6_tekrar/` | `docs/arastirma_notlari/K5_uc_dilli_matris.md` |
| 5 | Doz–yanıt (K7) | Yan etki düzeltmenin yolu boyunca nasıl gelişiyor; silinme anı önceden öngörülebiliyor mu? | `experiments/k7_doz.py`, `analysis/doz.py` | `results/dev/k7_doz_tam/` ve denetim klasörleri; özet `results/dev/k7_ozet.md` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| 6 | Dört göz (K9) | Yayılmayı kuralın türü mü belirliyor, dil mi? | `experiments/k7_doz.py`, `analysis/k9_tablo.py` | `results/dev/k9_kural_dil/` | `docs/arastirma_notlari/K9_kural_mi_dil_mi.md` |
| 7 | Ön kayıt ve kilit (27 Aralık 2026) | Doğrulayıcı deneyde ne bekliyorum, hangi sayıda ne diyeceğim? | `araclar/resmi_deney.py` | `resmi/on_kayit.md`, `resmi/kilit_kaydi.md` | `resmi/README.md` |
| 8 | Doğrulayıcı deney (28 Aralık 2026) | 3–6'da görülenler, kilitli kodla, yeni kelimelerde ve yeni modellerde yineleniyor mu? | 3. ve 5. satırdaki kilitli kod | `results/bench-confirm/` | `resmi/README.md` |
| 9 | Önleme denemeleri (K12; keşif) | Başka dildeki kurala sızma, koruma verisiyle azaltılabilir mi? | `experiments/k12_cok_dilli_koruma.py`, `analysis/k12_koruma.py` | `results/dev/k12_cok_dilli/` | `docs/arastirma_notlari/K12_cok_dilli_koruma.md` |
| 10 | Aracın geliştirilmesi (K13; keşif) | Son durum düzeltmeden önce öngörülebilir mi; sızma düzeltmeyi bozmadan önlenebilir mi; gerçek hata onarılınca kuralın geri kalanı ne yapar? | `nester/arac/`, `experiments/k13_arac_gelistirme.py`, `analysis/k13_*.py` | `results/dev/k13_*/` | `docs/arastirma_notlari/K13_arac.md` |
| 11 | Aracın sınaması (29 Aralık 2026) | Kilitli araç, hiç görmediği 18 modelde bunları yapabiliyor mu; kaç joule'e? | `experiments/k14_arac_sinamasi.py`, `analysis/arac_karar.py` | `results/arac-sinama/` | `resmi/arac/README.md` |

1–6, 9 ve 10 keşiftir: kurulurken sonuçlara bakıldı. Projenin iddiaları yalnız 8'e ve 11'e dayanır. Her sonuç klasörünün ne olduğu, hangi betiğin yazdığı, ne zaman ve hangi kodla koştuğu [results/DIZIN.md](results/DIZIN.md) içindedir.

## Kurulum

Denemek için kurulum gerekmez: [canlı sayfa](https://huggingface.co/spaces/emirhanakcay/nester) aracı tarayıcıda çalıştırır. Yalnız aracı isteyen için küçük bir deposu var (yaklaşık 1 MB): [emirhanakcay/nester](https://huggingface.co/emirhanakcay/nester).

Projenin tamamı kayıtlarla birlikte 900 MB kadardır; Python 3.11 ya da üstü ister:

```bash
git clone --depth 1 https://github.com/emirhanakcay001-ai/nester.git
```

```bash
cd nester && python3 -m venv .venv && .venv/bin/pip install -e ".[llm,dev]"
```

## Komutlar

Projenin durumu (kilit, doğrulayıcı deneyin aşaması, düzen denetimleri, model arşivi):

```bash
.venv/bin/python araclar/durum.py
```

Testler:

```bash
.venv/bin/python -m pytest -q
```

Düzen denetimleri (bağlantılar ve dosya yolları, sonuç dizini, belgelerdeki sayılar, gezgin sayfası, kilitli dosyalar):

```bash
make denetim
```

Geliştirme sonuçlarının bütün tablolarını ham kayıtlardan yeniden kurmak (`--gorsel` görselleri de yeniler):

```bash
.venv/bin/python analysis/k7_ozet.py yenile results/dev --gorsel
```

Doğrulayıcı deneyin bütün tablolarını, denetimlerini, hükümlerini ve görsellerini yeniden üretmek:

```bash
.venv/bin/python araclar/resmi_sonuc.py
```

Araç: hangi kural bozuk, düzeltirsem ne olur, düzelt ve doğrula (ekran kartı olmadan da çalışır, daha yavaş):

```bash
.venv/bin/python -m nester.arac teshis --model Qwen/Qwen3-0.6B-Base
```

```bash
.venv/bin/python -m nester.arac ongor --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

```bash
.venv/bin/python -m nester.arac duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

Aracın sınamasının kilidini denetlemek, hükümlerini ve görsellerini yeniden üretmek:

```bash
make arac-sonuc
```

Deneylerin kendisi ekran kartı ister; Colab makinesini açma, sıraya koyma, indirme ve kapatma işlerini `araclar/colab.py` yapar. Sık kullanılan komutların kısa adları `Makefile` içindedir. Kurulum: [docs/03_GEREKENLER.md](docs/03_GEREKENLER.md).

## Klasörler

| Klasör | İçinde ne var |
|---|---|
| `nester/` | Kitaplık: kurallar ve uydurma kelime üreteci, model katmanı, düzeltme yöntemleri, ölçüler, istatistik. `nester/bench/` ana sınama takımıdır (SpreadBench), `nester/arac/` araçtır |
| `experiments/` | Deney betikleri (sıralı döküm: `experiments/README.md`) |
| `analysis/` | Çözümleme, denetim ve görsel betikleri: ham kayıtlardan tablo ve görsel üretir |
| `araclar/` | Yürütme araçları: Colab yardımcısı, doğrulayıcı deneyin kapısı ve sonuç zinciri, kilit kaydı, yan etki denetim aracı, belge ve dizin denetimleri |
| `tests/` | Testler (model isteyenler küçük, rastgele ağırlıklı bir modelde çalışır; ağ istemez) |
| `data/` | `data/neutral/`: beş dilde Vikipedi cümleleri (CC BY-SA). `data/bench/`: ürün yorumu görevinin cümleleri (kaynağı ve lisansı dosyanın içinde yazılı) |
| `results/` | Betiklerin yazdığı sonuçlar; elle düzenlenmez. `results/dev/` ve `results/bench-dev*/` geliştirme, `results/bench-confirm/` doğrulayıcı deney, `results/arac-sinama/` aracın sınaması, `results/arac/` örnek raporlar. Döküm: `results/DIZIN.md` |
| `resmi/` | Doğrulayıcı deney: ön kayıt, ayarlar, kilit kaydı, sapmalar. `resmi/arac/`: aracın sınamasının ön kaydı, kilidi, zaman damgası ve kurası |
| `modeller/` | Deneylerde kullanılan modellerin dosyaları, kayıtlarda yazılı sürümleriyle (44 model sürümü, 174 GB). Yayımlanacak kopyaya yalnız iki dökümü konur (`modeller/ENVANTER.md`, `modeller/envanter.json`); ağırlıklar `make modeller` ile açık kayıttan yeniden iner |
| `anlatim/` | Baştan sona anlatım, görselleri, sonuç gezgini ve tanıtım filmi (`anlatim/video/`) |
| `yayin/` | Hugging Face'teki sayfaların ve kartların kaynağı; yayın klasörlerini `araclar/yayin.py` kurar |
| `docs/` | Tasarım, plan, ilkeler, matematik, kaynaklar, teknik notlar; `docs/arastirma_notlari/` her çalışmanın ayrıntılı notu |

## Sınırlılıklar ve özgünlük

- İddialar yalnız iki ön kayıtlı sınamaya dayanır; diğer bütün sayılar keşif niteliğindedir. İkisi de küçük modellerle (en büyüğü 5 milyar parametre), tek bir düzeltme tarifiyle ve uydurma kelimelerle yapıldı.
- Tasarım, yürütme ve çözümleme projenin içinde yapıldı; deneyi dışarıdan kimse yinelemedi, çalışmayı bir hakem incelemedi.
- Öngörünün gücü 20 adımlık provadan gelir, arkasındaki hesabın inceliğinden değil. Ön kayıttaki rakibi açık farkla geçti (6,2'ye karşı 11,5 puan); ama sonradan kurduğum daha güçlü rakiplerden aynı provaya bakan sade bir doğrusal model en az onun kadar iyi (5,2), sıfır adım öngörüsü de aynı kural çiftinin geçmiş ortalamasından ayırt edilemiyor (8,4'e karşı 8,8): `results/arac-sinama/taban.md`.
- Tutmayanları da raporladım: aracın ilk sürümü kendi sınavını geçemedi (`results/dev/k5_harita/beceri.md`), ikinci çalışmada sondaki yan etki öngörülemedi (`results/dev/k7_ozet.md`, D tablosu); ikinci sürümde de işe yaramayan denemeler var (`docs/arastirma_notlari/K13_arac.md`, bölüm 7). Aracın sınamasında bir beklenti tutmadı: öngörünün yüzde 95'lik aralığı dar kaldı (A3). En ağır bozulmaları olduğundan küçük öngördü; onarımda, etkiler küçük olduğu için, basit ortalamadan iyi olduğu gösterilemedi (`docs/arastirma_notlari/K14_arac_sinamasi.md`).
- Ayna formülü yayımlanmış bir formüldür (LEACE-Switch, arXiv:2605.05220). İlk adımdan öngörü, "önce bozulup sonra toparlanma" (kararlılık boşluğu, arXiv:2205.13452) ve sayı uyumunun diller arasında ortak kodlanması (arXiv:2410.06496) da bilinen fikirlerdir. Geçmiş koşulardan öngörü ve davranışı sabitleyen koruma terimi de öyle (`docs/07_KAYNAKLAR.md`, bölüm 0d). Projede yaptığım, bunları cevap anahtarı kesin bir düzenekte ölçmek, birleştirmek ve ön kayıtla sınamaktır. Ayrıntı: `docs/01_FIKIR.md`, bölüm 7.

## Lisans

© 2026 Emirhan Akçay. Projeyi kullanabilir, değiştirebilir ve paylaşabilirsin. Şartı, adımı ve lisans notunu korumak; metinlerde bir şey değiştirdiysen bunu belirtmek.

| Ne | Lisans |
|---|---|
| Kod ve araç: `nester/`, `experiments/`, `analysis/`, `araclar/`, `tests/`, ayar dosyaları | MIT ([LICENSE](LICENSE)) |
| Metinler, görseller ve ölçüm kayıtları: kök klasördeki belgeler, `docs/`, `anlatim/`, `resmi/`, `results/` | CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)) |
| `data/neutral/`: Vikipedi cümleleri | Vikipedi katkıcılarının: CC BY-SA 3.0 ve GFDL |
| `data/bench/`: ürün yorumları | veri kümesinin kendi lisansı: Apache-2.0 |
| `modeller/`: model ağırlıkları | her modelin kendi lisansı (`modeller/ENVANTER.md`); ağırlıklar yayımlanacak kopyaya konmaz |

Kaynak gösterirken: Emirhan Akçay, *NEŞTER*, 2026, https://github.com/emirhanakcay001-ai/nester (hazır biçimler: [CITATION.cff](CITATION.cff)).
