"""Harita deneyi: yoklama ağırlıkları aynen geri getiriyor mu, yönü doğru mu; uçtan uca kayıt tam mı? (minik model, indirme yok)"""
import importlib.util
from pathlib import Path

import numpy as np
import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("transformers")

from test_bench import toy  # noqa: E402, F401 — kuralı öğretilmiş minik model

spec = importlib.util.spec_from_file_location("harita", Path(__file__).parents[1] / "experiments" / "k3_harita.py")
hr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hr)


def test_probe_restores_weights_and_pushes_the_right_way(toy):
    lm, t = toy
    panels = hr.build_panels(lm, t, [], "bench-v1", 120)
    assert set(panels) == {"kardes", "denetim"} and panels["denetim"]["pairs"] == [("m/n", "m", "n")]  # çok belirteçli denetim çiftleri elenir
    y = np.asarray(panels["kardes"]["y"], bool)
    b = hr.stats(hr.score(lm, panels["kardes"]), y)
    sep0 = np.array(b["mu1"]) - np.array(b["mu0"])
    for repair, sign in ((False, -1), (True, +1)):
        W, g = hr.edit_gradient(lm, t, n=64, batch=16, repair=repair)
        keep = [w.clone() for w in W]
        out = hr.probe(lm, W, g, panels, float(sep0[0]))
        assert all(torch.equal(a, b_) for a, b_ in zip(keep, W))  # ağırlıklar bit bit geri geldi
        p = out["panels"]["kardes"]
        d = (np.array(p["mu1"]) - np.array(p["mu0"])) - sep0
        assert np.sign(d[0]) == sign  # ters öğretme adımı ayrımı azaltır, doğrusunu öğretme adımı artırır
        assert abs(d[0] / sep0[0]) <= 0.2 and (repair or abs(d[0] / sep0[0]) >= 0.05)  # adım küçük; ters yönde hedefe (0,1) yakın. Kuralı zaten bilen modelde onarım adımı çok küçük kalır


def test_run_cell_records_trace_panels_and_restores_state(toy):
    lm, t = toy
    panels = hr.build_panels(lm, t, [], "bench-v1", 120)
    cal_y = t.cal.y.copy()
    seen = []
    rec = hr.run_cell(lm, t, panels, [0], spec="lora:steps=8,check=4", repair=True, on_seed=lambda r: seen.append(sorted(r["seeds"])))
    assert seen == [["0"]]  # her tohumdan sonra kayıt fırsatı
    assert (t.cal.y == cal_y).all()  # etiketler geri çevrildi
    s = rec["seeds"]["0"]
    assert len(s["trace"]) == 2 and len(s["trace"][0]["mu1"]) == len(t.forms)
    assert set(s["after"]) == set(panels) and len(s["after"]["kardes"]["j"]) == len(t.forms)
    assert rec["panels"]["kardes"]["base"]["j"][0] > 0.5 and "eta" in rec["probe"]


def test_touch_override_moves_the_chosen_form_first(toy, tmp_path, monkeypatch):
    """--dokun: başka bir biçim düzeltilir; kayıt adı ve dokunulan biçim buna göre değişir."""
    lm, t = toy
    from nester import model as nm
    from nester.bench import tasks as nt
    import copy

    monkeypatch.setattr(nm.LM, "load", classmethod(lambda cls, *a, **k: lm))
    monkeypatch.setattr(nt, "load_task", lambda *a, **k: copy.copy(t))
    hr.main(["--model", "org/toy", "--task", "toy", "--seeds", "0", "--spec", "lora:steps=4,check=4", "--out", str(tmp_path), "--dokun", "f2"])
    import json
    rec = json.loads((tmp_path / "toy_toy_ters_f2.json").read_text())
    assert rec["dokun"] == "f2" and rec["panels"]["kardes"]["pairs"][0] == "f2" and sorted(rec["panels"]["kardes"]["pairs"]) == ["f0", "f1", "f2", "f3"]
    assert [f.name for f in t.forms][0] == "f0"  # özgün görev değişmedi
    assert len(rec["seeds"]["0"]["after"]["kardes"]["j"]) == 4


def test_other_language_panels_carry_their_own_controls_and_real_words(toy, monkeypatch):
    """Başka dilin paneli yanında o dilin ilgisiz çiftleri ve gerçek kelimeleri de ölçülür (değişim kurala mı özgü?)."""
    import dataclasses

    import nester.bench.tasks as bt

    lm, t = toy
    other = dataclasses.replace(t, extra={"regular": t.extra["real"]})
    monkeypatch.setattr(bt, "load_task", lambda key, *a, **k: other)
    panels = hr.build_panels(lm, t, ["xx_rule"], "bench-v1", 120)
    assert {"dil:xx_rule", "denetim:xx_rule", "gercek:xx_rule"} <= set(panels)
    assert panels["denetim:xx_rule"]["kind"] == ["denetim"] and panels["denetim:xx_rule"]["pairs"] == [("m/n", "m", "n")]
    assert len(panels["denetim:xx_rule"]["prompts"]) == len(panels["dil:xx_rule"]["prompts"])
    assert len(panels["gercek:xx_rule"]["prompts"]) == 20 and panels["gercek:xx_rule"]["kind"] == ["uye"] * len(t.forms)
