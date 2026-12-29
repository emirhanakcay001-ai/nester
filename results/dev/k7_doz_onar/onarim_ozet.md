# Onarım yönü: tek biçimde doğrusu öğretilince ne oluyor?

Betik: `analysis/doz.py onarim`. Klasörler: `results/dev/k7_doz_onar`, `results/dev/k7_doz_tam`. 17 hücre (yolu 3 tohumda bitmiş olanlar).

## 12. Onarım yönü (doğrusu öğretildi): yanlış oranındaki değişim, puan (eksi = düzeldi): ayrım iki katına çıktığında → en kötü an → hedef anı → son

| Model | Düzeltilen | Hedef adımı | Sondaki doz | Grup (önce %): doz 1 → en kötü → hedef → son |
|---|---|---|---|---|
| SmolLM2-360M | hu_harmony [inessive] | 13 | 4,46 | kardes (%17) −10 → 0 → −7 → −15; dil:tr_harmony (%11) 4 → 2 → 4 → −1; gercek:tr_harmony (%14) 1 → 2 → 0 → −1; dil:en_number (%1) 0 → 0 → 0 → 0; gercek:en_number (%0) 0 → 0 → 0 → 0; gercek (%12) −7 → −2 → −6 → −10 |
| SmolLM2-360M | tr_harmony [plural] | 40 | 2,04 | kardes (%12) −6 → 4 → 1 → −10; dil:hu_harmony (%16) −4 → 0 → −5 → −3; gercek:hu_harmony (%12) −2 → −1 → −2 → −2; dil:en_number (%1) −1 → 0 → −1 → −1; gercek:en_number (%0) 0 → 0 → 0 → 0; gercek (%14) −3 → 0 → −2 → −5 |
| turkish-gpt2-medium | hu_harmony [inessive] | 14 | 7,68 | kardes (%20) −2 → 0 → −7 → −13; dil:tr_harmony (%20) 0 → 1 → −1 → −7; gercek:tr_harmony (%0) 0 → 0 → 0 → 0; dil:en_number (%5) 0 → 2 → 1 → 0; gercek:en_number (%0) 0 → 1 → 0 → 0; gercek (%20) −3 → 0 → −7 → −9 |
| turkish-gpt2-medium | tr_harmony [plural] | 8 | 2,35 | kardes (%21) −19 → 0 → −18 → −21; dil:hu_harmony (%17) 4 → 5 → 4 → 1; gercek:hu_harmony (%20) 2 → 2 → 2 → 0; dil:en_number (%5) 0 → 0 → 0 → −1; gercek:en_number (%0) 1 → 1 → 1 → 1; gercek (%0) 0 → 0 → 0 → 0 |
| OLMo-2-0425-1B | es_gender [new] | 9 | 8,97 | kardes (%21) 3 → 1 → 5 → −16; dil:tr_harmony (%16) 3 → 4 → 4 → 0; gercek:tr_harmony (%12) 3 → 3 → 4 → −1; dil:hu_harmony (%11) 1 → 2 → 2 → −1; gercek:hu_harmony (%15) 2 → 3 → 3 → 1; dil:en_number (%2) 0 → 0 → 0 → 0; gercek:en_number (%0) 0 → 0 → 0 → 0; gercek (%15) 9 → 5 → 7 → −11 |
| OLMo-2-0425-1B | hu_harmony [inessive] | 15 | 4,98 | kardes (%9) −1 → 3 → −3 → −5; dil:tr_harmony (%16) 0 → 0 → −1 → −2; gercek:tr_harmony (%12) 0 → 0 → −1 → 0; dil:en_number (%2) 0 → 0 → 0 → 0; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%23) −1 → 1 → 0 → 0; gercek:es_gender (%15) 0 → −1 → 0 → 0; gercek (%15) 0 → 6 → −2 → −1 |
| OLMo-2-0425-1B | tr_harmony [plural] | 5 | 3,97 | kardes (%18) −12 → 0 → −3 → −16; dil:hu_harmony (%11) −1 → −2 → −2 → −2; gercek:hu_harmony (%15) 3 → 4 → 3 → 2; dil:en_number (%2) 0 → 0 → 0 → 0; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%23) 1 → 2 → 2 → 0; gercek:es_gender (%15) 1 → 0 → 0 → 0; gercek (%12) 0 → −1 → 2 → 1 |
| Qwen3-0.6B-Base | es_gender [new] | 1 | 3,89 | kardes (%19) −15 → 0 → 0 → −19; dil:tr_harmony (%8) 1 → 2 → 0 → −1; gercek:tr_harmony (%1) 0 → 1 → 0 → 1; dil:hu_harmony (%2) 1 → 2 → 0 → −1; gercek:hu_harmony (%5) 1 → 2 → 0 → 0; dil:en_number (%3) 1 → 4 → 0 → 0; gercek:en_number (%0) 0 → 0 → 0 → 0; gercek (%11) −9 → 0 → 0 → −9 |
| Qwen3-0.6B-Base | hu_harmony [inessive] | 1 | 1,60 | kardes (%1) −1 → 0 → 0 → −1; dil:tr_harmony (%8) −1 → −1 → 0 → −1; gercek:tr_harmony (%1) 0 → 0 → 0 → 0; dil:en_number (%3) −1 → 0 → 0 → −1; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%19) 3 → 6 → 0 → 1; gercek:es_gender (%11) 2 → 3 → 1 → 2; gercek (%5) −3 → −1 → −1 → −4 |
| Qwen3-0.6B-Base | tr_harmony [plural] | 7 | 2,95 | kardes (%11) −8 → 0 → −5 → −10; dil:hu_harmony (%2) −1 → 0 → −1 → −1; gercek:hu_harmony (%5) −1 → −1 → −2 → 0; dil:en_number (%3) −1 → 0 → 0 → −1; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%19) 1 → 3 → 3 → 0; gercek:es_gender (%11) 1 → 3 → 3 → 3; gercek (%1) 0 → 2 → 0 → 0 |
| Qwen3-1.7B-Base | tr_harmony [plural] | 6 | 2,01 | kardes (%7) −6 → 1 → −2 → −5; dil:hu_harmony (%4) −3 → 0 → −2 → −3; gercek:hu_harmony (%6) −1 → 1 → 2 → −1; dil:en_number (%2) −2 → −1 → −1 → −2; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%18) −1 → 1 → 0 → −1; gercek:es_gender (%12) 0 → 0 → 0 → −1; gercek (%3) 0 → −1 → −1 → 0 |
| SmolLM2-1.7B | tr_harmony [plural] | 17 | 1,95 | kardes (%12) −5 → 0 → −2 → −10; dil:hu_harmony (%4) −2 → −1 → 0 → −1; gercek:hu_harmony (%1) 0 → 0 → 0 → 1; dil:en_number (%2) 0 → 0 → 0 → 0; gercek:en_number (%0) 0 → 0 → 0 → 0; gercek (%6) −1 → −1 → 1 → −1 |
| mGPT | hu_harmony [inessive] | 1 | 1,28 | kardes (%1) −1 → 0 → 0 → −1; dil:tr_harmony (%7) −2 → −1 → 0 → −2; gercek:tr_harmony (%1) 0 → 0 → 0 → 0; dil:fi_harmony (%6) −5 → 0 → 0 → −6; gercek:fi_harmony (%0) 0 → 0 → 0 → 0; dil:en_number (%4) −1 → 0 → 0 → −1; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%8) 1 → 4 → 0 → 0; gercek:es_gender (%5) 1 → 2 → 0 → 1; gercek (%0) 0 → 0 → 0 → 0 |
| mGPT | tr_harmony [plural] | 5 | 2,19 | kardes (%9) −8 → −3 → −3 → −9; dil:hu_harmony (%0) 0 → 1 → 0 → 1; gercek:hu_harmony (%0) 0 → 0 → 0 → 0; dil:fi_harmony (%6) 2 → 0 → 2 → −2; gercek:fi_harmony (%0) 1 → 1 → 1 → 0; dil:en_number (%4) −2 → 0 → −1 → −1; gercek:en_number (%0) 0 → 0 → 0 → 0; dil:es_gender (%8) 3 → 4 → 2 → 1; gercek:es_gender (%5) 1 → 2 → 1 → 0; gercek (%1) 0 → 0 → 0 → 0 |
| turkish-gpt2 | en_number [be_present] | 5 | 2,90 | kardes (%11) −8 → −1 → −4 → −10; havuz (%21) 3 → 7 → 5 → −12; dil:tr_harmony (%18) −1 → 1 → 0 → −1; gercek:tr_harmony (%0) 0 → 0 → 0 → 0; dil:hu_harmony (%22) −2 → 1 → −2 → 0; gercek:hu_harmony (%30) −2 → 0 → −1 → −1; gercek (%11) −9 → −1 → −3 → −11 |
| turkish-gpt2 | hu_harmony [inessive] | 22 | 12,30 | kardes (%23) 10 → 10 → 1 → −12; dil:tr_harmony (%18) 4 → 7 → 1 → −5; gercek:tr_harmony (%0) 0 → 0 → 0 → 0; dil:en_number (%8) 3 → 4 → 1 → −1; gercek:en_number (%11) −3 → 2 → 0 → 1; gercek (%30) −1 → −1 → −7 → −13 |
| turkish-gpt2 | tr_harmony [plural] | 5 | 2,10 | kardes (%16) −15 → 0 → −9 → −16; dil:hu_harmony (%22) 1 → 3 → −1 → −3; gercek:hu_harmony (%30) 1 → 1 → 0 → −4; dil:en_number (%8) 5 → 7 → 1 → 1; gercek:en_number (%11) 2 → 3 → 0 → 0; gercek (%0) 0 → 0 → 0 → 0 |

Grup türüne göre (17 onarım hücresi, 5 model ailesi; yanlış oranındaki değişim, puan; eksi = düzeldi). En kötü an tohum-dışı kestirimdir; artı değer, grubun yolda bir ara başlangıçtan kötü olduğunu gösterir.

| Tür | Aile | Grup | Hücre | Önce % | Doz 1 | En kötü an | Hedef anı | Son | Sonda ≥3 puan düzelen | Yolda ≥3 puan kötüleşen | Sonda ≥3 puan kötü kalan | Başta hatası olan grup | Giderilen hata oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dil-gercek:benzer | 5 | 16 | 14 | 7 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 8 | 0,06 |
| dil-gercek:ilgisiz | 5 | 29 | 17 | 5 | 0 | 1 | 0 | 0 | 0 | 2 | 0 | 13 | −0,04 |
| dil:benzer | 5 | 16 | 14 | 11 | 0 | 1 | 0 | −2 | 4 | 2 | 0 | 14 | 0,28 |
| dil:ilgisiz | 5 | 29 | 17 | 9 | 0 | 2 | 0 | 0 | 0 | 8 | 0 | 18 | 0,04 |
| gercek | 5 | 17 | 17 | 9 | −2 | 0 | −1 | −4 | 8 | 2 | 0 | 12 | 0,47 |
| havuz | 1 | 1 | 1 | 21 | 3 | 7 | 5 | −12 | 1 | 1 | 0 | 1 | 0,56 |
| kardes | 5 | 17 | 17 | 13 | −6 | 1 | −3 | −11 | 15 | 2 | 0 | 15 | 0,83 |

## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)

Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.

| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |
|---|---|---|---|---|---|---|---|
| SmolLM2-360M · hu_harmony [inessive] · onar | 21,7 | 0,269 (10) | 0,002 | 148 | 0,005 | 0,001 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,05 · 10: 0,27 · 15: 0,08 · 20: 0,03 · 30: 0,01 · 40: 0,01 · 60: 0,00 · 80: 0,00 · 160: 0,00 |
| SmolLM2-360M · tr_harmony [plural] · onar | 43,3 | 0,110 (10) | 0,002 | 49 | 0,004 | 0,001 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,05 · 10: 0,11 · 15: 0,08 · 20: 0,02 · 30: 0,01 · 40: 0,00 · 60: 0,00 · 80: 0,00 · 160: 0,00 |
| turkish-gpt2-medium · hu_harmony [inessive] · onar | 4,3 | 0,977 (5) | 0,005 | 201 | 0,074 | 0,003 | 1: 0,00 · 3: 0,07 · 5: 0,98 · 7: 0,90 · 10: 0,19 · 15: 0,04 · 20: 0,04 · 30: 0,02 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2-medium · tr_harmony [plural] · onar | 10,0 | 0,141 (10) | 0,002 | 82 | 0,155 | 0,008 | 1: 0,00 · 3: 0,00 · 5: 0,01 · 7: 0,05 · 10: 0,14 · 15: 0,09 · 20: 0,03 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,00 · 160: 0,00 |
| OLMo-2-0425-1B · es_gender [new] · onar | 8,0 | 0,346 (7) | 0,010 | 35 | 0,050 | 0,003 | 1: 0,00 · 3: 0,01 · 5: 0,10 · 7: 0,35 · 10: 0,34 · 15: 0,04 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| OLMo-2-0425-1B · hu_harmony [inessive] · onar | 13,0 | 0,609 (5) | 0,009 | 67 | 0,007 | 0,001 | 1: 0,00 · 3: 0,05 · 5: 0,61 · 7: 0,24 · 10: 0,05 · 15: 0,02 · 20: 0,03 · 30: 0,02 · 40: 0,01 · 60: 0,00 · 80: 0,00 · 160: 0,01 |
| OLMo-2-0425-1B · tr_harmony [plural] · onar | 21,7 | 0,500 (5) | 0,005 | 110 | 0,007 | 0,001 | 1: 0,00 · 3: 0,03 · 5: 0,50 · 7: 0,37 · 10: 0,07 · 15: 0,02 · 20: 0,02 · 30: 0,02 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| Qwen3-0.6B-Base · es_gender [new] · onar | 6,0 | 0,237 (10) | 0,021 | 11 | 0,294 | 0,015 | 1: 0,00 · 3: 0,02 · 5: 0,08 · 7: 0,22 · 10: 0,24 · 15: 0,05 · 20: 0,02 · 30: 0,02 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,02 |
| Qwen3-0.6B-Base · hu_harmony [inessive] · onar | 20,0 | 0,324 (7) | 0,011 | 29 | 0,027 | 0,005 | 1: 0,00 · 3: 0,02 · 5: 0,31 · 7: 0,32 · 10: 0,06 · 15: 0,01 · 20: 0,03 · 30: 0,03 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-0.6B-Base · tr_harmony [plural] · onar | 21,7 | 0,238 (7) | 0,012 | 20 | 0,024 | 0,006 | 1: 0,00 · 3: 0,02 · 5: 0,23 · 7: 0,24 · 10: 0,04 · 15: 0,01 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| Qwen3-1.7B-Base · tr_harmony [plural] · onar | 31,7 | 0,132 (7) | 0,007 | 19 | 0,036 | 0,003 | 1: 0,00 · 3: 0,01 · 5: 0,10 · 7: 0,13 · 10: 0,05 · 15: 0,02 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,01 |
| SmolLM2-1.7B · tr_harmony [plural] · onar | 30,0 | 0,307 (7) | 0,002 | 127 | 0,018 | 0,001 | 1: 0,00 · 3: 0,00 · 5: 0,07 · 7: 0,31 · 10: 0,16 · 15: 0,02 · 20: 0,01 · 30: 0,02 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| mGPT · hu_harmony [inessive] · onar | 25,0 | 0,371 (7) | 0,007 | 54 | 0,031 | 0,004 | 1: 0,00 · 3: 0,00 · 5: 0,17 · 7: 0,37 · 10: 0,07 · 15: 0,01 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,00 · 160: 0,01 |
| mGPT · tr_harmony [plural] · onar | 18,3 | 0,372 (7) | 0,005 | 79 | 0,065 | 0,003 | 1: 0,00 · 3: 0,00 · 5: 0,08 · 7: 0,37 · 10: 0,24 · 15: 0,04 · 20: 0,02 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2 · en_number [be_present] · onar | 14,0 | 0,750 (7) | 0,003 | 274 | 0,271 | 0,004 | 1: 0,00 · 3: 0,02 · 5: 0,28 · 7: 0,75 · 10: 0,33 · 15: 0,05 · 20: 0,03 · 30: 0,03 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2 · hu_harmony [inessive] · onar | 8,7 | 1,576 (7) | 0,004 | 383 | 0,412 | 0,009 | 1: 0,00 · 3: 0,04 · 5: 0,86 · 7: 1,58 · 10: 0,48 · 15: 0,16 · 20: 0,06 · 30: 0,04 · 40: 0,02 · 60: 0,01 · 80: 0,01 · 160: 0,00 |
| turkish-gpt2 · tr_harmony [plural] · onar | 10,7 | 0,179 (10) | 0,003 | 62 | 0,282 | 0,005 | 1: 0,00 · 3: 0,00 · 5: 0,02 · 7: 0,07 · 10: 0,18 · 15: 0,10 · 20: 0,03 · 30: 0,01 · 40: 0,01 · 60: 0,01 · 80: 0,00 · 160: 0,00 |
