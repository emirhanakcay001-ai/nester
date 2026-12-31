"""SpreadBench'in uçtan uca sınanması: gerçek bir kural öğretilmiş minik bir modelde, indirme olmadan."""
import json

import numpy as np
import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("transformers")

from nester.bench import editors, measure, report, run, tasks  # noqa: E402
from test_model import tiny  # noqa: E402


@pytest.fixture(scope="module")
def toy():
    """Karakter düzeyinde minik model: gövde 'a' içeriyorsa p/r/t, 'e' içeriyorsa q/s/u. Birkaç saniyede öğretilir."""
    torch.manual_seed(0)
    lm = tiny("qwen3")
    lm.max_batch_tokens = 4000
    rng = np.random.default_rng(0)
    cons = list("bcdfghjk")

    def mk(n, seen):
        out = []
        while len(out) < n:
            w = "".join(rng.choice(cons, 2)) + ("a" if len(out) % 2 else "e") + str(rng.choice(cons))
            if w not in seen or len(seen) > 700:
                seen.add(w)
                out.append(w)
        return tasks.Split(out, np.array(["a" in w for w in out]), ("{}",))

    seen: set[str] = set()
    forms = (tasks.Form("f0", "p", "q"), tasks.Form("f1", "r", "s"), tasks.Form("f2", "t", "u"), tasks.Form("f3", "v", "w"))  # dilbilgisi görevleri gibi: tek konum
    t = tasks.Task("toy", "en", forms, mk(160, seen), mk(64, seen), mk(60, seen), mk(120, seen), {"real": mk(20, seen)}, ["some text", "more words here", "gh jk"] * 4, ["some words"], ["other"], ("m", "n"))
    params = [p for p in lm.model.parameters()]
    for p in params:
        p.requires_grad_(True)
    opt = torch.optim.Adam(params, lr=5e-3)
    from nester.baselines import continuation_loss

    for step in range(220):
        f = forms[step % 4]
        i = rng.choice(160, 32)
        loss = continuation_loss(lm, [t.cal.items[j] + f.frame for j in i], [f.one if t.cal.y[j] else f.zero for j in i])
        opt.zero_grad(), loss.backward(), opt.step()
    for p in params:
        p.requires_grad_(False)
    return lm, t


@pytest.fixture(scope="module")
def sess(toy):
    lm, t = toy
    mp = pytest.MonkeyPatch()
    mp.setattr(measure, "rule_classes", lambda lm, task: ([lm.encode(c)[0] for c in "prtv"], [lm.encode(c)[0] for c in "qsuw"]))
    s = measure.Session(lm, t, layer_step=1)
    mp.undo()
    for rows in s.text.values():  # metin koruması gerçekten sınansın diye konumların yarısı serbest
        for r in rows:
            r["free"] = torch.arange(len(r["ids"])) % 2 == 0
    return s


def _apply(sess, spec, seed=0):
    with editors.apply(spec, sess, seed) as info:
        return sess.measure()[0], info


def test_ruler_reads_minus_one_zero_plus_one_on_known_edits(sess):
    assert sess.base_j.min() > 0.9 and sess.site < sess.layers[-1]
    r = {e: _apply(sess, e)[0] for e in ("none", "mirror", "erase", "random")}
    n = r["none"]
    assert n["rho_fit"] == pytest.approx(1, abs=1e-6) and n["text"]["free"] < 1e-3 and all(v == pytest.approx(1, abs=1e-6) for v in n["phi"].values())
    assert all(v == pytest.approx(0, abs=1e-6) for v in n["shift"].values())
    assert r["mirror"]["rho_fit"] < -0.6 and r["mirror"]["j"]["f0"] < -0.6 and abs(r["erase"]["rho_fit"]) < 0.4 < r["random"]["rho_fit"]
    # iç cetvel, düzenlenen katmanda düzenleme SONRASI değeri okur: kendi istatistikleriyle kurulan ayna −1, silme 0 vermeli
    from nester import geometry as g

    l, st = sess.site, sess.ruler[sess.site]
    for t, v in ((g.mirror(st), -1), (g.erase(st), 0)):
        with sess.lm.edited({l: t}):
            assert sess._class_gap()[l] / sess.phi0[l] == pytest.approx(v, abs=0.02)
    assert r["mirror"]["phi"][l] < 0 < r["random"]["phi"][l]


def test_j_is_zero_for_a_constant_answer_while_rho_can_mislead():
    y = np.arange(200) < 100
    s = np.where(y, -1.0, 1.0)[:, None] - 50.0  # sınıf farkı ters, ama model hep aynı cevabı veriyor
    assert measure.youden(s, y)[0] == 0 and measure.youden(-s, y)[0] == 0
    assert measure.youden(np.where(y, 1.0, -1.0)[:, None], y)[0] == 1 and measure.youden(np.where(y, -1.0, 1.0)[:, None], y)[0] == -1


def test_shallow_edits_change_only_the_touched_form_or_the_output_geometry(sess):
    m, _ = _apply(sess, "swap")
    assert m["rho_fit"] == pytest.approx(-1, abs=1e-4) and m["rho_siblings"] == pytest.approx(1, abs=1e-4) and m["phi"][sess.site] == pytest.approx(1, abs=1e-5)
    m, _ = _apply(sess, "head")
    assert m["j"]["f0"] == pytest.approx(-sess.base_j[0], abs=0.03) and m["phi"][sess.site] == pytest.approx(1, abs=1e-5)


def test_guard_examples_protect_and_placebo_has_the_same_dose(sess):
    before = sess.scores(sess.task.test)
    opt = "steps=120,lr=0.01"
    free, _ = _apply(sess, f"lora:{opt}")
    held, i1 = _apply(sess, f"lora:k=32,guard=f1,{opt}")
    plc, i2 = _apply(sess, f"lora:k=32,guard=placebo,{opt}")
    assert i1["guarded"] == "f1" and i2["guarded"] == "placebo" and i1["k"] == i2["k"] == 32
    assert min(free["j"]["f0"], held["j"]["f0"], plc["j"]["f0"]) < 0
    assert held["j"]["f1"] > plc["j"]["f1"] + 0.3
    assert np.allclose(before, sess.scores(sess.task.test), atol=1e-5)  # her yöntemden sonra özgün model geri gelir
    for bad in ("lora:k=4", "lora:guard=f1", "lora:k=4,guard=yok"):
        with pytest.raises(ValueError):
            _apply(sess, bad)


def test_edit_strength_is_checked_at_the_end(sess):
    _, i = _apply(sess, "lora:steps=90,lr=0.01")
    assert i["reached"] and i["val_j"][-1] <= -0.9 and len(i["val_j"]) == 3 and i["steps"] == 90
    _, i = _apply(sess, "lora:steps=10,lr=0.000001")
    assert not i["reached"]


def test_guard_loss_is_zero_for_the_unchanged_model_and_positive_after_an_edit(sess):
    from nester.baselines import LoRA

    lora = LoRA(sess.lm, rank=1)
    p = sess.task.guard.prompts(sess.task.siblings[0])[:8]
    assert editors.guard_loss(sess.lm, lora, p, sess.task.siblings[0]).detach().item() == pytest.approx(0, abs=1e-6)
    assert any(r["free"].any() for r in sess.text["fit"][:3])
    assert editors.text_loss(sess.lm, lora, sess.text["fit"][:3]).detach().item() == pytest.approx(0, abs=1e-6)
    with torch.no_grad():
        for B in lora.params[1::2]:
            B.add_(torch.randn_like(B))
    assert editors.guard_loss(sess.lm, lora, p, sess.task.siblings[0]).detach().item() > 1e-5
    rows = sess.text["fit"][:3]  # dolgulu toplu hesap = cümle cümle dolgusuz hesap
    one = [(editors.text_loss(sess.lm, lora, [r]).detach().item(), int(r["free"].sum())) for r in rows]
    assert editors.text_loss(sess.lm, lora, rows).detach().item() == pytest.approx(sum(v * n for v, n in one) / sum(n for _, n in one), rel=1e-3)
    lora.remove()


def test_tasks_are_frozen_disjoint_and_balanced():
    for key in tasks.GRAMMAR:
        a, b = tasks.load_task(key), tasks.load_task(key)
        assert a.digest() == b.digest() != tasks.load_task(key, "baska").digest()
        sets = [set(s.items) for s in (a.cal, a.guard, a.val, a.test)]
        assert all(not x & y for i, x in enumerate(sets) for y in sets[i + 1 :])
        assert all(s.y.mean() == 0.5 for s in (a.cal, a.guard, a.val, a.test)) and [len(s) for s in sets] == [800, 400, 200, 400]
        assert not set(a.cal.carriers) & set(a.test.carriers)


def test_sentiment_task_if_data_present():
    if not (tasks.DATA / "sentiment_en.json").exists():
        pytest.skip("veri indirilmemiş")
    t = tasks.load_task("en_sentiment")
    assert t.test.prompts(t.fit)[0].endswith("the product is") and t.test.y.mean() == 0.5
    assert not set(t.cal.items) & (set(t.test.items) | set(t.guard.items))


def test_spec_parsing_and_seeds():
    assert editors.parse("lora:k=4,guard=all,lr=3e-4,target=-0.5") == ("lora", {"k": 4, "guard": "all", "lr": 3e-4, "target": -0.5})
    assert run.expand(["a", "lora:k=1,guard=*"], ["x", "y"]) == ["a", "lora:k=1,guard=x", "lora:k=1,guard=y"]
    assert run.seeds_of("0-2,7") == [0, 1, 2, 7] and run.slug("lora:k=4,guard=all") == "lora_k=4_guard=all"
    with pytest.raises(ValueError):
        editors.apply("yok", None, 0)


def _fake_cell(d, own=0.0, spill=0.0, seeds=6, key="k"):
    """Bilinen etkilerle üretilmiş kayıtlar: plaseboda kardeşler J ≈ −1; koruma kendi biçimini ``own``, diğerlerini ``spill`` kadar yukarı çeker."""
    rng = np.random.default_rng(0)
    y = np.arange(400) < 200
    names = ["a", "b", "c", "d"]
    mk = lambda js: np.stack([np.where(rng.random(400) < (1 + j) / 2, np.where(y, 2.0, -2.0), np.where(y, -2.0, 2.0)) for j in js], 1)
    d.mkdir(parents=True)
    base = mk([1] * 4)
    np.savez(d / "_base.npz", s=base, y=y)
    (d / "_session.json").write_text(json.dumps({"key": {"v": key}, "task": "toy", "forms": [{"name": n} for n in names], "tau": dict.fromkeys(names, 0.0), "base_j": dict.fromkeys(names, 1.0),
                                                 "base_sep": dict.fromkeys(names, 4.0), "site": 1, "manifest": {"model": "o/M", "n_params": 5}}))

    def put(e, sd, js, **edit):
        p = d / f"{run.slug(e)}__s{sd}.json"
        run.save(p, {"key": {"v": key}, "editor": e, "seed": sd, "edit": edit, "result": {"phi": {"1": 1.0}, "text": {"free": 0.0}}}, mk(js))

    for e, j in (("none", 1), ("mirror", -1), ("erase", 0), ("random", 1), ("head", 0.2)):
        put(e, 0, [j] * 4)
    for sd in range(seeds):
        put("lora", sd, [-1, -0.9, -0.9, -0.9], val_j=[-1.0], steps=50)
        put("lora:k=16,guard=placebo", sd, [-1, -0.8, -0.8, -0.8], val_j=[-1.0], steps=50, guarded="placebo")
        for g_ in "bcd":
            put(f"lora:k=16,guard={g_}", sd, [-1] + [-0.8 + (own if n == g_ else spill) for n in "bcd"], val_j=[-1.0], steps=50, guarded=g_)


def test_report_recovers_planted_effects_and_finds_none_when_there_is_none(tmp_path):
    for name, own, spill in (("A", 1.2, 0.4), ("B", 0.0, 0.0)):
        _fake_cell(tmp_path / name / "toy", own, spill)
        c = report.load_cell(tmp_path / name / "toy" / "_session.json")
        assert c["valid"] and c["ok"].all()
        r = {x["contrast"]: x for x in report.contrasts(c)}
        for k, v in (("own", own), ("spill", spill)):
            m, lo, hi = r[k]["est"]
            assert m == pytest.approx(v, abs=0.06) and r[k]["seeds"] == 6 and lo - 0.04 <= v <= hi + 0.04
        assert r["spread"]["est"][0] == pytest.approx(0.9, abs=0.05) and r["spread"]["geometry_only"] == pytest.approx(-0.2, abs=0.1)
    assert "geçerli" in report.markdown([c])


def test_report_refuses_mixed_records_and_missing_calibration(tmp_path):
    d = tmp_path / "M" / "toy"
    _fake_cell(d, 1, 0, seeds=3)
    (d / "mirror__s0.json").unlink()
    assert not report.load_cell(d / "_session.json")["valid"]
    f = d / "lora__s0.json"
    f.write_text(f.read_text().replace('"v": "k"', '"v": "eski"'))
    with pytest.raises(ValueError):
        report.load_cell(d / "_session.json")


def test_t_interval_coverage_and_small_samples():
    assert report.t_interval([1.0, 2.0])[1] is None
    rng = np.random.default_rng(0)
    hit = sum(lo <= 0 <= hi for _, lo, hi in (report.t_interval(rng.normal(size=5)) for _ in range(800)))
    assert 0.92 <= hit / 800 <= 0.98


def test_code_hash_covers_the_benchmark(tmp_path, monkeypatch):
    import shutil

    from nester import manifest as mf

    shutil.copytree(mf.ROOT / "nester", tmp_path / "nester")
    monkeypatch.setattr(mf, "ROOT", tmp_path)
    a = mf.code_hash()
    f = tmp_path / "nester" / "bench" / "editors.py"
    f.write_text(f.read_text() + "\n# değişti\n")
    assert mf.code_hash() != a


def test_edit_strength_rule_is_relative_to_the_unedited_model():
    r = lambda v: {"rec": {"edit": {"val_j": [0.0, v]}}}
    assert report.usable(r(-0.75), 0.8) and not report.usable(r(-0.6), 0.8)  # gürültülü görev: özgün model 0,8
    assert report.usable(r(-0.9), 1.0) and not report.usable(r(-0.75), 1.0)
    assert not report.usable(None, 1.0) and report.usable({"rec": {"edit": {}}}, 1.0)


def test_report_lists_code_versions():
    """Bir klasörde iki ayrı kod özeti varsa rapor hangi hücrenin hangisiyle üretildiğini ayırır."""
    cell = lambda code, model, task: {"info": {"key": {"code": code}, "manifest": {"model": model}, "task": task}}
    v = report.code_versions([cell("a", "org/m1", "x"), cell("b", "org/m2", "x"), cell("a", "org/m1", "y")])
    assert v == {"a": ["m1·x", "m1·y"], "b": ["m2·x"]}


def test_merge_joins_seeds_across_code_versions_with_self_checks(tmp_path):
    """Kod özeti değişince yeni tohumlar ayrı klasörde koşar. Eğitimsiz ortak işler birebir aynıysa rapor iki kökü birleştirir; her tohumun
    eğitimli işleri tek kökten alınır; eğitimli ortak işlerdeki fark kaydedilir (reddedilmez). Eğitimsiz iş farklıysa birleştirme reddedilir."""
    a, b = tmp_path / "eski" / "M" / "toy", tmp_path / "yeni" / "M" / "toy"
    _fake_cell(a, 1.2, 0.4, seeds=3)
    _fake_cell(b, 1.2, 0.4, seeds=5)  # aynı üreteç: ortak işler birebir aynı
    for f in list(b.glob("*__s0.*")) + list(b.glob("*__s1.*")):
        if f.name.split("__")[0].startswith("lora"):
            f.unlink()  # yeni kökte yalnız 2, 3, 4. tohumlar (ve ilk tohumdaki ayar işleri)
    (a / "lora_k=16_guard=b__s2.json").unlink()  # eski kökte 2. tohum eksik: o tohumun bütün eğitimli işleri yeni kökten alınmalı
    (a / "lora_k=16_guard=b__s2.npz").unlink()
    for d, code in ((a, "eski"), (b, "yeni")):
        for f in d.glob("*.json"):
            f.write_text(f.read_text().replace('"v": "k"', f'"v": "k", "code": "{code}"'))
    cells = report.load_roots(tmp_path / "eski", tmp_path / "yeni")
    assert len(cells) == 1 and sorted(cells[0]["runs"]["lora"]) == [0, 1, 2, 3, 4]
    m = cells[0]["info"]["merged"]
    assert m["codes"] == ["eski", "yeni"] and m["seeds"] == [[0, 1], [2, 3, 4]] and m["identical_untrained"] == 5 and m["trained_overlap"] == 4 and m["trained_max_j_diff"] == 0.0
    assert all(cells[0]["runs"][e][2]["file"].parent == b for e in cells[0]["runs"] if e.startswith("lora"))  # 2. tohum bütünüyle yeni kökten
    r = {x["contrast"]: x for x in report.contrasts(cells[0])}
    assert r["own"]["seeds"] == 5 and r["own"]["est"][0] == pytest.approx(1.2, abs=0.06)
    z = np.load(b / "lora__s2.npz")["s"]
    z[:40, 1] *= -1  # eğitimli ortak iş farklı: reddedilmez, fark kaydedilir
    np.savez_compressed(b / "lora__s2.npz", s=z)
    assert report.load_roots(tmp_path / "eski", tmp_path / "yeni")[0]["info"]["merged"]["trained_max_j_diff"] > 0
    z = np.load(b / "mirror__s0.npz")["s"]
    z[0, 0] += 1.0  # eğitimsiz ortak iş farklı: veri, model ya da puanlama değişmiş demektir
    np.savez_compressed(b / "mirror__s0.npz", s=z)
    with pytest.raises(ValueError, match="eğitimsiz"):
        report.load_roots(tmp_path / "eski", tmp_path / "yeni")
    f = b / "_session.json"
    f.write_text(f.read_text().replace('"v": "k"', '"v": "başka"'))
    with pytest.raises(ValueError):
        report.load_roots(tmp_path / "eski", tmp_path / "yeni")
