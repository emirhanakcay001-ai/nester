"""Öngörücü: kapalı biçimdeki aile-dışı hesap doğru mu, aralıklar dürüst mü, tablo ile araç aynı öznitelikleri mi kullanıyor?"""
import numpy as np
import pytest

from nester.tool import ongoru as g


def yapay(n_aile=8, n=14, tohum=0):
    r = np.random.default_rng(tohum)
    X, tur, aile, y = [], [], [], []
    for a in range(n_aile):
        kay = r.normal(0, 0.3)
        for _ in range(n):
            x = r.normal(size=8)
            t = r.choice(["kardes", "dil:benzer", "dil:ilgisiz"])
            X.append(x), tur.append(t), aile.append(f"a{a}")
            y.append({"kardes": 40, "dil:benzer": 12, "dil:ilgisiz": 0}[t] + 8 * x[0] + kay + r.normal(0, 1.5))
    return np.array(X), tur, np.clip(np.array(y), -20, 80), aile, np.full(len(y), 20.0)


def test_closed_form_leave_family_out_equals_refitting():
    X, tur, y, aile, once = yapay()
    o = g.Ongorucu(X, tur, y, aile, once)
    k = g.kok(y)
    for f in ("a0", "a5"):  # aileyi gerçekten çıkarıp süreci yeniden kur: aynı ölçekle aynı sayı
        i = np.array(aile) != f
        z = (k[i] - o.ort) / o.olcek
        T = [t for t, m in zip(tur, i) if m]
        K = g.cekirdek(X[i], T, X[i], T) + g.GURULTU * np.eye(i.sum())
        p = g.cekirdek(X[~i], [t for t, m in zip(tur, i) if not m], X[i], T) @ np.linalg.solve(K, z) * o.olcek + o.ort
        assert np.allclose(p, o.disarida_kok[~i], atol=1e-8)


def test_forecast_beats_the_prior_and_intervals_cover():
    X, tur, y, aile, once = yapay(10, 20, 1)
    o = g.Ongorucu(X, tur, y, aile, once)
    pr = np.array([o.oncelik(t, f) for t, f in zip(tur, aile)])
    assert np.abs(o.disarida - y).mean() < 0.7 * np.abs(pr - y).mean()
    a, u = o.aralik_disarida(0.80)
    assert 0.7 <= np.mean((y >= a) & (y <= u)) <= 0.92
    a95, u95 = o.aralik_disarida(0.95)
    assert (a95 <= a + 1e-9).all() and (u95 >= u - 1e-9).all()


def test_estimate_is_bounded_and_probability_is_monotone():
    X, tur, y, aile, once = yapay()
    o = g.Ongorucu(X, tur, y, aile, once)
    k = o.kestir(X[:6], tur[:6], [2.0] * 6)
    for e in k:
        assert -2.0 <= e.alt95 <= e.alt80 <= e.deger <= e.ust80 <= e.ust95 <= 98.0
        p = [e.olasilik(t) for t in (-5, 0, 5, 20, 60)]
        assert all(a >= b for a, b in zip(p, p[1:])) and 0 <= p[-1] <= p[0] <= 1
    assert g.kare(g.kok([-9.0, 0.0, 4.0])).tolist() == [-9.0, 0.0, 4.0]
    with pytest.raises(ValueError):
        g.Ongorucu(X[:20], tur[:20], y[:20], ["a"] * 10 + ["b"] * 10, once[:20])  # iki aile yetmez


def test_raw_measurements_have_the_documented_meaning():
    r = np.random.default_rng(0)
    y = np.arange(80) % 2 == 0
    B = np.where(y[:, None], 3.0, -3.0) + r.normal(size=(80, 3))
    uye = np.array([False, True, True])
    S = -B  # tam ters dönmüş hâli: doz 2, J −1'e yakın
    m = g.olc(B, y, uye, B, y, -1.0, [(B, B), (S, S)])
    ham = dict(zip(g.HAM, m["ham"]))
    assert ham["yanlis"] == pytest.approx(100 * ((B > 0) != y[:, None])[:, 1:].mean()) and ham["j"] > 0.95
    assert ham["yanlis"] <= ham["kirilgan_yarim"] <= ham["kirilgan_tam"] and 35 < ham["kirilgan_tam"] < 65  # iki sınıf üst üste: yazı tura
    e0, e1 = (dict(zip(g.ERKEN, e)) for e in m["erken"])
    assert e0["pay"] == pytest.approx(0, abs=1e-9) and e0["d_doz"] == pytest.approx(0, abs=1e-9)
    assert e1["pay"] == pytest.approx(2, abs=1e-6) and e1["d_doz"] == pytest.approx(2, abs=1e-6) and e1["d_j"] < -0.9 and e1["yanlis"] > 95
    assert g.oznitelik(m["ham"]).shape == (1, 8) and g.oznitelik(m["ham"], [m["erken"]]).shape == (1, 8 + 2 * 4 + 1)


def test_shipped_table_is_complete_and_usable():
    t = g.Tablo.oku()
    assert len(t) > 1500 and t.bilgi["prova"] == list(g.PROVA) and t.bilgi["ham"] == list(g.HAM) and t.bilgi["erken"] == list(g.ERKEN)
    assert t.s["ham"].shape[1] == len(g.HAM) and t.s["erken"].shape[1:] == (len(g.PROVA), len(g.ERKEN))
    assert all(np.isfinite(t.s[k]).all() for k in ("ham", "erken", "once", "son", "enkotu"))
    for yon in ("ters", "onar"):
        for d in g.DUZEYLER:
            for h in g.HEDEFLER:
                o = t.ongorucu(d, h, yon)
                assert np.isfinite(o.disarida).all() and o.k95 > o.k80 > 0
    # Projenin iddiası: prova öngörüsü, modele bakmayan ortalamadan daha isabetli (aile dışarıda)
    o = t.ongorucu("prova", "son", "ters")
    pr = np.array([o.oncelik(a, f) for a, f in zip(o.tur, o.aile)])
    assert np.abs(o.disarida - o.y).mean() < 0.75 * np.abs(pr - o.y).mean()
    with pytest.raises(ValueError):
        t.ongorucu("prova", "orta")


def test_table_round_trip(tmp_path):
    t = g.Tablo.oku().sec(np.arange(5))
    t.yaz(tmp_path / "t.npz")
    u = g.Tablo.oku(tmp_path / "t.npz")
    assert len(u) == 5 and all(np.array_equal(t.s[k], u.s[k]) for k in t.s) and u.bilgi == t.bilgi
