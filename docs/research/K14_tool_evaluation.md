# K14: Aracın ön kayıtlı sınaması

**Tarih:** 29 Aralık 2026 (kilit 01:02, koşu 01:23–08:24). **Tür:** doğrulayıcı; kurallar sonuçlardan önce yazıldı (`preregistration/tool/on_kayit.md`). Bölüm 5 ve sonrasındaki dökümler betimleyicidir: sonuçlar görüldükten sonra eklendi, hüküm değiştirmez.
**Kod:** `experiments/k14_arac_sinamasi.py`, `analysis/arac_karar.py` (hükümler, kilitli), `analysis/arac_capraz.py` (bağımsız yeniden hesap), `analysis/arac_ek.py` (döküm), `analysis/arac_taban.py` (daha güçlü rakipler), `analysis/fig_arac.py`. **Sonuçlar:** `results/tool-evaluation/`.

## 1. Ne sınandı

Aracı (`nester/tool/`, sürüm 2.0) projede hiç eğitilmemiş 18 modelde, 89 düzeltmede denedim. Modeller 0,12 ile 5,03 milyar parametre arasında; sekizi 2025'te ya da sonra çıkan ailelerden: Gemma 4, Qwen3.5, Ministral 3, Apertus 1.1, Granite 4.1, SmolLM3, Nanbeige4 ve HPLT. Hangi modelde hangi biçimin düzeltileceğini bir kural seçti; kelimeleri, kilitten on dakika sonra yayımlanan açık bir rastgele sayı belirledi.

Her düzeltme iki kez yapıldı: araçla ve araçsız (korumasız, 160 adım). Öngörü ve karar, düzeltme başlamadan diske yazıldı.

## 2. Hükümler

| | Beklenti | Hüküm | Sayılar |
|---|---|---|---|
| A1 (birincil) | Prova öngörüsü, modele bakmayan ortalamadan isabetli | **doğrulandı** | hata 6,2 puan, ortalamanınki 11,5; fark +5,3 [+3,8; +6,9] |
| A2 | Hiç eğitim yapmadan verilen öngörü de | **doğrulandı** | hata 8,4 puan; fark +3,1 [+1,0; +5,2] |
| A3 | Öngörünün aralıkları dürüst | **doğrulanmadı** | yüzde 80'lik aralık %78 tuttu; yüzde 95'lik %87 (gereken en az %88) |
| A4 (birincil) | Gerçek hata giderilir, düzeltme gösterilmeyen biçimlere yayılır | **doğrulandı** | öğretilen biçimde yanlış %31,7 → %0,3; ötekilerde azalma 14,5 [11,6; 17,4] puan |
| A5 (birincil) | Öngörünün seçtiği koruma zararı önler | **doğrulandı** | korunan kurallarda araçsız +16,2, araçla −7,8 puan; fark 24,1 [17,7; 30,4] |
| A6 | Onarımda başka kurallar zarar görmez | **doğrulandı** | 5 puan ve üstü bozulan grup %0,8 |
| A7 | Öngörmek, denemekten çok daha az enerji ister | **doğrulandı** | sıfır adım %2,5 [2,2; 2,7], prova %25,1 [21,2; 28,9] |
| A8 | İstenirse yalnız tek biçim değişir | **doğrulandı** | kuralın geri kalanında araçsız +73,7, araçla −0,4 puan; fark 74,1 [62,2; 86,0] |

Üç birincil hipotezin Holm düzeltmeli p değerleri 0,001'in altında. HPLT modelleri tek aile sayılınca da, geliştirmede akrabası bulunan üç aile çıkarılınca da hiçbir hüküm değişmiyor (`results/tool-evaluation/karar.md`). Hükümlerin baktığı 120 sayı, ham puanlardan ayrı bir kodla yeniden hesaplandı; fark yok (`results/tool-evaluation/capraz_denetim.md`).

Üç hücre giriş koşulunu geçemedi ve hükümlere girmedi: TinyLlama'nın iki, HPLT İspanyolca'nın bir hücresi (kör kelimelerde model o biçimi yeterince bilmiyordu).

## 3. Projenin ana sorusuna ne ekliyor?

Projenin sorusu şuydu: tek bir biçim düzeltilince değişiklik nereye kadar gider, bunu ne belirler?

**Korumasız düzeltmede kural ile tek biçim ayrılmıyor.** Tersini öğretince kuralın geri kalanı ortalama 73,7 puan bozuldu; doğrusunu öğretince hiç gösterilmeyen biçimlerdeki hatanın yüzde 84 [73; 94] kadarı gitti (`results/tool-evaluation/ek.md`).

**Ama bu bir zorunluluk değil.** Aynı düzeltme, ayrı kelimelerde küçük bir koruma terimiyle yapılınca kuralın geri kalanı yerinde kalıyor. Model tek biçimi ayrı değiştirebiliyor; yalnız kendi hâline bırakılınca bunu yapmıyor. Geliştirmede bu konuda emin değildim, ön kayda da öyle yazmıştım: GPT-2'de koruma zayıf kalmıştı. Büyük modellerde güçlü çıktı.

**Yayılma önceden görülebiliyor.** Kuralın düzeltilene benzerliği ile özgün modeldeki sağlamlığı birlikte, eğitimden önce söylenebilecek kadar bilgi taşıyor.

## 4. Tutmayan: hata payı

Yüzde 80'lik aralık beklendiği gibi davrandı (%78). Yüzde 95'lik aralık dar kaldı: on sekiz modelin ortalamasında %87 tuttu, eşik %88'di. Fark tek puan, ama kural kuraldır. Açık birkaç modelde toplanıyor: GPT-2 İspanyolca'da %42, Nanbeige4'te %70, AMD OLMo'da %76. 327 grubun 35'i aralığın dışında kaldı; 22'sinde bozulma öngörülen üst sınırı aştı, 13'ünde alt sınırın altında kaldı. 35'in 20'si sınırı 2 puandan az aştı (`results/tool-evaluation/ek.md`). Yani aralık çoğu zaman kıl payı, çoğunlukla da üstten kaçırıyor. Nedenini sınamadım.

Pratik sonucu: yüzde 95'lik aralığın dışına çıkma, yirmide bir yerine yaklaşık sekizde bir oluyor.

## 5. Zayıf kaldığı yerler (betimleyici)

- **En ağır bozulmaları küçük görüyor.** Başka bir kuralın 60 puan ve üstü bozulduğu 6 grupta öngörü ortalama 35,6, gerçekleşen 72,3 puandı. Araç bu grupların hepsini riskli bulup korudu; yönü bildi, boyu eksik söyledi.
- **Onarımda öngörü bir şey katmıyor.** Doğrusu öğretilirken etkiler küçük ve birbirine benzer: öngörünün hatası 2,5, ortalamanınki 2,8 puan; fark ayırt edilemiyor (+0,3 [−0,1; +0,7]).
- **Öngörücünün biçimi üstünlük sağlamıyor; işi prova yapıyor.** Ön kayıttaki rakip, benzer grupların ortalamasıydı (hata 11,5). 30 Aralık'ta aynı geliştirme tablosundan daha güçlü rakipler kurdum ve aynı satırlarda sınadım (`results/tool-evaluation/taban.md`). Aynı provaya bakan sade bir doğrusal model en az aracın kendisi kadar iyi çıktı: 5,2'ye karşı 6,2 puan, fark ayırt edilemiyor (−0,9 [−2,1; +0,2]). Aynı kural çiftinin geçmiş ortalaması da modele bakmadan 8,8 puana iniyor; provalı araç ondan 2,6 [0,2; 5,0] puan isabetli, sıfır adımlı araç ise ayırt edilemiyor (8,4'e karşı 8,8). Geliştirmede durum başkaydı: her aile sırayla dışarıdayken provada araç 6,1, doğrusal model 9,0 puan yanılıyordu; Gauss sürecini o gün bu yüzden seçmiştim. Yeni modellerde bu üstünlük görülmedi. Hükümler değişmez, ama doğru okuma şudur: sonucu haber veren şey yirmi adımlık provadır, arkasındaki hesabın inceliği değil.
- **Sıfır adım her modelde iyi değil.** 18 modelin 15'inde ortalamayı geçti; TinyLlama'da belirgin kötüydü (26,9'a karşı 16,8 puan). Prova 18'inin 18'inde geçti.
- **Kaçan zararlar var.** Aracın korumaya gerek görmediği 228 grubun 7'si korumasız düzeltmede en az 10 puan bozuldu. Qwen3.5'te Fince ünlü uyumu bunlardan biriydi ve dar kapsamlı düzeltmede araçla daha da kötüleşti (+17,5; araçsız +10,5). GPT-2 İspanyolca'da İngilizce kuralının bozulacağı hiç görülmedi (+13,8).
- **İstisnalar.** Kurala uymayan gerçek kelimelerde onarımdan sonra yanlış araçla +3,4 [−2,1; +8,9] puan; sıfırdan ayrılmıyor, ama iyi haber de değil.

## 6. Enerji

Hepsi aynı tür kartta (Tesla T4), kartta başka iş yokken ölçüldü. Bir düzeltmeyi deneyip sonucunu ölçmek modele göre 0,74 ile 19,24 kilojoule tuttu; sıfır adım öngörüsü 16 ile 727 joule.

Aracın uçtan uca çalışması (öngörü, koruma, düzeltme, durma yoklamaları, doğrulama), korumasız tek bir denemenin 1,11 [0,97; 1,24] katı. Yani koruma ve öngörü neredeyse kendi masrafını çıkarıyor, çünkü araç işi bitince duruyor (tersini öğretmede ortalama 115., onarımda 98. adımda; olağan tarif 160 adım). Asıl kazanç denemenin hiç yapılmaması durumunda: sonuç kabul edilemez görünüyorsa, bunu öğrenmenin bedeli denemenin kırkta biri.

HPLT modellerinde provanın payı yüksek çıktı. Kuralın belirteçlerini bulmak için bütün sözlük taranıyor ve bu kelime bölücüde tarama iki dakika sürüyor; kart bu sırada boşta beklese de enerji harcıyor. Sınamadan sonra bu taramanın yinelenmesini önledim (`preregistration/tool/sapmalar.md`, Not 3).

## 7. Sınırlılıklar

- Altı dilbilgisi kuralı, tek bir düzeltme tarifi (LoRA, rütbe 4), en çok 5 milyar parametre.
- Hücre başına tek eğitim tohumu. Belirsizlik model ailelerinden geldiği için böyle seçtim (`results/dev/k13_forecast/sina.md`); tek tek modellerin sayıları bu yüzden gürültülüdür.
- Ters yöndeki düzeltmeler gerçek bir istek değil, dayanıklılık denemesidir. Gerçek kullanıma en yakın kısım onarımdır; orada aracın katkısı öngörü değil, onarımın kendisi ve doğrulamasıdır.
- "Korumasız düzeltme" benim olağan tarifimdir; sıradan metin koruması onda da vardır. Başka birinin tarifiyle karşılaştırma yapmadım.
- Tasarım, yürütme ve çözümleme projenin içinde yapıldı; dışarıdan kimse yinelemedi.
