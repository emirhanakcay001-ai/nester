# Görsellerin kaynağı

Bu klasördeki görselleri `tools/anlatim_gorselleri.py` çizdi: sonuç klasörlerindeki tablo dosyalarından, çözümleme klasöründeki çizim işlevleriyle, yazıları Türkçe olarak. Elle çizilmiş ya da değiştirilmiş görsel yoktur. Aynı görsellerin İngilizce yazılı hâlleri sonuç klasörlerinin `figures/` klasörlerindedir.

| Görsel | Ne | Sayıların okunduğu dosya | Çizen işlev |
|---|---|---|---|
| `k9_dort_goz_gelistirme.png` | Dört göz, geliştirme aşaması (beş model, 15 hücre) | `results/dev/k9_rule_language/k9_tablo.json` | `analysis/fig_k9.py::quad_figure` |
| `k9_dort_goz_dogrulayici.png` | Dört göz, doğrulayıcı deney | `results/bench-confirm/dose/k9_tablo.json` | `analysis/fig_k9.py::quad_figure` |
| `yol_duraklar_gelistirme.png` | Yol boyunca duraklar, geliştirme aşaması | `results/dev/k7_dose_full/doz_beceri.json` | `analysis/fig_doz.py::landmark_chart` |
| `yol_duraklar_dogrulayici.png` | Yol boyunca duraklar, doğrulayıcı deney | `results/bench-confirm/dose/doz_beceri.json` | `analysis/fig_doz.py::landmark_chart` |
| `arac_ongoru.png` | Aracın sınaması: öngörü ve gerçekleşen | `results/tool-evaluation/karar.json` | `analysis/fig_arac.py::ongoru` |
| `arac_koruma.png` | Aracın sınaması: aynı düzeltme, araçla ve araçsız | `results/tool-evaluation/karar.json` | `analysis/fig_arac.py::koruma` |
| `arac_onarim.png` | Aracın sınaması: gerçek hataların onarımı | `results/tool-evaluation/karar.json` | `analysis/fig_arac.py::onarim` |
| `arac_enerji.png` | Aracın sınaması: öngörmenin ve denemenin enerjisi | `results/tool-evaluation/karar.json` | `analysis/fig_arac.py::enerji` |
