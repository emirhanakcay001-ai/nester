"""İstatistik işlevleri: bilinen değerlerle karşılaştırma."""
import math

import pytest

from nester import stats as s


def test_clopper_pearson_known_values():
    lo, hi = s.clopper_pearson(0, 24)
    assert lo == 0.0 and hi == pytest.approx(1 - 0.025 ** (1 / 24), abs=1e-9)
    lo, hi = s.clopper_pearson(24, 24)
    assert hi == 1.0 and lo == pytest.approx(0.025 ** (1 / 24), abs=1e-9)
    lo, hi = s.clopper_pearson(12, 24)
    assert lo < 0.5 < hi and lo == pytest.approx(1 - hi, abs=1e-9)
    with pytest.raises(ValueError):
        s.clopper_pearson(5, 4)


def test_wilson_known_value():
    lo, hi = s.wilson(50, 100)
    assert lo == pytest.approx(0.4038, abs=5e-4) and hi == pytest.approx(0.5962, abs=5e-4)


def test_mcnemar_exact():
    assert s.mcnemar_exact(0, 5) == pytest.approx(0.0625)
    assert s.mcnemar_exact(5, 0) == pytest.approx(0.0625)
    assert s.mcnemar_exact(3, 3) == 1.0
    assert s.mcnemar_exact(0, 0) == 1.0


def test_holm():
    assert s.holm([0.01, 0.04, 0.03]) == pytest.approx([0.03, 0.06, 0.06])
    assert s.holm([0.5]) == [0.5]
    assert s.holm([]) == []


def test_effect_size_and_noninferiority():
    assert s.cohens_h(0.5, 0.5) == 0.0
    assert s.cohens_h(1.0, 0.0) == pytest.approx(math.pi)
    assert s.noninferiority_p(24, 24, 0.9) == pytest.approx(0.9**24)
    assert s.noninferiority_p(0, 24, 0.9) == pytest.approx(1.0)


def test_cluster_bootstrap():
    hits = [True] * 30
    clusters = [f"k{i // 3}" for i in range(30)]
    assert s.cluster_bootstrap_rate(hits, clusters, b"x", n_boot=200) == (1.0, 1.0, 1.0)
    hits = [(i // 10) % 2 == 0 for i in range(200)]  # küme içinde tam bağımlı: 20 kümenin yarısı 1, yarısı 0
    clusters = [f"k{i // 10}" for i in range(200)]
    rate, lo, hi = s.cluster_bootstrap_rate(hits, clusters, b"tohum", n_boot=1000)
    assert rate == 0.5 and lo < 0.5 < hi
    assert hi - lo > 0.25  # bağımsız 200 gözlemin aralığından (≈ 0,14) belirgin biçimde geniş
    assert (rate, lo, hi) == s.cluster_bootstrap_rate(hits, clusters, b"tohum", n_boot=1000)


def test_separation_ratio_known_cases_and_coverage():
    import numpy as np

    rng = np.random.default_rng(0)
    y = np.arange(400) < 200
    s0 = np.where(y, 2.0, -2.0)[:, None] + rng.normal(size=(400, 3))
    assert np.allclose(s.separation_ratio(s0, s0, y), 1) and np.allclose(s.separation_ratio(-s0, s0, y), -1)
    assert np.allclose(s.separation_ratio(-s0 + 5, s0, y), -1)  # bir eke doğru genel kayma ρ'yu değiştirmez
    assert np.allclose(s.separation_ratio(0 * s0 + 3, s0, y), 0)  # hep aynı eki söyleyen model: kural silinmiş
    hit = 0
    for k in range(120):  # gerçek ρ = −0,5 iken %95 aralık yaklaşık %95 kapsamalı
        r = np.random.default_rng(k)
        a = np.where(y, 2.0, -2.0)[:, None] + r.normal(size=(400, 1))
        b = np.where(y, -1.0, 1.0)[:, None] + r.normal(size=(400, 1))
        _, lo, hi = s.separation_ratio_ci(b, a, y, n_boot=400, seed=k)
        hit += bool(lo[0] <= -0.5 <= hi[0])
    assert 0.88 <= hit / 120 <= 1.0
