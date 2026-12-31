# NEŞTER: sık kullanılan komutlar. Kullanım: make durum · make test · make denetim · make dizin · make anlatim · make modeller
PY ?= .venv/bin/python

.PHONY: status check index guide explorer models verify-models benchmark results tool-results package
status:
	$(PY) tools/durum.py

check: denetim
index: dizin
guide: anlatim
explorer: gezgin
models: modeller
verify-models: model-denetimi
benchmark: takim
results: sonuc
tool-results: arac-sonuc
package:
	$(PY) tools/yayin.py "$(DEST)"

.PHONY: durum test denetim dizin anlatim gezgin modeller model-denetimi takim sonuc arac-sonuc yayin ortam

durum:            ## projenin durumu, sade dille (Colab hesabı dahil)
	$(PY) tools/durum.py --colab

test:             ## bütün testler
	$(PY) -m pytest -q

denetim:          ## düzen denetimleri: bozuk gönderme, dizinde anlatılmamış sonuç klasörü, sonuç sayfasında geçmeyen sayı, eskimiş gezgin sayfası, iki kilit
	$(PY) tools/belge_denetimi.py
	$(PY) tools/sonuc_dizini.py
	$(PY) tools/sayi_denetimi.py
	$(PY) tools/sonuc_gezgini.py --denetle
	$(PY) tools/anlatim_sonuc.py --denetle
	$(PY) tools/kilit_kaydi.py denetle
	$(PY) tools/arac_denetim.py

dizin:            ## results/INDEX.md dosyasını yeniden yazar
	$(PY) tools/sonuc_dizini.py

anlatim:          ## anlatımın görsellerini ve tek dosyalık sayfasını üretir
	$(PY) tools/anlatim_gorselleri.py
	$(PY) tools/anlatim_sayfa.py
	$(PY) tools/sonuc_gezgini.py

gezgin:           ## sonuç gezgini: tabloları tıklanabilir tek dosyalık sayfaya çevirir (guide/explorer.html)
	$(PY) tools/sonuc_gezgini.py

modeller:         ## deneylerde kullanılan modellerin dosyalarını models/ altına indirir
	$(PY) tools/model_arsivi.py indir

model-denetimi:   ## models/ altındaki dosyaların özetini dökümle karşılaştırır
	$(PY) tools/model_arsivi.py dogrula

takim:            ## sınama takımının (SpreadBench) geliştirme sonuçları: ayrıntılı rapor ve tek sayfalık sonuç tablosu
	$(PY) -m nester.bench.report results/bench-dev --ek results/bench-dev2 > results/bench-dev2/rapor_birlesik.md
	$(PY) analysis/bench_tablo.py results/bench-dev2/karsitlik_birlesik.csv

sonuc:            ## doğrulayıcı deneyin bütün çözümlemesi (koşu bittikten sonra)
	$(PY) tools/resmi_sonuc.py
	$(PY) tools/anlatim_sonuc.py

arac-sonuc:       ## aracın ön kayıtlı sınaması: kilit denetimi, hükümler, bağımsız yeniden hesap, görseller
	$(PY) tools/arac_denetim.py
	$(PY) analysis/arac_karar.py results/tool-evaluation --yaz
	$(PY) analysis/arac_capraz.py results/tool-evaluation --yaz
	$(PY) analysis/arac_ek.py results/tool-evaluation --yaz
	$(PY) analysis/arac_taban.py results/tool-evaluation --yaz
	$(PY) analysis/fig_arac.py results/tool-evaluation
	$(PY) analysis/fig_arac.py results/tool-evaluation --dil tr

yayin:            ## yayın klasörlerini kurar ve denetler: make yayin HEDEF=/bos/bir/klasor (hiçbir şey göndermez)
	$(PY) tools/yayin.py $(HEDEF)

ortam:            ## sanal ortamı bu klasörde sıfırdan kurar (klasör taşındıktan sonra)
	uv venv --python 3.12 --clear .venv
	uv pip install --python $(PY) -r requirements-mac.txt
	uv pip install --python $(PY) --no-deps -e .
