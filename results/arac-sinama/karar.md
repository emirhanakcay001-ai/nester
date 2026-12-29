# Araç sınaması: hükümler

Betik: `analysis/arac_karar.py`; kurallar `resmi/arac/on_kayit.md`. Aralıklar yüzde 95, birim model ailesi.

| | Hipotez | Hüküm | Sayılar |
|---|---|---|---|
| A1 (birincil) | Prova öngörüsü, modele bakmayan ortalamadan isabetli | **doğrulandı** | hata 6,2 puan; öncelik 11,5; "hiç değişmez" 22,1; fark +5,3 [+3,8; +6,9]; Holm düzeltmeli p < 0,001 |
| A2 | Sıfır adım öngörüsü, modele bakmayan ortalamadan isabetli | **doğrulandı** | hata 8,4 puan; öncelik 11,5; "hiç değişmez" 22,1; fark +3,1 [+1,0; +5,2] |
| A3 | Öngörünün aralıkları dürüst | **doğrulanmadı** | yüzde 80'lik aralık %78, yüzde 95'lik %87 tuttu |
| A4 (birincil) | Araç gerçek hatayı giderir; düzeltme gösterilmeyen biçimlere yayılır | **doğrulandı** | düzeltilen biçimde yanlış %32 → %0; onarılan hücre payı %100; öteki biçimlerde azalma +14,5 [+11,6; +17,4] puan; Holm düzeltmeli p < 0,001 |
| A5 (birincil) | Öngörünün seçtiği koruma yan zararı azaltır, düzeltme yine yapılır | **doğrulandı** | korunan kurallarda zarar: yalın +16,2, araç −7,8 puan; azalma +24,1 [+17,7; +30,4]; düzeltme yapılan pay %100; Holm düzeltmeli p < 0,001 |
| A6 | Onarımda başka kurallar zarar görmez | **doğrulandı** | 5 puan ve üstü bozulan grup payı %0,8; ortalama değişim −2,5 [−4,7; −0,3] puan |
| A7 | Öngörü, deneyip ölçmekten çok daha az enerji ister | **doğrulandı** | sıfır adım %2,5 [2,2; 2,7]; prova %25,1 [21,2; 28,9] (yalın düzeltme ve sınamanın enerjisine oranla) |
| A8 | İstenirse yalnız tek biçim değişir, kural yerinde kalır | **doğrulandı** | kuralın öteki biçimlerinde bozulma: yalın +73,7, araç −0,4 puan; azalma +74,1 [+62,2; +86,0]; düzeltme yapılan pay %100 |

Kayıt: 89; giriş koşulunu geçen: 86; aile: 18 (AMD-OLMo, Apertus, Falcon3, Ministral-3, Nanbeige4, Pleias, Qwen3.5, SmolLM3, TinyLlama, gemma-4, gpt-2-spanish, gpt2-spanish-medium, granite, hplt2c_fin_checkpoints, hplt2c_hun_checkpoints, hplt2c_spa_checkpoints, hplt2c_tur_checkpoints, stablelm-2).
Giriş koşulunu geçemeyen hücreler: TinyLlama_v1.1 · es_gender[new] ters; TinyLlama_v1.1 · es_number[go] onar; hplt2c_spa_checkpoints · hu_harmony[inessive] ters.
Kart: Tesla T4. 16 bitten başka duyarlıkta koşanlar: Qwen3.5-2B-Base: b16; TinyLlama_v1.1: b16.
Kurulamayan ya da biten kaydı olmayan hücreler: yok.
Betimleyici, A1-onarım: hata 2,5; öncelik 2,8; fark +0,3 [−0,1; +0,7] puan.
Betimleyici, A2-onarım: hata 2,9; öncelik 2,8; fark −0,0 [−0,8; +0,7] puan.

Hükme girmeyen ölçüler:

- Ters yönde başka kuralların hepsi (korunan ve korunmayan): yalın düzeltmede +6,7 [+4,2; +9,2], araçta −3,4 [−6,4; −0,4] puan.
- Aracın korumaya gerek görmediği 228 başka kural grubundan 7 tanesi yalın düzeltmede en az 10 puan bozuldu; araçta 3.
- Onarımda istisna kelimeler (15 koşu): yalın +4,7 [−2,0; +11,4], araç +3,4 [−2,1; +8,9] puan.
- Aracın ortalama durma adımı: tersini öğretme 115; onarım 98 (en çok 160).
- Sıradan metinde özgün modele uzaklık (KL, nat): araç 0,0240, yalın 0,0309.

Duyarlılık: HPLT modelleri tek aile sayılırsa (15 aile) hiçbir hüküm değişmez. Farklar: A1 +5,4 [+3,7; +7,1]; A2 +3,4 [+1,1; +5,7]; A4 +13,9 [+10,7; +17,1]; A5 +26,6 [+19,8; +33,4]; A8 +76,2 [+62,2; +90,2].

Duyarlılık: geliştirme tablosunda aynı soydan modeli bulunan aileler (SmolLM3, Qwen3.5, AMD-OLMo) çıkarılırsa (15 aile) hiçbir hüküm değişmez. Farklar: A1 +5,6 [+3,7; +7,4]; A2 +2,7 [+0,2; +5,2]; A4 +14,8 [+11,3; +18,3]; A5 +21,2 [+14,8; +27,7]; A8 +71,3 [+57,2; +85,3].
