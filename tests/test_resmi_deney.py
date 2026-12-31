"""Resmî deney kapısı: eksik, erken ya da sonradan değiştirilmiş ayarla koşu başlamamalı."""
import importlib.util
import subprocess
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent.parent / "tools" / "resmi_deney.py"


@pytest.fixture
def repo(tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location("resmi", SRC)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    monkeypatch.setattr(m, "ROOT", tmp_path)
    monkeypatch.setattr(m, "CFG", tmp_path / "preregistration" / "resmi_deney.toml")
    for d in ("preregistration", "nester", "data", "tools", "experiments", "analysis"):
        (tmp_path / d).mkdir()
    (tmp_path / "nester" / "a.py").write_text("x = 1\n")
    (tmp_path / "preregistration" / "on_kayit.md").write_text("kelime " * 200)
    run = lambda *a: subprocess.run(["git", *a], cwd=tmp_path, check=True, capture_output=True)
    run("init", "-q"), run("config", "user.email", "t@t"), run("config", "user.name", "t")
    cfg = {"karar": {"hipotez_dosyasi": "preregistration/on_kayit.md", "birincil_olcut": "x"}, "deney": {"modeller": ["m"], "gorevler": ["g"], "takim": "core", "tohum_sayisi": 5}, "kura": {"kaynak": "k", "deger": ""}}

    def write(c):
        t = "\n".join(f"[{s}]\n" + "\n".join(f"{k} = {v if isinstance(v, int) else str(v).replace(chr(39), chr(34)) if isinstance(v, list) else chr(34) + v + chr(34)}" for k, v in b.items()) for s, b in c.items())
        m.CFG.write_text(t)

    write(cfg)
    run("add", "-A"), run("commit", "-qm", "ilk")
    return m, cfg, write, run


def test_gate_sequence(repo):
    m, cfg, write, run = repo
    assert m.problems(cfg, "kilitle") == []
    assert any("etiketi yok" in p for p in m.problems(cfg, "baslat"))
    early = {**cfg, "kura": {"kaynak": "k", "deger": "42"}}
    assert any("ÖNCE" in p for p in m.problems(early, "kilitle"))
    run("tag", "-a", m.TAG, "-m", "x")
    assert any("deger boş" in p for p in m.problems(cfg, "baslat"))
    assert m.problems(early, "baslat") == []  # yalnız kura değeri eklendi
    changed = {**early, "deney": {**cfg["deney"], "tohum_sayisi": 9}}
    assert any("sonra değişmiş" in p for p in m.problems(changed, "baslat"))
    (m.ROOT / "nester" / "a.py").write_text("x = 2\n")
    assert any("değişen dosyalar" in p for p in m.problems(early, "baslat"))


def test_blank_template_is_rejected(repo):
    import tomllib

    m, *_ = repo
    blank = tomllib.loads((SRC.parent.parent / "preregistration" / "templates" / "resmi_deney.toml").read_text())
    assert len(m.problems(blank, "kilitle")) >= 6


def test_template_lines_do_not_count_as_the_written_text(repo):
    """Şablonun birebir kopyası (yalnız başlıklar ve sorular) ön kayıt sayılmaz: yalnız eklenen satırlar sayılır, altı boş kalan zorunlu başlık adıyla bildirilir."""
    m, cfg, *_ = repo
    real = (SRC.parent.parent / m.TEMPLATE).read_text(encoding="utf-8")
    (m.ROOT / m.TEMPLATE).parent.mkdir(parents=True)
    (m.ROOT / m.TEMPLATE).write_text(real, encoding="utf-8")
    f = m.ROOT / "preregistration" / "on_kayit.md"
    must = [x for x in real.splitlines() if x.startswith("## ") and "kullanacaksan" not in x]
    assert len(must) == 9 and len(real.split()) > m.MIN_WORDS  # şablon tek başına eşiği aşıyor: yalnız kelime sayan denetim onu dolu sayardı
    f.write_text(real, encoding="utf-8")
    p = m.problems(cfg, "kilitle")
    assert any("neredeyse boş" in x and "0 kelime" in x for x in p) and sum("başlıkların altında" in x for x in p) == 1
    assert m.empty_sections(real, real) == [x.strip() for x in must] and m.own_lines(real, real) == []
    mine = "bu satırı ben yazdım " * 10  # 40 kelime

    def filled(skip: str = "", drop: str = "", sub: str = "") -> str:
        out = []
        for line in real.splitlines():
            if line == drop:
                continue
            out.append(line)
            if line in must and line != skip:
                out += ["### alt başlık", mine] if line == sub else [mine]
        return "\n".join(out) + "\n"

    f.write_text(filled(), encoding="utf-8")
    assert m.problems(cfg, "kilitle") == []  # isteğe bağlı bölümler (4b, 4c, 4d) boş kalabilir
    f.write_text(filled(skip=must[1]), encoding="utf-8")
    p = m.problems(cfg, "kilitle")
    assert len(p) == 1 and must[1].lstrip("# ") in p[0] and must[0].lstrip("# ") not in p[0]
    f.write_text(filled(skip=must[1], drop=must[1]), encoding="utf-8")
    assert m.problems(cfg, "kilitle") == []  # başlığı silinen bölüm aranmaz
    f.write_text(filled(sub=must[1]), encoding="utf-8")
    assert m.problems(cfg, "kilitle") == []  # alt başlık bölümü bitirmez
    f.write_text(real + "\n" + "kendi cümlem " * 30, encoding="utf-8")  # 60 kelime: az; bütün zorunlu başlıklar da boş (son satır dokuzuncunun altında)
    p = m.problems(cfg, "kilitle")
    assert any("60 kelime" in x for x in p) and any(must[0].lstrip("# ") in x and must[8].lstrip("# ") not in x for x in p)
    assert m.own_lines("a b\nşablon satırı\n\n  c  \n", "şablon satırı\n") == ["a b", "c"]
    (m.ROOT / m.TEMPLATE).unlink()
    f.write_text(real, encoding="utf-8")
    assert m.problems(cfg, "kilitle") == []  # şablon yoksa karşılaştırılacak satır da yok: bütün kelimeler sayılır (başka dosya adıyla yazılmış ön kayıt)


def test_two_stages_predictions_must_be_committed_before_training(repo):
    """Öngörüler ayarlandıysa eğitim evresi, öngörü dosyası depoya kaydedilmeden açılmaz."""
    m, cfg, write, run = repo
    full = {**cfg, "ongoru": {"modeller": ["m"], "gorevler": ["g"]}, "harita": {"hucreler": ["m | g | h,k | onar", "m2 | g"], "tohum_sayisi": 3, "yarim": ["m2"]}}
    write(full)
    run("add", "-A"), run("commit", "-qm", "ayar"), run("tag", "-a", m.TAG, "-m", "x")
    ready = {**full, "kura": {"kaynak": "k", "deger": "42"}}
    assert m.problems(ready, "baslat") == []
    assert any("öngörü dosyası yok" in p for p in m.problems(ready, "egit"))
    d = m.ROOT / m.OUT / "_forecast"
    d.mkdir(parents=True)
    (d / "ongoruler.json").write_text("{}")
    assert any("kaydedilmemiş" in p for p in m.problems(ready, "egit"))
    run("add", "-A"), run("commit", "-qm", "öngörü")
    assert m.problems(ready, "egit") == []
    c = m.commands(ready, "ab12")
    assert c["ongoru"] == ["python analysis/radar.py gram --models m --tasks g --out results/bench-confirm/_forecast --data-seed ab12 --half", "python analysis/radar.py ongoru results/bench-confirm/_forecast"]
    assert c["egitim"][0] == "python -m nester.bench.run --models m --tasks g --suite core --seeds 100-104 --data-seed ab12 --status confirmatory --out results/bench-confirm --full-precision"
    assert c["egitim"][1].endswith("--model m --task g --seeds 100-102 --data-seed ab12 --out results/bench-confirm/map --panel-tasks h,k --yon onar")
    assert c["egitim"][2].endswith("--model m2 --task g --seeds 100-102 --data-seed ab12 --out results/bench-confirm/map --half")


def test_bad_optional_sections_are_reported(repo):
    m, cfg, *_ = repo
    bad = {**cfg, "deney": {**cfg["deney"], "duyarlik": 8}, "ongoru": {"modeller": ["m"], "gorevler": []}, "harita": {"hucreler": ["yalnız-model", "m | g | | yanlis"], "tohum_sayisi": 1}}
    p = m.problems(bad, "kilitle")
    assert sum("anlaşılmadı" in x for x in p) == 2 and any("duyarlik" in x for x in p) and any("birlikte" in x for x in p) and any("en az 3" in x for x in p)
    assert m.commands({**cfg, "deney": {**cfg["deney"], "duyarlik": 16}}, "s")["egitim"][0].endswith("--out results/bench-confirm")  # 16 bitte --full-precision yok


def test_deterministic_option_prefixes_every_command_and_is_validated(repo):
    """[deney] belirli = true: bütün komutlar katı belirli kipte koşar; değer mantıksal olmalı."""
    m, cfg, write, run = repo
    full = {**cfg, "ongoru": {"modeller": ["m"], "gorevler": ["g"]}, "harita": {"hucreler": ["m | g | h | ters"], "tohum_sayisi": 3}}
    on = {**full, "deney": {**full["deney"], "belirli": True}}
    c = m.commands(on, "ab12")
    pre = "NESTER_BELIRLI=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 python "
    assert all(x.startswith(pre) for x in c["ongoru"] + c["egitim"]) and len(c["egitim"]) == 2
    assert not any(x.startswith("NESTER_BELIRLI") for x in m.commands(full, "ab12")["egitim"])
    assert any("deney.belirli" in p for p in m.problems({**full, "deney": {**full["deney"], "belirli": "evet"}}, "denetle"))
    assert not any("deney.belirli" in p for p in m.problems(on, "denetle"))


def test_dose_cells_forecast_first_then_path(repo):
    """[doz]: öngörü kayıtları (ışınlar) depoya girmeden düzeltme evresi açılmaz; iki evrenin komutları yalnız --evre ile ayrılır."""
    m, cfg, write, run = repo
    full = {**cfg, "doz": {"hucreler": ["org/m | g | h,k | ters", "org/m2 | g | | onar"], "tohum_sayisi": 3, "yarim": ["org/m2"]}}
    write(full)
    run("add", "-A"), run("commit", "-qm", "ayar"), run("tag", "-a", m.TAG, "-m", "x")
    ready = {**full, "kura": {"kaynak": "k", "deger": "42"}}
    assert m.problems(ready, "baslat") == []
    c = m.commands(ready, "ab12")
    assert c["ongoru"] == ["python experiments/k7_doz.py --model org/m --task g --seeds 100-102 --data-seed ab12 --out results/bench-confirm/dose --panel-tasks h,k --evre ongoru --prova 0.75",
                           "python experiments/k7_doz.py --model org/m2 --task g --seeds 100-102 --data-seed ab12 --out results/bench-confirm/dose --yon onar --half --evre ongoru --prova 0.75"]
    assert c["egitim"][1:] == [x.replace("--evre ongoru --prova 0.75", "--evre yol") for x in c["ongoru"]]
    assert any("doz öngörüleri yok" in p for p in m.problems(ready, "egit"))
    d = m.ROOT / m.OUT / "dose"
    d.mkdir(parents=True)
    import json as js

    stage = lambda *names: js.dumps({"stages": [{"evre": n} for n in names]})
    for f in ("m_g_ters.json", "m2_g_onar.json"):
        (d / f).write_text("{}")  # öngörü evresi yazılmamış kayıt
    for f in ("m_g_ters.npz", "m2_g_onar.npz"):
        (d / f).write_text("x")
    assert any("doz öngörüleri depoya kaydedilmemiş" in p for p in m.problems(ready, "egit"))  # dosyalar depoda yok
    run("add", "-A"), run("commit", "-qm", "boş kayıt")
    assert any("öngörü evresi olmadan" in p for p in m.problems(ready, "egit"))  # depoda ama öngörü evresi yok
    for f in ("m_g_ters.json", "m2_g_onar.json"):
        (d / f).write_text(stage("ongoru"))
    assert any("öngörü evresi olmadan" in p for p in m.problems(ready, "egit"))  # öngörü çalışma klasöründe, depoya girmemiş
    run("add", "-A"), run("commit", "-qm", "öngörü")
    assert m.problems(ready, "egit") == []
    (d / "m_g_ters.npz").write_text("öngörü sonradan değişti")
    assert any("kayıttan sonra değişmiş" in p for p in m.problems(ready, "egit"))  # yol yokken öngörü dosyası oynamış
    run("checkout", "--", str(d / "m_g_ters.npz"))
    (d / "m_g_ters.json").write_text(stage("ongoru", "yol"))  # 2. evre başlamış, yarıda kesilmiş, sonuç henüz kaydedilmemiş
    (d / "m_g_ters.npz").write_text("öngörü + yol")
    assert m.problems(ready, "egit") == []  # sürdürmeye izin var: yeniden sıraya konabilir
    assert m.stages_of("bozuk") == [] and m.stages_of(stage("ongoru", "yol")) == ["ongoru", "yol"]
    assert any("sonra değişmiş" in p for p in m.problems({**ready, "doz": {**full["doz"], "tohum_sayisi": 5}}, "baslat"))  # doz ayarları da kilitli
    bad = {**cfg, "doz": {"hucreler": ["yalnız-model"], "tohum_sayisi": 2}}
    p = m.problems(bad, "kilitle")
    assert any("doz.hucreler: anlaşılmadı" in x for x in p) and any("doz.tohum_sayisi" in x for x in p)


def test_rehearsal_dose_is_the_same_everywhere():
    """Resmî deneyin kısa provası, çözümlemenin birincil öngörüsü ve aracın okuduğu doz aynı sayı olmalı."""
    import importlib.util
    import sys

    root = Path(__file__).parents[1]
    sys.path.insert(0, str(root / "analysis"))
    import doz

    load = lambda name, path: (lambda sp: (lambda mod: (sp.loader.exec_module(mod), mod)[1])(importlib.util.module_from_spec(sp)))(importlib.util.spec_from_file_location(name, path))
    dn, m = load("denetim_arac", root / "tools" / "denetim.py"), load("resmi_arac", SRC)
    assert f"prova@{m.REHEARSAL}" in doz.PRIMARY and dn.REHEARSAL == m.REHEARSAL and m.REHEARSAL in doz.REHEARSAL_DOSES


def test_colab_queue_first_tells_the_machine_which_commit_the_code_is(capsys):
    """Komutlar Colab sırasına konmadan önce depo kaydı makineye bildirilir (koşuların bildirimi onu yazar); --colab yoksa hiçbir şey çalıştırılmaz."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("resmi_emit", SRC)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    calls = []
    fake = lambda argv, **kw: calls.append(argv[2:])
    m.emit(["python a.py", "python b.py"], colab=True, run=fake)
    assert calls == [["kayit"], ["ekle", "python a.py"], ["ekle", "python b.py"]]
    calls.clear()
    m.emit(["python a.py"], colab=False, run=fake)
    assert calls == [] and "python a.py" in capsys.readouterr().out


def test_doz_cell_may_name_another_recipe_and_gets_its_own_folder(repo):
    """[doz] satırında isteğe bağlı beşinci alan başka bir düzeltme tarifidir (ör. metin koruması kapalı); tarifli hücre ayrı klasöre yazılır, olağan hücreyle karışmaz."""
    m, cfg = repo[0], repo[1]
    full = {**cfg, "doz": {"hucreler": ["org/m | g | h | ters", "org/m | g | h | ters | lora:beta=0", "org/m | g | | onar | lora:rank=16,beta=0"], "tohum_sayisi": 3}}
    x = m.cells(full, "doz")
    assert [c["ok"] for c in x] == [True, True, True] and [c["spec"] for c in x] == ["", "lora:beta=0", "lora:rank=16,beta=0"]
    assert [m.doz_dir(c) for c in x] == ["results/bench-confirm/dose", "results/bench-confirm/dose_beta0", "results/bench-confirm/dose_rank16beta0"]
    assert m.doz_dirs(full) == ["results/bench-confirm/dose", "results/bench-confirm/dose_beta0", "results/bench-confirm/dose_rank16beta0"]
    assert m.doz_files(x[1]) == ["results/bench-confirm/dose_beta0/m_g_ters.json", "results/bench-confirm/dose_beta0/m_g_ters.npz"]
    c = m.commands(full, "ab12")
    assert c["ongoru"][1] == "python experiments/k7_doz.py --model org/m --task g --seeds 100-102 --data-seed ab12 --out results/bench-confirm/dose_beta0 --panel-tasks h --spec lora:beta=0 --evre ongoru --prova 0.75"
    assert c["egitim"][-1].endswith("--out results/bench-confirm/dose_rank16beta0 --yon onar --spec lora:rank=16,beta=0 --evre yol") and "--spec" not in c["ongoru"][0]
    for bad in ("org/m | g | h | ters | beta=0", "org/m | g | h | ters | lora:beta=0; rm -rf x", "org/m | g | h | ters | lora:beta=0 | fazla"):
        assert any("doz.hucreler: anlaşılmadı" in p for p in m.problems({**cfg, "doz": {"hucreler": [bad], "tohum_sayisi": 3}}, "kilitle"))
    assert not m.cells({**cfg, "harita": {"hucreler": ["org/m | g | h | ters | lora:beta=0"]}})[0]["ok"]  # harita satırında tarif alanı yok


def test_locked_list_covers_the_scripts_that_produce_and_read_the_results():
    """Etiketten sonra değişmemesi gerekenler: deney kodu, veri ve sonucu okuyan çözümleme betikleri (dört göz tablosu dahil); listedeki her yol depoda var."""
    spec = importlib.util.spec_from_file_location("resmi_kilit", SRC)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for path in ("nester", "experiments/k7_doz.py", "analysis/doz.py", "analysis/k9_tablo.py", "analysis/on_kayit_karar.py", "data", "tools/resmi_deney.py"):
        assert path in m.LOCKED, path
    assert all((SRC.parent.parent / path).exists() for path in m.LOCKED)


def test_who_ran_each_step_is_required_and_recorded(repo, capsys):
    """Kilitleme, başlatma ve eğitim adımlarını kimin çalıştırdığı zorunludur ve kayda olduğu gibi yazılır (etiket iletisi, _baslatma.json); denetle bunu istemez."""
    import json as js

    m, cfg, write, run = repo
    for step in ("kilitle", "baslat", "egit"):
        with pytest.raises(SystemExit) as e:
            m.main([step])
        assert "--kim gerekli" in str(e.value)
    m.main(["denetle"])
    assert "Sıradaki adım" in capsys.readouterr().out
    (m.ROOT / "preregistration" / "on_kayit.md").write_text("kelime " * 201)  # kaydedilmemiş bir değişiklik: kilit onu kendi kaydıyla depoya alır
    m.main(["kilitle", "--kim", "otomatik"])
    msg = subprocess.run(["git", "tag", "-l", "-n3", m.TAG], cwd=m.ROOT, capture_output=True, text=True).stdout
    assert m.WHO["otomatik"] in msg
    assert m.WHO["otomatik"] in subprocess.run(["git", "log", "-1", "--format=%s"], cwd=m.ROOT, capture_output=True, text=True).stdout
    write({**cfg, "kura": {"kaynak": "k", "deger": "42"}})
    m.main(["baslat", "--kim", "otomatik"])  # öngörü evresi ayarlı değil: doğrudan 2. evrenin komutları yazılır
    rec = js.loads((m.ROOT / m.OUT / "_baslatma.json").read_text(encoding="utf-8"))
    assert rec["baslatan"] == m.WHO["otomatik"] and rec["egitim"] == [] and rec["onceki"] == []
    m.main(["egit", "--kim", "sahip"])
    m.main(["baslat", "--kim", "sahip"])  # yeniden başlatma: ilk kayıt ve eğitim kayıtları silinmez
    rec = js.loads((m.ROOT / m.OUT / "_baslatma.json").read_text(encoding="utf-8"))
    assert rec["baslatan"] == m.WHO["sahip"] and [x["baslatan"] for x in rec["egitim"]] == [m.WHO["sahip"]]
    assert [x["baslatan"] for x in rec["onceki"]] == [m.WHO["otomatik"]] and "egitim" not in rec["onceki"][0]


def test_lock_refuses_uncommitted_locked_code_and_freezes_the_hypothesis_file(repo):
    """Etiket kaydedilmiş kodu kilitler: kilitli yollarda kaydedilmemiş değişiklik varken kilit atılmaz. Kilitten sonra hipotez dosyası da değişemez."""
    m, cfg, write, run = repo
    (m.ROOT / "nester" / "a.py").write_text("x = 3\n")
    assert any("kaydedilmemiş değişiklik" in p for p in m.problems(cfg, "kilitle"))
    run("add", "-A"), run("commit", "-qm", "kod")
    assert m.problems(cfg, "kilitle") == []
    run("tag", "-a", m.TAG, "-m", "x")
    ready = {**cfg, "kura": {"kaynak": "k", "deger": "42"}}
    assert m.problems(ready, "baslat") == []
    (m.ROOT / "preregistration" / "on_kayit.md").write_text("kelime " * 200 + "sonradan eklendi")
    assert any("değişen dosyalar" in p and "on_kayit.md" in p for p in m.problems(ready, "baslat"))


def test_a_cell_that_left_no_record_in_stage_one_can_be_declared_and_is_skipped(repo, capsys):
    """Bir doz hücresi 1. evrede hiç kayıt bırakmadıysa (model açılamadı, kural kurulamadı) nedeniyle bildirilir; 2. evre onu atlar, diğer hücreler koşar.
    Öngörü kaydı olan hücre bildirilemez; bildirim depoya girmeden 2. evre açılmaz."""
    import json as js

    m, cfg, write, run = repo
    full = {**cfg, "doz": {"hucreler": ["org/m | g | h | ters", "org/m2 | g | h | ters"], "tohum_sayisi": 3}}
    write(full)
    run("add", "-A"), run("commit", "-qm", "ayar"), run("tag", "-a", m.TAG, "-m", "x")
    ready = {**full, "kura": {"kaynak": "k", "deger": "42"}}
    write(ready)
    m.main(["baslat", "--kim", "otomatik"])
    d = m.ROOT / m.OUT / "dose"
    d.mkdir(parents=True, exist_ok=True)
    (d / "m_g_ters.json").write_text(js.dumps({"stages": [{"evre": "ongoru"}]}))
    (d / "m_g_ters.npz").write_text("x")
    run("add", "-A"), run("commit", "-qm", "öngörü (bir hücre)")
    assert any("doz öngörüleri yok" in p and "kosamadi" in p for p in m.problems(ready, "egit"))  # ikinci hücrenin kaydı yok: 2. evre açılmaz
    for bad in (["kosamadi", "--kim", "otomatik", "--hucre", "org/m | g", "--neden", "x"],  # kaydı olan hücre
                ["kosamadi", "--kim", "otomatik", "--hucre", "org/m2 | g"],  # neden yok
                ["kosamadi", "--kim", "otomatik", "--hucre", "org/yok | g", "--neden", "x"]):  # ayar dosyasında olmayan hücre
        with pytest.raises(SystemExit):
            m.main(bad)
    assert not (m.ROOT / m.SKIP).exists()
    m.main(["kosamadi", "--kim", "otomatik", "--hucre", "org/m2|g", "--neden", "model açılamadı: OSError"])
    rec = js.loads((m.ROOT / m.SKIP).read_text(encoding="utf-8"))
    assert list(rec) == ["results/bench-confirm/dose/m2_g_ters.json"] and rec[list(rec)[0]]["bildiren"] == m.WHO["otomatik"] and "OSError" in rec[list(rec)[0]]["neden"]
    assert any("bildirimi depoya kaydedilmemiş" in p for p in m.problems(ready, "egit"))
    run("add", "-A"), run("commit", "-qm", "koşamayan hücre")
    assert m.problems(ready, "egit") == []
    c = m.commands(ready, "ab12", skip=set(m.declared()))
    assert len(c["ongoru"]) == 2 and [x for x in c["egitim"] if "k7_doz" in x] == [c["ongoru"][0].replace("--evre ongoru --prova 0.75", "--evre yol")]
    capsys.readouterr()
    m.main(["egit", "--kim", "otomatik"])
    out = capsys.readouterr().out
    assert "--model org/m " in out and "--model org/m2 " not in out
    (d / "m2_g_ters.json").write_text("{}")  # bildirilen hücrenin kaydı sonradan ortaya çıkarsa çelişki bildirilir
    assert any("hem 'koşamadı'" in p for p in m.problems(ready, "egit"))
