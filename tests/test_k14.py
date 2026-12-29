"""Sınama koşucusu (minik model): yalın düzeltme bir kez koşuyor mu, taşan model bir üst duyarlıkta baştan başlıyor mu, biten kayıt yeniden koşmuyor mu?"""
import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

pytest.importorskip("torch")
pytest.importorskip("transformers")

from nester.arac import akis, olcum as o, yukle as yk  # noqa: E402
from test_arac_akis import kur  # noqa: E402, F401
from test_bench import toy  # noqa: E402, F401

spec = importlib.util.spec_from_file_location("k14", Path(__file__).parents[1] / "experiments" / "k14_arac_sinamasi.py")
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)


@pytest.fixture
def kosucu(kur, monkeypatch, tmp_path):  # noqa: F811
    lm, _ = kur
    lm.n_parametre, acilan = 1000, []

    def ac(ad, duyarlik):
        lm.duyarlik = {"oto": "16"}.get(duyarlik, duyarlik)
        acilan.append(lm.duyarlik)
        return lm

    monkeypatch.setattr(yk, "yukle", ac)
    monkeypatch.setattr("nester.manifest.manifest", lambda ad, precision, **k: {"precision": precision})
    monkeypatch.setattr(K, "YOL", (30, 160))
    return lm, tmp_path, acilan


HUCRE = ["--hucre", "es_gender:f1:ters", "--hucre", "es_gender:f1:ters:bicim"]


def test_plain_edit_runs_once_and_finished_cells_are_skipped(kosucu, capsys, monkeypatch):
    lm, yer, acilan = kosucu
    kez = []
    asil = K.yalin_kos
    monkeypatch.setattr(K, "yalin_kos", lambda *a: kez.append(1) or asil(*a))
    arg = ["--model", "x/minik", *HUCRE, "--kelime", "kor", "--out", str(yer)]
    K.main(arg)
    a, b = (json.loads((yer / f"minik_es_gender_f1_ters{s}_t0.json").read_text()) for s in ("", "_bicim"))
    assert len(kez) == 1 and set(a["yalin"]["yol"]) == {"30", "160"} and b["yalin"]["kaynak"] == "minik_es_gender_f1_ters_t0.json" and b["yalin"]["yol"] == a["yalin"]["yol"]
    za, zb = (np.load(yer / f"minik_es_gender_f1_ters{s}_t0.npz") for s in ("", "_bicim"))
    assert np.array_equal(za["yalin|kardes"], zb["yalin|kardes"]) and np.array_equal(za["base|kardes"], zb["base|kardes"])  # iki kapsam aynı sınama kelimelerinde
    assert a["istek"]["kelime"] == "kor" and {"yalin_egitim", "yalin_sinama"} <= set(a["enerji"]["evreler"]) and "yalin_egitim" not in b["enerji"]["evreler"]
    K.main(arg)
    assert "hepsi tamam" in capsys.readouterr().out and acilan == ["16"]  # biten hücre yeniden koşmaz, model bile açılmaz


def test_overflow_moves_to_the_next_precision_and_starts_over(kosucu, monkeypatch, capsys):
    lm, yer, acilan = kosucu
    asil = o.puanla
    monkeypatch.setattr(o, "puanla", lambda m, P: (_ for _ in ()).throw(o.Tasma("kardes: sayı olmayan değer")) if m.duyarlik == "16" else asil(m, P))
    K.main(["--model", "x/minik", *HUCRE[:2], "--kelime", "kor", "--out", str(yer)])
    k = json.loads((yer / "minik_es_gender_f1_ters_t0.json").read_text())
    assert acilan == ["16", "b16"] and k["bildirim"]["precision"] == "b16" and "yalin" in k and "b16 ile baştan" in capsys.readouterr().out
    monkeypatch.setattr(o, "puanla", lambda m, P: (_ for _ in ()).throw(o.Tasma("hep")))
    with pytest.raises(o.Tasma):  # 32 bitte de taşıyorsa sessizce geçilmez
        K.main(["--model", "x/minik", *HUCRE[:2], "--kelime", "kor", "--tohum", "1", "--out", str(yer)])


def test_scoring_refuses_numbers_that_are_not_numbers(kur, monkeypatch):  # noqa: F811
    lm, _ = kur
    s = akis.Oturum(lm, akis.Istek("es_gender", yon="ters", kelime="x"))
    monkeypatch.setattr(type(lm), "score_pairs", lambda self, p, c: np.full((len(p), len(c)), np.nan))
    with pytest.raises(o.Tasma, match="duyarlık"):
        o.puanla(lm, s.PY)
