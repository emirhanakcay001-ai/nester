### İki sınama, ikisi de ilk koşudan önce kilitlendi

Ne beklediğimi yazdım, kodu kilitledim, sınama kelimelerini herkese açık bir rastgele kaynağa seçtirdim. Sonra projede hiç kullanılmamış modellerde koştum. Hükümleri kilitli bir betik verdi; tutmayanlar da tabloda. Bir puan, yüz cümlede bir yanlış fazla (ya da eksik) demektir.

**Araç, hiç görmediği 18 modelde** (Gemma 4, Qwen3.5, Ministral 3, Apertus 1.1, Granite 4.1 ve ötekiler; 89 düzeltme, 29 Aralık 2026)

| Ne bekliyordum? | Hüküm |
|---|---|
| 20 adımlık provadan sonra sonuç öngörülür | doğrulandı: hata 6,2 puan, benzer grupların ortalamasınınki 11,5; 18 modelin 18'inde daha iyi |
| Hiç eğitim yapmadan da öngörülür | doğrulandı: hata 8,4 puan; 18 modelin 15'inde daha iyi |
| Öngörünün hata payı doğrudur | **doğrulanmadı**: yüzde 95'lik aralık yüzde 87 tuttu, en az 88 gerekiyordu |
| Gerçek hata giderilir, düzeltme hiç gösterilmeyen biçimlere de yayılır | doğrulandı: öğretilen biçimde yanlış %31,7 → %0,3; ötekilerde 14,5 [11,6; 17,4] puan azaldı |
| Öngörünün seçtiği koruma zararı önler | doğrulandı: korunan kurallar araçsız 16,2 puan bozuldu, araçla 7,8 puan düzeldi |
| Onarımda başka kurallar zarar görmez | doğrulandı: 5 puan ve üstü bozulan grup yüzde 0,8 |
| Öngörmek, denemekten çok daha az enerji ister | doğrulandı: sıfır adım yüzde 2,5'i, prova yüzde 25,1'i |
| İstenirse yalnız tek biçim değişir | doğrulandı: kuralın geri kalanı araçsız 73,7 puan bozuldu, araçla yerinde kaldı (−0,4) |

**Arkasındaki deney, başka beş modelde** (28 Aralık 2026): on üç beklentiden onu doğrulandı, biri tuttu, biri karışık çıktı, biri ayırt edilemedi. Tek biçim öğretmek, 15 düzeltmenin 15'inde kuralın geri kalanını da değiştirdi; başka dildeki aynı tür kural da bozuldu.

**Öngörünün zayıf olduğu yer.** En ağır bozulmaları olduğundan küçük görüyor: 60 puan ve üstü bozulan altı grupta 36 puan kadar öngördü (altısını da riskli bulup korudu). Etkilerin küçük olduğu onarımda basit ortalamadan iyi değil. Gücü de 20 adımlık provadan geliyor, arkasındaki hesaptan değil: hükümlerden sonra yaptığım karşılaştırmada, aynı provaya bakan sade bir doğrusal model en az onun kadar iyi çıktı (hata 5,2'ye karşı 6,2 puan; fark ayırt edilemiyor).
