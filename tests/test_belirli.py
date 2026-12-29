"""Belirli kip sarmalayıcısı: kipi açıyor ve koşucuyu argümanları değiştirmeden çağırıyor mu? (model gerekmez)"""
import importlib.util
import sys
from pathlib import Path

import pytest

torch = pytest.importorskip("torch")

spec = importlib.util.spec_from_file_location("k6_belirli", Path(__file__).parents[1] / "experiments" / "k6_belirli.py")
k6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k6)


def test_wrapper_enables_deterministic_mode_and_forwards_arguments(monkeypatch):
    seen = {}
    monkeypatch.setattr(k6.runpy, "run_module", lambda name, run_name: seen.update(name=name, run_name=run_name, argv=list(sys.argv)))
    before = torch.are_deterministic_algorithms_enabled()
    try:
        k6.main(["--models", "org/m", "--tasks", "tr_harmony", "--editors", "lora", "--seeds", "0", "--out", "x"])
        assert torch.are_deterministic_algorithms_enabled() and torch.is_deterministic_algorithms_warn_only_enabled()
        assert seen["name"] == "nester.bench.run" and seen["run_name"] == "__main__"
        assert seen["argv"] == ["nester.bench.run", "--models", "org/m", "--tasks", "tr_harmony", "--editors", "lora", "--seeds", "0", "--out", "x"]
        k6.main(["--kati", "--models", "org/m", "--out", "y"])
        assert torch.are_deterministic_algorithms_enabled() and not torch.is_deterministic_algorithms_warn_only_enabled()  # katı kip: uyarı değil hata
        assert seen["argv"] == ["nester.bench.run", "--models", "org/m", "--out", "y"]  # --kati koşucuya geçmez
    finally:
        torch.use_deterministic_algorithms(before)  # diğer testleri etkilemesin


def test_env_switch_turns_on_strict_mode_and_manifest_records_it(monkeypatch):
    """NESTER_BELIRLI=1 katı kipi açar (uyarı değil hata); bildirim ve koşu anahtarı bunu taşır. Değişken yoksa hiçbir şey değişmez."""
    from types import SimpleNamespace

    from nester import manifest as mf
    from nester.bench import run
    from nester.model import deterministic_from_env

    before = torch.are_deterministic_algorithms_enabled()
    task = SimpleNamespace(digest=lambda: "d")
    args = SimpleNamespace(status="development")
    try:
        monkeypatch.delenv("NESTER_BELIRLI", raising=False)
        torch.use_deterministic_algorithms(False)
        assert deterministic_from_env() is False and not torch.are_deterministic_algorithms_enabled()
        info = mf.manifest() | {"precision": "16"}
        assert info["deterministic"] is False and "deterministic" not in run.run_key(task, args, info)  # olağan kipte anahtar eskisiyle aynı
        monkeypatch.setenv("NESTER_BELIRLI", "1")
        assert deterministic_from_env() is True
        assert torch.are_deterministic_algorithms_enabled() and not torch.is_deterministic_algorithms_warn_only_enabled()
        info = mf.manifest() | {"precision": "16"}
        assert info["deterministic"] is True and run.run_key(task, args, info)["deterministic"] is True
        torch.use_deterministic_algorithms(True, warn_only=True)
        assert mf.manifest()["deterministic"] is False  # yalnız uyarı kipi "belirli" sayılmaz
    finally:
        torch.use_deterministic_algorithms(before)
