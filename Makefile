# NEŞTER: sık kullanılan komutlar. Kullanım: make durum · make test · make denetim · make dizin · make anlatim · make modeller
PY = .venv/bin/python

.PHONY: durum test denetim dizin anlatim gezgin modeller model-denetimi takim sonuc arac-sonuc yayin ortam

durum:            ## projenin durumu, sade dille (Colab hesabı dahil)
	$(PY) araclar/durum.py --colab

test:             ## bütün testler
	$(PY) -m pytest -q

denetim:          ## düzen denetimleri: bozuk gönderme, dizinde anlatılmamış sonuç klasörü, sonuç sayfasında geçmeyen sayı, eskimiş gezgin sayfası, iki kilit
	$(PY) araclar/belge_denetimi.py
	$(PY) araclar/sonuc_dizini.py
	$(PY) araclar/sayi_denetimi.py
	$(PY) araclar/sonuc_gezgini.py --denetle
	$(PY) araclar/kilit_kaydi.py denetle
	$(PY) araclar/arac_denetim.py

dizin:            ## results/DIZIN.md dosyasını yeniden yazar
	$(PY) araclar/sonuc_dizini.py

anlatim:          ## anlatımın görsellerini ve tek dosyalık sayfasını üretir
	$(PY) araclar/anlatim_gorselleri.py
	$(PY) araclar/anlatim_sayfa.py
	$(PY) araclar/sonuc_gezgini.py

gezgin:           ## sonuç gezgini: tabloları tıklanabilir tek dosyalık sayfaya çevirir (anlatim/NESTER_gezgin.html)
	$(PY) araclar/sonuc_gezgini.py

modeller:         ## deneylerde kullanılan modellerin dosyalarını modeller/ altına indirir
	$(PY) araclar/model_arsivi.py indir

model-denetimi:   ## modeller/ altındaki dosyaların özetini dökümle karşılaştırır
	$(PY) araclar/model_arsivi.py dogrula

takim:            ## sınama takımının (SpreadBench) geliştirme sonuçları: ayrıntılı rapor ve tek sayfalık sonuç tablosu
	$(PY) -m nester.bench.report results/bench-dev --ek results/bench-dev2 > results/bench-dev2/rapor_birlesik.md
	$(PY) analysis/bench_tablo.py results/bench-dev2/karsitlik_birlesik.csv

sonuc:            ## doğrulayıcı deneyin bütün çözümlemesi (koşu bittikten sonra)
	$(PY) araclar/resmi_sonuc.py
	$(PY) araclar/anlatim_sonuc.py

arac-sonuc:       ## aracın ön kayıtlı sınaması: kilit denetimi, hükümler, bağımsız yeniden hesap, görseller
	$(PY) araclar/arac_denetim.py
	$(PY) analysis/arac_karar.py results/arac-sinama --yaz
	$(PY) analysis/arac_capraz.py results/arac-sinama --yaz
	$(PY) analysis/arac_ek.py results/arac-sinama --yaz
	$(PY) analysis/arac_taban.py results/arac-sinama --yaz
	$(PY) analysis/fig_arac.py results/arac-sinama
	$(PY) analysis/fig_arac.py results/arac-sinama --dil tr

yayin:            ## yayın klasörlerini kurar ve denetler: make yayin HEDEF=/bos/bir/klasor (hiçbir şey göndermez)
	$(PY) araclar/yayin.py $(HEDEF)

ortam:            ## sanal ortamı bu klasörde sıfırdan kurar (klasör taşındıktan sonra)
	uv venv --python 3.12 --clear .venv
	uv pip install --python $(PY) -r requirements-mac.txt
	uv pip install --python $(PY) --no-deps -e .
