### Düğmeye basınca ne oluyor?

1. **Önce hatayı ölçüyorum.** *Me gusta tu tilvoba …* cümlesinin devamında model *alto* mu der, *alta* mı? *Tilvoba* bu deney için türettiğim bir kelime. Dişil kabul ettiğim için beklediğim cevap *alta*.
2. **İki tahmin yapıyorum.** İlkinde modelin ağırlıklarına dokunmadan, daha önce sonuna kadar izlediğim 123 düzenlemeden yararlanıyorum. Sonra ilk 20 eğitim adımını deniyor ve yeni ölçümlerle tahmini güncelliyorum.
3. **Riskli kuralları koruyorum.** Bir kuralda hata sayısının 100 cümlede en az 5 artma olasılığı %20’ye ulaştığında o kuraldan örnekleri de eğitime katıyorum. Yalnız hatayı artıran yöndeki kaymayı cezalandırıyorum.
4. **Düzeltmeyi uyguluyorum.** Tek bir biçimi küçük bir LoRA uyarlayıcısıyla öğretiyorum. Rank değeri 4, üst sınır 160 adım. Hedef öğrenilince ve izlediğim gruplardaki değişim durulunca eğitim erken bitebiliyor.
5. **Yeni kelimelerle kontrol ediyorum.** Eğitimde, tahminde ve korumada kullanmadığım kelimelerle son bir ölçüm alıyorum. Grafikte tahminin yanına bu sonucu koyuyorum.

### Bu sonuçları nasıl okumalı?

Beş dilde altı dilbilgisi kuralını ölçtüm. Bilgi doğruluğu, görüşler ve güvenlik bu deneyin kapsamı dışında. Denediğim en büyük model yaklaşık 5 milyar parametreliydi. Başka eğitim yöntemleri ve daha büyük modeller için aynı sonucu bekleyip bekleyemeyeceğimi bilmiyorum. Çalışma henüz bağımsız olarak tekrarlanmadı.

### Kendi bilgisayarında çalıştır

```bash
hf download emirhanakcay/nester --local-dir nester
cd nester
python -m pip install -e ".[llm]"
python -m nester.tool teshis --model Qwen/Qwen3-0.6B-Base
```

Bu sayfada paylaşımlı ekran kartı kullandığım için enerji ölçmüyorum. Kendi bilgisayarında kartın enerji sayacına erişilebiliyorsa raporda joule değerini de görebilirsin.

### Kaynak göster

Emirhan Akçay, [*NEŞTER*](https://github.com/emirhanakcay001-ai/nester), 2026.
