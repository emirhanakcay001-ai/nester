"""Dört göz görseli: dört göz tablosundan dosya üretiliyor mu; üst üste binen noktalar açılıyor mu (model gerekmez)."""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

pytest.importorskip("matplotlib")

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(Path(__file__).parent))
from test_k9_tablo import k9, put  # noqa: E402

spec = importlib.util.spec_from_file_location("fig_k9", ROOT / "analysis" / "fig_k9.py")
fk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fk)


def test_overlapping_dots_are_spread_sideways_and_stay_inside_the_width():
    assert fk.offsets([10.0]) == [0.0] and fk.offsets([]) == []
    far = fk.offsets([0.0, 10.0, 20.0])
    assert far == [0.0, 0.0, 0.0]  # birbirinden uzak değerler yerinde kalır
    close = fk.offsets([5.0, 5.5, 6.0, 30.0])
    assert close[3] == 0.0 and len({round(v, 6) for v in close[:3]}) == 3 and all(abs(v) <= 0.2 + 1e-9 for v in close)
    many = fk.offsets([1.0 + 0.1 * i for i in range(12)])
    assert max(abs(v) for v in many) <= 0.2 + 1e-9 and fk.offsets([3.0, 3.1]) == fk.offsets([3.0, 3.1])  # tohumsuz: hep aynı sonuç
    assert [k for k, _, _ in fk.QUADS] == list(k9.QUAD)  # gözlerin sırası çözümlemedekiyle aynı


def test_figure_is_drawn_from_the_table_file(tmp_path):
    put(tmp_path, "org/Qwen3-0.6B-Base", "en_number", {"es_number": 0.5, "es_gender": 0.1, "tr_harmony": 0.02})
    put(tmp_path, "org/Qwen3-0.6B-Base", "es_number", {"en_number": 0.4, "es_gender": 0.2, "tr_harmony": 0.02})
    put(tmp_path, "org/mGPT", "en_number", {"es_number": 0.6, "es_gender": 0.05, "tr_harmony": 0.02})
    with pytest.raises(SystemExit):
        fk.main(tmp_path)  # tablo dosyası yokken çizmez, ne yapılacağını söyler
    k9.main(tmp_path, min_seeds=2)
    fk.main(tmp_path)
    f = tmp_path / "figures" / "k9_dort_goz.png"
    assert f.is_file() and f.stat().st_size > 20000
    assert not fk.quad_figure({"quadrants": [], "cells": []}, tmp_path / "bos.png") and not (tmp_path / "bos.png").exists()
    S = json.loads((tmp_path / "k9_tablo.json").read_text())
    one = S | {"quadrants": [q for q in S["quadrants"] if q["kind"] == "kardes"]}  # tek gözle de çizer
    assert fk.quad_figure(one, tmp_path / "tek.png") and (tmp_path / "tek.png").stat().st_size > 5000
