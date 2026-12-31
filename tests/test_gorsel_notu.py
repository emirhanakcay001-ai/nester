"""Görsel dipnotu: doğrulayıcı deneyin görselleri "geliştirme koşusu" diye, geliştirme görselleri "doğrulayıcı" diye etiketlenmesin."""
import importlib.util
import json
import sys
from pathlib import Path

A = Path(__file__).parents[1] / "analysis"
sys.path.insert(0, str(A))
import gorsel_notu as gn  # noqa: E402


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, A / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_note_follows_the_folder_rule(tmp_path):
    assert gn.note("results/dev/k7_dose_full") == gn.DEV and gn.note(tmp_path / "results" / "dev" / "k9_rule_language") == gn.DEV
    assert gn.note("results/bench-confirm/dose") == gn.CONFIRM and gn.note(tmp_path / "x" / "results" / "bench-confirm") == gn.CONFIRM
    assert gn.note("results/dev/bench-confirm-provasi") == gn.DEV  # yalnız klasörün adı tam olarak buysa
    assert "not confirmatory" in gn.DEV and "Confirmatory" in gn.CONFIRM and gn.tr(gn.DEV, "tr") != gn.DEV and gn.tr(gn.CONFIRM, "tr") != gn.CONFIRM


def test_figure_scripts_take_the_note_from_their_root(tmp_path):
    fk, fd = _load("fig_k9"), _load("fig_doz")
    assert fk.NOTE == gn.DEV and fd.NOTE == gn.DEV  # içe aktarılıp doğrudan çağrıldıklarında (geliştirme araçları) geliştirme dipnotu
    table = {"quadrants": [{"kind": "kardes", "n": 1, "at_peak": {"by_cell": {"mean": 50.0, "lo": 40.0, "hi": 60.0}}, "at_end": {"by_cell": {"mean": 30.0, "lo": 20.0, "hi": 40.0}}}],
             "cells": [{"groups": [{"kind": "kardes", "at_peak": 50.0, "at_end": 30.0}]}], "n_cells": 1, "models": ["m"]}
    for folder, want in (("results/bench-confirm/dose", gn.CONFIRM), ("results/dev/k9", gn.DEV)):
        root = tmp_path / folder
        root.mkdir(parents=True)
        (root / "k9_tablo.json").write_text(json.dumps(table))
        fk.main(root)
        assert fk.NOTE == want and (root / "figures" / "k9_dort_goz.png").stat().st_size > 5000
        fd.main(root)  # hücre yok: yalnız dipnotu ayarlar, çizecek bir şey bulamaz
        assert fd.NOTE == want


def test_page_titles_of_unlocked_checkers_name_the_kind_of_run(tmp_path):
    assert gn.kind("results/bench-confirm/dose") == "doğrulayıcı koşu" and gn.kind("results/dev/k7_dose_full") == "geliştirme koşuları"
    cd, kd = _load("capraz_denetim"), _load("kilit_denetim")
    assert cd.markdown([], None, [], []).splitlines()[0].endswith("(geliştirme koşuları)")
    assert cd.markdown([], None, [], [], "doğrulayıcı koşu").splitlines()[0].endswith("(doğrulayıcı koşu)")
    import inspect
    assert inspect.signature(kd.markdown).parameters["kind"].default == "geliştirme koşuları"
    assert "kind(home)" in (A / "capraz_denetim.py").read_text(encoding="utf-8") and "kind(test)" in (A / "kilit_denetim.py").read_text(encoding="utf-8")
