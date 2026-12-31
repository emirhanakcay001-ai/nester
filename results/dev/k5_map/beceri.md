# Ön bakışın öz sınaması: basit kurallardan ne kadar iyi?

Betik: `analysis/beceri.py`. Geliştirme koşuları; aile dışarıda bırakılarak.

## 1. Pay öngörüsü (1893 çift, 40 hücre, 11 model ailesi)

| Tahmin | Ortalama mutlak hata | R² | Sıra uyumu (hepsi) | Hücre içi sıra uyumu: ortanca | en düşük |
|---|---|---|---|---|---|
| ham yoklama | 0,227 | −3,26 | 0,67 | 0,78 | −0,03 |
| grup önceliği (modele bakmadan) | 0,055 | 0,71 | 0,72 | 0,76 | 0,26 |
| grup eğimi × yoklama | 0,044 | 0,81 | 0,76 | 0,86 | 0,36 |
| sabit (genel ortalama) | 0,152 | −0,03 | −0,15 | – | – |

Grup türü içinde yoklamanın sıra uyumu (yoklama, aynı türdeki çiftleri birbirinden ayırabiliyor mu?):

| Grup | Çift | Sıra uyumu | Yoklamanın söylediği pay | Gerçekleşen pay |
|---|---|---|---|---|
| denetim | 138 | 0,33 | 0,06 | 0,03 |
| dil-denetim:benzer | 64 | 0,25 | 0,02 | 0,00 |
| dil-denetim:ilgisiz | 248 | 0,24 | 0,03 | 0,00 |
| dil-gercek:benzer | 115 | 0,44 | 0,31 | 0,05 |
| dil-gercek:ilgisiz | 327 | 0,23 | 0,32 | 0,01 |
| dil:benzer | 115 | 0,61 | 0,33 | 0,07 |
| dil:ilgisiz | 327 | 0,06 | 0,21 | 0,01 |
| gercek | 202 | 0,50 | 0,67 | 0,25 |
| havuz | 195 | 0,75 | 0,60 | 0,40 |
| kardes | 162 | 0,60 | 0,75 | 0,44 |

## 2. Uyarı: bütün üye gruplar (241 grup; değişenlerin oranı 0,49)

| Kural | Uyardı, değişti | Uyardı, değişmedi | Uyarmadı, değişti | Uyarmadı, değişmedi | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| ön bakış | 113 | 85 | 4 | 39 | 0,97 | 0,57 | 0,63 |
| her zaman uyar | 117 | 124 | 0 | 0 | 1,00 | 0,49 | 0,49 |
| kural türü benzerse uyar | 107 | 12 | 10 | 112 | 0,91 | 0,90 | 0,91 |

## 2. Uyarı: yalnız başka dil grupları (160 grup; değişenlerin oranı 0,23)

| Kural | Uyardı, değişti | Uyardı, değişmedi | Uyarmadı, değişti | Uyarmadı, değişmedi | Yakalama | İsabet | Doğruluk |
|---|---|---|---|---|---|---|---|
| ön bakış | 35 | 85 | 2 | 38 | 0,95 | 0,29 | 0,46 |
| her zaman uyar | 37 | 123 | 0 | 0 | 1,00 | 0,23 | 0,23 |
| kural türü benzerse uyar | 27 | 11 | 10 | 112 | 0,73 | 0,71 | 0,87 |

## 3. Doz denetimsizdi (46 hücre; hepsi aynı adım sayısıyla eğitildi)

Eğitimin sonunda dokunulan biçimin dozu (1 = kural silindi, 2 = tam ters): en az 2,7 (gpt2-small-spanish · es_gender), ortanca 5,0, en çok 15,2 (OLMo-2-0425-1B · es_gender); en çok / en az = 5,6 kat.
Kardeş biçimlerin payı ile doz arasındaki sıra ilişkisi: −0,39 (doz büyüdükçe pay küçülüyor: pay, dozdan bağımsız bir ölçü değil).
