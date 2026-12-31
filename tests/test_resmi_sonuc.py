"""Resmî deneyin sonuç zinciri: hangi adımlar, hangi sırayla; dört göz hücresi nasıl tanınır; hata olunca nerede durur? (Çözümleme betiklerinin kendisi burada koşmaz.)"""
import importlib.util
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).parents[1]


def load():
    spec = importlib.util.spec_from_file_location("resmi_sonuc", ROOT / "tools" / "resmi_sonuc.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def cell(d: Path, name: str, task: str, panels: list[str]) -> None:
    """Bir hücre kaydının iskeleti: düzeltilen kural, bakılan kuralların panelleri ve yanında bir dizi dosyası."""
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}.json").write_text(json.dumps({"task": task, "panels": {"kardes": {}, "denetim": {}} | {f"dil:{p}": {} for p in panels} | {f"gercek:{p}": {} for p in panels}}))
    (d / f"{name}.npz").write_bytes(b"x")


def test_four_quadrant_cell_is_recognised_by_two_rules_of_one_language():
    rs = load()
    assert rs.is_quad({"task": "es_number", "panels": {"dil:en_number": {}, "dil:es_gender": {}, "dil:tr_harmony": {}}})  # düzeltilen kuralın dilinden ikinci bir kural
    assert rs.is_quad({"task": "en_number", "panels": {"dil:es_number": {}, "dil:es_gender": {}}})  # diğer dilden iki ayrı kural
    assert not rs.is_quad({"task": "tr_harmony", "panels": {"kardes": {}, "dil:hu_harmony": {}, "dil:fi_harmony": {}, "dil:en_number": {}, "gercek:hu_harmony": {}}})
    assert rs.tasks_of({"task": "a_x", "panels": {"dil:b_y": {}, "gercek:b_y": {}, "denetim": {}}}) == ["a_x", "b_y"]


def test_plan_orders_the_steps_and_skips_what_is_absent(tmp_path):
    rs = load()
    run = lambda *a: subprocess.run(["git", *a], cwd=tmp_path, check=True, capture_output=True)
    head = lambda: subprocess.run(["git", "rev-parse", "HEAD"], cwd=tmp_path, capture_output=True, text=True).stdout.strip()
    run("init", "-q"), run("config", "user.email", "t@t"), run("config", "user.name", "t")
    root, dev = tmp_path / "results" / "bench-confirm", tmp_path / "results" / "dev" / "k7_dose_full"
    steps, skipped = rs.plan(root, dev, cwd=tmp_path)
    assert steps == [] and any("doz hücresi yok" in s for s in skipped)
    cell(root / "dose", "m_tr_harmony_ters", "tr_harmony", ["hu_harmony", "en_number"])
    (root / "dose" / "doz_ozet.json").write_text("{}")  # türetilmiş dosyalar hücre sayılmaz
    (root / "dose" / "_x.json").write_text("{}")
    (root / "dose" / "yalniz_json.json").write_text("{}")  # yanında dizi dosyası yok
    assert [f.name for f in rs.cell_files(root / "dose")] == ["m_tr_harmony_ters.json"]
    steps, skipped = rs.plan(root, dev, cwd=tmp_path)
    assert [n for n, _ in steps] == ["doz–yanıt hücre özetleri (dose)", "kilitli sınama", "bağımsız yeniden hesap", "ön kayıt kararları", "görseller (dose)"]
    assert any("bütünlük denetimi" in s for s in skipped) and any("dört göz" in s for s in skipped) and any("takımın kaydı yok" in s for s in skipped) and any("harita" in s for s in skipped)
    run("add", "-A"), run("commit", "-qm", "öngörüler, ilk parti")
    first = head()
    cell(root / "dose", "m_es_number_ters", "es_number", ["en_number", "es_gender", "tr_harmony"])
    cell(root / "dose_beta0", "m_tr_harmony_ters", "tr_harmony", ["hu_harmony"])
    (root / "m" / "en_number").mkdir(parents=True)
    (root / "m" / "en_number" / "_session.json").write_text("{}")
    (root / "map").mkdir()
    (root / "map" / "m_tr_harmony.json").write_text("{}")
    run("add", "-A"), run("commit", "-qm", "öngörüler, ikinci parti")
    second = head()
    (root / "dose" / "m_tr_harmony_ters.json").write_text(json.dumps({"task": "tr_harmony", "panels": {"dil:hu_harmony": {}}, "yol": True}))  # yol sonradan eklendi: kilit kaydı değişmez
    run("add", "-A"), run("commit", "-qm", "yol")
    steps, skipped = rs.plan(root, dev, cwd=tmp_path)
    assert [n for n, _ in steps] == ["ana sınama takımının raporu", "harita özeti", "doz–yanıt hücre özetleri (dose)", "doz–yanıt hücre özetleri (dose_beta0)", "kilitli sınama", "bütünlük denetimi",
                                    "tarif karşılaştırması (dose_beta0)", "dört göz tablosu", "bağımsız yeniden hesap", "ön kayıt kararları", "görseller (dose)", "görseller (dose_beta0)", "dört göz görseli"]
    assert skipped == [] and dict(steps)["bütünlük denetimi"][-2:] == [first, second]  # eskiden yeniye; yolu ekleyen kayıt kilit sayılmaz
    assert dict(steps)["kilitli sınama"][-3:] == ["kilitli", str(dev), str(root / "dose")] and dict(steps)["tarif karşılaştırması (dose_beta0)"][-2:] == [str(root / "dose"), str(root / "dose_beta0")]
    assert [n for n, _ in rs.plan(root, dev, figures=False, cwd=tmp_path)[0]][-1] == "ön kayıt kararları"
    with_cfg = rs.plan(root, dev, cwd=tmp_path, cfg={"deney": {"takim": "core", "tohum_sayisi": 5}})[0]
    assert [n for n, _ in with_cfg][:2] == ["ana sınama takımında eksik iş denetimi", "ana sınama takımının raporu"] and dict(with_cfg)["ana sınama takımında eksik iş denetimi"][-4:] == ["--seeds", "100-104", "--suite", "core"]


def test_nonfinite_scan_names_the_files(tmp_path):
    """Sonlu olmayan sayı taraması: temiz dosya listeye girmez; NaN ya da sonsuz içeren dosya sayısıyla, okunamayan dosya -1 ile girer; tam sayı dizileri taranmaz."""
    import numpy as np

    rs = load()
    (tmp_path / "dose").mkdir()
    np.savez(tmp_path / "dose" / "temiz.npz", a=np.arange(6.0), y=np.arange(3))
    np.savez(tmp_path / "dose" / "kirli.npz", a=np.array([1.0, np.nan, np.inf]), b=np.array([[0.0, -np.inf]]))
    (tmp_path / "bozuk.npz").write_bytes(b"dizi dosyasi degil")
    assert rs.nonfinite(tmp_path) == {"bozuk.npz": -1, "dose/kirli.npz": 3}
    rec = {"root": "r", "dev": "d", "planned": 1, "steps": [{"step": "bir", "command": "a", "exit": 0, "seconds": 0.1, "tail": []}], "skipped": [], "lock_commits": [], "ok": True, "git": "b" * 40,
           "finished_utc": "2027-01-01T00:00:00+00:00", "nonfinite": rs.nonfinite(tmp_path)}
    assert "**VAR**: `bozuk.npz`: -1; `dose/kirli.npz`: 3" in rs.markdown(rec) and "taraması (bütün `.npz` dosyaları): yok." in rs.markdown(rec | {"nonfinite": {}})


def test_chain_stops_at_the_first_failure_and_says_where():
    rs = load()

    class R:
        def __init__(self, code: int, out: str = ""):
            self.returncode, self.stdout, self.stderr = code, out, ""

    calls = []

    def fake(cmd, **kw):
        calls.append(cmd)
        return R(0 if len(calls) < 2 else 3, "satır bir\nson satır")

    log = rs.execute([("bir", ["py", "a"]), ("iki", ["py", "b"]), ("üç", ["py", "c"])], run=fake)
    assert [s["exit"] for s in log] == [0, 3] and len(calls) == 2 and log[1]["tail"] == ["satır bir", "son satır"] and log[0]["tail"] == [] and log[0]["command"] == "a"
    rec = {"root": "r", "dev": "d", "planned": 3, "steps": log, "skipped": ["x: yok"], "lock_commits": ["a" * 40], "ok": False, "git": "b" * 40, "finished_utc": "2027-01-01T00:00:00+00:00"}
    md = rs.markdown(rec)
    assert "ZİNCİR DURDU" in md and "(1 / 3 adım)" in md and "Duran adım: **iki**" in md and "`aaaaaaaaaa`" in md and "- x: yok" in md
    assert "bütün adımlar çalıştı" in rs.markdown(rec | {"ok": True, "steps": log[:1], "planned": 1})


def test_conditions_scan_is_reported_but_does_not_stop_the_chain(tmp_path):
    rs = load()

    class R:
        def __init__(self, code, out):
            self.returncode, self.stdout, self.stderr = code, out, ""

    seen = []

    def run(cmd, **kw):
        seen.append(cmd)
        return R(1, "33 kayıt; fark: 2\n  FARK dose/x.json: ekran kartı: beklenen A100, kayıttaki Tesla T4\n")

    c = rs.conditions(tmp_path, run=run)
    assert c == {"exit": 1, "ran": True, "summary": "33 kayıt; fark: 2"} and seen[0][1].endswith("analysis/kosul_denetim.py") and seen[0][2] == str(tmp_path)
    broken = rs.conditions(tmp_path, run=lambda cmd, **kw: R(1, ""))  # betik sonuna varamadı (çıktı yok): "fark" denmez
    assert broken["ran"] is False
    rec = {"root": "r", "dev": "d", "planned": 0, "steps": [], "skipped": [], "lock_commits": [], "ok": True, "git": "abc", "finished_utc": "2027-01-01T00:00:00+00:00",
           "nonfinite": {}, "conditions": c}
    assert "**FARK VAR**" in rs.markdown(rec) and "preregistration/sapmalar.md" in rs.markdown(rec) and "bütün adımlar çalıştı" in rs.markdown(rec)  # fark zinciri "durdu" yapmaz
    assert "fark yok (33 kayıt; fark: 0)" in rs.markdown(rec | {"conditions": {"exit": 0, "ran": True, "summary": "33 kayıt; fark: 0"}})
    assert "Koşul denetimi" not in rs.markdown({k: v for k, v in rec.items() if k != "conditions"})  # eski kayıtlar (alan yok) da yazılabilir
    md = rs.markdown(rec | {"conditions": broken | {"summary": "ön kayıtta donanım cümlesi yok"}})
    assert "**DENETİM ÇALIŞMADI**" in md and "FARK VAR" not in md


def test_without_version_history_the_lock_record_takes_its_place(tmp_path):
    rs = load()
    root, dev = tmp_path / "results" / "bench-confirm", tmp_path / "results" / "dev" / "k7_dose_full"
    cell(root / "dose", "m_tr_harmony_ters", "tr_harmony", ["hu_harmony"])
    steps, skipped = rs.plan(root, dev, cwd=tmp_path)  # .git yok
    assert dict(steps)["bütünlük denetimi (kilit kaydıyla)"][-2].endswith("tools/kilit_kaydi.py") and not any("bütünlük" in s for s in skipped)
    rec = {"steps": [], "planned": 0, "root": "results/bench-confirm", "dev": "results/dev/k7_dose_full", "finished_utc": "2026-12-28T00:00:00+00:00", "git": "", "ok": True,
           "skipped": [], "nonfinite": {}, "lock_commits": []}
    md = rs.markdown(rec)
    assert "sürüm:" not in md and "`karar.md`" in md and "nan" not in md.lower()


def test_commands_are_recorded_with_paths_relative_to_the_project(tmp_path):
    """Sonuç dosyalarına bilgisayara özgü yol girmez: klasörün içindeki yollar kısaltılır, dışındakiler olduğu gibi kalır."""
    seen = []

    class Done:
        returncode, stdout, stderr = 0, "", ""

    def fake(cmd, **kw):
        seen.append(cmd)
        return Done()

    log = load().execute([("adım", ["/usr/bin/python", f"{tmp_path}/analysis/x.py", f"{tmp_path}/results/a", "/baska/yol", "--secenek"])], cwd=tmp_path, run=fake)
    assert seen == [["/usr/bin/python", "analysis/x.py", "results/a", "/baska/yol", "--secenek"]] and log[0]["command"] == "analysis/x.py results/a /baska/yol --secenek"


def test_a_github_release_commit_is_not_a_pretraining_forecast(tmp_path):
    rs = load()
    root = tmp_path / "results/bench-confirm"
    cell(root / "dose", "m_tr_harmony_ters", "tr_harmony", ["hu_harmony"])
    record = tmp_path / "preregistration/kilit_kaydi.json"
    record.parent.mkdir()
    record.write_text("{}", encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
    subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@ornek.org", "-c", "commit.gpgsign=false", "commit", "-qm", "Publish"], cwd=tmp_path, check=True)
    steps, _ = rs.plan(root, tmp_path / "dev", cwd=tmp_path)
    assert rs.lock_commits(rs.cell_files(root / "dose"), tmp_path) == []
    assert "bütünlük denetimi (kilit kaydıyla)" in dict(steps)
    assert not rs.published_results(tmp_path / "other", tmp_path)
