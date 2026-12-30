[Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base), hiç görmediği isimlerin neredeyse yarısından sonra *bajo / baja* seçimini yanlış yapıyordu. Bu modele yalnız o biçim öğretildi; bunu bir düzeltmenin yan etkilerini önceden söyleyen [NEŞTER](https://huggingface.co/emirhanakcay/nester) aracı yaptı. Hata gitti, kuralın hiç gösterilmeyen öteki biçimleri de düzeldi, başka kurallar yerinde kaldı. Aracın arkasındaki ölçümler: [emirhanakcay/nester-results](https://huggingface.co/datasets/emirhanakcay/nester-results).

Bu, küçük ve denetlenmiş bir onarımın örneğidir; genel olarak daha iyi bir model değildir.

### Ne değişti?

100 cümledeki yanlış sayısı; düzeltmenin hiçbir adımının bakmadığı uydurma kelimelerle ölçüldü (Tesla T4, yarım duyarlık; [raporun tamamı](https://github.com/emirhanakcay001-ai/nester/blob/main/results/arac/Qwen3-0.6B-Base_es_gender_low_onar.md)):

| | Özgün | Onarılmış | Değişimin öngörüsü |
|---|---|---|---|
| ***bajo / baja*, öğretilen biçim** | 49 | 1 | |
| Aynı kuralın öteki biçimleri (*nuevo / nueva*, *alto / alta* …), hiç gösterilmedi | 9,4 | 1,1 | −7,8 |
| Aynı kural, gerçek kelimeler | 15,0 | 1,7 | −6,7 |
| Aynı kural, istisnalar (*el problema* …) | 12,7 | 10,9 | 0,0 |
| İspanyolca sayı uyumu | 9,9 | 6,8 | −0,1 |
| İngilizce sayı uyumu | 3,4 | 3,0 | +0,3 |
| Türkçe ünlü uyumu | 9,0 | 7,6 | +0,4 |
| Macarca ünlü uyumu | 0,8 | 0,6 | 0,0 |

Ortalamalar ayrıntıyı saklar: 96 cümlelik ikinci bir kümede İngilizce *do / does* çiftinde yanlış 100 cümlede 6,2'den 12,5'e çıktı; oysa kuralın ortalaması neredeyse hiç oynamadı.

### Kendin gör

*Rundofa* diye bir kelime yok. *Tu*'dan sonra gelip -a ile bittiği için İspanyolca bilen biri *baja* bekler. Yukarıdaki Python örneği iki modele de bu cümleyi sorar: özgün model *bajo*, onarılmış model *baja* der. Onarım ayrıca 1,8 MB'lık bir LoRA uyarlayıcısı olarak `adapter/` klasöründedir; özgün modele takılabilir.

### Nasıl yapıldı?

```bash
python -m nester.arac duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low --birlesik onarilmis
```

- LoRA, rütbe 4, MLP bloklarının çıkışında; öğrenme hızı 0,001; 16 cümlelik kümeler. En çok 160 adımın 140'ıncısında kendiliğinden durdu.
- Eğitim verisi: ismi bir üretecin uydurduğu kısa cümleler ve modelin geri kalanını yerinde tutan sıradan Vikipedi cümleleri. Bir dil modelinin yazdığı metin kullanılmadı.
- Öngörü başka hiçbir kuralı riskli bulmadı; bu yüzden korunacak bir şey yoktu.
- Ekran kartında enerji: eğitimsiz öngörü 64 joule, düzeltme 3,4 kilojoule.
- Uyarlayıcı ağırlıklara katıldı ve ölçüldüğü gibi 32 bit duyarlıkla saklandı.

### Sınırlar

0,6 milyar parametreli bir taban modeldir ve [özgün modelin](https://huggingface.co/Qwen/Qwen3-0.6B-Base) sınırlarını taşır. Yalnız yukarıdaki altı kurala bakıldı. Bilgi, akıl yürütme, uzun metin ve güvenlik ölçülmedi; bunların daha iyi değil, eskisi gibi olmasını bekle.

### Lisans

Özgün model gibi Apache 2.0 (Qwen ekibi, © Alibaba Cloud); lisans metni `LICENSE` dosyasındadır. Değişen: MLP bloklarının çıkış matrisleri, `adapter/` içindeki uyarlayıcıyla. Düzeltme © 2026 Emirhan Akçay.
