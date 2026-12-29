"""Tamlık denetimi: silinen işi buluyor, tamamlanmış işi eksik saymıyor mu?"""
import importlib.util
import json
from pathlib import Path

import pytest

pytest.importorskip("torch")
spec = importlib.util.spec_from_file_location("eksik", Path(__file__).parents[1] / "analysis" / "eksik.py")
ek = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ek)


def test_expected_count_matches_design():
    names = ek.expected(["t", "a", "b", "c"], "core", [0, 1, 2, 3, 4])
    assert len(names) == len(set(names)) == 5 + 5 * (1 + 1 + 1 + 3)  # ayar düzenlemeleri bir kez; random, lora, plasebo ve üç koruyucu her tohumda


def test_missing_and_stale_failure(tmp_path):
    d = tmp_path / "m" / "x"
    d.mkdir(parents=True)
    (d / "_session.json").write_text(json.dumps({"forms": [{"name": "t"}, {"name": "a"}]}))
    names = ek.expected(["t", "a"], "core", [0, 1])
    for n in names:
        (d / f"{n}.json").write_text("{}")
    (d / f"{names[0]}.failed.json").write_text("{}")  # sonradan başarıyla koşmuş: eksik değil
    assert ek.missing(tmp_path, "core", [0, 1])["m/x"]["eksik"] == []
    gone = names[-1]
    (d / f"{gone}.json").unlink()
    r = ek.missing(tmp_path, "core", [0, 1])["m/x"]
    assert r["eksik"] == [gone] and r["hatali"] == []
    (d / f"{gone}.failed.json").write_text("{}")
    assert ek.missing(tmp_path, "core", [0, 1])["m/x"]["hatali"] == [gone]


def test_nonfinite_scores_are_reported(tmp_path):
    """Tek bir NaN bile kaydı 'bozuk' yapar; sağlam dosyalar ve başka biçimdeki eski dosyalar sayılmaz."""
    import numpy as np

    from analysis.eksik import nonfinite

    d = tmp_path / "M" / "tr_harmony"
    d.mkdir(parents=True)
    ok = np.ones((6, 3), dtype=np.float32)
    bad = ok.copy()
    bad[2, 1], bad[4, 0] = np.nan, np.inf
    np.savez_compressed(d / "_base.npz", s=ok, y=np.ones(6, bool))
    np.savez_compressed(d / "lora__s0.npz", s=bad)
    np.savez_compressed(tmp_path / "eski.npz", başka=ok)
    assert nonfinite(tmp_path) == {"M/tr_harmony/lora__s0.npz": 2}
