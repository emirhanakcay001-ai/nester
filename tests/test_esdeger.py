"""Eşdeğerlik denetimi: aynı kayıtları aynı, farklı kayıtları farklı buluyor mu?"""
import importlib.util
import json
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location("esdeger", Path(__file__).parents[1] / "analysis" / "esdeger.py")
es = importlib.util.module_from_spec(spec)
spec.loader.exec_module(es)


def _cell(d: Path, code: str, shift: float = 0.0) -> Path:
    d.mkdir(parents=True)
    (d / "_session.json").write_text(json.dumps({"key": {"code": code, "digest": "x"}}))
    s = np.arange(12, dtype=np.float32).reshape(6, 2) - 5
    np.savez_compressed(d / "_base.npz", s=s, y=np.array([1, 0, 1, 0, 1, 0], bool))
    np.savez_compressed(d / "lora__s0.npz", s=-s + shift)
    (d / "lora__s0.json").write_text(json.dumps({"result": {"j": {"a": -1.0, "b": -1.0 + shift}}, "edit": {"val_j": [-0.9]}}))
    (d / "lora__s1.failed.json").write_text("{}")
    return d


def test_identical_and_different_runs(tmp_path):
    a, b, c = _cell(tmp_path / "a", "eski"), _cell(tmp_path / "b", "yeni"), _cell(tmp_path / "c", "yeni", shift=0.5)
    same = es.compare(a, b)
    assert same["identical"] and same["key_diff"] == {"code": ["eski", "yeni"]} and list(same["jobs"]) == ["lora__s0"]
    diff = es.compare(a, c)
    assert not diff["identical"] and diff["jobs"]["lora__s0"]["max_abs_score_diff"] == 0.5 and diff["jobs"]["lora__s0"]["max_abs_j_diff"] == 0.5


def test_json_records_are_compared_leaf_by_leaf_ignoring_time_and_energy():
    """Harita ve radar kayıtları: sayısal yapraklarda en büyük fark; zaman, enerji ve bildirim alanları karşılaştırılmaz; yapı farkı ayrıca yazılır."""
    compare_json = es.compare_json
    a = {"seeds": {"0": {"after": {"kardes": {"mu1": [1.0, 2.0], "j": [0.5]}}, "fit_energy": {"seconds": 3.0}}}, "manifest": {"started_utc": "x"}, "model": "m", "ok": True}
    b = json.loads(json.dumps(a))
    b["seeds"]["0"]["fit_energy"]["seconds"], b["manifest"]["started_utc"] = 9.0, "y"
    r = compare_json(a, b)
    assert r["identical"] and r["n_numbers"] == 3 and r["max_abs_diff"] == 0
    b["seeds"]["0"]["after"]["kardes"]["mu1"][1] = 2.25
    r = compare_json(a, b)
    assert not r["identical"] and abs(r["max_abs_diff"] - 0.25) < 1e-12 and r["structure"] == []
    b["model"], b["seeds"]["0"]["after"]["kardes"]["j"] = "başka", [0.5, 0.1]
    r = compare_json(a, b)
    assert any("uzunluk" in x for x in r["structure"]) and any("≠" in x for x in r["structure"])


def test_npz_folders_are_compared_by_kind(tmp_path):
    import numpy as np

    a, b = tmp_path / "a", tmp_path / "b"
    a.mkdir(), b.mkdir()
    base, path = np.arange(6.0).reshape(3, 2), np.ones((3, 2))
    np.savez(a / "hucre.npz", **{"base|kardes": base, "ray|0|kardes": base + 1, "lora1|s0|0|kardes": base, "s0|t1|kardes": path, "s3|t1|kardes": path})
    np.savez(b / "hucre.npz", **{"base|kardes": base, "ray|0|kardes": base + 1, "lora1|s0|0|kardes": base, "s0|t1|kardes": path + 0.25})
    np.savez(a / "yalniz_a.npz", x=base)
    r = es.compare_npz(a, b)
    c = r["cells"]["hucre"]
    assert list(r["cells"]) == ["hucre"] and c["only_a"] == 1 and c["only_b"] == 0  # yalnız iki klasörde de olan hücre; fazladan tohum sayılmaz
    assert c["base"]["max_abs_diff"] == 0 and c["ray"]["max_abs_diff"] == 0 and c["lora"]["max_abs_diff"] == 0 and c["path"]["max_abs_diff"] == 0.25
    assert r["summary"]["base"]["identical"] and r["summary"]["lora"]["identical"] and not r["summary"]["path"]["identical"] and r["summary"]["path"]["numbers"] == 6
