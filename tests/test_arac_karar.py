"""Hüküm betiği: kurallar yazıldığı gibi mi işliyor, tohum ve grup sayısı sahte kesinlik üretiyor mu, eksik veri "ölçülemedi" oluyor mu?"""
import importlib.util
from pathlib import Path

import numpy as np
import pytest

pytest.importorskip("scipy")
spec = importlib.util.spec_from_file_location("arac_karar", Path(__file__).parents[1] / "analysis" / "arac_karar.py")
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)


def kayit(model, yon="ters", tohum=0, gercek=40.0, prova=38.0, sifir=30.0, oncelik=10.0, arac=2.0, baska=20.0, korunan=("es_number",), joule=100.0, once=5.0, dok=None):
    """Tek hücrelik yapay kayıt: aynı kuralın öteki biçimleri ("kardes") ve bilinen bir başka kural."""
    g = lambda d: {"deger": d, "alt80": d - 5, "ust80": d + 5, "alt95": d - 15, "ust95": d + 15, "oncelik": oncelik, "p_zarar": 0.5}  # noqa: E731
    o = lambda d: {"yanlis_once": once, "yanlis": once + d}  # noqa: E731
    k_g, b_g = (gercek, baska) if yon == "ters" else (-gercek / 10, 0.0)
    og = lambda a: {"gruplar": {"kardes": {"son": g(a)}, "dil:es_number": {"son": g(baska if yon == "ters" else 0.0)}, "dil:tr_harmony": {"son": g(0)}, "istisna": {"son": g(0)}}}  # noqa: E731
    d = dok or ({"j_once": 0.95, "yanlis_once": 3.0, "yanlis": 97.0} if yon == "ters" else {"j_once": 0.6, "yanlis_once": 40.0, "yanlis": 2.0})
    ev = {a: {"joule": None if joule is None else joule * c, "saniye": 1.0} for a, c in (("yoklama_ozgun", 0.2), ("hesap_sifir", 0.0), ("metin_hazirlik", 0.1), ("prova_egitim", 1.0), ("prova_olcum", 0.4), ("hesap_prova", 0.0), ("yalin_metin_hazirlik", 0.1), ("yalin_egitim", 8.0), ("sinama_ozgun", 0.4), ("yalin_sinama", 0.4))}
    return {"model": f"x/{model}", "istek": {"kural": "en_number", "bicim": "be_present", "yon": yon, "kapsam": "kural", "tohum": tohum}, "karar": {"risk": {"es_number": {}}, "korunan": list(korunan)},
            "ongoru": {"prova": og(prova if yon == "ters" else -3.0), "sifir": og(sifir if yon == "ters" else -3.0)}, "sonuc": {"gruplar": {"dokunulan": d, "kardes": o(k_g), "dil:es_number": o(arac if yon == "ters" else 0.0), "dil:tr_harmony": o(50.0), "istisna": o(3.0) | {"istisna_yanlis_once": 10.0, "istisna_yanlis": 14.0}}, "metin_kl": {"free": 0.01}},
            "duzeltme": {"son_adim": 100}, "yalin": {"metin_kl": {"free": 0.02}, "yol": {"80": {}, "160": {"dokunulan": d, "kardes": o(k_g), "dil:es_number": o(b_g), "dil:tr_harmony": o(50.0), "istisna": o(3.0) | {"istisna_yanlis_once": 10.0, "istisna_yanlis": 16.0}}}}, "enerji": {"tek_basina": True, "evreler": ev}}


def dar(i, t, arac=6.0):
    """Yalnız biçim kapsamı: aynı yalın düzeltme, öteki biçimleri koruyan araç."""
    r = kayit(f"m{i}", tohum=t)
    r["istek"]["kapsam"] = "bicim"
    r["sonuc"]["gruplar"]["kardes"]["yanlis"] = 5.0 + arac
    del r["enerji"]["evreler"]["yalin_egitim"]
    return r


def takim(n=6, **kw):
    r = np.random.default_rng(0)
    R = []
    for i in range(n):
        for t in (0, 1):
            R.append(kayit(f"m{i}", tohum=t, gercek=40 + r.normal(0, 2), **kw))
            R.append(kayit(f"m{i}", yon="onar", tohum=t, once=20.0, gercek=100 + r.normal(0, 3)))
            R.append(dar(i, t))
    return R


def test_clear_success_is_confirmed_and_text_says_so():
    h = K.hukumler(takim())
    assert [h[a]["hukum"] for a in ("A1", "A2", "A4", "A5", "A6", "A7", "A8")] == ["doğrulandı"] * 7
    assert h["A1"]["oncelik_hatasi"] > h["A1"]["hata"] and h["A5"]["yalin_zarar"] == pytest.approx(20) and h["A5"]["arac_zarar"] == pytest.approx(2)
    assert h["A7"]["prova_orani"][0] == pytest.approx(1.7 / 8.9) and h["kapsam"]["gecerli"] == 36
    b = h["betimleyici"]
    assert b["istisna_yalin"][0] == pytest.approx(6) and b["istisna_arac"][0] == pytest.approx(4) and b["durma_adimi"] == {"ters": 100.0, "onar": 100.0} and b["korunmayan_grup"] == 0
    m = K.md(h)
    assert "Hükme girmeyen ölçüler" in m
    assert m.count("**doğrulandı**") >= 6 and "yapay" not in m.lower()


def test_primary_hypotheses_are_corrected_together():
    """Tek başına sınırda kalan bir birincil sonuç, üçü birlikte düzeltilince "doğrulandı" sayılmaz."""
    farklar = {"a": 4.0, "b": 9.0, "c": 0.5, "d": 6.0, "e": 0.2, "f": 5.0}
    p = K.p_degeri(farklar)
    assert 0.0167 < p < 0.05 and K.hukum(farklar)[0] == "doğrulandı"
    R = [kayit(a, gercek=40.0, prova=40.0, oncelik=40.0 - d, baska=20.0, korunan=()) for a, d in farklar.items()]
    for r in R:
        r["ongoru"]["prova"]["gruplar"]["dil:es_number"]["son"]["oncelik"] = 20.0 - farklar[r["model"][2:]]
    h = K.hukumler(R)
    assert h["A1"]["fark"][1] > 0 and h["A1"]["p_holm"] == pytest.approx(3 * p) and h["A1"]["hukum"] == "ayırt edilemedi"
    assert h["A5"]["p_holm"] == 1.0 and K.p_degeri({"a": 1.0, "b": 1.0, "c": 1.0, "d": 1.0}) == 0.0 and K.p_degeri({"a": 1.0}) == 1.0
    assert "A1 (birincil)" in K.md(h) and "Holm düzeltmeli p = 0,0" in K.md(h)


def test_scope_hypothesis_needs_both_locality_and_the_edit():
    assert K.hukumler([dar(i, 0, arac=39.0) for i in range(6)])["A8"]["hukum"] in ("ayırt edilemedi", "karışık", "doğrulanmadı")
    h = K.hukumler([dar(i, 0) for i in range(6)])
    assert h["A8"]["hukum"] == "doğrulandı" and h["A8"]["arac_yayilma"] == pytest.approx(6) and h["A1"]["hukum"] == "ölçülemedi"  # öngörü yalnız bir kez sayılır


def test_unknown_rules_and_exceptions_do_not_enter():
    s = K.satirlar([kayit("m0")])
    assert {x["grup"] for x in s} == {"kardes", "dil:es_number"}  # bilinmeyen kural ve istisna grubu yok


def test_more_seeds_do_not_create_certainty():
    """Aralık ailelerden gelir: aynı aileyi yirmi tohumla koşmak hükmü değiştirmez."""
    az = [kayit(f"m{i}", gercek=g) for i, g in enumerate((40, 5, 60, 12))]
    cok = [kayit(f"m{i}", gercek=g, tohum=t) for i, g in enumerate((40, 5, 60, 12)) for t in range(20)]
    a, b = K.hukumler(az)["A1"], K.hukumler(cok)["A1"]
    assert a["hukum"] == b["hukum"] and a["fark"] == pytest.approx(b["fark"])


def test_failures_and_missing_data_are_reported_as_such():
    kotu = K.hukumler([r for i in range(6) for r in (kayit(f"m{i}", prova=0.0, sifir=90.0, oncelik=39.0 + i / 10, arac=19.0),)])
    assert kotu["A1"]["hukum"] == "doğrulanmadı" and kotu["A5"]["hukum"] == "karışık"  # azaldı ama yarıya inmedi
    assert kotu["A4"]["hukum"] == "ölçülemedi" and kotu["A6"]["hukum"] == "ölçülemedi"
    assert K.hukumler(takim(3))["A1"]["hukum"] == "ölçülemedi"  # üç aile yetmez
    assert K.hukumler([kayit(f"m{i}", joule=None) for i in range(6)])["A7"]["hukum"] == "ölçülemedi"  # enerji okunmadıysa sayı yazılmaz
    K.md(kotu)


def test_harm_the_tool_did_not_foresee_is_counted():
    b = K.hukumler([kayit(f"m{i}", korunan=(), baska=25.0, arac=25.0) for i in range(5)])
    assert b["betimleyici"]["korunmayan_grup"] == 5 and b["betimleyici"]["kacan_zarar"] == 5 == b["betimleyici"]["aracta_kacan"] and b["A5"]["hukum"] == "ölçülemedi"


def test_entry_condition_is_applied_and_listed():
    R = takim() + [kayit("bilmeyen", dok={"j_once": 0.3, "yanlis_once": 30.0, "yanlis": 90.0}), kayit("hatasiz", yon="onar", dok={"j_once": 0.9, "yanlis_once": 2.0, "yanlis": 1.0})]
    k = K.hukumler(R)["kapsam"]
    assert k["kayit"] == k["gecerli"] + 2 and any("bilmeyen" in x for x in k["gecemeyen"]) and any("hatasiz" in x for x in k["gecemeyen"])


def test_interval_and_family_names():
    m, a, u = K.aralik([1.0, 2.0, 3.0, 4.0])
    assert m == 2.5 and a == pytest.approx(2.5 - 3.1824 * np.std([1, 2, 3, 4], ddof=1) / 2, abs=1e-3) and u > m
    assert K.aile("ibm-granite/granite-3.3-2b-base") == "granite" and K.aile("tiiuae/Falcon3-1B-Base") == K.aile("tiiuae/Falcon3-3B-Base") == "Falcon3" and K.aile("HPLT/hplt2c_tur_checkpoints") != K.aile("HPLT/hplt2c_hun_checkpoints")
    assert K.hukum({"a": 1.0, "b": 1.1, "c": 0.9, "d": 1.0})[0] == "doğrulandı" and K.hukum({"a": 3.0, "b": -3.0, "c": 1.0, "d": -1.0})[0] == "ayırt edilemedi"


def test_sensitivity_merges_one_labs_models():
    R = [kayit(f"hplt2c_{d}_checkpoints") for d in ("tur", "hun", "fin", "spa")] + [kayit(f"m{i}") for i in range(4)]
    h, h2 = K.hukumler(R), K.hukumler(R, K.birlesik_aile)
    assert len(h["kapsam"]["aile"]) == 8 and len(h2["kapsam"]["aile"]) == 5 and "HPLT" in h2["kapsam"]["aile"]
    assert "hiçbir hüküm değişmez" in K.md(h, h2) and "(5 aile)" in K.md(h, h2)


def test_second_sensitivity_drops_relatives_of_development_models(tmp_path, capsys):
    """Geliştirmede akrabası olan aileler yanlış yönde olsa hüküm değişir ve bu yazılır."""
    import json

    R = [kayit(a, prova=0.0, oncelik=39.0) for a in ("SmolLM3-3B-Base", "Qwen3.5-2B-Base", "AMD-OLMo-1B")] + [kayit(f"m{i}", gercek=40.0 + i) for i in range(6)]
    for i, r in enumerate(R):
        (tmp_path / f"m{i}_t0.json").write_text(json.dumps(r))
    K.main([str(tmp_path), "--yaz"])
    d, m = json.loads((tmp_path / "karar.json").read_text()), (tmp_path / "karar.md").read_text()
    assert d["A1"]["hukum"] == "ayırt edilemedi" and d["duyarlilik_akrabasiz"]["A1"]["hukum"] == "doğrulandı" and len(d["duyarlilik_akrabasiz"]["kapsam"]["aile"]) == 6
    assert "SmolLM3, Qwen3.5, AMD-OLMo) çıkarılırsa (6 aile) değişen hükümler: A1 doğrulandı" in m
    assert K.aile("google/gemma-4-E2B") == "gemma-4" and K.aile("Qwen/Qwen3.5-2B-Base") == "Qwen3.5" and K.aile("ibm-granite/granite-4.1-3b-base") == "granite" and K.aile("mistralai/Ministral-3-3B-Base-2512") == "Ministral-3"


def test_cells_without_a_record_are_named():
    r = kayit("a-1b")
    h = [{"model": "x/a-1b", "kural": "en_number", "bicim": "be_present", "yon": "ters"}, {"model": "x/a-1b", "kural": "en_number", "bicim": "be_present", "yon": "ters", "kapsam": "bicim"}, {"model": "x/b-1b", "kural": "fi_harmony", "bicim": "inessive", "yon": "onar"}]
    assert K.kayitsiz([r], h) == ["a-1b · en_number[be_present] ters (dar)", "b-1b · fi_harmony[inessive] onar"]
    assert "b-1b · fi_harmony[inessive] onar" in K.md(K.hukumler(takim()), yok=K.kayitsiz([r], h)) and "biten kaydı olmayan hücreler: yok" in K.md(K.hukumler(takim()), yok=[])


def test_descriptive_breakdown_uses_the_same_rows_as_the_verdicts(tmp_path, capsys):
    import json

    s = importlib.util.spec_from_file_location("arac_ek", Path(__file__).parents[1] / "analysis" / "arac_ek.py")
    E = importlib.util.module_from_spec(s)
    s.loader.exec_module(E)
    R = takim(5) + [kayit("m0", tohum=5, korunan=(), baska=70.0, arac=69.0, prova=30.0)]
    for i, r in enumerate(R):
        r["bildirim"] = {"n_params": 1e9 * (1 + int(r["model"][-1]))}
        r["istek"] |= {"kural": "en_number", "bicim": "be_present"}
        (tmp_path / f"r{i}_t0.json").write_text(json.dumps(r))
    E.main([str(tmp_path), "--yaz"])
    d, m = json.loads((tmp_path / "ek.json").read_text()), (tmp_path / "ek.md").read_text()
    h = K.hukumler(K.oku(tmp_path))
    assert d["prova_iyi"] == d["model"] == 5 and [x["model"] for x in d["modeller"]] == [f"m{i}" for i in range(5)]
    assert np.mean([x["hata_prova"] for x in d["modeller"]]) == pytest.approx(h["A1"]["hata"]) and np.mean([x["dar_arac"] for x in d["modeller"]]) == pytest.approx(h["A8"]["arac_yayilma"])
    assert len(d["kacan"]) == 1 and d["kacan"][0]["yalin"] == pytest.approx(70.0) and d["yuksek"]["adet"] == 1 and "hüküm vermez" in m and "are/is" in m


def test_the_moved_evaluation_is_checked_against_the_original_plan(tmp_path, monkeypatch, capsys):
    """The recorded output path has its original name in the timestamped TOML."""
    import json

    cfg = tmp_path / "preregistration/tool/arac_sinamasi.toml"
    cfg.parent.mkdir(parents=True)
    cfg.write_text('cikti = "results/arac-sinama"\n[[hucre]]\nmodel = "x/missing"\nkural = "fi_harmony"\nbicim = "inessive"\nyon = "onar"\n', encoding="utf-8")
    root = tmp_path / "results/tool-evaluation"
    root.mkdir(parents=True)
    monkeypatch.setattr(K, "ROOT", tmp_path)
    monkeypatch.setattr(K, "oku", lambda path: takim())
    K.main([str(root), "--yaz"])
    result = json.loads((root / "karar.json").read_text(encoding="utf-8"))
    assert result["kayitsiz"] == ["missing · fi_harmony[inessive] onar"]
