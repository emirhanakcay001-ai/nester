"""Eski dosya adlarıyla yazılan deneylerin yeni düzen içinde denetlenmesi."""

import hashlib
import json
from pathlib import Path

from nester import arac, tool
from tools import arac_denetim as audit
from tools import kilit_kaydi as lock
from tools.layout import current_path

ROOT = Path(__file__).resolve().parents[1]


def test_historical_names_are_mapped_by_component():
    paths = {
        "resmi/arac/kilit.json": "preregistration/tool/kilit.json",
        "araclar/resmi_deney.py": "tools/resmi_deney.py",
        "results/bench-confirm/doz/a.npz": "results/bench-confirm/dose/a.npz",
        "results/dev/k7_doz_kilitli/a.npz": "results/dev/k7_dose_locked/a.npz",
        "nester/arac/akis.py": "nester/tool/akis.py",
    }
    for old, new in paths.items():
        assert current_path(old) == current_path(new) == new
    for name in ("arac-v1", "nester/arac.py", "/absolute/resmi/file", "../arac/log"):
        assert current_path(name) == name
    assert arac.SURUM == tool.SURUM


def test_moving_the_registration_does_not_allow_a_change_in_settings(tmp_path):
    name = "resmi/resmi_deney.toml"
    old = 'hipotez_dosyasi = "resmi/on_kayit.md"\ntohum_sayisi = 5\n'
    then = lock.digests(name, old.encode())
    path = tmp_path / current_path(name)
    path.parent.mkdir()
    new = old.replace("resmi/", "preregistration/")
    path.write_text(new, encoding="utf-8")
    assert lock.compare(name, then, tmp_path) == lock.SAME
    for altered in (new.replace("5", "6"), new.replace("on_kayit.md", "other.md")):
        path.write_text(altered, encoding="utf-8")
        assert lock.compare(name, then, tmp_path) == lock.CHANGED


def test_a_later_edit_requires_the_original_a_note_and_the_published_file(tmp_path):
    name = "nester/arac/akis.py"
    current = current_path(name)
    archive = {name: b"original"}
    hashes = {name: hashlib.sha256(archive[name]).hexdigest()}
    release = {current: hashlib.sha256(b"published").hexdigest()}
    path = tmp_path / current
    path.parent.mkdir(parents=True)
    path.write_bytes(b"published")
    (tmp_path / "release.json").write_text(json.dumps(release), encoding="utf-8")
    issues = [audit.DEGISMIS + name]

    def accepted(original=archive, notes=f"`{name}`"):
        return audit.released_changes(issues, original, hashes, notes, tmp_path, tmp_path)

    assert accepted() == issues
    assert not accepted(notes="")
    assert not accepted(original={name: b"altered"})
    path.write_bytes(b"altered")
    assert not accepted()
    path.unlink()
    assert not accepted()


def test_each_recorded_scene_has_a_unique_render_directory():
    video = ROOT / "guide/video"
    names = json.loads((video / "scene_paths.json").read_text(encoding="utf-8"))
    assert len(set(names.values())) == len(names)
    for timing in ("zaman.json", "zaman_en.json"):
        shots = json.loads((video / timing).read_text(encoding="utf-8"))["cekim"]
        assert {shot["ad"] for shot in shots} <= names.keys()
    assert all(folder.isascii() and folder.isalnum() for folder in names.values())
