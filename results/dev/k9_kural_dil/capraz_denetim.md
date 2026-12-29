# Çapraz denetim: başlık sayıları bağımsız bir kodla yeniden hesaplandı (geliştirme koşuları)

Betik: `analysis/capraz_denetim.py`. Çözümleme betiğinden (`analysis/doz.py`) hiçbir şey kullanmaz; tanımları baştan uygular ve ham kayıtlardan (`.json` + `.npz`) hesaplar. Karşılaştırılan: grup başına özgün yanlış oranı, silinme anında öngörülen ve gerçekleşen değişim, sondaki değişim; yolun durakları ve grup türüne göre özetleri (yanlış oranında ve J kaybında); dört göz çözümlemesi varsa göz ortalamaları ve gözler arası farklar. İzin verilen fark: 1e-9.

**Sonuç: iki hesap her sayıda aynı.**

| Klasör | Öngörü | Hücre | Grup | Karşılaştırılan sayı | Farklı | En büyük fark | Yalnız bu betikte olan grup | Yalnız çözümlemede olan grup | Öngörü hatası: bu betik / çözümleme (puan) | 'Değişmez' hatası (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| `k9_kural_dil` | `lora1@0.5` | 14 | 117 | 468 | 0 | 2.1e-14 | 0 | 0 | 6,19 / 6,19 | 13,60 |
| `k9_kural_dil` | `prova@0.75` | 15 | 125 | 500 | 0 | 2.1e-14 | 0 | 0 | 4,58 / 4,58 | 13,44 |

## Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): bu betik ↔ çözümleme

Grup başına: özgün yanlış oranı, silinme anı, en kötü an (tohum-dışı kestirim ve tohum içi en büyük değer), hedef anı, son. Tür özetleri: ortalamalar ve sayımlar (en kötü anda en az 10 puan bozulan; onlardan sonda 3 puanın altına inen ve yarıya inen; toparlanma oranı). "Tepesi eşit seçim": en kötü anın adımı seçilirken diğer tohumların ortalama eğrisinde tepe birden çok adımda aynıydı (ör. değer uzun süre aynı kalıyor); kural, en erken tepedir. "İpucu kullanılan": bu betiğin en erken tepesi çözümlemeninkinden farklıydı (yuvarlama); çözümlemenin adımı, tepelerden biri olduğu doğrulanarak kullanıldı. Son üç sütun ikinci birimdir: J kaybı = (özgün J − o andaki J) / özgün J (grup başına özgün J ve dört durakta kayıp; tür özetinde ortalamaları).

| Klasör | Hücre | Grup | Karşılaştırılan sayı | Farklı | En büyük fark | Yalnız bu betikte | Yalnız çözümlemede | Tepesi eşit seçim / bütün seçimler | İpucu kullanılan | Tür özeti: tür / sayı / farklı | Tür özetinde en büyük fark | J kaybı, grup başına: sayı / farklı | J kaybı, tür özeti: sayı / farklı | J kaybında en büyük fark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `k9_kural_dil` | 15 | 125 | 750 | 0 | 4.3e-14 | 0 | 0 | 66 / 375 | 0 | 9 / 99 / 0 | 2.8e-14 | 625 / 0 | 45 / 0 | 1.1e-16 |

## Dört göz (kuralın türü × dil): bu betik ↔ `k9_tablo.json`

Göz başına: grup, hücre ve en kötü anda en az 10 puan bozulan grup sayısı; silinme anında, en kötü anda ve sonda ortalama (uydurma kelimeler, gerçek kelimeler, J kaybı). Karşılaştırma başına: hücre ve grup sayıları, üç durakta fark, hücre sayımları (iki birimde). Kural çifti başına (düzeltilen → bakılan): sayımlar, durak ortalamaları, en kötü anda en küçük ve en büyük değer. Bir aile dışarıda bırakılınca: her karşılaştırmanın en kötü andaki farkı ve sayımları (iki birimde). Gruplar bu betiğin kendi duraklarından ve kendi sınıflamasından gelir. Kapsam dışı: belirsizlik aralıkları ve aile sayıları.

| Klasör | Hücre | Grup satırı | Karşılaştırılan sayı | Farklı | Eksik göz ya da karşılaştırma | En büyük fark | Bölümler (sayı) |
|---|---|---|---|---|---|---|---|
| `k9_kural_dil` | 15 | 125 | 400 | 0 | 0 | 2.1e-14 | contrasts: 36, contrasts_j: 32, leave_one_out: 128, pairs: 132, quadrants: 24, quadrants_j: 24, quadrants_real: 24 |
