"""Harita görselleri: gruplar doğru kuruluyor mu; üç görsel elle kurulmuş kayıtlardan çiziliyor mu?"""
import importlib.util
import json
from pathlib import Path

import pytest

pytest.importorskip("matplotlib")
spec = importlib.util.spec_from_file_location("fig_harita", Path(__file__).parents[1] / "analysis" / "fig_harita.py")
fh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fh)


def _st(seps, wrong):
    return {"mu1": list(seps), "mu0": [0.0] * len(seps), "wrong": list(wrong), "j": [1.0] * len(seps)}


def _rec(task="tr_harmony", yon="ters", pool=False):
    panels = {"kardes": {"pairs": ["t", "a"], "kind": ["uye"] * 2, "n": 10, "base": _st([4, 2], [0.1, 0.2])}, "dil:hu_harmony": {"pairs": ["h"], "kind": ["uye"], "n": 10, "base": _st([3], [0.0])},
              "dil:en_number": {"pairs": ["e"], "kind": ["uye"], "n": 10, "base": _st([3], [0.05])}, "denetim": {"pairs": ["x/y"], "kind": ["denetim"], "n": 10, "base": _st([0.1], [0.5])},
              "gercek": {"pairs": ["t", "a"], "kind": ["uye"] * 2, "n": 6, "base": _st([5, 5], [0.0, 0.0])}}
    if pool:
        panels["havuz"] = {"pairs": ["go", "run"], "kind": ["uye"] * 2, "n": 10, "base": _st([3, 3], [0.0, 0.0])}
    after = {n: _st([-v for v in p["base"]["mu1"]] if n in ("kardes", "havuz") else p["base"]["mu1"], [0.9] * len(p["pairs"]) if n == "kardes" else [0.3] * len(p["pairs"]) if n == "dil:hu_harmony" else p["base"]["wrong"]) for n, p in panels.items()}
    probe = {n: _st([0.9 * v for v in p["base"]["mu1"]], p["base"]["wrong"]) for n, p in panels.items()}
    return {"model": "org/m", "task": task, "yon": yon, "panels": panels, "probe": {"panels": probe, "energy": {"joule_counter": 1.0}}, "seeds": {"0": {"after": after, "trace": [], "fit_energy": {"joule_counter": 9.0}}}}


def test_groups_classify_same_related_unrelated():
    g = {x["kind"]: x for x in fh.groups(fh.summarize(_rec()))}
    assert set(g) == {"same", "related", "unrelated"}  # gerçek kelimeler ve denetim çiftleri ayrı ele alınır
    assert g["same"]["before"] == pytest.approx(20) and g["same"]["after"] == pytest.approx(90)  # dokunulan biçim sayılmaz
    assert g["related"]["after"] == pytest.approx(30) and "Hungarian" in g["related"]["label"]
    assert g["unrelated"]["before"] == g["unrelated"]["after"] == pytest.approx(5)


def test_figures_are_written(tmp_path):
    for name, rec in (("m_tr_harmony_ters.json", _rec()), ("m_en_number_ters.json", _rec("en_number", pool=True)), ("m_tr_harmony_onar.json", _rec(yon="onar"))):
        (tmp_path / name).write_text(json.dumps(rec))
    (tmp_path / "._m_x_ters.json").write_bytes(b"\x00\x05\x16\x07")  # arşivden gelen artık dosya yok sayılır
    fh.main(tmp_path)
    assert {p.name for p in (tmp_path / "figures").iterdir()} == {"harita_diller.png", "harita_fiiller.png", "harita_onar.png"}
    assert all(p.stat().st_size > 5000 for p in (tmp_path / "figures").iterdir())


def test_grid_has_one_row_per_corrected_rule_and_marks_missing_cells(tmp_path):
    """Izgara verisi: köşegen aynı kuralın kardeşleri, diğer sütunlar başka kurallar; olağan dışı dokunulan biçim alınmaz. İki kuralı düzeltilmiş model çizilir."""
    from harita import DEFAULT_TOUCH

    recs = []
    for task in ("tr_harmony", "hu_harmony"):
        r = _rec(task)
        r["panels"]["kardes"]["pairs"][0] = DEFAULT_TOUCH[task]
        recs.append(r)
    odd = _rec("tr_harmony")  # dokunulan "t": olağan biçim değil
    cells = [fh.summarize(r) for r in recs + [odd]]
    d = fh.grid_data(cells)
    assert set(d) == {"m"} and set(d["m"]) == {"tr_harmony", "hu_harmony"}
    assert d["m"]["tr_harmony"]["tr_harmony"] == pytest.approx((20, 90)) and d["m"]["tr_harmony"]["hu_harmony"] == pytest.approx((0, 30)) and "es_gender" not in d["m"]["tr_harmony"]
    assert fh.grid(cells, tmp_path / "g.png") and (tmp_path / "g.png").stat().st_size > 5000
    assert not fh.grid(cells[:1], tmp_path / "tek.png")  # tek kuralı düzeltilmiş model için ızgara çizilmez


@pytest.mark.parametrize("rate", [0.05, 0.90, 1.0])
def test_repair_chart_fits_all_markers_and_labels(monkeypatch, tmp_path, rate):
    rec = _rec(yon="onar")
    for panel in rec["panels"].values():
        panel["base"]["wrong"] = [rate] * len(panel["pairs"])
    for panel in rec["seeds"]["0"]["after"].values():
        panel["wrong"] = [rate] * len(panel["wrong"])

    def check(fig, path):
        fig.canvas.draw()
        ax, renderer = fig.axes[0], fig.canvas.get_renderer()
        assert ax.get_xlim()[1] == 25 if rate == 0.05 else ax.get_xlim()[1] > 100 * rate
        assert max(ax.get_xticks()) <= 100
        assert any("→" in txt.get_text() for txt in ax.texts)
        for txt in ax.texts:
            box = txt.get_window_extent(renderer)
            assert box.x0 >= 0 and box.x1 <= fig.bbox.x1 and box.y0 >= 0 and box.y1 <= fig.bbox.y1
        fh.plt.close(fig)

    monkeypatch.setattr(fh, "save", check)
    assert fh.repair([fh.summarize(rec)], tmp_path / "test.png")
