**Bir modeli düzeltirken başka hangi cevaplarını değiştiriyorum?** Bunu görmek için NEŞTER’i geliştirdim. Örneğin İspanyolcada *bajo / baja* seçimini düzeltirken diğer sıfatlara ve İngilizcedeki fiillere ne olacağını aynı raporda izleyebiliyorum.

[**Tarayıcıda dene**](https://huggingface.co/spaces/emirhanakcay/nester) · [Film](https://youtu.be/55f4mleSAms) · [Kod ve çalışmanın tamamı](https://github.com/emirhanakcay001-ai/nester) · [Ölçümler](https://huggingface.co/datasets/emirhanakcay/nester-results) · [Bununla onarılmış bir model](https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender)

Bu paket `nester` kodunu, tahminde kullandığım sabit tabloyu ve beş dildeki kontrol cümlelerini içeriyor. Çalıştırmak istediğin modeli komutta seçiyorsun. Ağırlıkları ilk çalıştırmada indiriliyor.

![Aracın hiç görmediği 18 modelde öngörü ve gerçekleşen](https://huggingface.co/emirhanakcay/nester/resolve/main/figures/forecast_tr.png)

### Hızlı başlangıç

```bash
hf download emirhanakcay/nester --local-dir nester
cd nester
pip install -e ".[llm]"
```

Hangi kural bozuk?

```bash
python -m nester.tool teshis --model Qwen/Qwen3-0.6B-Base
```

Düzeltirsem ne olur? Hiç eğitim adımı atmadan öngörmek için `--sifir` ekle.

```bash
python -m nester.tool ongor --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

Düzelt ve doğrula:

```bash
python -m nester.tool duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

Son komut `runs/` klasörüne bir rapor (HTML ve Markdown), bir JSON kaydı ve PEFT biçiminde bir LoRA uyarlayıcısı yazar. NVIDIA kartında, Apple işlemcisinde ve daha yavaş olarak sıradan işlemcide çalışır. Komutlar ve raporlar Türkçedir; `--yon ters` bilerek yanlış cevabı öğretir, `--kapsam bicim` yalnız o biçimi değiştirir. Python'dan kullanım örneği yukarıdaki İngilizce bölümdedir.

### Öngörücü

Tahmin için 13 model ailesinde sonuna kadar izlediğim 123 düzenlemeden 2.899 gözlem topladım. Her cümle grubunda modelin ilk hâlinden sekiz ölçüm alıyorum. Örneğin kaç kez yanılıyor, iki cevaba verdiği puanlar birbirine ne kadar yakın, puanlar biraz değişse kaç cevap tersine döner? İlk 20 adımdan sonra aynı ölçümleri tekrarlayıp tahmini güncelliyorum. Kullandığım Gauss süreci, 100 cümledeki hata sayısının ne kadar değişeceğini %80 ve %95 tahmin aralıklarıyla veriyor. Hatanın en az 5 puan artma olasılığı %20’ye ulaşırsa o kuralı korumaya alıyorum.

### 18 modelde ne gördüm?

Testten önce kodu, seçim ölçütlerini ve beklentilerimi zaman damgasıyla kaydettim. Test kelimeleri daha sonra yayımlanan bir çekiliş değerinden türetildi. 89 denemenin 86’sı değerlendirme koşullarını geçti. Aşağıdaki değişimleri 100 cümle başına yanlış sayısıyla ifade ediyorum.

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

![Aynı düzeltme, araçsız ve araçla](https://huggingface.co/emirhanakcay/nester/resolve/main/figures/protection_tr.png)

6,2 puanlık hata, modelin bildiği bir kuralı ters öğrettiğim denemelere ait. Gerçek hataları onarırken provanın hatası 2,5 puan, grup ortalamasınınki 2,8 puandı. Aradaki farkın aralığı sıfırı içeriyor. [Denetim ve örnek hesap](https://github.com/emirhanakcay001-ai/nester/blob/main/docs/verification.md).

### Sınırlar

- Beş dilde altı dilbilgisi kuralını, uydurma kelimelerle izler. Bilgiler, görüşler ya da güvenlik için bir şey söylemez.
- Tek bir düzeltme tarifi (LoRA, rütbe 4, en çok 160 adım) ve en çok 5 milyar parametreli modeller. Başka yöntemler ve daha büyük modeller sınanmadı.
- En ağır bozulmaları olduğundan küçük söyler: 60 puan ve üstü bozulan altı grup için öngörü ortalama 36 puandı. Araç altısını da riskli bulup korudu.
- Onarımda etkiler küçüktür; orada öngörü, benzer grupların basit ortalamasından daha iyi değildir.
- Sonuçları gördükten sonra aynı 20 adımla bir de doğrusal model denedim. Hatası 5,2 puandı. NEŞTER’de bu değer 6,2 puan. Eğitim yapmadığım karşılaştırmada NEŞTER’in hatası 8,4 puan, aynı kural çiftinin geçmiş ortalamasının hatası 8,8 puandı. İki karşılaştırmada da farkı güvenilir biçimde ayırt edemedim.
- Bütün adımları çalıştırdığımda ekran kartı, korumasız tek bir düzenleme ve ölçümün 1,11 katı enerji harcadı (aralık 0,97–1,24). Tahminden sonra düzenlemeyi yapıp yapmamaya karar verebilirsin.
- Çalışmayı proje dışından kimse incelemedi, deneyi yinelemedi.

### Lisans ve kaynak gösterme

Kod ve öngörücü MIT lisanslıdır, © 2026 Emirhan Akçay. `data/neutral/` içindeki cümleler Vikipedi katkıcılarınındır (CC BY-SA 3.0 ve GFDL). Kaynak gösterirken İngilizce bölümün sonundaki BibTeX kaydını kullanabilirsin.
