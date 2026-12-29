# Matematik: aynadan ölçüye

Bu belgede projenin bütün formüllerini sırayla kuruyorum. Her önerme için ne dediğini, neden önemli olduğunu ve ispat ipucunu veriyorum; ispatlar alıştırma olarak bırakılmıştır. Önermelerin hepsi `tests/test_geometry.py` içinde, aracın formülleri `tests/test_arac_ongoru.py` ve `tests/test_arac_duzeltme.py` içinde sayısal olarak denetleniyor.

**Bu formüller yeni değildir.** Bölüm 3'teki eğik ayna, LEACE-Switch adıyla yayımlandı (MidSteer, arXiv:2605.05220); silme formülü LEACE'tir (arXiv:2306.03819). Projede ayna yalnız **cetveldir**: sonucu önceden bilinen bir müdahale uygulayıp ölçünün doğru okuduğunu denetler.

| Bölüm | Bugün nerede kullanılıyor |
|---|---|
| 1–4 | SpreadBench'in cetveli (`mirror`, `erase`; γ = 0,3 ve λ = 1 sabit) |
| 5–7 | İlk pilotlardan kalan araçlar; sonraki deneylerde kullanılmıyor |
| 8 | Aynanın neden tam −1 vermediğini açıklar |
| 9–10 | Karar ölçüsü, düzeltmenin kaybı ve istatistik: projenin sonuçları bunlara dayanır |
| 11 | Aracın öngörüsü, hata payı, karar kuralı ve koruması |

Gereken ön bilgi: vektör, iç çarpım, matris çarpımı, ortalama, varyans. Formülleri önce iki boyutta düşünmek kolaylaştırır; hepsi boyuttan bağımsızdır.

## 1. Sahne

- Modelin bir katmanında, gövdenin son belirtecindeki vektöre **x** diyelim (GPT-2'de 768, Qwen3-0.6B'de 1.024 sayı).
- Örnekler iki sınıfa ayrılır: Türkçe ve Macarcada son ünlüsü kalın / ince kelimeler, İngilizcede çoğul / tekil özneler, yorumlarda olumlu / olumsuz metinler.
- Sınıf ortalamaları μ₁ ve μ₀; **fark** δ = μ₁ − μ₀; **orta nokta** m = (μ₁ + μ₀)/2.
- Sınıf içi dağılımı **kovaryans matrisi** Σ özetler: Σ, vektörlerin ortalama çevresinde hangi yönlerde ne kadar saçıldığını söyler.

Bütün düzenlemeler şu tek biçimdedir:

  **x′ = x + u · (w·(x − m)) + c**

Burada w·(x − m) bir sayıdır ("x, orta noktanın hangi yanında ve ne kadar uzakta?"), u bu sayıyla çarpılıp x'e eklenen vektördür, c sabit bir kaydırmadır. Doğrusal kısmı A = I + u wᵀ olan, rütbesi 1 bir değişikliktir.

## 2. Düz ayna

Birim vektör d = δ/‖δ‖ olsun. Orta noktadan geçen ve d'ye dik düzleme göre yansıma:

  x′ = x − 2 ((x − m)·d) d

Bu, genel biçimde u = −2δ ve w = δ/‖δ‖² demektir.

**Alıştırma 1.** R = I − 2ddᵀ için R·R = I olduğunu göster (ayna iki kez uygulanınca hiçbir şey değişmez).

**Alıştırma 2.** μ₁'in μ₀'a, μ₀'ın μ₁'e gittiğini göster. İpucu: μ₁ − m = δ/2.

**Alıştırma 3.** Yansımanın uzunlukları koruduğunu göster: ‖R v‖ = ‖v‖.

**Neden yetmeyebilir?** İki boyutta eğik, uzun bir elips düşünelim. Düz ayna elipsin merkezini doğru yere taşır ama elipsi "ters yöne yatırır". Yansıyan kelimeler diğer sınıfın merkezindedir ama diğer sınıfın kelimelerine benzemez. Pilotta bunun bedeli görüldü: GPT-2'nin 8. katmanında düz aynanın yan etkisi eğik aynanın beş katıydı.

## 3. Eğik ayna

  x′ = x − 2δ (w·(x − m)),  **w = Σ⁻¹δ / (δᵀΣ⁻¹δ)**

Kısaltma: q = δᵀΣ⁻¹δ (iki sınıfın, dağılımın biçimine göre ölçülmüş uzaklığının karesi).

**Önerme 1 (ortalamalar yer değiştirir).** T(μ₁) = μ₀ ve T(μ₀) = μ₁.

İpucu: önce w·δ = 1 olduğunu göster; sonra μ₁ − m = δ/2'yi yerine koy.

**Önerme 2 (dağılımın biçimi korunur).** A = I − 2δwᵀ için AΣAᵀ = Σ.

İpucu: çarpımı aç, dört terim çıkar. İki ara sonuç işini görür: Σw = δ/q ve wᵀΣw = 1/q.

**Önerme 3 (kendi tersidir).** A·A = I.

İpucu: (I − 2δwᵀ)² = I − 4δwᵀ + 4δ(wᵀδ)wᵀ.

**Önerme 4 (teklik).** Ortalamaları değiştiren (w·δ = 1) rütbe-1 dönüşümler içinde kovaryansı koruyan yalnızca budur.

İpucu: AΣAᵀ = Σ koşulu δ(Σw)ᵀ + (Σw)δᵀ = 2(wᵀΣw)δδᵀ verir. Buradan Σw'nin δ'ya paralel olması gerektiğini çıkar.

**Sonuç.** İki sınıf ortak kovaryanslı normal dağılımlarsa, eğik ayna sınıf 1'in dağılımını tam olarak sınıf 0'ın dağılımına taşır, sınıf 0'ınkini de sınıf 1'inkine. Gerçek modelde varsayım yaklaşık tutar; ne kadar tuttuğu ölçülecek bir şeydir (ikiz tutarlılığı).

**Alıştırma 4.** Σ = I alırsan eğik aynanın düz aynaya indiğini göster.

## 4. w'nun ikinci anlamı ve korumalı ayna

**Önerme 5 (en az gürültüyle okuma).** "w·δ = 1" koşulu altında wᵀΣw'yu en küçük yapan vektör w = Σ⁻¹δ/q'dur.
Anlamı: w, sınıf farkını tam 1 birim okur ve sınıf içi saçılmayı en az duyar.
İpucu (Lagrange): L(w, ν) = wᵀΣw − ν(w·δ − 1). w'ya göre türev: 2Σw = νδ.

**Korumalı ayna.** Sıradan metindeki vektörler için de w·(x − m) sıfır değildir; ayna onları da iter ve yan etki doğar. Çare aynı önermeden gelir: en küçük yapılacak şeye sıradan metnin katkısını ekle.

  N = sıradan metin konumlarında (x − m)(x − m)ᵀ ortalaması,  **w_λ = (Σ + λN)⁻¹δ / (δᵀ(Σ + λN)⁻¹δ)**

λ = 0 eğik aynadır; λ büyüdükçe w, sıradan metnin hiç saçılmadığı yönlere çekilir. λ, başarı ile yan etki arasındaki ayardır.

**Alıştırma 5.** Önerme 5'i Σ yerine C = Σ + λN ile yeniden yaz. Hangi büyüklük en küçük yapılıyor?

**Büzme (γ).** Kelime sayısı boyuttan azsa Σ'nin tersi alınamaz ya da çok oynak olur. Bu yüzden Σ_γ = (1 − γ)S + γ (iz(S)/d) I kullanılır (S: örneklem kovaryansı, d: boyut). γ = 1 düz ayna, γ → 0 tam eğik ayna. γ doğrulama kümesinde seçilir.

## 5. Çıkış matrisine birebir yazma

Modelin son adımı: logitler = W x + b. Dönüşümü x'e uygulamak yerine W'ya gömebiliriz.

**Önerme 6.** Her x için W(x + u(w·(x − m)) + c) + b = W₂x + b₂; burada

  **W₂ = W + (Wu)wᵀ**,  b₂ = b + Wc − (Wu)(w·m).

İpucu: sol tarafı aç; x'e bağlı terimleri ve sabitleri ayır.
Sonuç: değişiklik rütbe-1'dir (bir sütun vektörü çarpı bir satır vektörü). Kanca yoktur; kural artık ağırlık dosyasındadır. Önerme 3 nedeniyle aynı yazma ikinci kez yapılırsa W geri gelir.

Pilotta denetlendi: kancalı ve yazılmış modelin logitleri arasındaki en büyük fark yuvarlama düzeyinde.

Uygulama notu: GPT-2'de çıkış matrisi giriş gömme matrisiyle aynı bellektir; yazmadan önce ayrılmalıdır, yoksa giriş de değişir.

## 6. Orta katmanda yazma

Orta katmanda "vektörü vektöre taşıyan" serbest bir doğrusal ağırlık yoktur; bu yüzden birebir yazılamaz. Bunun yerine katmandaki MLP'nin çıkış matrisine küçük bir ek yapılır.

- MLP'nin gizli vektörü h olsun (GPT-2'de 3.072 sayı). MLP çıkışı h·W_ç + b_ç'dir ve katmanın vektörüne eklenir.
- İstenen ek: Δ = u · s, burada s = w·(x − m) bir sayıdır.
- s'yi h'den okuyan bir q vektörü aranır: s ≈ h·q + q₀ (en küçük kareler; ağırlıklı, büzmeli).
- O zaman **ΔW_ç = q uᵀ** ve Δb_ç = q₀u + c. Yine rütbe-1.

Normal denklemler: (HᵀΩH + κI) q = HᵀΩ s. Burada H gizli vektörlerin, s hedef sayıların dizisi, Ω ağırlıklardır (kelime konumları ve sıradan metin konumları dengelenir).

Yaklaşıklığın kalitesi R² ile ölçülür: pilotta hesap konumlarında 0,99, ayrı konumlarda 0,85–0,98.

**Alıştırma 6.** ΔW_ç = q uᵀ matrisinin rütbesinin neden 1 olduğunu açıkla.

## 7. Kademeli düzeltme

Bir katman düzenlendikten sonra sonraki katmanlar özelliği kısmen yeniden üretebilir. Sonraki katmanda ölçülen yeni fark δ′, yeni orta nokta m′, yeni okuma yönü w′ olsun; düzenlenmemiş modeldeki değerler δ⁰ ve m⁰.

**Önerme 7.** T(x) = x − (δ⁰ + δ′)(w′·(x − m′)) + (m⁰ − m′) dönüşümü, şimdiki sınıf-1 ortalamasını özgün sınıf-0 ortalamasına, şimdiki sınıf-0 ortalamasını özgün sınıf-1 ortalamasına taşır.

İpucu: şimdiki sınıf-1 ortalaması m′ + δ′/2'dir ve w′·δ′ = 1.
İki uç durum: önceki katman hiçbir şey yapmamışsa (δ′ = δ⁰) tam ayna; işi bitirmişse (δ′ = −δ⁰) sıfır düzeltme.

## 8. Neden %100 değil?

Model eki bir logit farkına bakarak seçer: D(x) = g·x + g₀ (g, iki ek adayının çıkış satırlarının farkı). Sınıf 1'den bir kelime x = μ₁ + ε olsun (ε: o kelimeye özgü sapma).

**Önerme 8.** Aynadan sonra D(x′) = D(μ₀) + g·ε − 2(g·δ)(w·ε).

İpucu: w·(x − m) = 1/2 + w·ε ve D(μ₁) − D(μ₀) = g·δ.

Okuma: yansıyan kelimenin kararı, diğer sınıfın ortalama kararı ile iki gürültü teriminin toplamıdır. Birinci terim (g·ε) kelimenin kendi sapmasıdır ve ayna onu çevirmez. İkinci terim aynanın kattığı gürültüdür; Önerme 5 gereği eğik ayna tam bunu en küçük yapar. Çevirme, gürültü |D(μ₀)|'ı aşmadığında başarılı olur. Bu, çevirme oranının neden 1'in altında kaldığını ve hangi kelimelerde başarısız olacağını (ortalamadan uzak, ek tercihi zaten zayıf kelimeler) önceden söyler; sınanabilir bir öngörüdür.

## 9. Karar ölçüsü, düzeltmenin kaybı ve karşıtlıklar

**J (Youden).** Bir biçim için puan s = log P(birinci seçenek) − log P(ikinci seçenek). Eşik τ, özgün modelde iki sınıfın ortalama puanlarının ortasıdır ve düzeltmeden sonra **değiştirilmez**.

  J = P(s > τ | sınıf 1) − P(s > τ | sınıf 0)

**Alıştırma 7.** Hep aynı cevabı veren modelin J'sinin 0 olduğunu göster.

**Alıştırma 8.** Sınıflar eşit sayıdaysa doğruluk = (1 + J)/2. J = −1 hangi doğruluğa karşılık gelir?

**Alıştırma 9.** ρ = (düzeltmeden sonraki sınıf farkı) / (önceki sınıf farkı). Bütün puanları τ'nun üstünde kalan ama sırası ters dönen bir örnek kur: ρ negatif, J sıfır çıksın. Karar ölçüsünün neden J olduğunu bu örnekle anlat.

**Yalnız çıkış geometrisi (`head`).** Dokunulan çiftin çıkış satırları a ve b olsun, u = a − b. Son vektör h, u boyunca yansıtılır:

  h′ = h − 2 (u·h − τ) u / (u·u)

**Alıştırma 10.** Dokunulan biçimin yeni puanının 2τ − s olduğunu göster (tam ters). Çıkış satırları farkı v olan bir kardeşin puanı ne kadar değişir? (Cevapta u·v görünmeli: benzemeyen kardeş değişmez.)

**Düzeltmenin kaybı (LoRA).** Üç terim toplanır: (1) dokunulan biçimde ters cevabı öğreten çapraz entropi; (2) kuralın geçmediği sıradan metinde özgün modele yakın kalma (KL sapması); (3) varsa k koruma örneğinde, iki seçenek arasındaki tercihi özgün modeldeki gibi tutma (iki seçenekli KL). Plasebo korumada üçüncü terim aynen vardır, ama kuralla ilgisiz bir sözcük çiftini korur.

**Karşıtlıklar.** Hepsi aynı biçimde ve aynı eğitim tohumunda, fark olarak hesaplanır:

- yayılma = −J (kardeşler, korumasız düzeltme)
- kendi etkisi = J_f (koruma f'de) − J_f (plasebo); en çok 2 olabilir (−1'den +1'e)
- taşma = J_f (koruma başka kardeşte) − J_f (plasebo)

**Alıştırma 11.** Neden doğrudan "korumalı − korumasız" değil de "korumalı − plasebo" farkına bakıyoruz?

## 10. İstatistik (kısa)

- **Birim eğitim tohumudur.** Aynı eğitimden çıkan 400 cümle bağımsız 400 deney değildir. Önce her tohum için tek sayı bulunur, sonra tohumlar üzerinden t aralığı kurulur: ortalama ± t · (standart sapma / √n). Beş tohumda t ≈ 2,78; üçten az tohumda aralık verilmez.
- **Eşleştirme.** Aynı tohumda iki koşulun farkı alınınca tohuma özgü oynama büyük ölçüde sadeleşir (`nester/bench/report.py`, `contrasts`).
- **Oran aralığı.** n kelimeden k tanesi döndüyse kesin aralık Clopper–Pearson'dır (`stats.clopper_pearson`). Örnek: 24'te 0 için üst sınır 1 − 0,025^(1/24) ≈ 0,14.
- **Çok hipotez.** Birden çok hipotez birlikte sınanıyorsa p değerleri Holm yöntemiyle düzeltilir (`stats.holm`).
- **"Fark yok" demek.** Farkın anlamlı çıkmaması "fark yok" demek değildir; önceden bir pay yazılır ve etkinin o payın içinde kaldığı sınanır.
- **Gizli etken.** Bütün modellerde görülen bir ilişki, model aileleri ayrı ayrı bakıldığında kaybolabilir. `analysis/explore.py` bu yüzden aile aile de hesaplar; gerçek bir örneği `arastirma_notlari/K1_kesif_notlari.md` içinde.

## 11. Aracın matematiği: öngörü ve koruma

Kod: `nester/arac/ongoru.py`, `nester/arac/duzeltme.py`. Ne işe yaradığı: `10_DENETIM_ARACI.md`.

**Birim.** Öngörülen şey, bir grubun yanlış oranındaki değişimdir: Δ (puan). Büyük etkilerin hatası da büyüktür; bu yüzden hesap Δ üzerinde değil, işaretli karekökünde yapılır: z = işaret(Δ) · √|Δ|. Geri dönüş z · |z|'dir.

**Kırılganlık.** Bir grupta iki sınıfın ortalama puanları m₁ ve m₀, ortaları o olsun. Her cümlenin puanını kendi sınıfının ortalamasından ortaya doğru r oranında itelim:

  s′ = s − r (m_c − o)

Kaç cümle yanlışa döndü? r = ½ ve r = 1 için sayılan bu iki sayı, grubun ne kadar "payı" kaldığını eğitim yapmadan söyler.

**Alıştırma 12.** r = 1 iken iki sınıfın ortalamasının üst üste bindiğini göster. İki grubun yanlış oranı aynıysa (diyelim %5) hangisinin daha kırılgan olduğunu ne belirler?

**Gauss süreci.** Elimde geçmiş düzeltmelerin satırları var: öznitelik x_i, sonuç z_i. İki satırın benzerliği:

  k(a, b) = e^(−|x_a − x_b|² / 2p) · (1 + [aynı tür]) + 0,3 · [aynı tür] + 0,15 · [aynı kök]

p öznitelik sayısıdır; köşeli parantez, koşul doğruysa 1, değilse 0'dır. Yeni bir satırın öngörüsü, eski sonuçların benzerliklerle ağırlıklı toplamıdır:

  ẑ = k*ᵀ (K + 0,2 I)⁻¹ z

Bütün sabitler elle konmuştur ve azdır; veriden ayarlanan sürüm yeni ailelerde daha iyi çıkmadı.

**Aileyi dışarıda bırakmak.** Öngörünün dürüst hatası, sorulan ailenin bütün satırları çıkarılınca ölçülür. Süreci her aile için yeniden kurmaya gerek yoktur. A = (K + 0,2 I)⁻¹ ve i, ailenin satırları olsun:

  ẑ_i (aile dışarıda) = z_i − (A_ii)⁻¹ (A z)_i

**Alıştırma 13.** Bunu tek satırlık bir "aile" ve iki satırlık bir tablo için elle doğrula. (Blok matris tersini kullan.)

**Aralık.** Aile dışarıdayken yapılan hataları, sürecin kendi belirsizliğine (sd) böl: oran = |z − ẑ| / sd. Bu oranların yüzde 80 niceliği q ise yüzde 80'lik aralık ẑ ± q · sd'dir; sonra puana çevrilir. Hataların çan eğrisine uyduğu varsayılmaz.

**Alıştırma 14.** ẑ ± 1 aralığını ẑ = 0 ve ẑ = 8 için puana çevir. Neden küçük etkide dar, büyük etkide geniş çıkıyor?

**Zarar olasılığı ve karar.** σ = q · sd / 1,28 alınır; 5 puandan çok bozulma olasılığı 1 − Φ((√5 − ẑ) / σ)'dır. En az 0,20 ise o kural korunur.

**Koruma cezası.** Korunan bir cümlede özgün tercih m⁰, şimdiki tercih m, o biçimin özgün sınıf ayrımı a olsun; doğru cevabın işareti y = ±1. Yanlışa doğru kayma, yarım ayrım biriminde:

  g = −y (m − m⁰) / (a / 2)

Kayba 4 · ortalama(max(0, g)²) eklenir. Doğruya doğru kayma (g < 0) cezalanmaz.

**Alıştırma 15.** Tam ortalama puandaki bir cümle karar sınırına vardığında g kaçtır? Karesi alındığı için ceza, karar değişmeden çok önce mi, yoksa ancak değişince mi hissedilir?

**Kaç tohum?** Bir aile ortalamasının varyansı üç parçadan gelir: σ²_aile + σ²_hücre / 2 + σ²_tohum / 2n (aile başına iki hücre, hücre başına n tohum). Geliştirmede prova için bu sapmalar 7,4, 3,3 ve 2,2 puandı (`../results/dev/k13_ongoru/sina.md`).

**Alıştırma 16.** 18 aile için yüzde 95 yarı genişliği (t = 2,11) n = 1 ve n = 2 ile hesapla. İkisi de yaklaşık 3,9 puan çıkmalı. İkinci tohumun yerine ne eklemek aralığı daha çok daraltır?

## 12. Sözle anlatılması gerekenler

Bu bölümdeki matematiği anlamak, şu soruları kâğıtsız cevaplayabilmek demektir:

1. Ayna neden kaydırmadan (x + δ) farklıdır? (Kaydırma hangi sınıftan geldiğini bilmeyi gerektirir; ayna gerektirmez.)
2. w ile δ neden aynı yönde değildir?
3. J = 0 iki ayrı şey anlatabilir; hangileri?
4. `head` kardeşleri çeviriyorsa bu, modelin "kuralı" öğrendiğini neden göstermez?
5. Plasebo koruma neyi eler?
6. Neden 400 cümle değil de 5 tohum sayılır?
7. Önerme 8'e göre hangi kelimelerin çevrilmesi beklenmez?
8. Öngörücüyü sınarken neden yalnız o modeli değil, bütün ailesini tablodan çıkarmak gerekir?
9. "Yüzde 80'lik aralık dürüst" ne demektir, nasıl sınanır?
