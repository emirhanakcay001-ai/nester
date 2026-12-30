**Bir düzeltmenin neyi bozacağını, düzeltmeden önce gör.** Bir dil modeline tek bir biçim öğretince değişiklik çoğu zaman orada kalmaz: kuralın geri kalanı da, başka bir dildeki benzer kural da oynar. NEŞTER bu yan etkileri eğitimden önce öngörür, riskli bulduğu kuralları korur, düzeltmeyi yapar ve öngörüsünü kimsenin bakmadığı kelimelerde sınar.

[**Tarayıcıda dene**](https://huggingface.co/spaces/emirhanakcay/nester) · [Film](https://youtu.be/55f4mleSAms) · [Kod ve çalışmanın tamamı](https://github.com/emirhanakcay001-ai/nester) · [Ölçümler](https://huggingface.co/datasets/emirhanakcay/nester-results) · [Bununla onarılmış bir model](https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender)

Bu depoda yalnız araç var: `nester` paketi, donmuş öngörücüsü (`nester/arac/ongoru_tablosu.npz`) ve gerek duyduğu sıradan cümleler. İçinde model ağırlığı yoktur; adını verdiğin nedensel dil modeliyle çalışır.

![Aracın hiç görmediği 18 modelde öngörü ve gerçekleşen](https://huggingface.co/emirhanakcay/nester/resolve/main/figures/forecast_tr.png)

### Hızlı başlangıç

```bash
hf download emirhanakcay/nester --local-dir nester
cd nester
pip install -e ".[llm]"
```

Hangi kural bozuk?

```bash
python -m nester.arac teshis --model Qwen/Qwen3-0.6B-Base
```

Düzeltirsem ne olur? Hiç eğitim adımı atmadan öngörmek için `--sifir` ekle.

```bash
python -m nester.arac ongor --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

Düzelt ve doğrula:

```bash
python -m nester.arac duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
```

Son komut `results/arac/` klasörüne bir rapor (HTML ve Markdown), bir JSON kaydı ve PEFT biçiminde bir LoRA uyarlayıcısı yazar. NVIDIA kartında, Apple işlemcisinde ve daha yavaş olarak sıradan işlemcide çalışır. Komutlar ve raporlar Türkçedir; `--yon ters` bilerek yanlış cevabı öğretir, `--kapsam bicim` yalnız o biçimi değiştirir. Python'dan kullanım örneği yukarıdaki İngilizce bölümdedir.

### Öngörücü

13 model ailesinde sonuna kadar izlenmiş 123 düzeltmenin 2.899 gözlemi üzerine kurulu bir Gauss süreci. Her cümle grubu için, düzeltilmemiş modelden sekiz sayı okur (model ne sıklıkla yanılıyor, iki cevap birbirinden ne kadar ayrı duruyor, küçük bir itişle kaç cümle döner); 20 adımlık provadan sonra aynı sayıların ne kadar oynadığına da bakar. Sonuç olarak yüz cümledeki yanlış sayısının değişimini yüzde 80 ve yüzde 95 aralıklarıyla, bir de 5 puan ve üstü bozulma olasılığını verir. Bu olasılık en az yüzde 20 ise kural korunur.

### Ne kadar iyi?

Kod ve beklentiler bağımsız bir zaman damgasıyla kilitlendi, kelimeleri herkese açık bir rastgele kaynak seçti. Araç sonra hiç görmediği 18 modelde koştu: Gemma 4, Qwen3.5, Ministral 3, Apertus 1.1, Granite 4.1, SmolLM3 ve ötekiler; toplam 89 düzeltme. "Puan", yüz cümledeki yanlış sayısının değişimidir.

| Beklenti | Hüküm |
|---|---|
| Provadan sonra sonuç öngörülebilir | doğrulandı: hata 6,2 puan, benzer grupların ortalamasınınki 11,5; 18 modelin 18'inde daha iyi |
| Hiç eğitim yapmadan da öngörülebilir | doğrulandı: hata 8,4 puan; 18 modelin 15'inde daha iyi |
| Öngörünün hata payı dürüst | **doğrulanmadı**: yüzde 95'lik aralık yüzde 87 tuttu, en az 88 gerekiyordu |
| Gerçek hata onarılır, onarım hiç gösterilmeyen biçimlere de yayılır | doğrulandı: öğretilen biçimde yanlış %31,7 → %0,3; ötekilerde 14,5 [11,6; 17,4] puan daha az |
| Öngörünün seçtiği koruma zararı önler | doğrulandı: korunan kurallar araçsız 16,2 puan bozuldu, araçla 7,8 puan düzeldi |
| Onarım başka kurallara zarar vermez | doğrulandı: grupların yüzde 0,8'i 5 puan ya da daha çok kötüleşti |
| Öngörmek, denemekten çok daha az enerji ister | doğrulandı: sıfır adımda yüzde 2,5'i, provayla yüzde 25,1'i |
| İstenirse yalnız tek biçim değişir | doğrulandı: kuralın geri kalanı araçsız 73,7 puan bozuldu, araçla yerinde kaldı (−0,4) |

![Aynı düzeltme, araçsız ve araçla](https://huggingface.co/emirhanakcay/nester/resolve/main/figures/protection_tr.png)

### Sınırlar

- Beş dilde altı dilbilgisi kuralını, uydurma kelimelerle izler. Bilgiler, görüşler ya da güvenlik için bir şey söylemez.
- Tek bir düzeltme tarifi (LoRA, rütbe 4, en çok 160 adım) ve en çok 5 milyar parametreli modeller. Başka yöntemler ve daha büyük modeller sınanmadı.
- En ağır bozulmaları olduğundan küçük söyler: 60 puan ve üstü bozulan altı grup için öngörü ortalama 36 puandı. Araç altısını da riskli bulup korudu.
- Onarımda etkiler küçüktür; orada öngörü, benzer grupların basit ortalamasından daha iyi değildir.
- Öngörünün gücü 20 adımlık provadan gelir, arkasındaki Gauss sürecinden değil. Hükümlerden sonra yapılan karşılaştırmada, aynı provaya bakan sade bir doğrusal model en az onun kadar iyi çıktı (hata 5,2'ye karşı 6,2 puan, fark ayırt edilemiyor); sıfır adım öngörüsü de aynı kural çiftinin geçmiş ortalamasından ayırt edilemedi (8,4'e karşı 8,8).
- Bütün işlem, korumasız tek bir denemenin 1,11 [0,97; 1,24] katı enerji harcar. Kazanç, sonucu denemeden önce bilmekten gelir.
- Çalışmayı proje dışından kimse incelemedi, deneyi yinelemedi.

### Lisans ve kaynak gösterme

Kod ve öngörücü MIT lisanslıdır, © 2026 Emirhan Akçay. `data/neutral/` içindeki cümleler Vikipedi katkıcılarınındır (CC BY-SA 3.0 ve GFDL). Kaynak gösterirken İngilizce bölümün sonundaki BibTeX kaydını kullanabilirsin.
