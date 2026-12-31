"""Hat provası betiğinin parçaları: ayar dosyası kapıdan geçiyor mu, adım kaydı doğru mu, özet ne diyor? (Provanın kendisi model ister; burada koşmaz.)"""
import importlib.util
import os
import subprocess
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


hp, rd = load("hat_provasi"), load("resmi_deney")


def test_rehearsal_config_passes_the_gate_checks_except_the_real_files():
    cfg = tomllib.loads(hp.config())
    cells = rd.cells(cfg, "doz")
    assert [c["ok"] for c in cells] == [True, True] and cells[1]["spec"] == "lora:beta=0" and cfg["kura"]["deger"] == "" and cfg["deney"]["tohum_sayisi"] >= 5
    bad = [p for p in rd.problems(cfg, "kilitle") if "hipotez_dosyasi" not in p and "etiketi zaten var" not in p and "kaydedilmemiş değişiklik" not in p]  # son ikisi deponun o anki durumuna bağlıdır, ayar dosyasına değil
    assert bad == []  # kopyada yer tutucu dosya yazılınca kilide hazır
    assert tomllib.loads(hp.config(lottery="x"))["kura"]["deger"] == "x" and len(hp.PLACEHOLDER.split()) >= 150 and "DEĞİLDİR" in hp.PLACEHOLDER


def test_the_copy_is_a_fresh_repository_without_the_official_results(tmp_path):
    root = tmp_path / "proje"
    for f in ("nester/a.py", "preregistration/on_kayit.md", "preregistration/kilit_kaydi.json", "results/dev/x.json", "results/bench-confirm/karar.md", ".venv/kitaplik.py", "models/agirlik.bin"):
        (root / f).parent.mkdir(parents=True, exist_ok=True)
        (root / f).write_text("x")
    names = lambda c: sorted(p.relative_to(c).as_posix() for p in c.rglob("*") if p.is_file() and ".git" not in p.relative_to(c).parts)  # noqa: E731
    want = ["nester/a.py", "preregistration/on_kayit.md", "results/dev/x.json"]
    assert hp.make_copy(tmp_path / "k1", root) == "" and names(tmp_path / "k1") == want and (tmp_path / "k1" / ".git").is_dir()  # sürüm geçmişi olmayan klasör
    (root / ".gitignore").write_text(".venv/\nmodels/\n")
    git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=root, check=True, capture_output=True, text=True).stdout.strip()  # noqa: E731
    git("init", "-q"), git("add", "-A"), git("commit", "-qm", "x"), git("tag", "on-kayit-1")
    assert hp.make_copy(tmp_path / "k2", root) == git("rev-parse", "HEAD") and names(tmp_path / "k2") == sorted([*want, ".gitignore"])


def test_step_records_exit_codes_and_stops_on_surprise(tmp_path):
    log = []
    hp.step(log, "tamam", "echo bir && echo iki", tmp_path, dict(os.environ))
    hp.step(log, "reddedilmeli", "echo hayır >&2; exit 1", tmp_path, dict(os.environ), expect=1)
    assert [s["ok"] for s in log] == [True, True] and log[0]["tail"] == ["bir", "iki"] and log[1]["exit"] == 1 and log[1]["tail"] == ["hayır"]
    with pytest.raises(SystemExit):
        hp.step(log, "beklenmedik", "exit 3", tmp_path, dict(os.environ))
    assert log[-1]["ok"] is False and log[-1]["exit"] == 3


def test_summary_says_it_is_not_the_official_experiment():
    rec = {"git": "a" * 40, "model": hp.MODEL, "seconds": 600.0, "device": "arm64", "ok": True,
           "steps": [{"step": "denetle", "expected": 0, "exit": 0, "seconds": 1.0, "ok": True}, {"step": "yalnız yazdırıldı", "expected": None, "exit": None, "seconds": 0.0, "ok": True}]}
    md = hp.markdown(rec)
    assert "Bu, resmî deney değildir." in md and "bütün adımlar beklendiği gibi" in md and "| 2 | yalnız yazdırıldı | – | – | 0 | tamam |" in md
    assert "BEKLENMEDİK" in hp.markdown(rec | {"ok": False, "steps": [rec["steps"][0] | {"ok": False}]})
