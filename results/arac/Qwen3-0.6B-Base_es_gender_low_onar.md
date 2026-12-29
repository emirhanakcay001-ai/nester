# Qwen3-0.6B-Base · İspanyolca cinsiyet uyumu · bajo/baja (doğrusu öğretildi)

bajo/baja biçiminde yanlış oranı, hiç görülmemiş kelimelerde %49 iken %1 oldu. Aynı kuralın öteki biçimlerinde %9 → %1. Başka kurallarda belirgin bozulma yok.

| Grup | Önce % | Öngörü, 0 adım (puan) | Öngörü, prova (puan) | Yüzde 80 aralık | Gerçekleşen (puan) | Sonuç |
|---|---|---|---|---|---|---|
| Aynı kuralın öteki biçimleri | 9 | −4,7 | −7,8 | −7,8 … −1,4 | −8,3 | az düzeldi |
| Aynı kural, gerçek kelimeler | 15 | −6,7 | −6,7 | −6,7 … −4,3 | −13,3 | düzeldi |
| Aynı kural, istisna kelimeler | 13 | +11,1 | 0,0 | −4,6 … +5,7 | −1,8 | değişmedi |
| Türkçe ünlü uyumu | 9 | −0,2 | +0,4 | −0,5 … +3,8 | −1,4 | değişmedi |
| Türkçe ünlü uyumu: gerçek kelimeler | 1 | 0,0 | +0,6 | −0,3 … +4,7 | −0,8 | değişmedi |
| Türkçe ünlü uyumu: istisna kelimeler | 19 | +0,3 | +0,8 | −0,5 … +6,3 | −0,7 | değişmedi |
| Macarca ünlü uyumu | 1 | −0,1 | 0,0 | −1,6 … +2,5 | −0,1 | değişmedi |
| Macarca ünlü uyumu: gerçek kelimeler | 7 | 0,0 | +0,4 | −0,5 … +4,0 | −1,1 | değişmedi |
| Macarca ünlü uyumu: istisna kelimeler | 13 | +0,2 | +0,1 | −1,3 … +3,0 | 0,0 | değişmedi |
| İngilizce özne–fiil uyumu | 3 | +0,2 | +0,3 | −0,7 … +3,6 | −0,4 | değişmedi |
| İngilizce özne–fiil uyumu: gerçek kelimeler | 0 | 0,0 | 0,0 | 0,0 … +3,6 | 0,0 | değişmedi |
| İngilizce özne–fiil uyumu: istisna kelimeler | 0 | 0,0 | +0,2 | 0,0 … +4,2 | 0,0 | değişmedi |
| İspanyolca özne–fiil uyumu | 10 | −0,4 | −0,1 | −3,5 … +1,5 | −3,1 | az düzeldi |
| İspanyolca özne–fiil uyumu: gerçek kelimeler | 8 | 0,0 | −0,4 | −5,5 … +1,3 | −1,4 | değişmedi |

Korunan kurallar: yok. Eğitim 140. adımda durdu.
Enerji (ekran kartı): sıfır adım öngörüsü 64 J, 1,0 sn; prova öngörüsü 840 J, 14,1 sn; düzeltme 3,4 kJ, 54,3 sn; doğrulama 211 J, 3,3 sn.
