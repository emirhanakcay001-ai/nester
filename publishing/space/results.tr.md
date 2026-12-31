### Bir düzeltme nereye kadar yayılıyor?

İlk deneyde beş modelde 15 model ve kural eşleşmesine baktım. Bir biçimin tersini öğrettiğimde hepsinde aynı kuralın başka biçimleri de bozuldu. Dille kural türünün ayrı ayrı etkisini gördüm. İlgisiz kurallardaki sonuçlar karışıktı ve anlık tahminin basit ortalamadan üstün olduğunu gösteremedim.

### NEŞTER ile ne kadarını önceden görebildim?

İkinci deneyde daha önce kullanmadığım 18 modelde 89 düzenleme yaptım. Bunların 86’sı önceden belirlediğim koşulları geçti. Puanları 100 cümledeki yanlış sayısının değişimi olarak okuyabilirsin.

| Neyi ölçtüm? | Sonuç |
|---|---|
| 20 adımlık provadan sonra tahmin hatası | 6,2 puan. Benzer grupların ortalaması 11,5 puan. Prova 18 modelin 18’inde daha isabetliydi. |
| Eğitim adımı atmadan tahmin hatası | 8,4 puan. Ortalamayı 18 modelin 15’inde geçti. |
| %95’lik aralığın kapsaması | **%87 ile hedefin altında kaldı.** En az %88 bekliyordum. |
| Gerçek hataların onarımı | Öğretilen biçimde hata %31,7’den %0,3’e indi. Diğer biçimlerde azalma 14,5 puandı (aralık 11,6–17,4). |
| Ters öğretmede riskli kuralları koruma | Koruma kapalıyken hata 16,2 puan arttı. Açıkken 7,8 puan azaldı. |
| Onarımın diğer kurallara etkisi | Grupların %0,8’inde hata en az 5 puan arttı. |
| Korumasız düzenleme ve ölçüme göre GPU enerjisi | Eğitimsiz tahmin %2,5, kısa prova %25,1 harcadı. |
| Değişikliği tek biçimle sınırlama | Diğer biçimlerde hata koruma olmadan 73,7 puan arttı. NEŞTER ile değişim −0,4 puandı. |

### Tahminin sınırı

Sonuçları gördükten sonra aynı provayı basit bir doğrusal modelle değerlendirdim. Tahmin hatası 5,2 puandı. NEŞTER’deki 6,2 puanla arasındaki fark belirsizlik aralığının içindeydi. En büyük bozulmaların boyutunu da olduğundan küçük tahmin ettim.

[İlk deney](https://github.com/emirhanakcay001-ai/nester/blob/main/results/bench-confirm/karar.md) · [Araç testi](https://github.com/emirhanakcay001-ai/nester/blob/main/results/tool-evaluation/karar.md) · [Ek karşılaştırmalar](https://github.com/emirhanakcay001-ai/nester/blob/main/results/tool-evaluation/taban.md)
