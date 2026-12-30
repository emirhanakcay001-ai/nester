Bir dil modeline tek bir biçim öğret ve başka neyin oynadığını ölç: kuralın öteki biçimleri, başka bir dildeki benzer kural, konuyla ilgisi olmayan kurallar. Bu veri kümesi, böyle yan etkileri eğitimden önce öngören ve önleyen [NEŞTER](https://github.com/emirhanakcay001-ai/nester) aracının arkasındaki ölçümlerdir.

[Aracı dene](https://huggingface.co/spaces/emirhanakcay/nester) · [Film](https://youtu.be/IPmkkJhEIlk) · [Araç](https://huggingface.co/emirhanakcay/nester) · [Kod, notlar ve çalışmanın tamamı](https://github.com/emirhanakcay001-ai/nester)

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

### Nasıl okunur?

- **Kurallar**: `en_number` (*are / is*), `es_number` (*son / es*), `es_gender` (*nuevo / nueva*), `tr_harmony` (*-lar / -ler*), `hu_harmony` (*-ban / -ben*), `fi_harmony` (*-issa / -issä*).
- **Düzeltme**: bir kuralın tek biçimi LoRA uyarlayıcısıyla öğretilir (rütbe 4, en çok 160 adım). `direction`: `repair` doğru cevabı, `reverse` dayanıklılık denemesi olarak yanlış cevabı öğretir. `scope`: kuralın geri kalanının değişmesine izin verildi mi?
- **Cümle**: model, son kelimesi çoğunlukla uydurma olan `prompt` metnini okur ve `option_a` ya da `option_b` ile sürdürür. `score_*`, log p(`option_a`) − log p(`option_b`) değeridir; sıfırın üstündeyse model `option_a`yı seçer. Seçim `correct` ile aynıysa cevap doğrudur.
- **Hatalar ve değişimler** 100 cümledeki yanlış sayısıdır. `change_plain` araçsız, `change_tool` araçla yapılan düzeltmedir.
- **`relation`**: grubun düzeltilen kuralla ilişkisi (aynı kural; aynı ya da başka tür kural; aynı ya da başka dil). **`words`**: uydurma kelimeler, gerçek kelimeler ya da kuralın istisnaları.
- **`valid`**: üç düzeltme önceden yazılmış giriş koşulunu geçemedi ve hükümlere girmedi. **`counted`**: istisna kelimeler raporlanır ama onlar da hükme girmez.
- **`development_edits`**: `now_*` sütunları düzeltilmemiş modelden, `step10_*` ve `step20_*` prova sırasında okundu. `error_before` ve iki sonuç, aynı grubun başka cümlelerinden gelir.
- **Enerji** (`joule_*`), ekran kartının kendi sayacının yazdığıdır; boşta çektiği güç içindedir, işlemci, bellek ve soğutma değildir. Yalın koşusu başka satırla ortak olan 18 düzeltmede boştur.

Dokunulmamış kayıtlar `raw/` klasöründedir: her düzeltme için ayarları, saatleri ve sürümleri taşıyan bir JSON, bütün puanları taşıyan bir NPZ dosyası. `raw/tool_test/karar.md` ve `raw/first_experiment/karar.md` hüküm sayfalarıdır. `tool_test_items` tablosunun 648 bin satırının hepsi, tablolar kurulurken bu kayıtlarla karşılaştırıldı.

### Sınırlar

İkinci sınamada on sekiz, birincide beş model; en çok 5 milyar parametre; tek bir düzeltme yöntemi; çoğu uydurma kelimelerle altı dilbilgisi kuralı. Sayılar bilgiler, görüşler ya da güvenlik için bir şey söylemez. Tasarım, koşular ve çözümleme projenin içinde yapıldı; dışarıdan kimse henüz yinelemedi.

### Lisans ve kaynak gösterme

CC BY 4.0, © 2026 Emirhan Akçay. Cümleler proje için yazılmış bir üreteçten gelir; içinde bir dil modelinin yazdığı metin ya da kişisel veri yoktur. Ölçülen modeller sahiplerinindir ve bu kümenin parçası değildir. Kaynak gösterirken İngilizce bölümün sonundaki BibTeX kaydını kullanabilirsin.
