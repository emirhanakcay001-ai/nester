"""Belge denetimi: var olmayan dosyayı gösteren bağlantı ve yol yakalanıyor mu; yer tutucular ve istisnalar doğru işliyor mu?"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("belge_denetimi", Path(__file__).parents[1] / "tools" / "belge_denetimi.py")
bd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bd)


def test_only_local_links_are_taken_and_suffixes_are_dropped():
    text = "[a](docs/x.md) [b](https://ornek.org/y) [c](#bolum) [d](../nester/model.py:42) [e](x.md#baslik) [f](mailto:biri@ornek.org)"
    assert bd.link_targets(text) == ["docs/x.md", "../nester/model.py", "x.md"]


def test_ticked_paths_need_a_project_folder_and_no_placeholder():
    text = ("`results/dev/k7_ozet.md` ve `python analysis/doz.py karsilastir results/dev/a results/dev/b` ile `tools/resmi_deney.py::LOCKED`; "
            "`<kök>/karar.md`, `results/dev/k7_dose_*`, `nester.bench.run`, `--out results/x…`, `a/b`, `docs/09_spreadbench.md.` `preregistration/on_kayit.md:75`")
    assert bd.tick_paths(text) == ["results/dev/k7_ozet.md", "analysis/doz.py", "results/dev/a", "results/dev/b", "tools/resmi_deney.py", "docs/09_spreadbench.md", "preregistration/on_kayit.md"]


def _tree(tmp_path) -> list[Path]:
    (tmp_path / "docs").mkdir()
    (tmp_path / "results" / "dev").mkdir(parents=True)
    (tmp_path / "docs" / "var.md").write_text("var")
    (tmp_path / "results" / "dev" / "ozet.md").write_text("özet")
    a = tmp_path / "docs" / "a.md"
    a.write_text("[yanında](var.md) [kökten](docs/var.md) [yok](yok.md) `results/dev/ozet.md` `results/dev/eksik.json` `results/yeni/karar.md` [yok](yok.md)")
    return [a]


def test_documents_are_the_markdown_files_of_the_project(tmp_path):
    for f in ("README.md", "docs/a.md", "docs/a.txt", "docs/lab_log.md", "results/dev/ozet.md", "models/org/m/README.md", ".venv/lib/x.md", "nester.egg-info/y.md", "preregistration/on_kayit.md"):
        (tmp_path / f).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / f).write_text("x")
    assert [d.relative_to(tmp_path).as_posix() for d in bd.documents(tmp_path)] == ["README.md", "docs/a.md", "preregistration/on_kayit.md"]  # sürüm geçmişi istemez


def test_missing_references_are_found_once_each(tmp_path):
    miss = bd.missing(_tree(tmp_path), tmp_path)
    assert miss == [{"belge": "docs/a.md", "yol": "yok.md", "tur": "bağlantı"}, {"belge": "docs/a.md", "yol": "results/dev/eksik.json", "tur": "yol"},
                    {"belge": "docs/a.md", "yol": "results/yeni/karar.md", "tur": "yol"}]


def test_exceptions_exact_prefix_and_no_longer_needed(tmp_path):
    docs = _tree(tmp_path)
    allowed = {"docs/a.md | yok.md": "tarihçe", "* | results/yeni": "henüz koşmadı", "docs/a.md | docs/var.md": "gereksiz", "* | results/hic": "eşleşmiyor"}
    a = bd.audit(docs, tmp_path, allowed)
    assert [m["yol"] for m in a["eksik"]] == ["results/dev/eksik.json"]
    assert [(m["yol"], m["neden"]) for m in a["istisna"]] == [("yok.md", "tarihçe"), ("results/yeni/karar.md", "henüz koşmadı")]
    assert a["gereksiz_istisna"] == ["* | results/hic", "docs/a.md | docs/var.md"]
    (tmp_path / "results" / "yeni").mkdir()  # klasör oluştu: ön ek istisnası artık istenmez (içindeki her eksik tek tek görülsün)
    assert "* | results/yeni" in bd.audit(docs, tmp_path, allowed)["gereksiz_istisna"]


def test_exception_file_format(tmp_path):
    f = tmp_path / "i.txt"
    f.write_text("# açıklama | satırı | sayılmaz\n\n* | results/yeni | henüz koşmadı\ndocs/a.md | yok.md | tarihçe\neksik alanlı satır | yalnız iki\n")
    assert bd.exceptions(f) == {"* | results/yeni": "henüz koşmadı", "docs/a.md | yok.md": "tarihçe"} and bd.exceptions(tmp_path / "olmayan.txt") == {}


def test_a_table_split_by_a_blank_line_is_found(tmp_path):
    d = tmp_path / "t.md"
    d.write_text("| a | b |\n|---|---|\n| 1 | 2 |\n\n| 3 | 4 |\n\nyazı\n\n| c | d |\n|---|---|\n| 5 | 6 |\n\n| e | f |\n|---|---|\n| 7 | 8 |\n", encoding="utf-8")
    assert bd.split_tables([d], tmp_path) == ["t.md:4"]  # 4. satırdaki boşluk tabloyu bölüyor; art arda iki ayrı tablo (kendi başlığıyla) bölünme sayılmaz
    assert bd.audit([d], tmp_path)["bolunmus_tablo"] == ["t.md:4"]


def test_this_repository_has_no_dangling_reference():
    a = bd.audit(bd.documents(), bd.ROOT, bd.exceptions())
    assert a["eksik"] == [] and a["gereksiz_istisna"] == [] and a["bolunmus_tablo"] == [], a
    assert a["belge_sayisi"] >= 20 and not any(str(d).endswith("lab_log.md") for d in bd.documents())
