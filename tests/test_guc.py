"""Güç betiği: her durumda doğru kararı veriyor mu? Deneme kipinde çalışır; hiçbir sistem ayarına dokunmaz."""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

SH = Path(__file__).resolve().parent.parent / "tools" / "power" / "nester_guc.sh"
pytestmark = pytest.mark.skipif(shutil.which("sh") is None, reason="sh yok")


def run(tmp_path, **env) -> str:
    e = {"PATH": os.environ["PATH"], "DENEME": "1", "NESTER_DURUM": str(tmp_path / "durum"), "NESTER_BEKLE": "60"} | {k: str(v) for k, v in env.items()}
    return subprocess.run(["sh", str(SH)], env=e, capture_output=True, text=True, check=True).stdout


def test_on_power_never_sleeps_and_resets_battery_clock(tmp_path):
    (tmp_path / "durum").write_text("5")
    out = run(tmp_path, NESTER_KAYNAK="AC", NESTER_UYKU_KAPALI=0)
    assert "pmset -a disablesleep 1" in out and "priz" in out
    assert not (tmp_path / "durum").exists()  # prize takılınca pil sayacı sıfırlanır
    assert "yapılacak" not in run(tmp_path, NESTER_KAYNAK="AC", NESTER_UYKU_KAPALI=1)  # ayar zaten doğruysa dokunmaz


def test_on_battery_stays_awake_for_twenty_minutes(tmp_path):
    out = run(tmp_path, NESTER_KAYNAK="Pil", NESTER_UYKU_KAPALI=0, NESTER_SIMDI=1000, NESTER_KAPAK="Yes")
    assert "pmset -a disablesleep 1" in out and "sleepnow" not in out  # kapak kapalı olsa da ilk 20 dakika uyumaz
    assert (tmp_path / "durum").read_text().strip() == "1000"
    out = run(tmp_path, NESTER_KAYNAK="Pil", NESTER_UYKU_KAPALI=1, NESTER_SIMDI=1000 + 1199, NESTER_KAPAK="Yes")
    assert "yapılacak" not in out and "uyanık" in out


def test_after_twenty_minutes_sleeps_when_lid_closed_or_idle_but_not_when_in_use(tmp_path):
    (tmp_path / "durum").write_text("1000")
    late = dict(NESTER_KAYNAK="Pil", NESTER_UYKU_KAPALI=1, NESTER_SIMDI=1000 + 1200)
    closed = run(tmp_path, **late, NESTER_KAPAK="Yes", NESTER_BOSTA=0)
    assert "pmset -a disablesleep 0" in closed and "pmset sleepnow" in closed
    idle = run(tmp_path, **late, NESTER_KAPAK="No", NESTER_BOSTA=61)
    assert "pmset sleepnow" in idle
    busy = run(tmp_path, **late, NESTER_KAPAK="No", NESTER_BOSTA=5)
    assert "pmset -a disablesleep 0" in busy and "sleepnow" not in busy and "kullanılıyor" in busy
