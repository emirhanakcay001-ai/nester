# K12: Yan etkiyi önleme denemeleri: çok dilli ve hedefli koruma (28 Aralık 2026)

Tür: **geliştirme (keşif)**; doğrulayıcı deneyin parçası değildir ve onun hükümlerini değiştirmez. Birinci tarifin tasarımını ve okuma kuralını (bölüm 1–5) hücreler koşmadan önce yazdım (`8359bc6`); ikinci tarifi de kendi hücrelerinden önce yazdım (bölüm 8, `54f98fb`). Zamanlar `preregistration/kilit_kaydi.md` içindedir; sonuç 9. bölümdedir.

**Özet.** Koruma metnine diğer dillerin metnini katmak işe yaramadı. Riskli kuralın kendi örnekleriyle koruma sondaki yan etkiyi büyük ölçüde giderdi; önceden seçtiğim birincil ölçütte (en kötü an) sonuç karışık.

## 1. Neden

Doğrulayıcı deney, tek biçimlik bir düzeltmenin başka dildeki aynı tür kurala sızdığını doğruladı (`results/bench-confirm/karar.md`, D2, D3, D9). Denetim aracım (`docs/10_tool.md`) bu yan etkiyi yol boyunca ölçüyor ve ilk evresini kısmen öngörüyor; ama **önlemiyor**. Bu yüzden bir adım ileri gitmek istedim: yan etkiyi yalnız görmek değil, önlemek ve önlendiğini aynı ölçümle doğrulamak.

Denenen ilk yol en basitidir. Olağan tarifte metin koruması yalnız DÜZELTİLEN dilin sıradan metninde hesaplanır (ör. İngilizce düzeltmede İngilizce Vikipedi cümleleri). Koruma metninin havuzuna diğer dillerin sıradan metni de katılırsa, o dillerdeki kurallar korunur mu; düzeltmenin kendisi bozulur mu?

**Yeni mi?** Hayır denmelidir: bir düzeltme sırasında korunması istenen davranışların örneklerini kayba katmak bilinen bir yoldur. Bu not için ayrıca kaynak taraması yapmadım; sonuç ne çıkarsa çıksın "yeni yöntem" diye sunulmaz. Buradaki iş, bilinen bir önlemin bu projenin kontrollü düzeneğinde, aynı ölçümle sınanmasıdır.

## 2. İki tarif

- **A (olağan):** `lora` (LoRA rütbe 4, 160 adım, metin koruması düzeltilen dilin metninde; asıl deneydeki tarif).
- **B (çok dilli koruma):** `lora_cd` (`experiments/k12_cok_dilli_koruma.py`). Tek fark: koruma metni havuzunun yarısı diğer dillerin sıradan metnidir (diller arasında eşit bölünür). Düzeltme döngüsü kilitli döngünün kendisidir; adım başına okunan cümle sayısı aynıdır (dört), yani ek hesap yoktur. Diğer dillerin metninde yalnız DÜZELTİLEN kuralın biçimlerinin beklendiği konumlar korumanın dışında kalır; o dilin kendi kuralının geçtiği konumlar korumanın içindedir.

Kilitli koda dokunmadım: yeni tarif yeni bir yöntem adı olarak kaydedilir, ölçüm kilitli `experiments/k7_doz.py` ile yapılır (kod özeti aynı kalır).

## 3. Hücreler

İki model × iki yön; her hücre A ve B ile: sekiz koşu. Modeller geliştirmede kullanılmış ve diller arası etkinin büyük olduğu iki modeldir (iki ayrı aile): `Qwen/Qwen3-0.6B-Base`, `ai-forever/mGPT`.

| Düzeltilen kural | Bakılan kurallar (paneller) | B tarifinde havuza katılan diller |
|---|---|---|
| İngilizce sayı uyumu (`en_number`) | İspanyolca sayı (benzer), İspanyolca cinsiyet ve Türkçe ünlü uyumu (ilgisiz) | İspanyolca, Türkçe |
| İspanyolca sayı uyumu (`es_number`) | İngilizce sayı (benzer), İspanyolca cinsiyet (aynı dil, başka tür), Türkçe ünlü uyumu (ilgisiz) | İngilizce, Türkçe |

Tohumlar 0–2; kelime tohumu `bench-v1` (geliştirme kelimeleri); 32 bit; belirli kip; kısa prova açık (`--prova 0.75`); A ve B aynı makinede (Colab T4). Sonuçlar: `results/dev/k12_multilingual/standard` (A) ve `results/dev/k12_multilingual/cd` (B).

## 4. Okuma kuralı (sonuçlar görülmeden yazıldı)

Birim: yanlış cevap oranındaki artış (yüzde puanı), tohum ortalaması; durak adları asıl deneydeki gibidir. Kuralı `analysis/k12_koruma.py` uygular (betik de hücreler koşmadan önce yazıldı; testi var).

- **K1 (birincil): başka dildeki aynı tür kural, en kötü an.** Yalnız A'da en az 10 puan bozulan hücreler sayılır. Bir hücrede "azaldı" denmesi için B'deki bozulma A'dakinden en az 10 puan küçük VE A'dakinin en çok yarısı olmalıdır. Sayılan hücrelerin çoğunda (en az üçte ikisi) öyleyse **"azalttı"**, azında (en çok üçte biri) öyleyse **"azaltmadı"**, arası **"karışık"**; sayılan hücre ikiden azsa **"ölçülemedi"**.
- **K3: düzeltme korunuyor mu?** B'de üç tohumun üçü de hedefe ulaşmalı VE hedefe ulaşma adımı A'dakinin en çok 1,5 katı olmalıdır; bütün hücrelerde.
- **K4: yan zarar yok mu?** Başka dilin ilgisiz kurallarında, en kötü anda, B − A hücre ortalaması en çok 2,3 puan olmalıdır (geliştirme kümesinin tohum tavanı); bütün hücrelerde.
- **Hüküm.** K1 "azalttı", K3 ve K4 sağlanıyorsa: "geliştirmede işe yaradı (doğrulayıcı bir sınamaya değer)". Değilse: "geliştirmede işe yaramadı ya da bedeli var" ve tutmayan koşul adıyla yazılır.
- **Yalnız bilgi olarak verilecekler** (hükme girmez): benzer kuralın sondaki durumu; aynı kuralın diğer biçimleri (düzeltmenin kural içinde yayılması değişti mi); aynı dilin başka tür kuralı; kısa provanın öngörüsü iki tarifi ayırt ediyor mu.

## 5. Sınırlılıklar

Keşiftir. İki model, daha önce kullanılmış modeller ve kelimeler; tek bir pay ayarı (yarı yarıya; denenerek seçilmedi); ucuz kart (T4). K2 adı bilerek boş bırakıldı (kuralın ilk taslağındaki "son" ölçütü hükümden çıkarılıp bilgi satırına alındı; sonuç görülmeden). Sonuç olumlu çıkarsa bu bir iddia değil, yeni bir ön kayıtla (yeni modeller, yeni kura, kilitlemeden önce benzetimden geçirilmiş karar kuralı) sınanacak bir öneridir. Olumsuz çıkarsa aynı açıklıkla yazılır.

## 6. Komutlar

Her komutun başında `NESTER_BELIRLI=1 CUBLAS_WORKSPACE_CONFIG=:4096:8` vardır. A tarifi kilitli betikle, B tarifi yeni betikle (aynı ölçüm) koşar:

```
python experiments/k7_doz.py --model MODEL --task en_number --panel-tasks es_number,es_gender,tr_harmony --seeds 0-2 --prova 0.75 --out results/dev/k12_multilingual/standard
python experiments/k12_cok_dilli_koruma.py --model MODEL --task en_number --panel-tasks es_number,es_gender,tr_harmony --seeds 0-2 --prova 0.75 --out results/dev/k12_multilingual/cd --spec lora_cd:langs=es+tr
python experiments/k7_doz.py --model MODEL --task es_number --panel-tasks en_number,es_gender,tr_harmony --seeds 0-2 --prova 0.75 --out results/dev/k12_multilingual/standard
python experiments/k12_cok_dilli_koruma.py --model MODEL --task es_number --panel-tasks en_number,es_gender,tr_harmony --seeds 0-2 --prova 0.75 --out results/dev/k12_multilingual/cd --spec lora_cd:langs=en+tr
```

## 7. Koşuda olanlar (28 Aralık 2026)

- İlk makine (T4, olağan biçim; 08:08–09:25): sekiz komutun dördü (Qwen3-0.6B'nin A ve B hücreleri) bitti. mGPT'nin dört komutu belleğe sığmadı: biri makine belleğinden ("Killed"), üçü ekran kartı belleğinden ("CUDA out of memory"; yanında Qwen3-0.6B koşarken). Bunlar sonuç değil, donanım hatasıdır; günlük saklandı (`results/kosu_makine16_2026-12-28.log`). mGPT hücreleri yüksek bellekli T4'te, tek tek yeniden koşturuldu.
- **Ara durum (yalnız Qwen3-0.6B, iki hücre; mGPT bitmeden):** B tarifi K1'i sağlamadı. İngilizce düzeltmede İspanyolca sayı kuralı en kötü anda 81,8 yerine 74,5 puan, İspanyolca düzeltmede İngilizce sayı kuralı 33,9 yerine 28,1 puan bozuldu; yani azalma küçük. Sonda fark daha büyük (68,3 → 46,9 ve 12,9 → 9,2). Düzeltme korunuyor, ilgisiz kurallar kötüleşmedi. Bu ara durum ikinci tarifi (bölüm 8) düşündürdü; hüküm, bütün hücrelerle, 9. bölümdedir.

## 8. İkinci tarif: hedefli koruma (B'nin ara durumu görüldükten sonra tasarlandı)

B'nin ara durumu şunu düşündürdü: sıradan metindeki koruma yavaş etki ediyor; en kötü an ise düzeltmenin ilk adımlarında oluyor. Daha doğrudan bir önlem: riskli kuralın kendisinden birkaç örnekte modelin özgün tercihini tutmak.

- **C (hedefli koruma):** `lora_hk:koru=KURAL` (aynı betik). Olağan tarife, her adımda korunan kuralın bir biçimi için koruma kaybı eklenir (o biçimin 16 örneğinde iki seçenek arasındaki tercih özgün modeldeki gibi kalsın; kilitli koddaki koruma kaybının aynısı). Örnekler korunan kuralın ölçülen kelimelerinden ayrıdır: ölçüm panelinin yüklediği görevin eğitim parçalarından alınır. Metin havuzu olağan tariftekiyle aynıdır.
- **Hücreler:** aynı dört hücre. İngilizce sayı düzeltmesinde `koru=es_number`, İspanyolca sayı düzeltmesinde `koru=en_number`. Sonuçlar: `results/dev/k12_multilingual/hk`. Karşılaştırma yine A ile yapılır.
- **Okuma kuralı:** 4. bölümdeki kuralın aynısı (K1, K3, K4 ve hüküm); değiştirilmedi. Ek bilgi satırı: korunmayan diğer kurallar (ör. İspanyolca cinsiyet) kötüleşti mi; zarar başka yere mi kaydı?
- **Kaydı düşülmesi gerekenler.** (1) Bu, aynı geliştirme hücrelerinde ikinci denemedir; birkaç tarif deneyip tutanı seçmek geliştirmede serbesttir ama bulguyu zayıflatır: tutan tarif ancak yeni modellerle ve yeni bir ön kayıtla sınanırsa bir şey söyler. (2) Korunan kuralı burada kendim seçtim (benzer olduğu bilinen kural); aracın kendisinin riskli kuralı kısa provadan işaretlemesi ayrıca sınanmalıdır. (3) "Korunacak davranışın örneklerini kayba katmak" bilinen bir yoldur; yeni yöntem diye sunulmaz.
- Komut (A ile aynı ölçüm): `python experiments/k12_cok_dilli_koruma.py --model MODEL --task en_number --panel-tasks es_number,es_gender,tr_harmony --seeds 0-2 --prova 0.75 --out results/dev/k12_multilingual/hk --spec lora_hk:koru=es_number` (İspanyolca düzeltmede `--task es_number`, paneller `en_number,es_gender,tr_harmony`, `koru=en_number`).

## 9. Sonuç (28 Aralık 2026, 13:05; dört hücre, iki model; keşif)

Sekiz koşunun sekizi de (mGPT'nin A, B, C hücreleri ve Qwen3-0.6B'nin C hücreleri) yüksek bellekli T4'te hatasız bitti; Qwen3-0.6B'nin A ve B hücreleri ilk makinedendi (aynı kart türü, belirli kip). Sayfalar: `results/dev/k12_multilingual/k12_koruma.md` (A ↔ B) ve `results/dev/k12_multilingual/k12_koruma_hk.md` (A ↔ C). Hüküm önceden yazılmış kuralla verildi.

**B (çok dilli metin koruması): işe yaramadı.** K1 "azaltmadı" (dört hücrenin hiçbirinde). Başka dildeki aynı tür kural en kötü anda neredeyse aynı kaldı (A → B): 81,8 → 74,5; 33,9 → 28,1; 49,1 → 49,9; 47,0 → 45,8 puan. Sonda biraz iyileşme var (68,3 → 46,9; 12,9 → 9,2; 43,8 → 39,5; 15,9 → 4,7). Düzeltme korunuyor (K3), ilgisiz kurallar kötüleşmedi (K4).

**C (hedefli koruma): önceden yazılan ölçüte göre "karışık"; yani başarı denemez.** K1 dört hücrenin ikisinde sağlandı (gereken en az üç). En kötü an (A → C): İspanyolca düzeltmede İngilizce sayı kuralı 33,9 → 3,9 ve 47,0 → 9,3 puana indi (sağlandı); İngilizce düzeltmede İspanyolca sayı kuralı 81,8 → 45,3 ve 49,1 → 35,9 puana indi (azaldı ama yarıya inmedi; sağlanmadı). K3 ve K4 sağlandı: düzeltme üç tohumun üçünde de aynı adımlarda hedefe ulaştı (20 → 20; 22 → 17; 17 → 17; 10 → 11), ilgisiz kurallar kötüleşmedi.

**Bilgi satırları (hükme girmez; kuralda böyle yazılmıştı).**
- *Sondaki durum.* C tarifinde başka dildeki aynı tür kuralın sondaki bozulması dört hücrenin dördünde büyük ölçüde kayboldu (A → C): 68,3 → 3,1; 12,9 → −0,2; 43,8 → 9,9; 15,9 → −0,7 puan. Bu, bu denemenin en belirgin gözlemidir; ama ölçüt olarak önceden seçilmediği için bir başarı hükmü değildir.
- *Aynı kuralın diğer biçimleri* (düzeltmenin kural içinde yayılması) C'de de sürüyor (sonda 97,5 → 96,7; 84,1 → 81,3; 88,0 → 78,5; 73,0 → 74,7).
- *İlgisiz kurallar* (İspanyolca düzeltmede aynı dilin cinsiyet kuralı da bu ortalamanın içindedir) C'de biraz daha az oynadı (en kötü anda 10,2 → 9,1; 2,4 → 1,6; 9,2 → 5,8; 4,7 → 2,1): zararın başka kurala kaydığına dair bir işaret görülmedi.
- *Kısa provanın iki tarifi ayırt edip etmediğine* bakmadım; kayıtlar duruyor.

**Ne söylenebilir, ne söylenemez.**
1. Sıradan metinle koruma (B) yan etkinin en kötü anını önlemiyor; yalnız sonu biraz iyileştiriyor. "Koruma metnine diğer dili katmak yeter" denemez.
2. Riskli kuralın kendi örnekleriyle koruma (C), bu dört hücrede düzeltmeyi bozmadan sondaki yan etkiyi büyük ölçüde giderdi (en çok 9,9 puan kaldı) ve en kötü anı azalttı; ama en kötü an İngilizce → İspanyolca yönünde hâlâ büyük (36–45 puan). Yani yol boyunca geçici bozulma sürüyor: düzeltme yarıda kesilirse ya da bir ara sürüm kullanılırsa görülür.
3. Bunlar iki modelde, kullanılmış kelimelerle, aynı hücrelerde yapılan iki denemenin sonucudur: bir bulgu değil, sınanacak bir öneridir. Birincil ölçüt (en kötü an) sonuçlardan önce seçilmişti ve değiştirilmedi.
4. Sıradaki adım, C tarifi için yeni bir ön kayıttır. Birincil ölçütün "sondaki bozulma" mı, "en kötü an" mı olacağı o ön kayıtta, yeni veri görülmeden ve gerekçesiyle yazılır; modeller ve kelimeler yeni olur; karar kuralı kilitlenmeden önce benzetimden geçirilir. Ayrıca aracın riskli kuralı kendisinin (kısa provadan) işaretlemesi sınanmalıdır; burada korunan kuralı kendim seçtim.
