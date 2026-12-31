"""Durum aracı: deneyin aşaması dosyalardan doğru okunuyor mu; sıradaki adım en öndeki engeli mi söylüyor; metin sade ve eksiksiz mi?"""
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("durum", ROOT / "tools" / "durum.py")
du = importlib.util.module_from_spec(spec)
spec.loader.exec_module(du)

CELLS = [{"model": "org/m1", "task": "en_number", "yon": "ters"}, {"model": "org/m2", "task": "es_number", "yon": "ters"}]
TOOL = SimpleNamespace(cells=lambda cfg, section="doz": CELLS, doz_files=lambda x: [f"results/bench-confirm/dose/{x['model'].split('/')[-1]}_{x['task']}_ters.json"], SKIP="results/bench-confirm/_kosamadi.json",
                       stages_of=lambda text: [s["evre"] for s in json.loads(text).get("stages", [])])


def _write(root, name, stages):
    p = root / "results" / "bench-confirm" / "dose" / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"stages": [{"evre": e} for e in stages]}))


def test_stage_of_the_experiment_is_read_from_the_files(tmp_path):
    E = lambda: du.experiment(TOOL, {}, tmp_path)  # noqa: E731
    assert E()["asama"] == "başlamadı" and E()["planlanan_hucre"] == 2
    base = tmp_path / "results" / "bench-confirm"
    base.mkdir(parents=True)
    (base / "_baslatma.json").write_text(json.dumps({"an_utc": "2026-12-28T01:00:00+00:00", "egitim": []}))
    assert E()["asama"] == "1. evre sürüyor (öngörüler)" and E()["baslatma_ani_utc"].startswith("2026-12-28T01:00")
    _write(tmp_path, "m1_en_number_ters.json", ["ongoru"])
    assert E()["asama"] == "1. evre sürüyor (öngörüler)" and E()["ongorusu_olan"] == 1
    (base / "_kosamadi.json").write_text(json.dumps({"results/bench-confirm/dose/m2_es_number_ters.json": {"neden": "bellek"}}))  # ikinci hücre koşamadı diye bildirildi
    assert E()["asama"] == "1. evre bitti; öngörüler kaydedilecek"
    (base / "_baslatma.json").write_text(json.dumps({"egitim": [{"an_utc": "2026-12-28T02:00:00+00:00"}]}))
    assert E()["asama"] == "2. evre sürüyor (düzeltmeler)"
    _write(tmp_path, "m1_en_number_ters.json", ["ongoru", "yol"])
    assert E()["asama"] == "2. evre sürüyor (düzeltmeler)"  # sınama takımının oturumu henüz yok
    (base / "gpt2-medium" / "en_number").mkdir(parents=True)
    (base / "gpt2-medium" / "en_number" / "_session.json").write_text("{}")
    assert E()["asama"] == "koşu bitti; çözümleme bekliyor" and E()["yolu_olan"] == 1
    (base / "karar.md").write_text("hükümler")
    assert E()["asama"] == "hükümler yazıldı" and E()["hukumler"]


def _state(**over):
    s = {"klasor": "/x", "depo": {"dal": "main", "kayit": "abc başlık", "kaydedilmemis": 0, "gonderilmemis": 0},
         "kilit": {"etiket": "on-kayit-1", "etiket_kaydi": "96832a6", "kod_ozeti": "47f1bc9bd64fea14", "degisen_kilitli_dosya": 0, "metni_duzenlenen": 29, "kura_yazildi": True}, "kod_ozeti": "0123456789abcdef",
         "deney": {"asama": "başlamadı", "planlanan_hucre": 15, "ongorusu_olan": 0, "yolu_olan": 0, "kosamadi_bildirilen": 0, "takim_oturumu": 0, "baslatma_ani_utc": None, "hukumler": False},
         "denetimler": {"belge": 31, "bozuk_gonderme": 0, "bolunmus_tablo": 0, "dizinde_olmayan": []}, "modeller": {"dokumde": 3, "burada": 1, "gb": 5.25, "eksik": ["org/m9"], "bekletilen": ["a", "b"]}}
    for k, v in over.items():
        s[k] = (s[k] | v) if isinstance(v, dict) and k in s else v
    return s


def test_next_step_names_the_first_obstacle():
    assert du.next_step(_state(kilit={"etiket": None})).startswith("ön kaydı ve ayarları kilitle")
    assert du.next_step(_state(kilit={"degisen_kilitli_dosya": 2})).startswith("DUR: kilitli dosyalar")
    assert "kura anını bekle" in du.next_step(_state(kilit={"kura_yazildi": False}))
    assert "nöbeti başlat" in du.next_step(_state()) and "nöbet çalışıyor" in du.next_step(_state(colab={"nobet_calisiyor": True, "birim": 1.0, "acik_makine": 0}))
    for stage, word in (("1. evre sürüyor (öngörüler)", "1. evrenin bitmesini bekle"), ("1. evre bitti; öngörüler kaydedilecek", "evre2"), ("2. evre sürüyor (düzeltmeler)", "makineyi kapat"),
                        ("koşu bitti; çözümleme bekliyor", "resmi_sonuc.py"), ("hükümler yazıldı", "model arşivini tamamla")):  # bu durumda anlatım alanı yok, arşivde eksik var
        assert word in du.next_step(_state(deney={"asama": stage}))


def test_text_is_plain_and_complete():
    s = _state(colab={"birim": 463.11, "acik_makine": 0, "nobet_calisiyor": True}, testler={"gecen": 478, "dusen": 0, "cikis": 0})
    s["siradaki_adim"] = du.next_step(s)
    t = du.text(s)
    for part in ("son sürüm: abc başlık", "kilit: on-kayit-1 = 96832a6", "kilitli dosyaların içeriği değişmedi: evet · yalnız metni düzenlenen: 29", "0123456789abcdef (kilit anında 47f1bc9bd64fea14)", "aşama: başlamadı", "plandaki hücre: 15", "birim: 463.11 · açık makine: 0",
                 "bozuk gönderme: 0", "dökümde: 3 model sürümü, 5,25 GB · dosyaları bu bilgisayarda: 1 / 3", "geçen: 478 · düşen: 0", "Sıradaki adım"):
        assert part in t
    assert "değişmedi: HAYIR" in du.text(_state(kilit={"degisen_kilitli_dosya": 1}) | {"siradaki_adim": "x"}) and "nan" not in t.lower()
    assert "Sürüm geçmişi" not in du.text(_state() | {"depo": {}, "siradaki_adim": "x"})  # sürüm geçmişi olmayan klasör


def test_this_repository_reports_a_consistent_state():
    s = du.state()
    assert s["kilit"]["etiket"] == "on-kayit-1" and s["kilit"]["degisen_kilitli_dosya"] == 0 and s["kilit"]["kod_ozeti"] == "47f1bc9bd64fea14" and s["deney"]["planlanan_hucre"] == 15
    assert s["denetimler"]["bozuk_gonderme"] == 0 and s["denetimler"]["dizinde_olmayan"] == [] and isinstance(s["siradaki_adim"], str) and "colab" not in s  # ağ sorulmadan çalışır


def test_a_folder_without_version_history_is_not_an_error(tmp_path):
    assert du.repo(tmp_path) == {}


def test_after_the_verdicts_the_next_step_follows_what_is_still_open(tmp_path):
    """Hükümler yazıldıktan sonra: önce anlatımın boş bölümleri, sonra model arşivi; ikisi de tamamsa yapılacak iş kalmaz."""
    done = {"asama": "hükümler yazıldı"}
    assert "boş bölümlerini doldur" in du.next_step(_state(deney=done, anlatim_bos=["ANLAM"]))
    assert du.next_step(_state(deney=done, anlatim_bos=[])).startswith("model arşivini tamamla") and "org/m9" in du.next_step(_state(deney=done, anlatim_bos=[]))
    assert du.next_step(_state(deney=done, anlatim_bos=[], modeller={"eksik": [], "bekletilen": []})).startswith("yapılacak iş kalmadı")
    (tmp_path / "guide").mkdir()
    (tmp_path / "guide" / "overview.md").write_text("giriş\n<!-- ANLAM -->\n<!-- DOĞRULAYICI-SONUÇ:BAŞ (betik yazar) -->\n", encoding="utf-8")
    assert du.narrative_gaps(tmp_path) == ["ANLAM"] and du.narrative_gaps(tmp_path / "yok") == []  # doldurulmuş bölümün işareti (":BAŞ") boş sayılmaz



def test_the_tools_test_is_reported_from_its_files(tmp_path):
    """Aracın sınaması: aşama dosyalardan okunuyor, kilitten sonra değişen dosya söyleniyor, hükümler gelince sıradaki adım ilerliyor."""
    import hashlib

    assert du.tool_test(tmp_path) == {"asama": "kilitlenmedi"}
    y, r = tmp_path / "preregistration" / "tool", tmp_path / "results" / "s"
    y.mkdir(parents=True)
    (tmp_path / "kod.py").write_text("x = 1\n")
    (y / "arac_sinamasi.toml").write_text('tohum = "0"\ncikti = "results/s"\n[[hucre]]\nmodel = "a"\n[[hucre]]\nmodel = "b"\n')
    (y / "kilit.json").write_text(json.dumps({"kilitlendi_utc": "2026-12-28T22:02:06+00:00", "dosyalar": {"kod.py": hashlib.sha256(b"x = 1\n").hexdigest()}}))
    done = dict(deney={"asama": "hükümler yazıldı"}, anlatim_bos=[], modeller={"eksik": [], "bekletilen": []})
    t = du.tool_test(tmp_path)
    assert t["asama"] == "kilitli, koşmadı" and t["plan"] == 2 and t["degisen"] == [] and "0/2 hücre" in du.next_step(_state(**done) | {"arac": t})
    r.mkdir(parents=True)
    (r / "a_t0.json").write_text('{"yalin": 1}')
    (r / "b_t0.json").write_text('{"yarim": 1}')
    assert du.tool_test(tmp_path)["asama"] == "koşuyor ya da yarım" and du.tool_test(tmp_path)["biten"] == 1
    (r / "b_t0.json").write_text('{"yalin": 1}')
    assert "make arac-sonuc" in du.next_step(_state(**done) | {"arac": du.tool_test(tmp_path)})
    (r / "karar.json").write_text(json.dumps({"A1": {"hukum": "doğrulandı"}, "A1-onarım": {"hukum": "x"}, "kapsam": {}}))
    t = du.tool_test(tmp_path)
    assert t["hukumler"] == {"A1": "doğrulandı"} and "hükümler: A1 doğrulandı" in du.text(_state(**done) | {"arac": t, "siradaki_adim": "x"})
    assert du.next_step(_state(**done) | {"arac": t, "bos_yerler": []}).startswith("yapılacak iş kalmadı") and "README.md" in du.next_step(_state(**done) | {"arac": t, "bos_yerler": ["README.md"]})
    (tmp_path / "kod.py").write_text("x = 2\n")
    assert du.tool_test(tmp_path)["degisen"] == ["kod.py"] and du.next_step(_state(**done) | {"arac": du.tool_test(tmp_path)}).startswith("DUR: aracın")
    assert du.MARK.search("önce {{AN-TABLO}}") and du.MARK.search("[SINAMA-PLAN]") and not du.MARK.search("{r1: 2}")
