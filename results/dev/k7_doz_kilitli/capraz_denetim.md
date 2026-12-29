# Çapraz denetim: başlık sayıları bağımsız bir kodla yeniden hesaplandı (geliştirme koşuları)

Betik: `analysis/capraz_denetim.py`. Çözümleme betiğinden (`analysis/doz.py`) hiçbir şey kullanmaz; tanımları baştan uygular ve ham kayıtlardan (`.json` + `.npz`) hesaplar. Karşılaştırılan: grup başına özgün yanlış oranı, silinme anında öngörülen ve gerçekleşen değişim, sondaki değişim; yolun durakları ve grup türüne göre özetleri (yanlış oranında ve J kaybında); dört göz çözümlemesi varsa göz ortalamaları ve gözler arası farklar. İzin verilen fark: 1e-9.

**Sonuç: iki hesap her sayıda aynı.**

| Klasör | Öngörü | Hücre | Grup | Karşılaştırılan sayı | Farklı | En büyük fark | Yalnız bu betikte olan grup | Yalnız çözümlemede olan grup | Öngörü hatası: bu betik / çözümleme (puan) | 'Değişmez' hatası (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| `k7_doz_kilitli` | `lora1@0.5` | 21 | 128 | 512 | 0 | 2.8e-14 | 0 | 0 | 6,48 / 6,48 | 14,20 |
| `k7_doz_kilitli` | `prova@0.75` | 20 | 126 | 504 | 0 | 2.8e-14 | 0 | 0 | 5,27 / 5,27 | 14,10 |
| `k7_doz_tam` | `lora1@0.5` | 29 | 231 | 924 | 0 | 2.8e-14 | 0 | 0 | 5,43 / 5,43 | 12,52 |
| `k7_doz_tam` | `prova@0.75` | 29 | 231 | 924 | 0 | 2.8e-14 | 0 | 0 | 4,24 / 4,24 | 12,52 |

## Kilitli sınamanın hata ölçüleri (silinme anı, yanlış oranı, puan): bu betik / çözümleme

Öncelik: aynı tür grubun, yolu üç tohumda bitmiş geliştirme hücrelerindeki ortalaması. Belirsizlik aralıkları, uyarı tabloları ve sondaki/en kötü andaki öngörüler bu denetimin kapsamında değildir.

| Öngörü | Bölüm | Grup: bu betik / çözümleme | Öngörü hatası | Öncelik hatası | 'Değişmez' hatası | En büyük fark |
|---|---|---|---|---|---|---|
| `lora1@0.5` | hepsi | 128 / 128 | 6,48 / 6,48 | 7,30 / 7,30 | 14,20 / 14,20 | 1.8e-15 |
| `lora1@0.5` | kilit `8da1ba1abd` | 55 / 55 | 4,90 / 4,90 | 7,49 / 7,49 | 14,07 / 14,07 | 1.8e-15 |
| `lora1@0.5` | kilit `dd010dcf92` | 73 / 73 | 7,67 / 7,67 | 7,15 / 7,15 | 14,30 / 14,30 | 1.8e-15 |
| `prova@0.75` | hepsi | 126 / 126 | 5,27 / 5,27 | 7,28 / 7,28 | 14,10 / 14,10 | 8.9e-16 |
| `prova@0.75` | kilit `8da1ba1abd` | 53 / 53 | 4,39 / 4,39 | 7,47 / 7,47 | 13,83 / 13,83 | 1.8e-15 |
| `prova@0.75` | kilit `dd010dcf92` | 73 / 73 | 5,91 / 5,91 | 7,15 / 7,15 | 14,30 / 14,30 | 1.8e-15 |

## Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): bu betik ↔ çözümleme

Grup başına: özgün yanlış oranı, silinme anı, en kötü an (tohum-dışı kestirim ve tohum içi en büyük değer), hedef anı, son. Tür özetleri: ortalamalar ve sayımlar (en kötü anda en az 10 puan bozulan; onlardan sonda 3 puanın altına inen ve yarıya inen; toparlanma oranı). "Tepesi eşit seçim": en kötü anın adımı seçilirken diğer tohumların ortalama eğrisinde tepe birden çok adımda aynıydı (ör. değer uzun süre aynı kalıyor); kural, en erken tepedir. "İpucu kullanılan": bu betiğin en erken tepesi çözümlemeninkinden farklıydı (yuvarlama); çözümlemenin adımı, tepelerden biri olduğu doğrulanarak kullanıldı. Son üç sütun ikinci birimdir: J kaybı = (özgün J − o andaki J) / özgün J (grup başına özgün J ve dört durakta kayıp; tür özetinde ortalamaları).

| Klasör | Hücre | Grup | Karşılaştırılan sayı | Farklı | En büyük fark | Yalnız bu betikte | Yalnız çözümlemede | Tepesi eşit seçim / bütün seçimler | İpucu kullanılan | Tür özeti: tür / sayı / farklı | Tür özetinde en büyük fark | J kaybı, grup başına: sayı / farklı | J kaybı, tür özeti: sayı / farklı | J kaybında en büyük fark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `k7_doz_kilitli` | 21 | 128 | 768 | 0 | 2.8e-14 | 0 | 0 | 75 / 384 | 0 | 7 / 77 / 0 | 1.4e-14 | 640 / 0 | 35 / 0 | 2.2e-16 |
| `k7_doz_tam` | 29 | 236 | 1416 | 0 | 2.8e-14 | 0 | 0 | 146 / 708 | 0 | 7 / 77 / 0 | 1.4e-14 | 1180 / 0 | 35 / 0 | 1.1e-16 |
