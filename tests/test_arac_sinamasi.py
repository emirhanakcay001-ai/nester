"""Kilit aracı: eksik ayar kilitlenemiyor mu, kör tohum kilide ve kuraya bağlı mı, sonradan değişen dosya yakalanıyor mu? (ağ yok)"""
import datetime as dt
import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("arac_sinamasi", Path(__file__).parents[1] / "tools" / "arac_sinamasi.py")
A = importlib.util.module_from_spec(spec)
spec.loader.exec_module(A)
BILGI = {"genesis_time": 1000, "period": 30, "hash": "zincir"}


@pytest.fixture
def yer(tmp_path, monkeypatch):
    y = tmp_path / "preregistration" / "tool"
    y.mkdir(parents=True)
    (tmp_path / "kod.py").write_text("x = 1\n")
    (y / "on_kayit.md").write_text("# tam belge\n")
    (y / "arac_sinamasi.toml").write_text('tohum = "0-1"\ncikti = "results/s"\n[[hucre]]\nmodel = "a/b"\nkural = "es_gender"\nbicim = "low"\nyon = "onar"\n[[hucre]]\nmodel = "a/b"\nkural = "en_number"\nbicim = "be_present"\nyon = "ters"\nkapsam = "bicim"\n')
    monkeypatch.setattr(A, "ROOT", tmp_path)
    for ad, d in (("YER", y), ("AYAR", y / "arac_sinamasi.toml"), ("KILIT", y / "kilit.json"), ("KURA", y / "kura.json")):
        monkeypatch.setattr(A, ad, d)
    monkeypatch.setattr(A, "KILITLI", ("preregistration/tool/on_kayit.md", "preregistration/tool/arac_sinamasi.toml", "kod.py"))
    monkeypatch.setattr(A, "damgala", lambda p: "Dec 28 10:00:00 2026 GMT")
    monkeypatch.setattr(A, "damga_oku", lambda p: "Dec 28 10:00:00 2026 GMT")
    imza = "ab" * 48
    monkeypatch.setattr(A, "oku", lambda url: BILGI if url.endswith("/info") else {"round": int(url.rsplit("/", 1)[1]), "signature": imza, "randomness": hashlib.sha256(bytes.fromhex(imza)).hexdigest()})
    return tmp_path


def test_round_numbers_match_the_clock():
    assert A.tur_zamani(1, BILGI) == 1000 and A.tur_zamani(5, BILGI) == 1120
    for an in (1000.0, 1001.0, 1119.9, 1120.0, 5000.0):
        t = A.tur_no(an, BILGI)
        assert 0 < A.tur_zamani(t, BILGI) - an <= 30  # her zaman ileride


def test_seed_depends_on_both_the_lock_and_the_draw():
    a = A.tohum("k1", "d1")
    assert len(a) == 64 and a == A.tohum("k1", "d1") and len({a, A.tohum("k2", "d1"), A.tohum("k1", "d2")}) == 3


def test_incomplete_settings_cannot_be_locked(yer):
    assert A.eksikler(A.ayar()) == []
    (A.YER / "on_kayit.md").write_text("eşik: [DOLDUR]")
    assert any("on_kayit" in x for x in A.eksikler(A.ayar()))
    with pytest.raises(SystemExit):
        A.kilitle()
    c = {"tohum": "0", "cikti": "x", "hucre": [{"model": "a", "kural": "k", "bicim": "b", "yon": "yan"}]}
    assert any("yanlış hücre" in x for x in A.eksikler(c))
    c["hucre"] = [{"model": "a", "kural": "k", "bicim": "b", "yon": "onar"}] * 2
    assert any("yinelenen" in x for x in A.eksikler(c))


def test_lock_draw_commands_and_audit(yer, capsys):
    A.kilitle()
    k = json.loads(A.KILIT.read_text())
    assert dt.datetime.fromisoformat(k["kura"]["yayin_utc"]) > dt.datetime.fromisoformat(k["kilitlendi_utc"]) + dt.timedelta(seconds=A.BEKLE - 1)
    with pytest.raises(SystemExit):
        A.kilitle()  # ikinci kez kilitlenmez
    s = A.kura()
    assert s == A.tohum(A.ozet(A.KILIT), json.loads(A.KURA.read_text())["deger"]) == A.kura()
    K = A.komutlar(A.ayar(), s)
    assert len(K) == 1 and "--hucre es_gender:low:onar --hucre en_number:be_present:ters:bicim" in K[0] and f"--kelime {s}" in K[0] and "NESTER_BELIRLI=1" in K[0]
    k["kura"]["yayin_utc"] = "2026-12-28T10:20:00+00:00"
    A.KILIT.write_text(json.dumps(k))
    A.KURA.write_text(json.dumps(json.loads(A.KURA.read_text()) | {"kelime_tohumu": A.tohum(A.ozet(A.KILIT), json.loads(A.KURA.read_text())["deger"])}))
    s = A.kura()
    o = yer / "results" / "s"
    o.mkdir(parents=True)
    z = lambda m: f"2026-12-28T11:{m:02d}:00+00:00"  # noqa: E731
    t = yer / A.TESHIS
    t.mkdir(parents=True)
    (t / "b.json").write_text(json.dumps({"model": "a/b", "manifest": {"model_revision": "s1"}}))
    r = {"model": "a/b", "bildirim": {"model_revision": "s1"}, "istek": {"kelime": s}, "basladi_utc": z(0), "ongoru": {"sifir": {"yazildi_utc": z(1)}, "prova": {"yazildi_utc": z(2)}}, "karar": {"yazildi_utc": z(2)}, "duzeltme": {"bitti_utc": z(4)}, "sonuc": {"yazildi_utc": z(5)}, "yalin": {"yazildi_utc": z(8)}}
    (o / "b_x_t0.json").write_text(json.dumps(r))
    assert A.denetle() == []
    (o / "b_x_t1.json").write_text(json.dumps(r | {"istek": {"kelime": "bench-v1"}, "karar": {"yazildi_utc": z(9)}}))
    (o / "b_x_t2.json").write_text(json.dumps(r | {"bildirim": {"model_revision": "s2"}}))
    (yer / "kod.py").write_text("x = 2\n")
    d = A.denetle()
    assert [x.split(":")[0] for x in d if "model sürümü" in x] == ["b_x_t2.json"]
    assert any("kör tohumla" in x for x in d) and any("sırada değil" in x for x in d) and any("değişmiş: kod.py" in x for x in d)


def _teshis(model, n, **kural):
    """kural=(durum, {biçim: (yanlış, J)})"""
    return {"model": model, "manifest": {"n_params": n}, "teshis": {k: {"durum": d, "bicimler": {b: {"yanlis": w, "j": j} for b, (w, j) in f.items()}} for k, (d, f) in kural.items()}}


def test_selection_rule_is_mechanical():
    aile = lambda m: m.split("/")[-1].split("-")[0]  # noqa: E731
    b = _teshis("x/yeni-1b", 2e9, en_number=("biliyor", {"be_present": (1, 0.99), "do": (12, 0.8)}), es_gender=("biliyor", {"new": (9, 0.9), "low": (40, 0.6), "good": (60, 0.1)}), es_number=("biliyor", {"be": (15, 0.85), "have": (30, 0.8)}), tr_harmony=("bilmiyor", {"plural": (45, 0.1)}))
    tek = _teshis("x/tek-1b", 1e9, en_number=("biliyor", {"be_present": (1, 0.99)}))
    eski = _teshis("x/gpt2-xl", 1e9, en_number=("biliyor", {"be_present": (1, 0.99)}), es_number=("biliyor", {"be": (1, 0.99)}))
    h, disi = A.sec([b, tek, eski], aile, {"gpt2"})
    assert [(x["kural"], x["bicim"], x["yon"]) for x in h] == [("en_number", "be_present", "ters"), ("es_number", "be", "ters"), ("en_number", "be_present", "ters"), ("es_gender", "low", "onar"), ("es_number", "have", "onar")]
    assert [x.get("kapsam", "kural") for x in h] == ["kural", "kural", "bicim", "kural", "kural"]
    assert len(disi) == 2 and any("tek-1b" in x and "iki kural" in x for x in disi) and any("gpt2-xl" in x and "geliştirmede" in x for x in disi)
    # olağan biçimi bilmeyen kural ters yöne girmez; benzeri bilinen kural öne geçer
    c = _teshis("x/uyum-1b", 1e9, es_gender=("biliyor", {"new": (5, 0.9)}), tr_harmony=("biliyor", {"plural": (20, 0.4), "ablative": (18, 0.7)}), hu_harmony=("biliyor", {"inessive": (3, 0.95)}))
    assert [(x["kural"], x["yon"]) for x in A.sec([c], aile, set())[0]] == [("hu_harmony", "ters"), ("es_gender", "ters"), ("hu_harmony", "ters"), ("tr_harmony", "onar")]


def test_one_model_per_family_newest_release_then_closest_to_three_billion():
    aile = lambda m: m.split("/")[-1].split("-")[0]  # noqa: E731
    iki = dict(en_number=("biliyor", {"be_present": (1, 0.99)}), es_number=("biliyor", {"be": (1, 0.95)}))
    K = [_teshis("x/kaya-2.0-1b", 1e9, **iki), _teshis("x/kaya-2.0-4b", 3.4e9, **iki), _teshis("x/kaya-2.0-9b", 9e9, **iki), _teshis("x/kaya-1.5-3b", 3e9, **iki), _teshis("x/su-1b", 1e9, **iki), _teshis("x/su-3b", 3e9, en_number=iki["en_number"])]
    h, disi = A.sec(K, aile, set())
    assert list(dict.fromkeys(x["model"] for x in h)) == ["x/su-1b", "x/kaya-2.0-4b"]  # eski sürüm boyca tam 3 milyar olsa da alınmaz; su-3b iki kural bilmiyor
    assert len(disi) == 4 and sum("aynı aileden x/kaya-2.0-4b" in x for x in disi) == 2 and sum("aynı aileden" in x for x in disi) == 3
    assert [A.surum(x) for x in ("ibm-granite/granite-4.1-3b-base", "tiiuae/Falcon3-1B-Base", "Qwen/Qwen3.5-2B-Base", "a/b")] == [4.1, 3.0, 3.5, 0.0]
