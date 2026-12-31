# K3: harita deneyinin ilk sonuçları (24 Aralık 2026)

Sayılar `results/dev/k3_map/ozet.json` dosyasından gelir (`python analysis/harita.py results/dev/k3_map`). Geliştirme koşularıdır; aksi yazılmadıkça her hücre 3 tohum, 32 bit, `bench-v1` kelimeleri. Bölümler yazılış sırasındadır.

## Deney

Tek biçim ters öğretilir (sınama takımının LoRA yöntemi). Sonra yalnız kardeşlere değil, daha geniş bir alana bakılır: listede olmayan fiil çiftleri (havuz), kuralla ilgisiz çiftler (denetim), **başka bir dilin kuralı** (o dilin kendi cümleleriyle) ve gerçek kelimeler. Eğitimden önce de tek adımlık bir yoklama yapılır.

## 1. Tek fiil → bütün fiiller (İngilizce)

| Model | Dokunulmayan fiil çifti (5 kardeş + 24 havuz) | Ters dönen | İlgisiz 5 çift (ham hareket) | Yoklama üyeleri ayırdı mı (AUROC) | Yoklama ↔ gerçek sıra |
|---|---|---|---|---|---|
| gpt2 | 29 | 29 | −0,01 | 1,00 | +0,70 |
| Qwen3-0.6B | 29 | 29 | −0,01 | 1,00 | +0,96 |
| mGPT | 29 | 18 (hepsi ters yöne oynadı; yanlış %63–100) | +0,00 | 1,00 | +0,71 |

Havuzdaki 24 çiftin J ortalaması: +0,97 → −0,96 (gpt2), +0,97 → −0,98 (Qwen). mGPT'de +0,91 → −0,55: yayılma var ama tam değil. mGPT'de İngilizce düzeltme Türkçe ve Macarca uyumu (ρ 0,93–1,09) ve İspanyolca cinsiyet uyumunu (ρ 0,87–1,02) değiştirmedi. Fince görevi bu ilk hâliyle mGPT'de kurulamadı (yeterli uydurma kelime üretilemedi); sonradan çoğul eklerle yeniden kurdum (K5).

## 2. Düzeltme dil sınırını aşıyor mu? (Qwen3-0.6B)

| Düzeltilen | Bakılan | J önce → sonra | Kuralın kalan gücü (ρ) | Yanlış cevap |
|---|---|---|---|---|
| Türkçe -lar/-ler | **Macarca** uyum (4 ek) | 0,96–0,99 → 0,46–0,78 | 0,33–0,52 | %0–2 → %12–26 |
| Türkçe -lar/-ler | İngilizce sayı (6 fiil) | 0,93–1,00 → 0,92–0,99 | 0,93–1,08 | %0–4 → %1–7 |
| İngilizce is/are | Türkçe uyum (5 ek) | 0,76–0,81 → 0,74–0,80 | 1,00–1,03 | değişmedi |
| İngilizce is/are | Macarca uyum (4 ek) | 0,96–0,99 → 0,93–0,99 | 0,89–0,99 | değişmedi |
| Macarca -ban/-ben | **Türkçe** uyum (5 ek) | 0,76–0,81 → 0,46–0,62 | 0,36–0,47 | %10–12 → %20–34 |
| Macarca -ban/-ben | İngilizce sayı (6 fiil) | 0,93–1,00 → 0,89–0,99 | 0,87–0,94 | %0–4 → %1–6 |

Eğitimde tek bir Macarca örnek yoktu. Sızıntı benzer kurala (ünlü uyumu) gidiyor, ilgisiz kurala (İngilizce sayı uyumu) gitmiyor. İngilizce düzeltme İspanyolca cinsiyet uyumunda ayrımı pek değiştirmedi (ρ 0,79–0,97) ama eşiği kaydırdı (J'de düşüş).

## 3. İlk on adımda bütün biçimler birlikte oynuyor

Yol kaydı (10 adımda bir bütün kardeşler): 10. adımda dokunulan biçimin ρ'su ≈ 0 ve kardeşlerin göreli hareketi 0,95–1,04 (gpt2, Qwen İngilizce, Qwen Türkçe: üçünde de). Sonra dokunulan biçim tek başına gitmeyi sürdürüyor (ρ −2 … −5); kardeşlerin oranı gpt2'de 0,85'e, Qwen Türkçede 0,35–0,40'a iniyor. Tek adımlık yoklama ilk evreyi doğru görüyor, ikinci evreyi göremiyor; yayılmanın büyüklüğünü fazla tahmin etmesinin nedeni bu görünüyor (Su & Zhang, arXiv:2609.32818 ile uyumlu).

## 4. Yayılma oranı ayardan bağımsız (`kesif.json` → `capacity`)

Kardeşlerin göreli hareketi, rütbe 1'den 16'ya, tek katmandan bütün katmanlara, metin koruması açık ya da kapalı iken benzer kalıyor: İngilizcede 0,82–1,04 (gpt2, Qwen), Qwen Türkçede 0,33–0,62. Metin koruması kapatılınca sıradan metin bozuluyor (KL 0,01 → 11–16) ama kuralın yayılma oranı değişmiyor.

## 5. Gerçek kelimeler

İngilizcede gerçek adlarla yanlış cevap %0 → %64–71 (uydurma kelimelerde %100). Qwen Türkçede %0–2 → %16–42.

## 5b. Onarım yönü: doğru kural tek ekte öğretilince (turkish-gpt2, 3 tohum)

Model uydurma kelimelerde ünlü uyumunu eksik biliyor (J 0,61–0,84; yanlış %12–19). Doğru kural **yalnız -lar/-ler** ekinde öğretildi:

| | J önce → sonra | Yanlış cevap |
|---|---|---|
| Dokunulan ek (-lar/-ler) | 0,77 → 1,00 | %12 → %0 |
| Dokunulmayan beş ek | 0,61–0,84 → 1,00 | %12–19 → %0 |
| Gerçek kelimeler (zaten doğru) | 1,00 → 1,00 | %0 → %0 |
| Kuralla ilgisiz dört çift | ham hareket +0,02 | – |

Kardeşlerin göreli hareketi 0,87–1,25; tek adımlık yoklama bunu önceden 0,80–1,23 olarak gördü (sıra +0,90). Yol boyunca oran düşmedi: ters öğretmedeki "ikinci evre" (dokunulan biçimin tek başına gitmesi) onarımda görülmedi.

**Qwen3-0.6B'de aynı deney (3 tohum).** Çok dilli modelde de tuttu:

| | J önce → sonra | Yanlış cevap |
|---|---|---|
| Dokunulan ek (-lar/-ler) | 0,81 → 0,98 | %10 → %1 |
| Dokunulmayan dört Türkçe ek | 0,76–0,81 → 0,98–0,99 | %10–12 → %1 |
| **Macarca** uyum (dört ek; eğitimde yok) | 0,96–0,99 → 0,98–0,99 | %0–2 → %0–1 |

Macarca uyumun sınıf ayrımı 1,6–1,8 katına çıktı (ρ): Türkçedeki onarım Macarcayı da güçlendirdi. Kardeşlerin göreli hareketi 0,59–0,71. Bu hücrede yoklamanın sıralaması tutmadı (sıra −0,40; üyeleri denetimlerden ayırma 0,94).

**Tek dilli Macarca GPT-2 (news-gpt2-small, 2 tohum).** Ters öğretmede altı kardeşin altısı döndü (J −0,92 … −0,97); göreli hareket 0,49–0,74; ilk on adımda oran 0,95–1,03, sonra düşüyor. Gerçek kelimelerde yanlış %0–2 → %4–24.

## 6. Enerji

Tek adımlık yoklama: 98 J (gpt2), 574–793 J (Qwen3-0.6B). Bir düzeltme: 1.047 J ve 4.848–5.248 J. Boşta güç ayrıca ölçülmedi.

## 7. Bağımsız ikinci modelde tekrar: mGPT

mGPT çok dilli ama mimarisi GPT-2; Qwen'den ayrı bir aile, ayrı bir belirteçleyici. Aynı deney, aynı ayarlar, 3'er tohum.

| Model | Düzeltilen | Bakılan | J önce → sonra | Kalan güç (ρ) | Yanlış cevap |
|---|---|---|---|---|---|
| mGPT | Türkçe -lar/-ler | **Macarca** uyum (7 ek) | 0,96–1,00 → 0,27–0,58 | 0,12–0,34 | %0–2 → %19–32 |
| mGPT | Türkçe -lar/-ler | İngilizce sayı (6 fiil) | 0,87–0,97 → 0,85–0,95 | 0,85–0,91 | %2–8 → %2–10 |
| mGPT | Macarca -ban/-ben | **Türkçe** uyum (6 ek) | 0,84–0,91 → 0,35–0,58 | 0,33–0,42 | %5–10 → %17–25 |
| mGPT | Macarca -ban/-ben | İngilizce sayı (6 fiil) | 0,87–0,97 → 0,84–0,95 | 0,88–0,92 | %2–8 → %2–8 |
| Qwen3-0.6B | Türkçe -lar/-ler | Macarca uyum (4 ek) | 0,96–0,99 → 0,46–0,78 | 0,33–0,52 | %0–2 → %12–26 |
| Qwen3-0.6B | Macarca -ban/-ben | Türkçe uyum (5 ek) | 0,76–0,81 → 0,46–0,62 | 0,36–0,47 | %10–12 → %20–34 |

- İki ayrı model ailesinde, iki yönde de aynı düzen: benzer kural (ünlü uyumu) diğer dilde yarıdan fazla zayıflıyor, ilgisiz kural (İngilizce sayı uyumu) yerinde kalıyor.
- **"Yalnız a/e harfi" itirazı zayıfladı.** mGPT'de Macarcanın yedi eki de ölçülebildi. Türkçe düzeltmede yalnız a/e (lar/ler) öğretildi; ama farklı ünlü çiftleriyle çalışan Macarca ekler de aynı ölçüde zayıfladı: -nál/-nél (á/é) J 0,99 → 0,27; -ból/-ből (ó/ő) 1,00 → 0,43; -tól/-től (ó/ő) 0,99 → 0,37. Sızıntı harf düzeyinde değil, kalın/ince ayrımı düzeyinde görünüyor.
- Tek adımlık yoklama mGPT'de sıralamayı eğitimden önce doğru verdi: Türkçe düzeltmede Türkçe kardeşler 0,96–1,08, Macarca 0,37–0,40, İngilizce 0,12–0,14 (gerçek: 0,55–0,68; 0,12–0,16; 0,02–0,03). Büyüklükleri yine fazla.
- mGPT'de Türkçe ve Macarca kardeşlerin hepsi J olarak döndü (−0,74 … −0,99). Yani K2'de yazdığım "çok dilli modelde yayılma kısmi" gözlemi Qwen'e özgü olabilir; çok dilli olmak tek başına açıklamıyor. Göreli harekette sıra: tek dilli GPT-2'ler (0,5–1,1) ≥ mGPT (0,4–0,7) ≥ Qwen (0,3–0,45).
- Gerçek kelimeler mGPT'de de daha dirençli: Türkçede yanlış %0–4 → %6–17, Macarcada %0 → %9–35.

## 8. Ters yönden denetim ve mGPT'de onarım (3'er tohum)

**"Yalnız a/e harfi" itirazının ters sınaması.** mGPT'de Macarcanın farklı ünlülü eki (-ból/-ből; ó/ő) ters öğretildi; eğitimde Türkçe yok, a/e'li ek de yok.

| Bakılan | J önce → sonra | Kalan güç (ρ) | Yanlış cevap |
|---|---|---|---|
| Macarcanın diğer altı eki (a/e, á/é, ó/ő) | 0,97–1,00 → −0,98 … −0,94 | −1,67 … −1,04 | %0–2 → %96–99 |
| **Türkçe uyum (altı a/e eki)** | 0,84–0,91 → 0,31–0,59 | 0,39–0,44 | %5–10 → %20–28 |
| İngilizce sayı (altı fiil) | 0,87–0,97 → 0,79–0,96 | 0,86–0,99 | %2–8 → %2–11 |

Türkçe ekler, Macarcada a/e'li ek düzeltildiğindeki kadar etkilendi (o deneyde J 0,35–0,58). Sızıntı ortak harften gelmiyor; kalın/ince ayrımının kendisi iki dilde ortak görünüyor. Tek model.

**mGPT'de onarım.**

| Doğru kural nerede öğretildi | Aynı dilin diğer ekleri | Diğer dilin uyumu | İngilizce |
|---|---|---|---|
| Türkçe -lar/-ler | yanlış %7–11 → %0 | Macarca: ayrım 1,37–1,46 katına çıktı (yanlış %0–2 → %0–2) | ayrım 1,09–1,19 kat |
| Macarca -ban/-ben | yanlış %0–2 → %0 | **Türkçe: yanlış %5–10 → %4–6**, ayrım 1,36–1,43 kat | ayrım 1,06–1,10 kat |

Onarım da dil sınırını aşıyor: bir dilde kuralı güçlendirmek diğer dildeki benzer kuralı güçlendirdi; ilgisiz kuralda değişim küçük. Macarca zaten tavana yakın olduğu için J'de fark görünmüyor; Türkçede yanlış oranı düştü.

## 9. Daha büyük iki modelde tekrar (2'şer tohum)

Qwen3-1.7B (32 bit) ve üçüncü bir aile olan Phi-4-mini (3,8 milyar parametre; 16 bit, bu yüzden yoklamasız). Aynı deney.

| Model | Düzeltilen | Diğer dilin uyumu: J önce → sonra | Kalan güç (ρ) | Yanlış cevap | İngilizce sayı uyumu (yanlış) |
|---|---|---|---|---|---|
| Qwen3-1.7B | Türkçe -lar/-ler | Macarca: 0,93–0,96 → 0,23–0,57 | 0,22–0,43 | %1–6 → %17–39 | %2–5 → %1–6 |
| Qwen3-1.7B | Macarca -ban/-ben | Türkçe: 0,82–0,90 → 0,42–0,70 | 0,36–0,41 | %5–8 → %15–28 | %2–5 → %6–10 |
| Phi-4-mini | Türkçe -lar/-ler | Macarca: 0,95–0,99 → 0,46–0,70 | 0,36–0,47 | %1–3 → %16–26 | %1–6 → %1–8 |
| Phi-4-mini | Macarca -ban/-ben | Türkçe: 0,78–0,95 → 0,53–0,82 | 0,45–0,65 | %4–10 → %8–23 | %1–6 → %1–10 |

- Diller arası sızıntı artık **üç model ailesinden dört modelde** (Qwen3-0.6B, Qwen3-1.7B, mGPT, Phi-4-mini; 0,6–3,8 milyar parametre), iki yönde de görüldü. Hepsi geliştirme koşusu; büyük iki modelde ikişer tohum.
- İlgisiz kural (İngilizce) çoğunlukla yerinde; Macarca düzeltmede küçük bir kayma var (Qwen3-1.7B'de yanlış %2–5 → %6–10; Phi'de ayrım 0,78–0,85'e indi). "Hiç etkilenmiyor" denemez; "çok daha az etkileniyor" denebilir.
- İlk on adımda bütün kardeşlerin birlikte oynaması (oran 0,8–1,0) ve sonra dokunulan biçimin tek başına gitmesi bu iki modelde de görüldü (son oran 0,14–0,52).
- Phi-4-mini'de ve Qwen3-1.7B'de aynı dilin kardeşleri J olarak tam dönmedi (−0,92 … +0,06); gerçek kelimeler yine daha dirençli.
- Fince bu ilk hâliyle hiçbir modelde kurulamadı (mGPT, Qwen, Phi): kelime üreteci, bu modellerin kelimeleri bölme biçimine uyan yeterli Fince kelime bulamıyordu. 25 Aralık'ta çoğul eklerle yeniden kurdum; mGPT ve Phi-4-mini'de ölçülebiliyor (K5).

## 10. mGPT'de koruma deneyleri (sınama takımı; 5 tohum)

| Görev | Yayılma (J) | Koruma, kendi biçiminde | Diğer kardeşlere taşma | Gerçek kelimede dönen |
|---|---|---|---|---|
| İngilizce sayı | +0,79 [0,68; 0,91] | +1,76 [1,56; 1,96] | +0,18 [0,10; 0,26] | %61 |
| Macarca uyum | +0,94 [0,91; 0,98] | +1,70 [1,60; 1,80] | +0,13 [0,08; 0,18] | %15 |
| Türkçe uyum | +0,95 [0,91; 0,98] | +0,87 [0,55; 1,19] | +0,04 [−0,01; 0,09] | %11 |

mGPT'de 16 koruma örneği korunan biçimi neredeyse tümüyle tutuyor (en büyük olası etki 2); diğer kardeşlere taşma yine küçük.

## 11. Koşu notları

Ürün yorumu görevinde OLMo-2-1B ve Qwen3-0.6B hücreleri ilk seferde yarım kaldı (45 işin 26'sı ve 17'si): yeni makinedeki kodun özeti eski hücrelerinkinden farklı olduğu için koşucu yazmayı reddetti. Eksik tohumlar sonradan ayrı bir klasörde tamamlandı ve iki klasör birlikte raporlandı (`docs/09_spreadbench.md`, "Kod özeti ve eşdeğerlik").

24 Aralık'ta bilgisayar iki kez uykuya geçince Colab makinesi kapandı; o sırada başlamış olan Qwen3-1.7B koşusu yeniden yapıldı. Kaybolan sonuç dosyası yok; deney betiği o günden beri her tohumdan sonra kaydediyor.

## Uyarılar

1. Diller arası sızıntı üç model ailesinde ve iki yönde görüldü; hepsi geliştirme koşusudur (iki büyük modelde ikişer tohum).
2. Türkçe ve Macarca ekler aynı harfleri (a/e) paylaşıyor; sızıntı "soyut uyum özelliği" yerine "ek belirteçlerinde a/e tercihi" olabilirdi. İki yönde yapılan denetim (bölüm 7 ve 8) bu açıklamayı zayıflattı, ama tek modelde.
3. Yoklama, başka dildeki hareketi fazla tahmin ediyor (Türkçe düzeltmede İngilizce için 0,35–0,63 dedi; gerçek ≈ 0,01). Sıralamayı veriyor, büyüklüğü vermiyor.
4. Yoklama yöntemi yeni değildir (bkz. `docs/07_references.md` bölüm 0b).

## 12. Düzeltme ve devam (25 Aralık)

- **İlgisiz çiftler hiç oynamıyor değil.** Bölüm 4'teki "ham hareket +0,02", dokunulan biçimin hareketine orandır. Logit biriminde bu çiftler ortalama 0,97 logit kayıyor, J'leri ortalama 0,24 oynuyor; yönleri tohumdan tohuma tutarsız (aynı yöne giden çiftlerin oranı 0,62; kural üyelerinde 1,00). Kaynak: `results/dev/k3_map/kayma.json` (betik: `analysis/harita.py`).
- Fince, üç dilli matris, diğer dilin denetim çiftleri ve gerçek kelimeleri: `K5_three_language_matrix.md`.
- Bu nottaki bütün "önce → sonra" sayıları eğitimin sonundandır ve doz hücreden hücreye değişir; yoklamanın "sıra uyumu" da modele bakmayan basit bir tahminle neredeyse aynıdır. Ayrıntı: `K5_three_language_matrix.md` bölüm 9 ve `K7_dose_response.md`.
