"""Sonuç dizini: sayılar kayıtların bildiriminden mi okunuyor; açıklaması olmayan klasör ve var olmayan betik yakalanıyor mu?"""
import importlib.util
import json
from pathlib import Path

spec = importlib.util.spec_from_file_location("sonuc_dizini", Path(__file__).parents[1] / "araclar" / "sonuc_dizini.py")
sd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sd)

ENTRIES = [("1. İlk", "results/dev/g_*", "tek tek dosyalar", "experiments/a.py", "docs/a.md"),
           ("2. Ana", "results/dev/k1", "bir klasör", "experiments/a.py --x · python -m paket.modul", "docs/a.md"),
           ("3. Asıl", "results/bench-confirm", "asıl deney", "araclar/yok.py", "docs/a.md")]


def _tree(tmp_path) -> Path:
    (tmp_path / "results" / "dev" / "k1" / "figures").mkdir(parents=True)
    (tmp_path / "experiments").mkdir()
    (tmp_path / "docs").mkdir()
    (tmp_path / "experiments" / "a.py").write_text("")
    (tmp_path / "docs" / "a.md").write_text("")
    rec = {"manifest": {"started_utc": "2026-12-25T10:00:00+00:00", "device": "Tesla T4", "code_sha256": "abcdef0123456789"}, "finished_utc": "2026-12-25T11:30:00+00:00"}
    (tmp_path / "results" / "dev" / "k1" / "h.json").write_text(json.dumps(rec))
    (tmp_path / "results" / "dev" / "k1" / "h.npz").write_bytes(b"x" * 2000)
    (tmp_path / "results" / "dev" / "k1" / "ozet.json").write_text(json.dumps({"bildirimi": "yok"}))
    (tmp_path / "results" / "dev" / "k1" / "bozuk.json").write_text("{yarım")
    (tmp_path / "results" / "dev" / "k1" / "figures" / "a.png").write_bytes(b"p")
    (tmp_path / "results" / "dev" / "g_bir.json").write_text(json.dumps({"manifest": {"started_utc": "2026-12-23T09:00:00+00:00", "device": "arm"}}))
    return tmp_path


def test_numbers_come_from_the_manifests(tmp_path, monkeypatch):
    root = _tree(tmp_path)
    s = sd.stats(sd.files_of(sd.matches(root, "results/dev/k1")))
    assert s["dosya"] == 5 and s["kayit"] == 1 and (s["ilk"], s["son"]) == ("2026-12-25T10:00", "2026-12-25T11:30") and s["kartlar"] == ["Tesla T4"] and s["kodlar"] == ["abcdef01"]
    monkeypatch.setattr(sd, "ENTRIES", ENTRIES)
    md, miss = sd.markdown(root)
    assert miss == [] and "| `results/dev/k1/` | bir klasör | `experiments/a.py --x` · `python -m paket.modul` | 5 (2 KB) | 1 | 2026-12-25 10:00 → 2026-12-25 11:30 | Tesla T4 | `abcdef01` | `docs/a.md` |" in md
    assert "| `results/dev/g_*` | tek tek dosyalar |" in md and "2026-12-23 09:00 |" in md and "Henüz koşmadı" in md and "nan" not in md.lower()


def test_an_undescribed_folder_and_a_cited_missing_script_are_reported(tmp_path, monkeypatch):
    root = _tree(tmp_path)
    monkeypatch.setattr(sd, "ENTRIES", ENTRIES)
    (root / "results" / "dev" / "yeni_klasor").mkdir()
    (root / "results" / "kosu.log").write_text("günlük")
    assert sd.uncovered(root) == ["results/kosu.log", "results/dev/yeni_klasor"]
    md, miss = sd.markdown(root)
    assert miss == ["results/kosu.log", "results/dev/yeni_klasor"] and "## Dizinde açıklaması olmayanlar" in md and "- `results/dev/yeni_klasor`" in md
    assert sd.cited(root) == ["araclar/yok.py"]
    (root / "results" / "bench-confirm").mkdir()  # asıl deneyin klasörü oluşunca kendi satırıyla dökülür
    assert "| `results/bench-confirm/` | asıl deney |" in sd.markdown(root)[0]


def test_this_repository_is_fully_described():
    assert sd.uncovered(sd.ROOT) == [] and sd.cited(sd.ROOT) == []
    assert len({e[1] for e in sd.ENTRIES}) == len(sd.ENTRIES)  # aynı yol iki kez anlatılmaz
