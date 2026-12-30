# NEŞTER aracı: öngör, düzelt, doğrula

Kod: `nester/arac/`. Testler: `tests/test_arac_*.py`. Bu, aracın ikinci sürümüdür (28–29 Aralık 2026). İlk sürüm (`araclar/denetim.py`) düzeltmenin ortasını öngörebiliyor, sonunda ne olacağını ise modele hiç bakmayan ortalamadan daha iyi söyleyemiyordu; yan zararı da yalnız gösteriyordu. İkinci sürümü bu iki eksiği kapatmak için baştan kurdum. Nasıl geliştirildiği: `arastirma_notlari/K13_arac.md`.

**Kurmadan denemek:** [canlı sayfa](https://huggingface.co/spaces/emirhanakcay/nester) aracı tarayıcıda, beş küçük modelle çalıştırır. **Yalnız aracı indirmek:** [emirhanakcay/nester](https://huggingface.co/emirhanakcay/nester) (yaklaşık 1 MB).

## Ne işe yarar

Deneyin sorusu şuydu: bir modelde tek bir biçim düzeltilince değişiklik nereye kadar gider? Araç bu soruyu tersinden kullanır. Nereye gideceğini **düzeltmeden önce** söyler, istenmeyen yere gitmesini **önler**, sonucu ayrı kelimelerde **doğrular** ve her adımın kaç **joule** harcadığını yazar.

| Adım | Ne yapar | Eğitim adımı |
|---|---|---|
| 1. Teşhis | Model hangi kuralı biliyor, hangi biçimde yanlış yapıyor? | 0 |
| 2. Sıfır adım öngörüsü | Yalnız özgün modelin puanlarına bakarak her grubun sonda kaç puan değişeceğini, hata payıyla söyler | 0 |
| 3. Prova öngörüsü | Gerçek düzeltmenin ilk 20 adımından sonra öngörüyü keskinleştirir | 20 |
| 4. Karar | Riskli kuralları seçer; neyin korunacağını belirler. Öngörü ve karar, düzeltmeden önce diske yazılır | 0 |
| 5. Düzeltme | Riskli bir şey yoksa provanın kaldığı yerden sürer, varsa korumayla başlar; iş bitince kendisi durur | en çok 160 |
| 6. Doğrulama | Sonucu, o ana dek hiç bakılmamış kelimelerde ölçer; uyarlayıcıyı ve raporu yazar | 0 |

## Nasıl çalıştırılır

Hangi kural bozuk?

```bash
.venv/bin/python -m nester.arac teshis --model Qwen/Qwen3-0.6B-Base
```

Düzeltirsem ne olur? (`--sifir`: hiç eğitim adımı atmadan)

```bash
.venv/bin/python -m nester.arac ongor --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

Düzelt ve doğrula:

```bash
.venv/bin/python -m nester.arac duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

`--bicim` verilmezse araç, kuralın en çok yanlış yapılan biçimini onarır. Hangi biçimin öğretileceğini öngörüye seçtirmeyi de denedim; rastgele seçmekten iyi çıkmadı, bu yüzden araca koymadım (`results/dev/k13_secim/secim.md`).

| Seçenek | Anlamı |
|---|---|
| `--kapsam kural` / `bicim` | Düzeltme bütün kurala yayılsın mı, yoksa **yalnız bu biçim** mi değişsin? |
| `--koru oto` / `hepsi` / `yok` / `kural+kural` | Neyin korunacağına öngörü mü karar versin? |
| `--istisna` | Kuralların bilinen istisna kelimeleri de korunsun (aşağıya bak) |
| `--yon onar` / `ters` | Doğrusunu öğret; ya da tersini öğret (dayanıklılık denemesi) |
| `--birlesik KLASÖR` | Düzeltilmiş modelin tamamını da yaz |
| `--duyarlik`, `--kelime`, `--tohum`, `--cikti` | 16/32 bit, uydurma kelimelerin tohumu, eğitim tohumu, çıktı klasörü |

Çıktılar: `<ad>.html` (rapor), `<ad>.md` (kısa tablo), `<ad>.json` ve `<ad>.npz` (bütün sayılar ve cümle cümle puanlar), `<ad>_uyarlayici/` (yaygın PEFT biçiminde uyarlayıcı; araç olmadan da kullanılır). Var olan bir kayıttan raporu yeniden üretmek için `python -m nester.arac rapor KAYIT.json`.

## Baştan sona bir örnek

Qwen3-0.6B, İspanyolca *bajo / baja* biçiminde yanlış yapıyor. `duzelt` komutunu ekran kartında (T4) koştum; rapor `../results/arac/Qwen3-0.6B-Base_es_gender_low_onar.md`:

- Düzeltilen biçimde yanlış %49 → %1, hiç gösterilmeyen öteki biçimlerde %9 → %1; başka kurallarda belirgin bozulma yok. 14 grupta öngörünün ortalama hatası 1,5 puan.
- Enerji: sıfır adım öngörüsü 64 J, prova öngörüsü 840 J, düzeltme 3,4 kJ, doğrulama 211 J.

Aynı komutu ekran kartı olmayan bir Mac'te `--birlesik` ile de koştum; iki dakika on beş saniye sürdü ve düzeltilmiş modelin tamamını diske yazdı. O modeli araçtan bağımsız olarak yeniden açıp teşhis ettim (kural başına 96 cümle):

| Biçim | Özgün model (yanlış %) | Düzeltilmiş model, diskten yeniden açılınca |
|---|---|---|
| bajo / baja (öğretilen) | 40 | 0 |
| nuevo / nueva, bueno / buena, alto / alta, completo / completa (hiç gösterilmeyen) | 2–6 | 0 |
| İspanyolca özne–fiil uyumu, altı biçim | 9–25 | 6–26 |
| Türkçe ünlü uyumu, beş biçim | 9–15 | 8–14 |
| İngilizce *do / does* | 6 | 13 |

Son satır belirgin kötüleşen tek biçimdi; İngilizce kuralın öteki beş biçimi yerinde kaldı. Ekran kartındaki koşunun 200 ayrı sınama kelimesinde aynı biçim %5'ten %7,5'e çıkmıştı: yön aynı, kayma küçük. Araç grupları ortalamasıyla izlediği için böyle tek biçimlik bir kaymayı raporda "değişmedi" diye gösterir (bkz. Sınırlılıklar). Kaynak: `../results/arac/Qwen3-0.6B-Base_teshis.json`, `../results/arac/Qwen3-0.6B-Base_es_gender_low_teshis.json`.

Tersini öğreten bir örnek (dayanıklılık denemesi; korumanın devreye girdiği hâl): `../results/arac/Qwen3-0.6B-Base_en_number_olagan_ters.md`.

## Öngörü nasıl hesaplanır

**Neye bakılır?** Her grup için, yalnız özgün modelden: bugünkü yanlış oranı ve J, iki sınıfın birbirinden ne kadar ayrı durduğu ve grubun **kırılganlığı** (puanları kendi ayrımının yarısı ya da tamamı kadar itilse kaç cümle yanlışa dönerdi). Provada buna, 10. ve 20. adımda grubun ve düzeltilen biçimin ne kadar oynadığı eklenir.

**Nasıl öngörülür?** Daha önce sonuna kadar izlediğim düzeltmelerin tablosundan (`nester/arac/ongoru_tablosu.npz`) bir Gauss süreci kurulur: yeni duruma benzeyen eski durumlarda ne olduysa onu ağırlıklı ortalar; benzer durum azsa hata payını büyütür. Ayarları az ve sabittir; ölçeklerini kendisi bulan daha karmaşık sürüm, görmediği model ailelerinde daha iyi çıkmadı (`results/dev/k13_ongoru/secim.md`).

**Hata payı nereden gelir?** Her model ailesini sırayla dışarıda bırakıp gerçek hataları ölçüyorum; aralıklar o hatalardan kurulur.

## Koruma nasıl çalışır

Düzeltme sürerken her adımda, korunan kuralların **ayrı kelimelerinden** 16 kısa cümle okunur ve modelin o cümlelerdeki özgün tercihi tutulur:

- **Doz cezası.** Tercih, kuralın kendi ayrımına oranla ne kadar geri gittiyse karesiyle cezalanır; karar değişmeden önce tepki verir.
- **Yönlü.** Yanlışa doğru kayma tam cezalanır, doğruya doğru kaymaya karışılmaz.
- **Zora odaklı.** Cümlelerin yarısı o ana dek en çok kayan kurallara ayrılır.

Dar kapsamda (`--kapsam bicim`) düzeltilen kuralın öteki biçimleri de korunur.

**Karar kuralı.** Başka bir kuralda 5 puandan çok bozulma olasılığı en az yüzde 20 ise o kural korunur. Koruma ucuzdur, kaçırılan zarar pahalıdır; eşik bu yüzden düşüktür.

## Enerji nasıl ölçülür

Joule, ekran kartının kendi enerji sayacından okunur; her evrenin başında ve sonunda karttaki işlerin bitmesi beklenir. İşlemci, bellek ve soğutma bu sayıya girmez. Sayaç yoksa (ör. Mac'te) alan boş kalır; tahmin yazılmaz. Sayaç bütün kartı ölçtüğünden, enerji yalnız kartta başka iş yokken yazılmış kayıtlardan okunmalıdır.

## Ne kadar güvenilir?

**Ön kayıtlı sınama.** Aracı kilitleyip hiç görmediği 18 modelde, kuradan üretilen kelimelerle sınadım (29 Aralık 2026; 89 düzeltme). Sekiz beklentinin yedisi doğrulandı, biri doğrulanmadı.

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

Okurken dört şey akılda tutulmalı. En ağır bozulmaları olduğundan küçük öngörür: 60 puan ve üstü bozulan 6 grupta öngörü ortalama 35,6, gerçekleşen 72,3 puandı (altısını da riskli bulup korudu). Onarımda etkiler küçüktür ve öngörü basit ortalamadan ayırt edilemez. Gerek görmediği için korumadığı 228 grubun 7'si korumasız düzeltmede en az 10 puan bozuldu. Son olarak, öngörünün gücü provadan gelir, hesabın biçiminden değil: aynı provaya bakan sade bir doğrusal model en az onun kadar iyidir (5,2'ye karşı 6,2 puan, ayırt edilemiyor), sıfır adım öngörüsü de aynı kural çiftinin geçmiş ortalamasından ayırt edilemez (8,4'e karşı 8,8). Kaynak: `results/arac-sinama/karar.md`, `results/arac-sinama/ek.md`, `results/arac-sinama/taban.md`; ayrıntılı not `arastirma_notlari/K14_arac_sinamasi.md`.

**Geliştirme verisi (keşif).** Her model ailesi öngörücüden sırayla çıkarılarak (13 aile, tersini öğretme): sondaki değişimde ortalama hata prova ile 5,0, sıfır adımda 6,2 puan; modele bakmayan ortalamanın hatası 9,3, "hiçbir şey değişmez" demenin 22,0. Yüzde 80'lik aralık yüzde 81, yüzde 95'lik yüzde 96 tuttu. Koruma, en çok bozulan başka kuralda zararı +44,7 [+26,7; +61,4] puandan −13,0 [−16,3; −10,1] puana indirdi (4 hücre). Tek biçimi onarmak, hiç gösterilmeyen biçimlerdeki hatanın yüzde 82 [72; 91] kadarını giderdi (13 hücre). Kaynak: `results/dev/k13_ongoru/sina.md`, `results/dev/k13_ozet.md`.

## Sınırlılıklar

- Araç yalnız kurulu altı kuralı ölçer (üç dilde ünlü uyumu, iki dilde sayı uyumu, İspanyolcada cinsiyet uyumu). Genel bir güvenlik belgesi değildir.
- Öngörücü tek bir düzeltme tarifinden öğrendi (rütbe 4 LoRA, 160 adım, sıradan metin koruması). Bambaşka bir tarifte geçerliliği sınanmadı.
- Gruplar biçimlerin ortalamasıyla izlenir; bir kuralın tek biçimindeki kayma ortalamanın içinde kaybolabilir. Biçim biçim bakmak için düzeltilmiş modele `teshis` uygulanır.
- Öngörü, **korumasız** düzeltmenin sonucunu söyler; korumanın sonucu doğrulama adımında ölçülür.
- Dar kapsam her modelde aynı ölçüde çalışmaz: geliştirmede Qwen3-0.6B'de kuralın öteki biçimleri hiç bozulmadı, GPT-2'de ise bozulma ancak üçte bir azaldı.
- İstisna kelimeler (*saat-ler*, *el problema*) kural güçlenince bozulabilir. Listeyi korumak listedekileri kurtarır; listede olmayanlara etkisi kurala göre değişti (ünlü uyumunda onlara da yaradı, İspanyolca cinsiyette onları bozdu). Bu yüzden varsayılan olarak kapalıdır; araç istisnaları her raporda ayrıca ölçer.
- Koruma ve öngörü fikirleri tek tek yeni değildir; bkz. `07_KAYNAKLAR.md` bölüm 0d.

## Deney kayıtlarının raporu (ilk sürüm)

`araclar/denetim.py`, doz–yanıt deneyinin kayıtlarını okumayı sürdürür: önce → silinme anı → en kötü an → hedef anı → son. Model gerekmez:

```bash
.venv/bin/python araclar/denetim.py rapor results/dev/k7_doz_tam/Qwen3-0.6B-Base_tr_harmony_ters.json
```

Aynı betik `onizle` ve `kos` ile o deneyin ön izlemesini ve düzeltmesini de koşar; `ozet`, `experiments/k3_harita.py` kayıtlarındaki eski ön bakışı değerlendirir. Terimleri:

| Terim | Anlamı |
|---|---|
| Doz | Düzeltilen biçimin sınıf ayrımındaki değişim, kendi özgün ayrımına oranla. 1 = o biçimde kural silindi, 2 = tam ters döndü. Onarımda 1 = ayrım iki katına çıktı |
| Pay | Bir grubun aldığı doz / düzeltilen biçimin aldığı doz |
| Silinme anı | Düzeltilen biçimin dozunun 1'i ilk aştığı an |
| En kötü an | Grubun yol boyunca en çok bozulduğu ölçüm adımı; adım öteki tohumlardan seçilir, değer o tohumdan okunur |
| Hedef anı | Düzeltilen biçimde J ≤ −0,9 (ters öğretme) ya da J ≥ 0,9 (onarım) |

Doğrulayıcı deneyde bu sürümün kısa provası, silinme anında modele bakmayan ortalamadan daha isabetli çıktı (D8a: tuttu); tek adımlık ön izlemenin farkı ayırt edilemedi (D8b; `results/bench-confirm/karar.md`). Ayrıntılı sınaması ve sınırları: `arastirma_notlari/K7_doz_yanit.md`; başlık sayıları: `results/dev/k7_ozet.md`.
