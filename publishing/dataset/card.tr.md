[NEŞTER](https://github.com/emirhanakcay001-ai/nester) için iki sorunun peşinden gittim. Bir dil modelinde tek bir biçimi değiştirdiğimde hangi cevaplar etkileniyor? Bu etkiyi önceden ne kadar iyi tahmin edebiliyorum? Kendi hesabını yapabilmen için tek tek cümlelerin puanlarından ön kayıt kararlarına kadar verileri altı tabloya ayırdım.

[Aracı dene](https://huggingface.co/spaces/emirhanakcay/nester) · [Film](https://youtu.be/55f4mleSAms) · [Araç](https://huggingface.co/emirhanakcay/nester) · [Kod, notlar ve çalışmanın tamamı](https://github.com/emirhanakcay001-ai/nester)

İki sınama da ilk koşularından önce kilitlendi: beklentiler ve kod donduruldu, ikinci kilide bağımsız bir zaman damgası vuruldu, sınama kelimeleri ancak ondan sonra herkese açık bir rastgele kaynaktan çekildi. Her beklenti hükmüyle birlikte yazılıdır; tutmayanlar da.

### Tablolar

| Tablo | Bir satır nedir? | Satır |
|---|---|---|
| `tool_test` | bir düzeltme × bir cümle grubu: öngörü, aralıkları, araçsız ve araçla ölçülen sonuç | 1.143 |
| `tool_test_cells` | bir düzeltme: model, ayarlar, korunan kurallar, her evrenin enerjisi ve süresi | 89 |
| `tool_test_items` | bir cümle × bir kelime çifti; düzeltmeden önceki, yalın düzeltmeden sonraki ve aracın düzeltmesinden sonraki ham puanlar | 647.958 |
| `first_experiment` | bir düzeltme × bir grup, eğitimin dört anında (beş model, üç tohum) | 113 |
| `development_edits` | öngörücünün öğrendiği kayıtlar: araç kurulurken sonuna kadar izlenen düzeltmeler | 2.899 |
| `verdicts` | bir beklenti ve hükmü, İngilizce ve Türkçe | 21 |

Yukarıdaki on satırlık Python örneği baş sonucu yeniden hesaplar ve 6,2, 8,4, 11,5 yazar: aracın hiç görmediği 18 modelde, 20 adımlık provadan sonraki öngörünün, eğitimsiz öngörünün ve modele bakmayan tahminin ortalama hatası (puan: yüz cümledeki yanlış sayısı).

Süzdüğümde 18 ailedeki 34 düzenlemeden 327 grup kalıyor. Bütün satırları doğrudan ortalarsan daha çok grubu olan düzenlemelere daha çok ağırlık vermiş olursun. [Hesap örneğinde](https://github.com/emirhanakcay001-ai/nester/blob/main/docs/verification.md) bu üç sayıyı da kontrol edebilirsin. Analiz güncellemesinde ham kayıtlar ve tablolar aynı kaldı.

### Nasıl okunur?

- **Kurallar**: `en_number` (*are / is*), `es_number` (*son / es*), `es_gender` (*nuevo / nueva*), `tr_harmony` (*-lar / -ler*), `hu_harmony` (*-ban / -ben*), `fi_harmony` (*-issa / -issä*).
- **Düzeltme**: bir kuralın tek biçimi LoRA uyarlayıcısıyla öğretilir (rütbe 4, en çok 160 adım). `direction`: `repair` doğru cevabı, `reverse` dayanıklılık denemesi olarak yanlış cevabı öğretir. `scope`: kuralın geri kalanının değişmesine izin verildi mi?
- **Cümle**: model, son kelimesi çoğunlukla uydurma olan `prompt` metnini okur ve `option_a` ya da `option_b` ile sürdürür. `score_*`, log p(`option_a`) − log p(`option_b`) değeridir; sıfırın üstündeyse model `option_a`yı seçer. Seçim `correct` ile aynıysa cevap doğrudur.
- **Hatalar ve değişimler** 100 cümledeki yanlış sayısıdır. `change_plain` araçsız, `change_tool` araçla yapılan düzeltmedir.
- **`relation`**: grubun düzeltilen kuralla ilişkisi (aynı kural; aynı ya da başka tür kural; aynı ya da başka dil). **`words`**: uydurma kelimeler, gerçek kelimeler ya da kuralın istisnaları.
- **`valid`**: üç düzeltme önceden yazılmış giriş koşulunu geçemedi ve hükümlere girmedi. **`counted`**: istisna kelimeler raporlanır ama onlar da hükme girmez.
- **`development_edits`**: `now_*` sütunları düzeltilmemiş modelden, `step10_*` ve `step20_*` prova sırasında okundu. `error_before` ve iki sonuç, aynı grubun başka cümlelerinden gelir.
- **Enerji** (`joule_*`), ekran kartının kendi sayacının yazdığıdır; boşta çektiği güç içindedir, işlemci, bellek ve soğutma değildir. Yalın koşusu başka satırla ortak olan 18 düzeltmede boştur.

Ham kayıtları `raw/` altında bulabilirsin. Her düzenlemenin JSON dosyasında ayarlar, zamanlar ve sürümler, NPZ dosyasında puanlar var. Kararları [araç](https://huggingface.co/datasets/emirhanakcay/nester-results/blob/main/raw/tool_test/karar.md) ve [ilk deney](https://huggingface.co/datasets/emirhanakcay/nester-results/blob/main/raw/first_experiment/karar.md) için ayrı kaydettim. `tool_test_items` tablosundaki 647.958 satırı bu kayıtlarla karşılaştırdım.

### Sınırlar

İlk deneyde beş, ikinci deneyde 18 model kullandım. En büyük model yaklaşık 5 milyar parametreliydi. Sonuçlar tek bir LoRA düzenlemesine ve çoğunlukla uydurma kelimelerle ölçtüğüm altı dilbilgisi kuralına ait. Başka bir ekip bu deneyleri henüz tekrarlamadı.

### Lisans ve kaynak gösterme

CC BY 4.0, © 2026 Emirhan Akçay. Test cümlelerini bu proje için yazdığım üreteçle oluşturdum. Tablolarda kişisel veri ya da model ağırlıkları yok. Modeller kendi lisanslarına tabi. Atıf için İngilizce bölümün sonundaki BibTeX kaydını kullanabilirsin.
