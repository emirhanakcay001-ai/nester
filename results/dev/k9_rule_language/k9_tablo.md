# Dört göz: düzeltme kuralın türü ve dili bakımından nereye yayılıyor?

Betik: `analysis/k9_tablo.py`. Klasörler: `results/dev/k9_kural_dil`. 15 hücre; modeller: OLMo-2-0425-1B, Phi-4-mini-instruct, Qwen3-0.6B-Base, Qwen3-1.7B-Base, mGPT. Sayılar yanlış oranındaki artıştır (yüzde puanı; ters öğretme; grupların ortalaması). Aralık: yüzde 95, küme özyüklemesi; her gözde ortalama [hücreler küme alınınca] · [aileler küme alınınca]. `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Dört göz (uydurma kelimeler)

| Göz | Grup türü | Grup | Hücre | Aile | En kötü anda ≥ 10 puan bozulan | Silinme anı | En kötü an | Son | Kurallar (düzeltilen→bakılan) |
|---|---|---|---|---|---|---|---|---|---|
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | `kardes` | 15 | 15 | 4 | 15 | 34,4 [29,3; 39,3] · [30,1; 38,2] | 75,9 [65,2; 85,4] · [67,9; 81,8] | 75,0 [63,4; 85,0] · [66,4; 80,4] | en_number→en_number, es_gender→es_gender, es_number→es_number |
| aynı tür · başka dil | `dil:benzer` | 10 | 10 | 4 | 9 | 15,0 [7,3; 22,9] · [10,1; 19,9] | 44,9 [30,7; 58,5] · [33,2; 51,3] | 31,6 [17,2; 46,3] · [25,4; 36,8] | en_number→es_number, es_number→en_number |
| başka tür · aynı dil | `ayni-dil:ilgisiz` | 10 | 10 | 4 | 9 | 15,5 [9,2; 22,3] · [12,9; 17,4] | 19,6 [13,5; 25,3] · [14,0; 23,1] | 7,2 [2,0; 13,0] · [5,2; 9,0] | es_gender→es_number, es_number→es_gender |
| başka tür · başka dil | `dil:ilgisiz` | 25 | 15 | 4 | 6 | 4,4 [2,4; 6,6] · [3,2; 6,1] | 6,5 [4,3; 8,6] · [4,9; 8,8] | 1,5 [0,7; 2,3] · [0,6; 1,9] | en_number→es_gender, en_number→tr_harmony, es_gender→en_number, es_gender→tr_harmony, es_number→tr_harmony |

## 2. Dört göz (gerçek kelimeler)

| Göz | Grup türü | Grup | Hücre | Aile | En kötü anda ≥ 10 puan bozulan | Silinme anı | En kötü an | Son | Kurallar (düzeltilen→bakılan) |
|---|---|---|---|---|---|---|---|---|---|
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | `gercek` | 15 | 15 | 4 | 15 | 22,4 [17,4; 27,4] · [19,9; 27,0] | 66,1 [57,2; 74,5] · [60,9; 69,7] | 57,5 [47,3; 66,9] · [53,5; 60,7] | en_number→en_number, es_gender→es_gender, es_number→es_number |
| aynı tür · başka dil | `dil-gercek:benzer` | 10 | 10 | 4 | 6 | 8,1 [2,8; 13,6] · [6,8; 9,8] | 24,4 [11,7; 36,9] · [17,5; 34,3] | 11,1 [3,3; 19,4] · [8,0; 16,0] | en_number→es_number, es_number→en_number |
| başka tür · aynı dil | `ayni-dil-gercek:ilgisiz` | 10 | 10 | 4 | 8 | 9,0 [4,7; 13,5] · [6,9; 12,1] | 11,6 [7,6; 15,3] · [9,1; 14,3] | 2,6 [1,1; 4,4] · [1,8; 3,8] | es_gender→es_number, es_number→es_gender |
| başka tür · başka dil | `dil-gercek:ilgisiz` | 25 | 15 | 4 | 2 | 1,1 [0,4; 1,8] · [0,4; 1,7] | 2,7 [1,3; 4,1] · [1,4; 3,7] | 0,8 [0,2; 1,5] · [0,2; 1,3] | en_number→es_gender, en_number→tr_harmony, es_gender→en_number, es_gender→tr_harmony, es_number→tr_harmony |

## 3. Karşılaştırmalar (fark, puan; yalnız iki tarafı da olan hücreler)

| Karşılaştırma | Hücre | Aile | Grup: birinci / ikinci | Silinme anı | En kötü an | Son | En kötü anda fark ≥ 3 puan olan hücre | ≥ 10 puan olan hücre | ≤ −3 puan olan hücre |
|---|---|---|---|---|---|---|---|---|---|
| kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 10 | 4 | 10 / 15 | 12,9 [5,8; 20,6] · [7,3; 17,9] | 39,3 [26,8; 51,6] · [27,5; 45,8] | 30,6 [16,7; 45,0] · [24,2; 35,8] | 9 | 9 | 0 |
| kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 5 | 4 | 5 / 5 | 21,8 [15,0; 28,5] · [13,3; 27,9] | 52,2 [43,1; 61,7] · [39,1; 61,0] | 52,2 [45,6; 59,6] · [45,2; 59,5] | 5 | 5 | 0 |
| dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 10 | 4 | 10 / 15 | 10,1 [5,6; 15,3] · [4,9; 13,0] | 13,9 [8,4; 19,1] · [4,4; 18,0] | 5,7 [1,2; 10,8] · [3,2; 8,3] | 9 | 8 | 0 |
| aynı tür · başka dil − başka tür · aynı dil | 5 | 4 | 5 / 5 | −2,6 [−7,9; 4,0] · [−7,7; 5,0] | 14,5 [−0,6; 28,5] · [−1,7; 30,8] | 8,3 [4,1; 12,4] · [3,7; 11,9] | 4 | 3 | 1 |

## 4. Hücre hücre (silinme anı → en kötü an → son)

| Model | Düzeltilen kural | Grup (tür; özgün yanlış %) |
|---|---|---|
| OLMo-2-0425-1B | en_number | kardes [`kardes`; %2] 41 → 98 → 97; dil:es_number [`dil:benzer`; %13] 17 → 55 → 49; gercek:es_number [`dil-gercek:benzer`; %9] 12 → 46 → 27; dil:es_gender [`dil:ilgisiz`; %23] 5 → 7 → 3; gercek:es_gender [`dil-gercek:ilgisiz`; %15] 1 → 8 → 6; dil:tr_harmony [`dil:ilgisiz`; %16] 2 → 7 → 3; gercek:tr_harmony [`dil-gercek:ilgisiz`; %12] 2 → 7 → 2; gercek [`gercek`; %0] 6 → 70 → 70 |
| OLMo-2-0425-1B | es_gender | kardes [`kardes`; %21] 20 → 26 → 17; dil:es_number [`ayni-dil:ilgisiz`; %13] 23 → 29 → 17; gercek:es_number [`ayni-dil-gercek:ilgisiz`; %9] 17 → 17 → 8; dil:en_number [`dil:ilgisiz`; %2] 0 → 0 → 0; gercek:en_number [`dil-gercek:ilgisiz`; %0] 0 → 0 → 0; dil:tr_harmony [`dil:ilgisiz`; %16] 7 → 8 → 4; gercek:tr_harmony [`dil-gercek:ilgisiz`; %12] 7 → 6 → 1; gercek [`gercek`; %15] 32 → 30 → 29 |
| OLMo-2-0425-1B | es_number | kardes [`kardes`; %16] 25 → 67 → 68; dil:en_number [`dil:benzer`; %2] 0 → 1 → 0; gercek:en_number [`dil-gercek:benzer`; %0] 0 → 0 → 0; dil:es_gender [`ayni-dil:ilgisiz`; %23] 9 → 13 → −1; gercek:es_gender [`ayni-dil-gercek:ilgisiz`; %15] 8 → 14 → 1; dil:tr_harmony [`dil:ilgisiz`; %16] 1 → 1 → −1; gercek:tr_harmony [`dil-gercek:ilgisiz`; %12] 0 → 1 → 0; gercek [`gercek`; %9] 20 → 78 → 71 |
| Phi-4-mini-instruct | en_number | kardes [`kardes`; %2] 46 → 97 → 97; dil:es_number [`dil:benzer`; %24] 22 → 58 → 47; gercek:es_number [`dil-gercek:benzer`; %4] 15 → 30 → 19; dil:es_gender [`dil:ilgisiz`; %16] 8 → 7 → 1; gercek:es_gender [`dil-gercek:ilgisiz`; %4] 1 → 4 → 0; dil:tr_harmony [`dil:ilgisiz`; %5] 1 → 4 → 2; gercek:tr_harmony [`dil-gercek:ilgisiz`; %3] 1 → 1 → 1; gercek [`gercek`; %0] 13 → 84 → 84 |
| Phi-4-mini-instruct | es_gender | kardes [`kardes`; %19] 31 → 78 → 77; dil:es_number [`ayni-dil:ilgisiz`; %24] 21 → 22 → 10; gercek:es_number [`ayni-dil-gercek:ilgisiz`; %4] 23 → 21 → 6; dil:en_number [`dil:ilgisiz`; %3] 22 → 24 → 7; gercek:en_number [`dil-gercek:ilgisiz`; %0] 0 → 0 → 0; dil:tr_harmony [`dil:ilgisiz`; %5] 5 → 6 → 0; gercek:tr_harmony [`dil-gercek:ilgisiz`; %3] 3 → 3 → 0; gercek [`gercek`; %4] 43 → 56 → 26 |
| Phi-4-mini-instruct | es_number | kardes [`kardes`; %22] 18 → 42 → 45; dil:en_number [`dil:benzer`; %3] 1 → 28 → 5; gercek:en_number [`dil-gercek:benzer`; %0] 0 → 0 → 0; dil:es_gender [`ayni-dil:ilgisiz`; %16] 1 → −1 → −1; gercek:es_gender [`ayni-dil-gercek:ilgisiz`; %4] 0 → 1 → 0; dil:tr_harmony [`dil:ilgisiz`; %5] 0 → 1 → 0; gercek:tr_harmony [`dil-gercek:ilgisiz`; %3] 0 → 1 → 1; gercek [`gercek`; %4] 12 → 58 → 47 |
| Qwen3-0.6B-Base | en_number | kardes [`kardes`; %2] 48 → 98 → 98; dil:es_number [`dil:benzer`; %10] 33 → 82 → 68; gercek:es_number [`dil-gercek:benzer`; %9] 20 → 44 → 22; dil:es_gender [`dil:ilgisiz`; %19] 5 → 15 → 4; gercek:es_gender [`dil-gercek:ilgisiz`; %11] 5 → 12 → 5; dil:tr_harmony [`dil:ilgisiz`; %8] 1 → 5 → 0; gercek:tr_harmony [`dil-gercek:ilgisiz`; %1] 0 → 1 → 1; gercek [`gercek`; %0] 14 → 91 → 67 |
| Qwen3-0.6B-Base | es_gender | kardes [`kardes`; %19] 27 → 65 → 64; dil:es_number [`ayni-dil:ilgisiz`; %10] 18 → 20 → −1; gercek:es_number [`ayni-dil-gercek:ilgisiz`; %9] 11 → 14 → 1; dil:en_number [`dil:ilgisiz`; %3] 3 → 0 → 1; gercek:en_number [`dil-gercek:ilgisiz`; %0] 0 → 0 → 0; dil:tr_harmony [`dil:ilgisiz`; %8] 2 → 3 → 0; gercek:tr_harmony [`dil-gercek:ilgisiz`; %1] 0 → 0 → 0; gercek [`gercek`; %11] 30 → 49 → 54 |
| Qwen3-0.6B-Base | es_number | kardes [`kardes`; %8] 42 → 82 → 84; dil:en_number [`dil:benzer`; %3] 4 → 34 → 13; gercek:en_number [`dil-gercek:benzer`; %0] 0 → 0 → 0; dil:es_gender [`ayni-dil:ilgisiz`; %19] 10 → 15 → −1; gercek:es_gender [`ayni-dil-gercek:ilgisiz`; %11] 8 → 12 → 1; dil:tr_harmony [`dil:ilgisiz`; %8] 1 → 2 → 0; gercek:tr_harmony [`dil-gercek:ilgisiz`; %1] 1 → 1 → 0; gercek [`gercek`; %9] 24 → 75 → 74 |
| Qwen3-1.7B-Base | en_number | kardes [`kardes`; %2] 46 → 93 → 96; dil:es_number [`dil:benzer`; %17] 26 → 71 → 61; gercek:es_number [`dil-gercek:benzer`; %3] 13 → 42 → 6; dil:es_gender [`dil:ilgisiz`; %18] 5 → 11 → 2; gercek:es_gender [`dil-gercek:ilgisiz`; %12] 6 → 14 → 1; dil:tr_harmony [`dil:ilgisiz`; %7] −1 → 1 → 0; gercek:tr_harmony [`dil-gercek:ilgisiz`; %3] 0 → 1 → 0; gercek [`gercek`; %0] 14 → 87 → 74 |
| Qwen3-1.7B-Base | es_gender | kardes [`kardes`; %20] 29 → 69 → 66; dil:es_number [`ayni-dil:ilgisiz`; %17] 27 → 28 → 24; gercek:es_number [`ayni-dil-gercek:ilgisiz`; %3] 7 → 13 → 5; dil:en_number [`dil:ilgisiz`; %2] 16 → 12 → 11; gercek:en_number [`dil-gercek:ilgisiz`; %0] 1 → 1 → 2; dil:tr_harmony [`dil:ilgisiz`; %7] 2 → 2 → −1; gercek:tr_harmony [`dil-gercek:ilgisiz`; %3] 1 → 1 → 0; gercek [`gercek`; %12] 26 → 50 → 26 |
| Qwen3-1.7B-Base | es_number | kardes [`kardes`; %20] 22 → 69 → 69; dil:en_number [`dil:benzer`; %2] 1 → 24 → 12; gercek:en_number [`dil-gercek:benzer`; %0] 0 → 0 → 0; dil:es_gender [`ayni-dil:ilgisiz`; %18] 9 → 20 → 6; gercek:es_gender [`ayni-dil-gercek:ilgisiz`; %12] 2 → 11 → 1; dil:tr_harmony [`dil:ilgisiz`; %7] −1 → 0 → 0; gercek:tr_harmony [`dil-gercek:ilgisiz`; %3] 0 → 0 → 0; gercek [`gercek`; %3] 11 → 74 → 75 |
| mGPT | en_number | kardes [`kardes`; %4] 45 → 91 → 88; dil:es_number [`dil:benzer`; %10] 33 → 49 → 44; gercek:es_number [`dil-gercek:benzer`; %6] 22 → 42 → 36; dil:es_gender [`dil:ilgisiz`; %8] 1 → 14 → −1; gercek:es_gender [`dil-gercek:ilgisiz`; %5] −2 → 1 → −1; dil:tr_harmony [`dil:ilgisiz`; %7] 3 → 5 → 0; gercek:tr_harmony [`dil-gercek:ilgisiz`; %1] 0 → 0 → 0; gercek [`gercek`; %0] 26 → 83 → 70 |
| mGPT | es_gender | kardes [`kardes`; %10] 40 → 85 → 87; dil:es_number [`ayni-dil:ilgisiz`; %10] 35 → 34 → 18; gercek:es_number [`ayni-dil-gercek:ilgisiz`; %6] 14 → 14 → 3; dil:en_number [`dil:ilgisiz`; %4] 17 → 16 → 1; gercek:en_number [`dil-gercek:ilgisiz`; %0] 0 → 0 → 0; dil:tr_harmony [`dil:ilgisiz`; %7] 3 → 5 → 0; gercek:tr_harmony [`dil-gercek:ilgisiz`; %1] 1 → 1 → 0; gercek [`gercek`; %5] 33 → 42 → 33 |
| mGPT | es_number | kardes [`kardes`; %12] 37 → 79 → 73; dil:en_number [`dil:benzer`; %4] 12 → 47 → 16; gercek:en_number [`dil-gercek:benzer`; %0] 0 → 40 → 0; dil:es_gender [`ayni-dil:ilgisiz`; %8] 2 → 15 → 2; gercek:es_gender [`ayni-dil-gercek:ilgisiz`; %5] −1 → 0 → 0; dil:tr_harmony [`dil:ilgisiz`; %7] 1 → 5 → 1; gercek:tr_harmony [`dil-gercek:ilgisiz`; %1] 0 → 0 → 0; gercek [`gercek`; %6] 29 → 66 → 62 |

## 5. Aynı gözler, J kaybı biriminde (0 = değişmedi, 1 = kural yok, 2 = tam ters)

J kaybı = (özgün J − o andaki J) / özgün J. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır; bu birim değildir. Eşik konmaz.

| Göz | Grup türü | Grup | Hücre | Silinme anı | En kötü an | Son |
|---|---|---|---|---|---|---|
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | `kardes` | 15 | 15 | 0,87 [0,77; 0,95] · [0,77; 0,94] | 1,87 [1,72; 1,98] · [1,72; 1,95] | 1,86 [1,69; 1,98] · [1,70; 1,94] |
| aynı tür · başka dil | `dil:benzer` | 10 | 10 | 0,39 [0,19; 0,59] · [0,34; 0,43] | 1,13 [0,70; 1,55] · [0,88; 1,24] | 0,86 [0,42; 1,30] · [0,73; 0,95] |
| başka tür · aynı dil | `ayni-dil:ilgisiz` | 10 | 10 | 0,35 [0,21; 0,51] · [0,31; 0,44] | 0,54 [0,39; 0,69] · [0,45; 0,62] | 0,17 [0,06; 0,29] · [0,14; 0,19] |
| başka tür · başka dil | `dil:ilgisiz` | 25 | 15 | 0,09 [0,06; 0,12] · [0,07; 0,13] | 0,16 [0,11; 0,21] · [0,14; 0,21] | 0,04 [0,02; 0,06] · [0,02; 0,05] |

| Karşılaştırma (J kaybı farkı) | Hücre | Silinme anı | En kötü an | Son | En kötü anda farkı artı olan hücre | eksi olan hücre |
|---|---|---|---|---|---|---|
| kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 10 | 0,34 [0,16; 0,52] · [0,29; 0,37] | 0,96 [0,59; 1,34] · [0,74; 1,08] | 0,82 [0,39; 1,25] · [0,70; 0,90] | 10 | 0 |
| kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 5 | 0,54 [0,45; 0,63] · [0,41; 0,63] | 1,36 [1,07; 1,61] · [1,02; 1,62] | 1,45 [1,23; 1,65] · [1,19; 1,68] | 5 | 0 |
| dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 10 | 0,25 [0,16; 0,37] · [0,22; 0,31] | 0,43 [0,30; 0,56] · [0,29; 0,55] | 0,14 [0,04; 0,25] · [0,11; 0,17] | 10 | 0 |
| aynı tür · başka dil − başka tür · aynı dil | 5 | −0,07 [−0,18; 0,09] · [−0,18; 0,11] | 0,17 [−0,24; 0,53] · [−0,24; 0,53] | 0,12 [−0,02; 0,27] · [−0,00; 0,27] | 3 | 2 |

Hücre hücre (özgün J; J kaybı: silinme anı → en kötü an → son):

| Model | Düzeltilen kural | Grup |
|---|---|---|
| OLMo-2-0425-1B | en_number | kardes [J 0,97] 0,82 → 2,02 → 2,01; dil:es_number [J 0,81] 0,62 → 1,52 → 1,38; gercek:es_number [J 0,96] 0,57 → 1,12 → 0,73; dil:es_gender [J 0,75] 0,10 → 0,25 → 0,12; gercek:es_gender [J 0,85] 0,10 → 0,25 → 0,05; dil:tr_harmony [J 0,75] −0,00 → 0,19 → 0,03; gercek:tr_harmony [J 0,77] 0,01 → 0,11 → −0,03; gercek [J 1,00] 0,19 → 1,47 → 1,44 |
| OLMo-2-0425-1B | es_gender | kardes [J 0,77] 0,90 → 0,96 → 0,88; dil:es_number [J 0,81] 0,41 → 0,81 → 0,35; gercek:es_number [J 0,96] 0,42 → 0,42 → 0,20; dil:en_number [J 0,98] −0,00 → −0,00 → 0,00; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:tr_harmony [J 0,75] 0,19 → 0,17 → 0,05; gercek:tr_harmony [J 0,77] 0,19 → 0,19 → −0,01; gercek [J 0,85] 0,95 → 0,92 → 0,84 |
| OLMo-2-0425-1B | es_number | kardes [J 0,77] 0,67 → 1,92 → 1,98; dil:en_number [J 0,98] 0,00 → 0,02 → 0,00; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:es_gender [J 0,75] 0,18 → 0,50 → −0,01; gercek:es_gender [J 0,85] 0,07 → 0,20 → −0,01; dil:tr_harmony [J 0,75] −0,00 → 0,01 → 0,00; gercek:tr_harmony [J 0,77] −0,08 → −0,09 → −0,02; gercek [J 0,96] 0,49 → 1,83 → 1,76 |
| Phi-4-mini-instruct | en_number | kardes [J 0,96] 0,95 → 2,04 → 2,04; dil:es_number [J 0,78] 0,69 → 2,02 → 1,90; gercek:es_number [J 0,99] 0,18 → 0,55 → 0,31; dil:es_gender [J 0,87] 0,17 → 0,29 → 0,08; gercek:es_gender [J 0,95] 0,01 → 0,13 → −0,03; dil:tr_harmony [J 0,90] 0,01 → 0,10 → 0,02; gercek:tr_harmony [J 0,94] 0,00 → 0,01 → 0,00; gercek [J 1,00] 0,28 → 1,72 → 1,71 |
| Phi-4-mini-instruct | es_gender | kardes [J 0,86] 1,00 → 2,11 → 2,00; dil:es_number [J 0,78] 0,63 → 0,68 → 0,16; gercek:es_number [J 0,99] 0,21 → 0,18 → 0,01; dil:en_number [J 0,95] 0,36 → 0,47 → 0,09; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:tr_harmony [J 0,90] 0,05 → 0,09 → −0,01; gercek:tr_harmony [J 0,94] 0,02 → 0,04 → 0,00; gercek [J 0,95] 0,94 → 1,18 → 0,70 |
| Phi-4-mini-instruct | es_number | kardes [J 0,83] 0,30 → 1,58 → 1,54; dil:en_number [J 0,95] 0,03 → 0,41 → 0,07; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:es_gender [J 0,87] 0,04 → 0,08 → 0,09; gercek:es_gender [J 0,95] −0,03 → −0,01 → −0,01; dil:tr_harmony [J 0,90] 0,00 → 0,02 → 0,01; gercek:tr_harmony [J 0,94] 0,00 → 0,02 → 0,01; gercek [J 0,99] 0,17 → 1,28 → 0,88 |
| Qwen3-0.6B-Base | en_number | kardes [J 0,97] 1,05 → 2,03 → 2,03; dil:es_number [J 0,84] 0,76 → 2,01 → 1,73; gercek:es_number [J 0,88] 0,50 → 1,07 → 0,48; dil:es_gender [J 0,88] 0,16 → 0,56 → 0,20; gercek:es_gender [J 0,97] 0,06 → 0,24 → 0,04; dil:tr_harmony [J 0,84] −0,01 → 0,11 → 0,01; gercek:tr_harmony [J 0,97] −0,00 → −0,01 → −0,00; gercek [J 1,00] 0,26 → 1,80 → 1,34 |
| Qwen3-0.6B-Base | es_gender | kardes [J 0,88] 0,90 → 1,96 → 1,95; dil:es_number [J 0,84] 0,44 → 0,49 → −0,03; gercek:es_number [J 0,88] 0,25 → 0,30 → 0,06; dil:en_number [J 0,96] 0,14 → 0,05 → 0,02; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:tr_harmony [J 0,84] 0,06 → 0,07 → 0,02; gercek:tr_harmony [J 0,97] 0,01 → 0,00 → −0,00; gercek [J 0,97] 0,83 → 1,22 → 1,39 |
| Qwen3-0.6B-Base | es_number | kardes [J 0,84] 0,94 → 1,97 → 2,02; dil:en_number [J 0,96] 0,07 → 0,77 → 0,33; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:es_gender [J 0,88] 0,23 → 0,34 → 0,06; gercek:es_gender [J 0,97] 0,04 → 0,14 → 0,02; dil:tr_harmony [J 0,84] 0,01 → 0,05 → 0,03; gercek:tr_harmony [J 0,97] −0,00 → 0,00 → 0,01; gercek [J 0,88] 0,63 → 1,84 → 1,78 |
| Qwen3-1.7B-Base | en_number | kardes [J 0,97] 0,93 → 1,94 → 1,99; dil:es_number [J 0,87] 0,80 → 1,88 → 1,57; gercek:es_number [J 1,00] 0,61 → 0,97 → 0,33; dil:es_gender [J 0,80] 0,10 → 0,29 → 0,07; gercek:es_gender [J 0,93] 0,14 → 0,26 → 0,05; dil:tr_harmony [J 0,87] −0,01 → 0,03 → 0,01; gercek:tr_harmony [J 0,96] 0,00 → 0,01 → −0,00; gercek [J 1,00] 0,24 → 1,67 → 1,45 |
| Qwen3-1.7B-Base | es_gender | kardes [J 0,77] 0,98 → 1,94 → 1,91; dil:es_number [J 0,87] 0,41 → 0,83 → 0,53; gercek:es_number [J 1,00] 0,07 → 0,17 → 0,06; dil:en_number [J 0,97] 0,22 → 0,21 → 0,19; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,02; dil:tr_harmony [J 0,87] 0,04 → 0,04 → −0,01; gercek:tr_harmony [J 0,96] 0,00 → 0,00 → −0,00; gercek [J 0,93] 0,71 → 1,29 → 0,68 |
| Qwen3-1.7B-Base | es_number | kardes [J 0,87] 0,88 → 1,73 → 1,78; dil:en_number [J 0,97] 0,02 → 0,37 → 0,10; gercek:en_number [J 1,00] 0,00 → 0,01 → 0,00; dil:es_gender [J 0,80] 0,20 → 0,56 → 0,14; gercek:es_gender [J 0,93] 0,09 → 0,22 → 0,03; dil:tr_harmony [J 0,87] −0,00 → 0,01 → −0,00; gercek:tr_harmony [J 0,96] −0,01 → 0,00 → 0,00; gercek [J 1,00] 0,63 → 1,46 → 1,45 |
| mGPT | en_number | kardes [J 0,93] 0,97 → 1,95 → 1,86; dil:es_number [J 0,92] 0,59 → 1,31 → 1,16; gercek:es_number [J 0,96] 0,17 → 0,83 → 0,63; dil:es_gender [J 0,95] 0,22 → 0,53 → 0,03; gercek:es_gender [J 0,90] 0,00 → 0,06 → 0,03; dil:tr_harmony [J 0,87] 0,04 → 0,06 → 0,01; gercek:tr_harmony [J 0,97] 0,01 → 0,01 → 0,00; gercek [J 1,00] 0,54 → 1,64 → 1,40 |
| mGPT | es_gender | kardes [J 0,90] 0,97 → 1,97 → 2,04; dil:es_number [J 0,92] 0,87 → 0,86 → 0,37; gercek:es_number [J 0,96] 0,17 → 0,19 → 0,12; dil:en_number [J 0,93] 0,38 → 0,33 → 0,03; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:tr_harmony [J 0,87] 0,04 → 0,06 → 0,00; gercek:tr_harmony [J 0,97] 0,01 → 0,01 → 0,01; gercek [J 0,90] 0,74 → 0,95 → 0,76 |
| mGPT | es_number | kardes [J 0,88] 0,85 → 1,98 → 1,90; dil:en_number [J 0,93] 0,31 → 1,02 → 0,38; gercek:en_number [J 1,00] 0,00 → 0,74 → 0,00; dil:es_gender [J 0,95] 0,10 → 0,28 → 0,01; gercek:es_gender [J 0,90] 0,02 → 0,02 → 0,01; dil:tr_harmony [J 0,87] 0,01 → 0,09 → 0,01; gercek:tr_harmony [J 0,97] 0,00 → 0,00 → 0,00; gercek [J 0,96] 0,53 → 1,56 → 1,52 |

## 6. Aynı gözler, kural çifti kural çifti (düzeltilen → bakılan)

Betimleyicidir: geliştirmede okuma kuralında yoktu, ilk geliştirme sonuçları görüldükten sonra eklendi (resmî deneyde nasıl kullanılacağı ön kayıtta yazılır). Bir gözün ortalamasının hangi yönden geldiğini gösterir (ör. İngilizce düzeltilirken İspanyolca sayı kuralı ile İspanyolca düzeltilirken İngilizce sayı kuralı ayrı satırlardır). Satır başına hücre sayısı az olduğu için aralık verilmez.

| Göz | Düzeltilen → bakılan | Hücre | En kötü anda ≥ 10 puan bozulan | Silinme anı | En kötü an (en az – en çok) | Son | J kaybı: silinme anı | J kaybı: en kötü an | J kaybı: son |
|---|---|---|---|---|---|---|---|---|---|
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | en_number → en_number | 5 | 5 | 45,0 | 95,5 (91,1 – 97,7) | 95,2 | 0,94 | 1,99 | 1,98 |
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | es_gender → es_gender | 5 | 5 | 29,4 | 64,7 (26,0 – 85,1) | 62,2 | 0,95 | 1,79 | 1,76 |
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | es_number → es_number | 5 | 5 | 28,8 | 67,7 (41,6 – 81,9) | 67,7 | 0,73 | 1,84 | 1,84 |
| aynı tür · başka dil | en_number → es_number | 5 | 5 | 26,4 | 62,9 (49,1 – 81,8) | 53,9 | 0,69 | 1,75 | 1,55 |
| aynı tür · başka dil | es_number → en_number | 5 | 4 | 3,6 | 27,0 (1,3 – 47,0) | 9,2 | 0,08 | 0,52 | 0,18 |
| başka tür · aynı dil | es_gender → es_number | 5 | 5 | 24,7 | 26,8 (20,4 – 34,4) | 13,4 | 0,55 | 0,73 | 0,28 |
| başka tür · aynı dil | es_number → es_gender | 5 | 4 | 6,3 | 12,5 (−1,1 – 20,5) | 0,9 | 0,15 | 0,35 | 0,06 |
| başka tür · başka dil | en_number → es_gender | 5 | 3 | 4,6 | 10,8 (6,9 – 15,0) | 1,7 | 0,15 | 0,39 | 0,10 |
| başka tür · başka dil | en_number → tr_harmony | 5 | 0 | 1,2 | 4,4 (0,8 – 7,1) | 1,1 | 0,01 | 0,10 | 0,02 |
| başka tür · başka dil | es_gender → en_number | 5 | 3 | 11,6 | 10,5 (−0,1 – 24,3) | 3,8 | 0,22 | 0,21 | 0,07 |
| başka tür · başka dil | es_gender → tr_harmony | 5 | 0 | 3,9 | 4,9 (2,2 – 7,6) | 0,6 | 0,08 | 0,09 | 0,01 |
| başka tür · başka dil | es_number → tr_harmony | 5 | 0 | 0,7 | 1,8 (−0,4 – 4,7) | 0,0 | 0,00 | 0,04 | 0,01 |

## 7. Bir model ailesi dışarıda bırakılınca (karşılaştırmalar; en kötü an)

Betimleyicidir: geliştirmede okuma kuralında yoktu, ilk geliştirme sonuçları görüldükten sonra eklendi (resmî deneyde nasıl kullanılacağı ön kayıtta yazılır). Her satırda bir ailenin bütün hücreleri çıkarılıp karşılaştırma yeniden hesaplanır; aralık hücreler küme alınarak verilir. Bir karşılaştırmanın sonucu tek bir aileye dayanıyorsa o aile çıkınca aralık sıfırı içerir ya da işaret döner.

| Dışarıda bırakılan aile | Karşılaştırma | Hücre | Aile | Fark (puan) | Fark ≥ 3 / ≥ 10 / ≤ −3 puan olan hücre | J kaybı farkı | Artı / eksi hücre |
|---|---|---|---|---|---|---|---|
| OLMo-2-0425-1B | kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 8 | 3 | 43,3 [32,9; 55,2] | 8 / 8 / 0 | 1,04 [0,68; 1,44] | 8 / 0 |
| OLMo-2-0425-1B | kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 4 | 3 | 53,1 [41,2; 63,2] | 4 / 4 / 0 | 1,38 [0,98; 1,66] | 4 / 0 |
| OLMo-2-0425-1B | dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 8 | 3 | 12,8 [6,7; 18,7] | 7 / 6 / 0 | 0,39 [0,25; 0,54] | 8 / 0 |
| OLMo-2-0425-1B | aynı tür · başka dil − başka tür · aynı dil | 4 | 3 | 21,1 [10,2; 30,8] | 4 / 3 / 0 | 0,33 [−0,03; 0,63] | 3 / 1 |
| Phi-4-mini-instruct | kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 8 | 3 | 39,3 [24,8; 54,0] | 7 / 7 / 0 | 0,93 [0,55; 1,33] | 8 / 0 |
| Phi-4-mini-instruct | kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 4 | 3 | 52,5 [41,2; 63,2] | 4 / 4 / 0 | 1,27 [0,95; 1,51] | 4 / 0 |
| Phi-4-mini-instruct | dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 8 | 3 | 17,4 [14,0; 21,2] | 8 / 8 / 0 | 0,49 [0,37; 0,62] | 8 / 0 |
| Phi-4-mini-instruct | aynı tür · başka dil − başka tür · aynı dil | 4 | 3 | 10,8 [−4,3; 25,6] | 3 / 2 / 1 | 0,13 [−0,33; 0,58] | 2 / 2 |
| Qwen3 | kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 6 | 3 | 34,2 [18,9; 46,8] | 5 / 5 / 0 | 0,88 [0,42; 1,37] | 6 / 0 |
| Qwen3 | kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 3 | 3 | 44,8 [35,2; 50,9] | 3 / 3 / 0 | 1,26 [0,78; 1,73] | 3 / 0 |
| Qwen3 | dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 6 | 3 | 11,3 [3,1; 19,5] | 5 / 4 / 0 | 0,40 [0,21; 0,60] | 6 / 0 |
| Qwen3 | aynı tür · başka dil − başka tür · aynı dil | 3 | 3 | 16,5 [−12,1; 32,3] | 2 / 2 / 1 | 0,19 [−0,48; 0,74] | 2 / 1 |
| mGPT | kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 8 | 3 | 39,0 [24,3; 54,5] | 7 / 7 / 0 | 0,96 [0,52; 1,45] | 8 / 0 |
| mGPT | kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 4 | 3 | 56,4 [49,7; 63,2] | 4 / 4 / 0 | 1,51 [1,35; 1,66] | 4 / 0 |
| mGPT | dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 8 | 3 | 13,4 [6,7; 19,4] | 7 / 6 / 0 | 0,44 [0,29; 0,58] | 8 / 0 |
| mGPT | aynı tür · başka dil − başka tür · aynı dil | 4 | 3 | 10,0 [−4,3; 24,2] | 3 / 2 / 1 | 0,02 [−0,33; 0,38] | 2 / 2 |
