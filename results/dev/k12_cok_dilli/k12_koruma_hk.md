# K12: riskli kuralın örnekleriyle koruma, olağan tarifle karşılaştırma (geliştirme koşuları)

Betik: `analysis/k12_koruma.py`. Okuma kuralı, sonuçlar görülmeden yazıldı (`docs/arastirma_notlari/K12_cok_dilli_koruma.md`). Keşif çalışmasıdır; doğrulayıcı deneyin parçası değildir. Birim: yanlış cevap oranındaki artış (yüzde puanı). A = olağan tarif, B = riskli kuralın örnekleriyle koruma.

**Hüküm: geliştirmede işe yaramadı ya da bedeli var: K1 karışık.**

- K1 (başka dildeki aynı tür kural, en kötü an): **karışık** (2 / 4 hücre; yalnız A'da en az 10 puan bozulan hücreler sayılır).
- K3 (düzeltme korunuyor: bütün tohumlar hedefe ulaştı, hedef adımı en çok 1,5 kat): **evet**.
- K4 (başka dilin ilgisiz kurallarında kötüleşme en çok 2,3 puan): **evet**.

| Model | Düzeltilen kural | Benzer kural, en kötü an (A → B) | Benzer kural, son (A → B) | İlgisiz kurallar, en kötü an (A → B) | Aynı kuralın diğer biçimleri, son (A → B) | Hedef adımı (A → B) | Hedefe ulaşan tohum (B) | K1 | K3 | K4 |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | en_number | 81,8 → 45,3 | 68,3 → 3,1 | 10,2 → 9,1 | 97,5 → 96,7 | 20 → 20 | 3 / 3 | hayır | evet | evet |
| Qwen3-0.6B-Base | es_number | 33,9 → 3,9 | 12,9 → −0,2 | 2,4 → 1,6 | 84,1 → 81,3 | 22 → 17 | 3 / 3 | evet | evet | evet |
| mGPT | en_number | 49,1 → 35,9 | 43,8 → 9,9 | 9,2 → 5,8 | 88,0 → 78,5 | 17 → 17 | 3 / 3 | hayır | evet | evet |
| mGPT | es_number | 47,0 → 9,3 | 15,9 → −0,7 | 4,7 → 2,1 | 73,0 → 74,7 | 10 → 11 | 3 / 3 | evet | evet | evet |

**Sınırlılık.** Birkaç geliştirme hücresi, daha önce kullanılmış modeller ve kelimeler; tarifin ayarı denenerek seçilmedi. Bu sayfa bir iddianın kanıtı değil, bir sınama önerisidir.
