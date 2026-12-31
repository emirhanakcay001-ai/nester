# R8: Eğitimden önce öngörü, korumalı düzeltme ve enerji için kaynak taraması (28 Aralık 2026)

Bu tarama, aracın ikinci sürümünden önce yapıldı. Amacı tekti: hangi fikrin zaten yayımlanmış olduğunu bilmek ve olmayan bir yenilik iddiasında bulunmamak.

**Durum sözcükleri.** *Okundu:* arXiv kaydının başlığı, yazarları, tarihi ve özeti okundu; makalenin tamamı **okunmadı**.

## 1. Aramalar

Genel ağ araması (28 Aralık 2026), dört sorgu:

| Sorgu (özet) | İlgili çıkanlar |
|---|---|
| ince ayarın yan etkisini eğitimden önce öngörme, görülmemiş model aileleri, ilk adımlar | arXiv:2602.04735, 2507.21084, 2606.17660 |
| öğrenme eğrisini uzatma, erken durma, Gauss süreci, enerji, ince ayar | arXiv:2606.17649, 2606.17660, 2509.25087 (yalnız arama sonucunda görüldü) |
| ince ayarda istenmeyen genellemeyi önleme, KL ile koruma | arXiv:2508.06249, 2507.16795, 2511.13052 (yalnız arama sonucunda görüldü) |
| LoRA ince ayarında joule ölçümü, NVML, enerji öngörüsü | arXiv:2611.16856, 2512.12801, 2509.12229 (yalnız arama sonucunda görüldü) |

arXiv arayüzünde iki sorgu daha: "overregularization" + "language models" ve "fine-tuning" + "irregular" + "overgeneralization". İkisi de kayıt döndürmedi.

## 2. Özeti okunan kayıtlar

arXiv:2602.04735, 2606.17660, 2606.17649, 2508.06249, 2507.16795, 2512.12801, 2611.16856, 1406.3896, 1905.02928, 1911.08731, 1812.00420, 1910.07104. Her birinin projeyle ilişkisi `../07_references.md` bölüm 0d'dedir.

## 3. Sonuç

- **"Yan etkiyi eğitimden önce öngörmek" yeni bir soru değildir.** Data2Behavior (arXiv:2602.04735) bunu bir görev olarak tanımlıyor.
- **Kısa bir yoklama eğitiminden sonucu kestirmek de yeni değildir.** TuneAhead (arXiv:2606.17660) bunu tek bir modelde, çok sayıda koşuyla yapıyor.
- **Eğitim sırasında KL ile özgün modele bağlamak bilinen bir korumadır** (arXiv:2508.06249).
- Benim katkım bu parçaların birleşimi ve sınanışıdır: cevabı kesin kurallar, grup grup sayısal öngörü ve hata payı, öngörücünün görmediği model aileleri, ön kayıt, öngörünün seçtiği koruma ve her evrenin ölçülen enerjisi.
