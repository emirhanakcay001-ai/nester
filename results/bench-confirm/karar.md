# Ön kayıttaki hipotezlerin kararları

Betik: `analysis/on_kayit_karar.py`. Kök: `results/bench-confirm`. Kurallar `resmi/on_kayit.md` içinde, sonuçlardan önce yazıldı; bu sayfa onları tablolara uygular ve hükmü yazar. Birim: yanlış oranındaki artış (yüzde puanı); durak: en kötü an. Aralıklar hücre-küme özyüklemesidir (yüzde 95).

Tablodaki modeller: Qwen2.5-0.5B, Qwen2.5-1.5B, Qwen3-4B-Base, gpt2-medium, salamandra-2b; hücre sayısı: 15.

| # | Hipotez | Hüküm | Kuralın baktığı sayılar |
|---|---|---|---|
| D1 | Düzeltme aynı kuralın öbür biçimlerine taşınıyor | **doğrulandı** | eşiği (10 puan) geçen hücre: 15 / 15 (gereken en az 12) |
| D2 | Sayı uyumu bir dilde düzeltilince öbür dilin sayı kuralı bozuluyor | **doğrulandı** | eşiği (10 puan) geçen hücre: 6 / 8 (gereken en az 6); fark 34,5 [20,9; 47,6] (9 hücre) |
| D3 | Kuralın türü, dil sabitken (aynı öbür dilin iki kuralından aynı türde olanı daha çok bozuluyor) | **doğrulandı** | eşiği (10 puan) geçen hücre: 4 / 4 (gereken en az 3); fark 49,2 [43,7; 56,1] (4 hücre) |
| D4 | Dil, kuralın türü sabitken (aynı dilin başka kuralı, başka dilin ilgisiz kuralından çok bozuluyor) | **doğrulandı** | eşiği (3 puan) geçen hücre: 6 / 7 (gereken en az 5); fark 9,3 [4,6; 14,0] (7 hücre) |
| D5 | Sızma yönlü: İngilizce → İspanyolca, ters yönden güçlü | **doğrulandı** | farkı en az 10 puan olan model: 4 / 4 (gereken en az 3); ters yönde en az 10 puan: 0 |
| D6 | Başka dilde bozulan benzer kural sonda kısmen geri geliyor | **doğrulandı** | eşiği (3 puan) geçen hücre: 8 / 8 (gereken en az 6) |
| D7 | Başka dilin ilgisiz kuralı az oynuyor | **karışık** | ortalama 9,1 [5,7; 13,3]; en az 10 puan bozulan grup: 6 / 21 |
| D8a | Kısa prova, silinme anını modele bakmayan ortalamadan iyi öngörüyor (ikincil) | **tuttu** | öngörü hatası 3,8, öncelik hatası 6,9; fark 3,1 [1,2; 5,0] (15 hücre, 113 grup) |
| D8b | Anında ön izleme, silinme anını modele bakmayan ortalamadan iyi öngörüyor (ikincil) | **ayırt edilemedi** | öngörü hatası 5,0, öncelik hatası 6,9; fark 1,8 [−0,3; 4,2] (15 hücre, 113 grup) |
| D9 | Ünlü uyumu bir dilde düzeltilince öbür dilin ünlü uyumu bozuluyor | **doğrulandı** | eşiği (10 puan) geçen hücre: 2 / 2 (gereken en az 2) |

D3, ikinci birim (J kaybı): fark 1,28 [1,11; 1,43]; iki birim: **aynı**.

D4, ikinci birim (J kaybı): fark 0,31 [0,22; 0,43]; iki birim: **aynı**.

D1, hücre hücre (en kötü an): Qwen2.5-0.5B · en_number: 96,6; Qwen2.5-0.5B · es_gender: 62,7; Qwen2.5-0.5B · es_number: 73,9; Qwen2.5-1.5B · en_number: 97,2; Qwen2.5-1.5B · es_gender: 80,5; Qwen2.5-1.5B · es_number: 51,1; Qwen2.5-1.5B · hu_harmony: 70,8; Qwen2.5-1.5B · tr_harmony: 65,9; Qwen3-4B-Base · en_number: 93,4; Qwen3-4B-Base · es_gender: 73,6; Qwen3-4B-Base · es_number: 72,0; gpt2-medium · en_number: 95,9; salamandra-2b · en_number: 92,8; salamandra-2b · es_gender: 71,6; salamandra-2b · es_number: 78,1.

D2, hücre hücre (en kötü an): Qwen2.5-0.5B · en_number→es_number: 54,4; Qwen2.5-0.5B · es_number→en_number: 8,0; Qwen2.5-1.5B · en_number→es_number: 60,5; Qwen2.5-1.5B · es_number→en_number: 1,8; Qwen3-4B-Base · en_number→es_number: 77,9; Qwen3-4B-Base · es_number→en_number: 38,4; salamandra-2b · en_number→es_number: 61,5; salamandra-2b · es_number→en_number: 50,4.

D3, hücre hücre (fark): Qwen2.5-0.5B · en_number · be_present: 47,7; Qwen2.5-1.5B · en_number · be_present: 42,3; Qwen3-4B-Base · en_number · be_present: 58,9; salamandra-2b · en_number · be_present: 47,9.

D4, hücre hücre (fark): Qwen2.5-0.5B · es_gender · new: 20,5; Qwen2.5-0.5B · es_number · be: 6,8; Qwen2.5-1.5B · es_gender · new: 3,8; Qwen2.5-1.5B · es_number · be: 14,1; Qwen3-4B-Base · es_gender · new: 8,0; Qwen3-4B-Base · es_number · be: 13,7; salamandra-2b · es_gender · new: −7,0.

D6, hücre hücre (geri gelen): Qwen2.5-0.5B · en_number→es_number: 12,4; Qwen2.5-1.5B · en_number→es_number: 3,9; Qwen2.5-1.5B · hu_harmony→tr_harmony: 23,7; Qwen2.5-1.5B · tr_harmony→hu_harmony: 14,1; Qwen3-4B-Base · en_number→es_number: 8,7; Qwen3-4B-Base · es_number→en_number: 15,7; salamandra-2b · en_number→es_number: 18,0; salamandra-2b · es_number→en_number: 30,2.

D9, hücre hücre (en kötü an): Qwen2.5-1.5B · hu_harmony→tr_harmony: 36,4; Qwen2.5-1.5B · tr_harmony→hu_harmony: 42,5.

D5, model model (İngilizce → İspanyolca; İspanyolca → İngilizce; fark): Qwen2.5-0.5B: 54,4; 8,0; 46,4; Qwen2.5-1.5B: 60,5; 1,8; 58,7; Qwen3-4B-Base: 77,9; 38,4; 39,5; salamandra-2b: 61,5; 50,4; 11,1.
D5, ikinci birim (J kaybı; yalnız bilgi, hükme girmez): Qwen2.5-0.5B: 1,72; 0,13; Qwen2.5-1.5B: 1,61; 0,03; Qwen3-4B-Base: 1,86; 0,67; salamandra-2b: 1,71; 1,05.

## Ana sınama takımı

| Model | Görev | B1 yayılma | B2 koruma kendi biçimini tutuyor | B3 koruma yerel | Yayılma | Kendi etkisi | Taşma |
|---|---|---|---|---|---|---|---|
| gpt2-medium | en_number | **doğrulandı** | **doğrulandı** | **doğrulandı** | 0,97 [0,96; 0,98] (5 tohum) | 0,36 [0,26; 0,47] (5 tohum) | 0,02 [−0,01; 0,04] (5 tohum) |

## Planlanan hücreler

Ayar dosyasında planlanan doz hücresi: 15; tabloya giren: 15.

| Hücre | Durum | Tabloda olmayan paneller (kurulamadı ya da üye değil) |
|---|---|---|
| Qwen2.5-0.5B · en_number | tabloda | – |
| Qwen2.5-0.5B · es_number | tabloda | – |
| Qwen2.5-0.5B · es_gender | tabloda | – |
| Qwen2.5-1.5B · en_number | tabloda | – |
| Qwen2.5-1.5B · es_number | tabloda | – |
| Qwen2.5-1.5B · es_gender | tabloda | – |
| Qwen2.5-1.5B · tr_harmony | tabloda | – |
| Qwen2.5-1.5B · hu_harmony | tabloda | – |
| gpt2-medium · en_number | tabloda | – |
| salamandra-2b · en_number | tabloda | tr_harmony |
| salamandra-2b · es_number | tabloda | tr_harmony |
| salamandra-2b · es_gender | tabloda | tr_harmony |
| Qwen3-4B-Base · en_number | tabloda | – |
| Qwen3-4B-Base · es_number | tabloda | – |
| Qwen3-4B-Base · es_gender | tabloda | – |
