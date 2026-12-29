# K13: öngörücünün sınaması (geliştirme verisi; keşif)

Betik: `analysis/k13_ongoru.py sina`. Her satırda, öngörülen modelin bütün ailesi öngörücüden çıkarılmıştır. Hata: ortalama mutlak hata, yanlış oranında puan. Öncelik: başka ailelerdeki aynı tür grupların ortalaması. Fark: öncelik hatası − öngörü hatası, aile kümeli yüzde 95 aralıkla. Hata sütunları bütün satırların (hücre × tohum × grup) ortalamasıdır; Fark'ta her aile eşit sayılır, bu yüzden sütunların farkına eşit değildir.

Tablo: 2899 satır; onar: 36 hücre, 8 aile; ters: 87 hücre, 13 aile.

| Yön | Hedef | Bakılan | Hata | Aynı kural / başka kurallar | Öncelik | Değişmez | Fark | İyi olduğu aile | Yüzde 80 / 95 aralığın kapsaması | Yarı genişlik: küçük / büyük etki |
|---|---|---|---|---|---|---|---|---|---|---|
| tersini öğretme | sonda | sıfır adım | **6,2** | 13,3 / 3,2 | 9,3 | 22,0 | +5,8 [+3,4; +8,7] | 13/13 | 76 / 95 | 2,7 / 19,7 |
| tersini öğretme | sonda | prova (20 adım) | **5,0** | 10,7 / 2,6 | 9,3 | 22,0 | +8,4 [+5,1; +12,6] | 13/13 | 81 / 96 | 1,9 / 17,6 |
| tersini öğretme | en kötü an | sıfır adım | **7,5** | 12,1 / 5,5 | 10,5 | 27,6 | +4,9 [+2,5; +7,6] | 12/13 | 71 / 90 | 3,3 / 18,4 |
| tersini öğretme | en kötü an | prova (20 adım) | **5,0** | 9,1 / 3,2 | 10,5 | 27,6 | +8,5 [+5,5; +12,2] | 13/13 | 76 / 95 | 1,7 / 13,3 |
| onarım | sonda | sıfır adım | **3,0** | 3,6 / 2,8 | 3,6 | 3,9 | +0,7 [+0,2; +1,1] | 7/8 | 81 / 95 | 2,8 / 6,9 |
| onarım | sonda | prova (20 adım) | **2,8** | 3,9 / 2,4 | 3,6 | 3,9 | +0,9 [+0,5; +1,2] | 7/8 | 83 / 96 | 2,4 / 5,7 |
| onarım | en kötü an | sıfır adım | **4,4** | 5,9 / 3,9 | 4,6 | 3,8 | −0,2 [−1,3; +0,6] | 5/8 | 81 / 93 | 6,2 / 30,8 |
| onarım | en kötü an | prova (20 adım) | **3,9** | 5,7 / 3,2 | 4,6 | 3,8 | +0,7 [+0,5; +0,9] | 8/8 | 80 / 95 | 3,5 / 22,9 |

## Zarar uyarısı

Aracın karar kuralı: başka bir kuralda sonda 5 puandan çok bozulma olasılığı en az yüzde 20 ise o kural korunur. Aşağıda, sonda en az 10 puan bozulan başka kural gruplarının kaçı yakalanıyor?

| Bakılan | En az 10 puan bozulan grup | Yakalanan | Yanlış alarm |
|---|---|---|---|
| sıfır adım | 181 | %92 | %21 |
| prova (20 adım) | 181 | %96 | %18 |

## Kaç eğitim tohumu gerekir?

Kazancın (öncelik hatası − öngörü hatası) standart sapması, puan: aynı hücrenin tohumları, aynı ailenin hücreleri ve aileler arasında. Sağda, 18 ailelik ve aile başına iki hücreli bir sınamada yüzde 95 aralığın beklenen yarı genişliği.

| Bakılan | Tohumlar | Hücreler | Aileler | 1 tohumla | 2 tohumla | 3 tohumla |
|---|---|---|---|---|---|---|
| sıfır adım | 1,9 | 4,0 | 5,1 | 2,97 | 2,94 | 2,93 |
| prova (20 adım) | 2,2 | 3,3 | 7,4 | 3,93 | 3,90 | 3,88 |

Belirsizlik ailelerden gelir; tohum eklemek aralığı neredeyse hiç daraltmaz.
