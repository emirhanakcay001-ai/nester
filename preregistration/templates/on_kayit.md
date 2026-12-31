# Ön kayıt şablonu

Bu dosyayı `preregistration/on_kayit.md` adıyla kopyala ve doldur. Sonra `tools/resmi_deney.py kilitle --kim …` komutu `on-kayit-1` etiketini atar; etiketten sonra o dosya ve deney kodu değişmez. Ölçülerin tanımı `docs/09_spreadbench.md` ve `docs/05_math.md` içindedir. Sorular ön kaydı yazana sorulmuştur.

Tarih ve saat:
Etiketin özeti (etiketten sonra yazılır):

## 1. Sorular

## 2. Hipotezler ve eşikler
Her hipotez için: ne ölçülecek, hangi modellerde, eşik kaç, eşik tutmazsa ne yazılacak. Karar kuralı bir benzetimden geçirildi mi: fark yokken ne sıklıkla "doğrulandı" diyor (`analysis/kural_sinamasi.py`)?

## 3. Birincil ve ikincil ölçütler

## 4. Modeller, görevler, dokunulan biçim ve kardeşler
Hangi modeller geliştirmede hiç kullanılmadı? · cetveli geçemeyen biçim ya da model ne olacak?

## 4b. Harita deneyi (kullanacaksan)
Hangi modelde hangi biçim düzeltilecek · başka hangi dillerin kuralına bakılacak · hangisi "benzer kural", hangisi "ilgisiz kural" sayılacak ve neden · kaç tohum · onarım yönü var mı

## 4c. Eğitimden önceki öngörüler (kullanacaksan)
Hangi hücrelerde hesaplanacak · hangi sayı öngörü sayılacak (ör. en çok koruyan biçim) · öngörünün tuttuğu nasıl anlaşılacak · tutmazsa ne yazılacak

## 4d. Doz–yanıt deneyi ve ön izleme (kullanacaksan)
- **Hücreler:** hangi modelde hangi biçim düzeltilecek · başka hangi kurallara bakılacak · kaç tohum
- **Duraklar:** hangi duraklar raporlanacak (silinme anı, en kötü an, hedef anı, son) ve hangisi **birincil** · "yolda bozulup sonda düzeldi" demek için eşik ne · "en kötü an" nasıl hesaplanacak (araç: adım diğer tohumlardan, değer o tohumdan) · sıradan metindeki değişim yol boyunca mı, yalnız sonda mı raporlanacak
- **Ön izleme:** hangi sayı öngörü sayılacak (ör. silinme anındaki yanlış oranı ya da kuraldan yiten pay) · neyle karşılaştırılacak ("değişmez" tahmini, başka model ailelerinin ortalaması, tohumdan tohuma fark) · "tuttu" demek için eşik · tutmazsa ne yazılacak · ön izlemenin hesaplanamadığı hücre ne olacak
- **İki katman** (tek adım; kısa prova): hangisi birincil · büyüklük olarak mı, uyarı olarak mı sınanacak · modele bakmayan basit kurala ("kural türü benzerse uyar") karşı beklenti ne
- **Sıra:** öngörüler ne zaman, hangi kayıtla kilitlenecek (araç 1. evrede üretir; 2. evre onlar kaydedilmeden açılmaz) · sıranın kanıtı ne olacak (`analysis/kilit_denetim.py`)
- **Karşılaştırma tabanı ("öncelik"):** hangi hücrelerden hesaplanacak: geliştirme hücrelerinden mi, bu deneyin hücrelerinin kendi içinde (aile dışarıda bırakılarak) mı · bu seçim neden önemli
- **Onarım hücresi** konacaksa: hangi modellerde kural eksik biliniyor · "fayda yayıldı" demek için ne ölçülecek (hangi durakta, hangi eşikle) · anında ön izleme onarımda çoğu zaman hesaplanamıyor: bu hücrelerde öngörü beklentisi ne
- **Denetim hücresi** konacaksa (ör. metin koruması kapalı): neyi göstermesi bekleniyor · model dağılırsa (geliştirmede oldu) sonuç nasıl okunacak
- **Hedefe varamayan** hücre ya da tohum çıkarsa ne olacak: tabloda kalır ve belirtilir mi, dışlanır mı (kural şimdi yazılır)
- **Belirsizlik:** hangi aralık verilecek (yeniden örnekleme birimi hücre mi, aile mi) · "benzer kural ilgisiz kuraldan fazla bozuluyor" ve "yolda bozulan sonda geriliyor" demek için hangi fark, hangi aralıkla istenecek · geliştirmedeki aralıklar sonuçlar görüldükten sonra yazıldı (betimleyici); burada sonuçtan önce yazılır
- **Sağlamlık hücresi** konacaksa (başka uydurma kelimeler, başka rütbe, uyarlayıcının yeri): "örüntü yineleniyor" demek için koşullar ne (geliştirmede kullanılan üç koşul: K7 notu bölüm 8) · etiket eşikleri (3 ve 10 puan) aynı mı
- **Dört göz hücresi** konacaksa (kuralın türü × dil; örnekler ve sorular: `preregistration/secenekler.md` bölüm 2b): hangi gözler kurulacak (aynı tür · başka dil, başka tür · aynı dil, başka tür · başka dil) ve her gözde hangi kural hangi kuralın karşılığı · hangi karşılaştırma ana iddia · "fark var" demek için hangi durak, hangi aralık, kaç hücre ve kaç model ailesi · birim: yanlış oranındaki artış mı, J kaybı mı; ikisi ayrı düşerse ne yazılacak · giriş koşulu: model düzeltilen ya da bakılan kuralı yeterince bilmiyorsa o hücre ne olacak (eşik şimdi yazılır) · sızmanın yönü ve kural çifti dökümleri hipotez mi, keşif mi · geliştirmede kullanılan okuma kuralı K9 notu bölüm 5'tedir

## 5. Dondurulan ayarlar
Takım (core / dose) · koruma örneği sayısı · eğitim adımı, öğrenme hızı, rütbe · tohum sayısı · düzeltmenin "tuttuğu" nasıl anlaşılacak · duyarlık, belirli kip, ekran kartı (adı ve belleği)

## 6. Kör sınama kelimeleri
Hangi açık kura kaynağı · hangi anda okunacak · kaç cümle

## 7. İstatistik planı
Örneklem birimi · aralıklar · sınamalar · çoklu sınama düzeltmesi · anlamlılık düzeyi

## 8. Keşif amaçlı sayılacaklar

## 9. Bilinen riskler ve yedek kararlar
