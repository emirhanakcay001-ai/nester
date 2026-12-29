"""Araç sınamasının görselleri: yapay kayıtlardan iki dilde çiziliyor mu; başlık, hüküm tutmadıysa iddia taşımıyor mu?"""
import importlib.util
import json
from pathlib import Path

import pytest

pytest.importorskip("matplotlib")
from test_arac_karar import dar, kayit  # noqa: E402

spec = importlib.util.spec_from_file_location("fig_arac", Path(__file__).parents[1] / "analysis" / "fig_arac.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)


def takim(n, **kw):
    R = [r for i in range(n) for r in (kayit(f"m{i}", gercek=40.0 + i, **kw), dar(i, 0), kayit(f"m{i}", yon="onar", once=20.0, gercek=100.0 + i))]
    for i, r in enumerate(R):
        r["bildirim"] = {"n_params": 1e9 * (1 + i // 3), "device": "Deneme Kartı", "precision": "16"}
    return R


def test_all_figures_are_drawn_in_both_languages(tmp_path, capsys):
    for i, r in enumerate(takim(5)):
        (tmp_path / f"m{i}_t0.json").write_text(json.dumps(r))
    for dil in ("en", "tr"):
        F.main([str(tmp_path), "--dil", dil])
    assert "enerji" in capsys.readouterr().out
    assert {p.name for p in (tmp_path / "figures").iterdir()} == {f"{a}{s}.png" for a in ("ongoru", "koruma", "onarim", "enerji") for s in ("", "_tr")}


def test_titles_claim_only_what_the_verdict_supports():
    assert F.baslik(takim(5), "A1", "iddia", "nötr") == "iddia"
    assert F.baslik(takim(5, prova=0.0, oncelik=39.0), "A1", "iddia", "nötr") == "nötr"
    assert F.baslik(takim(3), "A5+A8", "iddia", "nötr") == "nötr"  # üç aile: ölçülemedi
    assert F.sira(takim(3)) == ["x/m0", "x/m1", "x/m2"] and F.ad("HPLT/hplt2c_tur_checkpoints", "tr") == "HPLT Türkçe" and F.ad("a/bilinmeyen", "en") == "bilinmeyen"
