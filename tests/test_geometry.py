"""docs/05_MATEMATIK.md içindeki önermelerin sayısal denetimi."""
import numpy as np
import pytest

from nester import geometry as g


def _setup(d=6, seed=0):
    rng = np.random.default_rng(seed)
    B = rng.normal(size=(d, d))
    sigma = B @ B.T + 0.5 * np.eye(d)
    mu0, mu1 = rng.normal(size=d), rng.normal(size=d)
    delta = mu1 - mu0
    a = np.linalg.solve(sigma, delta)
    st = g.ClassStats(delta=delta, mid=(mu0 + mu1) / 2, w=a / (delta @ a), maha2=float(delta @ a))
    return rng, sigma, mu0, mu1, st


def test_oblique_mirror_swaps_means_keeps_covariance_and_is_an_involution():
    _, sigma, mu0, mu1, st = _setup()
    t = g.mirror(st)
    A = t.matrix()
    assert np.allclose(t.apply(mu1[None])[0], mu0)
    assert np.allclose(t.apply(mu0[None])[0], mu1)
    assert np.allclose(A @ sigma @ A.T, sigma)
    assert np.allclose(A @ A, np.eye(len(mu0)))


def test_rank1_swap_is_unique():
    """Ortalamaları değiştiren rütbe-1 dönüşümlerden yalnızca w = Σ⁻¹δ/(δᵀΣ⁻¹δ) kovaryansı korur."""
    rng, sigma, _, _, st = _setup(seed=3)
    for _ in range(5):
        w_bad = st.w + 0.2 * rng.normal(size=len(st.w))
        w_bad = w_bad / (w_bad @ st.delta)  # ortalamaları yine değiştirir
        A = np.eye(len(st.w)) - 2 * np.outer(st.delta, w_bad)
        assert np.allclose(A @ st.delta, -st.delta)
        assert not np.allclose(A @ sigma @ A.T, sigma, atol=1e-6)


def test_estimated_mirror_on_samples():
    rng, sigma, mu0, mu1, _ = _setup(d=4, seed=1)
    n = 40_000
    L = np.linalg.cholesky(sigma)
    X0 = mu0 + rng.normal(size=(n, 4)) @ L.T
    X1 = mu1 + rng.normal(size=(n, 4)) @ L.T
    X = np.concatenate([X1, X0])
    y = np.concatenate([np.ones(n, bool), np.zeros(n, bool)])
    t = g.mirror(g.class_stats(X, y, gamma=0.0))
    Z = t.apply(X1)  # sınıf 1 örnekleri sınıf 0 gibi dağılmalı
    assert np.allclose(Z.mean(0), mu0, atol=0.06)
    assert np.allclose(np.cov(Z.T), sigma, atol=0.25)


def test_gamma_one_is_a_plain_householder_reflection():
    rng = np.random.default_rng(2)
    X = rng.normal(size=(500, 5)) * np.array([1, 2, 3, 4, 5.0])
    y = rng.random(500) < 0.5
    X[y] += 1.5
    st = g.class_stats(X, y, gamma=1.0)
    A = g.mirror(st).matrix()
    assert np.allclose(A.T @ A, np.eye(5))
    assert np.allclose(st.w / np.linalg.norm(st.w), st.delta / np.linalg.norm(st.delta))
    with pytest.raises(ValueError):
        g.class_stats(X, np.ones(500, bool))
    with pytest.raises(ValueError):
        g.shrunk_covariance(X, y, 1.5)


def test_cascade_correction_limits_and_target():
    _, _, _, _, st0 = _setup(seed=4)
    same = g.cascade_correction(st0, st0)
    assert np.allclose(same.u, g.mirror(st0).u) and np.allclose(same.c, 0)
    done = g.ClassStats(delta=-st0.delta, mid=st0.mid, w=-st0.w, maha2=st0.maha2)
    none = g.cascade_correction(st0, done)
    assert np.allclose(none.u, 0) and np.allclose(none.c, 0)
    rng = np.random.default_rng(5)
    d_now, m_now = rng.normal(size=6), rng.normal(size=6)
    w_now = rng.normal(size=6)
    w_now = w_now / (w_now @ d_now)
    now = g.ClassStats(delta=d_now, mid=m_now, w=w_now, maha2=1.0)
    t = g.cascade_correction(st0, now)
    assert np.allclose(t.apply((m_now + d_now / 2)[None])[0], st0.mid - st0.delta / 2)  # sınıf 1 → eski sınıf 0
    assert np.allclose(t.apply((m_now - d_now / 2)[None])[0], st0.mid + st0.delta / 2)  # sınıf 0 → eski sınıf 1


def test_fold_into_head_is_exact():
    rng, _, _, _, st = _setup(seed=6)
    t = g.AffineRank1(u=g.mirror(st).u, w=st.w, m=st.mid, c=rng.normal(size=6))
    W, b, X = rng.normal(size=(11, 6)), rng.normal(size=11), rng.normal(size=(50, 6))
    W2, b2 = g.fold_into_head(W, b, t)
    assert np.allclose(t.apply(X) @ W.T + b, X @ W2.T + b2)
    W3, b3 = g.fold_into_head(W, None, t)
    assert np.allclose(t.apply(X) @ W.T, X @ W3.T + b3)
    assert np.linalg.matrix_rank(W2 - W) == 1


def test_ridge_functional_and_rank1_update():
    rng, _, _, _, st = _setup(seed=7)
    H = rng.normal(size=(400, 12))
    q_true, q0_true = rng.normal(size=12), 0.7
    s = H @ q_true + q0_true
    q, q0, r2 = g.ridge_functional(H, s, lam_rel=1e-9)
    assert r2 > 0.999999 and np.allclose(q, q_true, atol=1e-4) and abs(q0 - q0_true) < 1e-4
    q_w, _, r2_w = g.ridge_functional(H, s, weights=rng.uniform(0.5, 2, size=400), lam_rel=1e-9)
    assert r2_w > 0.999999 and np.allclose(q_w, q_true, atol=1e-4)
    t = g.mirror(st)
    dW, db = g.rank1_mlp_update(q, q0, t)
    assert dW.shape == (12, 6) and np.linalg.matrix_rank(dW) == 1
    assert np.allclose(H @ dW + db, np.multiply.outer(H @ q + q0, t.u) + t.c)


def test_guard_term_reduces_reading_of_ordinary_text():
    rng, _, _, _, _ = _setup(seed=8)
    X = rng.normal(size=(600, 6))
    y = rng.random(600) < 0.5
    X[y] += np.array([1.0, 1.0, 0, 0, 0, 0])
    Z = rng.normal(size=(500, 6)) * np.array([5.0, 0.1, 1, 1, 1, 1])  # sıradan metin 1. yönde çok saçılıyor
    a, b = g.class_stats(X, y, 0.3), g.class_stats(X, y, 0.3, Z, 1.0)
    read = lambda st: np.mean(((Z - st.mid) @ st.w) ** 2)
    assert read(b) < 0.5 * read(a)
    for st in (a, b):  # ortalamalar her iki durumda da yer değiştirir
        assert np.allclose(g.mirror(st).apply(X[y].mean(0)[None])[0], X[~y].mean(0))


def test_erase_is_half_a_mirror_and_random_mirror_has_the_same_size():
    rng, _, mu0, mu1, st = _setup(seed=9)
    e = g.erase(st)
    assert np.allclose(e.apply(mu1[None])[0], st.mid) and np.allclose(e.apply(mu0[None])[0], st.mid)
    r = g.random_mirror(st, rng)
    assert np.isclose(np.linalg.norm(r.u), np.linalg.norm(g.mirror(st).u)) and np.allclose(r.matrix() @ r.matrix(), np.eye(6))
