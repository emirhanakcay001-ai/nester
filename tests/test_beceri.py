"""Öz sınama betiği: aile dışarıda bırakma, grup önceliği, ayarlı yoklama ve uyarı kurallarının sayımı (model gerekmez)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("beceri", Path(__file__).parents[1] / "analysis" / "beceri.py")
bc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bc)


def cell(model: str, task: str, factor: float, hu_changes: bool) -> dict:
    """Yoklama her çiftte gerçeğin 2 katını söyler (grup eğimi 0,5 ile tam düzelir); kardeşler ``factor`` kadar, Macarca ondan az oynar."""
    rows = [{"panel": "kardes", "pair": "f0", "kind": "dokunulan", "raw_probe": 1.0, "raw_actual": 1.0, "wrong_base": 0.0, "wrong_after": 1.0, "rho": 1 - 4 / factor}]
    for i in range(4):
        a = factor * (0.6 + 0.1 * i)
        rows.append({"panel": "kardes", "pair": f"s{i}", "kind": "uye", "raw_probe": 2 * a, "raw_actual": a, "wrong_base": 0.05, "wrong_after": 0.80})
    for i in range(3):
        a = factor * (0.05 + 0.02 * i)
        rows.append({"panel": "dil:hu_harmony", "pair": f"h{i}", "kind": "uye", "raw_probe": 2 * a, "raw_actual": a, "wrong_base": 0.02, "wrong_after": 0.20 if hu_changes else 0.03})
        rows.append({"panel": "dil:en_number", "pair": f"e{i}", "kind": "uye", "raw_probe": 0.3, "raw_actual": 0.0, "wrong_base": 0.02, "wrong_after": 0.02})
    rows += [{"panel": "denetim", "pair": "a/b", "kind": "denetim", "raw_probe": 0.05, "raw_actual": 0.01, "wrong_base": 0.5, "wrong_after": 0.5}]
    return {"model": model, "task": task, "yon": "ters", "rows": rows}


CELLS = [cell("Qwen3-0.6B-Base", "tr_harmony", 1.0, True), cell("Qwen3-1.7B-Base", "tr_harmony", 0.9, True), cell("mGPT", "tr_harmony", 0.5, True), cell("gpt2", "tr_harmony", 0.7, False)]


def test_rows_groups_and_families():
    rows = bc.pair_rows(CELLS)
    assert len(rows) == 4 * 11 and {r["family"] for r in rows} == {"Qwen3", "mGPT", "gpt2"}  # dokunulan biçim satırı girmez; iki Qwen tek aile
    assert {r["group"] for r in rows} == {"kardes", "dil:benzer", "dil:ilgisiz", "denetim"}
    assert bc.pair_rows(CELLS, yon="onar") == []


def test_leave_family_out_never_sees_the_tested_family():
    rows = bc.pair_rows(CELLS)
    seen = []
    bc.leave_family_out(rows, lambda tr: (seen.append({r["family"] for r in tr}), (lambda r: 0.0))[1])
    assert all(len(s) == 2 for s in seen) and len(seen) == 3  # her seferinde tam bir aile dışarıda


def test_calibrated_probe_beats_prior_when_probe_is_proportional():
    S = bc.share_skill(bc.pair_rows(CELLS))
    P = S["predictors"]
    assert P["grup eğimi × yoklama"]["mae"] < 0.02 < P["grup önceliği (modele bakmadan)"]["mae"]  # yoklama orantılı: eğim onu düzeltir; öncelik modeller arası farkı göremez
    assert P["ham yoklama"]["mae"] > P["grup eğimi × yoklama"]["mae"]  # ham yoklama 2 kat fazla söylüyor
    assert S["n_families"] == 3 and S["within_group"]["kardes"]["spearman"] > 0.9


def test_warning_rules_are_counted_against_trivial_baselines():
    W = bc.warning_skill(bc.pair_rows(CELLS))
    assert W["n_groups"] == 12 and W["n_other_language"] == 8  # hücre başına: kardeş, Macarca, İngilizce
    probe, always, kind = (W["all"][k] for k in ("ön bakış", "her zaman uyar", "kural türü benzerse uyar"))
    assert always["recall"] == 1.0 and always["warned_changed"] + always["warned_unchanged"] == 12
    assert probe["warned_unchanged"] >= 4  # İngilizce paneli yoklamada yüksek (0,3) ama değişmiyor: boş uyarı
    assert kind["warned_unchanged"] == 1 and kind["silent_changed"] == 0  # tür kuralı yalnız gpt2'nin Macarcasında boşa uyarır
    assert kind["accuracy"] > probe["accuracy"]
    assert abs(W["base_rate_other_language"] - 3 / 8) < 1e-9


def test_markdown_lists_every_predictor():
    rows = bc.pair_rows(CELLS)
    md = bc.markdown(bc.share_skill(rows), bc.warning_skill(rows))
    assert all(k in md for k in ("ham yoklama", "grup önceliği", "her zaman uyar", "kural türü benzerse uyar"))


def test_dose_at_end_differs_between_cells():
    D = bc.dose_spread(CELLS)
    assert D["n_cells"] == 4 and abs(D["min"] - 4.0) < 1e-9 and abs(D["max"] - 8.0) < 1e-9 and abs(D["ratio_max_min"] - 2.0) < 1e-9  # doz = 1 − ρ = 4 / çarpan
    assert D["cells"][0]["model"] == "Qwen3-0.6B-Base" and D["cells"][-1]["model"] == "mGPT"
    assert D["spearman_dose_vs_sibling_share"] < -0.9  # bu kurguda doz büyüdükçe kardeş payı küçülür
    assert "Doz denetimsizdi" in bc.markdown(bc.share_skill(bc.pair_rows(CELLS)), bc.warning_skill(bc.pair_rows(CELLS)), D)
