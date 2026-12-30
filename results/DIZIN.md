# Sonuç klasörlerinin dizini

Betik: `araclar/sonuc_dizini.py`; sayfa elle düzenlenmez. Açıklamalar betikteki listeden, sayılar kayıtların bildirimlerinden gelir. Sıra, çalışmanın sırasıdır: ön denemelerden doğrulayıcı deneye. Zamanlar UTC'dir (Türkiye saati = UTC + 3).

`results/dev/` ve `results/bench-dev*/` geliştirme koşularıdır: keşif niteliğindedir, kurulurken sonuçlara bakıldı. Projenin iddiası yalnız `results/bench-confirm/` altındaki doğrulayıcı deneye dayanır. İlk pilotların (23 Aralık) çıktıları betiklerinin yanındadır: `experiments/pilot/`.


## 1. Sınama takımından önceki denemeler

| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |
|---|---|---|---|---|---|---|---|---|
| `results/dev/g2_*` | G2: koruma metni neyi içeriyorsa düzeltme oraya yayılmıyor mu? | `experiments/g2_what_you_preserve.py` | 2 (40 KB) | 1 | 2026-12-23 11:55 | Tesla T4 | `c2f10a83` | `docs/01_FIKIR.md` |
| `results/dev/g3_*` | G3 (kalkan): koruma tek bir kardeş biçime verilince yayılma nasıl değişiyor? | `experiments/g3_shield.py` | 15 (3,1 MB) | 4 | 2026-12-23 12:02 → 2026-12-23 12:23 | Tesla T4, arm | `487c9418`, `cc110c56`, `e2c82a94` | `docs/01_FIKIR.md` |
| `results/dev/fig_g3_*` | G3'ün görselleri ve görselin sayıları | `analysis/fig_shield.py` | 8 (0,5 MB) |  |  |  |  | `docs/01_FIKIR.md` |

## 2. Ana sınama takımı: SpreadBench (geliştirme)

| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |
|---|---|---|---|---|---|---|---|---|
| `results/bench-dev/` | 14 modelde görev hücreleri, 5 tohum: yöntemler, plasebo, eşleştirilmiş karşıtlıklar | `python -m nester.bench.run` · `python -m nester.bench.report` | 2682 (20,0 MB) | 27 | 2026-12-23 13:09 → 2026-12-24 18:17 | Tesla T4, arm | `3ef601f7`, `97eaa6f7` | `docs/09_SPREADBENCH.md` |
| `results/bench-dev2/` | Aynı takımın, kod özeti değiştikten sonra ayrı klasörde koşan hücreleri (mGPT · Fince; ürün yorumunun eksik tohumları); iki klasörün birleşik sonuç tablosu: `karsitlik_birlesik_tablo.md` | `python -m nester.bench.run` · `analysis/bench_tablo.py` | 234 (1,3 MB) | 3 | 2026-12-24 23:24 → 2026-12-25 00:24 | Tesla T4 | `87f2e8ad` | `docs/09_SPREADBENCH.md` |

## 3. Keşif: öngörü, harita, kapsam, tekrarlanabilirlik

| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |
|---|---|---|---|---|---|---|---|---|
| `results/dev/k2_radar/` | K2: düzeltmeden önce öngörü (gradyan benzerliği) ön denemesi | `analysis/radar.py` | 16 (0,6 MB) | 13 | 2026-12-23 20:55 → 2026-12-23 21:18 | Tesla T4, x86_64 | `97eaa6f7` | `docs/arastirma_notlari/K2_radar_on_denemesi.md` |
| `results/dev/k3_harita/` | K3: harita deneyinin ilk hücreleri (düzeltme başka nereleri oynatıyor; yalnız eğitimin sonu) | `experiments/k3_harita.py` | 82 (2,4 MB) | 36 | 2026-12-24 04:52 → 2026-12-24 18:12 | Tesla T4 | `0bb95329`, `3ef601f7`, `d5fb706b`, `e2a686a7` | `docs/arastirma_notlari/K3_harita_ilk_sonuclar.md` |
| `results/dev/denetim/` | Yan etki denetim aracının örnek çıktısı (tek hücre) | `araclar/denetim.py` | 4 (42 KB) | 2 | 2026-12-24 21:24 → 2026-12-24 21:26 | arm | `87f2e8ad` | `docs/10_DENETIM_ARACI.md` |
| `results/dev/k4_kod_esdegerligi/` | Kod özeti değişince aynı işler aynı sayıyı veriyor mu? | `analysis/esdeger.py` | 23 (0,1 MB) | 3 | 2026-12-24 20:23 → 2026-12-25 08:17 | arm | `2b2cb303`, `3ef601f7`, `87f2e8ad` | `docs/09_SPREADBENCH.md` |
| `results/dev/k5_kapsam/` | Hangi model hangi kuralı biliyor (ölçümle)? | `analysis/kapsam.py` | 151 (0,7 MB) | 37 | 2026-12-24 21:10 → 2026-12-25 03:26 | Tesla T4 | `87f2e8ad` | `docs/arastirma_notlari/K5_uc_dilli_matris.md` |
| `results/dev/k5_harita/` | K5: üç dilli harita matrisi (fiil havuzu, ilgisiz çiftler, başka dilin kuralı, gerçek kelimeler, onarım) | `experiments/k3_harita.py` · `analysis/harita.py` · `analysis/beceri.py` | 195 (8,3 MB) | 92 | 2026-12-24 21:43 → 2026-12-25 07:37 | Tesla T4 | `87f2e8ad` | `docs/arastirma_notlari/K5_uc_dilli_matris.md` |
| `results/dev/k6_tekrar/` | Aynı kod ve tohumla iki koşu birebir aynı mı (katı belirli kip)? | `experiments/k6_belirli.py` | 93 (0,5 MB) | 26 | 2026-12-25 07:38 → 2026-12-25 09:07 | Tesla T4 | `2b2cb303`, `87f2e8ad` | `docs/09_SPREADBENCH.md` |

## 4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme

| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |
|---|---|---|---|---|---|---|---|---|
| `results/dev/k7_doz/` | Betiğin ilk denemesi (tek hücre) | `experiments/k7_doz.py` | 5 (2,4 MB) | 1 | 2026-12-25 14:28 → 2026-12-25 14:39 | Tesla T4 | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_ilk/` | İlk küme (ana kümeden önce koşan hücreler) | `experiments/k7_doz.py` | 74 (37,3 MB) | 21 | 2026-12-25 14:45 → 2026-12-25 16:37 | Tesla T4, arm | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_tam/` | Ana küme (geliştirme): duraklar, grup türüne göre yol, silinme anı öngörüsü | `experiments/k7_doz.py` · `analysis/doz.py` | 305 (182,8 MB) | 84 | 2026-12-25 16:56 → 2026-12-26 18:40 | Tesla T4, arm | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_kilitli/` | Kilitli sınama: geliştirme kümesinde bulunmayan modeller; öngörüler düzeltmelerden önce kaydedildi | `experiments/k7_doz.py` · `analysis/doz.py kilitli` · `analysis/kilit_denetim.py` | 163 (98,1 MB) | 42 | 2026-12-25 20:49 → 2026-12-26 09:43 | Tesla T4, arm | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_onar/` | Onarım yönü (bozuk kuralı geri getirme), küçük modeller | `experiments/k7_doz.py --yon onar` | 33 (9,3 MB) | 8 | 2026-12-25 23:14 → 2026-12-26 00:01 | arm | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_korumasiz/` | Sağlamlık: metin koruması kapalı | `experiments/k7_doz.py` · `analysis/doz.py karsilastir` | 13 (12,6 MB) | 3 | 2026-12-25 20:37 → 2026-12-25 21:28 | Tesla T4, arm | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_yavas/` | Sağlamlık: düşük öğrenme hızı | `experiments/k7_doz.py` · `analysis/doz.py karsilastir` | 13 (13,8 MB) | 3 | 2026-12-25 21:28 → 2026-12-26 17:38 | Tesla T4, arm | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_uzun/` | Sağlamlık: uzun eğitim (160 adımın ötesi) | `experiments/k7_doz.py --adimlar` | 14 (13,8 MB) | 3 | 2026-12-25 22:40 → 2026-12-26 16:55 | Tesla T4, arm | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_rutbe16/` | Sağlamlık: uyarlayıcının rütbesi 16 | `experiments/k7_doz.py` · `analysis/doz.py karsilastir` | 13 (12,7 MB) | 3 | 2026-12-25 22:37 → 2026-12-26 15:04 | Tesla T4, arm | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_tumkatman/` | Sağlamlık: uyarlayıcı bütün doğrusal katmanlarda | `experiments/k7_doz.py` · `analysis/doz.py karsilastir` | 15 (15,2 MB) | 4 | 2026-12-26 00:24 → 2026-12-26 20:11 | Tesla T4, arm | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_tekkatman/` | Sağlamlık: uyarlayıcı tek katmanda | `experiments/k7_doz.py` · `analysis/doz.py karsilastir` | 13 (12,5 MB) | 3 | 2026-12-26 00:33 → 2026-12-26 20:52 | Tesla T4, arm | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_veri2/` | Sağlamlık: başka uydurma kelimeler | `experiments/k7_doz.py` · `analysis/doz.py karsilastir` | 17 (18,3 MB) | 5 | 2026-12-26 00:01 → 2026-12-26 19:24 | Tesla T4, arm | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_tohum10/` | Sağlamlık: on tohum | `experiments/k7_doz.py` · `analysis/doz.py karsilastir` | 12 (21,8 MB) | 2 | 2026-12-26 00:36 → 2026-12-26 21:35 | Tesla T4, arm | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_yarim/` | Denetim: 32 bitte koşmuş üç hücre 16 bitte | `experiments/k7_doz.py --half` · `analysis/doz.py karsilastir` | 22 (14,1 MB) | 6 | 2026-12-26 10:48 → 2026-12-26 11:16 | Tesla T4 | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_phi32/` | Denetim: Phi-4-mini'nin iki hücresi A100'de 32 bitte | `experiments/k7_doz.py` · `analysis/doz.py karsilastir` | 11 (12,2 MB) | 2 | 2026-12-26 22:21 → 2026-12-26 22:46 | NVIDIA A100-SXM4-40GB | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_doz_donanim/` | Denetim: T4'te koşmuş iki hücre A100'de (kart türü sayıyı oynatıyor mu?) | `experiments/k7_doz.py` · `analysis/doz.py karsilastir` · `analysis/esdeger.py` | 12 (9,6 MB) | 2 | 2026-12-26 21:51 → 2026-12-26 22:07 | NVIDIA A100-SXM4-40GB | `2b2cb303` | `docs/arastirma_notlari/K7_doz_yanit.md` |
| `results/dev/k7_ozet.*` | Geliştirme koşularının başlık sayıları tek sayfada, kaynak dosyalarıyla | `analysis/k7_ozet.py` | 2 (0,2 MB) |  |  |  |  | `docs/arastirma_notlari/K7_doz_yanit.md` |

## 5. Dört göz: yayılmayı kuralın türü mü belirliyor, dil mi?

| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |
|---|---|---|---|---|---|---|---|---|
| `results/dev/k9_kapsam/` | Altıncı kuralı (İspanyolca sayı uyumu) hangi model biliyor? | `analysis/kapsam.py` | 23 (0,1 MB) | 5 | 2026-12-26 18:01 → 2026-12-27 00:11 | NVIDIA A100-SXM4-40GB, arm | `47f1bc9b` | `docs/arastirma_notlari/K9_kural_mi_dil_mi.md` |
| `results/dev/k9_esdeger/` | Yeni kodla eski sayılar aynı mı; yan yana koşu ile tek başına koşu aynı mı? | `analysis/esdeger.py` · `analysis/gorev_esdeger.py` | 8 (10,0 MB) | 2 | 2026-12-26 17:49 → 2026-12-27 00:20 | NVIDIA A100-SXM4-40GB, arm | `47f1bc9b` | `docs/arastirma_notlari/K9_kural_mi_dil_mi.md` |
| `results/dev/k9_kural_dil/` | Dört göz (geliştirme): kuralın türü × dil; beş model, üçer hücre | `experiments/k7_doz.py` · `analysis/k9_tablo.py` · `analysis/capraz_denetim.py` | 117 (88,6 MB) | 30 | 2026-12-26 22:49 → 2026-12-27 01:03 | NVIDIA A100-SXM4-40GB | `47f1bc9b` | `docs/arastirma_notlari/K9_kural_mi_dil_mi.md` |

## 6. Doğrulayıcı deneyin hazırlığı: provalar ve denetimler

| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |
|---|---|---|---|---|---|---|---|---|
| `results/dev/k8_hat_provasi*` | Resmî deney hattının mekanik provaları (atılacak kopyada, geliştirme modelleriyle; deney değildir, sayıları kullanılmaz) | `araclar/hat_provasi.py` | 12 (81 KB) |  |  |  |  | `resmi/README.md` |
| `results/dev/k10_ekran_karti_provasi/` | Asıl deneyden önce ekran kartında kısa prova: resmî komutlar, geliştirme modelleriyle ve başka kelime tohumuyla (deney değildir; sayılara bakılmaz) | `araclar/ekran_karti_provasi.py` | 4 (14 KB) |  |  |  |  | `resmi/README.md` |
| `results/dev/k11_kural_sinamasi/` | Karar kuralının sınaması (benzetim, ölçüm değil): ön kayıttaki birincil hipotezlerin kuralı fark yokken ne sıklıkla doğrulandı der; geliştirme verisiyle, asıl sonuçlar görülmeden | `analysis/kural_sinamasi.py` | 2 (10 KB) |  |  |  |  | `resmi/README.md` |
| `results/dev/k10_kart_denetimi*/` | Kart denetimi: A100'de koşmuş iki geliştirme hücresi başka kartta (ön kayıttaki kart verilmezse; kuralı resmi/sapmalar.md içinde, koşudan önce yazıldı) | `araclar/kart_denetimi.py` · `experiments/k7_doz.py` · `analysis/doz.py karsilastir` · `analysis/esdeger.py` | 11 (14,6 MB) | 2 | 2026-12-27 23:25 → 2026-12-27 23:37 | NVIDIA A100-SXM4-80GB | `47f1bc9b` | `resmi/sapmalar.md` |

## 7. Doğrulayıcı (asıl) deney

| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |
|---|---|---|---|---|---|---|---|---|
| `results/bench-confirm/` | Ön kayıtlı deney: kilitli kod, kuradan üretilen kelimeler, geliştirmede kullanılmamış modeller; hükümler `karar.md` içinde | `araclar/resmi_deney.py` · `araclar/resmi_sonuc.py` | 179 (92,6 MB) | 16 | 2026-12-28 00:53 → 2026-12-28 02:56 | NVIDIA A100-SXM4-80GB | `47f1bc9b` | `resmi/README.md` |

## 8. Doğrulayıcı deneyden sonra: yan etkiyi önleme denemeleri (keşif)

| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |
|---|---|---|---|---|---|---|---|---|
| `results/dev/k12_cok_dilli/` | İki koruma denemesi: koruma metnine başka dillerin metnini katmak ve riskli kuralın örneklerini eklemek, başka dildeki kurala sızmayı azaltıyor mu? (olağan tarif aynı makinede yeniden koştu) | `experiments/k12_cok_dilli_koruma.py` | 37 (82,4 MB) | 12 | 2026-12-28 05:09 → 2026-12-28 09:59 | Tesla T4 | `47f1bc9b` | `docs/arastirma_notlari/K12_cok_dilli_koruma.md` |

## 9. Aracın ikinci sürümü: geliştirme (keşif)

| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |
|---|---|---|---|---|---|---|---|---|
| `results/dev/k13_ozet.*` | Aracın geliştirme koşularının başlık sayıları: koruma, kapsam, onarım, istisnalar | `analysis/k13_ozet.py` | 2 (21 KB) |  |  |  |  | `docs/arastirma_notlari/K13_arac.md` |
| `results/dev/k13_ongoru/` | Öngörücünün sınaması (her model ailesi sırayla dışarıda), yayılmayı neyin belirlediği ve görseller | `analysis/k13_ongoru.py` · `analysis/fig_k13.py` | 11 (0,9 MB) |  |  |  |  | `docs/arastirma_notlari/K13_arac.md` |
| `results/dev/k13_koruma*` | Koruma tariflerinin yan yana denemeleri: aynı düzeltme, aynı kelimeler, değişen yalnız koruma (`k13_koruma` ilk denemeler; `k13_koruma2` ekran kartında 16 bit; `k13_koruma16` yarıda kesilen ilk deneme; `k13_koruma_mac` küçük model) | `experiments/k13_arac_gelistirme.py` · `analysis/k13_koruma.py` | 55 (23,7 MB) | 26 | 2026-12-28 19:39 → 2026-12-28 20:55 | Tesla T4, arm | `1255613e`, `424d7c9b`, `91fed12f`, `a6df2977`, `af1c6e7f`, `b6209b19` | `docs/arastirma_notlari/K13_arac.md` |
| `results/dev/k13_kapsam/` | Dar kapsam: yalnız tek biçim değişsin, kuralın öteki biçimleri yerinde kalsın | `experiments/k13_arac_gelistirme.py` · `analysis/k13_koruma.py` | 17 (5,7 MB) | 8 | 2026-12-28 20:15 → 2026-12-28 20:53 | Tesla T4, arm | `1255613e`, `34deef1f`, `424d7c9b`, `69f428ee` | `docs/arastirma_notlari/K13_arac.md` |
| `results/dev/k13_onarim*` | Modellerin gerçek hatalarının onarımı: tek biçim öğretildi, geri kalanı ölçüldü | `experiments/k13_arac_gelistirme.py` · `analysis/k13_ozet.py` | 34 (12,1 MB) | 17 | 2026-12-28 19:41 → 2026-12-28 21:06 | Tesla T4, arm | `41ebdcee`, `424d7c9b`, `91fed12f`, `af1c6e7f`, `b6209b19` | `docs/arastirma_notlari/K13_arac.md` |
| `results/dev/k13_istisna*` | Kurala uymayan gerçek kelimeler: listeyi korumanın, listede olan ve olmayan istisnalara etkisi (`k13_istisnasiz`: aracın son hâli, listesiz) | `experiments/k13_arac_gelistirme.py` · `analysis/k13_ozet.py` | 44 (15,1 MB) | 22 | 2026-12-28 20:06 → 2026-12-28 21:01 | Tesla T4, arm | `1255613e`, `34deef1f`, `41ebdcee`, `424d7c9b`, `763b6fa7`, `d4d53320` | `docs/arastirma_notlari/K13_arac.md` |
| `results/dev/k13_secim/` | Hangi biçimi öğretmeli? Bir kuralın her hatalı biçimi ayrı ayrı onarıldı ve sıfır adım öngörüsüyle karşılaştırıldı | `experiments/k13_arac_gelistirme.py` · `analysis/k13_secim.py` | 42 (10,1 MB) | 20 | 2026-12-28 20:56 → 2026-12-28 21:41 | arm | `41ebdcee`, `c1c13f3e`, `d823d2c6`, `e3b2e69d` | `docs/arastirma_notlari/K13_arac.md` |
| `results/dev/k13_teshis/` | Sınama için aday modellerin teşhisi: hangi kuralı biliyor, hangi biçimde yanlış yapıyor (eğitim yok; hücreler buradan mekanik kuralla seçildi) | `experiments/k13_teshis.py` | 23 (0,2 MB) | 22 | 2026-12-28 20:28 → 2026-12-28 21:28 | Tesla T4 | `424d7c9b`, `d4d53320`, `d823d2c6` | `resmi/arac/on_kayit.md` |
| `results/dev/k14_prova*` | Sınama betiğinin kilitten önceki provaları (geliştirme modelleri, başka kelimeler; deney değildir): `k14_prova` Mac'te, `k14_prova_kart` ekran kartında, enerji ölçümüyle; `k14_prova_surum` sınamadan sonraki küçük kod düzeltmesinin hiçbir sayıyı değiştirmediğini gösteren eş koşular | `experiments/k14_arac_sinamasi.py` | 23 (2,2 MB) |  |  |  |  | `resmi/arac/on_kayit.md` |

## 10. Aracın doğrulayıcı sınaması

| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |
|---|---|---|---|---|---|---|---|---|
| `results/arac-sinama/` | Ön kayıtlı sınama: kilitli araç, kuradan üretilen kelimeler, hiç eğitilmemiş model aileleri; hükümler `karar.md`, bağımsız yeniden hesap `capraz_denetim.md`, model model döküm `ek.md`, daha güçlü basit tahminlerle karşılaştırma `taban.md` içinde (`yarim/`: 16 bitte taşıp yarıda kalan tek kayıt) | `experiments/k14_arac_sinamasi.py` · `analysis/arac_karar.py` · `analysis/arac_capraz.py` · `analysis/arac_ek.py` · `analysis/arac_taban.py` | 196 (21,1 MB) |  |  |  |  | `docs/arastirma_notlari/K14_arac_sinamasi.md` |

## 11. Aracın örnek raporları

| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |
|---|---|---|---|---|---|---|---|---|
| `results/arac/` | Aracın komut satırından üretilmiş örnek teşhis, öngörü ve düzeltme raporları | `python -m nester.arac` | 20 (4,2 MB) |  |  |  |  | `docs/10_DENETIM_ARACI.md` |

## 12. Koşu günlükleri

| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |
|---|---|---|---|---|---|---|---|---|
| `results/kosu*.log` | Colab makinelerinin koşu günlükleri (her makinenin kendi numarasıyla; `kosu.log` en son indirilen) | `araclar/colab.py` | 20 (0,6 MB) |  |  |  |  | `docs/08_TEKNIK_NOTLAR.md` |
| `results/colab_emniyet.log` | Boşta kalan makineyi kapatan bekçinin kaydı | `araclar/colab.py emniyet` | 1 (1 KB) |  |  |  |  | `docs/08_TEKNIK_NOTLAR.md` |
