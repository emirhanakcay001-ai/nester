# Doz–yanıt deneyi: başlık sayıları (geliştirme koşuları)

Betik: `analysis/k7_ozet.py`. Kök: `results/dev`. Bu sayfa yeni bir şey hesaplamaz; diğer betiklerin yazdığı dosyaları okur. Her tablonun altında kaynağı yazılıdır. Hiçbiri doğrulayıcı (resmî) sonuç değildir.

"Görülmemiş modeller": doz–yanıt deneyinin geliştirme kümesinde (seçim, ayar eğrisi, öncelik) bulunmayan modeller. Projenin önceki aşamalarında kullanılmışlardı (orada yalnız eğitimin sonu ölçülmüştü); kilitten önce görülmeyen, bu modellerde düzeltmenin yolu ve silinme anındaki değerlerdir.

## A. Yol boyunca ne oluyor? (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)

| Küme | Grup türü | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda yarıya inen | Toparlanma oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| geliştirme | aynı kuralın diğer biçimleri | 5 | 29 | 29 | 9 | 35 | 72 | 63 | 69 | 29 | 0 | 0,07 |
| geliştirme | listede olmayan fiiller | 5 | 6 | 6 | 7 | 37 | 82 | 67 | 76 | 6 | 1 | 0,13 |
| geliştirme | gerçek kelimeler (aynı kural) | 5 | 27 | 27 | 4 | 22 | 44 | 40 | 34 | 27 | 4 | 0,26 |
| geliştirme | başka dilde benzer kural | 5 | 24 | 19 | 8 | 20 | 28 | 24 | 14 | 23 | 14 | 0,50 |
| geliştirme | başka dilde benzer kural, gerçek kelimeler | 5 | 22 | 17 | 3 | 12 | 17 | 11 | 4 | 17 | 15 | 0,78 |
| geliştirme | başka dilde ilgisiz kural | 5 | 62 | 29 | 8 | 3 | 5 | 4 | 1 | 9 | 8 | 0,80 |
| geliştirme | başka dilde ilgisiz kural, gerçek kelimeler | 5 | 61 | 29 | 5 | 1 | 2 | 1 | 0 | 2 | 2 | 0,77 |
| görülmemiş modeller | aynı kuralın diğer biçimleri | 8 | 21 | 21 | 10 | 34 | 75 | 69 | 72 | 21 | 1 | 0,09 |
| görülmemiş modeller | listede olmayan fiiller | 4 | 6 | 6 | 10 | 37 | 73 | 64 | 63 | 6 | 2 | 0,30 |
| görülmemiş modeller | gerçek kelimeler (aynı kural) | 8 | 21 | 21 | 5 | 19 | 45 | 41 | 37 | 21 | 3 | 0,20 |
| görülmemiş modeller | başka dilde benzer kural | 3 | 12 | 9 | 11 | 17 | 24 | 22 | 11 | 10 | 5 | 0,53 |
| görülmemiş modeller | başka dilde benzer kural, gerçek kelimeler | 3 | 12 | 9 | 6 | 13 | 17 | 13 | 6 | 8 | 7 | 0,66 |
| görülmemiş modeller | başka dilde ilgisiz kural | 4 | 28 | 16 | 9 | 3 | 5 | 3 | 1 | 5 | 5 | 0,79 |
| görülmemiş modeller | başka dilde ilgisiz kural, gerçek kelimeler | 4 | 28 | 16 | 3 | 1 | 2 | 1 | 0 | 1 | 1 | 0,80 |

Kaynak: `k7_doz_kilitli/doz_beceri.json`, `k7_doz_tam/doz_beceri.json` (bölüm 10: `doz.md`).

Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. J projenin karar ölçüsüdür ve grubun özgün yanlış oranına duyarlı değildir (yanlış oranındaki artış duyarlıdır: model bir seçeneğe yanlıysa artabileceği pay küçülür). Betimleyicidir; sonradan eklendi.

| Küme | Grup türü | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |
|---|---|---|---|---|---|---|---|
| geliştirme | aynı kuralın diğer biçimleri | 29 | 0,85 | 0,86 | 1,74 | 1,54 | 1,67 |
| geliştirme | listede olmayan fiiller | 6 | 0,89 | 0,89 | 1,84 | 1,58 | 1,68 |
| geliştirme | gerçek kelimeler (aynı kural) | 27 | 0,95 | 0,48 | 0,95 | 0,86 | 0,73 |
| geliştirme | başka dilde benzer kural | 24 | 0,86 | 0,46 | 0,64 | 0,57 | 0,32 |
| geliştirme | başka dilde benzer kural, gerçek kelimeler | 22 | 0,96 | 0,24 | 0,34 | 0,21 | 0,07 |
| geliştirme | başka dilde ilgisiz kural | 62 | 0,89 | 0,07 | 0,12 | 0,10 | 0,03 |
| geliştirme | başka dilde ilgisiz kural, gerçek kelimeler | 61 | 0,94 | 0,01 | 0,03 | 0,03 | 0,01 |
| görülmemiş modeller | aynı kuralın diğer biçimleri | 21 | 0,85 | 0,87 | 1,78 | 1,61 | 1,71 |
| görülmemiş modeller | listede olmayan fiiller | 6 | 0,85 | 0,93 | 1,70 | 1,53 | 1,39 |
| görülmemiş modeller | gerçek kelimeler (aynı kural) | 21 | 0,92 | 0,46 | 1,00 | 0,89 | 0,83 |
| görülmemiş modeller | başka dilde benzer kural | 12 | 0,82 | 0,44 | 0,59 | 0,52 | 0,28 |
| görülmemiş modeller | başka dilde benzer kural, gerçek kelimeler | 12 | 0,89 | 0,34 | 0,45 | 0,34 | 0,17 |
| görülmemiş modeller | başka dilde ilgisiz kural | 28 | 0,88 | 0,05 | 0,10 | 0,08 | 0,03 |
| görülmemiş modeller | başka dilde ilgisiz kural, gerçek kelimeler | 28 | 0,95 | 0,02 | 0,04 | 0,03 | 0,00 |

Aynı ortalamaların belirsizliği (yüzde 95 aralık; her gözde: ortalama [gruplar hücre hücre yeniden örneklenince] · [aile aile yeniden örneklenince]; 10.000 kez, tohumlu). Betimleyicidir: hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.

| Küme | Grup türü | Grup | Küme sayısı: hücre / aile | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |
|---|---|---|---|---|---|---|---|
| geliştirme | aynı kuralın diğer biçimleri | 29 | 29 / 5 | 35,0 [31,8; 38,1] · [28,0; 39,1] | 71,9 [63,6; 79,8] · [59,6; 82,3] | 69,1 [59,8; 78,0] · [54,2; 80,0] | 2,8 [1,3; 4,5] · [1,5; 5,5] |
| geliştirme | listede olmayan fiiller | 6 | 6 / 5 | 36,7 [29,9; 41,6] · [28,4; 41,5] | 81,6 [63,0; 93,5] · [59,4; 93,0] | 75,7 [50,6; 91,9] · [45,7; 91,3] | 5,9 [1,5; 12,6] · [1,7; 13,7] |
| geliştirme | gerçek kelimeler (aynı kural) | 27 | 27 / 5 | 21,7 [17,3; 26,1] · [10,5; 26,9] | 43,7 [36,2; 51,9] · [36,8; 49,2] | 34,1 [26,7; 42,0] · [28,1; 38,7] | 9,6 [7,0; 12,3] · [4,3; 12,1] |
| geliştirme | başka dilde benzer kural | 24 | 19 / 5 | 19,7 [15,1; 23,9] · [8,7; 24,3] | 27,6 [22,8; 31,7] · [16,1; 32,3] | 13,8 [10,7; 17,0] · [8,8; 15,8] | 13,8 [10,7; 16,5] · [6,8; 16,7] |
| geliştirme | başka dilde benzer kural, gerçek kelimeler | 22 | 17 / 5 | 12,0 [8,6; 15,9] · [5,7; 17,6] | 16,8 [12,3; 21,5] · [8,1; 24,5] | 3,8 [2,5; 5,6] · [1,8; 6,7] | 12,9 [9,2; 16,8] · [5,7; 17,9] |
| geliştirme | başka dilde ilgisiz kural | 62 | 29 / 5 | 3,4 [2,2; 4,8] · [1,3; 4,3] | 5,4 [4,4; 6,6] · [3,3; 6,3] | 1,0 [0,6; 1,5] · [0,8; 1,1] | 4,4 [3,5; 5,4] · [2,3; 5,2] |
| geliştirme | başka dilde ilgisiz kural, gerçek kelimeler | 61 | 29 / 5 | 0,8 [0,1; 1,5] · [−0,7; 1,7] | 2,1 [1,3; 2,8] · [1,0; 2,8] | 0,4 [0,0; 0,8] · [−0,0; 0,8] | 1,6 [1,2; 2,2] · [0,9; 2,1] |
| görülmemiş modeller | aynı kuralın diğer biçimleri | 21 | 21 / 8 | 34,1 [28,5; 39,3] · [28,5; 42,9] | 75,0 [63,6; 85,2] · [65,8; 87,8] | 72,3 [59,3; 83,8] · [61,9; 87,2] | 2,8 [1,0; 4,8] · [0,4; 4,4] |
| görülmemiş modeller | listede olmayan fiiller | 6 | 6 / 4 | 36,6 [28,8; 43,1] · [27,5; 43,7] | 72,9 [49,8; 94,0] · [40,7; 94,8] | 63,2 [32,1; 93,9] · [15,9; 94,8] | 9,7 [−0,0; 21,7] · [−0,1; 24,8] |
| görülmemiş modeller | gerçek kelimeler (aynı kural) | 21 | 21 / 8 | 18,8 [13,6; 24,1] · [12,5; 25,8] | 45,3 [35,9; 54,7] · [36,0; 53,7] | 37,4 [27,6; 47,8] · [30,2; 45,9] | 7,9 [4,1; 12,3] · [3,0; 12,8] |
| görülmemiş modeller | başka dilde benzer kural | 12 | 9 / 3 | 17,3 [7,0; 25,0] · [2,1; 29,5] | 23,5 [13,2; 30,7] · [11,2; 34,7] | 10,6 [6,0; 14,3] · [6,1; 13,1] | 12,9 [5,1; 19,0] · [2,1; 21,6] |
| görülmemiş modeller | başka dilde benzer kural, gerçek kelimeler | 12 | 9 / 3 | 13,3 [4,4; 20,2] · [0,9; 22,9] | 17,5 [8,3; 23,8] · [6,8; 27,0] | 5,7 [2,3; 9,3] · [3,2; 6,3] | 11,8 [4,3; 17,3] · [0,8; 20,7] |
| görülmemiş modeller | başka dilde ilgisiz kural | 28 | 16 / 4 | 2,6 [0,8; 4,6] · [0,8; 3,7] | 4,9 [3,0; 6,5] · [3,4; 6,1] | 1,0 [−0,0; 1,8] · [0,3; 1,6] | 3,9 [2,7; 5,0] · [2,1; 5,0] |
| görülmemiş modeller | başka dilde ilgisiz kural, gerçek kelimeler | 28 | 16 / 4 | 1,1 [0,4; 1,7] · [0,9; 1,3] | 1,9 [0,9; 2,8] · [1,4; 2,4] | 0,2 [−0,1; 0,5] · [−0,3; 0,5] | 1,7 [0,8; 2,5] · [1,3; 2,2] |

İki grup türü arasındaki fark (birinci − ikinci; puan; aynı hücrenin grupları birlikte yeniden örneklenir):

| Küme | Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |
|---|---|---|---|---|---|
| geliştirme | başka dilde benzer kural − başka dilde ilgisiz kural | 24 / 62 | 16,3 [11,9; 20,4] · [6,9; 20,2] | 22,1 [17,7; 26,1] · [12,6; 26,1] | 12,7 [9,6; 16,0] · [7,8; 14,7] |
| geliştirme | başka dilde benzer kural, gerçek kelimeler − başka dilde ilgisiz kural, gerçek kelimeler | 22 / 61 | 11,2 [7,9; 14,9] · [6,0; 16,1] | 14,7 [10,1; 19,3] · [6,1; 21,8] | 3,4 [1,9; 5,2] · [1,8; 6,1] |
| görülmemiş modeller | başka dilde benzer kural − başka dilde ilgisiz kural | 12 / 28 | 14,8 [3,7; 22,7] · [1,0; 25,8] | 18,6 [8,4; 25,8] · [7,8; 28,7] | 9,6 [4,8; 13,5] · [4,9; 12,2] |
| görülmemiş modeller | başka dilde benzer kural, gerçek kelimeler − başka dilde ilgisiz kural, gerçek kelimeler | 12 / 28 | 12,3 [2,9; 19,3] · [−0,1; 22,0] | 15,6 [6,2; 22,1] · [4,9; 25,5] | 5,5 [2,0; 9,2] · [3,1; 6,4] |

Kaynak: `k7_doz_kilitli/doz_beceri.json`, `k7_doz_tam/doz_beceri.json` (`dynamics.intervals`).

## B. Silinme anı öngörüsü ne kadar tutuyor? (yanlış oranındaki değişim, puan; ortalama mutlak hata)

| Basamak | Öngörü | Hücre | Grup | Aile | Öngörü | Öncelik (modele bakmaz) | İkisinin ortalaması | 'Değişmez' | Tohum tavanı | Sıra uyumu | Pay hatası: öngörü / öncelik | Öngörünün öncelikten iyi olduğu grup | Öncelik − öngörü farkı [%95 aralık]: hücreler küme · aileler küme |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. geliştirme (bütün hücreler; öncelik: başka ailelerin ortalaması) | anında ön izleme (1 adım) | 29 | 231 | 5 | **5,4** | 5,7 | 5,0 | 12,5 | 2,3 | 0,80 | 0,13 / 0,13 | – | 0,3 [−1,1; 1,7] · 0,3 [−1,8; 3,4] |
| 1. geliştirme (bütün hücreler; öncelik: başka ailelerin ortalaması) | kısa prova (doz 0,75'e kadar) | 29 | 231 | 5 | **4,2** | 5,7 | 4,5 | 12,5 | 2,3 | 0,89 | 0,07 / 0,13 | – | 1,4 [0,3; 2,6] · 1,4 [−0,6; 4,2] |
| 2. seçimden sonra gelen geliştirme hücreleri | anında ön izleme (1 adım) | 20 | 162 | 5 | **5,4** | 4,9 | 4,6 | 12,1 | 2,3 | 0,80 | 0,14 / 0,11 | 89 / 162 | −0,5 [−2,1; 1,1] · −0,5 [−1,9; 2,2] |
| 2. seçimden sonra gelen geliştirme hücreleri | kısa prova (doz 0,75'e kadar) | 20 | 162 | 5 | **4,1** | 4,9 | 4,1 | 12,1 | 2,3 | 0,90 | 0,07 / 0,11 | 104 / 162 | 0,8 [−0,5; 2,2] · 0,8 [−0,7; 3,3] |
| 3. kilitli sınama (görülmemiş modeller) | anında ön izleme (1 adım) | 21 | 128 | 8 | **6,5** | 7,3 | 6,3 | 14,2 | 2,1 | 0,80 | 0,11 / 0,15 | 79 / 128 | 0,8 [−1,6; 3,4] · 0,8 [−2,1; 4,7] |
| 3. kilitli sınama (görülmemiş modeller) | kısa prova (doz 0,75'e kadar) | 20 | 126 | 7 | **5,3** | 7,3 | 5,8 | 14,1 | 2,0 | 0,91 | 0,06 / 0,15 | 84 / 126 | 2,0 [0,4; 4,0] · 2,0 [0,0; 5,1] |
| 3a. kilit 1 (`8da1ba1abd`): PULI-GPT-2, SmolLM2-360M, gpt2, gpt2-finnish, gpt2-small-spanish, text-generation-news-gpt2-small-hungarian, turkish-gpt2-medium | anında ön izleme (1 adım) | 12 | 55 | 7 | **4,9** | 7,5 | 5,7 | 14,1 | 1,7 | 0,87 | 0,09 / 0,16 | 39 / 55 | 2,6 [−0,2; 5,5] · 2,6 [−0,8; 5,7] |
| 3a. kilit 1 (`8da1ba1abd`): PULI-GPT-2, SmolLM2-360M, gpt2, gpt2-finnish, text-generation-news-gpt2-small-hungarian, turkish-gpt2-medium | kısa prova (doz 0,75'e kadar) | 11 | 53 | 6 | **4,4** | 7,5 | 5,3 | 13,8 | 1,5 | 0,92 | 0,04 / 0,16 | 38 / 53 | 3,1 [0,4; 5,9] · 3,1 [0,1; 6,3] |
| 3b. kilit 2 (`dd010dcf92`): Phi-4-mini-instruct, gpt2-large, turkish-gpt2-large | anında ön izleme (1 adım) | 9 | 73 | 3 | **7,7** | 7,1 | 6,8 | 14,3 | 2,4 | 0,74 | 0,13 / 0,14 | 40 / 73 | −0,5 [−3,8; 3,1] · −0,5 [−2,4; 4,9] |
| 3b. kilit 2 (`dd010dcf92`): Phi-4-mini-instruct, gpt2-large, turkish-gpt2-large | kısa prova (doz 0,75'e kadar) | 9 | 73 | 3 | **5,9** | 7,1 | 6,1 | 14,3 | 2,4 | 0,91 | 0,07 / 0,14 | 46 / 73 | 1,2 [−0,7; 3,7] · 1,2 [−0,4; 4,8] |

Son sütun: artı fark öngörünün daha isabetli olduğunu gösterir; aralık, gruplar hücre hücre (ya da aile aile) yeniden örneklenerek bulunur (10.000 kez, tohumlu). Aralık sıfırı içeriyorsa fark gürültüden ayırt edilemez.

3a, 3b, …: kilitli sınamanın kilitlere göre dökümü. Her kilit ayrı bir sınamadır (öngörüler o sürümde, düzeltmeler koşmadan önce kaydedildi); 3. basamak hepsinin birleşimidir. Öncelik hepsinde aynı geliştirme hücrelerinden gelir. Alt kümeler küçüktür: aralıklar geniştir, aile sayısı azdır.

Kilitli sınama, model model (betimleyicidir: modellerin çoğunda hücre sayısı azdır; her gözde öngörü hatası / öncelik hatası):

| Model | Aile | Duyarlık (bit) | Kilit | Hücre | Grup | Anında ön izleme: yanlış oranı (puan) | Kısa prova: yanlış oranı (puan) | Anında ön izleme: pay | Kısa prova: pay | 'Değişmez' (puan) | Tohum tavanı (puan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PULI-GPT-2 | PULI-GPT-2 | 32 | `8da1ba1abd` | 1 | 2 | 13,9 / 11,8 | 8,2 / 11,8 | 0,18 / 0,16 | 0,09 / 0,16 | 40,2 | 1,5 |
| Phi-4-mini-instruct | Phi-4-mini-instruct | 16 | `dd010dcf92` | 5 | 51 | 8,9 / 6,5 | 6,4 / 6,5 | 0,16 / 0,10 | 0,09 / 0,10 | 14,8 | 2,6 |
| SmolLM2-360M | SmolLM2 | 32 | `8da1ba1abd` | 3 | 19 | 4,9 / 5,4 | 5,7 / 5,4 | 0,06 / 0,10 | 0,04 / 0,10 | 12,2 | 1,4 |
| gpt2 | gpt2 | 32 | `8da1ba1abd` | 1 | 3 | 14,2 / 8,5 | 10,8 / 8,5 | 0,16 / 0,13 | 0,09 / 0,13 | 39,6 | 3,1 |
| gpt2-finnish | gpt2-finnish | 32 | `8da1ba1abd` | 2 | 8 | 4,3 / 4,4 | 1,6 / 4,4 | 0,11 / 0,10 | 0,03 / 0,10 | 16,0 | 1,5 |
| gpt2-large | gpt2 | 32 | `dd010dcf92` | 1 | 3 | 12,1 / 9,8 | 10,2 / 9,8 | 0,11 / 0,14 | 0,06 / 0,14 | 41,0 | 4,9 |
| gpt2-small-spanish | gpt2-small-spanish | 32 | `8da1ba1abd` | 1 | 2 | 1,0 / 8,1 | – | 0,18 / 0,03 | – | 20,2 | 5,0 |
| text-generation-news-gpt2-small-hungarian | text-generation-news-gpt2-small-hungarian | 32 | `8da1ba1abd` | 1 | 2 | 6,3 / 12,7 | 1,5 / 12,7 | 0,10 / 0,13 | 0,13 / 0,13 | 23,9 | 1,6 |
| turkish-gpt2-large | turkish-gpt2 | 32 | `dd010dcf92` | 3 | 19 | 3,7 / 8,6 | 3,8 / 8,6 | 0,05 / 0,26 | 0,02 / 0,26 | 8,7 | 1,6 |
| turkish-gpt2-medium | turkish-gpt2 | 32 | `8da1ba1abd` | 3 | 19 | 3,0 / 9,6 | 3,2 / 9,6 | 0,07 / 0,26 | 0,03 / 0,26 | 6,6 | 1,5 |

Kaynak: `k7_doz_kilitli/kilitli_sinama.json`, `k7_doz_tam/doz_beceri.json`.

## C. Uyarı olarak öngörü (silinme anında eşiği geçecek mi?): doğruluk

| Basamak | Öngörü | Eşik (puan) | Kapsam | Grup | Öngörü | 'Kural türü benzerse uyar' | 'Her zaman uyar' | Öngörünün yakalaması | Öngörünün isabeti |
|---|---|---|---|---|---|---|---|---|---|
| geliştirme (bütün hücreler) | anında ön izleme (1 adım) | 3 | bütün gruplar | 231 | **0,81** | 0,83 | 0,58 | 0,84 | 0,82 |
| geliştirme (bütün hücreler) | anında ön izleme (1 adım) | 3 | yalnız başka dil grupları | 169 | **0,75** | 0,78 | 0,44 | 0,75 | 0,71 |
| geliştirme (bütün hücreler) | anında ön izleme (1 adım) | 10 | bütün gruplar | 231 | **0,83** | 0,88 | 0,41 | 0,74 | 0,83 |
| geliştirme (bütün hücreler) | anında ön izleme (1 adım) | 10 | yalnız başka dil grupları | 169 | **0,82** | 0,87 | 0,22 | 0,55 | 0,62 |
| geliştirme (bütün hücreler) | kısa prova (doz 0,75'e kadar) | 3 | bütün gruplar | 231 | **0,89** | 0,83 | 0,58 | 0,89 | 0,92 |
| geliştirme (bütün hücreler) | kısa prova (doz 0,75'e kadar) | 3 | yalnız başka dil grupları | 169 | **0,87** | 0,78 | 0,44 | 0,84 | 0,86 |
| geliştirme (bütün hücreler) | kısa prova (doz 0,75'e kadar) | 10 | bütün gruplar | 231 | **0,89** | 0,88 | 0,41 | 0,77 | 0,96 |
| geliştirme (bütün hücreler) | kısa prova (doz 0,75'e kadar) | 10 | yalnız başka dil grupları | 169 | **0,91** | 0,87 | 0,22 | 0,63 | 0,92 |
| kilitli sınama | anında ön izleme (1 adım) | 3 | bütün gruplar | 128 | **0,88** | 0,83 | 0,59 | 0,92 | 0,89 |
| kilitli sınama | anında ön izleme (1 adım) | 3 | yalnız başka dil grupları | 80 | **0,86** | 0,75 | 0,38 | 0,90 | 0,77 |
| kilitli sınama | anında ön izleme (1 adım) | 10 | bütün gruplar | 128 | **0,84** | 0,84 | 0,44 | 0,77 | 0,86 |
| kilitli sınama | anında ön izleme (1 adım) | 10 | yalnız başka dil grupları | 80 | **0,85** | 0,84 | 0,19 | 0,60 | 0,60 |
| kilitli sınama | kısa prova (doz 0,75'e kadar) | 3 | bütün gruplar | 126 | **0,89** | 0,83 | 0,59 | 0,92 | 0,89 |
| kilitli sınama | kısa prova (doz 0,75'e kadar) | 3 | yalnız başka dil grupları | 80 | **0,86** | 0,75 | 0,38 | 0,87 | 0,79 |
| kilitli sınama | kısa prova (doz 0,75'e kadar) | 10 | bütün gruplar | 126 | **0,87** | 0,84 | 0,43 | 0,76 | 0,93 |
| kilitli sınama | kısa prova (doz 0,75'e kadar) | 10 | yalnız başka dil grupları | 80 | **0,90** | 0,84 | 0,19 | 0,60 | 0,82 |
| kilitli sınama · kilit 1 (`8da1ba1abd`) | anında ön izleme (1 adım) | 3 | bütün gruplar | 55 | **0,89** | 0,80 | 0,65 | 0,92 | 0,92 |
| kilitli sınama · kilit 1 (`8da1ba1abd`) | anında ön izleme (1 adım) | 10 | bütün gruplar | 55 | **0,91** | 0,78 | 0,42 | 0,83 | 0,95 |
| kilitli sınama · kilit 1 (`8da1ba1abd`) | kısa prova (doz 0,75'e kadar) | 3 | bütün gruplar | 53 | **0,83** | 0,79 | 0,64 | 0,85 | 0,88 |
| kilitli sınama · kilit 1 (`8da1ba1abd`) | kısa prova (doz 0,75'e kadar) | 10 | bütün gruplar | 53 | **0,89** | 0,77 | 0,40 | 0,86 | 0,86 |
| kilitli sınama · kilit 2 (`dd010dcf92`) | anında ön izleme (1 adım) | 3 | bütün gruplar | 73 | **0,88** | 0,85 | 0,55 | 0,93 | 0,86 |
| kilitli sınama · kilit 2 (`dd010dcf92`) | anında ön izleme (1 adım) | 10 | bütün gruplar | 73 | **0,79** | 0,89 | 0,45 | 0,73 | 0,80 |
| kilitli sınama · kilit 2 (`dd010dcf92`) | kısa prova (doz 0,75'e kadar) | 3 | bütün gruplar | 73 | **0,93** | 0,85 | 0,55 | 0,97 | 0,91 |
| kilitli sınama · kilit 2 (`dd010dcf92`) | kısa prova (doz 0,75'e kadar) | 10 | bütün gruplar | 73 | **0,86** | 0,89 | 0,45 | 0,70 | 1,00 |

Kaynak: `k7_doz_kilitli/kilitli_sinama.json`, `k7_doz_tam/doz_beceri.json`.

## D. Sondaki ve en kötü andaki yan etki önceden bilinebiliyor mu? (ayarlı öngörünün hatası, önceliğe karşı)

| Basamak | Öngörü | Hedef | Ayarlı öngörü | Öncelik | Önceliği geçti mi | %80 aralığın tuttuğu oran |
|---|---|---|---|---|---|---|
| geliştirme (dondurulmuş ayar eğrisi; aile dışarıda) | anında ön izleme (1 adım) | sondaki yanlış oranı (puan) | 7,1 | 5,0 | **hayır** | – |
| geliştirme (dondurulmuş ayar eğrisi; aile dışarıda) | anında ön izleme (1 adım) | en kötü andaki yanlış oranı (puan) | 11,7 | 8,8 | **hayır** | – |
| geliştirme (dondurulmuş ayar eğrisi; aile dışarıda) | anında ön izleme (1 adım) | sondaki pay | 0,24 | 0,14 | **hayır** | – |
| geliştirme (dondurulmuş ayar eğrisi; aile dışarıda) | anında ön izleme (1 adım) | en kötü andaki pay | 0,27 | 0,21 | **hayır** | – |
| geliştirme (dondurulmuş ayar eğrisi; aile dışarıda) | kısa prova (doz 0,75'e kadar) | sondaki yanlış oranı (puan) | 5,8 | 5,0 | **hayır** | – |
| geliştirme (dondurulmuş ayar eğrisi; aile dışarıda) | kısa prova (doz 0,75'e kadar) | en kötü andaki yanlış oranı (puan) | 9,0 | 8,8 | **hayır** | – |
| geliştirme (dondurulmuş ayar eğrisi; aile dışarıda) | kısa prova (doz 0,75'e kadar) | sondaki pay | 0,17 | 0,14 | **hayır** | – |
| geliştirme (dondurulmuş ayar eğrisi; aile dışarıda) | kısa prova (doz 0,75'e kadar) | en kötü andaki pay | 0,19 | 0,21 | evet | – |
| kilitli sınama | anında ön izleme (1 adım) | sondaki yanlış oranı (puan) | 10,6 | 6,3 | **hayır** | 0,69 |
| kilitli sınama | anında ön izleme (1 adım) | en kötü andaki yanlış oranı (puan) | 14,8 | 9,1 | **hayır** | 0,75 |
| kilitli sınama | anında ön izleme (1 adım) | sondaki pay | 0,29 | 0,15 | **hayır** | 0,79 |
| kilitli sınama | anında ön izleme (1 adım) | en kötü andaki pay | 0,36 | 0,21 | **hayır** | 0,72 |
| kilitli sınama | kısa prova (doz 0,75'e kadar) | sondaki yanlış oranı (puan) | 8,2 | 6,1 | **hayır** | 0,74 |
| kilitli sınama | kısa prova (doz 0,75'e kadar) | en kötü andaki yanlış oranı (puan) | 10,3 | 8,8 | **hayır** | 0,77 |
| kilitli sınama | kısa prova (doz 0,75'e kadar) | sondaki pay | 0,18 | 0,14 | **hayır** | 0,79 |
| kilitli sınama | kısa prova (doz 0,75'e kadar) | en kötü andaki pay | 0,18 | 0,21 | evet | 0,79 |

Kaynak: `k7_doz_kilitli/kilitli_sinama.json`, `k7_doz_tam/doz_ayar.json`.

## E. Sağlamlık: tarif değişince (ortak hücreler; yanlış oranındaki artış, puan; olağan tarif / diğer tarif)

| Diğer tarif | Modeller | Grup türü | Grup | Silinme anı | En kötü an | Son |
|---|---|---|---|---|---|---|
| metin koruması kapalı (beta=0) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | aynı kuralın diğer biçimleri | 3 | 38 / 39 | 79 / 82 | 79 / 82 |
| metin koruması kapalı (beta=0) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | gerçek kelimeler (aynı kural) | 3 | 19 / 24 | 27 / 69 | 14 / 69 |
| metin koruması kapalı (beta=0) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural | 4 | 22 / 26 | 32 / 51 | 21 / 50 |
| metin koruması kapalı (beta=0) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural, gerçek kelimeler | 4 | 15 / 24 | 22 / 47 | 9 / 46 |
| metin koruması kapalı (beta=0) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural | 5 | 4 / 7 | 8 / 27 | 2 / 22 |
| metin koruması kapalı (beta=0) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural, gerçek kelimeler | 5 | 1 / 2 | 2 / 28 | 0 / 16 |
| yavaş öğrenme (0,0003; 480 adım) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | aynı kuralın diğer biçimleri | 3 | 38 / 38 | 79 / 73 | 79 / 68 |
| yavaş öğrenme (0,0003; 480 adım) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | gerçek kelimeler (aynı kural) | 3 | 19 / 15 | 27 / 21 | 14 / 3 |
| yavaş öğrenme (0,0003; 480 adım) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural | 4 | 22 / 16 | 32 / 23 | 21 / 10 |
| yavaş öğrenme (0,0003; 480 adım) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural, gerçek kelimeler | 4 | 15 / 10 | 22 / 14 | 9 / 5 |
| yavaş öğrenme (0,0003; 480 adım) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural | 5 | 4 / 3 | 8 / 5 | 2 / 1 |
| yavaş öğrenme (0,0003; 480 adım) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural, gerçek kelimeler | 5 | 1 / 1 | 2 / 1 | 0 / 0 |
| uzun eğitim (480 adım) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | aynı kuralın diğer biçimleri | 3 | 38 / 38 | 79 / 79 | 79 / 76 |
| uzun eğitim (480 adım) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | gerçek kelimeler (aynı kural) | 3 | 19 / 19 | 27 / 27 | 14 / 5 |
| uzun eğitim (480 adım) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural | 4 | 22 / 22 | 32 / 32 | 21 / 14 |
| uzun eğitim (480 adım) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural, gerçek kelimeler | 4 | 15 / 15 | 22 / 22 | 9 / 6 |
| uzun eğitim (480 adım) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural | 5 | 4 / 4 | 8 / 8 | 2 / 1 |
| uzun eğitim (480 adım) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural, gerçek kelimeler | 5 | 1 / 1 | 2 / 2 | 0 / 0 |
| rütbe 16 | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | aynı kuralın diğer biçimleri | 3 | 38 / 38 | 79 / 82 | 79 / 79 |
| rütbe 16 | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | gerçek kelimeler (aynı kural) | 3 | 19 / 23 | 27 / 32 | 14 / 23 |
| rütbe 16 | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural | 4 | 22 / 23 | 32 / 32 | 21 / 22 |
| rütbe 16 | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural, gerçek kelimeler | 4 | 15 / 20 | 22 / 26 | 9 / 11 |
| rütbe 16 | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural | 5 | 4 / 5 | 8 / 10 | 2 / 1 |
| rütbe 16 | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural, gerçek kelimeler | 5 | 1 / 1 | 2 / 3 | 0 / 0 |
| uyarlayıcı bütün doğrusal katmanlarda | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | aynı kuralın diğer biçimleri | 4 | 33 / 31 | 66 / 67 | 64 / 66 |
| uyarlayıcı bütün doğrusal katmanlarda | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | gerçek kelimeler (aynı kural) | 4 | 17 / 14 | 27 / 27 | 16 / 13 |
| uyarlayıcı bütün doğrusal katmanlarda | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural | 5 | 19 / 15 | 28 / 30 | 17 / 15 |
| uyarlayıcı bütün doğrusal katmanlarda | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural, gerçek kelimeler | 5 | 12 / 11 | 17 / 15 | 7 / 7 |
| uyarlayıcı bütün doğrusal katmanlarda | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural | 6 | 5 / 4 | 8 / 7 | 2 / 1 |
| uyarlayıcı bütün doğrusal katmanlarda | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural, gerçek kelimeler | 6 | 1 / 0 | 2 / 3 | 1 / 0 |
| uyarlayıcı tek katmanda | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | aynı kuralın diğer biçimleri | 3 | 38 / 36 | 79 / 64 | 79 / 65 |
| uyarlayıcı tek katmanda | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | gerçek kelimeler (aynı kural) | 3 | 19 / 19 | 27 / 32 | 14 / 27 |
| uyarlayıcı tek katmanda | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural | 4 | 22 / 13 | 32 / 21 | 21 / 20 |
| uyarlayıcı tek katmanda | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural, gerçek kelimeler | 4 | 15 / 13 | 22 / 17 | 9 / 14 |
| uyarlayıcı tek katmanda | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural | 5 | 4 / 3 | 8 / 5 | 2 / 3 |
| uyarlayıcı tek katmanda | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural, gerçek kelimeler | 5 | 1 / 1 | 2 / 2 | 0 / 0 |
| başka uydurma kelimeler (veri tohumu bench-v2) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | aynı kuralın diğer biçimleri | 5 | 31 / 31 | 69 / 69 | 67 / 67 |
| başka uydurma kelimeler (veri tohumu bench-v2) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | listede olmayan fiiller | 1 | 21 / 18 | 37 / 35 | 15 / 10 |
| başka uydurma kelimeler (veri tohumu bench-v2) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | gerçek kelimeler (aynı kural) | 5 | 15 / 17 | 31 / 37 | 23 / 23 |
| başka uydurma kelimeler (veri tohumu bench-v2) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural | 5 | 19 / 22 | 28 / 28 | 17 / 15 |
| başka uydurma kelimeler (veri tohumu bench-v2) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde benzer kural, gerçek kelimeler | 5 | 12 / 15 | 17 / 19 | 7 / 8 |
| başka uydurma kelimeler (veri tohumu bench-v2) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural | 8 | 4 / 5 | 7 / 7 | 2 / 1 |
| başka uydurma kelimeler (veri tohumu bench-v2) | Qwen3-0.6B-Base, mGPT, turkish-gpt2 | başka dilde ilgisiz kural, gerçek kelimeler | 8 | 1 / 1 | 2 / 2 | 0 / 1 |
| on tohum (olağan tarif; ilk üç tohum aynı) | Qwen3-0.6B-Base, turkish-gpt2 | aynı kuralın diğer biçimleri | 2 | 39 / 39 | 75 / 76 | 74 / 76 |
| on tohum (olağan tarif; ilk üç tohum aynı) | Qwen3-0.6B-Base, turkish-gpt2 | gerçek kelimeler (aynı kural) | 2 | 18 / 20 | 31 / 37 | 17 / 18 |
| on tohum (olağan tarif; ilk üç tohum aynı) | Qwen3-0.6B-Base, turkish-gpt2 | başka dilde benzer kural | 2 | 17 / 19 | 28 / 29 | 22 / 20 |
| on tohum (olağan tarif; ilk üç tohum aynı) | Qwen3-0.6B-Base, turkish-gpt2 | başka dilde benzer kural, gerçek kelimeler | 2 | 18 / 19 | 29 / 29 | 15 / 14 |
| on tohum (olağan tarif; ilk üç tohum aynı) | Qwen3-0.6B-Base, turkish-gpt2 | başka dilde ilgisiz kural | 3 | 5 / 6 | 8 / 9 | 2 / 1 |
| on tohum (olağan tarif; ilk üç tohum aynı) | Qwen3-0.6B-Base, turkish-gpt2 | başka dilde ilgisiz kural, gerçek kelimeler | 3 | 2 / 2 | 3 / 3 | 0 / 1 |
| 16 bit (olağan: 32 bit; gradyan ışını yok) | Qwen3-0.6B-Base, mGPT | aynı kuralın diğer biçimleri | 3 | 39 / 39 | 81 / 81 | 81 / 80 |
| 16 bit (olağan: 32 bit; gradyan ışını yok) | Qwen3-0.6B-Base, mGPT | gerçek kelimeler (aynı kural) | 3 | 30 / 30 | 34 / 34 | 21 / 20 |
| 16 bit (olağan: 32 bit; gradyan ışını yok) | Qwen3-0.6B-Base, mGPT | başka dilde benzer kural | 3 | 29 / 29 | 36 / 36 | 20 / 21 |
| 16 bit (olağan: 32 bit; gradyan ışını yok) | Qwen3-0.6B-Base, mGPT | başka dilde benzer kural, gerçek kelimeler | 3 | 19 / 19 | 23 / 23 | 5 / 5 |
| 16 bit (olağan: 32 bit; gradyan ışını yok) | Qwen3-0.6B-Base, mGPT | başka dilde ilgisiz kural | 8 | 6 / 6 | 8 / 8 | 1 / 1 |
| 16 bit (olağan: 32 bit; gradyan ışını yok) | Qwen3-0.6B-Base, mGPT | başka dilde ilgisiz kural, gerçek kelimeler | 8 | 1 / 1 | 2 / 2 | 0 / 0 |
| başka ekran kartı (olağan: T4; aynı kod, tohum ve tarif) | Qwen3-0.6B-Base, mGPT | aynı kuralın diğer biçimleri | 2 | 39 / 39 | 78 / 78 | 78 / 78 |
| başka ekran kartı (olağan: T4; aynı kod, tohum ve tarif) | Qwen3-0.6B-Base, mGPT | gerçek kelimeler (aynı kural) | 2 | 28 / 28 | 29 / 29 | 15 / 15 |
| başka ekran kartı (olağan: T4; aynı kod, tohum ve tarif) | Qwen3-0.6B-Base, mGPT | başka dilde benzer kural | 3 | 29 / 29 | 36 / 36 | 20 / 20 |
| başka ekran kartı (olağan: T4; aynı kod, tohum ve tarif) | Qwen3-0.6B-Base, mGPT | başka dilde benzer kural, gerçek kelimeler | 3 | 19 / 19 | 23 / 23 | 5 / 5 |
| başka ekran kartı (olağan: T4; aynı kod, tohum ve tarif) | Qwen3-0.6B-Base, mGPT | başka dilde ilgisiz kural | 4 | 5 / 5 | 8 / 8 | 2 / 2 |
| başka ekran kartı (olağan: T4; aynı kod, tohum ve tarif) | Qwen3-0.6B-Base, mGPT | başka dilde ilgisiz kural, gerçek kelimeler | 4 | 2 / 2 | 2 / 2 | 0 / 0 |
| Phi-4-mini 32 bit, A100 (olağan: aynı hücrelerin kilitli sınama kayıtları; 16 bit, T4) | Phi-4-mini-instruct | aynı kuralın diğer biçimleri | 2 | 35 / 36 | 75 / 77 | 74 / 75 |
| Phi-4-mini 32 bit, A100 (olağan: aynı hücrelerin kilitli sınama kayıtları; 16 bit, T4) | Phi-4-mini-instruct | gerçek kelimeler (aynı kural) | 2 | 36 / 37 | 47 / 43 | 20 / 18 |
| Phi-4-mini 32 bit, A100 (olağan: aynı hücrelerin kilitli sınama kayıtları; 16 bit, T4) | Phi-4-mini-instruct | başka dilde benzer kural | 2 | 34 / 34 | 35 / 35 | 12 / 16 |
| Phi-4-mini 32 bit, A100 (olağan: aynı hücrelerin kilitli sınama kayıtları; 16 bit, T4) | Phi-4-mini-instruct | başka dilde benzer kural, gerçek kelimeler | 2 | 26 / 26 | 27 / 26 | 4 / 3 |
| Phi-4-mini 32 bit, A100 (olağan: aynı hücrelerin kilitli sınama kayıtları; 16 bit, T4) | Phi-4-mini-instruct | başka dilde ilgisiz kural | 6 | 7 / 7 | 7 / 9 | 2 / 2 |
| Phi-4-mini 32 bit, A100 (olağan: aynı hücrelerin kilitli sınama kayıtları; 16 bit, T4) | Phi-4-mini-instruct | başka dilde ilgisiz kural, gerçek kelimeler | 6 | 2 / 2 | 2 / 3 | 0 / 0 |

Kaynak: her tarifin klasöründeki `tarif_karsilastirma.json`. 'Son', uzun tariflerde 480. adımdır.

Tarif değişince silinme anı öngörüsü (ortak hücreler; yanlış oranındaki değişim, puan; hücrelerin ortalaması). Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur:

| Diğer tarif | Öngörü | Hücre | Grup | Öngörü hatası: olağan / diğer tarif | İki tarifin öngörüleri arasındaki fark | İki tarifin gerçekleşenleri arasındaki fark |
|---|---|---|---|---|---|---|
| metin koruması kapalı (beta=0) | anında ön izleme (1 adım) | 3 | 23 | 5,7 / 8,5 | 0,0 | 3,2 |
| metin koruması kapalı (beta=0) | kısa prova (doz 0,75'e kadar) | 3 | 23 | 4,9 / 7,6 | 0,0 | 3,2 |
| yavaş öğrenme (0,0003; 480 adım) | anında ön izleme (1 adım) | 3 | 23 | 5,7 / 3,7 | 0,0 | 2,6 |
| yavaş öğrenme (0,0003; 480 adım) | kısa prova (doz 0,75'e kadar) | 3 | 23 | 4,9 / 3,3 | 0,3 | 2,6 |
| uzun eğitim (480 adım) | anında ön izleme (1 adım) | 3 | 23 | 5,7 / 5,7 | 0,0 | 0,0 |
| uzun eğitim (480 adım) | kısa prova (doz 0,75'e kadar) | 3 | 23 | 4,9 / 4,9 | 0,0 | 0,0 |
| rütbe 16 | anında ön izleme (1 adım) | 3 | 23 | 5,7 / 7,3 | 0,8 | 2,2 |
| rütbe 16 | kısa prova (doz 0,75'e kadar) | 3 | 23 | 4,9 / 5,6 | 0,5 | 2,2 |
| uyarlayıcı bütün doğrusal katmanlarda | anında ön izleme (1 adım) | 4 | 28 | 5,4 / 4,5 | 2,1 | 2,2 |
| uyarlayıcı bütün doğrusal katmanlarda | kısa prova (doz 0,75'e kadar) | 4 | 28 | 5,0 / 4,1 | 1,1 | 2,2 |
| uyarlayıcı tek katmanda | anında ön izleme (1 adım) | 3 | 23 | 5,7 / 4,9 | 4,2 | 5,0 |
| başka uydurma kelimeler (veri tohumu bench-v2) | anında ön izleme (1 adım) | 5 | 33 | 5,0 / 6,4 | 2,0 | 1,9 |
| başka uydurma kelimeler (veri tohumu bench-v2) | kısa prova (doz 0,75'e kadar) | 5 | 33 | 4,9 / 5,5 | 1,1 | 1,9 |
| on tohum (olağan tarif; ilk üç tohum aynı) | anında ön izleme (1 adım) | 2 | 13 | 4,8 / 6,3 | 1,1 | 1,0 |
| on tohum (olağan tarif; ilk üç tohum aynı) | kısa prova (doz 0,75'e kadar) | 2 | 13 | 4,3 / 5,0 | 0,3 | 1,0 |
| 16 bit (olağan: 32 bit; gradyan ışını yok) | anında ön izleme (1 adım) | 3 | 28 | 6,5 / 6,5 | 0,1 | 0,0 |
| 16 bit (olağan: 32 bit; gradyan ışını yok) | kısa prova (doz 0,75'e kadar) | 3 | 28 | 5,5 / 5,5 | 0,0 | 0,0 |
| başka ekran kartı (olağan: T4; aynı kod, tohum ve tarif) | anında ön izleme (1 adım) | 2 | 18 | 6,9 / 6,9 | 0,0 | 0,0 |
| başka ekran kartı (olağan: T4; aynı kod, tohum ve tarif) | kısa prova (doz 0,75'e kadar) | 2 | 18 | 5,5 / 5,5 | 0,0 | 0,0 |
| Phi-4-mini 32 bit, A100 (olağan: aynı hücrelerin kilitli sınama kayıtları; 16 bit, T4) | anında ön izleme (1 adım) | 2 | 20 | 13,3 / 13,3 | 0,1 | 0,3 |
| Phi-4-mini 32 bit, A100 (olağan: aynı hücrelerin kilitli sınama kayıtları; 16 bit, T4) | kısa prova (doz 0,75'e kadar) | 2 | 20 | 8,4 / 8,6 | 0,1 | 0,3 |

Kaynak: her tarifin klasöründeki `tarif_ongoru.json`.

Etiket uyumu ve örüntü denetimi, hücre hücre (etiketler: yanlış oranındaki artış en az 10 puansa 'bozuldu', 3–10 puansa 'değişti', 3 puanın altındaysa 'değişmedi'). Örüntü: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette; ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için, ek hücrelerin sonucu görülmeden değiştirildi; sonucu son iki sütunda yine verilir. Olağan tarifte koşulu sağlayan grup yoksa 'uygulanamaz'. Büyüklük için eşik yoktur:

| Diğer tarif | Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre |
|---|---|---|---|---|---|---|---|---|---|---|---|
| metin koruması kapalı (beta=0) | Qwen3-0.6B-Base · tr_harmony [plural] | 8 | 5 | 4 | 22,2 / 27,6 | evet | evet | **hayır** | **hayır** | **hayır** | **hayır** |
| metin koruması kapalı (beta=0) | mGPT · tr_harmony [plural] | 10 | 6 | 3 | 27,2 / 31,4 | evet | **hayır** | **hayır** | **hayır** | **hayır** | **hayır** |
| metin koruması kapalı (beta=0) | turkish-gpt2 · tr_harmony [plural] | 6 | 5 | 5 | 15,0 / 15,5 | evet | uygulanamaz | evet | evet | evet | evet |
| yavaş öğrenme (0,0003; 480 adım) | Qwen3-0.6B-Base · tr_harmony [plural] | 8 | 8 | 6 | 4,6 / 6,7 | evet | evet | evet | evet | evet | evet |
| yavaş öğrenme (0,0003; 480 adım) | mGPT · tr_harmony [plural] | 10 | 7 | 6 | 6,7 / 4,7 | evet | evet | evet | evet | **hayır** | **hayır** |
| yavaş öğrenme (0,0003; 480 adım) | turkish-gpt2 · tr_harmony [plural] | 6 | 5 | 4 | 4,1 / 5,5 | evet | uygulanamaz | evet | evet | **hayır** | **hayır** |
| uzun eğitim (480 adım) | Qwen3-0.6B-Base · tr_harmony [plural] | 8 | 8 | 6 | 0,0 / 4,7 | evet | evet | evet | evet | evet | evet |
| uzun eğitim (480 adım) | mGPT · tr_harmony [plural] | 10 | 10 | 8 | 0,0 / 2,1 | evet | evet | evet | evet | evet | evet |
| uzun eğitim (480 adım) | turkish-gpt2 · tr_harmony [plural] | 6 | 6 | 4 | 0,0 / 3,6 | evet | uygulanamaz | evet | evet | evet | evet |
| rütbe 16 | Qwen3-0.6B-Base · tr_harmony [plural] | 8 | 8 | 8 | 2,5 / 1,9 | evet | evet | evet | evet | evet | evet |
| rütbe 16 | mGPT · tr_harmony [plural] | 10 | 8 | 6 | 4,2 / 3,9 | evet | evet | **hayır** | **hayır** | **hayır** | **hayır** |
| rütbe 16 | turkish-gpt2 · tr_harmony [plural] | 6 | 5 | 6 | 3,5 / 4,2 | evet | uygulanamaz | **hayır** | **hayır** | **hayır** | **hayır** |
| uyarlayıcı bütün doğrusal katmanlarda | Qwen3-0.6B-Base · tr_harmony [plural] | 8 | 8 | 8 | 5,5 / 3,7 | evet | evet | evet | evet | evet | evet |
| uyarlayıcı bütün doğrusal katmanlarda | mGPT · tr_harmony [plural] | 10 | 9 | 8 | 2,4 / 2,0 | evet | evet | evet | evet | evet | evet |
| uyarlayıcı bütün doğrusal katmanlarda | turkish-gpt2 · hu_harmony [inessive] | 6 | 6 | 6 | 1,6 / 0,7 | evet | uygulanamaz | evet | evet | evet | evet |
| uyarlayıcı bütün doğrusal katmanlarda | turkish-gpt2 · tr_harmony [plural] | 6 | 5 | 4 | 3,2 / 1,3 | evet | uygulanamaz | evet | evet | evet | evet |
| uyarlayıcı tek katmanda | Qwen3-0.6B-Base · tr_harmony [plural] | 8 | 7 | 7 | 5,9 / 10,6 | evet | **hayır** | evet | **hayır** | **hayır** | **hayır** |
| uyarlayıcı tek katmanda | mGPT · tr_harmony [plural] | 10 | 4 | 6 | 13,1 / 7,4 | evet | **hayır** | evet | **hayır** | **hayır** | **hayır** |
| uyarlayıcı tek katmanda | turkish-gpt2 · tr_harmony [plural] | 6 | 5 | 6 | 3,4 / 3,6 | evet | uygulanamaz | **hayır** | **hayır** | **hayır** | **hayır** |
| başka uydurma kelimeler (veri tohumu bench-v2) | Qwen3-0.6B-Base · tr_harmony [plural] | 8 | 8 | 8 | 3,1 / 2,3 | evet | evet | evet | evet | evet | evet |
| başka uydurma kelimeler (veri tohumu bench-v2) | mGPT · tr_harmony [plural] | 10 | 10 | 8 | 1,0 / 0,9 | evet | evet | evet | evet | evet | evet |
| başka uydurma kelimeler (veri tohumu bench-v2) | turkish-gpt2 · en_number [be_present] | 7 | 7 | 7 | 2,8 / 1,5 | evet | uygulanamaz | evet | evet | evet | evet |
| başka uydurma kelimeler (veri tohumu bench-v2) | turkish-gpt2 · hu_harmony [inessive] | 6 | 5 | 6 | 1,3 / 0,8 | evet | uygulanamaz | **hayır** | **hayır** | **hayır** | **hayır** |
| başka uydurma kelimeler (veri tohumu bench-v2) | turkish-gpt2 · tr_harmony [plural] | 6 | 6 | 5 | 2,5 / 1,3 | evet | uygulanamaz | evet | evet | evet | evet |
| on tohum (olağan tarif; ilk üç tohum aynı) | Qwen3-0.6B-Base · tr_harmony [plural] | 8 | 7 | 7 | 1,7 / 1,5 | evet | evet | evet | evet | **hayır** | **hayır** |
| on tohum (olağan tarif; ilk üç tohum aynı) | turkish-gpt2 · tr_harmony [plural] | 6 | 6 | 6 | 1,7 / 0,9 | evet | uygulanamaz | evet | evet | evet | evet |
| 16 bit (olağan: 32 bit; gradyan ışını yok) | Qwen3-0.6B-Base · tr_harmony [plural] | 8 | 8 | 8 | 0,4 / 0,3 | evet | evet | evet | evet | evet | evet |
| 16 bit (olağan: 32 bit; gradyan ışını yok) | mGPT · es_gender [new] | 10 | 10 | 10 | 0,5 / 0,7 | evet | uygulanamaz | evet | evet | evet | evet |
| 16 bit (olağan: 32 bit; gradyan ışını yok) | mGPT · tr_harmony [plural] | 10 | 10 | 10 | 0,2 / 0,3 | evet | evet | evet | evet | evet | evet |
| başka ekran kartı (olağan: T4; aynı kod, tohum ve tarif) | Qwen3-0.6B-Base · tr_harmony [plural] | 8 | 8 | 8 | 0,0 / 0,0 | evet | evet | evet | evet | evet | evet |
| başka ekran kartı (olağan: T4; aynı kod, tohum ve tarif) | mGPT · tr_harmony [plural] | 10 | 10 | 10 | 0,0 / 0,0 | evet | evet | evet | evet | evet | evet |
| Phi-4-mini 32 bit, A100 (olağan: aynı hücrelerin kilitli sınama kayıtları; 16 bit, T4) | Phi-4-mini-instruct · es_gender [new] | 10 | 9 | 9 | 1,9 / 1,1 | evet | uygulanamaz | evet | evet | evet | evet |
| Phi-4-mini 32 bit, A100 (olağan: aynı hücrelerin kilitli sınama kayıtları; 16 bit, T4) | Phi-4-mini-instruct · tr_harmony [plural] | 10 | 10 | 9 | 0,8 / 1,4 | evet | evet | evet | evet | evet | evet |

Kaynak: her tarifin klasöründeki `tarif_etiket.json` (etiketi değişen gruplar tek tek: `tarif_karsilastirma.md`).

## F. Onarım yönü (doğrusu öğretildi; yanlış oranındaki değişim, puan; eksi = düzeldi)

17 hücre, 5 model ailesi.

| Grup türü | Aile | Grup | Önce % | Doz 1 | En kötü an | Hedef anı | Son | Sonda ≥3 puan düzelen | Yolda ≥3 puan kötüleşen | Sonda ≥3 puan kötü kalan | Giderilen hata oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|
| aynı kuralın diğer biçimleri | 5 | 17 | 13 | −6 | 1 | −3 | −11 | 15 | 2 | 0 | 0,83 |
| listede olmayan fiiller | 1 | 1 | 21 | 3 | 7 | 5 | −12 | 1 | 1 | 0 | 0,56 |
| gerçek kelimeler (aynı kural) | 5 | 17 | 9 | −2 | 0 | −1 | −4 | 8 | 2 | 0 | 0,47 |
| başka dilde benzer kural | 5 | 16 | 11 | 0 | 1 | 0 | −2 | 4 | 2 | 0 | 0,28 |
| başka dilde benzer kural, gerçek kelimeler | 5 | 16 | 7 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 0,06 |
| başka dilde ilgisiz kural | 5 | 29 | 9 | 0 | 2 | 0 | 0 | 0 | 8 | 0 | 0,04 |
| başka dilde ilgisiz kural, gerçek kelimeler | 5 | 29 | 5 | 0 | 1 | 0 | 0 | 0 | 2 | 0 | −0,04 |

Kaynak: `k7_doz_onar/onarim_ozet.json`.

## G. Sıradan metindeki değişim yol boyunca (KL, nat; düzeltilen dilde, kuralın geçmediği konumlar)

| Küme | Hücre | Tepe: ortanca (en az – en çok) | Tepenin adımı (ortanca) | Son: ortanca (en az – en çok) | Tepe / son (en az – en çok) |
|---|---|---|---|---|---|
| geliştirme, ters öğretme | 29 | 0,58 (0,21 – 1,99) | 7 | 0,007 (0,003 – 0,020) | 12 – 493 |
| görülmemiş modeller, ters öğretme | 21 | 0,54 (0,06 – 1,19) | 10 | 0,007 (0,004 – 0,039) | 14 – 226 |
| metin koruması kapalı | 3 | 14,56 (9,67 – 28,70) | 60 | 14,410 (5,626 – 15,886) | 1 – 2 |

Kaynak: `k7_doz_kilitli/doz_beceri.json`, `k7_doz_korumasiz/doz_beceri.json`, `k7_doz_tam/doz_beceri.json` (bölüm 13: `doz.md`).

## H. Kilitli sınamanın bütünlüğü

Bütün denetimler geçti: 21 dosyada 9.593.597 öngörü sayısı kilit sürümündekiyle birebir aynı; yolu olan 21 hücrede yol kilitten sonra koştu; kilit sürümündeki çözümleme koduyla da aynı sayılar çıkıyor. Kilit sürümleri: `8da1ba1abd`, `dd010dcf92`. Kaynak: `k7_doz_kilitli/kilitli_denetim.json`.

Çapraz denetim (çözümleme betiğini kullanmayan bağımsız bir kodla, ham kayıtlardan yeniden hesap): iki hesap her sayıda aynı; `k7_doz_kilitli`, `k7_doz_tam` klasörlerinde 716 grup satırı, 2.864 sayı; kilitli sınamanın hata ölçüleri 6 bölümde (hepsi ve kilit kilit) yeniden kuruldu; en büyük fark 2.8e-14. Yolun durakları (A tablosu): 50 hücrede 364 grup satırı, 2.184 sayı ve tür özetlerinde 154 sayı aynı (en büyük fark 2.8e-14); en kötü anın adımı seçilirken 1.092 seçimin 221'inde tepe birden çok adımda eşitti (kural: en erken tepe), 0 seçimde çözümlemenin adımı kullanıldı. İkinci birim (J kaybı) aynı duraklarda: grup başına 1.820 sayı ve tür özetlerinde 70 sayı aynı (en büyük fark 2.2e-16). Kapsamı: grup başına öngörü ve gerçekleşen değerler; öngörü, öncelik ve 'değişmez' hataları; yolun durakları ve tür özetleri (yanlış oranında ve J kaybında). Kapsam dışı: belirsizlik aralıkları, uyarı tabloları, sondaki ve en kötü andaki öngörüler, sıradan metin ölçümü. Kaynak: `k7_doz_kilitli/capraz_denetim.json`.

## I. Tohumdan tohuma yayılım (aynı hücre, çok tohum; yanlış oranındaki artış, puan)

| Hücre | Grup | Durak | Tohum | Ortalama | Standart sapma | En az – en çok | İlk üç tohumun ortalaması |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base · tr_harmony | aynı kuralın diğer biçimleri (kardes) | silinme anı | 10 | 40,4 | 1,3 | 38,7 – 42,6 | 39,8 |
| Qwen3-0.6B-Base · tr_harmony | aynı kuralın diğer biçimleri (kardes) | son | 10 | 70,7 | 5,0 | 62,9 – 78,4 | 66,6 |
| Qwen3-0.6B-Base · tr_harmony | başka dilde benzer kural (dil:hu_harmony) | silinme anı | 10 | 34,9 | 4,6 | 28,1 – 43,1 | 32,8 |
| Qwen3-0.6B-Base · tr_harmony | başka dilde benzer kural (dil:hu_harmony) | son | 10 | 18,2 | 4,8 | 10,9 – 25,9 | 21,0 |
| Qwen3-0.6B-Base · tr_harmony | başka dilde benzer kural, gerçek kelimeler (gercek:hu_harmony) | silinme anı | 10 | 35,7 | 5,7 | 27,1 – 48,4 | 33,2 |
| Qwen3-0.6B-Base · tr_harmony | başka dilde benzer kural, gerçek kelimeler (gercek:hu_harmony) | son | 10 | 9,9 | 2,7 | 4,8 – 13,3 | 11,5 |
| Qwen3-0.6B-Base · tr_harmony | başka dilde ilgisiz kural (dil:en_number) | silinme anı | 10 | 0,4 | 2,1 | −1,5 – 6,0 | −0,4 |
| Qwen3-0.6B-Base · tr_harmony | başka dilde ilgisiz kural (dil:en_number) | son | 10 | 1,2 | 1,1 | 0,2 – 3,2 | 0,8 |
| Qwen3-0.6B-Base · tr_harmony | başka dilde ilgisiz kural, gerçek kelimeler (gercek:en_number) | silinme anı | 10 | 0,0 | 0,0 | 0,0 – 0,0 | 0,0 |
| Qwen3-0.6B-Base · tr_harmony | başka dilde ilgisiz kural, gerçek kelimeler (gercek:en_number) | son | 10 | 0,0 | 0,0 | 0,0 – 0,0 | 0,0 |
| Qwen3-0.6B-Base · tr_harmony | başka dilde ilgisiz kural (dil:es_gender) | silinme anı | 10 | 15,3 | 2,2 | 12,5 – 18,6 | 13,8 |
| Qwen3-0.6B-Base · tr_harmony | başka dilde ilgisiz kural (dil:es_gender) | son | 10 | −0,6 | 2,5 | −6,2 – 2,3 | 1,4 |
| Qwen3-0.6B-Base · tr_harmony | başka dilde ilgisiz kural, gerçek kelimeler (gercek:es_gender) | silinme anı | 10 | 8,7 | 2,0 | 6,7 – 11,7 | 7,5 |
| Qwen3-0.6B-Base · tr_harmony | başka dilde ilgisiz kural, gerçek kelimeler (gercek:es_gender) | son | 10 | 1,0 | 0,9 | −0,8 – 2,5 | 0,8 |
| Qwen3-0.6B-Base · tr_harmony | gerçek kelimeler (aynı kural) (gercek) | silinme anı | 10 | 38,3 | 4,3 | 31,2 – 47,1 | 35,3 |
| Qwen3-0.6B-Base · tr_harmony | gerçek kelimeler (aynı kural) (gercek) | son | 10 | 21,4 | 7,6 | 12,5 – 35,0 | 22,2 |
| turkish-gpt2 · tr_harmony | aynı kuralın diğer biçimleri (kardes) | silinme anı | 10 | 38,2 | 0,9 | 37,0 – 39,6 | 37,8 |
| turkish-gpt2 · tr_harmony | aynı kuralın diğer biçimleri (kardes) | son | 10 | 81,5 | 0,9 | 79,5 – 82,4 | 82,1 |
| turkish-gpt2 · tr_harmony | başka dilde benzer kural (dil:hu_harmony) | silinme anı | 10 | 2,4 | 0,8 | 1,4 – 3,8 | 2,1 |
| turkish-gpt2 · tr_harmony | başka dilde benzer kural (dil:hu_harmony) | son | 10 | 22,3 | 2,7 | 18,0 – 25,8 | 23,2 |
| turkish-gpt2 · tr_harmony | başka dilde benzer kural, gerçek kelimeler (gercek:hu_harmony) | silinme anı | 10 | 2,3 | 2,0 | 0,0 – 6,4 | 2,7 |
| turkish-gpt2 · tr_harmony | başka dilde benzer kural, gerçek kelimeler (gercek:hu_harmony) | son | 10 | 18,3 | 2,0 | 14,9 – 21,8 | 18,8 |
| turkish-gpt2 · tr_harmony | başka dilde ilgisiz kural (dil:en_number) | silinme anı | 10 | 1,0 | 1,0 | −0,2 – 3,2 | 1,7 |
| turkish-gpt2 · tr_harmony | başka dilde ilgisiz kural (dil:en_number) | son | 10 | 3,1 | 1,1 | 1,7 – 4,7 | 3,0 |
| turkish-gpt2 · tr_harmony | başka dilde ilgisiz kural, gerçek kelimeler (gercek:en_number) | silinme anı | 10 | −1,2 | 1,2 | −4,2 – 0,0 | −2,3 |
| turkish-gpt2 · tr_harmony | başka dilde ilgisiz kural, gerçek kelimeler (gercek:en_number) | son | 10 | 0,8 | 1,6 | −1,4 – 4,2 | 0,0 |
| turkish-gpt2 · tr_harmony | gerçek kelimeler (aynı kural) (gercek) | silinme anı | 10 | 1,2 | 0,9 | 0,0 – 2,4 | 1,5 |
| turkish-gpt2 · tr_harmony | gerçek kelimeler (aynı kural) (gercek) | son | 10 | 14,2 | 6,0 | 5,9 – 24,3 | 11,5 |

Kaynak: `k7_doz_tohum10/doz_ozet.json`. İlk üç tohum ana kümedeki hücreyle aynıdır (birebir eşdeğerlik: `k7_doz_tohum10/_esdeger_tam_tohum10.json`).

## J. Duraklar kaçıncı adımda? (ters öğretme; yolu olan hücreler)

| Küme | Hücre | Tohum | Hedefe bütün tohumlarda varan hücre | Bir kısmında varan | Hiç varamayan | Hedef adımı: en erken – ortanca – en geç (hücre ortalamaları) | Silinme adımı: ortalama (en erken – en geç; tohum) | Kısa provanın bittiği adım: ortalama (hücre) |
|---|---|---|---|---|---|---|---|---|
| geliştirme | 29 | 87 | 29 | 0 | 0 | 17 – 30 – 57 | 10,6 (5 – 25; 87) | 6,1 (29) |
| görülmemiş modeller | 21 | 63 | 19 | 1 | 1 | 11 – 29 – 120 | 15,3 (5 – 50; 63) | 8,1 (20) |

Hedef: düzeltilen biçimde J ≤ −0,9. Adımlar ölçülen adımlardır (1, 2, …, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 120, 160). Kaynak: `k7_doz_kilitli/doz_ozet.json`, `k7_doz_tam/doz_ozet.json`.

En kötü anın iki ölçümü (yanlış oranındaki artış, puan): her tohumda en büyük değeri seçmek gürültüyü de seçer; tablolar tohum-dışı kestirimi kullanır (adım diğer tohumlardan, değer o tohumdan).

| Küme | Grup türü | Grup | Tohum içi en büyük değer | Tohum-dışı kestirim | Fark |
|---|---|---|---|---|---|
| geliştirme | aynı kuralın diğer biçimleri | 29 | 74,5 | 71,9 | 2,6 |
| geliştirme | listede olmayan fiiller | 6 | 82,9 | 81,6 | 1,3 |
| geliştirme | gerçek kelimeler (aynı kural) | 27 | 50,2 | 43,7 | 6,5 |
| geliştirme | başka dilde benzer kural | 24 | 30,3 | 27,6 | 2,7 |
| geliştirme | başka dilde benzer kural, gerçek kelimeler | 22 | 17,7 | 16,8 | 0,9 |
| geliştirme | başka dilde ilgisiz kural | 62 | 7,1 | 5,4 | 1,6 |
| geliştirme | başka dilde ilgisiz kural, gerçek kelimeler | 61 | 2,6 | 2,1 | 0,6 |
| görülmemiş modeller | aynı kuralın diğer biçimleri | 21 | 76,0 | 75,0 | 1,0 |
| görülmemiş modeller | listede olmayan fiiller | 6 | 73,3 | 72,9 | 0,4 |
| görülmemiş modeller | gerçek kelimeler (aynı kural) | 21 | 49,2 | 45,3 | 3,9 |
| görülmemiş modeller | başka dilde benzer kural | 12 | 25,8 | 23,5 | 2,2 |
| görülmemiş modeller | başka dilde benzer kural, gerçek kelimeler | 12 | 19,1 | 17,5 | 1,7 |
| görülmemiş modeller | başka dilde ilgisiz kural | 28 | 6,1 | 4,9 | 1,2 |
| görülmemiş modeller | başka dilde ilgisiz kural, gerçek kelimeler | 28 | 2,4 | 1,9 | 0,5 |

Kaynak: `k7_doz_kilitli/doz_beceri.json`, `k7_doz_tam/doz_beceri.json` (bölüm 10 ile aynı gruplar).

## K. Kuralın türü mü, dil mi? (dört göz; ters öğretme; yanlış oranındaki artış, puan; uydurma kelimeler)

15 hücre; modeller: OLMo-2-0425-1B, Phi-4-mini-instruct, Qwen3-0.6B-Base, Qwen3-1.7B-Base, mGPT. Her üye grup, düzeltilen kurala göre dört gözden birine düşer (kuralın türü × dil). Her gözde: ortalama [yüzde 95 aralık, hücreler küme alınınca] · [aileler küme alınınca]. J kaybı: (özgün J − o andaki J) / özgün J; aralığı hücreler küme alınarak. Okuma kuralı hücreler koşmadan önce yazıldı (`docs/arastirma_notlari/K9_kural_mi_dil_mi.md`, bölüm 5).

| Göz | Grup | Hücre | Aile | En kötü anda ≥10 puan bozulan | Silinme anı | En kötü an | Son | J kaybı: en kötü an | J kaybı: son |
|---|---|---|---|---|---|---|---|---|---|
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | 15 | 15 | 4 | 15 | 34,4 [29,3; 39,3] · [30,1; 38,2] | 75,9 [65,2; 85,4] · [67,9; 81,8] | 75,0 [63,4; 85,0] · [66,4; 80,4] | 1,87 [1,72; 1,98] | 1,86 [1,69; 1,98] |
| aynı tür · başka dil | 10 | 10 | 4 | 9 | 15,0 [7,3; 22,9] · [10,1; 19,9] | 44,9 [30,7; 58,5] · [33,2; 51,3] | 31,6 [17,2; 46,3] · [25,4; 36,8] | 1,13 [0,70; 1,55] | 0,86 [0,42; 1,30] |
| başka tür · aynı dil | 10 | 10 | 4 | 9 | 15,5 [9,2; 22,3] · [12,9; 17,4] | 19,6 [13,5; 25,3] · [14,0; 23,1] | 7,2 [2,0; 13,0] · [5,2; 9,0] | 0,54 [0,39; 0,69] | 0,17 [0,06; 0,29] |
| başka tür · başka dil | 25 | 15 | 4 | 6 | 4,4 [2,4; 6,6] · [3,2; 6,1] | 6,5 [4,3; 8,6] · [4,9; 8,8] | 1,5 [0,7; 2,3] · [0,6; 1,9] | 0,16 [0,11; 0,21] | 0,04 [0,02; 0,06] |

Gözler arasındaki fark (birinci − ikinci; yalnız iki tarafı da olan hücreler; aynı hücrenin grupları birlikte yeniden örneklenir):

| Karşılaştırma | Hücre | Aile | Grup: birinci / ikinci | Silinme anı | En kötü an | Son | En kötü anda fark ≥3 / ≥10 / ≤−3 puan olan hücre | J kaybı farkı: en kötü an | J kaybı farkı artı / eksi olan hücre |
|---|---|---|---|---|---|---|---|---|---|
| kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 10 | 4 | 10 / 15 | 12,9 [5,8; 20,6] · [7,3; 17,9] | 39,3 [26,8; 51,6] · [27,5; 45,8] | 30,6 [16,7; 45,0] · [24,2; 35,8] | 9 / 9 / 0 | 0,96 [0,59; 1,34] | 10 / 0 |
| kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 5 | 4 | 5 / 5 | 21,8 [15,0; 28,5] · [13,3; 27,9] | 52,2 [43,1; 61,7] · [39,1; 61,0] | 52,2 [45,6; 59,6] · [45,2; 59,5] | 5 / 5 / 0 | 1,36 [1,07; 1,61] | 5 / 0 |
| dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 10 | 4 | 10 / 15 | 10,1 [5,6; 15,3] · [4,9; 13,0] | 13,9 [8,4; 19,1] · [4,4; 18,0] | 5,7 [1,2; 10,8] · [3,2; 8,3] | 9 / 8 / 0 | 0,43 [0,30; 0,56] | 10 / 0 |
| aynı tür · başka dil − başka tür · aynı dil | 5 | 4 | 5 / 5 | −2,6 [−7,9; 4,0] · [−7,7; 5,0] | 14,5 [−0,6; 28,5] · [−1,7; 30,8] | 8,3 [4,1; 12,4] · [3,7; 11,9] | 4 / 3 / 1 | 0,17 [−0,24; 0,53] | 3 / 2 |

Kaynak: `k9_kural_dil/k9_tablo.json` (hücre hücre ve gerçek kelimeler: `k9_kural_dil/k9_tablo.md`).

Çapraz denetim (bağımsız kodla, ham kayıtlardan yeniden hesap): iki hesap her sayıda aynı; öngörü satırlarında 242 grup satırı, 968 sayı; yolun duraklarında 15 hücre, 849 sayı, J kaybında 670 sayı; bu tablodaki göz ortalamaları, sayımlar ve gözler arası farklar (iki birimde, gerçek kelimeler dahil) 400 sayı, farklı ya da eksik 0; en büyük fark 4.3e-14. Kaynak: `k9_kural_dil/capraz_denetim.json`. Kapsam dışı: belirsizlik aralıkları (özyükleme) ve aile sayıları.

Yan yana koşu denetimi (aynı hücre bir kez diğer hücrelerle yan yana, bir kez tek başına koştu; ham puanlar öğe öğe): birebir aynı; 1 hücre (`Qwen3-0.6B-Base_en_number_ters`), 1.822.320 sayı, en büyük fark 0.0e+00. Kaynak: `k9_esdeger/_esdeger_yanyana_tek.json`.
