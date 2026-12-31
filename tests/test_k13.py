"""K13 çözümlemesi: yapay kayıtlarda bilinen sonuçlar geri okunuyor mu? (koruma, kapsam, onarım, istisna, öngörü tablosu, biçim seçimi, görseller)"""
import importlib.util
import json
import zlib
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).parents[1]


def mod(ad):
    s = importlib.util.spec_from_file_location(ad + "_t", ROOT / "analysis" / f"{ad}.py")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


ST = (10, 20, 80, 160)
KU, ON, OZ, OG, SE = (mod(x) for x in ("k13_koruma", "k13_onarim", "k13_ozet", "k13_ongoru", "k13_secim"))


def kayit(klasor, model, yon="ters", tarif="yalin", kural="en_number", bicim="be_present", kardes=2.0, baska=1.0, dok=2.0, ayrim=8.0, hata=0.0, tohumlar=(0, 1), istisna=0.0, korunan=None, once=1.0):
    """Doz birimiyle yönetilen kayıt: grup g'nin puanları son adımda (1 − g) katına iner (ters) ya da ``hata`` kadar kaymış eşik düzelir (onar)."""
    r = np.random.default_rng(zlib.crc32(f"{model}|{kural}|{bicim}".encode()))
    y = np.arange(120) % 2 == 0
    P = {"kardes": 4, "dil:es_number": 3, "gercek": 4, "istisna": 4} | ({"korunan-istisna": 4} if korunan is not None else {})
    n = {"kardes": 120, "dil:es_number": 120, "gercek": 24, "istisna": 12, "korunan-istisna": 12}
    Y = {g: y[: n[g]] for g in P}
    kay = {g: (hata if yon == "onar" and g in ("kardes", "gercek") else 0.0) for g in P}  # onarımda: bir sınıfa eğilim (yanlış cevapların kaynağı)
    B = {g: np.where(Y[g][:, None], ayrim / 2, -ayrim / 2) + r.normal(0, 1.5, (n[g], c)) + kay[g] for g, c in P.items()}
    Z = {f"base|{g}": v.astype(np.float32) for g, v in B.items()}
    hedef = {"kardes": kardes, "dil:es_number": baska, "gercek": kardes / 2, "istisna": istisna, "korunan-istisna": korunan or 0.0}
    for s in tohumlar:
        for t in ST:
            f = min(1.0, t / 80)
            for g in P:
                k = hedef[g] * f * (once if t < 80 else 1.0)
                S = B[g] * (1 - k) if yon == "ters" else B[g] - kay[g] * k
                if g == "kardes":
                    S = S.copy()
                    S[:, 0] = B[g][:, 0] * (1 - dok * f) if yon == "ters" else B[g][:, 0] - kay[g] * f
                if g in ("istisna", "korunan-istisna") and yon == "onar":
                    S = B[g] * (1 - 2 * k)
                Z[f"s{s}|t{t}|{g}"] = S.astype(np.float32)
    rec = {"model": f"x/{model}", "task": kural, "yon": yon, "dokun": bicim, "direction": 1.0 if yon == "onar" else -1.0, "steps": list(ST), "tarif": {"ad": tarif}, "koru": [], "manifest": {}, "seeds": {str(s): {"text": {str(t): {"own": {"free": 0.1 * t / 160}} for t in ST}, "seconds_total": 1.0} for s in tohumlar},
           "panels": {g: {"pairs": [bicim] + [f"b{i}" for i in range(1, c)] if g != "dil:es_number" else [f"e{i}" for i in range(c)], "kind": ["uye"] * c, "n": n[g], "y": Y[g].astype(int).tolist()} | ({"istisna": [1] * n[g]} if "istisna" in g else {}) for g, c in P.items()}}
    p = klasor / {"yalin": "plain", "tek4z": "single4z"}.get(tarif, tarif) / f"{model}_{kural}_{yon}_{bicim}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(rec))
    np.savez_compressed(p.with_suffix(".npz"), **Z)
    return p


def test_cell_summary_reads_back_the_built_in_effect(tmp_path):
    h = KU.hucre(kayit(tmp_path, "gpt2", kardes=2.0, baska=0.0))
    assert h["gruplar"]["kardes"]["yol"][-1] > 95 and abs(h["gruplar"]["dil:es_number"]["yol"][-1]) < 1e-6 and h["dokunulan_j"][160] < -0.95
    assert KU.zararli(h) == ["dil:es_number"] and h["kl_son"] == pytest.approx(0.1) and h["tohum"] == 2


def test_summary_pairs_recipes_and_separates_seen_from_unseen_exceptions(tmp_path):
    for m in ("gpt2", "SmolLM2-360M", "mGPT"):
        kayit(tmp_path / "k13_protection2", m, baska=2.0)
        kayit(tmp_path / "k13_protection2", m, tarif=OZ.SECILEN, baska=0.1)
        kayit(tmp_path / "k13_scope", m, tarif=OZ.SECILEN, kardes=0.1, baska=0.0)
        o = dict(kural="es_gender", bicim="low", hata=4.0, kardes=1.0, baska=0.0)
        kayit(tmp_path / "k13_exceptions2", m, "onar", **o, istisna=0.3, korunan=0.3)
        kayit(tmp_path / "k13_exceptions2", m, "onar", OZ.SECILEN, **o, istisna=0.6, korunan=0.0)
        kayit(tmp_path / "k13_repair_rule", m, "onar", OZ.SECILEN, **o, istisna=0.3)
    kayit(tmp_path / "k13_protection2", "Qwen3-0.6B-Base", baska=2.0)  # eşi olmayan hücre karşılaştırmaya girmez
    _, k = OZ.koruma(tmp_path)
    assert k["en_yalin"]["hucre"] == 3 and k["en_yalin"]["aile"] == 3 and k["en_yalin"]["ort"] > 90 and abs(k["en_koruma"]["ort"]) < 2
    _, d = OZ.kapsam(tmp_path)
    assert d["yalin"]["ort"] > 90 and abs(d["dar"]["ort"]) < 2 and d["j"]["ort"] < -0.95
    _, o = OZ.onarim(tmp_path)
    y, z, li = o["yalin|korumali"], o["korumali|korumali"], o["liste|liste"]
    assert y["giderilen"]["ort"] > 0.9 and y["kardes"]["ort"] < -20 and z["kardes"]["ort"] < -20
    assert li["korunan"]["ort"] == pytest.approx(0, abs=1e-6) and li["istisna"]["ort"] > z["istisna"]["ort"]
    _, s = OZ.liste_etkisi(tmp_path)
    assert len(s) == 6 and all(x["var"] > x["yok"] == pytest.approx(x["yalin"]) for x in s)  # 3 model × 2 tohum: listeyi korumak ötekileri bozdu
    import sys

    sys.argv = ["x", str(tmp_path)]
    OZ.main()
    m = (tmp_path / "k13_ozet.md").read_text()
    assert "İstisna listesini korumak" in m and "Kapsam" in m and json.loads((tmp_path / "k13_ozet.json").read_text())["liste"]


def test_repair_page_and_interval(tmp_path, capsys):
    for m in ("gpt2", "SmolLM2-360M"):
        kayit(tmp_path / "yalin_kok", m, "onar", kural="es_gender", bicim="low", hata=4.0, kardes=1.0, baska=0.0, istisna=0.6)
    ON.main([str(tmp_path / "yalin_kok" / "plain"), "--yaz"])
    m = (tmp_path / "yalin_kok" / "onarim.md").read_text()
    assert "Öteki biçimlerde giderilen hata oranı" in m and "İstisna kelimelerde" in m and "2 hücre, 2 aile" in m and "gpt2" in capsys.readouterr().out
    o, a, u = ON.ozyukleme([1.0, 1.0, 5.0], ["a", "a", "b"])
    assert o == 3.0 and a == 1.0 and u == 5.0  # önce aile içi ortalama: iki hücreli aile iki kez sayılmaz


def test_table_rows_use_disjoint_sentences_and_skip_what_the_model_does_not_know(tmp_path):
    p = kayit(tmp_path, "gpt2", kardes=2.0, baska=1.0)
    L = OG.satirlar(p)
    assert {x["grup"] for x in L} == {"kardes", "dil:es_number", "gercek", "istisna"} and {x["tohum"] for x in L} == {0, 1}
    k = next(x for x in L if x["grup"] == "kardes")
    assert k["son"] > 95 and len(k["ham"]) == 8 and np.array(k["erken"]).shape == (2, 5) and k["tur"] == "kardes" and k["aile"] == "gpt2"
    y = np.arange(100) % 3 == 0
    a, b = OG.bol(y, "x")
    assert not set(a) & set(b) and len(a) + len(b) == 100 and y[a].sum() == 17 and (~y[a]).sum() == 33 and y[b].any()  # az olan sınıfın yarısı ayrılır
    assert OG.satirlar(kayit(tmp_path, "mGPT", ayrim=0.2)) == []  # model bu biçimi bilmiyor
    assert OG.en_kotu(np.array([[0.0, 9.0, 1.0], [0.0, 1.0, 8.0], [0.0, 2.0, 7.0]])).tolist() == [1.0, 1.0, 2.0]  # adımı öteki tohumlar seçer


def test_forecast_reports_are_written_from_the_shipped_table(tmp_path):
    OG.main(["sina", "--yaz", "--out", str(tmp_path)])
    S = json.loads((tmp_path / "sina.json").read_text())
    s = next(x for x in S if (x["yon"], x["hedef"], x["duzey"]) == ("ters", "son", "prova"))
    assert s["hata"] < 0.75 * s["oncelik"] and s["fark"][1] > 0 and 0.7 < s["kapsama80"] < 0.92 and s["zarar_yakalanan"] > 0.85
    assert "Zarar uyarısı" in (tmp_path / "sina.md").read_text()
    T = json.loads((tmp_path / "tohum.json").read_text())
    assert all(x["yari"][0] > x["yari"][1] > x["yari"][2] > 0 and x["tohum"] < x["aile"] for x in T) and T[0]["yari"][0] < 1.05 * T[0]["yari"][2]  # tohum eklemek aralığı neredeyse daraltmıyor


def test_choosing_the_form_reports_regret(tmp_path, monkeypatch):
    monkeypatch.setattr(SE, "KOK", tmp_path)
    for b, k in (("low", 1.0), ("new", 0.5), ("good", 0.2)):
        kayit(tmp_path, "gpt2-small-spanish", "onar", kural="es_gender", bicim=b, hata=4.0, kardes=k, baska=0.0)
    SE.main(["--yaz"])
    r = json.loads((tmp_path / "secim.json").read_text())
    assert len(r) == 1 and r[0]["bicim"] == 3 and 0 <= r[0]["pismanlik"] and r[0]["rastgele"] > 0
    once, son, kendi = SE.kalan(tmp_path / "plain" / "gpt2-small-spanish_es_gender_onar_low.json")
    assert once > 20 and son < 5 and kendi > 20 and r[0]["en_yanlis"] >= 0 and r[0]["yayilma"] >= r[0]["rastgele"]
    m = (tmp_path / "secim.md").read_text()
    assert "Kural hangi biçimden öğretilirse öğretilsin düzeldi" in m and "En çok yanlış yapılanı seçmenin pişmanlığı" in m


def test_figures_are_drawn_in_both_languages(tmp_path):
    F = mod("fig_k13")
    for m in ("gpt2", "mGPT"):
        kayit(tmp_path / "ko", m, baska=2.0)
        kayit(tmp_path / "ko", m, tarif="tek4z", baska=0.1)
        kayit(tmp_path / "on", m, "onar", kural="es_gender", bicim="low", hata=4.0, kardes=1.0, baska=0.0, istisna=0.6)
    for dil in ("en", "tr"):
        F.main([str(tmp_path / "g"), "--dil", dil, "--koruma", str(tmp_path / "ko"), "--onarim", str(tmp_path / "on"), "--tarif", "tek4z"])
    assert sorted(p.name for p in (tmp_path / "g").iterdir()) == ["koruma.png", "koruma_tr.png", "onarim.png", "onarim_tr.png", "ongoru.png", "ongoru_tr.png"]
    assert all(p.stat().st_size > 20_000 for p in (tmp_path / "g").iterdir())
