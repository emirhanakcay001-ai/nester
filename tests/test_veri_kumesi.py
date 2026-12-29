"""Yayımlanan veri kümesi kayıtlarla aynı mı, hükümlerin sayıları yalnız ondan yeniden çıkıyor mu?"""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).parents[1]
sys.path[:0] = [str(ROOT / "analysis")]
import arac_karar as K  # noqa: E402
import veri_kumesi as V  # noqa: E402


@pytest.fixture(scope="module")
def kayit():
    return K.oku(V.SINAMA)


@pytest.fixture(scope="module")
def sinama(kayit):
    return V.sinama(kayit)


def test_group_names_say_which_rule_and_how_it_relates_to_the_edited_one():
    assert V.grup("kardes", "en_number") == {"group_rule": "en_number", "relation": "same rule, other forms", "words": "made-up words"}
    assert V.grup("havuz", "en_number")["relation"] == "same rule, verbs outside the list"
    assert V.grup("dil:es_number", "en_number") == {"group_rule": "es_number", "relation": "same kind of rule, other language", "words": "made-up words"}
    assert V.grup("gercek:es_number", "es_gender") == {"group_rule": "es_number", "relation": "different kind of rule, same language", "words": "real words"}
    assert V.grup("istisna-tr_harmony", "hu_harmony") == {"group_rule": "tr_harmony", "relation": "same kind of rule, other language", "words": "exception words"}
    assert V.bicim("tr_harmony", "plural") == "lar/ler" and V.bicim("es_gender", "low") == "bajo/baja"


def test_the_published_rows_are_the_rows_the_verdicts_used(kayit, sinama):
    s = K.satirlar(kayit)
    t = sinama[sinama.counted].reset_index(drop=True)
    assert len(t) == len(s) and list(t.group) == [x["grup"] for x in s] and list(t.protected) == [bool(x["korunan"]) for x in s]
    for a, b in (("change_plain", "yalin"), ("change_tool", "arac"), ("forecast_zero_step", "sifir"), ("forecast_rehearsal", "prova"), ("guess_without_model", "oncelik"), ("low95", "alt95"), ("high80", "ust80"), ("p_harm", "p_zarar")):
        assert np.allclose(t[a], [x[b] for x in s], rtol=0, atol=0), a
    assert not sinama.isna().any().any()


def test_the_headline_numbers_come_out_of_the_published_table_alone(sinama):
    """Kartta gösterilen on satırlık hesap: önce düzeltme, sonra model ailesi ortalaması."""
    h = json.loads((V.SINAMA / "karar.json").read_text(encoding="utf-8"))
    ort = lambda t, v: v.groupby([t.family, t.cell]).mean().groupby("family").mean().mean()  # noqa: E731
    t = sinama[sinama.valid & sinama.counted & (sinama.direction == "reverse") & (sinama.scope == "rule")]
    for sutun, beklenen in (("forecast_rehearsal", h["A1"]["hata"]), ("forecast_zero_step", h["A2"]["hata"]), ("guess_without_model", h["A1"]["oncelik_hatasi"])):
        assert ort(t, (t[sutun] - t.change_plain).abs()) == pytest.approx(beklenen, abs=1e-9)
    k = sinama[sinama.valid & sinama.counted & (sinama.direction == "reverse") & sinama.protected]
    assert (ort(k, k.change_plain), ort(k, k.change_tool)) == (pytest.approx(h["A5"]["yalin_zarar"]), pytest.approx(h["A5"]["arac_zarar"]))


def test_cells_carry_the_setup_and_leave_borrowed_energy_empty(kayit):
    c = V.hucreler(kayit)
    assert len(c) == 89 and c.cell.is_unique and c.valid.sum() == 86 and set(c.gpu) == {"Tesla T4"} and set(c.precision) == {"float16", "bfloat16"}
    assert c.joule_plain_edit_and_test.isna().sum() == 18 and set(c[c.joule_plain_edit_and_test.isna()].scope) == {"form only"}
    assert (c.forecast_written_utc < c.edit_finished_utc).all()  # öngörü, düzeltme bitmeden yazılmıştır


def test_the_other_tables_are_complete():
    d, g, v = V.ilk_deney(), V.gelistirme(), V.hukumler()
    assert d.cell.nunique() == 15 and set(d.seeds) == {3} and len(g) == 2899 and np.corrcoef(g.error_before, g.now_error)[0, 1] > 0.9  # ikisi aynı grubun ayrı yarılarında ölçülür: biri öngörüye, öteki sonuca
    assert v.groupby(["study", "verdict"]).size().to_dict() == {("first experiment", "confirmed"): 10, ("first experiment", "held"): 1, ("first experiment", "mixed"): 1, ("first experiment", "could not be told apart"): 1,
                                                                 ("tool test", "confirmed"): 7, ("tool test", "not confirmed"): 1}
    assert set(v.id) == set(V.BEKLENTI) and (v.expectation_tr.str.len() > 5).all()


def test_sentences_are_rebuilt_from_the_seed_and_match_the_recorded_error():
    yol = sorted(V.SINAMA.glob("gpt-2-spanish_*_t*.json"))
    if not yol or not (ROOT / "modeller" / json.loads(yol[0].read_text(encoding="utf-8"))["model"] / "config.json").is_file():
        pytest.skip("model arşivi bu bilgisayarda yok (kelime bölücü gerekir)")
    t = V.modelin_ogeleri(yol[:1])  # ham puanlardan hesaplanan yanlış oranı kayıttakinden farklı olsaydı dururdu
    r = json.loads(yol[0].read_text(encoding="utf-8"))
    x = t[(t.group == "kardes") & ~t.is_taught_form]
    assert 100 * ((x.score_tool > 0) != (x.correct == x.option_a)).mean() == pytest.approx(r["sonuc"]["gruplar"]["kardes"]["yanlis"])
    assert t.prompt.str.len().min() > 3 and set(t.correct) <= set(t.option_a) | set(t.option_b)
