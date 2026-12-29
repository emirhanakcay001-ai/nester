# Çapraz denetim: başlık sayıları bağımsız bir kodla yeniden hesaplandı (doğrulayıcı koşu)

Betik: `analysis/capraz_denetim.py`. Çözümleme betiğinden (`analysis/doz.py`) hiçbir şey kullanmaz; tanımları baştan uygular ve ham kayıtlardan (`.json` + `.npz`) hesaplar. Karşılaştırılan: grup başına özgün yanlış oranı, silinme anında öngörülen ve gerçekleşen değişim, sondaki değişim; yolun durakları ve grup türüne göre özetleri (yanlış oranında ve J kaybında); dört göz çözümlemesi varsa göz ortalamaları ve gözler arası farklar. İzin verilen fark: 1e-9.

**Sonuç: iki hesap her sayıda aynı.**

| Klasör | Öngörü | Hücre | Grup | Karşılaştırılan sayı | Farklı | En büyük fark | Yalnız bu betikte olan grup | Yalnız çözümlemede olan grup | Öngörü hatası: bu betik / çözümleme (puan) | 'Değişmez' hatası (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| `doz` | `lora1@0.5` | 15 | 113 | 452 | 0 | 1.4e-14 | 0 | 0 | 5,05 / 5,05 | 13,20 |
| `doz` | `prova@0.75` | 15 | 113 | 452 | 0 | 1.4e-14 | 0 | 0 | 3,82 / 3,82 | 13,20 |
| `k7_doz_tam` | `lora1@0.5` | 29 | 231 | 924 | 0 | 2.8e-14 | 0 | 0 | 5,43 / 5,43 | 12,52 |
| `k7_doz_tam` | `prova@0.75` | 29 | 231 | 924 | 0 | 2.8e-14 | 0 | 0 | 4,24 / 4,24 | 12,52 |

## Kilitli sınamanın hata ölçüleri (silinme anı, yanlış oranı, puan): bu betik / çözümleme

Öncelik: aynı tür grubun, yolu üç tohumda bitmiş geliştirme hücrelerindeki ortalaması. Belirsizlik aralıkları, uyarı tabloları ve sondaki/en kötü andaki öngörüler bu denetimin kapsamında değildir.

| Öngörü | Bölüm | Grup: bu betik / çözümleme | Öngörü hatası | Öncelik hatası | 'Değişmez' hatası | En büyük fark |
|---|---|---|---|---|---|---|
| `lora1@0.5` | hepsi | 113 / 113 | 5,05 / 5,05 | 6,90 / 6,90 | 13,20 / 13,20 | 3.6e-15 |
| `prova@0.75` | hepsi | 113 / 113 | 3,82 / 3,82 | 6,90 / 6,90 | 13,20 / 13,20 | 3.6e-15 |

## Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): bu betik ↔ çözümleme

Grup başına: özgün yanlış oranı, silinme anı, en kötü an (tohum-dışı kestirim ve tohum içi en büyük değer), hedef anı, son. Tür özetleri: ortalamalar ve sayımlar (en kötü anda en az 10 puan bozulan; onlardan sonda 3 puanın altına inen ve yarıya inen; toparlanma oranı). "Tepesi eşit seçim": en kötü anın adımı seçilirken diğer tohumların ortalama eğrisinde tepe birden çok adımda aynıydı (ör. değer uzun süre aynı kalıyor); kural, en erken tepedir. "İpucu kullanılan": bu betiğin en erken tepesi çözümlemeninkinden farklıydı (yuvarlama); çözümlemenin adımı, tepelerden biri olduğu doğrulanarak kullanıldı. Son üç sütun ikinci birimdir: J kaybı = (özgün J − o andaki J) / özgün J (grup başına özgün J ve dört durakta kayıp; tür özetinde ortalamaları).

| Klasör | Hücre | Grup | Karşılaştırılan sayı | Farklı | En büyük fark | Yalnız bu betikte | Yalnız çözümlemede | Tepesi eşit seçim / bütün seçimler | İpucu kullanılan | Tür özeti: tür / sayı / farklı | Tür özetinde en büyük fark | J kaybı, grup başına: sayı / farklı | J kaybı, tür özeti: sayı / farklı | J kaybında en büyük fark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `doz` | 15 | 113 | 678 | 0 | 2.8e-14 | 0 | 0 | 50 / 339 | 0 | 9 / 99 / 0 | 1.4e-14 | 565 / 0 | 45 / 0 | 1.1e-16 |
| `k7_doz_tam` | 29 | 236 | 1416 | 0 | 2.8e-14 | 0 | 0 | 146 / 708 | 0 | 7 / 77 / 0 | 1.4e-14 | 1180 / 0 | 35 / 0 | 1.1e-16 |

## Dört göz (kuralın türü × dil): bu betik ↔ `k9_tablo.json`

Göz başına: grup, hücre ve en kötü anda en az 10 puan bozulan grup sayısı; silinme anında, en kötü anda ve sonda ortalama (uydurma kelimeler, gerçek kelimeler, J kaybı). Karşılaştırma başına: hücre ve grup sayıları, üç durakta fark, hücre sayımları (iki birimde). Kural çifti başına (düzeltilen → bakılan): sayımlar, durak ortalamaları, en kötü anda en küçük ve en büyük değer. Bir aile dışarıda bırakılınca: her karşılaştırmanın en kötü andaki farkı ve sayımları (iki birimde). Gruplar bu betiğin kendi duraklarından ve kendi sınıflamasından gelir. Kapsam dışı: belirsizlik aralıkları ve aile sayıları.

| Klasör | Hücre | Grup satırı | Karşılaştırılan sayı | Farklı | Eksik göz ya da karşılaştırma | En büyük fark | Bölümler (sayı) |
|---|---|---|---|---|---|---|---|
| `doz` | 15 | 113 | 488 | 0 | 0 | 1.4e-14 | contrasts: 36, contrasts_j: 32, leave_one_out: 128, pairs: 220, quadrants: 24, quadrants_j: 24, quadrants_real: 24 |
