İspanyolcada “Me gusta tu rundofa …” diye bir cümle başlattım. *Rundofa* uydurma bir kelime. Kelimeyi dişil kabul ettiğim için *baja* bekliyorum. [Özgün Qwen](https://huggingface.co/Qwen/Qwen3-0.6B-Base) iki seçenekten *bajo*’ya daha yüksek puan veriyor. [NEŞTER](https://huggingface.co/emirhanakcay/nester) ile yaptığım düzenlemeden sonra seçim *baja* oluyor.

Burada hem birleştirilmiş ağırlıkları hem de `adapter/` klasöründe yalnızca değişikliği paylaşıyorum. Bu tek örneğin dışına çıkıp hangi sıfatların ve hangi dillerin etkilendiğini [ölçümlerde](https://huggingface.co/datasets/emirhanakcay/nester-results) inceleyebilirsin.

### Ne değişti?

Eğitimin dışında tuttuğum kelimelerle son kontrolü Tesla T4 üzerinde yaptım. İlk iki sütun 100 cümledeki hata sayısı. Son sütun, prova sırasında tahmin ettiğim değişimi yüzde puan olarak gösteriyor. [Raporun tamamı](https://github.com/emirhanakcay001-ai/nester/blob/main/results/tool/Qwen3-0.6B-Base_es_gender_low_onar.md)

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

İngilizcedeki sayı uyumuna ayrıca baktım. Ortalamada çok az değişim var. Ama 96 cümlelik ikinci bir kontrolde yalnız *do / does* çiftine baktığımda hata oranı %6,2’den %12,5’e çıktı.

### Kendin gör

Yukarıdaki Python örneğinde iki modele de aynı cümleyi veriyorum. Kendi örneğini denemek için cümleyi değiştirip iki seçeneğin puan farkına bakabilirsin. Özgün modele yalnız 1,8 MB’lık LoRA uyarlayıcısını eklemek de mümkün.

### Nasıl yapıldı?

```bash
python -m nester.tool duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low --birlesik runs/repaired
```

- LoRA uyarlayıcısını MLP bloklarının çıkışına yerleştirdim. Rank değerini 4, öğrenme hızını 0,001, her adımda işlenen cümle sayısını 16 seçtim. Üst sınır 160 adımdı. Eğitim 140. adımda kendiliğinden durdu.
- Eğitimde, isimlerini kelime üreteciyle oluşturduğum kısa cümleleri kullandım. Modelin diğer cevaplarındaki değişimi sınırlamak için Vikipedi’den cümleler de ekledim.
- Diğer kuralların hiçbiri koruma eşiğini geçmedi.
- Ekran kartı ilk tahmin için 64 joule, düzeltme için 3,4 kilojoule harcadı.
- Temel modelin `da87bfb608c14b7cf20ba1ce41287e8de496c0cd` sürümünü kullandım. Uyarlayıcıyı ağırlıklarla birleştirip 32 bit duyarlıkla kaydettim.

Canlı sayfada bu düzeltmeyi incelemek için Qwen3 0.6B’yi, İspanyolca cinsiyet uyumunu ve *bajo / baja* çiftini seç. Yukarıdaki sayılar son kontrol için ayırdığım kelimelerden geliyor. Analiz güncellemesinde model ağırlıkları ve uyarlayıcı aynı kaldı. [Denetim ve örnek hesap](https://github.com/emirhanakcay001-ai/nester/blob/main/docs/verification.md).

### Sınırlar

Bu, 0,6 milyar parametreli bir taban model. Yalnız altı dilbilgisi kuralına baktım. Bilgi, akıl yürütme, uzun metin ve güvenlik üzerinde bir değerlendirme yapmadım. [Özgün modelin özelliklerini burada bulabilirsin](https://huggingface.co/Qwen/Qwen3-0.6B-Base).

### Lisans

Özgün model gibi Apache 2.0 (Qwen ekibi, © Alibaba Cloud); lisans metni `LICENSE` dosyasındadır. Değişen: MLP bloklarının çıkış matrisleri, `adapter/` içindeki uyarlayıcıyla. Düzeltme © 2026 Emirhan Akçay.
