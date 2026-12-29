"""SpreadBench: tek bir biçim üzerinden yapılan düzeltme, aynı kuralın kardeş biçimlerine yayılıyor mu?

Bileşenler
* ``tasks``   : görevler (beş dilbilgisi kuralı + ürün yorumlarında duygu), donmuş ve sürümlü veri
* ``editors`` : düzeltme yöntemleri; yeni yöntem eklemek için tek işlev yeter
* ``measure`` : tek cetvel (ρ, φ), yan etki, gerçek kelimeler, serbest seçim
* ``run``     : kaldığı yerden süren koşucu (``python -m nester.bench.run``)
* ``report``  : aralıklı tablo ve puan kartı (``python -m nester.bench.report``)
"""

VERSION = "1.1"
