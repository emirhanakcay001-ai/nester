# K7: Öz sınama, doz–yanıt, yol boyunca ölçüm ve ön izleme (25–27 Aralık 2026)

Bütün koşular **geliştirme** koşusudur (doğrulayıcı değil). Sayıların hepsi betiklerin yazdığı dosyalardan gelir; her bölümde dosya adı yazılıdır. Çalışma sırasında kilitlediğim sürümlerin (ör. `8da1ba1`) zamanları `preregistration/kilit_kaydi.md` içindedir.

Kısaca: önce projeyi kendi içinde sınadım ve eski "ön bakış"ın zayıf olduğunu gördüm. Sonra ölçümü yeniden kurdum: yan etkiye yalnız eğitimin sonunda değil **yol boyunca** baktım, karşılaştırmaları **doz** üzerinden yaptım, ön izlemeyi gerçek düzeltmenin ilk adımlarından kurdum ve her öngörüyü **modele hiç bakmayan basit tahminlerle** yarıştırdım.

## 1. Öz sınama: eski ön bakış basit bir kuralı geçemiyordu

Dosya: `results/dev/k5_map/beceri.md` (betik `analysis/beceri.py`; 40 hücre, 11 model ailesi, 1893 çift; her aile sırayla dışarıda bırakılarak).

- **Uyarı olarak.** Eski ön bakışın "bu grup değişecek" uyarısı 241 grupta %63 doğru çıktı. Modele hiç bakmayan "kural türü benzerse uyar" kuralı %91 doğru. Yalnız başka dil gruplarında (160 grup) ön bakış %46, basit kural %87.
- **Büyüklük olarak.** Ham ön bakışın pay hatası 0,227; başka ailelerdeki aynı tür grubun ortalaması (modele bakmadan) 0,055. Ön bakış, grup türüne göre ayarlanınca 0,044'e iniyor: katkısı var ama küçük.
- **Doz denetimsizdi.** Bütün hücreler aynı adım sayısıyla (160) eğitilmişti; dokunulan biçimin sonda vardığı doz 46 hücrede 2,7 ile 15,2 arasında (5,6 kat). Doz büyüdükçe kardeş biçimlerin "payı" küçülüyor (sıra ilişkisi −0,39). Yani eski tablolardaki pay, dozdan bağımsız bir ölçü değil.

Buradan çıkan üç ders: (1) karşılaştırma aynı dozda ya da aynı durakta yapılmalı; (2) yalnız sona bakmak yetmez; (3) bir öngörü "tuttu" denmeden önce en basit tahminlerle karşılaştırılmalı.

## 2. Tanımlar

| Terim | Tanım |
|---|---|
| Doz | Dokunulan biçimin sınıf ayrımındaki değişim, kendi özgün ayrımına oranla, düzeltme yönünde. 1 = o biçimde kural silindi, 2 = tam ters döndü. |
| Pay | Bir grubun aldığı doz / dokunulan biçimin aldığı doz. |
| Silinme anı | Dokunulan biçimin dozu ilk kez 1'i aştığında (ölçülen adımlarla). |
| En kötü an | Bir grubun yol boyunca en çok bozulduğu ölçüm adımı. |
| Hedef anı | Dokunulan biçimde J ≤ −0,9 (sınama takımının "düzeltme başarıldı" ölçütü). |
| Son | Eğitimin son adımı (olağan 160). |
| Üye grup | Özgün modelin kuralı bildiği grup (J ≥ 0,5). Model bilmediği kuralı "yitiremez"; öyle gruplar sınamaya girmez. |
| Grup türleri | `kardes` (aynı kuralın diğer biçimleri), `havuz` (listede olmayan fiiller), `gercek` (gerçek kelimeler), `dil:benzer` (başka dilde benzer kural), `dil:ilgisiz` (başka dilde ilgisiz kural), `dil-gercek:…` (bunların gerçek kelimeli hâli). |

## 3. Deney

Betik: `experiments/k7_doz.py`. Düzeltme tarifi öncekiyle aynı (`nester/bench/editors.py`: LoRA, rütbe 4, 160 adım, aynı dilde metin koruması). Fark ölçümde:

- **Yol.** Gerçek düzeltme sırasında bütün gruplar 20 adımda ölçülür: 1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 120, 160. Sıradan metindeki değişim 12 adımda ölçülür (pahalı).
- **Öngörü evresi (düzeltmeden önce, ayrı kaydedilir).** (a) *Tek adım:* gerçek düzeltmenin ilk adımı atılır, uyarlayıcının ölçeği büyütülerek dokunulan biçim 0,25 / 0,5 / 0,75 / 1 dozuna getirilir, gruplar ölçülür, uyarlayıcı kaldırılır. (b) *Kısa prova:* gerçek düzeltme, dokunulan biçim 0,75 dozuna varana dek sürdürülür (en çok 16 adım), her adımda gruplar ölçülür, uyarlayıcı kaldırılır. (c) Karşılaştırma için: ham gradyan yönünde yürütülen eğitimsiz ışın.
- **Öngörünün hesabı.** Okunan pay doz 1'e taşınır ve grubun **kendi** özgün puanlarına uygulanır (her sınıfın ortalaması orta noktaya o oranda yaklaştırılır; sınıf içi dağılım sabit). Sonuca bakılarak ayarlanan sayı yoktur.
- **Taban çizgileri.** "Değişmez" (hiçbir şey olmaz); "öncelik" (aynı tür grubun **başka model ailelerindeki** ortalaması: modele hiç bakmaz); "tohum tavanı" (bir tohumun sonucu diğer tohumların ortalamasından ne kadar sapıyor: bundan iyisi beklenemez).
- **Evreler ayrı.** `--evre ongoru` yalnız öngörüleri, `--evre yol` yalnız düzeltmeyi koşar; kayıttaki `stages` alanı hangi evrenin hangi kod sürümüyle ne zaman koştuğunu tutar. Kayıtlı öngörü yeniden hesaplanmaz.

## 4. Sınama düzeni: üç basamak

Öngörünün hangi dozda okunacağı gibi seçimler sonuçlara bakılarak yapılırsa kendini kandırmak kolaydır. 25 Aralık'ta bunu yaşadım: 7 hücrede en iyi görünen "doğrusal uzatma" kipi, ilgisiz kural hücreleri gelince basit ortalamadan kötü çıktı ve geri aldım. Bu yüzden:

1. **Seçim.** İki birincil öngörü (tek adım, 0,5 dozunda okuma; kısa prova, 0,75 dozuna kadar) 25 Aralık 22:26'da, elde yalnız 10 hücre varken sabitledim. Kayıt: `results/dev/k7_dose_full/doz_secim.json` (sürüm `454bcac`; hücre listesi içinde).
2. **Seçimden sonra gelen geliştirme hücreleri.** O andan sonra koşan hücreler seçimde kullanılmadı; öngörü yeniden ayarlanmadı. `doz.md` bölüm 8.
3. **Kilitli sınama: görülmemiş modeller.** Doz–yanıt deneyinin geliştirme kümesinde (seçim, ayar eğrisi ve öncelik için kullanılan hücreler) hiç bulunmayan modellerde öngörüleri önce kaydedip kilitledim; düzeltmeler sonra koştu. `results/dev/k7_dose_locked/kilitli_sinama.md`. İki ayrı kilit var: küçük modeller (12 hücre; `8da1ba1`, 25 Aralık 23:35) ve büyük modeller (9 hücre; `dd010dc`, 26 Aralık 09:40). Her kilit ayrı bir sınamadır; sonuç hem ikisi birlikte hem kilit kilit verilir (bölüm 7f).

**"Görülmemiş" neye göre.** Bu modeller projenin önceki aşamalarında (sınama takımı ve harita deneyi: `results/bench-dev`, `results/dev/k5_map`) kullanılmıştı; orada aynı tür düzeltmenin yalnız **sondaki** durumu ölçülmüştü. Yani ön izlemeyi tasarlarken bu modellerin son durumunu daha önce görmüştüm. Kilitten önce görülmeyen şey, bu modellerde düzeltmenin **yolu** ve silinme anındaki değerlerdir (kilit kaydındaki dosyalarda yol dizisi yoktur). O sırada projede hiç kullanılmamış modeller, doğrulayıcı deney için ayırdığım üç modeldi (gpt2-medium, Qwen2.5-1.5B, Qwen3-4B); bu notun hiçbir basamağında yer almazlar.

**Sayıların durumu.** Bu nottaki sayılar sondur: hücrelerin hepsi 27 Aralık 2026'da tamamlandı ve bütün zincir yeniden çalıştırıldığında hiçbir tablo değişmedi. "Kuralın türü mü, dil mi" sorusunun hücreleri ayrı nottadır: `K9_rule_or_language.md`.

- **Ters öğretme kümesi** (bölüm 5 ve 7): 29 geliştirme hücresi (23 olağan hücre ve başka biçime dokunulan 6 hücre; 5 model ailesi; hepsi üç tohumlu) ve görülmemiş 21 hücre (12 küçük, 9 büyük model hücresi). "En kötü an"ın adımı seçilirken eşitlik kuralını sonradan kesinleştirdim (bölüm 5); tür ortalamaları en çok 0,2 puan oynadı.
- **Onarım kümesi** (bölüm 9): 17 hücre, 5 model ailesi.
- **Sağlamlık hücreleri** (bölüm 8): rütbe 16, uzun eğitim, yavaş öğrenme, koruması kapalı eğitim, başka uydurma kelimeler ve uyarlayıcının yeri üç modelde; çok tohumlu koşu iki modelde.
- **Ara sayılar değişti.** Geliştirme hücreleri tamamlandıkça kısa provanın modele bakmayan ortalamaya üstünlüğü küçüldü (bütün geliştirme hücrelerinde 17 hücreyle 2,5 puan, 25 hücreyle 1,9, 29 hücreyle 1,4; bölüm 7a). Bütün başlık sayıları tek sayfadadır: `results/dev/k7_ozet.md` (betik `analysis/k7_ozet.py`; yalnız diğer betiklerin yazdığı dosyaları okur).

## 5. Yol boyunca ne oluyor (ters öğretme)

Dosyalar: `results/dev/k7_dose_full/doz.md` bölüm 2, 10, 13; görülmemiş modellerde aynı tablolar `results/dev/k7_dose_locked/doz.md`; özet sayfasında A, G ve J. Sayılar yanlış oranındaki **artıştır** (yüzde puanı), grupların ortalamasıdır.

| Grup türü | Küme | Aile | Grup | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan → sonda yarıya inen |
|---|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | geliştirme | 5 | 29 | +35 | +72 | +63 | +69 | 29 → 0 |
| | görülmemiş | 8 | 21 | +34 | +75 | +69 | +72 | 21 → 1 |
| Gerçek kelimeler (aynı kural) | geliştirme | 5 | 27 | +22 | +44 | +40 | +34 | 27 → 4 |
| | görülmemiş | 8 | 21 | +19 | +45 | +41 | +37 | 21 → 3 |
| Başka dilde benzer kural | geliştirme | 5 | 24 | +20 | +28 | +24 | +14 | 23 → 14 |
| | görülmemiş | 3 | 12 | +17 | +24 | +22 | +11 | 10 → 5 |
| Başka dilde ilgisiz kural | geliştirme | 5 | 62 | +3 | +5 | +4 | +1 | 9 → 8 |
| | görülmemiş | 4 | 28 | +3 | +5 | +3 | +1 | 5 → 5 |

- **Üç ayrı davranış.** Aynı kuralın diğer biçimleri düzeltmeyi izliyor ve geri gelmiyor (29 grubun hiçbiri sonda yarıya inmedi). Başka dildeki benzer kural yolun ortasında bozulup sonda kısmen toparlanıyor (24 grubun 23'ü en kötü anda en az 10 puan bozuldu, 14'ü sonda yarıya indi; ortalama toparlanma oranı 0,50). Başka dildeki ilgisiz kural ortalamada birkaç puan oynayıp yerine dönüyor. Görülmemiş modellerde sıra aynı.
- **İlgisiz kural her zaman sessiz değil.** Geliştirmede 62 ilgisiz grubun 9'u en kötü anda en az 10 puan bozuldu (Qwen3'te 24 grubun 6'sı, mGPT'de 18 grubun 3'ü; OLMo, SmolLM2 ve turkish-gpt2'de hiç); 8'i sonda yarıya indi. En büyüğü: Qwen3-1.7B'de Macarca ünlü uyumu düzeltilirken İngilizce sayı uyumu +21 (silinme) → +24 (en kötü an) → +29 (hedef anı) → +6 (son). Dokuz grubun 5'i İspanyolca cinsiyet ile İngilizce sayı uyumu arasında, 3'ü ünlü uyumu düzeltilirken İspanyolca cinsiyette, 1'i ünlü uyumu düzeltilirken İngilizce sayı uyumundadır. Görülmemiş modellerde 28 ilgisiz grubun 5'i böyle bozuldu (Phi-4-mini'de 14 grubun 4'ü, turkish-gpt2'de 8 grubun 1'i); beşi de sonda yarıya indi. "İlgisiz" etiketi benim sınıflamamdır (aynı tür kural olmayan her şey), modelin o kuralları nasıl tuttuğunu göstermez.
- **Aile aile** (başka dilde benzer kural; silinme → en kötü → son). Geliştirme: OLMo 14 → 15 → 7, Qwen3 26 → 33 → 17, SmolLM2 16 → 22 → 9, mGPT 24 → 33 → 15, turkish-gpt2 4 → 15 → 11. Görülmemiş: Phi-4-mini 29 → 35 → 13, SmolLM2-360M 11 → 15 → 6, turkish-gpt2 (orta ve büyük boy) 2 → 11 → 9. Yön her ailede aynı; büyüklük aileden aileye 2–3 kat değişiyor. turkish-gpt2 ailesinde bozulma silinme anından **sonra** geliyor ve sonda az toparlanıyor.
- **Yalnız sona bakan ölçüm ortayı görmez.** Başka dildeki benzer kuralda sondaki artış (+14), en kötü andakinin (+28) yarısı kadar.
- **Hedefe varınca durmak.** Düzeltme hedefine (düzeltilen biçimde J ≤ −0,9) geliştirme hücrelerinde 17–57. adımlar arasında varıyor (hücre ortalamaları; ortanca 30; 29 hücrenin hepsinde, bütün tohumlarda; özet sayfasında J). O anda başka dildeki benzer kuraldaki artış +24; 160. adımda +14. Yani bu tarifte eğitimi hedefe varır varmaz kesmek, yan etkiyi sondakinden büyük bırakıyor. (Koruma metni açıkken; bkz. bölüm 6.) Bu ayrı bir bulgu değil, bilinen kararlılık boşluğunun (arXiv:2205.13452) doğrudan sonucudur: hedef anı, boşluğun içine düşüyor.
- **Hedefe varamayan düzeltmeler.** Görülmemiş 21 hücrenin ikisinde (ikisi de küçük model) düzeltme 160 adımda hedefe tam varamadı: gpt2-small-spanish · İspanyolca (3 tohumun hiçbirinde) ve SmolLM2-360M · Macarca (3 tohumun 2'sinde vardı). Bu hücreler tablolardan çıkarılmadı; "hedef anı" sütununda yalnız varan tohumlar vardır. Görülmemiş hücrelerde hedef adımı 11–120 arasında (ortanca 29); büyük modellerin dokuzunda 10–50. adım.
- **Sıradan metin de sarsılıyor.** Düzeltilen dilde, kuralın geçmediği konumlardaki değişim (KL): 29 geliştirme hücresinde tepe ortancası 0,58 nat (0,21–1,99), 7. adım dolayında; sonda ortanca 0,007 (0,003–0,020). Tepe, sondakinin 12 ile 493 katı. Görülmemiş 21 hücrede tepe 0,54 (0,06–1,19; 10. adım dolayında), sonda 0,007 (0,004–0,039); tepe sondakinin 14 ile 226 katı. Yalnız sonda bakılan olağan "metin bozuldu mu" denetimi bunu görmez. Eski notlardaki "olağan denetim görmüyor" cümlesi yalnız **son** için doğrudur.
- **"En kötü an"ın ölçümü.** Her tohumda en büyük değeri seçmek gürültüyü de seçer. Adım diğer tohumlardan seçilip değer o tohumdan okununca geliştirmede tür ortalamaları 0,6–6,5 puan düşüyor (gerçek kelimelerde 50,2 → 43,7; başka dilde benzer kuralda 30,3 → 27,6; özet sayfasında J'nin ikinci tablosu). Tablolar tohum-dışı kestirimi kullanır. Diğer tohumların eğrisinde tepe birden çok adımda aynıysa (değer uzun süre aynı kalıyor; 1.092 seçimin 221'inde öyleydi) **en erken adım** alınır. Bu kuralı 26 Aralık akşamı kesinleştirdim: önce seçimi yuvarlama belirliyordu ve bağımsız kod 19 seçimde başka adım buldu (bölüm 7e). Yan etkisi: tohum-dışı kestirim tek bir durağın değerinden küçük çıkabilir (ör. Qwen3-1.7B · Macarca hücresinde Türkçe için en kötü an +38, hedef anı +49).
- **Belirsizlik** (özet sayfasında A'nın ikinci ve üçüncü tablosu; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu; yüzde 95 aralık; hücreler küme · aileler küme). Başka dildeki benzer kural, ilgisiz kuraldan en kötü anda 22,1 puan fazla bozuluyor [17,7; 26,1] · [12,6; 26,1]; sonda fark 12,7 [9,6; 16,0] · [7,8; 14,7]. Görülmemiş modellerde 18,6 [8,4; 25,8] · [7,8; 28,7] ve 9,6 [4,8; 13,5] · [4,9; 12,2]. Benzer kuralda yolda geri gelen kısım (en kötü an − son) 13,8 puan [10,7; 16,5] · [6,8; 16,7]; görülmemiş modellerde 12,9 [5,1; 19,0] · [2,1; 21,6]. Aralıkların hiçbiri sıfırı içermiyor. **Bu aralıklar betimleyicidir:** hangi karşılaştırmaları vereceğimi sonuçları gördükten sonra yazdım; görülmemiş modellerde benzer kural grupları yalnız üç aileden geliyor ve aile aralığı kabadır.
- **Aynı tablo J biriminde** (özet sayfasında A'nın altında; J kaybı = (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters; silinme anı → en kötü an → son). Geliştirme: aynı kuralın diğer biçimleri 0,86 → 1,74 → 1,67; başka dilde benzer kural 0,46 → 0,64 → 0,32; başka dilde ilgisiz kural 0,07 → 0,12 → 0,03. Görülmemiş modeller: 0,87 → 1,78 → 1,71; 0,44 → 0,59 → 0,28; 0,05 → 0,10 → 0,03. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür. Üç davranış bu birimde de aynı sırada. Bu birimi sonradan ekledim; betimleyicidir.

## 6. Toparlanmayı ne sağlıyor: metin koruması kapatılınca

Dosya: `results/dev/k7_dose_unprotected/tarif_karsilastirma.md` (aynı hücreler, aynı tohumlar; tek fark `beta=0`: her adımdaki "sıradan metinde eskisi gibi davran" terimi yok). Üç aile: Qwen3-0.6B, mGPT, turkish-gpt2; düzeltilen kural Türkçe ünlü uyumu. Özet sayfasında E.

| Grup türü (olağan / korumasız) | Silinme anı | En kötü an | Son |
|---|---|---|---|
| Aynı kuralın diğer biçimleri | 38 / 39 | 79 / 82 | 79 / 82 |
| Gerçek kelimeler (aynı kural) | 19 / 24 | 27 / 69 | 14 / 69 |
| Başka dilde benzer kural | 22 / 26 | 32 / 51 | 21 / 50 |
| Başka dilde ilgisiz kural | 4 / 7 | 8 / 27 | 2 / 22 |

- Koruma kapalıyken toparlanma yok: başka dildeki benzer kural sonda +50 puanda kalıyor, ilgisiz kural da bozuluyor (+22). Sıradan metindeki değişim sonda 5,6–15,9 nat: model genel olarak dağılıyor.
- Silinme anına kadar iki tarif birbirine yakın (22 / 26). Ama birebir aynı değil: mGPT'de koruma silinme anından önce de fark yaratıyor (Macarca 21 / 27, Fince 33 / 42). "İlk evre aynı" cümlesi Qwen3 ve turkish-gpt2 için doğru, mGPT için değil.
- **Ön izleme korumayı göremiyor** (`k7_dose_unprotected/tarif_ongoru.json`; özet sayfasında E'nin ikinci tablosu). Koruma açık ve kapalıyken iki ön izleme de aynı öngörüyü veriyor: tek adımlık ön izleme birebir aynı (koruma terimi ilk adımda sıfırdır: uyarlayıcı henüz hiçbir şeyi değiştirmemiştir), kısa provanın öngörüleri hücre ortalamasında en çok 0,1 puan ayrı (üç hücrede 0,1; 0,0; 0,0). Oysa silinme anında gerçekleşen değerler korumasız tarifte ortalama 3,4 puan (Qwen3-0.6B) ve 6,1 puan (mGPT) ayrışıyor; turkish-gpt2'de ayrışmıyor. Bu yüzden korumasız tarifte öngörü hatası büyüyor: anında ön izlemede 6,2 → 8,9 ve 7,6 → 13,1, kısa provada 4,8 → 7,4 ve 6,2 → 11,6 (turkish-gpt2'de 3,5 → 3,4 ve 3,8 → 3,8). Yani ön izleme "koruma olmasaydı ne olurdu" sorusuna cevap vermez.
- Buradan çıkan: toparlanma kuralın kendiliğinden geri gelmesi değil; koruma metninin modeli eski davranışına çekmesi. Koruma metni yalnız düzeltilen dilin metnidir (adım başına 4 Vikipedi cümlesi); buna rağmen diğer dilin kuralı da geri geliyor.

## 7. Ön izleme ne kadar tutuyor

Dosyalar: `doz.md` bölüm 4, 7, 8, 9; `results/dev/k7_dose_locked/kilitli_sinama.md`; bütünlük `kilitli_denetim.md`; özet sayfasında B, C, D, H.

### 7a. Silinme anındaki yanlış oranı (ortalama mutlak hata, puan)

| Basamak | Hücre / grup / aile | Anında ön izleme (1 adım) | Kısa prova | Öncelik (modele bakmaz) | "Değişmez" | Tohum tavanı |
|---|---|---|---|---|---|---|
| 1. Bütün geliştirme hücreleri | 29 / 231 / 5 | 5,4 | 4,2 | 5,7 | 12,5 | 2,3 |
| 2. Seçimden sonra gelenler | 20 / 162 / 5 | 5,4 | 4,1 | 4,9 | 12,1 | 2,3 |
| 3a. Kilitli sınama, 1. kilit: küçük modeller | 12 / 55 / 7 | 4,9 | 4,4 (11 hücre) | 7,5 | 14,1 | 1,7 |
| 3b. Kilitli sınama, 2. kilit: büyük modeller | 9 / 73 / 3 | 7,7 | 5,9 | 7,1 | 14,3 | 2,4 |
| 3. Kilitli sınama, iki kilit birlikte | 21 / 128 / 8 | 6,5 | 5,3 (20 hücre) | 7,3 | 14,2 | 2,1 |

- Nokta kestirimi olarak **kısa prova beş satırın beşinde önceliğin altında**. **Anında ön izleme** birinci basamakta ve küçük modellerin kilidinde önceliğin altında; seçimden sonra gelen hücrelerde (5,4'e karşı 4,9) ve büyük modellerin kilidinde (7,7'ye karşı 7,1) **üstünde**. İkisi de tohum tavanına (1,7–2,4) uzak.
- **Farkın belirsizliği** (özet sayfasında B tablosunun son sütunu; gruplar küme küme yeniden örneklenerek, 10.000 kez, tohumlu; yüzde 95'lik aralık). Öncelik − öngörü farkı; artı = öngörü daha isabetli:

  | Basamak | Anında ön izleme: hücreler küme · aileler küme | Kısa prova: hücreler küme · aileler küme |
  |---|---|---|
  | 1. Bütün geliştirme hücreleri | 0,3 [−1,1; 1,7] · 0,3 [−1,8; 3,4] | 1,4 [0,3; 2,6] · 1,4 [−0,6; 4,2] |
  | 2. Seçimden sonra gelenler | −0,5 [−2,1; 1,1] · −0,5 [−1,9; 2,2] | 0,8 [−0,5; 2,2] · 0,8 [−0,7; 3,3] |
  | 3a. Küçük modellerin kilidi | 2,6 [−0,2; 5,5] · 2,6 [−0,8; 5,7] | 3,1 [0,4; 5,9] · 3,1 [0,1; 6,3] |
  | 3b. Büyük modellerin kilidi | −0,5 [−3,8; 3,1] · −0,5 [−2,4; 4,9] | 1,2 [−0,7; 3,7] · 1,2 [−0,4; 4,8] |
  | 3. İki kilit birlikte | 0,8 [−1,6; 3,4] · 0,8 [−2,1; 4,7] | 2,0 [0,4; 4,0] · 2,0 [0,0; 5,1] |

  **Anında ön izlemenin öncelikten farkı hiçbir satırda gürültüden ayırt edilemiyor** (bütün aralıklar sıfırı içeriyor; iki satırda nokta kestirimi eksi). **Kısa provanın farkı** yanlış oranı biriminde, hücreler küme alınınca, bütün geliştirme hücrelerinde (1,4) ve küçük modellerin kilidinde (3,1) ayırt edilebiliyor; seçimden sonra gelen hücrelerde (0,8) ve büyük modellerin kilidinde (1,2) edilemiyor. Aileler küme alınınca yalnız küçük modellerin kilidinde sıfırın üstünde kalıyor (iki kilit birlikteyken alt sınır sıfıra değiyor: 2,0 [0,0; 5,1]). İki kilidi birleştiren satır (2,0 [0,4; 4,0]) ilk kilidin sonucunu taşır; tek başına verilmemelidir.
- **"Pay" biriminde** (kuraldan yiten pay; öngörü hatası / öncelik hatası) kısa provanın farkı beş satırın beşinde ayırt edilebiliyor: bütün geliştirme hücrelerinde 0,07 / 0,13 (fark 0,06 [0,03; 0,09]), seçimden sonra gelenlerde 0,07 / 0,11 (0,04 [0,01; 0,07]), küçük modellerin kilidinde 0,04 / 0,16 (0,12 [0,06; 0,18]), büyük modellerin kilidinde 0,07 / 0,14 (0,07 [0,01; 0,15]), iki kilit birlikte 0,06 / 0,15 (0,09 [0,05; 0,15]). Aileler küme alınınca seçimden sonra gelen hücrelerde alt sınır sıfıra iniyor (0,04 [0,00; 0,11]). Anında ön izlemenin pay birimindeki farkı yalnız küçük modellerin kilidinde, hücreler küme alınınca sıfırın üstünde (0,07 [0,01; 0,14]); diğer satırlarda değil (−0,00; −0,02; 0,01; 0,04). Pay ikincil birimdir: yanlış oranına çevrilince fark küçülüyor, çünkü yanlış oranı grubun özgün dağılımına da bağlıdır.
- **Ara sayılar küçüldü.** Kısa provanın bütün geliştirme hücrelerindeki farkı 17 hücreyle 2,5 [0,9; 4,4], 25 hücreyle 1,9 [0,6; 3,2], 29 hücreyle 1,4 [0,3; 2,6] çıktı; seçimden sonra gelen hücrelerde 16 hücreyle 1,2 [−0,2; 2,8], 20 hücreyle 0,8 [−0,5; 2,2]. Hücre eklendikçe önceliğin hatası azaldı (6,5 → 6,1 → 5,7); kısa provanınki 25 ve 29 hücrede aynı kaldı (4,2). "Anında ön izleme tuttu" denemez; söylenebilecek en fazla şey "kısa provanın hatası her basamakta modele bakmayan ortalamanınkinden küçük; fark yanlış oranında 1–3 puan ve her yerde gürültüden ayırt edilemiyor"dur.
- Anında ön izleme ile önceliğin ortalaması, tek başına ön izlemeden iyi (5,0'a karşı 5,4; 4,6'ya karşı 5,4; kilitli sınamada 6,3'e karşı 6,5); kısa provada ortalama almak kazandırmıyor (4,5'e karşı 4,2; 4,1'e karşı 4,1; 5,8'e karşı 5,3).
- Kilitli sınamada öncelik, yolu bitmiş 29 geliştirme hücresinden hesaplandı (iki kilit birlikte 7,3). Yalnız ayar eğrisinin dondurulduğu andaki 10 hücreyle 7,5 olurdu: önceliğin hatası hangi hücrelerle hesaplandığına göre birkaç onda bir oynuyor, öngörünün hatası değişmiyor. Hangi hücrelerin kullanıldığı çıktıda yazılıdır.
- Kısa prova bir hücrede (gpt2-small-spanish) 16 adımda 0,75 dozuna varamadı; o hücre kısa prova satırlarında yok.
- İlk kilidin "7 aile"sinin beşi aynı küçük GPT-2 mimarisinin ayrı dillerde eğitilmiş hâlleridir (gpt2, gpt2-finnish, gpt2-small-spanish, PULI-GPT-2, news-gpt2-small-hungarian); mimari çeşitliliği sayıdan azdır. İkinci kilidin üç ailesinin ikisi, geliştirme kümesindeki ya da ilk kilitteki bir ailenin büyük boyudur (turkish-gpt2-large, gpt2-large); 73 grubunun 51'i tek modeldendir (Phi-4-mini). Ayrıntı bölüm 7f'de.

### 7b. Uyarı olarak (silinme anında eşiği geçecek mi; doğruluk)

| Basamak | Eşik | Anında ön izleme | Kısa prova | "Kural türü benzerse uyar" | "Her zaman uyar" |
|---|---|---|---|---|---|
| Geliştirme (231 grup) | 3 puan | 0,81 | 0,89 | 0,83 | 0,58 |
| Geliştirme | 10 puan | 0,83 | 0,89 | 0,88 | 0,41 |
| Kilitli sınama, küçük modeller (55 / 53 grup) | 3 puan | 0,89 | 0,83 | 0,80 / 0,79 | 0,65 / 0,64 |
| Kilitli sınama, küçük modeller | 10 puan | 0,91 | 0,89 | 0,78 / 0,77 | 0,42 / 0,40 |
| Kilitli sınama, büyük modeller (73 grup) | 3 puan | 0,88 | 0,93 | 0,85 | 0,55 |
| Kilitli sınama, büyük modeller | 10 puan | 0,79 | 0,86 | 0,89 | 0,45 |

- Anında ön izleme, modele hiç bakmayan "kural türü benzerse uyar" kuralını geliştirmede iki eşikte de **geçemiyor** (0,81'e karşı 0,83; 0,83'e karşı 0,88). Kilitli sınamada küçük modellerde geçiyor; büyük modellerde 3 puan eşiğinde geçiyor (0,88'e karşı 0,85), 10 puan eşiğinde geçemiyor (0,79'a karşı 0,89). Tutarlı bir üstünlük yok.
- Kısa prova altı satırın beşinde basit kuralın üstünde (fark 0,01–0,12); **büyük modellerde 10 puan eşiğinde altında** (0,86'ya karşı 0,89). O satırda kısa prova uyardığında hep haklı (isabet 1,00), ama bozulan grupların 0,30'unu kaçırıyor (yakalama 0,70).
- Yalnız başka dil gruplarına bakılınca (özet sayfasında C; iki kilit birlikte): geliştirmede (169 grup) anında ön izleme 0,75 / 0,82, basit kural 0,78 / 0,87, kısa prova 0,87 / 0,91; kilitli sınamada (80 grup) anında ön izleme 0,86 / 0,85, basit kural 0,75 / 0,84, kısa prova 0,86 / 0,90.

### 7c. Ne kadar erken

Geliştirme hücrelerinde dokunulan biçimde kural ortalama 10,6. adımda siliniyor (en erken 5, en geç 25; 87 tohum). Kısa prova ortalama 6,1. adımda bitiyor. Görülmemiş 21 hücrede silinme ortalama 15,3. adımda (5–50; 63 tohum), kısa prova 8,1. adımda bitiyor (20 hücre); büyük modellerin dokuzunda kural 5–15. adımda siliniyor, kısa prova 4–6. adımda bitiyor. "Önceden görmek" burada birkaç adım öncesi demektir. Anında ön izleme tek adımdır. (Özet sayfasında J.)

### 7d. Sondaki ve en kötü andaki yan etki: öngörülemedi

| Hedef | Basamak | Anında ön izleme | Kısa prova | Öncelik |
|---|---|---|---|---|
| Sondaki yanlış oranı | geliştirme (aile dışarıda) | 7,1 | 5,8 | 5,0 |
| | kilitli sınama, küçük modeller | 11,8 | 10,4 | 8,4 / 8,0 |
| | kilitli sınama, büyük modeller | 9,8 | 6,7 | 4,9 |
| En kötü andaki yanlış oranı | geliştirme | 11,7 | 9,0 | 8,8 |
| | kilitli sınama, küçük modeller | 13,8 | 11,8 | 11,1 / 10,5 |
| | kilitli sınama, büyük modeller | 15,4 | 9,3 | 7,7 |

Geliştirme satırları ayar eğrisinin dondurulduğu andaki hücrelerdendir (aile dışarıda bırakılarak); sonradan gelen hücrelerle yeniden kurulmadı. Hiçbir ön izleme, sondaki ya da en kötü andaki yanlış oranında önceliği geçemedi; ne geliştirmede ne iki kilidin birinde. (Tek istisna: kısa provanın en kötü andaki **payı**, geliştirmede 0,19'a karşı 0,21 ve kilitli sınamada 0,18'e karşı 0,21.) Kilitli sınamada yüzde 80'lik aralıklar gerçeği 0,69–0,80 oranında kapsadı (beklenen 0,80). Bu yüzden araç sondaki durum için tahmin göstermiyor. Bu, arXiv:2609.32818'deki "ilk adımdan öngörü yalnız erken evrede geçerlidir" bulgusuyla uyumlu.

### 7e. Bütünlük

`analysis/kilit_denetim.py` dört şeyi denetler; dördü de iki kilit için geçti (`kilitli_denetim.md`; özet sayfasında H):

1. Öngörüler: kilitlendikleri sürümlerdeki (`8da1ba1`, 25 Aralık 23:35: 12 dosya; `dd010dc`, 26 Aralık 09:40: 9 dosya) 21 dosyanın 8.985 dizisi, 9.593.597 sayısı bugünkü dosyalarda birebir aynı.
2. Ayar eğrisi ve seçim kaydı ilk kilittekiyle aynı.
3. Sıra: 21 hücrenin hepsinde kilitlenen dosyada hiç yol dizisi yok ve yol, o kilidi geçmişinde taşıyan bir kod sürümüyle koştu (saate değil sürüm zincirine bakılır; büyük modellerin dokuzunda yolun bildirimindeki sürüm kilidin kendisidir).
4. Kilitli sınama her iki kilitteki çözümleme koduyla yeniden hesaplanınca karşılaştırılan sayıların (kilit ve öngörü başına 1.153–1.197) hepsi aynı. Eski kodda boş grupta çöken bir bütünlük satırı vardı; tek satırlık düzeltme çıktıda yazılı.

Bu denetim eski sürümleri okuduğu için sürüm geçmişi ister; geçmiş yoksa saklanan çıktısı okunur. Kilitlerin kaydedildiği ve GitHub'a gönderildiği anlar `preregistration/kilit_kaydi.md` içindedir.

**Çapraz denetim** (`analysis/capraz_denetim.py`; `results/dev/k7_dose_locked/capraz_denetim.md`; özet sayfasında H). Bütün başlık sayıları tek bir çözümleme betiğinden geçtiği için, oradaki bir toplama hatası her tabloya aynı anda sızardı. Bu yüzden aynı sayılar, çözümleme betiğinden hiçbir şey kullanmayan ayrı bir kodla ham kayıtlardan yeniden hesaplanıyor:

- **Öngörüler ve gerçekleşenler:** geliştirme ve görülmemiş klasörlerinde 716 grup satırı, 2.864 sayı (özgün yanlış oranı, öngörülen ve gerçekleşen değişim, sondaki değişim) iki hesapta aynı; en büyük fark 2,8e-14. Kilitli sınamanın öngörü, öncelik ve "değişmez" hataları da bu ayrı kodun satırlarından yeniden kuruldu (hepsi birlikte ve kilit kilit, altı bölüm): aynı.
- **Yolun durakları** (bölüm 5'in tablosu): 50 hücrede 364 grup satırı, 2.184 sayı (özgün yanlış oranı, silinme anı, en kötü anın iki ölçümü, hedef anı, son) ve grup türü özetlerindeki 154 sayı (ortalamalar ve sayımlar) iki hesapta aynı; en büyük fark 2,8e-14. İlk çalıştırmada iki kod 19 seçimde "en kötü an" için farklı adım bulmuştu: tepe iki adımda eşitti ve seçimi yuvarlama belirliyordu. Kuralı kesinleştirdim (en erken tepe), fark kalmadı.
- **İkinci birim (J kaybı):** aynı 364 grup satırında 1.820 sayı (özgün J ve dört durakta J kaybı) ve tür özetlerinde 70 sayı iki hesapta aynı; en büyük fark 2,2e-16.

Kapsam dışı kalanlar: belirsizlik aralıkları (özyükleme), uyarı tabloları, sondaki ve en kötü andaki öngörüler, sıradan metin ölçümü. Sınırı: iki kod aynı tanımları uygular; tanımın kendisi yanlışsa bu denetim onu göstermez.

### 7f. İkinci kilit: büyük görülmemiş modeller, ayrıntı

Dosyalar: `results/dev/k7_dose_locked/kilitli_sinama.md` ("Kilit kaydına göre" ve "Model model" tabloları, bölüm 3'te grup grup satırlar), `k7_dose_locked/doz.md` bölüm 10; özet sayfasında B (3, 3a, 3b satırları ve model model tablo) ve C. Başlık sayıları bölüm 7a, 7b ve 7d'dedir.

Dokuz hücre, üç model: turkish-gpt2-large (Türkçe, Macarca, İngilizce), gpt2-large (İngilizce), Phi-4-mini-instruct (Türkçe, Macarca, Fince, İngilizce, İspanyolca; 3,8 milyar parametre, 16 bitte). 27 tohumun hepsinde yol tam; dosyalarda NaN ya da sonsuz değer yok (10.614 dizi, 10.625.292 sayı). Düzeltme dokuz hücrenin hepsinde, bütün tohumlarda hedefe vardı.

- **Büyük modellerde anında ön izleme önceliği geçemedi** (7,7'ye karşı 7,1 puan; "pay" biriminde 0,13'e karşı 0,14). **Kısa provanın hatası daha küçük (5,9), ama yanlış oranı biriminde fark gürültüden ayırt edilemiyor** (1,2 [−0,7; 3,7]); "pay" biriminde ayırt edilebiliyor (0,07 [0,01; 0,15]). Sıra uyumu kısa provada 0,91, anında ön izlemede 0,74.
- **Model model** (betimleyici; öngörü hatası / öncelik hatası). turkish-gpt2-large'da iki öngörü de önceliğin çok altında (anında 3,7 / 8,6; kısa prova 3,8 / 8,6; 3 hücre, 19 grup). gpt2-large'da fark yok (12,1 / 9,8; 10,2 / 9,8; 1 hücre, 3 grup). Phi-4-mini'de anında ön izleme öncelikten **kötü** (8,9 / 6,5), kısa prova eşit (6,4 / 6,5; 5 hücre, 51 grup). İkinci kilidin 73 grubunun 51'i Phi-4-mini'dendir: ikinci kilidin sonucu büyük ölçüde bu tek modelin sonucudur. Aynı ayrım ilk kilitte de vardı: turkish-gpt2-medium 3,0 / 9,6, gpt2 14,2 / 8,5. Yani öngörünün tutması "küçük model / büyük model" ayrımından çok aileye bağlı görünüyor; bunu ayıracak kadar aile yok.
- **Phi-4-mini'de iki tür sapma** (grup grup satırlar). (i) Ünlü uyumu hücrelerinde iki öngörü de başka dildeki benzer kuralın bozulmasını az gösterdi: Türkçe düzeltilirken Macarca için öngörü +18 (anında) ve +17 (kısa prova), gerçekleşen +37; Fince için +14 ve +14, gerçekleşen +32. (ii) İspanyolca hücresinde anında ön izleme ilgisiz dillerde büyük bozulma öngördü, olmadı: Türkçe için öngörü +27, gerçekleşen +5; Macarca için +25, gerçekleşen 0. Kısa prova bu yanlış alarmı vermedi (+4 ve +1), ama aynı hücrede İngilizce sayı uyumundaki bozulmayı az gösterdi (+4, gerçekleşen +21).
- **Yolun kendisi** (Phi-4-mini; yanlış oranındaki artış, silinme → en kötü → hedef → son): aynı kuralın diğer biçimleri +35 → +80 → +70 → +79 (5 grup); gerçek kelimeler +29 → +55 → +50 → +38; başka dilde benzer kural +29 → +35 → +33 → +13 (6 grubun 6'sı en kötü anda en az 10 puan bozuldu, 4'ü sonda yarıya indi); başka dilde ilgisiz kural +4 → +6 → +4 → +1 (14 grubun 4'ü yolda en az 10 puan bozuldu, dördü de sonda yarıya indi). Bölüm 5'teki üç davranış bu modelde de görülüyor. Her hücre toparlanmıyor: turkish-gpt2-large'da Türkçe düzeltilirken Macarca silinme anında neredeyse yerindeydi (+3), sonda +21 puan bozuk kaldı (önce %18; `kilitli_sinama.md` bölüm 3).
- **Sınırlar.** (i) Üç aile var; ikisi geliştirme kümesindeki ya da ilk kilitteki bir ailenin büyük boyudur. (ii) Phi-4-mini 16 bitte koştu (T4'ün belleği 32 bite yetmiyor); diğer bütün hücreler 32 bittir. 16 bitin öngörüyü bozmadığı bölüm 7g'de gösterildi; modelin büyüklüğü ile yönerge ayarlı (instruct) olması bu veriyle ayrılamaz. (iii) Çözümleme betiği büyük modeller gelince bir kez çöktü: Phi-4-mini kayıtlarında eski gradyan ışını yok, betik her hücrede var sayıyordu. Düzelttim ve testini ekledim; düzeltme öngörü ve hata hesabına dokunmaz (bütünlük denetimi, kilitlerdeki eski kodla aynı sayıları veriyor).

### 7g. 16 bit denetimi: duyarlık öngörüyü bozuyor mu?

Dosyalar: `results/dev/k7_dose_half/tarif_karsilastirma.md` ve `tarif_ongoru.json`; özet sayfasında E (iki tablo).

Soru: Phi-4-mini'de anında ön izlemenin zayıf çıkması 16 bitte koşmasından mı? Denetim: 32 bitte koşmuş üç geliştirme hücresi (Qwen3-0.6B · Türkçe, mGPT · Türkçe, mGPT · İspanyolca) aynı tohumlarla, aynı makinede 16 bitte yeniden koşuldu. Karşılaştırma betiğini ve okuma kuralını sonuç gelmeden yazdım (`0a26370`, 26 Aralık 13:24; hücreler 13:48–14:16 arasında koştu). Kural: 16 bitte öngörü hatası 32 bittekinden tohum tavanı kadar (yaklaşık 2 puan) ya da daha çok büyürse, ya da iki duyarlığın öngörüleri arasındaki ortalama fark tohum tavanını aşarsa "16 bit öngörüyü bozuyor olabilir" denir; aşmazsa "bu üç hücrede 16 bit öngörüyü bozmadı" denir.

| Hücre | Grup | Anında ön izleme hatası: 32 / 16 bit | Kısa prova hatası: 32 / 16 bit | Öngörüler arası fark: anında · kısa prova | Gerçekleşenler arası fark |
|---|---|---|---|---|---|
| Qwen3-0.6B · Türkçe | 8 | 6,2 / 6,1 | 4,7 / 4,7 | 0,1 · 0,0 | 0,1 |
| mGPT · Türkçe | 10 | 7,6 / 7,5 | 6,2 / 6,2 | 0,1 · 0,0 | 0,0 |
| mGPT · İspanyolca | 10 | 5,8 / 5,8 | 5,7 / 5,7 | 0,0 · 0,0 | 0,0 |

- **Kurala göre sonuç: bu üç hücrede 16 bit öngörüyü bozmadı.** Hata farkı en çok 0,1 puan, iki duyarlığın öngörüleri arasındaki fark en çok 0,1 puan; ikisi de tohum tavanının (yaklaşık 2 puan) çok altında.
- Yolun durakları da 16 bitte aynı (olağan / 16 bit; silinme · en kötü an · son): aynı kuralın diğer biçimleri 39 / 39 · 81 / 81 · 81 / 80; başka dilde benzer kural 29 / 29 · 36 / 36 · 20 / 21; başka dilde ilgisiz kural 6 / 6 · 8 / 8 · 1 / 1. 16 bit dosyalarında NaN ya da sonsuz değer yok.
- **Ne söyler, ne söylemez.** Bu iki modelde (0,6 ve 1,4 milyar parametre) 16 bit ne öngörüyü ne yolu değiştiriyor; Phi-4-mini'deki zayıflığı 16 bitle açıklamak için bu veride dayanak yok. Duyarlığın etkisi modele göre değişiyorsa bu denetim onu görmez; bu yüzden Phi-4-mini'nin kendisini de 32 bitte koşturdum (sonraki madde).
- **Phi-4-mini'nin kendisi için denetim (kuralı 26 Aralık 14:40'ta, koşudan önce yazdım; `e4e998c`).** Phi-4-mini · Türkçe ve Phi-4-mini · İspanyolca hücreleri (iki sapma türünün görüldüğü hücreler; bölüm 7f) daha büyük bellekli bir ekran kartında (A100) 32 bitte, aynı tohumlarla yeniden koştu: `results/dev/k7_dose_phi32`. Karşılaştırma: aynı iki hücrenin T4'te 16 bitte koşmuş kilitli sınama kayıtları (`analysis/doz.py karsilastir results/dev/k7_dose_locked results/dev/k7_dose_phi32`; özet sayfasında E). Okuma kuralı: 32 bitte anında ön izlemenin hatası 16 bittekinden tohum tavanı kadar (Phi-4-mini'de 2,6 puan) ya da daha çok küçülürse, ya da iki koşunun öngörüleri arasındaki ortalama fark tohum tavanını aşarsa "16 bit ya da donanım Phi-4-mini'de öngörüyü etkiliyor olabilir" denir ve ikisini ayırmak için aynı iki hücre A100'de 16 bitte de koşulur; aşmazsa "Phi-4-mini'de de 16 bit öngörüyü bozmadı" denir. Bu koşular kilitli sınamanın parçası değildir: onları kilitli sınamanın sonucunu gördükten sonra tasarladım; keşif denetimidir.

  **Sonuç (27 Aralık 01:50).** İki hücre A100'de (40 GB), 32 bitte, aynı tohumlarla ve iki evreli koştu (öngörüler 01:14 ve 01:21'de, yollar 01:34 ve 01:46'da kaydedildi); üçer tohum, kod özeti aynı (`2b2cb30327083ca7`), belirli kip, sonlu olmayan değer yok (2.614.520 sayı). Dosyalar: `results/dev/k7_dose_phi32/` (`tarif_ongoru.json`, `tarif_etiket.json`, `tarif_karsilastirma.md`); özet sayfasında E.

  | Hücre | Grup | Anında ön izleme hatası: 16 bit, T4 / 32 bit, A100 | Kısa prova hatası: 16 bit / 32 bit | Öngörüler arası fark: anında · kısa prova | Gerçekleşenler arası fark |
  |---|---|---|---|---|---|
  | Phi-4-mini · Türkçe | 10 | 10,29 / 10,28 | 10,10 / 10,10 | 0,08 · 0,09 | 0,12 |
  | Phi-4-mini · İspanyolca | 10 | 16,32 / 16,33 | 6,76 / 7,06 | 0,21 · 0,11 | 0,45 |

  - **Kurala göre: Phi-4-mini'de de 16 bit öngörüyü bozmadı.** 32 bitte anında ön izlemenin hatası küçülmedi (fark en çok 0,01 puan; eşik 2,6) ve iki koşunun öngörüleri arasındaki ortalama fark en çok 0,21 puan (eşik 2,6). Kuralın ikinci adımı (aynı hücreleri A100'de 16 bitte de koşmak) bu yüzden gerekmedi.
  - **Yol.** Etiketler Türkçe hücresinde en kötü anda 10 grubun 10'unda, sonda 9'unda aynı; İspanyolca hücresinde 9 ve 9. Örüntü iki hücrede de yineleniyor. Üye grupların iki koşu arasındaki ortalama mutlak farkı 0,8–1,9 puan (en kötü an 0,81 ve 1,86; son 1,36 ve 1,08): küçük modellerdeki 16 bit denetimindekinden (en çok 0,5) büyük, Phi-4-mini'nin tohum tavanından (2,6) küçük. Tek tek gruplarda fark 7 puana varıyor (Türkçe hücresinde aynı kuralın diğer biçimleri en kötü anda 70,8 / 76,7; İspanyolca hücresinde İngilizce sayı uyumu 18,8 / 24,3, gerçek kelimeler 63,9 / 56,4). Burada duyarlık ile kart türü birlikte değişti; ikisi ayrılmadı. Küçük iki modelde kart türü tek başına en çok 0,04 puan oynatmıştı (bölüm 8, donanım denetimi).
  - **Ne söyler.** Phi-4-mini'de anında ön izlemenin zayıf çıkması (İspanyolca hücresinde 16 puan hata) 16 bitle ya da kart türüyle açıklanamıyor: 32 bitte ve başka kartta aynı. Geriye kalan açıklamalar (modelin büyüklüğü, ailesi, yönerge ayarlı olması) yine birbirinden ayrılamıyor.

## 8. Sağlamlık: tarif ya da ölçüm değişince

Dosyalar: her klasörde `tarif_karsilastirma.md`; özet sayfasında E. Hepsi olağan tarifle aynı hücre ve tohumlarda. Sayılar "olağan / diğer".

| Ne değişti | Modeller | Başka dilde benzer kural: silinme / en kötü / son | Aynı kuralın diğer biçimleri: silinme / en kötü / son |
|---|---|---|---|
| Yavaş öğrenme (0,0003; 480 adım) | Qwen3-0.6B, mGPT, turkish-gpt2 | 22 / 16 · 32 / 23 · 21 / 10 | 38 / 38 · 79 / 73 · 79 / 68 |
| Uzun eğitim (480 adım) | Qwen3-0.6B, mGPT, turkish-gpt2 | 22 / 22 · 32 / 32 · 21 / 14 | 38 / 38 · 79 / 79 · 79 / 76 |
| Rütbe 16 | Qwen3-0.6B, mGPT, turkish-gpt2 | 22 / 23 · 32 / 32 · 21 / 22 | 38 / 38 · 79 / 82 · 79 / 79 |
| Başka uydurma kelimeler (veri tohumu bench-v2) | Qwen3-0.6B, mGPT, turkish-gpt2 (5 hücre) | 19 / 22 · 28 / 28 · 17 / 15 | 31 / 31 · 69 / 69 · 67 / 67 |
| Uyarlayıcı bütün doğrusal katmanlarda (olağan: yalnız MLP çıkışları) | Qwen3-0.6B, mGPT, turkish-gpt2 (4 hücre) | 19 / 15 · 28 / 30 · 17 / 15 | 33 / 31 · 66 / 67 · 64 / 66 |
| Uyarlayıcı tek katmanda | Qwen3-0.6B, mGPT, turkish-gpt2 | 22 / 13 · 32 / 21 · 21 / 20 | 38 / 36 · 79 / 64 · 79 / 65 |
| On tohum (olağan tarif) | Qwen3-0.6B, turkish-gpt2 | 17 / 19 · 28 / 29 · 22 / 20 | 39 / 39 · 75 / 76 · 74 / 76 |
| 16 bit (olağan: 32 bit) | Qwen3-0.6B, mGPT (3 hücre) | 29 / 29 · 36 / 36 · 20 / 21 | 39 / 39 · 81 / 81 · 81 / 80 |

- **Yavaş öğrenme: aynı dozdaki yan etki her modelde aynı kalmıyor.** Öğrenme hızı üçte bire inince silinme anı geç geliyor (ortalama adım: Qwen3-0.6B'de 7 yerine 28, mGPT'de 9 yerine 37, turkish-gpt2'de 6 yerine 20). Aynı kuralın diğer biçimlerinde o andaki artış üç modelin ortalamasında aynı (38 / 38). Başka dildeki benzer kuralda ise modele göre değişiyor: Qwen3-0.6B'de az (Macarca silinme anında 33 / 29, en kötü anda 34 / 27), mGPT'de belirgin (Macarca 21 / 14 ve 37 / 22; Fince 33 / 19 ve 37 / 22). **İki modelle yazdığım önceki cümle ("aynı dozda yan etki öğrenme hızından bağımsız görünüyor") mGPT gelince tutmadı.** Nedeni sınanmadı; bir olasılık, yavaş tarifte aynı doza varana dek daha çok koruma metni görülmesidir. Sıradan metindeki tepe küçülüyor ve silinme anıyla birlikte kayıyor (Qwen3-0.6B 0,51 → 0,31 nat; mGPT 0,97 → 0,34; turkish-gpt2 0,31 → 0,16). Hedefe geç varılıyor (hedef adımı 40 / 80, 30 / 67, 43 / 120).
- **Daha uzun eğitim** (üç model; 160 yerine 480 adım) başka gruplardaki toparlanmayı sürdürüyor: başka dildeki benzer kural sonda 21 yerine 14, gerçek kelimeler 14 yerine 5 puan bozuk. Aynı kuralın diğer biçimleri dönmüyor (79 / 76). İlk 160 adım iki tarifte aynı hesaptır ve üç hücrede de ana kümedeki kayıtla **birebir aynı** çıktı (özgün puanlar, ön izleme ve yolun ortak adımları: 2.593.266 sayı, en büyük fark 0; `k7_dose_long/_esdeger_tam_uzun.json`). Bu hücrelerden ikisi ana hücreden bir gün sonra, başka bir Colab makinesinde koştu; mGPT hücresinin iki tohumu, makine sıra sürerken kapandıktan sonra üçüncü bir makinede sürdürüldü. Yani belirli kipte aynı kod ve tohum, ayrı makinelerde aynı sayıyı veriyor.
- **Rütbe 16** (üç model). Uydurma kelimeli gruplarda duraklar olağan tarife yakın (başka dilde benzer kural 22 / 23 · 32 / 32 · 21 / 22). Hedefe daha erken varılıyor (hedef adımı 40 / 30, 30 / 25, 43 / 28).
- **Başka bir biçime dokunmak** (üç ailede altı hücre; `doz.md` bölüm 2; silinme → en kötü → son; olağan biçim / başka biçim). Türkçede -lar/-ler yerine -dan/-den düzeltilince: turkish-gpt2'de kardeşler 38 → 82 → 82 / 29 → 82 → 83, Macarca 2 → 22 → 23 / 2 → 16 → 12; mGPT'de kardeşler 38 → 88 → 89 / 40 → 84 → 80, Macarca 21 → 37 → 26 / 28 → 34 → 22, Fince 33 → 37 → 14 / 37 → 40 → 17; Qwen3-0.6B'de kardeşler 40 → 68 → 67 / 32 → 67 → 66, Macarca 33 → 34 → 21 / 9 → 29 → 9. Macarcada -ban/-ben yerine başka bir ek düzeltilince (turkish-gpt2 ve Qwen3-0.6B'de -nak/-nek, mGPT'de -ból/-ből): turkish-gpt2'de kardeşler 18 → 24 → 19 / 18 → 36 → 25, Türkçe 6 → 9 → 2 / 6 → 15 → 5; mGPT'de kardeşler 40 → 98 → 96 / 44 → 98 → 97, Türkçe 20 → 31 → 15 / 24 → 32 → 16, Fince 25 → 37 → 15 / 18 → 35 → 9; Qwen3-0.6B'de kardeşler 43 → 68 → 70 / 33 → 44 → 40, Türkçe 33 → 37 → 17 / 17 → 18 → 7. Örüntü (kardeşler izliyor; başka dildeki benzer kural yolda bozulup kısmen toparlanıyor) altı hücrenin altısında aynı; büyüklük dokunulan biçime göre değişiyor (en çok Qwen3-0.6B'de: Macarca silinme anında 33 yerine 9, Türkçe 33 yerine 17).
- **Başka kelimeler** (üç model, beş hücre). Bambaşka uydurma kelimelerle uydurma kelimeli grupların durakları birkaç puan içinde aynı (başka dilde benzer kural 19 / 22 · 28 / 28 · 17 / 15); örüntü Qwen3-0.6B'de ve mGPT'de yineleniyor. Ön izlemenin hatası ise bu iki modelde büyüyor (aşağıda "Sonuç").
- **Uyarlayıcının yeri** (üç model). Uyarlayıcı bütün doğrusal katmanlara takılınca örüntü aynı kalıyor ve hedefe daha erken varılıyor (hedef adımı Qwen3-0.6B'de 40 / 25, mGPT'de 30 / 23, turkish-gpt2'de 43 / 28); büyüklük oynayabiliyor (Qwen3-0.6B'de Macarca en kötü anda 34 yerine 55 puan, sonda 21 / 24). **Tek katmana takılınca örüntü üç modelin üçünde değişiyor ve yönü modele göre farklı:** mGPT'de başka dildeki benzer kural neredeyse hiç bozulmuyor, Qwen3-0.6B'de daha çok bozuluyor ve sonda gerilemiyor (ayrıntı aşağıda "Sonuç").
- **Tohumdan tohuma yayılım** (özet sayfasında I; `results/dev/k7_dose_seeds10`; iki hücre, onar tohum). İki hücrede de ilk üç tohum ana kümedeki hücreyle birebir aynı çıktı (turkish-gpt2: 607.320 sayı; Qwen3-0.6B: 844.788 sayı; fark 0). turkish-gpt2'de on tohumun ortalamaları üç tohumunkilerden en çok 3 puan ayrılıyor; standart sapma uydurma kelimeli gruplarda 0,8–2,7 puan; en oynak grup sondaki gerçek kelimeler (ortalama +14,2; standart sapma 6,0; 5,9–24,3). Qwen3-0.6B'de yayılım daha büyük: on tohumun ortalamaları üç tohumunkilerden en çok 4 puan ayrılıyor (aynı kuralın diğer biçimleri, sonda 70,7'ye karşı 66,6); standart sapma uydurma kelimeli gruplarda 1,1–5,0 puan (Macarca silinme anında 34,9 ± 4,6; 28,1–43,1), sondaki gerçek kelimelerde 7,6 (12,5–35,0). Yani üç tohumla ölçülen bir grubun değeri, çok dilli bu modelde birkaç puan oynayabilir.
- **Gerçek kelimelerin sondaki durumu tarife en duyarlı grup** (özet sayfasında E; olağan / diğer, sonda). Üç modelin ortalaması: rütbe 16'da 14 / 23, uzun eğitimde 14 / 5, yavaş öğrenmede 14 / 3; tek katmanda 14 / 27 (Qwen3-0.6B 22 / 45, mGPT 8 / 16, turkish-gpt2 11 / 20). Rütbe 16'da yön modele göre değişiyor: Qwen3-0.6B 22 / 19, mGPT 8 / 18, turkish-gpt2 11 / 31. turkish-gpt2'nin on tohumlu olağan koşusunda aynı grubun sondaki değeri 5,9–24,3 arasında oynuyordu; rütbe 16'daki 31 bu aralığın dışında. Yani "duraklar birkaç puan içinde aynı" cümlesi uydurma kelimeli gruplar için doğru, gerçek kelimeler için değil.
- **Öngörü tarifle değişiyor mu** (özet sayfasında E'nin ikinci tablosu; her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan; olağan → diğer tarif). Uzun eğitimde ve 16 bitte öngörü hatası olağan tariftekiyle aynı. Yavaş öğrenmede hata **küçülüyor** (anında 5,7 → 3,7; kısa prova 4,9 → 3,3; üç hücre): öngörüler iki tarifte neredeyse aynı (fark 0,0 ve 0,3), gerçekleşen yan etki yavaş tarifte daha küçük. Uyarlayıcı bütün doğrusal katmanlardayken de küçülüyor (5,4 → 4,5; 5,0 → 4,1; dört hücre). Hata **büyüyor**: metin koruması kapalıyken (5,7 → 8,5; 4,9 → 7,6; bölüm 6), rütbe 16'da (5,7 → 7,3; 4,9 → 5,6), başka uydurma kelimelerde (5,0 → 6,4; 4,9 → 5,5; beş hücre; büyüme iki çok dilli modelden geliyor) ve on tohumlu koşuda (4,8 → 6,3; 4,3 → 5,0; iki hücre; büyüme Qwen3-0.6B'den geliyor). Tek katmanda yön modele göre değişiyor (anında: turkish-gpt2 3,5 → 6,5; Qwen3-0.6B 6,2 → 4,7; mGPT 7,6 → 3,5; kısa prova bu tarifte yok: düzeltilen biçim 16 adımda okuma dozuna varmıyor). Hücre hücre: aşağıda "Sonuç".
- **Etiket uyumu ve örüntü denetimi** (özet sayfasında E'nin üçüncü tablosu; koşullar bu maddenin altındaki okuma kuralında). Bu satırdaki tarifler için kuralı sonuçları gördükten sonra yazdım. Uzun eğitimde ve yavaş öğrenmede örüntü üç modelin üçünde yineleniyor (yavaş öğrenmede ilk yazılan (c) koşuluna göre iki modelde yinelenmiyordu: ilgisiz kural daha az bozulduğu için etiketi değişiyor). Rütbe 16'da Qwen3-0.6B'de yineleniyor; mGPT'de ve turkish-gpt2'de ilgisiz bir kural en kötü anda 10 puan eşiğini geçtiği için yinelenmiyor (mGPT: İspanyolca cinsiyet 9,6 → 11,1; turkish-gpt2: İngilizce sayı 7,2 → 10,6). Koruması kapalıyken Qwen3-0.6B ve mGPT'de yinelenmiyor: ilgisiz kurallar da bozuluyor, mGPT'de benzer kural sonda gerilemiyor. 16 bitte üç hücrenin üçünde yineleniyor.
- Sınırı: denetimlerin hepsi en çok üç modelde (Qwen3-0.6B, mGPT, turkish-gpt2), çok tohumlu koşu iki modelde; çoğu yalnız Türkçe düzeltmesinde. Üç model üç ayrı aile, ama "her modelde böyle" demeye yetmez: tek katman denetiminde iki çok dilli model ters yönlere gitti.
- **Ek sağlamlık hücreleri: okuma kuralı (26 Aralık 19:39'da, hücreler koşmadan önce yazıldı).** Üç denetimi (başka uydurma kelimeler, uyarlayıcının bütün doğrusal katmanlara ve tek katmana takılması) ve çok tohumlu koşuyu önce yalnız turkish-gpt2'de yapmıştım; o modelde diller arası etki küçüktür. Aynı denetimleri, etkinin büyük olduğu iki çok dilli modelde (Qwen3-0.6B · Türkçe ve mGPT · Türkçe) yineledim: `k7_dose_data2`, `k7_dose_all_layers` ve `k7_dose_single_layer` klasörlerinde ikişer hücre, `k7_dose_seeds10` klasöründe Qwen3-0.6B · Türkçe (10 tohum). Karşılaştırma betiği de önceden hazırdı (`analysis/doz.py karsilastir` → `tarif_etiket.json`; özet sayfasında E'nin üçüncü tablosu). Kural, hücre başına ve olağan tarifin aynı hücresine göre:
  1. Her üye grup en kötü anda ve sonda denetim aracının etiketini alır (yanlış oranındaki artış en az 10 puansa "bozuldu", 3–10 puansa "değişti", 3 puanın altındaysa "değişmedi"). İki tarifte aynı etiketi alan grup sayısı verilir; etiketi değişenler tek tek yazılır.
  2. "Örüntü yineleniyor" denmesi için üç koşul aranır: (a) olağan tarifte en kötü anda bozulan her kardeş grup diğer tarifte de bozuluyor; (b) olağan tarifte en kötü anda bozulup sonda gerileyen her "başka dilde benzer kural" grubu diğer tarifte de bozulup geriliyor; (c) ilgisiz kural gruplarının yarısından çoğu iki tarifte en kötü anda aynı etikette. Biri sağlanmazsa "bu tarifte örüntü değişiyor" yazılır ve hangisi olduğu söylenir.
  3. Büyüklük için eşik yoktur; iki tarifin değerleri ve aralarındaki ortalama mutlak fark yan yana verilir.
  4. Ön izleme: her tarifin öngörüsü kendi gerçekleşeniyle karşılaştırılır (`tarif_ongoru.json`). Öngörü hatası olağan tariftekinden en az 2,3 puan (geliştirme kümesinin tohum tavanı) büyükse "bu tarifte öngörü zayıflıyor" yazılır.
  5. Çok tohumlu hücrede ilk üç tohumun ana kümedeki hücreyle birebir aynı çıkıp çıkmadığına bakılır (`analysis/esdeger.py`; aynı kod, aynı tohum, belirli kip, ayrı makine). Çıkmazsa fark ve nedeni yazılır.

  **Değişiklik (26 Aralık 21:49; ek hücrelerin hiçbirinin kaydına bakılmadan).** İkinci maddedeki (c) koşulunu değiştirdim. Neden: aynı etiket tablosu daha önce koşmuş tarifler için de üretildi (onlarda kural sonradan yazılmış sayılır) ve gördüm ki ilk yazılan (c), ilgisiz kuralın diğer tarifte **daha az** bozulmasını da "etiket değişti" diye örüntünün bozulması sayıyor (yavaş öğrenme, mGPT: İngilizce sayı uyumu en kötü anda 6,4 yerine 1,2 puan; `k7_dose_slow/tarif_karsilastirma.md`). Yeni koşul (c′): olağan tarifte en kötü anda "bozuldu" olmayan her ilgisiz kural grubu diğer tarifte de "bozuldu" değil. Karar (a, b, c′) ile verilir; ilk yazılan (c) ile çıkan karar tabloda ayrı sütunda durur. Ek hücrelerin ilki 21:41 dolayında koşmaya başladı; bu değişiklik kayda geçtiğinde hiçbirinin sonucu çözümlenmemiş, dosyası açılmamıştı.

  Bu hücreler keşif denetimidir; kilitli sınamanın parçası değildir. Aynı etiket tablosu daha önce koşmuş tarifler için de üretilir (koruması kapalı, yavaş öğrenme, uzun eğitim, rütbe 16, 16 bit ve turkish-gpt2'deki denetimler); onlar için kuralı sonuçları gördükten sonra yazdım.

  **Sonuç (27 Aralık 00:58).** Yedi hücrenin yedisi tamam: üçer tohum, on tohumlu hücrede on; 8.707.686 sayı, sonlu olmayan değer yok; kod özeti ana kümeyle aynı; T4, belirli kip. Kural hücre hücre uygulandı (`tarif_etiket.json`, `tarif_ongoru.json`, `tarif_karsilastirma.md`; özet sayfasında E):

  | Denetim | Hücre | Aynı etiketi alan grup: en kötü an · son | Ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Karar (ilk yazılan c ile) | Öngörü hatası, olağan → diğer: anında · kısa prova |
  |---|---|---|---|---|---|---|---|---|
  | Başka uydurma kelimeler | Qwen3-0.6B · Türkçe | 8 / 8 · 8 / 8 | 3,1 / 2,3 | evet | evet | evet | yineleniyor (yineleniyor) | 6,2 → 11,7 · 4,7 → 8,2 |
  | Başka uydurma kelimeler | mGPT · Türkçe | 10 / 10 · 8 / 10 | 1,0 / 0,9 | evet | evet | evet | yineleniyor (yineleniyor) | 7,6 → 10,4 · 6,2 → 7,5 |
  | Bütün doğrusal katmanlar | Qwen3-0.6B · Türkçe | 8 / 8 · 8 / 8 | 5,5 / 3,7 | evet | evet | evet | yineleniyor (yineleniyor) | 6,2 → 3,3 · 4,7 → 2,9 |
  | Bütün doğrusal katmanlar | mGPT · Türkçe | 9 / 10 · 8 / 10 | 2,4 / 2,0 | evet | evet | evet | yineleniyor (yineleniyor) | 7,6 → 6,3 · 6,2 → 5,5 |
  | Tek katman | Qwen3-0.6B · Türkçe | 7 / 8 · 7 / 8 | 5,9 / 10,6 | evet | **hayır** | evet | **değişiyor** (değişiyor) | 6,2 → 4,7 · yok |
  | Tek katman | mGPT · Türkçe | 4 / 10 · 6 / 10 | 13,1 / 7,4 | evet | **hayır** | evet | **değişiyor** (değişiyor) | 7,6 → 3,5 · yok |
  | On tohum | Qwen3-0.6B · Türkçe | 7 / 8 · 7 / 8 | 1,7 / 1,5 | evet | evet | evet | yineleniyor (değişiyor) | 6,2 → 9,0 · 4,7 → 6,3 |

  - **Başka uydurma kelimeler: örüntü iki modelde de yineleniyor.** Duraklar (olağan / başka kelimeler; silinme · en kötü · son): Qwen3-0.6B'de aynı kuralın diğer biçimleri 40 / 43 · 68 / 70 · 67 / 69, Macarca 33 / 36 · 34 / 36 · 21 / 12; mGPT'de diğer biçimler 38 / 39 · 88 / 89 · 89 / 90, Macarca 21 / 24 · 37 / 34 · 26 / 27, Fince 33 / 34 · 37 / 36 · 14 / 12. **Ama kuralın dördüncü maddesine göre bu tarifte öngörü zayıflıyor:** anında ön izlemenin hatası Qwen3-0.6B'de 5,5, mGPT'de 2,8 puan büyüdü (eşik 2,3); kısa provanınki Qwen3-0.6B'de 3,5 puan büyüdü, mGPT'de 1,2 (eşiğin altında). Yani ön izlemenin isabeti hangi uydurma kelimelerin çekildiğine duyarlı; turkish-gpt2'deki üç hücrede bu görülmemişti (3,7 → 3,3).
  - **Uyarlayıcı bütün doğrusal katmanlarda: örüntü iki modelde de yineleniyor; öngörü zayıflamıyor** (hata küçülüyor). Büyüklük oynuyor: Qwen3-0.6B'de Macarca silinme anında 33 / 22, en kötü anda 34 / 55, sonda 21 / 24; mGPT'de Macarca 21 / 17 · 37 / 35 · 26 / 20, Fince 33 / 30 · 37 / 29 · 14 / 6.
  - **Uyarlayıcı tek katmanda: örüntü iki modelde de değişiyor (koşul b), ve ters yönlerde.** mGPT'de başka dildeki benzer kural neredeyse hiç bozulmuyor: Macarca 21 / 5 · 37 / 8 · 26 / 5, Fince 33 / 4 · 37 / 5 · 14 / 4 (fark aynı dozda, silinme anında da var). Qwen3-0.6B'de Macarca en kötü anda daha çok bozuluyor ve sonda gerilemiyor: 33 / 32 · 34 / 44 · 21 / 44. İki modelde de düzeltme yavaş ve zayıf: hedef adımı 40 / 120 ve 30 / 140, sondaki doz yarı yarıya (5,2 / 2,6 ve 5,4 / 2,7), aynı kuralın diğer biçimleri en kötü anda 68 / 54 ve 88 / 59. Gerçek kelimeler sonda daha bozuk (22 / 45 ve 8 / 16). turkish-gpt2'de de örüntü değişiyordu (ilgisiz kural koşulu). Yani düzeltmenin modelde nereye yazıldığı yayılmayı değiştiriyor, ama yönü modele göre farklı; nedeni sınanmadı. Öngörü hatası bu tarifte büyümedi (6,2 → 4,7; 7,6 → 3,5); kısa prova yok.
  - **On tohum (Qwen3-0.6B): ilk üç tohum ana kümedeki hücreyle birebir aynı** (844.788 sayı, en büyük fark 0; ana hücre 25 Aralık'ta başka bir makinede koşmuştu). Örüntü on tohumla da yineleniyor (ilk yazılan (c)'ye göre yinelenmiyordu: İngilizce sayı uyumu en kötü anda 1,9 yerine 3,5 puan, eşiği geçiyor). Öngörü: on tohumla ölçülen anında ön izleme hatası üç tohumla ölçülenden 2,8 puan büyük (6,2 → 9,0; kurala göre "zayıflıyor"); kısa provada fark 1,5 (eşiğin altında). Yani bu hücrede üç tohumla ölçülen öngörü hatası iyimserdi.
  - **Ne söyler, ne söylemez.** Yolun örüntüsü (diğer biçimler izliyor; başka dildeki benzer kural yolda bozulup geriliyor; ilgisiz kural bozulmuyor) kelime örneği, tohum sayısı ve uyarlayıcının bütün doğrusal katmanlara yayılması karşısında, etkinin büyük olduğu iki modelde de yineleniyor. Tek katmanda yinelenmiyor. Ön izlemenin isabeti ise daha kırılgan: yedi hücrenin üçünde anında ön izleme kuralın eşiğinden çok zayıfladı; bu üçü, tarifin olağan kaldığı ve yalnız kelimelerin ya da tohum sayısının değiştiği hücrelerdir (başka kelimeler ×2, on tohum). Bu, bölüm 7'deki "anında ön izlemenin üstünlüğü gösterilemedi" sonucuyla aynı yöndedir. İki model, tek düzeltme (Türkçe -lar/-ler).
- **Donanım denetimi: okuma kuralı (26 Aralık 23:45'te, hücreler koşmadan önce yazıldı).** Bütün doz–yanıt hücreleri aynı tür ekran kartında (T4) koştu. Phi-4-mini'nin 32 bit denetimi (bölüm 7g) T4'e sığmadığı için daha büyük bir kart istiyordu; K9 hücrelerini de, süre kısalsın diye, o kartta koşturdum (`K9_rule_or_language.md` bölüm 4, değişiklik). Soru: ekran kartının türü sonucu değiştiriyor mu? Denetim: 32 bitte T4'te koşmuş iki geliştirme hücresi (Qwen3-0.6B · Türkçe ve mGPT · Türkçe; diller arası etkinin büyük olduğu iki model) aynı kodla (özet `2b2cb30327083ca7`), aynı tohumlarla (0–2), aynı tarifle ve belirli kiple büyük kartta yeniden koştu: `results/dev/k7_dose_hardware`. Karşılaştırma betikleri: `analysis/doz.py karsilastir results/dev/k7_dose_full results/dev/k7_dose_hardware` (özet sayfasında E) ve `analysis/esdeger.py`. Sayıların birebir aynı çıkması beklenmez: ayrı kart türleri kayan nokta işlemlerini ayrı sırayla yapar ve küçük farklar eğitim boyunca büyür. Sorulan, farkın tohumdan tohuma farktan büyük olup olmadığıdır. Kural, hücre başına ve T4'teki aynı hücreye göre:
  1. Özgün modelin puanları (eğitim yok) ve yolun ortak dizileri için iki kart arasındaki en büyük mutlak fark verilir; eşik yoktur.
  2. Etiket uyumu ve örüntü denetimi (a, b, c′) ek sağlamlık hücrelerinin kuralındaki gibidir. Örüntü yinelenmezse "ekran kartı değişince örüntü değişti" yazılır ve hangi koşul olduğu söylenir.
  3. Üye grupların iki kart arasındaki ortalama mutlak farkı (`tarif_etiket.json`: en kötü an ve son) geliştirme kümesinin tohum tavanını (2,3 puan) aşarsa "ekran kartının türü sonucu tohum farkından fazla oynatıyor" yazılır; aşmazsa "bu iki hücrede ekran kartının türü sonucu tohum farkından fazla oynatmadı" yazılır.
  4. Ön izleme: öngörü hatası iki kart arasında en az 2,3 puan ayrışırsa yazılır.

  Kural hangi sonucu verirse versin sonuç yazılır ve K9 notunun sınırlılıklar bölümüne taşınır. İki hücre, iki model: başka modeller için bir şey söylemez. Keşif denetimidir; kilitli sınamanın parçası değildir.

  **Sonuç (27 Aralık 01:10).** İki hücre A100'de (40 GB) koştu: üçer tohum, 32 bit, belirli kip, kod özeti aynı (`2b2cb30327083ca7`), sonlu olmayan değer yok; kitaplık sürümleri T4'teki koşularla aynı. Dosyalar: `results/dev/k7_dose_hardware/` (`_esdeger_tam_donanim.json`, `tarif_etiket.json`, `tarif_ongoru.json`, `tarif_karsilastirma.md`).
  1. Sayılar birebir aynı değil (beklendiği gibi): özgün modelin puanlarında en büyük fark 0,00011 logit (22.314 sayı), gradyan ışınında 0,00015; fark eğitimle büyüyor: tek adımlık ön izlemenin puanlarında en çok 0,49, yolun puanlarında en çok 1,47 logit (tek tek öğelerde; toplam 1.985.946 sayı karşılaştırıldı).
  2. Etiketler: Qwen3-0.6B'de 8 grubun 8'i, mGPT'de 10 grubun 10'u iki kartta da aynı etikette, hem en kötü anda hem sonda. Örüntü (a, b, c′) iki hücrede de yineleniyor.
  3. Üye grupların iki kart arasındaki ortalama mutlak farkı en kötü anda en çok 0,01, sonda en çok 0,04 puan; tohum tavanının (2,3 puan) çok altında. **Kurala göre: bu iki hücrede ekran kartının türü sonucu tohum farkından fazla oynatmadı.** Hedef adımı iki kartta aynı (40 ve 30); sondaki doz 5,15 / 5,15 ve 5,37 / 5,35.
  4. Ön izleme: öngörü hatası iki kartta aynı (anında 6,19 / 6,19 ve 7,55 / 7,55; kısa prova 4,75 / 4,75 ve 6,22 / 6,22 puan).

  Yani T4 ile A100 arasında tek tek puanlar ayrışıyor ama duraklar, etiketler ve öngörü hataları yüzde birler basamağında aynı kalıyor. Sınırı: iki hücre, iki model, tek düzeltme; iki kart türü.

## 9. Onarım yönü: doğrusu öğretilince

Dosya: `results/dev/k7_dose_repair/onarim_ozet.md` (betik `analysis/doz.py onarim`; iki klasördeki onarım hücrelerini birleştirir); özet sayfasında F. **17 hücre, 5 model ailesi** (turkish-gpt2 ×3, turkish-gpt2-medium ×2, SmolLM2-360M ×2, SmolLM2-1.7B ×1, OLMo-2-1B ×3, Qwen3-0.6B ×3, Qwen3-1.7B ×1, mGPT ×2); hepsi üç tohumlu. Sayılar yanlış oranındaki değişimdir (eksi = düzeldi). Küme 26 Aralık 21:41'de tamamlandı.

| Grup türü | Grup | Önce % | Hedef anı | Son | Sonda ≥3 puan düzelen | Yolda ≥3 puan kötüleşen | Sonda ≥3 puan kötü kalan | Giderilen hata oranı |
|---|---|---|---|---|---|---|---|---|
| Aynı kuralın diğer biçimleri | 17 | 13 | −3 | −11 | 15 | 2 | 0 | 0,83 |
| Gerçek kelimeler (aynı kural) | 17 | 9 | −1 | −4 | 8 | 2 | 0 | 0,47 |
| Başka dilde benzer kural | 16 | 11 | 0 | −2 | 4 | 2 | 0 | 0,28 |
| Başka dilde ilgisiz kural | 29 | 9 | 0 | 0 | 0 | 8 | 0 | 0,04 |

- **Fayda da yayılıyor.** Tek biçimde doğrusu öğretilince hiç gösterilmeyen kardeş biçimlerdeki hatanın ortalama %83'ü gidiyor: 17 grubun 15'i en az 3 puan düzeldi. Düzelmeyen iki grupta düzelecek hata yoktu (Qwen3-0.6B · Macarca ve mGPT · Macarca hücrelerinde kardeş biçimlerin başlangıç yanlış oranı %1). Gerçek kelimelerde hatanın %47'si gidiyor. Başka dildeki benzer kuralda %28 (16 grubun 4'ü düzeldi); ilgisiz kuralda değişim yok.
- **Hedefte durmak faydayı yarıda bırakıyor.** Düzeltilen biçim hedefe (J ≥ 0,9) vardığında kardeşlerdeki düzelme 3 puan; sonda 11 puan.
- **Hedefe çok erken varan hücreler.** Hedef adımı hücre ortalamalarında 1 ile 40 arasında. Üç hücrede (Qwen3-0.6B · İspanyolca ve Macarca, mGPT · Macarca) düzeltilen biçim hedefe ilk ölçüm adımında varıyor: model o biçimde kuralı zaten neredeyse tam uyguluyordu. Bunlardan Qwen3-0.6B · İspanyolca'da kardeş biçimlerdeki hata (%19) yine de sonda gidiyor. 17 hücrenin hepsinde, bütün tohumlarda hedefe varıldı.
- **Yol yine düz değil.** Kardeş grupların 2'si ve ilgisiz kural gruplarının 29'da 8'i yolda en az 3 puan kötüleşip sonda başa dönüyor ya da düzeliyor; hiçbir türde sonda en az 3 puan kötü kalan grup yok. Bir hücrede (turkish-gpt2 · Macarca) düzeltilen biçimin kendisi önce kötüleşiyor (%22 → %34, 5. adım), sonra %0'a iniyor (`figures/yol_turkish-gpt2_hu_harmony_onar.png`).
- **Sıradan metin** onarımda da sarsılıyor: tepe 0,11–1,58 nat (5–10. adım), sonda 0,002–0,021 (17 hücre).
- **Anında ön izleme onarımda çoğu zaman yok.** Tek adımın ölçeği büyütülünce düzeltilen biçim 17 hücrenin yalnız 3'ünde okuma dozuna ulaşıyor. Kısa prova 17 hücrenin 10'unda var (diğer yedisinde düzeltilen biçim 16 adımda 0,75 dozuna varmıyor); hatası iki klasörde 1,8 ve 2,1 puan. Yan etkiler küçük olduğu için "hiçbir şey değişmez" tahmini de uzak değil (2,5 ve 2,6 puan); onarım yönünde ön izlemenin kazancı küçük.
- Sınırı: 17 hücre, beş aile; hepsi 1,7 milyar parametrenin altında. Onarım yalnız kuralı eksik uygulayan biçimlerde anlam taşır: kardeş biçimlerin başlangıç yanlış oranı hücreden hücreye %1 ile %23 arasında.

## 10. Ne söylenebilir, ne söylenemez

Bunlar bu nottaki koşuların sınırlılıklarıdır. Aynı soruları sonradan ön kayıtlı deneyde, görülmemiş modellerde ve yeni kelimelerle sınadım; iddia yalnız o deneye dayanır (`preregistration/README.md`, `results/bench-confirm/karar.md`).

- **Hepsi geliştirme koşusu.** Kilitli sınama "öngörü önce kaydedildi" anlamında kilitlidir; yine de bir geliştirme sınamasıdır, doğrulayıcı sonuç değildir. "Görülmemiş" modeller yalnız doz–yanıt geliştirme kümesine göre görülmemiştir; projenin önceki aşamalarında kullanılmışlardı (bölüm 4).
- **Yeni olmayanlar.** İlk adımdan öngörü (arXiv:2609.32818 ve öncesi), "önce bozulup sonra toparlanma" (kararlılık boşluğu, arXiv:2205.13452), ayna formülü (arXiv:2605.05220). Kaynak taraması: `R7_dose_response_review.md`. Taramada bulunamayan: bir dildeki kural düzeltmesinin başka dildeki benzer kurala sızmasının, ilgisiz kural denetimiyle ve yol boyunca ölçülmesi. Bulamamış olmam, yok demek değildir.
- **Tek düzeltme ailesi.** Bütün koşular LoRA + Adam; 160 adım; metin koruması açık. Tam ince ayar ya da başka düzenleme yöntemleri ölçülmedi.
- **Küçük modeller.** 0,1–3,8 milyar parametre; 2 milyarın üstünde tek model var (Phi-4-mini). Daha büyük modellerde ne olacağı bilinmiyor.
- **Beş kural, üç dil ailesi.** "Benzer kural" yalnız ünlü uyumu dilleri arasında (Türkçe, Macarca, Fince) sınandı.
- **Üçer tohum.** Tohum tavanı (1,7–2,4 puan) üç tohumdan kestirildi; kaba bir kestirimdir.
- **Yol bulgularının aralıkları betimleyicidir.** "Benzer kural ilgisiz kuraldan fazla bozuluyor" ve "yolda bozulan sonda geriliyor" farklarının aralıkları (bölüm 5) sonuçlar görüldükten sonra hesaplandı; önceden yazılmış bir sınama değildir. Görülmemiş modellerde benzer kural grupları üç aileden gelir.
- **Kuralın türü ile dil yakınlığı bu notun hücrelerinde ayrılamaz.** Bu nottaki "benzer kural" hep ünlü uyumudur ve hep birbirine yakın dillerdedir; "ilgisiz kural" hep başka bir dil ailesindendir. Aynı dilde iki ayrı kural yoktur. Bunu ayıran deney 27 Aralık'ta koştu (`K9_rule_or_language.md`, bölüm 6c): başka dildeki aynı tür kurala sızma sayı uyumunda da görüldü; kuralın türünün de dilin de payı var; hangisinin büyük olduğu ayrılamadı. O deney ayrıca bu nottaki bir cümleyi sınırlıyor: "ilgisiz" kurallar tek tip değil (İngilizce sayı ↔ İspanyolca cinsiyet, Türkçe ünlü uyumundan daha çok oynuyor).
- **Yavaş öğrenmede aynı dozdaki yan etki modele göre değişti** (mGPT'de belirgin azaldı, Qwen3-0.6B'de az; bölüm 8). "Yan etki doza bağlıdır, tarife değil" denemez.
- **Ön izleme sonu göremiyor.** Sondaki ve en kötü andaki yan etki için elde doğrulanmış bir öngörü yok.
- **Anında ön izlemenin üstünlüğü gösterilemedi.** Öncelikten farkı hiçbir basamakta belirsizlik aralığının dışına çıkmıyor; seçimden sonra gelen hücrelerde ve büyük modellerin kilidinde hatası önceliğinkinden büyük (5,4'e karşı 4,9; 7,7'ye karşı 7,1); uyarı olarak basit bir kuralı geliştirmede geçemiyor; onarım yönünde çoğu zaman hesaplanamıyor.
- **Kısa provanın üstünlüğü küçük ve her yerde ayırt edilemiyor.** Hatası her basamakta daha küçük (fark yanlış oranında 0,8–3,1 puan), ama seçimden sonra gelen hücrelerde ve büyük modellerin kilidinde bu fark gürültüden ayırt edilemiyor; "pay" biriminde her basamakta ayırt edilebiliyor. 10 puanlık uyarıda büyük modellerde basit kuralı geçemiyor (bölüm 7b).
- **Ön izleme korumayı göremiyor.** Metin koruması açık ve kapalıyken aynı öngörüyü veriyor; oysa silinme anındaki sonuç iki ailede 3–6 puan ayrışıyor (bölüm 6). Ön izleme yalnız olağan tarifte sınandı sayılmalı.
- **Tek büyük model.** 2 milyarın üstündeki görülmemiş tek model Phi-4-mini'dir; ikinci kilidin gruplarının çoğu ondandır ve 16 bitte koştu. 16 bitin öngörüyü bozmadığı üç küçük hücrede ve Phi-4-mini'nin kendi iki hücresinde gösterildi (bölüm 7g). Büyüklük, aile ve yönerge ayarı bu veriyle ayrılamaz.
- **"İlgisiz kural" benim etiketim.** Aynı tür olmayan her kuralı "ilgisiz" saydım (ünlü uyumu ↔ sayı uyumu ↔ cinsiyet uyumu); İspanyolca cinsiyet ile İngilizce sayı uyumu arasında iki çok dilli ailede belirgin geçici etki görüldü (bölüm 5).
- **Pay ölçüsü dozdan bağımsız değil** (bölüm 1); modeller arası karşılaştırma aynı durakta yapılmalı.

## 11. Yeniden üretmek için

Hepsi birden, doğru sırayla (hücre özetleri → bütünlük → kilitli sınama → çapraz denetim (öngörüler, hatalar ve yolun durakları; yanlış oranında ve J kaybında) → tarif karşılaştırmaları (duraklar, öngörüler, etiket uyumu) → onarım → dört göz klasörü ve onun çapraz denetimi → görseller → özet sayfası):

```bash
.venv/bin/python analysis/k7_ozet.py yenile results/dev --gorsel
```

Temiz kopya sınaması (27 Aralık 2026): projeyi boş bir klasöre kurdum; o günkü 364 test orada geçti ve yukarıdaki komut, asıl klasördekinden farklı hiçbir dosya üretmedi. Yani bu nottaki ve özet sayfasındaki her tablo ve görsel, ham kayıtlardan ve koddan aynen yeniden üretiliyor (aynı bilgisayarda, aynı kitaplık sürümleriyle; başka bir bilgisayarda denemedim).

Tek tek (kilitli sınamanın kilit kilit dökümü, bütünlük denetiminin yazdığı kaydı okur; o yüzden önce bütünlük; bu komut sürüm geçmişi ister, geçmiş yoksa saklanan kayıt kullanılır):

```bash
.venv/bin/python analysis/doz.py results/dev/k7_dose_full
```

```bash
.venv/bin/python analysis/kilit_denetim.py results/dev/k7_dose_full results/dev/k7_dose_locked 8da1ba1 dd010dc
```

```bash
.venv/bin/python analysis/doz.py kilitli results/dev/k7_dose_full results/dev/k7_dose_locked
```

```bash
.venv/bin/python analysis/capraz_denetim.py kilitli results/dev/k7_dose_full results/dev/k7_dose_locked
```

```bash
.venv/bin/python analysis/doz.py karsilastir results/dev/k7_dose_full results/dev/k7_dose_unprotected
```

```bash
.venv/bin/python analysis/doz.py onarim results/dev/k7_dose_repair results/dev/k7_dose_full
```

```bash
.venv/bin/python analysis/k7_ozet.py results/dev
```

```bash
.venv/bin/python analysis/fig_doz.py results/dev/k7_dose_full
```

Tek bir hücrenin raporu: `.venv/bin/python tools/denetim.py rapor results/dev/k7_dose_full/mGPT_tr_harmony_ters.json` (çıktı `raporlar/` altında; kullanım `docs/10_tool.md`).
