"""Kilit kaydı: bir değişikliğin yalnız metinde mi yoksa içerikte mi olduğu doğru ayrılıyor mu; bu klasör kendi kaydıyla uyumlu mu?"""
import importlib.util
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("kilit_kaydi", ROOT / "tools" / "kilit_kaydi.py")
kk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kk)

CODE = '"""Belge."""\n# yorum\nLIMIT = 10.0\n\n\ndef f(x):\n    """Açıklama."""\n    return f"sonuç: {x + 1}" if x > LIMIT else "az"\n'


def _compare(tmp_path, name, old, new):
    (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
    (tmp_path / name).write_text(new, encoding="utf-8")
    return kk.compare(name, kk.digests(name, old.encode()), tmp_path)


def test_edits_are_classified_by_what_they_touch(tmp_path):
    c = lambda new: _compare(tmp_path, "a.py", CODE, new)  # noqa: E731
    assert c(CODE) == kk.SAME
    assert c(CODE.replace("# yorum", "# başka yorum").replace("Açıklama.", "Yeni açıklama.")) == kk.DOCS
    assert c(CODE.replace("sonuç: ", "değer = ").replace('"az"', '"küçük"')) == kk.TEXT
    assert c(CODE.replace("10.0", "9.0")) == kk.CHANGED and c(CODE.replace("x + 1", "x + 2")) == kk.CHANGED and c(CODE.replace(">", ">=")) == kk.CHANGED
    assert kk.compare("yok.py", {"sha256": "x"}, tmp_path) == kk.GONE


def test_settings_and_plan_are_compared_by_content(tmp_path):
    old = '# açıklama\n[deney]\ntohum_sayisi = 5\n[kura]\nkaynak = "k"\ndeger = ""\n'
    assert _compare(tmp_path, "ayar.toml", old, old.replace("# açıklama", "# başka").replace('deger = ""', 'deger = "42"')) == kk.TEXT  # kura değeri kilitten sonra dolar
    assert _compare(tmp_path, "ayar.toml", old, old.replace("= 5", "= 6")) == kk.CHANGED
    plan = "\n".join(f"satır {i}" for i in range(1, 131))
    assert _compare(tmp_path, kk.PLAN, plan, plan.replace("satır 3\n", "yeni 3\n")) == kk.TEXT
    assert _compare(tmp_path, kk.PLAN, plan, plan.replace("satır 50\n", "yeni 50\n")) == kk.CHANGED
    assert _compare(tmp_path, "veri.json", "{}", "{ }") == kk.CHANGED  # veri dosyasında metin farkı yoktur: her fark içeriktir


def test_forecast_digest_ignores_the_path_but_not_the_forecast(tmp_path):
    a = {"base|kardes": np.arange(4.0), "lora1|x": np.ones(3, dtype="float32")}
    np.savez(tmp_path / "a.npz", **a)
    np.savez(tmp_path / "b.npz", **a, **{"s0|t5|kardes": np.zeros(4)})  # yol sonradan eklendi
    np.savez(tmp_path / "c.npz", **(a | {"lora1|x": np.array([1, 1, 2], dtype="float32")}))
    A, B, C = (kk.forecast_digest(tmp_path / f"{n}.npz") for n in "abc")
    assert A == B and A["dizi"] == 2 and A["sayi"] == 7 and C["ozet"] != A["ozet"]


def test_commits_after_the_lock_are_recognised_by_prefix():
    after = kk.later({"kilit": {"kayit": "a" * 40}, "sonraki_kayitlar": [{"kayit": "b" * 40, "an": ""}]})
    assert after("a" * 40) and after("b" * 10) and not after("c" * 40) and not after("b") and not after("None")


def test_this_folder_matches_its_lock_record():
    from nester.prng import derive_seed

    rec = kk.read()
    now = kk.check(rec)
    assert now["tamam"] and len(now["dosyalar"]) == 36 and len(now["ongoruler"]) == 36, now["sorun"]
    assert derive_seed(rec["kilit"]["kayit"], rec["kura"]["deger"].encode().hex(), "resmi").hex() == rec["kura"]["kelime_tohumu"]  # kelime tohumu, kilidin özetinden ve kura değerinden gelir
    steps = {a["kayit"][:7]: a["github_utc"] for a in rec["adimlar"]}
    assert rec["kilit"]["kayit"].startswith("96832a6") and steps["96832a6"] < rec["kura"]["yayin_utc"] < steps["792f301"]  # kilit, kura çekilmeden önce gönderildi
    assert [a["github_utc"] for a in rec["adimlar"]] == sorted(a["github_utc"] for a in rec["adimlar"])
    assert kk.PAGE.read_text(encoding="utf-8") == kk.markdown(rec, now)


def test_the_digest_does_not_depend_on_the_python_version():
    """Beklenen özetler 3.12'nin kendi ``ast.dump`` çıktısından; testi koşan sürüm başka da olsa aynı çıkmalıdır (3.13 boş listeleri yazmaz, 3.11'de ``type_params`` yoktur)."""
    kod = 'class A:\n    """belge"""\n    x: tuple[int, ...] = ()\n\n    def f(self, a, *b, c=None, **d) -> None:\n        return f"{a!r:>{c}} metin" if b else [i for i in d if not ...]\n\n\nasync def g():\n    pass\n'
    assert kk.tree_text(kk.ast.parse("def f():\n    pass")) == "Module([FunctionDef('f', arguments([], [], kwonlyargs=[], kw_defaults=[], defaults=[]), [Pass()], [], type_params=[])], [])"
    assert kk.tree_text(kk.ast.parse("class A:\n    x = ...")) == "Module([ClassDef('A', [], [], [Assign([Name('x', Store())], Constant(Ellipsis))], [], [])], [])"
    assert (kk.code_digest(kod)[:16], kk.code_digest(kod, texts=False)[:16]) == ("0563722ea4dac9fb", "4bb8b8acc4f2f6d9")


@pytest.mark.parametrize("name", list(kk.RELEASE_SHA256))
def test_analysis_release_requires_both_the_original_and_the_current_source(tmp_path, name):
    import zipfile

    rec = kk.read()
    then = rec["dosyalar"][name]
    working, archive = tmp_path / name, tmp_path / kk.ARCHIVE
    for dest in [working, archive]:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((ROOT / dest.relative_to(tmp_path)).read_bytes())
    with zipfile.ZipFile(archive) as z:
        assert kk.digests(name, z.read(name)) == then
    assert kk.compare(name, then, tmp_path) == kk.CHANGED  # eski karşılaştırma aynı kalır
    assert kk._audit_analysis(name, then, tmp_path) == kk.REVISED
    assert kk.check(rec)["dosyalar"][name] == kk.REVISED
    working.write_bytes(working.read_bytes() + b"# x")
    assert kk._audit_analysis(name, then, tmp_path) == kk.CHANGED
    assert name in kk.check(rec, tmp_path)["sorun"]
    working.write_bytes((ROOT / name).read_bytes())
    with zipfile.ZipFile(archive, "w") as z:
        for entry in kk.RELEASE_SHA256:
            z.writestr(entry, (ROOT / entry).read_bytes())
    assert kk._audit_analysis(name, then, tmp_path) == kk.CHANGED
    archive.write_bytes(b"broken")
    assert kk._audit_analysis(name, then, tmp_path) == kk.CHANGED
    archive.unlink()
    assert kk._audit_analysis(name, then, tmp_path) == kk.GONE
