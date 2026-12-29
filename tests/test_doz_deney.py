"""Doz–yanıt deneyi: adım arama doğru mu, ışın ağırlıkları aynen geri getiriyor mu, yol kaydı tam mı? (minik model, indirme yok)"""
import copy
import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("transformers")

from test_bench import toy  # noqa: E402, F401 — kuralı öğretilmiş minik model

spec = importlib.util.spec_from_file_location("k7_doz", Path(__file__).parents[1] / "experiments" / "k7_doz.py")
dz = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dz)


def test_find_etas_hits_targets_and_reports_unreachable():
    f = lambda e: 2.0 * (1 - np.exp(-e))  # tekdüze artar, 2'de doyar
    out = dz.find_etas(f, [0.1, 0.5, 1.0, 1.9, 2.5], 1e-4)
    for r in out[:4]:
        assert r["reached"] and abs(f(r["eta"]) - r["target"]) <= 0.031 * r["target"] and f(r["eta"]) >= r["target"]
    assert out[4]["reached"] is False and out[4]["eta"] is None  # 2,5'e hiç varılamaz
    part = dz.find_etas(lambda e: 1.0 + e, [1.5], 1e-3, d0=1.0)  # parça başlangıcı doz 1: hedef oradan aranır
    assert part[0]["reached"] and abs(1.0 + part[0]["eta"] - 1.5) <= 0.05
    assert dz.find_etas(lambda e: float("nan"), [0.5], 1e-3)[0]["reached"] is False  # bozulan model: hedef yok


def test_dose_sign_convention():
    assert dz.dose_of(1.0, 4.0, -1.0) == 0.75 and dz.dose_of(-4.0, 4.0, -1.0) == 2.0  # ters öğretme: ayrım küçüldükçe doz artar
    assert dz.dose_of(6.0, 4.0, +1.0) == 0.5  # onarım: ayrım büyüdükçe doz artar


def test_ray_restores_weights_and_doses_increase(toy):
    lm, t = toy
    k3 = dz._k3()
    panels = k3.build_panels(lm, t, [], "bench-v1", 120)
    y = np.asarray(panels["kardes"]["y"], bool)
    W = [m.weight for _, m in __import__("nester.baselines", fromlist=["target_modules"]).target_modules(lm, "mlp_out")]
    keep = [w.clone() for w in W]
    base = dz.separation(k3.score(lm, panels["kardes"]), y)[0]
    found, arrays = dz.ray(lm, t, panels, -1.0, False, doses=(0.1, 0.3, 0.6))
    assert all(torch.equal(a, b) for a, b in zip(keep, W))  # ağırlıklar bit bit geri geldi
    got = [dz.dose_of(float(dz.separation(arrays[f"ray|{i}|kardes"].astype(float), y)[0]), float(base), -1.0) for i, r in enumerate(found) if r["reached"]]
    assert len(got) >= 2 and all(b > a for a, b in zip(got, got[1:])) and 0.03 < got[0] < 0.3  # dozlar artıyor; ilk hedef 0,1 dolayında
    assert set(k for k in arrays if k.startswith("ray|0|")) == {f"ray|0|{n}" for n in panels}
    found2, arrays2 = dz.ray(lm, t, panels, -1.0, False, doses=(0.2, 0.4), reaim_from=0.2, tag="ray2")
    assert all(torch.equal(a, b) for a, b in zip(keep, W))
    assert found2[0]["gradients"] == 1 and (not found2[1]["reached"] or found2[1]["gradients"] == 2)  # ilk hedeften sonra gradyan yenilendi


def test_score_all_equals_panel_by_panel_scores(toy):
    lm, t = toy
    k3 = dz._k3()
    panels = k3.build_panels(lm, t, [], "bench-v1", 120)
    both = dz.score_all(lm, panels)
    assert set(both) == set(panels)
    for n, p in panels.items():
        assert np.array_equal(both[n], k3.score(lm, p).astype(np.float32))  # aynı ileri geçiş: sayılar birebir aynı


def test_lora_ray_scales_the_adapter_and_leaves_no_trace(toy):
    lm, t = toy
    from nester.baselines import target_modules
    from nester.bench.measure import Session

    k3 = dz._k3()
    panels = k3.build_panels(lm, t, [], "bench-v1", 120)
    y = np.asarray(panels["kardes"]["y"], bool)
    base = dz.score_all(lm, panels)
    s = Session(lm, t)
    with pytest.raises(RuntimeError):
        dz.find_lora(lm)  # düzeltme yokken takılı uyarlayıcı da yok
    found, arrays = dz.lora_ray(lm, s, panels, 0, 2, -1.0, doses=(0.05, 0.15), tag="lora2|s0")
    assert all(not any(type(c.cell_contents).__name__ == "LoRA" for fn in m._forward_hooks.values() for c in (fn.__closure__ or ())) for _, m in target_modules(lm, "mlp_out"))
    assert all(np.array_equal(v, base[n]) for n, v in dz.score_all(lm, panels).items())  # model özgün hâlinde
    got = [dz.dose_of(float(dz.separation(arrays[f"lora2|s0|{i}|kardes"].astype(float), y)[0]), float(dz.separation(base["kardes"].astype(float), y)[0]), -1.0) for i, r in enumerate(found) if r["reached"]]
    assert got and all(b > a for a, b in zip(got, got[1:])) and got[0] > 0.02  # ölçek büyüdükçe doz artar


def test_run_cell_records_rays_path_text_and_restores_state(toy):
    lm, t = toy
    k3 = dz._k3()
    panels = k3.build_panels(lm, t, [], "bench-v1", 120)
    cal_y = t.cal.y.copy()
    seen = []
    rec, arrays = dz.run_cell(lm, t, panels, [0], steps=(1, 3, 6), doses=(0.1, 0.3), lora_k=(1,), lora_doses=(0.05, 0.1), on_seed=lambda r, a: seen.append((sorted(r["seeds"]), len(a))), text_steps=(3, 6))
    assert seen and seen[0][0] == ["0"] and (t.cal.y == cal_y).all()
    one = rec["seeds"]["0"]
    assert rec["steps"] == [1, 3, 6] and set(one["path"]) == {"1", "3", "6"} and set(one["text"]) == {"3", "6"} and "free" in one["text"]["3"]["own"]  # sıradan metin yalnız seçilen adımlarda ölçülür
    for n in panels:
        assert f"base|{n}" in arrays and f"s0|t6|{n}" in arrays and arrays[f"s0|t3|{n}"].shape == arrays[f"base|{n}"].shape
        assert arrays[f"base|{n}"].dtype == np.float32
    assert rec["ray"]["points"][0]["reached"] and rec["ray"]["tokens_forward"] > 0
    assert set(one["lora_rays"]) == {"1"} and len(one["lora_rays"]["1"]["points"]) == 2
    assert one["edit"]["steps"] == 6 and one["tokens_measuring"] > 0
    assert rec["panels"]["kardes"]["y"] == np.asarray(panels["kardes"]["y"], int).tolist()
    y = np.asarray(panels["kardes"]["y"], bool)
    d = [dz.dose_of(float(dz.separation(arrays[f"s0|t{s}|kardes"].astype(float), y)[0]), float(dz.separation(arrays["base|kardes"].astype(float), y)[0]), -1.0) for s in (1, 6)]
    assert d[1] > d[0]  # eğitim ilerledikçe doz artar


def test_main_writes_json_and_npz_and_resumes(toy, tmp_path, monkeypatch):
    lm, t = toy
    from nester import model as nm
    from nester.bench import tasks as nt

    monkeypatch.setattr(nm.LM, "load", classmethod(lambda cls, *a, **k: lm))
    monkeypatch.setattr(nt, "load_task", lambda *a, **k: copy.copy(t))
    for name, value in (("STEPS", (1, 2, 4)), ("DOSES", (0.1, 0.3)), ("LORA_K", (1,)), ("LORA_DOSES", (0.05,))):
        monkeypatch.setattr(dz, name, value)
    args = ["--model", "org/toy", "--task", "toy", "--seeds", "0", "--out", str(tmp_path)]
    dz.main(args)
    out = tmp_path / "toy_toy_ters.json"
    rec = json.loads(out.read_text())
    Z = np.load(out.with_suffix(".npz"))
    assert rec["dokun"] == "f0" and list(rec["seeds"]) == ["0"] and "s0|t4|kardes" in Z.files and rec["manifest"]["precision"] == "32"
    dz.main(args[:5] + ["0-1"] + args[6:])  # ikinci tohum eklenir; birincinin dizileri korunur
    rec2, Z2 = json.loads(out.read_text()), np.load(out.with_suffix(".npz"))
    assert sorted(rec2["seeds"]) == ["0", "1"] and "s0|t4|kardes" in Z2.files and "s1|t4|kardes" in Z2.files
    assert np.array_equal(Z["s0|t4|kardes"], Z2["s0|t4|kardes"])


def test_forecast_stage_is_written_first_and_never_recomputed(toy, tmp_path, monkeypatch):
    """Önce öngörü (--evre ongoru), sonra yol (--evre yol): kayıtlı öngörü dizileri yol evresinde bit bit aynı kalır."""
    lm, t = toy
    from nester import model as nm
    from nester.bench import tasks as nt

    monkeypatch.setattr(nm.LM, "load", classmethod(lambda cls, *a, **k: lm))
    monkeypatch.setattr(nt, "load_task", lambda *a, **k: copy.copy(t))
    for name, value in (("STEPS", (1, 2, 4)), ("DOSES", (0.1, 0.3)), ("LORA_K", (1,)), ("LORA_DOSES", (0.05,)), ("TEXT_STEPS", (4,))):
        monkeypatch.setattr(dz, name, value)
    args = ["--model", "org/toy", "--task", "toy", "--seeds", "0-1", "--out", str(tmp_path)]
    dz.main(args + ["--evre", "ongoru"])
    out = tmp_path / "toy_toy_ters.json"
    rec, Z = json.loads(out.read_text()), dict(np.load(out.with_suffix(".npz")))
    assert sorted(rec["seeds"]) == ["0", "1"] and all("lora_rays" in v and "path" not in v for v in rec["seeds"].values())
    assert "ray" in rec and not any(k.startswith("s0|t") for k in Z) and [s["evre"] for s in rec["stages"]] == ["ongoru"]
    ray_before = json.dumps(rec["ray"], sort_keys=True)
    dz.main(args + ["--evre", "ongoru"])  # ikinci kez: yapılacak iş yok
    assert json.loads(out.read_text())["stages"] == rec["stages"]
    dz.main(args + ["--evre", "yol"])
    rec2, Z2 = json.loads(out.read_text()), dict(np.load(out.with_suffix(".npz")))
    assert all("path" in v and "lora_rays" in v for v in rec2["seeds"].values()) and [s["evre"] for s in rec2["stages"]] == ["ongoru", "yol"]
    assert json.dumps(rec2["ray"], sort_keys=True) == ray_before  # öngörü kaydı aynen duruyor
    assert all(np.array_equal(Z[k], Z2[k]) for k in Z if k.startswith(("ray|", "lora1|")))  # öngörü dizileri bit bit aynı
    assert "s1|t4|kardes" in Z2


def test_longer_training_adds_path_steps_and_refuses_to_mix(toy, tmp_path, monkeypatch):
    """--adimlar: yol daha uzun eğitime uzatılır; başka adım sayısıyla üretilmiş kayda yazılmaz."""
    lm, t = toy
    from nester import model as nm
    from nester.bench import tasks as nt

    monkeypatch.setattr(nm.LM, "load", classmethod(lambda cls, *a, **k: lm))
    monkeypatch.setattr(nt, "load_task", lambda *a, **k: copy.copy(t))
    for name, value in (("STEPS", (1, 2, 4)), ("DOSES", (0.1,)), ("LORA_K", (1,)), ("LORA_DOSES", (0.05,)), ("TEXT_STEPS", (2, 4))):
        monkeypatch.setattr(dz, name, value)
    args = ["--model", "org/toy", "--task", "toy", "--seeds", "0", "--out", str(tmp_path)]
    dz.main(args + ["--adimlar", "6"])
    rec = json.loads((tmp_path / "toy_toy_ters.json").read_text())
    assert rec["steps"] == [1, 2, 4, 6] and rec["seeds"]["0"]["edit"]["steps"] == 6 and set(rec["seeds"]["0"]["text"]) == {"2", "4", "6"}
    with pytest.raises(SystemExit):
        dz.main(["--model", "org/toy", "--task", "toy", "--seeds", "1", "--out", str(tmp_path)])  # olağan 160 adım: bu kayıtla karışmamalı


def test_rehearsal_in_forecast_stage_matches_the_start_of_the_real_path(toy, tmp_path, monkeypatch):
    """--prova: öngörü evresinde ilk adımlar ölçülür; aynı tohumun gerçek yolunun aynı adımlarıyla birebir aynıdır."""
    lm, t = toy
    from nester import model as nm
    from nester.bench import tasks as nt

    monkeypatch.setattr(nm.LM, "load", classmethod(lambda cls, *a, **k: lm))
    monkeypatch.setattr(nt, "load_task", lambda *a, **k: copy.copy(t))
    for name, value in (("STEPS", (1, 2, 3, 4)), ("DOSES", (0.1,)), ("LORA_K", (1,)), ("LORA_DOSES", (0.05,)), ("TEXT_STEPS", (4,)), ("REHEARSAL_MAX", 3)):
        monkeypatch.setattr(dz, name, value)
    args = ["--model", "org/toy", "--task", "toy", "--seeds", "0", "--out", str(tmp_path)]
    dz.main(args + ["--evre", "ongoru", "--prova", "5.0"])  # hedef doza varılamaz: en çok adıma kadar ölçülür
    out = tmp_path / "toy_toy_ters.json"
    rec, Z = json.loads(out.read_text()), dict(np.load(out.with_suffix(".npz")))
    r = rec["seeds"]["0"]["rehearsal"]
    assert r["target"] == 5.0 and r["reached_at"] is None and sorted(r["doses"]) == ["1", "2", "3"] and "prova|s0|t3|kardes" in Z and "s0|t1|kardes" not in Z
    dz.main(args + ["--evre", "yol"])
    Z2 = dict(np.load(out.with_suffix(".npz")))
    for k in (1, 2, 3):
        assert np.array_equal(Z2[f"prova|s0|t{k}|kardes"], Z2[f"s0|t{k}|kardes"])  # prova, yolun başıyla aynı hesap


def test_rehearsal_can_be_added_later_without_touching_the_recorded_forecast(toy, tmp_path, monkeypatch, capsys):
    """Öngörüsü önceden kaydedilmiş hücreye kısa prova sonradan eklenir: eski diziler ve öngörü kaydı birebir aynı kalır."""
    lm, t = toy
    from nester import model as nm
    from nester.bench import tasks as nt

    monkeypatch.setattr(nm.LM, "load", classmethod(lambda cls, *a, **k: lm))
    monkeypatch.setattr(nt, "load_task", lambda *a, **k: copy.copy(t))
    for name, value in (("STEPS", (1, 2, 3, 4)), ("DOSES", (0.1,)), ("LORA_K", (1,)), ("LORA_DOSES", (0.05,)), ("TEXT_STEPS", (4,)), ("REHEARSAL_MAX", 3)):
        monkeypatch.setattr(dz, name, value)
    args = ["--model", "org/toy", "--task", "toy", "--seeds", "0", "--out", str(tmp_path), "--evre", "ongoru"]
    dz.main(args)
    out = tmp_path / "toy_toy_ters.json"
    rec0, Z0 = json.loads(out.read_text()), dict(np.load(out.with_suffix(".npz")))
    assert "rehearsal" not in rec0["seeds"]["0"] and not any(k.startswith("prova|") for k in Z0)
    dz.main(args + ["--prova", "5.0"])
    rec1, Z1 = json.loads(out.read_text()), dict(np.load(out.with_suffix(".npz")))
    assert all(np.array_equal(Z0[k], Z1[k]) for k in Z0) and "prova|s0|t3|kardes" in Z1  # eski diziler aynı; prova eklendi
    assert rec1["seeds"]["0"]["lora_rays"] == rec0["seeds"]["0"]["lora_rays"] and rec1["ray"] == rec0["ray"] and sorted(rec1["seeds"]["0"]["rehearsal"]["doses"]) == ["1", "2", "3"]
    assert [(g["evre"], g["prova"]) for g in rec1["stages"]] == [("ongoru", None), ("ongoru", 5.0)]
    capsys.readouterr()
    dz.main(args + ["--prova", "5.0"])  # üçüncü çağrıda yapılacak iş yok
    assert "tamam, atlandı" in capsys.readouterr().out
    dz.main(args[:-1] + ["yol"])
    Z2 = dict(np.load(out.with_suffix(".npz")))
    assert all(np.array_equal(Z2[f"prova|s0|t{k}|kardes"], Z2[f"s0|t{k}|kardes"]) for k in (1, 2, 3))
    dz.main(args + ["--prova", "5.0"])  # yol varken prova yeniden ölçülmez
    assert "tamam, atlandı" in capsys.readouterr().out
