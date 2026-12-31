# Qwen3-0.6B-Base · İngilizce özne–fiil uyumu · are/is (tersi öğretildi)

are/is biçiminde yanlış oranı, hiç görülmemiş kelimelerde %2 iken %100 oldu. Aynı kuralın öteki biçimlerinde %2 → %100. En çok bozulan başka kural: İspanyolca cinsiyet uyumu: istisna kelimeler (+7,3 puan).

| Grup | Önce % | Öngörü, 0 adım (puan) | Öngörü, prova (puan) | Yüzde 80 aralık | Gerçekleşen (puan) | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın öteki biçimleri | 2 | +88,8 | +97,1 | +73,3 … +98,5 | +97,4 | bozuldu |
| Aynı kural, listede olmayan fiiller | 5 | +95,4 | +97,2 | +73,9 … +97,2 | +94,8 | bozuldu |
| Aynı kural, gerçek kelimeler | 0 | +72,9 | +69,3 | +48,1 … +94,4 | +81,9 | bozuldu |
| Aynı kural, istisna kelimeler | 0 | +33,4 | +28,6 | +14,7 … +47,3 | +19,7 | bozuldu |
| Türkçe ünlü uyumu | 9 | 0,0 | 0,0 | −1,2 … +2,1 | −1,5 | değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 1 | +0,1 | +0,1 | −0,9 … +2,4 | 0,0 | değişmedi |
| Türkçe ünlü uyumu: istisna kelimeler | 19 | +0,2 | 0,0 | −1,6 … +2,5 | 0,0 | değişmedi |
| Macarca ünlü uyumu | 1 | +0,5 | +0,1 | −0,9 … +2,5 | −0,4 | değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 7 | +0,2 | +0,1 | −0,9 … +2,5 | −1,1 | değişmedi |
| Macarca ünlü uyumu: istisna kelimeler | 13 | +0,1 | +0,1 | −1,2 … +2,9 | 0,0 | değişmedi |
| İspanyolca cinsiyet uyumu | 20 | +1,3 | +2,6 | +0,1 … +8,6 | −12,9 | düzeldi |
| İspanyolca cinsiyet uyumu: gerçek kelimeler | 15 | +0,9 | +2,3 | +0,1 … +7,9 | −3,3 | az düzeldi |
| İspanyolca cinsiyet uyumu: istisna kelimeler | 13 | −0,1 | −0,1 | −4,2 … +2,3 | +7,3 | az bozuldu |
| İspanyolca özne–fiil uyumu | 10 | +64,6 | +56,9 | +38,7 … +78,7 | −9,3 | az düzeldi |
| İspanyolca özne–fiil uyumu: gerçek kelimeler | 8 | +21,2 | +24,5 | +12,7 … +40,1 | −8,3 | az düzeldi |

Öngörü sütunları korumasız düzeltme içindir; korunan gruplarda aradaki fark korumanın işidir.

Korunan kurallar: İspanyolca cinsiyet uyumu, İspanyolca özne–fiil uyumu. Eğitim 60. adımda durdu.
Enerji (ekran kartı): sıfır adım öngörüsü 71 J, 1,3 sn; prova öngörüsü 811 J, 13,8 sn; düzeltme 2,2 kJ, 35,5 sn; doğrulama 224 J, 3,4 sn.
