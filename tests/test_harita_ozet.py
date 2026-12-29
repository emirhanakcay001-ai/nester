"""Harita özeti: elle kurulmuş bir kayıtta oranları ve keşif ölçülerini doğru hesaplıyor mu?"""
import importlib.util
from pathlib import Path

import numpy as np
import pytest

spec = importlib.util.spec_from_file_location("harita_ozet", Path(__file__).parents[1] / "analysis" / "harita.py")
hz = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hz)


def _st(seps, j=None):
    return {"mu1": list(seps), "mu0": [0.0] * len(seps), "wrong": [0.0] * len(seps), "j": list(j or [1.0] * len(seps))}


def _rec():
    """Dokunulan 4 → −4 (hareket −8). a: 2 → 0 (göreli hareket 0,5). b: 2 → 2. denetim: 0,1 → 0,1. Yoklama: dokunulan −0,4; a −0,1; b 0."""
    panels = {"kardes": {"pairs": ["t", "a", "b"], "kind": ["uye"] * 3, "n": 10, "base": _st([4, 2, 2])}, "denetim": {"pairs": ["x/y"], "kind": ["denetim"], "n": 10, "base": _st([0.1], [0.2])},
              "dil:z": {"pairs": ["q"], "kind": ["uye"], "n": 10, "base": _st([3])}}
    after = {"kardes": _st([-4, 0, 2], [-1, 0, 1]), "denetim": _st([0.1], [0.2]), "dil:z": _st([1.5], [0.6])}
    probe = {"kardes": _st([3.6, 1.9, 2]), "denetim": _st([0.1]), "dil:z": _st([2.85])}
    trace = [_st([2, 1.75, 2]), _st([-4, 0, 2])]
    return {"model": "org/m", "task": "x", "yon": "ters", "panels": panels, "probe": {"panels": probe, "energy": {"joule_counter": 10.0}}, "val_base": _st([4, 2, 2]),
            "seeds": {"0": {"after": after, "trace": trace, "fit_energy": {"joule_counter": 100.0}}}}


def test_rows_relative_and_raw_movement():
    r = {(x["panel"], x["pair"]): x for x in hz.rows(_rec())}
    assert r[("kardes", "t")]["kind"] == "dokunulan" and r[("kardes", "t")]["rho"] == pytest.approx(-1)
    a, b = r[("kardes", "a")], r[("kardes", "b")]
    assert a["rel_actual"] == pytest.approx(0.5) and a["raw_actual"] == pytest.approx(0.25)  # kendi ayrımının tamamı ÷ dokunulanın iki katı; ham: −2 ÷ −8
    assert a["rel_probe"] == pytest.approx(0.5) and b["rel_actual"] == pytest.approx(0) and b["rel_probe"] == pytest.approx(0)
    assert r[("dil:z", "q")]["rel_actual"] == pytest.approx(0.25) and r[("dil:z", "q")]["rel_probe"] == pytest.approx(0.5)
    assert r[("denetim", "x/y")]["raw_actual"] == pytest.approx(0)


def test_summary_discovery_trajectory_energy():
    s = hz.summarize(_rec())
    assert s["trajectory"]["rho_fit"] == pytest.approx([0.5, -1.0]) and np.allclose(s["trajectory"]["rel"], [[0.25, 0.0], [0.5, 0.0]])
    assert s["cross"]["dil:z"][0]["j_after"] == pytest.approx(0.6) and s["energy"] == {"probe_joule": 10.0, "fit_joule_mean": 100.0}
    assert hz.auroc([0.9, 0.8, 0.1], [True, True, False]) == 1.0 and hz.auroc([0.1, 0.1], [True, False]) == 0.5


def test_record_without_probe_is_summarized():
    rec = _rec()
    rec["probe"] = None  # 16 bitlik koşu
    s = hz.summarize(rec)
    assert all(r["rel_probe"] is None and r["raw_probe"] is None for r in s["rows"]) and s["energy"]["probe_joule"] is None
    assert s["cross"]["dil:z"][0]["rel_actual"] == pytest.approx(0.25)


def test_drift_is_in_logits_and_checks_direction_and_seed_agreement():
    """Kayma logit biriminde: kardeş a 2 → 0 (dokunulanın 1/8'i, aynı yönde); denetim oynamaz; ikinci tohumda a ters yöne giderse tutarlılık düşer."""
    rec = _rec()
    d = {x["panel"]: x for x in hz.drift(rec)}
    assert d["dokunulan"]["abs_dsep"] == pytest.approx(8) and d["kardes"]["abs_dsep"] == pytest.approx(1.0) and d["kardes"]["share_of_touched"] == pytest.approx(0.125)
    assert d["kardes"]["toward"] == pytest.approx(1.0) and d["kardes"]["n_pairs"] == 2 and d["kardes"]["sign_agree"] is None
    assert d["denetim"]["abs_dsep"] == pytest.approx(0) and d["dil:z"]["abs_dsep"] == pytest.approx(1.5) and d["dil:z"]["abs_dj"] == pytest.approx(0.4)
    rec["seeds"]["1"] = {"after": {"kardes": _st([-4, 3, 2], [-1, 1, 1]), "denetim": _st([0.3], [0.2]), "dil:z": _st([1.0], [0.4])}, "trace": [], "fit_energy": {"joule_counter": 100.0}}
    d = {x["panel"]: x for x in hz.drift(rec)}
    assert d["kardes"]["sign_agree"] == pytest.approx(0.5) and d["dil:z"]["sign_agree"] == 1.0
    assert [hz.group_of(n) for n in ("kardes", "dil:x", "denetim:x", "gercek:x", "denetim")] == ["kardes", "dil", "dil-denetim", "dil-gercek", "denetim"]
    assert hz.summarize(_rec())["drift"][0]["panel"] == "dokunulan"


def test_matrix_row_separates_similar_and_unrelated_rules():
    """Tek satırlık özet: başka dil paneli, kural türü aynıysa 'benzer', değilse 'ilgisiz' sayılır; olağan dışı dokunulan biçim işaretlenir."""
    from nester.rules import RULES

    assert {k: RULES[k].fit_target for k in RULES} == {k: v for k, v in hz.DEFAULT_TOUCH.items() if k in RULES}  # sabit liste kural tanımlarıyla aynı
    rec = _rec()
    rec["task"] = "tr_harmony"
    rec["panels"]["dil:hu_harmony"] = rec["panels"].pop("dil:z")
    for sd in rec["seeds"].values():
        sd["after"]["dil:hu_harmony"] = sd["after"].pop("dil:z")
    rec["probe"]["panels"]["dil:hu_harmony"] = rec["probe"]["panels"].pop("dil:z")
    rec["panels"]["dil:en_number"] = {"pairs": ["be_present"], "kind": ["uye"], "n": 10, "base": _st([5])}
    rec["seeds"]["0"]["after"]["dil:en_number"] = _st([5])
    rec["probe"]["panels"]["dil:en_number"] = _st([5])
    m = hz.matrix([hz.summarize(rec)])[0]
    g = {x["panel"]: x for x in m["groups"]}
    assert g["dil:hu_harmony"]["similar"] is True and g["dil:en_number"]["similar"] is False and g["kardes"]["similar"] is None and m["unusual_touch"] is True  # "t" olağan biçim değil
    md = hz.matrix_markdown([m])
    assert "| org/m | Türkçe [t] | 1 |" in md.replace("| m |", "| org/m |") or "Türkçe [t]" in md
    assert "Macarca 0 → 0" in md and "İngilizce 0 → 0" in md
    a = {x["group"]: x for x in hz.aggregate([m])}
    assert set(a) == {"kardes", "denetim", "dil:benzer", "dil:ilgisiz"} and a["dil:benzer"]["abs_dsep"] == pytest.approx(1.5) and a["dil:ilgisiz"]["share_of_touched"] == pytest.approx(0)
    assert a["kardes"]["n_pairs"] == 2 and a["denetim"]["wrong_base"] is None and hz.aggregate([m], "onar") == []
