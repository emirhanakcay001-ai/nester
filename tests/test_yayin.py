"""Yayın klasörleri: neyin gittiği, neyin asla gitmediği; kartların söylediği sayı ve adların projedekiyle aynı olması."""
import importlib.util
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("yayin", ROOT / "tools" / "yayin.py")
Y = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Y)


def test_copies_leave_out_what_must_never_be_published(tmp_path, monkeypatch):
    for ad in ("private-notes.md", "docs/.env.local", "runs/notes.md", "README.md", ".venv/lib/a.py", "nester/__pycache__/b.pyc", "nester/x.py", "models/INVENTORY.md", "models/org/m/model.safetensors", ".hypothesis/c"):
        p = tmp_path / "proje" / ad
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("x")
    monkeypatch.setattr(Y, "ROOT", tmp_path / "proje")
    Y.proje(tmp_path / "hedef")
    assert sorted(p.relative_to(tmp_path / "hedef").as_posix() for p in (tmp_path / "hedef").rglob("*") if p.is_file()) == ["README.md", "models/INVENTORY.md", "nester/x.py"]


def test_the_check_finds_personal_data_keys_placeholders_and_large_files(tmp_path, monkeypatch):
    (tmp_path / "temiz.md").write_text("biri@ornek.org, 1+x@users.noreply.github.com")
    assert Y.denetle(tmp_path) == []
    (tmp_path / "a.md").write_text("bana yaz: birisi@gmail" + ".com")
    (tmp_path / "b.log").write_text("hf_" + "a" * 30)
    (tmp_path / "c.md").write_text("{{" + "SONUC}}")
    (tmp_path / "d.npz").write_bytes(b"0" * 200)
    monkeypatch.setattr(Y, "EN_BUYUK", 100)
    bad = Y.denetle(tmp_path)
    assert [b.split(":")[0] for b in bad] == ["a.md", "b.log", "c.md", "d.npz"] and not any("d.npz" in b for b in Y.denetle(tmp_path, buyuk_olur=True))


def test_the_tool_folder_works_on_its_own(tmp_path):
    """Aracın deposunda kitaplığın okuduğu her veri dosyası bulunmalıdır."""
    Y.arac(tmp_path / "tool")
    assert Y.denetle(tmp_path / "tool") == [] and (tmp_path / "tool/nester/tool/ongoru_tablosu.npz").is_file() and (tmp_path / "tool/README.md").read_text(encoding="utf-8").startswith("---\nlicense: mit")
    import subprocess

    r = subprocess.run([sys.executable, "-c", "from nester import text; from nester.tool import SURUM; from nester.tool.ongoru import Tablo; Tablo.oku().hazirla('onar'); print(text.DATA, SURUM, sorted(text.load(k)['fit'][0][:1].isalpha() for k in ('tr', 'es'))[0])"],
                       cwd=tmp_path / "tool", capture_output=True, text=True, env={"PATH": "", "PYTHONPATH": str(tmp_path / "tool")})
    assert r.returncode == 0 and str(tmp_path) in r.stdout and "2.0.1" in r.stdout, r.stderr[-400:]


@pytest.mark.parametrize("kart", ["tool", "model", "dataset", "space"])
def test_cards_start_with_settings_the_hub_can_read(kart):
    yaml = pytest.importorskip("yaml")
    s = (ROOT / "publishing" / kart / "card.en.md").read_text(encoding="utf-8")
    ust = yaml.safe_load(re.match(r"^---\n(.*?)\n---\n", s, re.S).group(1))
    assert ust["license"] in ("mit", "apache-2.0", "cc-by-4.0") and "Emirhan Akçay" in s or kart == "space"
    if kart == "space":
        assert ust["sdk"] == "gradio" and ust["app_file"] == "app.py" and len(ust["short_description"]) <= 60
    if kart == "dataset":
        import subprocess  # noqa: F401 — tablo adları betiktekiyle aynı olmalı

        betik = (ROOT / "analysis/veri_kumesi.py").read_text(encoding="utf-8")
        assert all(f'"{c["config_name"]}": ' in betik for c in ust["configs"]) and len(ust["configs"]) == 6


def test_the_page_pins_the_revisions_the_records_used_and_has_a_table_for_every_model():
    s = (ROOT / "publishing/space/app.py").read_text(encoding="utf-8")
    env = {r["model"]: r["surum"] for r in json.loads((ROOT / "models/inventory.json").read_text(encoding="utf-8"))["modeller"]}
    modeller = dict(re.findall(r'^    "([\w./-]+)": \("([0-9a-f]{40}|main)", ', s, re.M))
    assert len(modeller) == 5 and all(env[m] == v for m, v in modeller.items() if v != "main") and [m for m, v in modeller.items() if v == "main"] == ["emirhanakcay/Qwen3-0.6B-Base-nester-es-gender"]
    bas = json.loads((ROOT / "publishing/space/start.json").read_text(encoding="utf-8"))
    ilk, bicim = next(iter(modeller)), re.search(r'^FIRST, FIRST_FORM = .*, "(\w+)\|(\w+)"', s, re.M).groups()
    assert bas[ilk][bicim[0]]["forms"][bicim[1]][0] > 40  # sayfanın açıldığı örnek, modelin gerçekten yanıldığı bir biçimdir
    assert set(bas) == set(modeller) and all(set(t) == {"tr_harmony", "hu_harmony", "fi_harmony", "en_number", "es_gender", "es_number"} for t in bas.values())


def test_the_page_says_everything_in_both_languages():
    s = (ROOT / "publishing/space/app.py").read_text(encoding="utf-8")
    ad = {}
    exec("T = " + re.search(r"^T = (\{.*?^\})", s, re.S | re.M).group(1), ad)  # noqa: S102 — kendi dosyamızdaki sabit sözlük
    assert set(ad["T"]["en"]) == set(ad["T"]["tr"])
    for k, v in ad["T"]["en"].items():
        assert re.findall(r"\{(\w*)[:}]", v) == re.findall(r"\{(\w*)[:}]", ad["T"]["tr"][k]) or k in ("taught",), k
    for ad_ in ("results", "about"):
        en, tr = ((ROOT / f"publishing/space/{ad_}.{d}.md").read_text(encoding="utf-8") for d in ("en", "tr"))
        assert en.count("\n| ") == tr.count("\n| ") and en.count("\n### ") == tr.count("\n### ")


@pytest.mark.parametrize("ad", ["tool", "model", "dataset"])
def test_cards_say_the_same_in_both_languages(ad):
    en, tr = ((ROOT / f"publishing/{ad}/card.{d}.md").read_text(encoding="utf-8") for d in ("en", "tr"))
    sayi = lambda s: [m.replace(",", ".") if d == "tr" else m for m in re.findall(r"(?<![\w.,/-])\d+(?:[.,]\d+)?(?![\w/-])", re.sub(r"```.*?```|https?://\S+|`[^`]*`", "", s, flags=re.S))]  # noqa: E731
    tablo = {}
    for d, s in (("en", en), ("tr", tr)):  # tablolardaki sayılar satır satır aynı
        L = [x for x in s.splitlines() if x.startswith("|") and "---" not in x]
        if d == "en":
            L = [re.sub(r"(\d),(\d{3})\b", r"\1\2", x) for x in L]
        else:
            L = [re.sub(r"(\d)\.(\d{3})\b", r"\1\2", x) for x in L]
        tablo[d] = [sorted(sayi(re.sub(r"%\s?(\d)", r"\1", x.replace("%", " ")))) for x in L]
    assert len(tablo["en"]) == len(tablo["tr"]) and not re.search(r"\bTODO\b", tr)
    fark = [(a, b) for a, b in zip(tablo["en"], tablo["tr"]) if a != b]
    assert not fark, fark
    s = Y.kart(ad)
    assert s.startswith("---\n") and s.count("\n## Türkçe\n") == 1 and "[Türkçe](#türkçe)" in s and s.index("## Türkçe") > s.index("## Licence")
