"""Karar kuralının sınaması: benzetim kilitli kuralın kendisini mi çalıştırıyor, tabloyu yeniden veremezse duruyor mu, plandaki model sayısını doğru okuyor mu?"""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
spec = importlib.util.spec_from_file_location("kural_sinamasi", ROOT / "analysis" / "kural_sinamasi.py")
ks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ks)

PLAN = """[doz]
hucreler = [
  "a/model-1 | en_number | es_number,es_gender,tr_harmony | ters",
  "a/model-1 | es_number | en_number,es_gender,tr_harmony | ters",
  "a/model-1 | es_gender | es_number,en_number,tr_harmony | ters",
  "b/model-2 | en_number | es_number,es_gender | ters",
  "c/model-3 | en_number | tr_harmony | ters",
  "c/model-3 | tr_harmony | hu_harmony | ters",
]
"""


def table(similar: list[float], unrelated: float = 5.0) -> dict:
    """Her modelde bir İngilizce sayı hücresi: başka dildeki benzer kural (İspanyolca sayı) ve ilgisiz kural (İspanyolca cinsiyet)."""
    group = lambda kind, rule, v: {"panel": f"dil:{rule}", "kind": kind, "rule": rule, "base": 2.0, "at_erase": v / 2, "at_peak": v, "at_end": v / 2}  # noqa: E731
    cells = [{"model": f"m{i}", "task": "en_number", "family": f"f{i}", "groups": [group("dil:benzer", "es_number", v), group("dil:ilgisiz", "es_gender", unrelated)]}
             for i, v in enumerate(similar)]
    t = {"cells": cells}
    stored = ks.k9_tablo.contrast(ks.dev_rows(t), "dil:benzer", "dil:ilgisiz", True)
    stored["cells"] = [x | {"cell": x["cell"] + "|be_present"} for x in stored["cells"]]  # tablodaki hücre adında dokunulan biçim de vardır
    return t | {"contrasts": {"tür-içi": stored}}


def test_planned_counts_models_that_feed_each_hypothesis(tmp_path):
    plan = tmp_path / "plan.toml"
    plan.write_text(PLAN, encoding="utf-8")
    assert ks.planned(plan) == {"D3": 2, "D4": 1}  # D3: İspanyolcanın iki kuralını da ölçen İngilizce hücresi; D4: İspanyolca hücresi olan model


def test_rule_never_confirms_without_a_difference_and_always_with_a_large_one():
    t = table([50.0, 51.0, 52.0, 49.0, 53.0])
    rows = ks.dev_rows(t)
    stored = ks.reproduce(t, rows, "tür-içi")
    none = ks.simulate(rows, stored, "tür-içi", 10.0, 0.0, 4, 40, seed=1)
    assert none["p_yes"] == 0.0 and none["counts"][ks.karar.NO] == 40 and none["n_cells"] == [4]  # fark sıfıra çekilince hiçbir hücre eşiği geçmez
    large = ks.simulate(rows, stored, "tür-içi", 10.0, stored["at_peak"]["by_cell"]["diff"], 4, 40, seed=1)
    assert large["p_yes"] == 1.0 and large["source_models"] == ["m0", "m1", "m2", "m3", "m4"]
    assert ks.simulate(rows, stored, "tür-içi", 10.0, 0.0, 4, 40, seed=1)["counts"] == none["counts"]  # aynı tohum, aynı sonuç


def test_too_few_models_cannot_be_judged():
    t = table([50.0, 51.0, 52.0])
    out = ks.simulate(ks.dev_rows(t), t["contrasts"]["tür-içi"], "tür-içi", 10.0, 46.0, 2, 10, seed=3)
    assert out["counts"][ks.karar.NONE] == 10  # birincil hipotezde üçten az hücreyle hüküm verilmez (kilitli kural)


def test_stops_when_the_table_cannot_be_reproduced():
    t = table([50.0, 51.0, 52.0, 49.0])
    t["contrasts"]["tür-içi"]["at_peak"]["by_cell"]["diff"] += 0.5
    with pytest.raises(SystemExit):
        ks.reproduce(t, ks.dev_rows(t), "tür-içi")


def test_page_says_it_is_a_simulation(tmp_path):
    t, plan, path = table([50.0, 51.0, 52.0, 49.0, 53.0]), tmp_path / "plan.toml", tmp_path / "k9_tablo.json"
    plan.write_text(PLAN, encoding="utf-8")
    t["contrasts"]["dil"] = t["contrasts"]["tür-içi"]  # sayfanın iki bölümü de dolsun; içerik bu testte önemli değil
    path.write_text(json.dumps(t), encoding="utf-8")
    R = ks.run(path, plan, S=5, seed=7, confirm=tmp_path / "yok")
    text = ks.markdown(R)
    assert "Bu bir ölçüm değil, benzetimdir" in text and "sayfa sonuçlar görülmeden yazıldı" in text and R["confirmatory_results_existed"] is False
    assert [s["name"] for s in R["hypotheses"]["D3"]["scenarios"]] == ["fark yok", "eşik kadar fark", "geliştirmedeki farkın yarısı", "geliştirmedeki fark"]
    assert all(0.0 <= s["p_yes_normal"] <= 1.0 for s in R["hypotheses"]["D3"]["scenarios"]) and "normal gürültü modeli" in text
    (tmp_path / "var").mkdir()
    assert "sayfa sonuçlardan sonra yazıldı" in ks.markdown(ks.run(path, plan, S=2, seed=7, confirm=tmp_path / "var"))


def test_noise_components_split_within_and_between_models():
    stored = {"cells": [{"cell": "m0|es_number|x", "at_peak": 10.0}, {"cell": "m0|es_gender|y", "at_peak": 14.0}, {"cell": "m1|es_number|x", "at_peak": 20.0}, {"cell": "m1|es_gender|y", "at_peak": 24.0}]}
    sd_w, sd_b, k = ks.components(stored)
    assert k == 2 and abs(sd_w ** 2 - 8.0) < 1e-9 and abs(sd_b ** 2 - (50.0 - 4.0)) < 1e-9  # model içi varyans 8; ortalamaların varyansı 50, eksi 8 / 2
    one = {"cells": [{"cell": f"m{i}|en_number|x", "at_peak": v} for i, v in enumerate([1.0, 2.0, 3.0])]}
    assert ks.components(one) == (0.0, 1.0, 1)  # model başına tek hücre: bütün dağılım modeller arasıdır
