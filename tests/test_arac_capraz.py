"""Bağımsız yeniden hesap: iki ayrı kod aynı kayıtlardan aynı sayıları mı buluyor; bozulan tek bir sayı yakalanıyor mu?"""
import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

pytest.importorskip("pandas")
pytest.importorskip("torch")
pytest.importorskip("transformers")

from test_arac_akis import kur  # noqa: E402, F401
from test_bench import toy  # noqa: E402, F401
from test_k14 import K as K14, kosucu  # noqa: E402, F401

ROOT = Path(__file__).parents[1]


def modul(ad):
    spec = importlib.util.spec_from_file_location(ad, ROOT / "analysis" / f"{ad}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


X, H = modul("arac_capraz"), modul("arac_karar")


@pytest.fixture
def kayitlar(kosucu, toy, monkeypatch):  # noqa: F811
    """Minik modelle gerçekten koşmuş kayıtlar; doğru cevaplar minik görevden."""
    lm, yer, _ = kosucu
    t = toy[1]
    K14.main(["--model", "x/minik", "--hucre", "es_gender:f1:ters", "--hucre", "es_gender:f1:ters:bicim", "--hucre", "es_gender:f1:onar", "--kelime", "kor", "--out", str(yer)])
    monkeypatch.setattr(X, "answers", lambda r, enc: ({"kardes": np.asarray(t.test.y, bool), "dil:es_number": np.asarray(t.test.y, bool)}, {"es_number": np.concatenate([np.asarray(t.val.y, bool)[np.sort(np.concatenate([np.flatnonzero(np.asarray(t.val.y, bool) == c)[:48] for c in (True, False)]))]])}))
    return yer


def test_two_programs_agree_on_every_number(kayitlar, tmp_path):
    G, C, sorun = X.rows(kayitlar, lambda m: None)
    assert sorun == [] and len(C) == 3 and set(G.grup) == {"kardes", "dil:es_number"}
    ben, o = X.recompute(G, C, lambda m: m.split("/")[-1]), H.hukumler(H.oku(kayitlar))
    n = 0
    for ad, v in ben.items():
        h, k = ad.split(".")
        if k in o[h]:
            assert np.allclose(np.atleast_1d(v), np.atleast_1d(o[h][k]), atol=1e-6, equal_nan=True), ad
            n += 1
    assert n >= 15
    h = json.loads(json.dumps(o))
    for a in ("A1", "A2", "A4", "A5", "A8"):
        h[a]["hukum"] = "doğrulandı"  # az aile yüzünden "ölçülemedi" yazılanlar da karşılaştırılsın
    assert X.compare(ben, h) == []
    h["A5"]["arac_zarar"] = (h["A5"]["arac_zarar"] or 0.0) + 0.01
    assert [x[0] for x in X.compare(ben, h)] == ["A5.arac_zarar"]


def test_a_changed_score_or_rule_list_is_noticed(kayitlar):
    p = kayitlar / "minik_es_gender_f1_ters_t0.npz"
    z = dict(np.load(p))
    z["yalin|dil:es_number"] = z["base|dil:es_number"]
    np.savez_compressed(p, **z)
    r = json.loads(p.with_suffix(".json").read_text())
    r["karar"]["risk"]["tr_harmony"] = {}
    p.with_suffix(".json").write_text(json.dumps(r))
    G, C, sorun = X.rows(kayitlar, lambda m: None)
    assert len(sorun) == 1 and "tr_harmony" in sorun[0]
    ben, o = X.recompute(G, C, lambda m: m), H.hukumler(H.oku(kayitlar))
    assert abs(ben["A1.degismez_hatasi"] - o["A1"]["degismez_hatasi"]) > 1  # ham puan değişti, özet değişmedi: iki kod ayrışıyor


def test_small_pieces():
    y = np.array([1, 1, 1, 0, 0, 1])
    assert X.halves(y).tolist() == [False, True, False, False, True, True]
    assert X.group_type("dil:es_number", "en_number") == "dil:benzer" and X.group_type("gercek:es_gender", "es_number") == "ayni-dil-gercek:ilgisiz" and X.group_type("kardes", "en_number") == "kardes"
    assert X.interval(__import__("pandas").Series([1.0, 2.0, 3.0, 4.0]))[1] == pytest.approx(H.aralik([1.0, 2.0, 3.0, 4.0])[1])


def test_a_cell_belongs_to_one_model():
    """Aynı aile sayılan iki modelin aynı adlı düzeltmeleri karıştırılmaz: 1 düzeltmesi olanla 2 düzeltmesi olan model, düzeltme sayısıyla ağırlıklanır."""
    import pandas as pd

    d = pd.DataFrame([("H", "a", "x", 0.0), ("H", "b", "x", 6.0), ("H", "b", "y", 6.0), ("H", "b", "y", 0.0)], columns=["aile", "model", "hucre", "v"])
    assert X.family_means(d, "v")["H"] == pytest.approx((0 + 6 + 3) / 3)
