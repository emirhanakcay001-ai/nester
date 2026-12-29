"""Aracın ölçüm katmanı: gruplar ve özetler, kilitli deneyin kodundakilerle aynı mı?"""
import importlib.util
from pathlib import Path

import numpy as np
import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("transformers")

from nester.arac import olcum as o  # noqa: E402
from nester.bench import tasks  # noqa: E402
from test_bench import toy  # noqa: E402, F401

ROOT = Path(__file__).parents[1]


def _mod(yol):
    s = importlib.util.spec_from_file_location(Path(yol).stem + "_arac", ROOT / yol)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def test_lists_match_the_locked_sources():
    k3, doz = _mod("experiments/k3_harita.py"), _mod("analysis/doz.py")
    assert o.ILGISIZ == k3.CONTROLS
    assert o.TUR == {k: v for k, v in doz.KIND.items() if k != "en_sentiment"} and o.DIL == {k: v for k, v in doz.LANG.items() if k != "en_sentiment"}
    for kural in o.KURALLAR:
        for ad in ("kardes", "havuz", "gercek", "dil:tr_harmony", "dil:es_number", "denetim:hu_harmony", "gercek:en_number", "dil:es_gender"):
            assert o.grup_turu(ad, kural) == doz.group_of(ad, kural)
    assert o.grup_turu("istisna-es_gender", "es_number") == "ayni-dil-istisna:ilgisiz" and o.grup_turu("istisna", "tr_harmony") == "istisna"


def test_summary_matches_the_locked_analysis():
    doz = _mod("analysis/doz.py")
    r = np.random.default_rng(0)
    y = np.arange(60) % 2 == 0
    B = r.normal(size=(60, 4)) + np.where(y[:, None], 2.0, -2.0)
    S = B * 0.3 + r.normal(size=(60, 4))
    rec = {"panels": {"kardes": {"pairs": list("abcd"), "kind": ["uye"] * 4, "y": y.astype(int).tolist()}}, "direction": -1.0, "steps": [1], "seeds": {}}
    c = doz.Cell(rec, {"base|kardes": B})
    g = c.group_stats({"kardes": S})["kardes"]
    s = o.ozet(S, B, y, o.uyeler("kardes", 4), -1.0)
    for a, b in (("wrong", "yanlis"), ("wrong_base", "yanlis_once"), ("j", "j"), ("j_base", "j_once"), ("received", "doz"), ("drift", "kayma")):
        assert g[a] == pytest.approx(s[b], abs=1e-9)
    assert o.dokunulan(S, B, y, -1.0)["doz"] == pytest.approx(c.dose({"kardes": S}), abs=1e-9)
    assert o.uyeler("kardes", 3).tolist() == [False, True, True] and o.uyeler("dil:x", 2).all()


def test_grouped_scoring_equals_one_by_one(toy):
    lm, t = toy
    dz = _mod("experiments/k7_doz.py")
    p = t.test.prompts(t.fit)
    P = {"a": {"prompts": p, "pairs": [(f.name, f.one, f.zero) for f in t.forms]}, "b": {"prompts": p, "pairs": [("x", "p", "s")]}, "c": {"prompts": t.val.prompts(t.fit), "pairs": [("x", "p", "s")]}}
    a, b = o.puanla(lm, P), dz.score_all(lm, P)
    assert all(np.array_equal(a[k], b[k]) for k in P) and a["a"].shape == (len(p), 4)


class _Harf:
    """Ekleri ayrı, geri kalan her şeyi tek parça sayan sahte belirteçleyici (görev kurmaya yeter)."""

    EK = ("ların", "lerin", "lara", "lere", "lar", "ler", "dan", "den", "la", "le", "ca", "ce", "da", "de")

    def encode_continuation(self, s):
        for e in self.EK:
            if s.endswith(e) and s != e:
                return [hash(s[: -len(e)]), hash(e)]
        return [hash(s)]


def test_probe_and_test_words_never_overlap():
    lm = _Harf()
    g = o.gorev_yukle(lm, "es_gender", "deneme", "low", 80)
    assert g.forms[0].name == "low"
    b = o.bakilan_yukle(lm, ["es_number", "en_number"], "deneme", n_koruma=16, n_yoklama=24, n_sinama=40)
    A, S = o.paneller(lm, g, b, "yoklama"), o.paneller(lm, g, b, "sinama")
    assert {"kardes", "gercek", "istisna", "dil:es_number", "dil:en_number", "gercek:en_number", "istisna-en_number"} <= set(S)
    for n in S:
        assert not set(A[n]["prompts"]) & set(S[n]["prompts"]), n
        assert S[n]["y"].any() and not S[n]["y"].all(), n
    kelime = lambda sp: set(sp.items)
    t = b["es_number"]
    assert not (kelime(t.guard) & kelime(t.test)) and not (kelime(t.guard) & kelime(t.val)) and not (kelime(t.val) & kelime(t.test))
    assert S["istisna"]["istisna"].all()  # İspanyolca istisnalarda iki sınıf da var: düzenli kelime eklenmez
    tr = o.gorev_yukle(lm, "tr_harmony", "deneme", "", 40)
    P = o.paneller(lm, tr, {}, "sinama")["istisna"]
    assert P["istisna"].any() and not P["istisna"].all() and (P["y"][P["istisna"]] == False).all()  # noqa: E712 — saat-ler: ek ince; yanlarına düzenli kalın kelimeler
    with pytest.raises(ValueError):
        o.gorev_yukle(lm, "es_gender", "deneme", "yok", 40)
    with pytest.raises(ValueError):
        o.paneller(lm, g, b, "egitim")


def test_exception_error_counts_only_exceptions():
    y = np.array([True, True, False, False])
    S = np.array([[-1.0], [1.0], [1.0], [-1.0]])
    assert o.istisna_yanlisi(S, y, np.array([True, False, False, True])) == 50.0
    assert o.istisna_yanlisi(S, y, np.zeros(4, bool)) is None
    assert isinstance(tasks.TASKS, tuple)
