# Aracın öngörüsü ile daha güçlü basit tahminler (betimleyici)

Betik: `analysis/arac_taban.py`; sonuçlar görüldükten sonra yazıldı, hüküm vermez. Hükümler: `karar.md`. Satırlar A1 ve A2'nin baktığı satırlardır (tersini öğretme, 18 model); hata, yanlış oranında puandır. "Aracın kazancı": rakibin hatası − aracın hatası, model ailelerinin ortalaması ve yüzde 95 t aralığı; artı, aracın daha isabetli olduğu anlamına gelir.

Rakipler de aracın öğrendiği aynı geliştirme tablosundan öğrendi. Aracın kayıttaki öngörüleri, ham puanlardan yeniden kurulan özniteliklerle birebir yeniden üretildi (327 satır).

| Tahmin | Eğitim ister mi? | Hata | Provalı aracın kazancı | Daha isabetli olduğu model |
|---|---|---|---|---|
| tür ortalaması (ön kayıttaki öncelik) | hayır | 11,5 | +5,3 [+3,8; +6,9] | 18/18 |
| kural çiftinin ortalaması | hayır | 8,8 | +2,6 [+0,2; +5,0] | 10/18 |
| provayı uzat (tür başına doğru) | 20 adım | 5,8 | −0,3 [−1,5; +0,9] | 8/18 |
| doğrusal model, sıfır adım | hayır | 8,8 | +2,7 [+1,2; +4,2] | 16/18 |
| doğrusal model, prova | 20 adım | 5,2 | −0,9 [−2,1; +0,2] | 5/18 |
| **araç, sıfır adım** | hayır | **8,4** | | |
| **araç, prova** | 20 adım | **6,2** | | |

Aracın sıfır adım öngörüsü, eğitim istemeyen rakiplere karşı:

| Tahmin | Sıfır adımlı aracın kazancı | Daha isabetli olduğu model |
|---|---|---|
| tür ortalaması (ön kayıttaki öncelik) | +3,1 [+1,0; +5,2] | 15/18 |
| kural çiftinin ortalaması | +0,4 [−1,9; +2,7] | 10/18 |
| doğrusal model, sıfır adım | +0,5 [−2,6; +3,5] | 14/18 |

Hata, iki grup türünde ayrı ayrı:

| Tahmin | Aynı kuralın öteki biçimleri | Başka kurallar |
|---|---|---|
| tür ortalaması (ön kayıttaki öncelik) | 23,5 | 5,9 |
| kural çiftinin ortalaması | 15,1 | 5,0 |
| provayı uzat (tür başına doğru) | 10,6 | 4,0 |
| doğrusal model, sıfır adım | 17,1 | 5,1 |
| doğrusal model, prova | 9,2 | 3,7 |
| araç, sıfır adım | 14,8 | 4,6 |
| araç, prova | 10,8 | 3,8 |

Geliştirme ailelerinde (her biri sırayla dışarıda) durum başkaydı: provada araç 6,1, doğrusal model 9,0 puan; sıfır adımda 8,7 ve 11,6 puan. Aracın öngörücüsü o gün bu yüzden seçilmişti; yeni modellerde bu üstünlük görülmedi.

**Nasıl okunmalı?** Önceden yazılmış karşılaştırmada hüküm değişmez: araç, benzer grupların ortalamasından isabetlidir. Ama kazancın kaynağı öngörücünün biçimi değil, prova ölçümüdür: aynı provaya bakan sade bir doğrusal model de en az onun kadar iyidir. Hiç eğitim yapmadan verilen öngörünün, aynı kural çiftinin geçmiş ortalamasını geçtiği ise gösterilemedi.

Kural çifti 327 satırın 316 tanesinde tabloda vardı; ötekilerde tür ortalaması kullanıldı.
