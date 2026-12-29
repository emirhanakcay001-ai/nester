# Koşul denetimi: kayıtlar ön kayıttaki koşullarla mı üretildi?

Betik: `analysis/kosul_denetim.py`. Denetim sonuçlara bakmaz; her kaydın bildirimini ön kayıtta yazılı koşullarla karşılaştırır.

Klasör: `results/bench-confirm` · bildirimi olan kayıt: 16 · fark: 0

| Ölçüt | Ön kayıttaki koşul | Uyan / bakılan kayıt |
|---|---|---|
| model sürümü | aşağıdaki tablo | 16 / 16 |
| ekran kartı | A100 40 GB; koşudan önce bildirilen sapma 1: A100 80 GB | 16 / 16 |
| duyarlık | 32 bit | 16 / 16 |
| belirli kip | açık | 16 / 16 |
| kelime tohumu | `282f708cefebcafe…` (kura değerinden türetilir) | 16 / 16 |
| kod özeti | `47f1bc9bd64fea14` | 16 / 16 |
| sürüm | `on-kayit-1` kilidinden sonraki bir sürüm | 16 / 16 |
| durum | confirmatory (yalnız sınama takımı) | 1 / 1 |

**Sapma 1 (ekran kartı).** Ön kayıtta yazılı kart A100 40 GB. Sapma, koşudan önce `resmi/sapmalar.md` dosyasına yazıldı ve deney A100 80 GB kartında koştu. Yukarıdaki "ekran kartı" satırı bildirilen karta göre sayılmıştır (16 kayıt bildirilen kartta); gerekçesi o dosyadadır.

## Model sürümleri

| Model | Ön kayıttaki sürüm | Kayıtlardaki sürüm | Kayıt |
|---|---|---|---|
| `Qwen/Qwen2.5-0.5B` | `060db6499f` | `060db6499f32faf8b98477b0a26969ef7d8b9987` | 3 |
| `Qwen/Qwen2.5-1.5B` | `8faed761d4` | `8faed761d45a263340a0528343f099c05c9a4323` | 5 |
| `openai-community/gpt2-medium` | `6dcaa7a952` | `6dcaa7a952f72f9298047fd5137cd6e4f05f41da` | 2 |
| `BSC-LT/salamandra-2b` | `f3a6092c93` | `f3a6092c93948fea08ab618388d7b78c40ad63df` | 3 |
| `Qwen/Qwen3-4B-Base` | `906bfd4b4d` | `906bfd4b4dc7f14ee4320094d8b41684abff8539` | 3 |

## Farklar

Fark yok: denetlenen bütün kayıtlar ön kayıttaki koşullarla üretilmiştir.
