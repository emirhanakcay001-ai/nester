"""Keşif analizi: elle kurulmuş hücrelerde bilinen cevabı buluyor mu?"""
import importlib.util
from pathlib import Path

import numpy as np
import pytest

spec = importlib.util.spec_from_file_location("explore", Path(__file__).parents[1] / "analysis" / "explore.py")
ex = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ex)


def _run(j):
    return {"j": np.array(j, float), "rec": {"edit": {"val_j": [-1.0]}}}


def _cell():
    lora = lambda g: f"lora:k=16,guard={g}"
    return {"names": ["t", "a", "b", "c"], "ok": np.array([True, True, True, False]),
            "info": {"task": "x", "base_j": {"t": 1.0}, "manifest": {"model": "org/m"}},
            "runs": {lora("placebo"): {0: _run([-1, -1, -1, -1]), 1: _run([-1, -0.8, -1, -1])},
                     lora("a"): {0: _run([-1, 1, 0, 1]), 1: _run([-1, 1, 0, 1]), 2: _run([-1, 1, 1, 1])},  # tohum 2'nin plasebosu yok
                     lora("b"): {0: _run([-1, -1, 1, 1]), 1: _run([-1, -0.8, 1, 1])}}}


def test_spill_uses_placebo_same_seed_and_valid_siblings():
    a, b = ex.spill_by_guard(_cell())
    assert (a["guard"], b["guard"]) == ("a", "b")  # çok taşıyan önce
    assert a["est"][0] == pytest.approx(1.0) and b["est"][0] == pytest.approx(0.0)  # elenen "c" biçimi hesaba girmedi
    assert a["seeds"] == 2 and a["est"][1] is None  # eşleşmeyen tohum atıldı; üçten az tohumda aralık yok


def test_family_split_exposes_confound():
    """Aile farkı bütün hücrelerde ilişki yaratır; aile içinde ilişki yoktur ya da terstir."""
    rows = []
    for m, geo, own in [("gpt2-a", .9, .3), ("gpt2-b", .8, .2), ("gpt2-c", .7, .1), ("gpt2-d", 1., .4), ("q1", -.5, 1.1), ("q2", -.6, 1.0), ("q3", -.4, 1.2), ("q4", -.3, 1.3)]:
        rows += [{"model": m, "task": "x", "contrast": "spread", "k": 0, "geometry_only": geo, "est": (1, None, None), "seeds": 1},
                 {"model": m, "task": "x", "contrast": "own", "k": 16, "est": (own, None, None), "seeds": 1}]
    g = ex.geometry_vs_guard(rows)
    assert g["all"]["rho"] < 0 < min(g["gpt2"]["rho"], g["other"]["rho"])


def test_spearman_needs_enough_points():
    assert ex.spearman([1, 2], [1, 2])["rho"] is None


def test_novel_and_real_words_are_separate():
    """Uydurma kelimede tam dönüş, gerçek kelimede az dönüş: iki sayı birbirine karışmamalı; başarısız eğitim sayılmamalı."""
    run = lambda j, flip, val: {"j": np.array(j, float), "rec": {"edit": {"val_j": [val]}, "result": {"extra": {"regular": {"n": 20, "flip_fit": .2, "flip_siblings": flip}}}}}
    cell = {"names": ["t", "a", "b"], "ok": np.array([True, True, False]), "info": {"task": "x", "base_j": {"t": 1.0, "a": .8, "b": 0.0}, "manifest": {"model": "org/m"}},
            "runs": {"lora": {0: run([-1, -1, 1], .1, -1.0), 1: run([-1, -.8, 1], .3, -1.0), 2: run([1, 1, 1], .9, 1.0)}}}
    r = ex.novel_vs_real(cell)
    assert r["seeds"] == 2 and r["wrong_before"] == pytest.approx(10) and r["wrong_after"] == pytest.approx(95)
    assert r["real_flip_siblings"] == pytest.approx(20) and r["n_real"] == 20
    cell["runs"] = {}
    assert ex.novel_vs_real(cell) is None



def test_capacity_relative_movement_per_setting():
    """Her LoRA ayarı ayrı satır; korumalı koşular ve elenen kardeş girmez; oran ρ'dan hesaplanır."""
    run = lambda rho: {"rho": np.array(rho, float), "j": np.array([-1, -1, 0], float), "rec": {"edit": {"params": 7}, "result": {"text": {"free": 0.01}}}}
    cell = {"names": ["t", "a", "c"], "ok": np.array([True, True, False]), "info": {"task": "x", "manifest": {"model": "org/m"}},
            "runs": {"lora": {0: run([-3, -1, 9]), 1: run([-1, 0, 9])}, "lora:rank=16": {0: run([-3, -3, 9])}, "lora:k=16,guard=a": {0: run([-3, 1, 9])}, "mirror": {0: run([-1, -1, -1])}}}
    r = {x["editor"]: x for x in ex.capacity(cell)}
    assert set(r) == {"lora", "lora:rank=16"}
    assert r["lora"]["rel_move"] == {"a": pytest.approx(0.5)} and r["lora"]["seeds"] == 2 and r["lora"]["rho_fit"] == pytest.approx(-2)
    assert r["lora:rank=16"]["rel_mean"] == pytest.approx(1.0)
