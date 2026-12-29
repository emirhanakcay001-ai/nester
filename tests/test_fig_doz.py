"""Doz–yanıt görselleri: yapay kayıtlardan dosyalar üretiliyor mu, seriler doğru mu? (model gerekmez)"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

pytest.importorskip("matplotlib")

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
spec = importlib.util.spec_from_file_location("fig_doz", ROOT / "analysis" / "fig_doz.py")
fd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fd)

from test_doz import doz, record  # noqa: E402


def _write(tmp_path, name: str, model: str, sib: float, hu: float) -> None:
    rec, Z = record(model=model, sib=sib, hu=hu)
    rec["lora_k"] = [1]
    for sd in ("0", "1"):
        rec["seeds"][sd] = {"lora_rays": {"1": {"points": [{"target": 0.5, "reached": True}, {"target": 1.0, "reached": True}]}}}
        for i, t in enumerate((1, 2)):
            Z |= {f"lora1|s{sd}|{i}|{n}": Z[f"s{sd}|t{t}|{n}"] for n in rec["panels"]}
    (tmp_path / f"{name}.json").write_text(json.dumps(rec))
    np.savez_compressed(tmp_path / f"{name}.npz", **{k: v.astype("float32") for k, v in Z.items()})


def test_series_names_and_path_series():
    assert fd.series_of("kardes", "tr_harmony") == "same" and fd.series_of("dil:hu_harmony", "tr_harmony") == "related"
    assert fd.series_of("dil:en_number", "tr_harmony") == "unrelated" and fd.series_of("denetim", "tr_harmony") is None and fd.series_of("gercek:hu_harmony", "tr_harmony") is None
    # Aynı dilin başka kuralı dördüncü seridir; iki dilde aynı tür kural (sayı uyumu) "benzer" sayılır.
    assert fd.series_of("dil:es_gender", "es_number") == "same_language" == fd.series_of("dil:es_number", "es_gender") and fd.series_of("dil:es_number", "en_number") == "related"
    assert fd.series_of("dil:es_gender", "en_number") == "unrelated" and [k for k, _, _ in fd.SERIES] == ["same", "related", "unrelated", "same_language"] and fd.OPTIONAL == ("same_language",)
    assert fd.touched_label("es_number", None) .startswith("Spanish son/es") and "ayni-dil:ilgisiz" in fd.KIND_STYLE
    c = doz.Cell(*record(sib=0.6, hu=0.3))
    ps = fd.path_series(c)
    assert ps["steps"] == [1, 2, 3] and set(ps["series"]) == {"touched", "same", "related", "dose"}
    assert ps["series"]["touched"].shape == (2, 4) and np.allclose(ps["series"]["dose"].mean(0), [0.0, 0.5, 1.0, 2.0])
    assert ps["series"]["touched"][0, -1] > 90 and ps["series"]["same"][0, 0] < ps["series"]["same"][0, -1]  # dokunulan biçim tam döndü; kardeşler bozuldu
    cv = fd.curves(c)
    assert cv["preview"] == "ray" and abs(cv["ray_grid"][-1] - 1.0) < 1e-9 and abs(cv["goal"] - 2.0) < 1e-9


def test_all_figures_are_written(tmp_path):
    for name, model, sib, hu in (("Qwen3-0.6B-Base_tr_harmony_ters", "org/Qwen3-0.6B-Base", 0.6, 0.30), ("mGPT_tr_harmony_ters", "org/mGPT", 0.9, 0.50), ("gpt2_tr_harmony_ters", "org/gpt2", 0.7, 0.20)):
        _write(tmp_path, name, model, sib, hu)
    doz.main(tmp_path)  # doz_beceri.json: saçılım ve duraklar bunu okur
    fd.main(tmp_path)
    got = {p.name for p in (tmp_path / "figures").glob("*.png")}
    assert {"yol_mGPT_tr_harmony_ters.png", "onizleme_mGPT_tr_harmony_ters.png", "doz_ongoru.png", "doz_duraklar.png", "doz_izgara.png", "doz_erken.png"} <= got
    assert all((tmp_path / "figures" / n).stat().st_size > 5000 for n in got)
    assert not fd.scatter([], None, tmp_path / "x.png", "lora1@0.5") and not fd.landmark_chart([], tmp_path / "y.png") and not fd.grid([], tmp_path / "z.png") and not fd.early_chart({}, tmp_path / "e.png")


def test_cell_with_forecast_but_no_path_is_skipped_not_fatal(tmp_path):
    """Öngörüsü kaydedilmiş, yolu henüz koşmamış hücre (iki evreli akışın ara durumu) görsel betiğini durdurmaz."""
    _write(tmp_path, "mGPT_tr_harmony_ters", "org/mGPT", 0.9, 0.50)
    _write(tmp_path, "gpt2_tr_harmony_ters", "org/gpt2", 0.7, 0.20)
    f = tmp_path / "gpt2_tr_harmony_ters.npz"
    np.savez_compressed(f, **{k: v for k, v in np.load(f).items() if not k.startswith(("s0|", "s1|"))})  # yol dizileri yok; öngörü dizileri duruyor
    doz.main(tmp_path)
    fd.main(tmp_path)
    got = {p.name for p in (tmp_path / "figures").glob("*.png")}
    assert "yol_mGPT_tr_harmony_ters.png" in got and "doz_izgara.png" in got and "yol_gpt2_tr_harmony_ters.png" not in got


def test_title_names_the_form_that_was_really_edited():
    rec = {"model": "org/turkish-gpt2", "task": "hu_harmony", "yon": "ters"}
    assert fd.cell_title(rec | {"dokun": "inessive"}) == "turkish-gpt2 · edited: Hungarian -ban/-ben" == fd.cell_title(rec)
    assert fd.cell_title(rec | {"dokun": "dative"}) == "turkish-gpt2 · edited: Hungarian -nak/-nek"  # olağan biçimin eki değil, dokunulan biçimin eki
    assert fd.cell_title({"model": "m", "task": "tr_harmony", "yon": "onar", "dokun": "ablative"}) == "m · edited: Turkish -dan/-den (repair)"
    assert fd.touched_label("hu_harmony", "yok_boyle_bicim") == "Hungarian [yok_boyle_bicim]"  # tanımda yoksa ad olduğu gibi yazılır


def test_landmark_rows_tell_apart_two_cells_that_differ_only_in_the_touched_form():
    g = lambda base, peak: {"dil:hu_harmony": {"kind": "dil:benzer", "base": base, "at_erase": 2.0, "at_peak": peak, "at_end": 5.0}}
    L = [{"model": "turkish-gpt2", "task": "tr_harmony", "dokun": "plural", "groups": g(20.0, 22.0)}, {"model": "turkish-gpt2", "task": "tr_harmony", "dokun": "ablative", "groups": g(20.0, 16.0)},
         {"model": "mGPT", "task": "tr_harmony", "dokun": "plural", "groups": g(0.0, 37.0)}]
    rows = fd.landmark_rows(L)
    labels = [r[0] for r in rows]
    assert len(set(labels)) == 3 and labels[0].startswith("mGPT") and "(" not in labels[0]  # tek olan satıra biçim yazılmaz; en çok bozulan üstte
    assert any("(plural)" in x for x in labels) and any("(ablative)" in x for x in labels)
    assert rows[0][1:] == (0.0, 2.0, 37.0, 5.0)


def test_locked_test_scatter_is_drawn_from_the_locked_record(tmp_path):
    assert fd.locked_scatters(tmp_path, tmp_path) == []  # kayıt yoksa çizim yok
    rows = [{"kind": "kardes", "f_wrong": 30.0, "erase_wrong": 35.0}, {"kind": "dil:benzer", "f_wrong": 10.0, "erase_wrong": 14.0}, {"kind": "dil:ilgisiz", "f_wrong": 1.0, "erase_wrong": 0.0}]
    e = {"mae_forecast": 3.3, "mae_prior": 6.0, "mae_nochange": 16.3, "mae_seed_ceiling": 1.5}
    k = {"lora1@0.5": {"n": 3, "n_cells": 1, "n_families": 1, "erase": {"wrong": e}, "rows": rows}, "prova@0.75": {"n": 0}}
    (tmp_path / "kilitli_sinama.json").write_text(json.dumps(k))
    got = fd.locked_scatters(tmp_path, tmp_path)
    assert [p.name for p in got] == ["kilitli_ongoru_lora1.png"] and got[0].stat().st_size > 5000  # öngörüsü olmayan kaynak çizilmez


def test_cell_whose_path_is_still_running_is_not_drawn(tmp_path):
    """Koşusu süren (yolu istenen tohumların hepsinde bitmemiş) hücre ne tek tek ne ızgarada çizilir: yarım eğri tam eğrilerle karışmasın."""
    _write(tmp_path, "mGPT_tr_harmony_ters", "org/mGPT", 0.9, 0.50)
    _write(tmp_path, "gpt2_tr_harmony_ters", "org/gpt2", 0.7, 0.20)
    f = tmp_path / "gpt2_tr_harmony_ters.json"
    rec = json.loads(f.read_text())
    rec["stages"] = [{"evre": "hepsi", "seeds": [0, 1, 2]}]  # üç tohum istendi, yol iki tohumda var
    f.write_text(json.dumps(rec))
    doz.main(tmp_path)
    fd.main(tmp_path)
    got = {p.name for p in (tmp_path / "figures").glob("*.png")}
    assert "yol_mGPT_tr_harmony_ters.png" in got and "yol_gpt2_tr_harmony_ters.png" not in got and "onizleme_gpt2_tr_harmony_ters.png" not in got
    assert json.loads((tmp_path / "doz_beceri.json").read_text())["unfinished_cells"] == ["gpt2_tr_harmony_ters (2 / 3 tohum)"]
