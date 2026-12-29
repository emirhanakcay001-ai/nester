"""Radar: Gram matrisinden yapılan öngörü, açık matris hesabıyla ve minik bir modelde gerçek küçük adımla aynı mı?"""
import importlib.util
from pathlib import Path

import numpy as np
import pytest

spec = importlib.util.spec_from_file_location("radar", Path(__file__).parents[1] / "analysis" / "radar.py")
rd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rd)

LABELS = ["edit", "read:f", "read:a", "read:b", "guard:a:+", "guard:a:-", "guard:b:+", "guard:b:-"]


def _gram(V):
    return V @ V.T


def test_no_guard_is_plain_inner_product():
    V = np.random.default_rng(0).normal(size=(8, 30))
    m = rd.moves(_gram(V), LABELS)
    assert m == pytest.approx({"f": V[1] @ V[0], "a": V[2] @ V[0], "b": V[3] @ V[0]})


@pytest.mark.parametrize("lam", [0.3, 3.0, 1e6])
def test_gram_only_formula_matches_dense_solve(lam):
    """Δθ = (I + μ Σ c cᵀ)⁻¹ e doğrudan hesaplanır; yalnız iç çarpımlarla bulunan sonuç aynı olmalı."""
    V = np.random.default_rng(1).normal(size=(8, 30))
    C = V[4:6]
    mu = lam * 2 / np.trace(C @ C.T)
    step = np.linalg.solve(np.eye(30) + mu * C.T @ C, V[0])
    m = rd.moves(_gram(V), LABELS, "a", lam)
    assert m == pytest.approx({"f": V[1] @ step, "a": V[2] @ step, "b": V[3] @ step}, rel=1e-6)


def test_guard_orthogonal_to_edit_changes_nothing():
    V = np.random.default_rng(2).normal(size=(8, 30))
    V[4:6] -= np.outer(V[4:6] @ V[0], V[0]) / (V[0] @ V[0])  # koruma vektörleri düzeltmeye dik
    assert rd.moves(_gram(V), LABELS, "a", 100.0) == pytest.approx(rd.moves(_gram(V), LABELS))


def test_strong_guard_stops_its_own_form_and_parallel_guard_protects_nothing():
    V = np.random.default_rng(3).normal(size=(8, 30))
    V[2] = V[4] - V[5]  # a'nın okuması tam olarak koruma vektörlerinin farkı
    G, sep = _gram(V), {"f": 1.0, "a": 1.0, "b": 1.0}
    P = rd.predict(G, LABELS, sep, "f", ["a", "b"], lams=(1e9,))["protect"]["1000000000.0"]
    assert P["a"]["a"] == pytest.approx(1.0, abs=1e-5)  # sıkı koruma kendi biçiminin hareketini tümüyle keser
    V[4], V[5] = 2 * V[0], -3 * V[0]  # koruma düzeltmeyle aynı doğrultuda: düzeltme yalnız yavaşlar, oranlar değişmez
    P = rd.predict(_gram(V), LABELS, sep, "f", ["a", "b"], lams=(10.0,))["protect"]["10.0"]
    assert [P["a"]["a"], P["a"]["b"]] == pytest.approx([0.0, 0.0], abs=1e-9)


def test_spread_scale():
    """Kardeş, dokunulanla aynı oranda oynuyorsa tam döner (1); hiç oynamıyorsa değişmez (−1)."""
    V = np.zeros((8, 4))
    V[0], V[1], V[2], V[3] = [1, 0, 0, 0], [2, 0, 0, 0], [4, 1, 0, 0], [0, 1, 0, 0]
    V[4:] = np.eye(4)
    s = rd.predict(_gram(V), LABELS, {"f": 1.0, "a": 2.0, "b": 1.0}, "f", ["a", "b"], lams=())["spread"]
    assert s == pytest.approx({"a": 1.0, "b": -1.0})


@pytest.mark.parametrize("kind", ["gpt2", "qwen3"])
def test_first_order_prediction_matches_a_real_small_step(kind):
    """Ağırlıklar düzeltme yönünde çok küçük bir adım oynatılır; her biçimin sınıf ayrımındaki gerçek değişim ≈ adım × iç çarpım."""
    torch = pytest.importorskip("torch")
    pytest.importorskip("transformers")
    from nester.baselines import target_modules
    from nester.bench import tasks
    from test_model import tiny

    lm = tiny(kind)
    rng = np.random.default_rng(0)
    mk = lambda n: tasks.Split(["".join(rng.choice(list("bcdfghjk"), 3)) + ("a" if i % 2 else "e") for i in range(n)], np.array([bool(i % 2) for i in range(n)]), ("{}", "x {}"))
    forms = (tasks.Form("f0", "p", "q"), tasks.Form("f1", "r", "s"), tasks.Form("f2", "t", "u"))
    t = tasks.Task("toy", "en", forms, mk(24), mk(24), mk(24), mk(24))
    acc, sep0, _ = rd.vectors(lm, t, n=24, batch=8)
    g0 = np.array(rd.gram_cell(lm, t, n=24, batch=8)["gram"])
    gh = np.array(rd.gram_cell(lm, t, n=24, batch=8, half=True)["gram"])
    assert np.allclose(gh, g0, rtol=2e-2, atol=1e-3 * np.abs(g0).max())  # 16 bitte saklamak iç çarpımları bozmuyor
    assert set(acc) == {"edit", "edit_sign", "read:f0", "read:f1", "read:f2", "guard:f1:+", "guard:f1:-", "guard:f2:+", "guard:f2:-"}
    W = [m.weight for _, m in target_modules(lm, "mlp_out")]
    eps = 1e-2 / float(acc["edit"].norm())
    at = 0
    with torch.no_grad():
        for w in W:
            w.add_(eps * acc["edit"][at : at + w.numel()].view_as(w))
            at += w.numel()
    _, sep1, _ = rd.vectors(lm, t, n=24, batch=8)
    pred = np.array([eps * rd.dot(acc[f"read:{f.name}"], acc["edit"]) for f in forms])
    got = np.array([sep1[f.name] - sep0[f.name] for f in forms])
    assert np.abs(pred).max() > 1e-5  # sınama anlamlı: öngörülen değişim yuvarlama düzeyinin üstünde
    assert got == pytest.approx(pred, rel=0.15, abs=2e-6)
    G = rd.gram_cell(lm, t, n=24, batch=8)
    g = np.array(G["gram"])
    assert g.shape == (9, 9) and np.allclose(g, g.T) and np.linalg.eigvalsh(g).min() > -1e-6 * np.abs(g).max()


def test_actual_in_rho_units():
    """ρ birimi: kardeş, dokunulanın yarısı kadar oynadıysa göreli hareket 0,5; koruma bu oranı yarıya indirdiyse korunan pay 0,5."""
    run = lambda rho, j: {"rho": np.array(rho, float), "j": np.array(j, float), "rec": {"edit": {"val_j": [-1.0]}}}
    cell = {"names": ["t", "a", "b"], "ok": np.array([True, True, True]), "info": {"base_j": {"t": 1.0, "a": 1.0, "b": 1.0}},
            "runs": {"lora": {0: run([-3, -1, 1], [-1, -1, 1])},  # t: 4 birim, a: 2 birim, b: 0 birim oynadı
                     "lora:k=16,guard=placebo": {0: run([-3, -1, -1], [-1, -1, -1])},
                     "lora:k=16,guard=a": {0: run([-3, 0, -1], [-1, 0, -1])},  # a'nın hareketi 2'den 1'e indi; b değişmedi
                     "lora:k=16,guard=b": {0: run([-1, 0, 1], [-1, 0, 1])}}}  # dokunulan daha az oynadı (2 birim): oranlar ona göre
    a = rd.actual(cell)
    assert a["rel_move"] == pytest.approx({"a": 0.5, "b": 0.0}) and a["rho_fit"] == pytest.approx(-3)
    assert a["guard_rho"]["a"] == pytest.approx({"a": 0.5, "b": 0.0})
    assert a["guard_rho"]["b"] == pytest.approx({"a": 0.0, "b": 1.0})  # a: 1/2 ÷ 2/4 = aynı oran → korunmadı; b: hiç oynamadı → tam korundu


def test_free_gpu_uses_api_names_that_exist(monkeypatch):
    """Kart temizliği yalnız kart varken çalışır ve PyTorch'ta gerçekten bulunan işlevleri çağırır.

    25.12.2026: yanlış bir işlev adı (reset_peak_stats) yalnız grafik işlemcide çalışan dalda kaldığı için Colab'da ilk hücreden sonra hata verdi.
    """
    torch = pytest.importorskip("torch")
    called = []
    monkeypatch.setattr(torch.cuda, "is_available", lambda: False)
    monkeypatch.setattr(torch.cuda, "empty_cache", lambda: called.append("empty"), raising=True)  # raising=True: ad PyTorch'ta yoksa test düşer
    monkeypatch.setattr(torch.cuda, "reset_peak_memory_stats", lambda: called.append("reset"), raising=True)
    rd.free_gpu()
    assert called == []
    monkeypatch.setattr(torch.cuda, "is_available", lambda: True)
    rd.free_gpu()
    assert called == ["empty", "reset"]
