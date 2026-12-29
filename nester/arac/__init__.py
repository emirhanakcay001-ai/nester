"""NEŞTER aracı: teşhis → öngörü → düzeltme → doğrulama.

Deneyin sorusu "tek bir biçim düzeltilince değişiklik nereye kadar gider?" idi. Araç bu soruyu tersinden kullanır: nereye gideceğini düzeltmeden önce
söyler, istenmeyen yere gitmesini önler, sonucu ayrı kelimelerde doğrular ve her adımın kaç joule harcadığını yazar.

  olcum.py      hangi gruplara bakılır, puanlar nasıl özetlenir (yanlış oranı, J, doz, pay)
  duzeltme.py   düzeltme döngüsü: yalın tarif kilitli deneyinkiyle birebir aynıdır; korumalı tarif ona hedefli koruma ekler
  ongoru.py     düzeltmenin sonucunu eğitimden önce (ya da ilk adımlardan sonra) kestiren öngörücü
  enerji.py     evre evre süre, belirteç ve joule
  teshis.py     özgün modelde hangi kural, hangi biçimde yanlış?
  akis.py       hepsini birleştiren akış;  rapor.py: rapor;  __main__.py: komut satırı
"""

SURUM = "2.0.1"
