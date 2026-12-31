"""Anlatım görselleri: tablo dosyasından Türkçe yazılarla çizilir; kaynağı olmayan atlanır ve adı yazılır; kaynak listesi her çağrıda yeniden yazılır."""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
import gorsel_notu as gn  # noqa: E402

spec = importlib.util.spec_from_file_location("anlatim_gorselleri", ROOT / "tools" / "anlatim_gorselleri.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

TABLE = {"quadrants": [{"kind": "kardes", "n": 1, "at_peak": {"by_cell": {"mean": 50.0, "lo": 40.0, "hi": 60.0}}, "at_end": {"by_cell": {"mean": 30.0, "lo": 20.0, "hi": 40.0}}}],
         "cells": [{"groups": [{"kind": "kardes", "at_peak": 50.0, "at_end": 30.0}]}], "n_cells": 1, "models": ["m"]}
SKILL = {"landmarks": [{"model": "m", "task": "tr_harmony", "dokun": None,
                        "groups": {"dil:hu_harmony": {"kind": "dil:benzer", "base": 5.0, "at_erase": 20.0, "at_peak": 30.0, "at_end": 10.0}}}]}


def test_figures_are_drawn_from_the_table_files_and_sources_are_listed(tmp_path):
    (tmp_path / "results" / "dev" / "k9").mkdir(parents=True)
    (tmp_path / "results" / "bench-confirm" / "dose").mkdir(parents=True)
    (tmp_path / "results" / "dev" / "k9" / "k9_tablo.json").write_text(json.dumps(TABLE))
    (tmp_path / "results" / "bench-confirm" / "dose" / "doz_beceri.json").write_text(json.dumps(SKILL))
    (tmp_path / "results" / "dev" / "k9" / "bos.json").write_text(json.dumps({"landmarks": []}))
    figs = {"goz.png": ("dort_goz", "results/dev/k9/k9_tablo.json", "birinci"), "durak.png": ("duraklar", "results/bench-confirm/dose/doz_beceri.json", "ikinci"),
            "yok.png": ("dort_goz", "results/dev/k9/yok.json", "üçüncü"), "bos.png": ("duraklar", "results/dev/k9/bos.json", "dördüncü")}
    done, missing = m.draw(figs, root=tmp_path, out=tmp_path / "cikti")
    assert done == ["goz.png", "durak.png"] and missing == ["yok.png", "bos.png"]  # kaynağı olmayan ve çizilecek verisi olmayan atlanır
    assert all((tmp_path / "cikti" / n).stat().st_size > 5000 for n in done) and not (tmp_path / "cikti" / "yok.png").exists()
    note = (tmp_path / "cikti" / "KAYNAK.md").read_text(encoding="utf-8")
    assert "| `goz.png` | birinci | `results/dev/k9/k9_tablo.json` | `analysis/fig_k9.py::quad_figure` |" in note
    assert "| `yok.png` | üçüncü | `results/dev/k9/yok.json` (henüz yok) |" in note and "yazıları Türkçe" in note


def test_every_text_of_the_two_figures_has_a_turkish_form():
    for text in ("Worst moment during the edit", "Rise in wrong answers (percentage points)", "before the edit", "Spanish", gn.DEV, gn.CONFIRM):
        assert gn.tr(text, "tr") != text and gn.tr(text, "en") == text and gn.tr(text) == text
    assert gn.tr("çevirisi olmayan metin", "tr") == "çevirisi olmayan metin"
    assert gn.note("results/bench-confirm/dose", "tr").startswith("Doğrulayıcı koşu") and gn.note("results/dev/x", "tr").startswith("Geliştirme koşuları")
    for name in ("fig_k9.py", "fig_doz.py"):  # betiklerde tr("...") ile sarılan her metnin karşılığı sözlükte olmalı
        src = (ROOT / "analysis" / name).read_text(encoding="utf-8")
        import re
        for lit in re.findall(r'tr\("((?:[^"\\]|\\.)*)", lang\)', src):
            assert lit.encode().decode("unicode_escape").encode("latin-1").decode("utf-8") in gn.TR, (name, lit)
    assert all(name.endswith(".png") and src.startswith("results/") and src.endswith(".json") and kind in m.DRAWN_BY for name, (kind, src, _) in m.FIGURES.items())


def test_the_tools_figures_come_from_the_run_records(tmp_path):
    from test_fig_arac import takim

    k = tmp_path / "results" / "tool-evaluation"
    k.mkdir(parents=True)
    for i, r in enumerate(takim(5)):
        (k / f"m{i}_t0.json").write_text(json.dumps(r), encoding="utf-8")
    figs = {n: v for n, v in m.FIGURES.items() if v[0].startswith("arac:")}
    assert m.draw(figs, tmp_path, tmp_path / "g") == ([], list(figs))  # hükümler yazılmadan çizilmez
    (k / "karar.json").write_text("{}", encoding="utf-8")
    assert m.draw(figs, tmp_path, tmp_path / "g") == (list(figs), [])
    assert "fig_arac.py::koruma" in (tmp_path / "g" / "KAYNAK.md").read_text(encoding="utf-8") and (tmp_path / "g" / "arac_enerji.png").stat().st_size > 10_000
