"""Filmin metni. Her satır: (kimlik, ekrandaki/altyazıdaki yazı, seslendirilen hâli ya da None, satırdan sonraki duraklama sn).

Seslendirilen hâl yalnız okunuşu farklı olan satırlarda yazılır. Metindeki sayılar ``veri.json`` ile karşılaştırılır (tests/test_video.py).
"""
from __future__ import annotations

BOLUM = {"p": "", "a": "Modelin içi", "b": "Soru", "c": "Çabem", "d": "Mühür", "e": "Domino", "f": "Masanın altı", "g": "Kesmeden önce görmek", "h": "Kalkan", "i": "Sınav", "j": "Enerji", "k": "Neyi bilmiyoruz?", "l": ""}

METIN: list[tuple[str, str, str | None, float]] = [
    ("p1", "Bir yapay zekâ modeli küçük bir hata yapıyor.", None, 0.9),
    ("p2", "Düzeltiyorsun. Tek bir kelime, tek bir dokunuş.", None, 2.2),
    ("p3", "Peki değişen, gerçekten yalnız o kelime mi?", None, 3.4),
    ("p4", "NEŞTER: Bir dil modelinde tek bir düzeltmenin nereye kadar gittiğini ölçen, önceden gören ve istenirse durduran bir araştırma.", "Neşter. Bir dil modelinde tek bir düzeltmenin nereye kadar gittiğini ölçen, önceden gören ve istenirse durduran bir araştırma.", 2.0),

    ("a1", "Bir dil modelinin içinde kural kitabı yoktur. Sayılar vardır; yüz milyonlarca, hatta milyarlarca sayı.", None, 0.7),
    ("a2", "Dilbilgisi, bilgiler, alışkanlıklar… Hepsi bu sayıların içinde, üst üste durur.", None, 0.9),
    ("a3", "Gergin bir ağ gibi düşün. Bir düğümü çekersen, uzaktaki düğümler de kımıldar.", None, 1.2),
    ("a4", "Bir cevabı düzeltmek için bu sayıları biraz oynatırsın. Ama aynı sayılar, başka cevaplar için de çalışıyordur.", None, 1.2),

    ("b1", "O hâlde soru şu: Modele tek bir biçim öğretince ne değişir?", None, 0.5),
    ("b2", "Yalnız o cevap mı? Arkasındaki kural mı? Yoksa hiç dokunmadığın, başka bir kural mı?", None, 1.0),
    ("b3", "Bunu ölçmek için, doğru cevabı kesin olan bir deney tüpü gerekiyordu. Dilbilgisi tam olarak bunu verir.", None, 1.2),

    ("c1", "Küçük bir deneme yapalım. Bu bir çabem.", None, 1.3),
    ("c2", "Bu kelimeyi daha önce duymadın; çünkü böyle bir kelime yok.", None, 0.8),
    ("c3", "Peki yanına bir tane daha gelirse? Çabemler dersin. Çabemlar demezsin.", None, 1.2),
    ("c4", "Kelimeyi bilmiyorsun ama kuralı biliyorsun: Türkçenin ünlü uyumunu.", None, 0.9),
    ("c5", "Modeller de böyle sınandı. Ezberlemiş olamayacakları, bir üretecin uydurduğu kelimelerle.", None, 0.8),
    ("c6", "Beş dilde altı kural. Türkçe, Macarca ve Fincede ünlü uyumu; İngilizce ve İspanyolcada sayı uyumu; İspanyolcada bir de cinsiyet uyumu.", None, 0.9),
    ("c7", "Ölçü de basit: Yüz cümlede kaç yanlış? Puan dediğimizde, bu sayıdaki değişimi kastediyoruz.", None, 1.2),

    ("d1", "Bir araştırmacı, sonucu gördükten sonra beklentisini değiştirebilir. Çoğu zaman farkında bile olmadan.", None, 0.7),
    ("d2", "Bu yüzden önce beklentiler yazıldı; hangi sayıda ne deneceği bile. Sonra bütün kod mühürlendi.", None, 1.3),
    ("d3", "Sınama kelimelerini, mühürden sonra yayımlanan, herkese açık bir rastgele sayı seçti.", None, 0.8),
    ("d4", "Böylece hiç kimse, bu araştırmayı yapan da dahil, kelimeleri sonuca göre seçemezdi.", None, 1.2),

    ("e1", "Sonra modele tek bir biçim öğretildi: İngilizcede yalnız şu ikili.", None, 0.8),
    ("e2", "Etkiyi net görmek için de bilerek tersi öğretildi. Kuralın öteki biçimleri ise modele hiç gösterilmedi.", None, 0.6),
    ("e3", "Ama onlar da devrildi.", None, 3.0),
    ("e4", "Beş modelde yapılan on beş düzeltmenin on beşinde, kuralın geri kalanı da değişti. En kötü anda, ortalama yetmiş sekiz puan.", None, 1.0),
    ("e5", "Demek ki kendi hâline bırakılan model tek bir cevabı değil, kuralın kendisini değiştiriyor.", None, 1.2),

    ("f1", "Buraya kadarı beklenebilirdi. Asıl ilginç olan, masanın öbür ucunda oldu.", None, 1.4),
    ("f2", "Modele tek bir İspanyolca örnek gösterilmemişti. Yine de İspanyolcanın sayı kuralı devrildi.", None, 0.8),
    ("f3", "Dört modelde, en kötü anda, her yüz cümleye elli dört ile yetmiş sekiz arasında yeni yanlış eklendi.", None, 0.8),
    ("f4", "Sanki iki dil, masanın altından birbirine bağlıydı.", None, 1.8),
    ("f5", "Aynısı Türkçe ile Macarca arasında da görüldü: Birinin ünlü uyumuna dokununca, öteki de bozuldu.", None, 1.0),
    ("f6", "Bunu belirleyen ne? Kuralın türü mü, dilin kendisi mi? İkisinin de payı var; hangisinin daha büyük olduğu ayrılamadı.", None, 0.6),
    ("f7", "Aynı türden bir kural, başka bir dilde bile ortalama kırk üç puan bozuldu. Başka türden bir kural, aynı dilde on sekiz.", None, 0.7),
    ("f8", "İlgisiz kurallar tamamen güvende mi? Hayır. Onlar da ortalama dokuz puan oynadı. Bu beklentinin hükmü: karışık.", None, 0.7),
    ("f9", "Sızmanın yönü de var: İngilizceden İspanyolcaya, tersinden hep daha güçlü çıktı.", None, 1.4),

    ("g1", "Bir cerrah, neşteri eline almadan önce filme bakar. Bir modelin de böyle bir filmi çekilebilir mi?", None, 1.4),
    ("g2", "NEŞTER aracı bunun için yapıldı. Modele dokunmadan önce bakar: Hangi kural sağlam, hangisi devrilmeye yakın?", "Neşter aracı bunun için yapıldı. Modele dokunmadan önce bakar: Hangi kural sağlam, hangisi devrilmeye yakın?", 0.9),
    ("g3", "Gördüğünü, sonuna kadar izlenmiş yüz yirmi üç eski düzeltmeyle karşılaştırır.", None, 0.7),
    ("g4", "Sonra bir hava tahmini gibi konuşur: Şurası sakin kalacak. Şuraya ise fırtına geliyor.", None, 0.9),
    ("g5", "Her tahminin yanına, ne kadar emin olduğunu da yazar.", None, 0.8),
    ("g6", "Ardından düzeltmenin ilk yirmi adımını prova olarak atar ve tahminini keskinleştirir.", None, 1.3),

    ("h1", "Riskli bir kural görürse, önüne bir kalkan koyar.", None, 1.4),
    ("h2", "Düzeltme sürerken o kuralı da izler; zararlı yöne kaymaya başlarsa geri çeker.", None, 1.1),
    ("h3", "Bak, gerçek bir örnek. Gemma 4 modeline, Türkçenin ünlü uyumu ters öğretilecekti.", "Bak, gerçek bir örnek. Cemma dört modeline, Türkçenin ünlü uyumu ters öğretilecekti.", 0.6),
    ("h4", "Araç, Macarcanın da bozulacağını söyledi: otuz üç puan.", None, 0.7),
    ("h5", "Araçsız denendiğinde elli puana yakın bozuldu. Yönü doğruydu, boyunu küçük söylemişti.", None, 0.7),
    ("h6", "Araçla ise Macarca bozulmadı, üç puan düzeldi. Türkçedeki değişiklik yine yapıldı.", None, 0.9),
    ("h7", "İş bitince araç durur ve sonucu, o ana kadar hiç bakmadığı kelimelerde ölçer.", None, 1.3),

    ("i1", "Bir aracın işe yaradığını, onu geliştirdiğin modellerde gösteremezsin. Bu yüzden araç da mühürlendi. Bu kez mührün üstünde bağımsız bir zaman damgası vardı.", None, 0.7),
    ("i2", "Ve daha önce hiç görmediği on sekiz modelde, seksen dokuz düzeltmede sınandı.", None, 1.2),
    ("i3", "Tahmini ortalama altı virgül iki puan yanıldı; modele hiç bakmayan bir tahmin ise on bir buçuk. Araç, on sekiz modelin on sekizinde daha isabetliydi.", None, 1.0),
    ("i4", "Modellerin gerçekten yanıldığı yerler onarıldı. Öğretilen biçimde, yüz cümlede otuz iki yanlış neredeyse sıfıra indi. Hiç gösterilmeyen biçimlerde bile, yirmiden beşe.", None, 1.0),
    ("i5", "Korunan kurallar, araçsız on altı puan bozuldu. Araçla sekiz puan düzeldi.", None, 0.9),
    ("i6", "İstenirse yalnız tek bir biçim değişti, kuralın geri kalanı yerinde kaldı. Demek ki model, kuralı değiştirmeye mecbur değil. Kendi hâline bırakılınca öyle yapıyor.", None, 1.0),
    ("i7", "Sekiz beklentinin yedisi doğrulandı, biri doğrulanmadı. Tahminin hata payı biraz dardı: Yüzde doksan beş denen aralık, yüzde seksen yedi tuttu. En az seksen sekiz gerekiyordu.", None, 0.8),
    ("i8", "Hükümlerin dayandığı yüz yirmi sayı, ikinci bir programla ham kayıtlardan yeniden hesaplandı. Tek bir fark çıkmadı.", None, 1.3),

    ("j1", "Bunun bir de bedeli var. Bir düzeltmenin nereye gideceğini öğrenmenin alışıldık yolu, onu denemektir.", None, 0.6),
    ("j2", "Öngörmek, denemenin kırkta biri kadar enerji istiyor. Provayla birlikte, dörtte biri.", None, 0.8),
    ("j3", "Aracın tamamı ise tek bir denemeden yalnızca biraz daha fazla harcıyor. Asıl kazanç, zararlı bir düzeltmeyi hiç yapmamakta.", None, 1.3),

    ("k1", "Bu araştırmanın sınırları da sonuçları kadar önemli.", None, 0.6),
    ("k2", "Altı dilbilgisi kuralı, en çok beş milyar parametreli modeller ve tek bir düzeltme yöntemi denendi. Bilgiler, görüşler ya da çok daha büyük modeller için bir şey söylenemez.", None, 0.8),
    ("k3", "Araç, en ağır bozulmaların yönünü bildi ama boyunu küçük söyledi. Küçük onarımlarda ise basit bir ortalamadan daha iyi olduğu gösterilemedi.", None, 0.8),
    ("k4", "Sızmanın neden olduğu da henüz bilinmiyor. Bu bir ölçüm, bir açıklama değil. Ve bağımsız biri henüz yinelemedi.", None, 0.8),
    ("k5", "Bu yüzden her şey açık: kod, kayıtlar, tutmayan beklentiler de. İsteyen, baştan hesaplayabilir.", None, 1.6),

    ("l1", "Yapay zekâ modelleri hayatımıza girdikçe, onları düzeltmek de sıradan bir iş olacak.", None, 0.8),
    ("l2", "Bu araştırma şunu söylüyor: Küçük bir dokunuş, küçük kalmayabilir. Ama nereye gideceği önceden görülebilir… ve durdurulabilir.", None, 1.8),
    ("l3", "NEŞTER. Kesmeden önce gör.", "Neşter. Kesmeden önce gör.", 6.0),
]
