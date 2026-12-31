# Çalışma ilkeleri ve sınırlar

Bir sonucu okurken önce hangi aşamada ölçüldüğüne bakıyorum. Yöntemi seçerken gördüğüm bir sayı ile seçimi yaptıktan sonra yeni bir modelde aldığım ölçümü ayrı tutuyorum.

## 1. Sayılar ve iddialar

- Belgeye giren her sayı, bir betiğin `results/` altına yazdığı dosyadan gelir. `results/` elle düzenlenmez; başarısız ya da yarım koşu silinmez.
- Geliştirme koşuları (`results/dev/`, `results/bench-dev/`, `results/bench-dev2/`; aracın geliştirilmesi dahil) **keşif** niteliğindedir: deneyi kurarken ve denerken yaptım, sonuçlarına bakarak ayar seçtim.
- **İddia**, yalnız iki ön kayıtlı sınamanın önceden yazılmış kuralla okunan sonucudur: doğrulayıcı deney (`preregistration/on_kayit.md`, `results/bench-confirm/`) ve aracın sınaması (`preregistration/tool/on_kayit.md`, `results/tool-evaluation/`). İkisinde de ön kayıt sonuçlardan önce yazılıp kilitlendi; sınama kelimeleri kilitten sonra yayımlanan açık bir değerden üretildi; öngörüler düzeltmelerden önce kaydedildi. Plandan her ayrılış o sınamanın `sapmalar.md` dosyasına yazılır.
- Bir öngörü "tuttu" denmeden önce, modele hiç bakmayan basit tahminlerle karşılaştırılır. Tutmayan öngörüler de raporlanır.
- Sonuç görüldükten sonra eklenen her tablo "betimleyici" diye işaretlenir; karar ona göre verilmez.
- Yeni olmayan şeyi yeni diye sunmuyorum. Ayna formülü (LEACE-Switch, arXiv:2605.05220), ilk adımdan öngörü, kararlılık boşluğu (arXiv:2205.13452) ve sayı uyumunun diller arasında ortak kodlanması (arXiv:2410.06496) bilinen fikirlerdir (`07_references.md`).
- Açamadığım kaynağı "teyit edilmedi" diye işaretledim.

## 2. Doğrulayıcı sonuçların değişmezliği

- Aracın sınamasında kullandığım kodu [özgün arşiviyle](../preregistration/tool/kilitli_kod.zip) birlikte sakladım. `python tools/arac_denetim.py` arşivdeki 41 dosyanın tamamını zaman damgalı kilitle karşılaştırır. Sınamadan sonra güncellediğim dosyaları [değişiklik notlarında](../preregistration/tool/sapmalar.md) tek tek gösterdim. Bu dosyaların güncel içerikleri de [ayrı bir dökümle](../preregistration/tool/release.json) denetlenir.
- `results/bench-confirm/` altındaki sonuçlar sondur: klasöre yeni koşu yazılmaz, hüküm yeniden yorumlanmaz. "Doğrulandı" çıkanlar anlatılırken "karışık" (D7) ve "ayırt edilemedi" (D8b) çıkanlar da anlatılır.
- Yeni bir soru yeni bir ön kayıt ister.
- İlk deneyin dosyalarını `python tools/kilit_kaydi.py denetle` ile kontrol edebilirsin. Bu komut öngörü dizilerini kilit kaydıyla karşılaştırır ve koddaki metin değişikliklerini işlem değişikliklerinden ayırır. Klasörleri İngilizceye geçirirken ayar dosyasındaki ön kayıt yolunu güncelledim. [Eski ve yeni yolları burada gösterdim](layout.md).

## 3. Veri ve lisanslar

- Projenin kodu MIT; metinleri, görselleri ve ölçüm kayıtları CC BY 4.0 lisanslıdır (`../LICENSE`, `../LICENSE-CC-BY-4.0.md`). Aşağıdaki veriler ve modeller bunun dışındadır, kendi lisanslarında kalır.
- İnsan katılımcı, kişisel veri, canlı ya da tehlikeli madde yoktur.
- Uydurma kelimeler bir kuralla üretilir (`nester/rules.py`); sıradan metin Vikipedi'den gelir (CC BY-SA 3.0 ve GFDL); ürün yorumları açık bir veri kümesindendir (Apache-2.0).
- Modellerin çoğu MIT ya da Apache-2.0 lisanslıdır. PULI-GPT-2 (CC BY-NC 4.0; ticari kullanıma izin vermez), Falcon3 ve StableLM 2 (kendi lisansları) ayrıdır. Lisansların dökümü `models/INVENTORY.md` içindedir; ağırlıklar projeyle birlikte yayımlanmaz (`03_setup.md`).
- Sınama verisinin hiçbiri bir dil modelinin çıktısı değildir. İlk pilotlarda (`experiments/pilot/`) yapay olarak üretilmiş sıradan metin cümleleri kullanılmıştı; bu yüzden pilot sayılarını sonuç saymıyorum.

## 4. Gizlilik

- Giriş bilgileri, belirteçler ve parolalar hiçbir dosyada yer almaz ve hiçbir dış servise gönderilmez.
- Adımı proje sayfalarında ve lisanslarda kullanıyorum. Altı ham kayıtta bilgisayarımdaki klasör yolu da görünür; sonuç dosyalarını elle düzenlemediğim için öyle duruyor. Okul adı, e-posta adresi ya da telefon hiçbir dosyada yoktur.
