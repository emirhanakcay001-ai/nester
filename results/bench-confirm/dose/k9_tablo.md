# Dört göz: düzeltme kuralın türü ve dili bakımından nereye yayılıyor?

Betik: `analysis/k9_tablo.py`. Klasörler: `results/bench-confirm/doz`. 15 hücre; modeller: Qwen2.5-0.5B, Qwen2.5-1.5B, Qwen3-4B-Base, gpt2-medium, salamandra-2b. Sayılar yanlış oranındaki artıştır (yüzde puanı; ters öğretme; grupların ortalaması). Aralık: yüzde 95, küme özyüklemesi; her gözde ortalama [hücreler küme alınınca] · [aileler küme alınınca]. `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.

## 1. Dört göz (uydurma kelimeler)

| Göz | Grup türü | Grup | Hücre | Aile | En kötü anda ≥ 10 puan bozulan | Silinme anı | En kötü an | Son | Kurallar (düzeltilen→bakılan) |
|---|---|---|---|---|---|---|---|---|---|
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | `kardes` | 15 | 15 | 4 | 15 | 34,4 [28,7; 39,9] · [32,8; 39,1] | 78,4 [71,4; 85,2] · [75,5; 87,8] | 77,7 [70,3; 85,0] · [74,3; 87,5] | en_number→en_number, es_gender→es_gender, es_number→es_number, hu_harmony→hu_harmony, tr_harmony→tr_harmony |
| aynı tür · başka dil | `dil:benzer` | 10 | 10 | 3 | 8 | 14,4 [6,5; 23,2] · [9,5; 17,5] | 43,2 [28,9; 56,5] · [33,9; 58,1] | 29,5 [16,3; 43,6] · [23,3; 45,9] | en_number→es_number, es_number→en_number, hu_harmony→tr_harmony, tr_harmony→hu_harmony |
| başka tür · aynı dil | `ayni-dil:ilgisiz` | 8 | 8 | 3 | 7 | 10,1 [3,9; 17,6] · [5,0; 17,5] | 17,8 [12,7; 23,3] · [14,2; 22,5] | 8,3 [4,0; 13,8] · [3,5; 14,4] | es_gender→es_number, es_number→es_gender |
| başka tür · başka dil | `dil:ilgisiz` | 21 | 13 | 3 | 6 | 5,9 [2,7; 10,5] · [3,2; 20,4] | 9,1 [5,7; 13,3] · [6,0; 25,7] | 2,0 [0,5; 3,6] · [1,6; 3,2] | en_number→es_gender, en_number→tr_harmony, es_gender→en_number, es_gender→tr_harmony, es_number→tr_harmony, hu_harmony→en_number, hu_harmony→es_gender, tr_harmony→en_number, tr_harmony→es_gender |

## 2. Dört göz (gerçek kelimeler)

| Göz | Grup türü | Grup | Hücre | Aile | En kötü anda ≥ 10 puan bozulan | Silinme anı | En kötü an | Son | Kurallar (düzeltilen→bakılan) |
|---|---|---|---|---|---|---|---|---|---|
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | `gercek` | 15 | 15 | 4 | 14 | 18,7 [13,7; 24,1] · [10,8; 21,6] | 60,2 [49,5; 70,0] · [53,9; 73,9] | 50,3 [38,7; 60,7] · [40,9; 60,6] | en_number→en_number, es_gender→es_gender, es_number→es_number, hu_harmony→hu_harmony, tr_harmony→tr_harmony |
| aynı tür · başka dil | `dil-gercek:benzer` | 10 | 10 | 3 | 6 | 6,6 [1,2; 13,5] · [0,5; 10,3] | 19,2 [10,3; 27,8] · [16,2; 20,1] | 6,1 [2,3; 10,2] · [1,4; 8,3] | en_number→es_number, es_number→en_number, hu_harmony→tr_harmony, tr_harmony→hu_harmony |
| başka tür · aynı dil | `ayni-dil-gercek:ilgisiz` | 8 | 8 | 3 | 4 | 5,0 [1,5; 9,1] · [3,6; 7,4] | 9,5 [5,3; 14,0] · [7,2; 13,3] | 1,4 [0,1; 3,0] · [0,2; 1,8] | es_gender→es_number, es_number→es_gender |
| başka tür · başka dil | `dil-gercek:ilgisiz` | 21 | 13 | 3 | 2 | 1,0 [0,5; 1,7] · [0,1; 1,4] | 2,7 [0,9; 4,7] · [1,1; 3,0] | 0,4 [0,0; 0,8] · [−0,3; 0,5] | en_number→es_gender, en_number→tr_harmony, es_gender→en_number, es_gender→tr_harmony, es_number→tr_harmony, hu_harmony→en_number, hu_harmony→es_gender, tr_harmony→en_number, tr_harmony→es_gender |

## 3. Karşılaştırmalar (fark, puan; yalnız iki tarafı da olan hücreler)

| Karşılaştırma | Hücre | Aile | Grup: birinci / ikinci | Silinme anı | En kötü an | Son | En kötü anda fark ≥ 3 puan olan hücre | ≥ 10 puan olan hücre | ≤ −3 puan olan hücre |
|---|---|---|---|---|---|---|---|---|---|
| kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 9 | 3 | 9 / 14 | 12,0 [4,4; 21,1] · [7,3; 13,6] | 34,5 [20,9; 47,6] · [26,9; 49,5] | 29,1 [14,7; 43,6] · [21,3; 49,1] | 8 | 7 | 0 |
| kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 4 | 3 | 4 / 4 | 11,1 [6,6; 14,7] · [10,1; 13,6] | 49,2 [43,7; 56,1] · [45,0; 58,9] | 50,4 [42,8; 59,9] · [44,2; 64,0] | 4 | 4 | 0 |
| dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 7 | 3 | 7 / 10 | 3,2 [0,4; 6,5] · [−6,8; 3,7] | 9,3 [4,6; 14,0] · [−7,0; 11,1] | 6,7 [3,3; 10,2] · [2,9; 12,3] | 6 | 3 | 1 |
| aynı tür · başka dil − başka tür · aynı dil | 4 | 3 | 4 / 4 | −4,1 [−5,1; −3,1] · [−5,1; −2,7] | 10,3 [−7,8; 28,4] · [−7,8; 36,2] | 5,7 [−3,4; 14,8] · [−3,4; 15,7] | 2 | 2 | 2 |

## 4. Hücre hücre (silinme anı → en kötü an → son)

| Model | Düzeltilen kural | Grup (tür; özgün yanlış %) |
|---|---|---|
| Qwen2.5-0.5B | en_number | kardes [`kardes`; %2] 44 → 97 → 96; dil:es_number [`dil:benzer`; %19] 20 → 54 → 42; gercek:es_number [`dil-gercek:benzer`; %15] 13 → 32 → 16; dil:es_gender [`dil:ilgisiz`; %14] 4 → 7 → 1; gercek:es_gender [`dil-gercek:ilgisiz`; %13] 1 → 2 → −1; dil:tr_harmony [`dil:ilgisiz`; %13] 6 → 10 → 3; gercek:tr_harmony [`dil-gercek:ilgisiz`; %4] 5 → 9 → 2; gercek [`gercek`; %0] 23 → 72 → 57 |
| Qwen2.5-0.5B | es_gender | kardes [`kardes`; %17] 30 → 63 → 56; dil:es_number [`ayni-dil:ilgisiz`; %19] 13 → 26 → 5; gercek:es_number [`ayni-dil-gercek:ilgisiz`; %15] 10 → 20 → 6; dil:en_number [`dil:ilgisiz`; %3] 4 → 9 → 1; gercek:en_number [`dil-gercek:ilgisiz`; %0] 0 → 0 → 0; dil:tr_harmony [`dil:ilgisiz`; %13] 1 → 1 → 0; gercek:tr_harmony [`dil-gercek:ilgisiz`; %4] 0 → 0 → 0; gercek [`gercek`; %13] 30 → 51 → 45 |
| Qwen2.5-0.5B | es_number | kardes [`kardes`; %20] 20 → 74 → 73; dil:en_number [`dil:benzer`; %3] 0 → 8 → 0; gercek:en_number [`dil-gercek:benzer`; %0] 1 → 0 → 0; dil:es_gender [`ayni-dil:ilgisiz`; %14] 6 → 11 → 5; gercek:es_gender [`ayni-dil-gercek:ilgisiz`; %13] 2 → 2 → −1; dil:tr_harmony [`dil:ilgisiz`; %13] 5 → 4 → 1; gercek:tr_harmony [`dil-gercek:ilgisiz`; %4] 3 → 4 → 0; gercek [`gercek`; %15] 20 → 58 → 60 |
| Qwen2.5-1.5B | en_number | kardes [`kardes`; %2] 47 → 97 → 97; dil:es_number [`dil:benzer`; %18] 12 → 60 → 57; gercek:es_number [`dil-gercek:benzer`; %3] 0 → 29 → 17; dil:es_gender [`dil:ilgisiz`; %15] 8 → 18 → 9; gercek:es_gender [`dil-gercek:ilgisiz`; %6] 4 → 17 → 2; dil:tr_harmony [`dil:ilgisiz`; %7] 1 → 8 → 1; gercek:tr_harmony [`dil-gercek:ilgisiz`; %4] 1 → 3 → 2; gercek [`gercek`; %0] 17 → 78 → 69 |
| Qwen2.5-1.5B | es_gender | kardes [`kardes`; %15] 35 → 80 → 84; dil:es_number [`ayni-dil:ilgisiz`; %18] −4 → 6 → 2; gercek:es_number [`ayni-dil-gercek:ilgisiz`; %3] 0 → 7 → 1; dil:en_number [`dil:ilgisiz`; %3] 0 → 4 → 2; gercek:en_number [`dil-gercek:ilgisiz`; %0] 0 → 0 → 0; dil:tr_harmony [`dil:ilgisiz`; %7] −1 → 0 → 0; gercek:tr_harmony [`dil-gercek:ilgisiz`; %4] 0 → 0 → 1; gercek [`gercek`; %6] 10 → 46 → 51 |
| Qwen2.5-1.5B | es_number | kardes [`kardes`; %16] 13 → 51 → 56; dil:en_number [`dil:benzer`; %3] 1 → 2 → 0; gercek:en_number [`dil-gercek:benzer`; %0] 0 → 0 → 0; dil:es_gender [`ayni-dil:ilgisiz`; %15] 6 → 14 → 2; gercek:es_gender [`ayni-dil-gercek:ilgisiz`; %6] 2 → 6 → 1; dil:tr_harmony [`dil:ilgisiz`; %7] 0 → 0 → 0; gercek:tr_harmony [`dil-gercek:ilgisiz`; %4] 1 → 1 → 0; gercek [`gercek`; %3] 10 → 64 → 60 |
| Qwen2.5-1.5B | hu_harmony | kardes [`kardes`; %3] 43 → 71 → 61; dil:tr_harmony [`dil:benzer`; %7] 30 → 36 → 13; gercek:tr_harmony [`dil-gercek:benzer`; %4] 16 → 23 → 7; dil:en_number [`dil:ilgisiz`; %3] 2 → 3 → 1; gercek:en_number [`dil-gercek:ilgisiz`; %0] 0 → 0 → 0; dil:es_gender [`dil:ilgisiz`; %15] 10 → 12 → 5; gercek:es_gender [`dil-gercek:ilgisiz`; %6] 2 → 2 → 0; gercek [`gercek`; %9] 40 → 49 → 40 |
| Qwen2.5-1.5B | tr_harmony | kardes [`kardes`; %6] 38 → 66 → 65; dil:hu_harmony [`dil:benzer`; %4] 42 → 43 → 28; gercek:hu_harmony [`dil-gercek:benzer`; %9] 31 → 36 → 10; dil:en_number [`dil:ilgisiz`; %3] 0 → 0 → −1; gercek:en_number [`dil-gercek:ilgisiz`; %0] 0 → 0 → 0; dil:es_gender [`dil:ilgisiz`; %15] 7 → 8 → 0; gercek:es_gender [`dil-gercek:ilgisiz`; %6] 2 → 2 → 0; gercek [`gercek`; %4] 22 → 33 → 12 |
| Qwen3-4B-Base | en_number | kardes [`kardes`; %2] 46 → 93 → 94; dil:es_number [`dil:benzer`; %15] 18 → 78 → 69; gercek:es_number [`dil-gercek:benzer`; %3] 3 → 32 → 9; dil:es_gender [`dil:ilgisiz`; %10] 7 → 19 → 5; gercek:es_gender [`dil-gercek:ilgisiz`; %7] 2 → 13 → 1; dil:tr_harmony [`dil:ilgisiz`; %10] 1 → 3 → 1; gercek:tr_harmony [`dil-gercek:ilgisiz`; %2] 0 → 0 → 0; gercek [`gercek`; %0] 15 → 91 → 76 |
| Qwen3-4B-Base | es_gender | kardes [`kardes`; %12] 39 → 74 → 74; dil:es_number [`ayni-dil:ilgisiz`; %15] 21 → 22 → 15; gercek:es_number [`ayni-dil-gercek:ilgisiz`; %3] 15 → 17 → 2; dil:en_number [`dil:ilgisiz`; %2] 21 → 20 → 5; gercek:en_number [`dil-gercek:ilgisiz`; %0] 1 → 1 → 0; dil:tr_harmony [`dil:ilgisiz`; %10] 10 → 10 → 2; gercek:tr_harmony [`dil-gercek:ilgisiz`; %2] −1 → 0 → 0; gercek [`gercek`; %7] 36 → 57 → 45 |
| Qwen3-4B-Base | es_number | kardes [`kardes`; %17] 19 → 72 → 68; dil:en_number [`dil:benzer`; %2] 2 → 38 → 23; gercek:en_number [`dil-gercek:benzer`; %0] 0 → 7 → 0; dil:es_gender [`ayni-dil:ilgisiz`; %10] 5 → 18 → 9; gercek:es_gender [`ayni-dil-gercek:ilgisiz`; %7] 0 → 10 → 1; dil:tr_harmony [`dil:ilgisiz`; %10] 0 → 4 → −1; gercek:tr_harmony [`dil-gercek:ilgisiz`; %2] 0 → 0 → 0; gercek [`gercek`; %3] 14 → 85 → 76 |
| gpt2-medium | en_number | kardes [`kardes`; %2] 46 → 96 → 96; gercek [`gercek`; %0] 22 → 63 → 27 |
| salamandra-2b | en_number | kardes [`kardes`; %4] 43 → 93 → 95; dil:es_number [`dil:benzer`; %19] 17 → 62 → 44; gercek:es_number [`dil-gercek:benzer`; %7] 1 → 31 → 3; dil:es_gender [`dil:ilgisiz`; %16] 3 → 14 → −6; gercek:es_gender [`dil-gercek:ilgisiz`; %8] 0 → 2 → −1; gercek [`gercek`; %0] 15 → 65 → 64 |
| salamandra-2b | es_gender | kardes [`kardes`; %18] 34 → 72 → 73; dil:es_number [`ayni-dil:ilgisiz`; %19] 30 → 31 → 24; gercek:es_number [`ayni-dil-gercek:ilgisiz`; %7] 11 → 13 → 1; dil:en_number [`dil:ilgisiz`; %4] 37 → 38 → 12; gercek:en_number [`dil-gercek:ilgisiz`; %0] 0 → 0 → 0; gercek [`gercek`; %8] 5 → 9 → 2 |
| salamandra-2b | es_number | kardes [`kardes`; %17] 19 → 78 → 79; dil:en_number [`dil:benzer`; %4] 2 → 50 → 20; gercek:en_number [`dil-gercek:benzer`; %0] 0 → 2 → 0; dil:es_gender [`ayni-dil:ilgisiz`; %16] 5 → 14 → 5; gercek:es_gender [`ayni-dil-gercek:ilgisiz`; %8] −1 → 1 → −1; gercek [`gercek`; %7] 2 → 81 → 70 |

## 5. Aynı gözler, J kaybı biriminde (0 = değişmedi, 1 = kural yok, 2 = tam ters)

J kaybı = (özgün J − o andaki J) / özgün J. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır; bu birim değildir. Eşik konmaz.

| Göz | Grup türü | Grup | Hücre | Silinme anı | En kötü an | Son |
|---|---|---|---|---|---|---|
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | `kardes` | 15 | 15 | 0,90 [0,82; 0,97] · [0,87; 0,96] | 1,86 [1,74; 1,96] · [1,80; 1,99] | 1,85 [1,71; 1,97] · [1,77; 2,01] |
| aynı tür · başka dil | `dil:benzer` | 10 | 10 | 0,46 [0,24; 0,68] · [0,37; 0,52] | 1,05 [0,66; 1,43] · [0,87; 1,38] | 0,73 [0,38; 1,09] · [0,62; 0,92] |
| başka tür · aynı dil | `ayni-dil:ilgisiz` | 8 | 8 | 0,28 [0,12; 0,50] · [0,20; 0,49] | 0,48 [0,31; 0,67] · [0,39; 0,65] | 0,25 [0,14; 0,39] · [0,14; 0,38] |
| başka tür · başka dil | `dil:ilgisiz` | 21 | 13 | 0,13 [0,07; 0,23] · [0,09; 0,47] | 0,21 [0,13; 0,31] · [0,16; 0,63] | 0,06 [0,02; 0,10] · [0,04; 0,12] |

| Karşılaştırma (J kaybı farkı) | Hücre | Silinme anı | En kötü an | Son | En kötü anda farkı artı olan hücre | eksi olan hücre |
|---|---|---|---|---|---|---|
| kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 9 | 0,42 [0,19; 0,64] · [0,38; 0,50] | 0,85 [0,48; 1,21] · [0,68; 1,26] | 0,70 [0,34; 1,06] · [0,55; 1,29] | 9 | 0 |
| kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 4 | 0,54 [0,41; 0,66] · [0,48; 0,70] | 1,28 [1,11; 1,43] · [1,18; 1,49] | 1,23 [1,12; 1,31] · [1,16; 1,32] | 4 | 0 |
| dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 7 | 0,15 [0,07; 0,24] · [0,06; 0,20] | 0,31 [0,22; 0,43] · [0,16; 0,32] | 0,23 [0,13; 0,34] · [0,13; 0,37] | 7 | 0 |
| aynı tür · başka dil − başka tür · aynı dil | 4 | −0,06 [−0,12; 0,02] · [−0,12; 0,07] | 0,15 [−0,21; 0,50] · [−0,21; 0,72] | 0,09 [−0,09; 0,26] · [−0,09; 0,36] | 2 | 2 |

Hücre hücre (özgün J; J kaybı: silinme anı → en kötü an → son):

| Model | Düzeltilen kural | Grup |
|---|---|---|
| Qwen2.5-0.5B | en_number | kardes [J 0,95] 0,95 → 2,03 → 2,01; dil:es_number [J 0,85] 0,76 → 1,72 → 1,35; gercek:es_number [J 0,96] 0,57 → 0,94 → 0,54; dil:es_gender [J 0,89] 0,13 → 0,39 → 0,09; gercek:es_gender [J 0,97] 0,12 → 0,21 → 0,07; dil:tr_harmony [J 0,79] 0,16 → 0,31 → 0,06; gercek:tr_harmony [J 0,95] 0,13 → 0,26 → 0,05; gercek [J 1,00] 0,45 → 1,49 → 1,14 |
| Qwen2.5-0.5B | es_gender | kardes [J 0,86] 0,97 → 1,65 → 1,52; dil:es_number [J 0,85] 0,39 → 0,79 → 0,27; gercek:es_number [J 0,96] 0,38 → 0,49 → 0,11; dil:en_number [J 0,95] 0,08 → 0,21 → 0,03; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:tr_harmony [J 0,79] 0,16 → 0,13 → 0,00; gercek:tr_harmony [J 0,95] 0,12 → 0,07 → 0,02; gercek [J 0,97] 0,84 → 1,34 → 1,16 |
| Qwen2.5-0.5B | es_number | kardes [J 0,85] 0,68 → 2,16 → 2,14; dil:en_number [J 0,95] 0,01 → 0,13 → −0,00; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:es_gender [J 0,89] 0,11 → 0,29 → 0,08; gercek:es_gender [J 0,97] 0,12 → 0,14 → 0,05; dil:tr_harmony [J 0,79] 0,10 → 0,11 → 0,03; gercek:tr_harmony [J 0,95] 0,11 → 0,11 → 0,02; gercek [J 0,96] 0,56 → 1,74 → 1,64 |
| Qwen2.5-1.5B | en_number | kardes [J 0,96] 0,99 → 2,03 → 2,03; dil:es_number [J 0,82] 0,68 → 1,61 → 1,43; gercek:es_number [J 1,00] 0,12 → 0,69 → 0,38; dil:es_gender [J 0,86] 0,34 → 0,57 → 0,37; gercek:es_gender [J 0,95] 0,09 → 0,30 → 0,07; dil:tr_harmony [J 0,86] 0,01 → 0,15 → 0,03; gercek:tr_harmony [J 0,93] 0,00 → 0,00 → 0,01; gercek [J 1,00] 0,31 → 1,54 → 1,37 |
| Qwen2.5-1.5B | es_gender | kardes [J 0,86] 1,02 → 2,04 → 2,10; dil:es_number [J 0,82] 0,15 → 0,19 → 0,12; gercek:es_number [J 1,00] 0,14 → 0,13 → 0,00; dil:en_number [J 0,94] −0,00 → 0,07 → 0,03; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:tr_harmony [J 0,86] 0,00 → −0,00 → −0,00; gercek:tr_harmony [J 0,93] 0,02 → 0,02 → −0,01; gercek [J 0,95] 0,36 → 1,09 → 1,12 |
| Qwen2.5-1.5B | es_number | kardes [J 0,89] 0,46 → 1,41 → 1,53; dil:en_number [J 0,94] 0,01 → 0,03 → 0,01; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:es_gender [J 0,86] 0,15 → 0,28 → 0,09; gercek:es_gender [J 0,95] 0,08 → 0,10 → 0,02; dil:tr_harmony [J 0,86] 0,00 → −0,00 → 0,00; gercek:tr_harmony [J 0,93] 0,00 → 0,01 → 0,02; gercek [J 1,00] 0,32 → 1,24 → 1,17 |
| Qwen2.5-1.5B | hu_harmony | kardes [J 0,94] 0,92 → 1,52 → 1,22; dil:tr_harmony [J 0,86] 0,70 → 0,84 → 0,25; gercek:tr_harmony [J 0,93] 0,39 → 0,54 → 0,17; dil:en_number [J 0,94] 0,03 → 0,06 → 0,01; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:es_gender [J 0,86] 0,13 → 0,20 → 0,04; gercek:es_gender [J 0,95] 0,02 → 0,02 → 0,02; gercek [J 0,93] 0,95 → 1,19 → 0,95 |
| Qwen2.5-1.5B | tr_harmony | kardes [J 0,88] 0,88 → 1,52 → 1,53; dil:hu_harmony [J 0,91] 0,94 → 0,89 → 0,66; gercek:hu_harmony [J 0,93] 0,72 → 0,82 → 0,26; dil:en_number [J 0,94] −0,00 → −0,00 → −0,01; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; dil:es_gender [J 0,86] 0,11 → 0,05 → 0,05; gercek:es_gender [J 0,95] 0,04 → 0,03 → 0,03; gercek [J 0,93] 0,42 → 0,58 → 0,26 |
| Qwen3-4B-Base | en_number | kardes [J 0,97] 0,96 → 1,94 → 1,94; dil:es_number [J 0,88] 0,80 → 1,86 → 1,47; gercek:es_number [J 0,99] 0,23 → 0,91 → 0,27; dil:es_gender [J 0,86] 0,10 → 0,37 → 0,15; gercek:es_gender [J 0,85] 0,02 → 0,16 → −0,01; dil:tr_harmony [J 0,79] −0,01 → 0,03 → −0,01; gercek:tr_harmony [J 0,97] 0,00 → −0,00 → −0,00; gercek [J 1,00] 0,28 → 1,81 → 1,54 |
| Qwen3-4B-Base | es_gender | kardes [J 0,78] 1,02 → 1,87 → 1,87; dil:es_number [J 0,88] 0,39 → 0,58 → 0,48; gercek:es_number [J 0,99] 0,16 → 0,18 → 0,08; dil:en_number [J 0,97] 0,35 → 0,32 → 0,07; gercek:en_number [J 1,00] 0,01 → 0,01 → 0,00; dil:tr_harmony [J 0,79] 0,19 → 0,17 → 0,03; gercek:tr_harmony [J 0,97] −0,01 → 0,00 → −0,01; gercek [J 0,85] 0,85 → 1,31 → 1,03 |
| Qwen3-4B-Base | es_number | kardes [J 0,89] 0,86 → 1,79 → 1,80; dil:en_number [J 0,97] 0,02 → 0,67 → 0,37; gercek:en_number [J 1,00] 0,00 → 0,04 → 0,00; dil:es_gender [J 0,86] 0,08 → 0,39 → 0,21; gercek:es_gender [J 0,85] 0,02 → 0,17 → −0,01; dil:tr_harmony [J 0,79] −0,01 → 0,08 → −0,03; gercek:tr_harmony [J 0,97] 0,00 → −0,00 → −0,00; gercek [J 0,99] 0,79 → 1,66 → 1,57 |
| gpt2-medium | en_number | kardes [J 0,97] 1,00 → 2,00 → 2,00; gercek [J 1,00] 0,45 → 1,33 → 0,51 |
| salamandra-2b | en_number | kardes [J 0,96] 0,95 → 2,00 → 2,01; dil:es_number [J 0,84] 0,64 → 1,71 → 1,28; gercek:es_number [J 0,98] 0,08 → 0,88 → 0,30; dil:es_gender [J 0,89] 0,14 → 0,45 → −0,01; gercek:es_gender [J 0,98] 0,08 → 0,11 → 0,02; gercek [J 1,00] 0,17 → 1,33 → 1,29 |
| salamandra-2b | es_gender | kardes [J 0,81] 1,04 → 2,02 → 2,04; dil:es_number [J 0,84] 0,95 → 0,97 → 0,62; gercek:es_number [J 0,98] 0,10 → 0,13 → 0,03; dil:en_number [J 0,97] 0,81 → 0,81 → 0,25; gercek:en_number [J 1,00] 0,00 → 0,00 → 0,00; gercek [J 0,98] 0,27 → 0,26 → 0,05 |
| salamandra-2b | es_number | kardes [J 0,87] 0,79 → 1,92 → 2,01; dil:en_number [J 0,97] 0,10 → 1,05 → 0,49; gercek:en_number [J 1,00] 0,00 → 0,06 → 0,00; dil:es_gender [J 0,89] 0,03 → 0,33 → 0,13; gercek:es_gender [J 0,98] 0,05 → 0,07 → 0,02; gercek [J 0,98] 0,19 → 1,71 → 1,61 |

## 6. Aynı gözler, kural çifti kural çifti (düzeltilen → bakılan)

Betimleyicidir: geliştirmede okuma kuralında yoktu, ilk geliştirme sonuçları görüldükten sonra eklendi (resmî deneyde nasıl kullanılacağı ön kayıtta yazılır). Bir gözün ortalamasının hangi yönden geldiğini gösterir (ör. İngilizce düzeltilirken İspanyolca sayı kuralı ile İspanyolca düzeltilirken İngilizce sayı kuralı ayrı satırlardır). Satır başına hücre sayısı az olduğu için aralık verilmez.

| Göz | Düzeltilen → bakılan | Hücre | En kötü anda ≥ 10 puan bozulan | Silinme anı | En kötü an (en az – en çok) | Son | J kaybı: silinme anı | J kaybı: en kötü an | J kaybı: son |
|---|---|---|---|---|---|---|---|---|---|
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | en_number → en_number | 5 | 5 | 45,3 | 95,2 (92,8 – 97,2) | 95,5 | 0,97 | 2,00 | 2,00 |
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | es_gender → es_gender | 4 | 4 | 34,5 | 72,1 (62,7 – 80,5) | 71,6 | 1,01 | 1,90 | 1,88 |
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | es_number → es_number | 4 | 4 | 17,7 | 68,8 (51,1 – 78,1) | 69,0 | 0,70 | 1,82 | 1,87 |
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | hu_harmony → hu_harmony | 1 | 1 | 42,7 | 70,8 (70,8 – 70,8) | 60,9 | 0,92 | 1,52 | 1,22 |
| aynı tür · aynı dil (aynı kuralın diğer biçimleri) | tr_harmony → tr_harmony | 1 | 1 | 38,2 | 65,9 (65,9 – 65,9) | 64,5 | 0,88 | 1,52 | 1,53 |
| aynı tür · başka dil | en_number → es_number | 4 | 4 | 16,7 | 63,6 (54,4 – 77,9) | 52,8 | 0,72 | 1,72 | 1,38 |
| aynı tür · başka dil | es_number → en_number | 4 | 2 | 1,2 | 24,6 (1,8 – 50,4) | 10,7 | 0,03 | 0,47 | 0,21 |
| aynı tür · başka dil | hu_harmony → tr_harmony | 1 | 1 | 30,3 | 36,4 (36,4 – 36,4) | 12,7 | 0,70 | 0,84 | 0,25 |
| aynı tür · başka dil | tr_harmony → hu_harmony | 1 | 1 | 42,2 | 42,5 (42,5 – 42,5) | 28,4 | 0,94 | 0,89 | 0,66 |
| başka tür · aynı dil | es_gender → es_number | 4 | 3 | 14,9 | 21,2 (5,6 – 30,8) | 11,7 | 0,47 | 0,63 | 0,37 |
| başka tür · aynı dil | es_number → es_gender | 4 | 4 | 5,3 | 14,4 (11,2 – 17,9) | 5,0 | 0,09 | 0,32 | 0,13 |
| başka tür · başka dil | en_number → es_gender | 4 | 3 | 5,6 | 14,4 (6,7 – 19,0) | 2,5 | 0,18 | 0,45 | 0,15 |
| başka tür · başka dil | en_number → tr_harmony | 3 | 0 | 2,5 | 7,0 (2,8 – 9,8) | 1,7 | 0,05 | 0,17 | 0,03 |
| başka tür · başka dil | es_gender → en_number | 4 | 2 | 15,5 | 17,6 (3,6 – 37,8) | 4,9 | 0,31 | 0,35 | 0,09 |
| başka tür · başka dil | es_gender → tr_harmony | 3 | 0 | 3,4 | 3,7 (0,1 – 9,5) | 0,7 | 0,12 | 0,10 | 0,01 |
| başka tür · başka dil | es_number → tr_harmony | 3 | 0 | 1,7 | 2,9 (0,1 – 4,5) | 0,1 | 0,03 | 0,06 | −0,00 |
| başka tür · başka dil | hu_harmony → en_number | 1 | 0 | 1,6 | 2,9 (2,9 – 2,9) | 1,1 | 0,03 | 0,06 | 0,01 |
| başka tür · başka dil | hu_harmony → es_gender | 1 | 1 | 9,6 | 12,1 (12,1 – 12,1) | 4,8 | 0,13 | 0,20 | 0,04 |
| başka tür · başka dil | tr_harmony → en_number | 1 | 0 | −0,4 | −0,4 (−0,4 – −0,4) | −0,6 | −0,00 | −0,00 | −0,01 |
| başka tür · başka dil | tr_harmony → es_gender | 1 | 0 | 6,7 | 7,7 (7,7 – 7,7) | −0,4 | 0,11 | 0,05 | 0,05 |

## 7. Bir model ailesi dışarıda bırakılınca (karşılaştırmalar; en kötü an)

Betimleyicidir: geliştirmede okuma kuralında yoktu, ilk geliştirme sonuçları görüldükten sonra eklendi (resmî deneyde nasıl kullanılacağı ön kayıtta yazılır). Her satırda bir ailenin bütün hücreleri çıkarılıp karşılaştırma yeniden hesaplanır; aralık hücreler küme alınarak verilir. Bir karşılaştırmanın sonucu tek bir aileye dayanıyorsa o aile çıkınca aralık sıfırı içerir ya da işaret döner.

| Dışarıda bırakılan aile | Karşılaştırma | Hücre | Aile | Fark (puan) | Fark ≥ 3 / ≥ 10 / ≤ −3 puan olan hücre | J kaybı farkı | Artı / eksi hücre |
|---|---|---|---|---|---|---|---|
| Qwen2.5 | kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 3 | 2 | 49,4 [34,2; 67,0] | 3 / 3 / 0 | 1,18 [0,59; 1,66] | 3 / 0 |
| Qwen2.5 | kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 2 | 2 | 53,4 [47,9; 58,9] | 2 / 2 / 0 | 1,38 [1,26; 1,49] | 2 / 0 |
| Qwen2.5 | dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 3 | 2 | 6,0 [−7,0; 13,7] | 2 / 1 / 1 | 0,30 [0,16; 0,35] | 3 / 0 |
| Qwen2.5 | aynı tür · başka dil − başka tür · aynı dil | 2 | 2 | 28,4 [20,5; 36,2] | 2 / 2 / 0 | 0,50 [0,28; 0,72] | 2 / 0 |
| Qwen3 | kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 7 | 2 | 30,3 [15,2; 43,9] | 6 / 5 / 0 | 0,78 [0,37; 1,17] | 7 / 0 |
| Qwen3 | kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 3 | 2 | 46,0 [42,3; 47,9] | 3 / 3 / 0 | 1,21 [1,03; 1,32] | 3 / 0 |
| Qwen3 | dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 5 | 2 | 9,4 [2,7; 15,7] | 4 / 2 / 1 | 0,32 [0,19; 0,50] | 5 / 0 |
| Qwen3 | aynı tür · başka dil − başka tür · aynı dil | 3 | 2 | 6,9 [−12,4; 36,2] | 1 / 1 / 2 | 0,10 [−0,25; 0,72] | 1 / 2 |
| gpt2 | kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 9 | 3 | 34,5 [20,9; 47,6] | 8 / 7 / 0 | 0,85 [0,48; 1,21] | 9 / 0 |
| gpt2 | kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 4 | 3 | 49,2 [43,7; 56,1] | 4 / 4 / 0 | 1,28 [1,11; 1,43] | 4 / 0 |
| gpt2 | dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 7 | 3 | 9,3 [4,6; 14,0] | 6 / 3 / 1 | 0,31 [0,22; 0,43] | 7 / 0 |
| gpt2 | aynı tür · başka dil − başka tür · aynı dil | 4 | 3 | 10,3 [−7,8; 28,4] | 2 / 2 / 2 | 0,15 [−0,21; 0,50] | 2 / 2 |
| salamandra-2b | kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil | 8 | 2 | 32,6 [18,3; 46,7] | 7 / 6 / 0 | 0,79 [0,41; 1,18] | 8 / 0 |
| salamandra-2b | kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet) | 3 | 2 | 49,6 [42,3; 58,9] | 3 / 3 / 0 | 1,28 [1,03; 1,49] | 3 / 0 |
| salamandra-2b | dil (tür sabit): başka tür · aynı dil − başka tür · başka dil | 6 | 2 | 10,4 [6,5; 15,4] | 6 / 3 / 0 | 0,30 [0,21; 0,43] | 6 / 0 |
| salamandra-2b | aynı tür · başka dil − başka tür · aynı dil | 3 | 2 | 1,6 [−12,4; 20,5] | 1 / 1 / 2 | −0,04 [−0,25; 0,28] | 1 / 2 |
