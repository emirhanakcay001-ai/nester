# Kurulum ve gereçler

## 1. Bilgisayar

Projeyi macOS'ta (Apple M5, 16 GB bellek) geliştirdim. Klasör, model arşivi büyük olduğu için harici bir SSD'dedir.

| Gereç | Not |
|---|---|
| Python 3.12, `.venv` | torch 2.16.0, transformers 5.27.1, peft, datasets; tam liste `requirements-mac.txt` |
| `uv` | sanal ortamı kurmak için |
| `colab` komutu (0.8.1) | ekran kartı isteyen işler için; `tools/colab.py` onu kullanır |
| Disk | sonuçlar yaklaşık 0,9 GB, model arşivi (`models/`) 174 GB |

Sanal ortamı bu bilgisayardaki sürümlerin aynısıyla sıfırdan kurmak (klasör başka bir yere taşınınca da gerekir):

```bash
make ortam
```

Başka bir bilgisayarda, `uv` olmadan (Linux, Windows ya da eski bir Mac; sürümler güncel olanlar arasından seçilir):

```bash
python3 -m venv .venv && .venv/bin/pip install -e ".[llm,dev]"
```

Kurulumu denetlemek:

```bash
.venv/bin/python -m pytest -q
```

Bu bilgisayarda 774 milyon parametreye kadar olan modeller ince ayarla birlikte çalıştı; daha büyüklerini Colab'da koştum.

## 2. Ekran kartı: Google Colab

Büyük işler Colab Pro+ hesabıyla koştu. Defter açmak gerekmez; makineyi açma, kodu yükleme, sıraya koyma, indirme ve kapatma işlerini `tools/colab.py` yapar.

```bash
.venv/bin/python tools/colab.py bak
```

İş bitince makine kapatılmalıdır; açık kaldıkça birim harcar:

```bash
.venv/bin/python tools/colab.py kapat
```

Saatlik harcama (27 Aralık 2026'da okudum): T4 1,32 birim (yüksek bellekli 2,17), L4 2,73, A100 (40 GB) 9,59, A100 yüksek bellekli 13,10. Bir kartın listede seçilebilmesi verildiği anlamına gelmez; kapasite yoksa istek "HTTP 503" ile döner. Kart verilene dek bekleyip makineyi hazırlayan komut:

```bash
.venv/bin/python tools/colab.py bekle --secenekler "A100:yuksek,A100" --emniyet 20
```

Hesapta aynı anda tek ekran kartlı oturum açılabiliyor (tarayıcıda açık bir defter de oturum sayılır); boşta kalan makine kapanıyor (`nobet` bunu önler). Diğer ayrıntılar: [`08_technical_notes.md`](08_technical_notes.md).

## 3. Modeller

Kullandığım modellerin hepsi açık modellerdir ve erişim izni istemez. Lisansları, sürümleri ve dosyaları `models/INVENTORY.md` içindedir. Çoğu MIT ya da Apache-2.0 lisanslıdır. Üç aile ayrıdır: PULI-GPT-2 (CC BY-NC 4.0; ticari kullanıma izin vermez), Falcon3 (Falcon LLM lisansı) ve StableLM 2 (kendi lisansı, model kartında).

**Yayımlarken:** `models/` altındaki model klasörleri yayımlanmamalıdır. Ağırlıklar sahiplerinindir ve lisansları birbirinden farklıdır; kayıtlarda yazılı sürümler `make modeller` ile açık kayıttan yeniden indirilir. Klasördeki iki döküm dosyası (`INVENTORY.md`, `inventory.json`) yayımlanan kopyada kalır; `.gitignore` bu ayrımı yapar. Yayın klasörlerini `tools/yayin.py` kurar ve denetler (`make yayin HEDEF=...`). Projenin kendi dosyaları ağırlıklar olmadan da eksiksizdir: testler ve sonuçların yeniden hesaplanması model istemez. `../LICENSE` (kod, MIT) ve `../LICENSE-CC-BY-4.0.md` (metinler, görseller, ölçüm kayıtları) yayımlanan kopyada kalır.

| Model | Boyut | Neden |
|---|---|---|
| `openai-community/gpt2`, `gpt2-large` | 124M, 774M | İngilizce; eski kuşak |
| `HuggingFaceTB/SmolLM2-360M`, `SmolLM2-1.7B` | 362M, 1,7B | İngilizce; yeni kuşak |
| `allenai/OLMo-2-0425-1B` | 1,5B | Eğitim verisi açık |
| `Qwen/Qwen3-0.6B-Base`, `Qwen3-1.7B-Base` | 0,6B, 1,7B | Çok dilli; boyut etkisi |
| `ai-forever/mGPT` | 1,4B | Çok dilli; GPT-2 mimarisi |
| `microsoft/Phi-4-mini-instruct` | 3,8B | Çok dilli; en büyük geliştirme modeli |
| `ytu-ce-cosmos/turkish-gpt2`, `-medium`, `-large` | 124–774M | Tek dilli Türkçe; boyut etkisi |
| `NYTK/PULI-GPT-2`, `NYTK/text-generation-news-gpt2-small-hungarian` | 355M, 111M | Tek dilli Macarca |
| `datificate/gpt2-small-spanish`, `Finnish-NLP/gpt2-finnish` | 124M | Tek dilli İspanyolca ve Fince |
| `Qwen/Qwen2.5-0.5B`, `Qwen/Qwen2.5-1.5B`, `BSC-LT/salamandra-2b`, `Qwen/Qwen3-4B-Base`, `openai-community/gpt2-medium` | 0,4–4B | Yalnız doğrulayıcı deneyde (`../preregistration/on_kayit.md`, bölüm 4) |
| 18 model: Gemma 4 E2B, Qwen3.5 2B, Ministral 3 3B, Apertus 1.1 4B, Granite 4.1 3B, SmolLM3 3B, Nanbeige4 3B, Falcon3 3B, StableLM 2 1.6B, Pleias 1.2B, AMD OLMo 1B, TinyLlama 1.1, HPLT (Türkçe, Macarca, Fince, İspanyolca), GPT-2 İspanyolca (iki ayrı model) | 0,12–5,0B | Yalnız aracın sınamasında (`../preregistration/tool/on_kayit.md`, bölüm 3) |
| Granite 3.3 2B, Falcon3 1B, Ahma 3B, H2O-Danube2 1.8B | 1,7–3,6B | Yalnız teşhis edildi; seçim kuralı almadı (`../results/dev/k13_diagnosis/teshis.md`) |

Hangi modelin hangi kuralı bildiği `results/dev/k5_coverage/kapsam.md`, `results/dev/k9_coverage/kapsam.md` ve `results/dev/k13_diagnosis/teshis.md` içinde ölçülmüştür.

Yeni mimariler yeni bir transformers sürümü ister: Gemma 4, Qwen3.5 ve Ministral 3, Colab'daki 5.24.1 ve buradaki 5.27.1 sürümlerinde açılıyor. Görüntü de okuyan modellerin yalnız metin kısmı kullanılır.

## 4. Veri

- **Uydurma kelimeler** bir üreteçten gelir (`nester/rules.py`); sayısı sınırsızdır.
- **Sıradan metin** Vikipedi cümleleridir (`data/neutral/`; CC BY-SA 3.0 ve GFDL).
- **Ürün yorumları** açık bir Amazon veri kümesinden alınan 4.000 yorumdur (`data/bench/sentiment_en.json`; Apache-2.0).
- İnsan katılımcı ya da kişisel veri yoktur.
