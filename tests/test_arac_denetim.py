"""Sınama denetimi: başka kayıttan alınan yalın düzeltme yanlış uyarı üretmiyor; gerçekten bozuk sıra ya da değişmiş sayı kaçmıyor."""
import importlib.util
import json
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("arac_denetim", Path(__file__).parents[1] / "tools" / "arac_denetim.py")
D = importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)
KURA = "2026-12-28T22:12:30"


def kayit(bas: int, yalin: dict, kapsam="kural") -> dict:
    z = lambda m: f"2026-12-28T22:{bas + m:02d}:00+00:00"  # noqa: E731
    return {"model": "a/b", "gorev_ozeti": "g", "istek": {"kural": "k", "bicim": "f", "yon": "ters", "tohum": 0, "kelime": "kor", "kapsam": kapsam}, "basladi_utc": z(0), "ongoru": {"sifir": {"yazildi_utc": z(0)}, "prova": {"yazildi_utc": z(1)}},
            "karar": {"yazildi_utc": z(1)}, "duzeltme": {"bitti_utc": z(3)}, "sonuc": {"yazildi_utc": z(4)}, "yalin": yalin}


@pytest.fixture
def yer(tmp_path):
    y = {"yol": {"160": {"kardes": 1.0}}, "yazildi_utc": "2026-12-28T22:26:00+00:00"}
    (tmp_path / "x_t0.json").write_text(json.dumps(kayit(20, y)))
    (tmp_path / "x_bicim_t0.json").write_text(json.dumps(kayit(30, y | {"kaynak": "x_t0.json"}, "bicim")))
    return tmp_path


def test_borrowed_plain_edit_is_accepted_only_if_identical_to_its_source(yer):
    p = yer / "x_bicim_t0.json"
    assert D.alinmis(p, {"x_bicim_t0.json"}, KURA)
    assert not D.alinmis(p, {"x_bicim_t0.json", "x_t0.json"}, KURA)  # kaynağın kendisi sorunlu
    assert not D.alinmis(yer / "x_t0.json", set(), KURA)  # alınmamış kayıtta uyarı düşmez
    r = json.loads(p.read_text())
    for boz in (lambda r: r["yalin"]["yol"]["160"].update(kardes=2.0), lambda r: r["istek"].update(tohum=1), lambda r: r["karar"].update(yazildi_utc="2026-12-28T22:59:00+00:00"), lambda r: r.update(basladi_utc="2026-12-28T22:01:00+00:00")):
        k = json.loads(json.dumps(r))
        boz(k)
        p.write_text(json.dumps(k))
        assert not D.alinmis(p, {"x_bicim_t0.json"}, KURA)


def test_real_problems_stay(yer, monkeypatch):
    class Sahte:
        KILIT = yer / "kilit.json"
        ayar = staticmethod(lambda: {"cikti": str(yer)})
        denetle = staticmethod(lambda: ["x_bicim_t0.json: evreler beklenen sırada değil", "kilitten sonra değişmiş: a.py"])

    Sahte.KILIT.write_text(json.dumps({"kura": {"yayin_utc": KURA + "+00:00"}}))
    monkeypatch.setattr(D, "kilitli", lambda: Sahte)
    assert D.denetle() == (["kilitten sonra değişmiş: a.py"], ["x_bicim_t0.json: evreler beklenen sırada değil"]) and D.main() == 1


def test_later_fixes_are_accepted_only_if_archived_and_explained(tmp_path):
    """Sınamadan sonra düzeltilen dosya: arşivdeki hâli kilitle aynıysa VE adı notlarda geçiyorsa kabul edilir."""
    import hashlib
    import zipfile

    with zipfile.ZipFile(tmp_path / "kilitli_kod.zip", "w") as z:
        z.writestr("nester/tool/a.py", "x = 1\n")
        z.writestr("nester/b.py", "y = 1\n")
        z.writestr("nester/bench/report.py", "rapor\n")
    d = D.arsiv(tmp_path)
    kilit = {"nester/tool/a.py": hashlib.sha256(b"x = 1\n").hexdigest(), "nester/b.py": "baska"}
    s = ["kilitten sonra değişmiş: nester/tool/a.py", "kilitten sonra değişmiş: nester/b.py", "kilitten sonra eklenmiş: nester/tool/yeni.py", "a_t0.json: kör tohumla üretilmemiş"]
    assert D.sonradan(s, d, kilit, "düzeltilen: `nester/tool/a.py`, `nester/b.py`, `nester/tool/yeni.py`") == [s[0], s[2]]  # b'nin arşivi kilitle tutmuyor
    assert D.sonradan(s, d, kilit, "hiçbir not yok") == [] and D.arsiv(tmp_path / "yok") == {}
    assert D.kod_ozeti(d) == D.kod_ozeti({k: v for k, v in d.items() if not k.endswith("report.py")}) != D.kod_ozeti(d | {"nester/b.py": b"y = 2\n"})


def test_archive_in_the_project_is_the_locked_code():
    import hashlib

    from nester.manifest import code_hash

    yer = Path(__file__).parents[1] / "preregistration" / "tool"
    d, k = D.arsiv(yer), json.loads((yer / "kilit.json").read_text(encoding="utf-8"))["dosyalar"]
    assert set(d) == set(k) and all(hashlib.sha256(b).hexdigest() == k[f] for f, b in d.items())
    assert D.kod_ozeti(d) == "dc69ab2be5a6bb6c" and len(code_hash()) == 16  # sınama kayıtlarındaki kod özeti


def test_the_summary_line_does_not_call_an_explained_warning_a_problem():
    assert D.baslik("kilit ab · damga x · 41 dosya · 22 sorun\n") == "kilit ab · damga x · 41 dosya · kilitli denetimin uyarısı: 22 (nedenleri aşağıda)"
    assert D.baslik("kilit ab · damga x · 41 dosya · sorun yok\n") == "kilit ab · damga x · 41 dosya · sorun yok"


def test_the_root_certificates_are_found_where_this_computer_keeps_them(tmp_path):
    (tmp_path / "ca.crt").write_text("x")
    assert D.sertifika((str(tmp_path / "yok.pem"), "", str(tmp_path / "ca.crt"))) == str(tmp_path / "ca.crt") and D.sertifika(("/yok/a", "/yok/b")) == "/yok/a"
    assert Path(D.sertifika()).is_file() and D.kilitli().subprocess.run is D._kos
