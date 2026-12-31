# Deneyler

## pilot/: 23 Aralık 2026 keşif betikleri

Hızlı yazılmış, bir kez çalıştırılmış betikler. Düzenli sürümlerin başvuru kaynağıdır; doğrulayıcı koşuda kullanılmadılar.

| Betik | Soru | Çıktı |
|---|---|---|
| `uyum_pilot.py` | Kural modelde tek yönle okunuyor mu; o yön çevrilince ek değişiyor mu (yalnız son konumda kanca) | `uyum_pilot_*.json` |
| `ameliyat_pilot.py` | Çıkışta düz ayna ile korumasız LoRA (240 kelime) | `ameliyat_pilot_*.json` |
| `nester_pilot2.py` | Eğik ayna, ağırlığa yazma, orta katman, kademeli, korumalı ve korumasız LoRA, melez (1.800 kelime) | `nester_pilot2_*.json`, `pilot2_*.log` |
| `nester_pilot3.py` | Korumalı ayna (λ); sabit terimsiz MLP'ye yazma | `nester_pilot3_*.json`, `pilot3_*.log` |
| `nester_pilot4.py` | İkiz tutarlılığı | `nester_pilot4_*.json` |

Notlar:

- Betikler çıktıyı kendi yanlarına yazar; yeniden çalıştırılırsa kayıtlı pilot çıktılarının üzerine yazar.
- Pilotlardaki sıradan metin cümleleri yapay olarak üretilmişti; sonraki bütün deneylerde Vikipedi cümleleri kullanıldı. Bu yüzden pilot sayılarını sonuç saymıyorum.
- Süreler Mac'te ölçüldü ve koşudan koşuya %20–30 oynuyor.
- `uyum_pilot.py` çıktısındaki son katman satırı hatalıdır (yön ve uygulama farklı uzaylarda); kullanılmamalıdır.

## Düzenli betikler (yazılış sırasıyla)

Hepsi komut satırından çalışır, parça parça kaydeder (kesilirse kaldığı yerden sürer) ve çıktının yanına bildirim yazar (kod özeti, kitaplık sürümleri, donanım, duyarlık, tohum; varsa sürüm).

| Sıra | Betik | Soru | Çıktı | Durum |
|---|---|---|---|---|
| 1 | `kurulum_denetimi.py` | Bu bilgisayar (ya da Colab) projeyi çalıştırmaya hazır mı? | ekrana yazar | yardımcı |
| 2 | `g1_feature_vs_output.py` | Kural tek biçim üzerinden değişince, dokunulmamış diğer biçimler de değişiyor mu? (ayna türleri ve LoRA yan yana) | `results/dev/g1_*` (kayıtlı çıktısı yok) | geliştirme; sınama takımından önce |
| 3 | `g2_what_you_preserve.py` | Koruma metni neyi içeriyorsa düzeltme oraya yayılmıyor mu? | `results/dev/g2_*` | geliştirme; sınama takımından önce |
| 4 | `g3_shield.py` | Kalkan: koruma tek bir kardeş biçime verilince yayılma nasıl değişiyor? | `results/dev/g3_*`, `results/dev/fig_g3_*` | geliştirme; sınama takımından önce |
| 5 | (kitaplıkta) `python -m nester.bench.run` | Ana sınama takımı (SpreadBench): yöntemler, plasebo, eşleştirilmiş karşıtlıklar | `results/bench-dev/`, `results/bench-dev2/`; doğrulayıcı koşuda `results/bench-confirm/` | geliştirme + doğrulayıcı; `docs/09_spreadbench.md` |
| 6 | `k3_harita.py` | Harita: tek biçimin düzeltilmesi başka nereleri değiştiriyor (fiil havuzu, ilgisiz çiftler, başka dilin kuralı, gerçek kelimeler, onarım yönü)? Yalnız eğitimin sonuna bakar | `results/dev/k3_map/`, `results/dev/k5_map/` | geliştirme (keşif) |
| 7 | `k6_belirli.py` | Aynı kod ve tohumla iki koşu birebir aynı sayıyı veriyor mu (katı belirli kip)? | `results/dev/k6_repeatability/` | geliştirme (denetim) |
| 8 | `k7_doz.py` | Doz–yanıt: düzeltme ilerledikçe her grup ne kadar değişiyor; bu, düzeltmeden önce (tek adımlık ön izleme, kısa prova) görülebiliyor mu? | `results/dev/k7_dose_*`, `results/dev/k9_*`; doğrulayıcı koşuda `results/bench-confirm/dose/` | geliştirme + doğrulayıcı |
| 9 | `k12_cok_dilli_koruma.py` | Koruma verisiyle başka dildeki kurala sızma azaltılabilir mi (çok dilli metin; riskli kuralın örnekleri)? | `results/dev/k12_multilingual/` | doğrulayıcı deneyden sonra (keşif) |
| 10 | `k13_arac_gelistirme.py` | Aracın geliştirilmesi: hangi koruma tarifi sızmayı düzeltmeyi bozmadan önlüyor; gerçek bir hata onarılınca kuralın geri kalanı ne yapıyor; istisnalar, dar kapsam, hangi biçimi öğretmeli? | `results/dev/k13_*` | aracın geliştirilmesi (keşif); `docs/research/K13_tool.md` |
| 11 | `k13_teshis.py` | Sınama için aday modeller hangi kuralı biliyor, hangi biçimde yanlış yapıyor? (eğitim yok) | `results/dev/k13_diagnosis/` | sınamanın hazırlığı |
| 12 | `k14_arac_sinamasi.py` | Araç, hiç görmediği modellerde sonucu öngörebiliyor, hatayı düzeltebiliyor, zararı önleyebiliyor mu; bu kaça mal oluyor? | `results/tool-evaluation/`; provaları `results/dev/k14_rehearsal*/` | ön kayıtlı sınama; `preregistration/tool/on_kayit.md` |

Notlar:

- Doğrulayıcı deney yeni bir betikle değil, 5. ve 8. satırdaki kodla koştu; komutlarını `tools/resmi_deney.py` üretti. Bu iki betik, `k3_harita.py` ve `nester/` ön kayıtla birlikte kilitlendi (`preregistration/kilit_kaydi.md`).
- Aracın sınaması ayrı bir ön kayıtla koştu; komutlarını `tools/arac_sinamasi.py` üretti. 12. satırdaki betik, `nester/tool/` ve hüküm betiği birlikte kilitlendi (`preregistration/tool/kilit.json`).
- Dört göz deneyi (K9: kuralın türü × dil) ayrı bir betik değildir; `k7_doz.py` hücrelerinin `--panel-tasks` ile kurulmuş bir dizilişidir (`docs/research/K9_rule_or_language.md`).
- Her betiğin sonuçlarını hangi çözümleme betiğinin okuduğu `README.md` ve `results/INDEX.md` içindeki tablolarda yazılıdır.
