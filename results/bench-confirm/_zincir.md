# Resmî deneyin sonuç zinciri

Betik: `araclar/resmi_sonuc.py`. Klasör: `results/bench-confirm`; karşılaştırma tabanı: `results/dev/k7_doz_tam`. Çalıştığı an (UTC): 2026-12-28T03:02:24+00:00; sürüm: `d21cd83b68`.

Sonuç: **bütün adımlar çalıştı** (10 / 10 adım). Bu sayfa hangi betiğin çalıştığını gösterir; sayılar adımların kendi sayfalarında, hükümler `karar.md` içindedir.

| # | Adım | Komut | Çıkış | Süre (sn) |
|---|---|---|---|---|
| 1 | ana sınama takımında eksik iş denetimi | `analysis/eksik.py results/bench-confirm --seeds 100-104 --suite core` | 0 | 2 |
| 2 | ana sınama takımının raporu | `-m nester.bench.report results/bench-confirm` | 0 | 2 |
| 3 | doz–yanıt hücre özetleri (doz) | `analysis/doz.py results/bench-confirm/doz` | 0 | 4 |
| 4 | kilitli sınama | `analysis/doz.py kilitli results/dev/k7_doz_tam results/bench-confirm/doz` | 0 | 12 |
| 5 | bütünlük denetimi | `analysis/kilit_denetim.py results/dev/k7_doz_tam results/bench-confirm/doz 25ff95290350ba20440898fffa194c5597064e6d` | 0 | 23 |
| 6 | dört göz tablosu | `analysis/k9_tablo.py results/bench-confirm/doz` | 0 | 3 |
| 7 | bağımsız yeniden hesap | `analysis/capraz_denetim.py kilitli results/dev/k7_doz_tam results/bench-confirm/doz` | 0 | 10 |
| 8 | ön kayıt kararları | `analysis/on_kayit_karar.py results/bench-confirm` | 0 | 0 |
| 9 | görseller (doz) | `analysis/fig_doz.py results/bench-confirm/doz` | 0 | 7 |
| 10 | dört göz görseli | `analysis/fig_k9.py results/bench-confirm/doz` | 0 | 1 |

Atlanan adımlar:

- harita özeti: harita hücresi yok

Sonlu olmayan sayı taraması (bütün `.npz` dosyaları): yok.

Koşul denetimi (kayıtlar ön kayıttaki koşullarla mı üretildi; ayrıntı `kosul_denetim.md`): fark yok (16 kayıt; fark: 0; önceden bildirilen kart sapmasıyla (A100) uyumlu kayıt: 16).

Öngörülerin, düzeltmelerden önce kaydedildiği sürüm: `25ff952903` (`resmi/kilit_kaydi.md`).
