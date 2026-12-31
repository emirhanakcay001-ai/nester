# K12: çok dilli metin koruması, olağan tarifle karşılaştırma (geliştirme koşuları)

Betik: `analysis/k12_koruma.py`. Okuma kuralı, sonuçlar görülmeden yazıldı (`docs/arastirma_notlari/K12_cok_dilli_koruma.md`). Keşif çalışmasıdır; doğrulayıcı deneyin parçası değildir. Birim: yanlış cevap oranındaki artış (yüzde puanı). A = olağan tarif, B = çok dilli metin koruması.

**Hüküm: geliştirmede işe yaramadı ya da bedeli var: K1 azaltmadı.**

- K1 (başka dildeki aynı tür kural, en kötü an): **azaltmadı** (0 / 4 hücre; yalnız A'da en az 10 puan bozulan hücreler sayılır).
- K3 (düzeltme korunuyor: bütün tohumlar hedefe ulaştı, hedef adımı en çok 1,5 kat): **evet**.
- K4 (başka dilin ilgisiz kurallarında kötüleşme en çok 2,3 puan): **evet**.

| Model | Düzeltilen kural | Benzer kural, en kötü an (A → B) | Benzer kural, son (A → B) | İlgisiz kurallar, en kötü an (A → B) | Aynı kuralın diğer biçimleri, son (A → B) | Hedef adımı (A → B) | Hedefe ulaşan tohum (B) | K1 | K3 | K4 |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-Base | en_number | 81,8 → 74,5 | 68,3 → 46,9 | 10,2 → 9,0 | 97,5 → 97,2 | 20 → 18 | 3 / 3 | hayır | evet | evet |
| Qwen3-0.6B-Base | es_number | 33,9 → 28,1 | 12,9 → 9,2 | 2,4 → 1,9 | 84,1 → 79,7 | 22 → 20 | 3 / 3 | hayır | evet | evet |
| mGPT | en_number | 49,1 → 49,9 | 43,8 → 39,5 | 9,2 → 9,7 | 88,0 → 88,7 | 17 → 18 | 3 / 3 | hayır | evet | evet |
| mGPT | es_number | 47,0 → 45,8 | 15,9 → 4,7 | 4,7 → 5,1 | 73,0 → 78,6 | 10 → 11 | 3 / 3 | hayır | evet | evet |

**Sınırlılık.** Birkaç geliştirme hücresi, daha önce kullanılmış modeller ve kelimeler; tarifin ayarı denenerek seçilmedi. Bu sayfa bir iddianın kanıtı değil, bir sınama önerisidir.
