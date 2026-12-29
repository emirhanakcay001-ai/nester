### Düğmeye basınca ne oluyor?

1. **Bakar.** Model, son kelimesi uydurma olan kısa cümleleri tamamlar: *Me gusta tu tilvoba* … *alto* mu, *alta* mı? Doğru cevap kuraldan çıkar; model kelimeyi ezberlemiş olamaz.
2. **Öngörür.** Araç modeli, daha önce sonuna kadar izlediği 123 düzeltmeyle karşılaştırır ve her cümle grubunun ne kadar oynayacağını bir aralıkla söyler. Sonra düzeltmenin ilk 20 adımını prova olarak atar ve yeniden söyler.
3. **Korur.** En az 5 puan bozulma olasılığı yüzde 20 ve üstünde olan kural korunacaklar listesine girer. Düzeltme o kuralın cümleleriyle birlikte eğitilir ve yalnız zararlı yöndeki kayma cezalandırılır.
4. **Düzeltir.** Tek biçim, küçük bir uyarlayıcıyla öğretilir (LoRA, rütbe 4, en çok 160 adım). Biçim öğrenilip izlenenler yerinde kalınca erken durur.
5. **Denetler.** Sonuç, önceki adımların hiç bakmadığı kelimelerde ölçülür.

### Neyi yapmıyor?

Beş dilde altı dilbilgisi kuralını izler. Bilgiler, görüşler ya da güvenlik için, başka eğitim yöntemleri için, 5 milyar parametreden çok daha büyük modeller için bir şey söylemez. Çalışmayı proje dışından kimse incelemedi, deneyi yinelemedi.

### Kendi bilgisayarında çalıştır

```bash
hf download emirhanakcay/nester --local-dir nester
cd nester && pip install -e ".[llm]"
python -m nester.arac teshis --model Qwen/Qwen3-0.6B-Base
```

Joule, ekran kartı senin olunca ölçülür; bu paylaşımlı kartta ölçülemiyor.

### Kaynak göster

Emirhan Akçay, *NEŞTER*, 2026. https://github.com/emirhanakcay001-ai/nester
