"""Sonuç gezgini: sayılar kaynak dosyadan aynen mi geçiyor, koşunun türü klasörden mi okunuyor, sayfa tek başına mı çalışıyor, eskiyince fark ediliyor mu?"""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("sonuc_gezgini", ROOT / "araclar" / "sonuc_gezgini.py")
sg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sg)

CSV = """model,n_params,task,siblings,contrast,k,seeds,estimate,lo,hi,geometry_only
buyuk,838000000,en_number,5,spread,0,5,0.5,0.4,0.6,
kucuk,124000000,en_number,5,spread,0,2,0.9964,,,-0.2
kucuk,124000000,en_number,5,own,16,5,0.847,0.6,1.094,
"""


def z(mean: float) -> dict:
    return {"by_cell": {"mean": mean, "lo": mean - 1, "hi": mean + 1}, "by_family": {"mean": mean, "lo": mean - 2, "hi": mean + 2}}


def quad_file(folder: Path) -> Path:
    eye = lambda k, m: {"kind": k, "n_cells": 2, "n_families": 1, "at_erase": z(m), "at_peak": z(m + 10), "at_end": z(m + 5)}  # noqa: E731
    eye_j = lambda k: {"kind": k, "jloss_erase": z(0.4), "jloss_peak": z(1.1), "jloss_end": z(0.9)}  # noqa: E731
    group = lambda kind_, rule, v: {"panel": kind_, "kind": kind_, "rule": rule, "base": 3.5, "at_erase": v, "at_peak": v + 10, "at_end": v + 5,  # noqa: E731
                                    "jloss_erase": 0.4, "jloss_peak": 1.1, "jloss_end": 0.9}
    data = {"quadrants": [eye("dil:benzer", 40.123456789), eye("kardes", 80.0)], "quadrants_j": [eye_j("dil:benzer"), eye_j("kardes")],
            "cells": [{"model": "m</script>", "task": "en_number", "groups": [group("kardes", "en_number", 81.25), group("dil:benzer", "es_number", 39.0625),
                                                                           group("gercek", "en_number", 12.0)]}]}
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "k9_tablo.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def path_file(folder: Path) -> Path:
    g = lambda kind_, peak: {"kind": kind_, "base": 2.0, "at_erase": 10.0, "at_peak": peak, "at_end": 4.5}  # noqa: E731
    data = {"landmarks": [{"model": "b", "task": "tr_harmony", "dokun": "plural", "n_seeds": 3,
                           "groups": {"dil:hu_harmony": g("dil:benzer", 20.0), "kardes": g("kardes", 90.0), "gercek": g("gercek", None)}},
                          {"model": "a", "task": "en_number", "dokun": "be_present", "n_seeds": 3, "groups": {"kardes": g("kardes", 95.5)}}]}
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "doz_beceri.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def bench_file(folder: Path) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "karsitlik.csv"
    path.write_text(CSV, encoding="utf-8")
    return path


def embedded(text: str) -> dict:
    start = text.index('<script id="veri" type="application/json">') + len('<script id="veri" type="application/json">')
    return json.loads(text[start:text.index("</script>", start)])


def test_quadrants_come_from_the_file_unchanged(tmp_path):
    d = sg.quad_set(quad_file(tmp_path / "dev"))
    assert [e["kind"] for e in d["gozler"]] == ["kardes", "dil:benzer"]  # çözümlemedeki göz sırası; dosyadaki sıra değil
    eye = d["gozler"][1]["duraklar"]
    assert eye["at_erase"] == {"ort": 40.123456789, "lo": 39.123456789, "hi": 41.123456789, "alo": 38.123456789, "ahi": 42.123456789}  # yuvarlama yok
    assert eye["jloss_peak"]["ort"] == 1.1
    assert sorted(p["kind"] for p in d["noktalar"]) == ["dil:benzer", "kardes"]  # göze girmeyen grup (gerçek kelimeler) nokta olmaz
    dot = next(p for p in d["noktalar"] if p["kind"] == "dil:benzer")
    assert (dot["at_peak"], dot["base"], dot["olculenadi"], dot["duzeltilenadi"]) == (49.0625, 3.5, "İspanyolca sayı uyumu", "İngilizce sayı uyumu")


def test_run_kind_is_read_from_the_folder(tmp_path):
    assert sg.quad_set(quad_file(tmp_path / "dev" / "k9"))["tur"] == "geliştirme koşuları"
    assert sg.quad_set(quad_file(tmp_path / "bench-confirm" / "doz"))["tur"] == "doğrulayıcı koşu"
    assert sg.payload([], [], [], verdict=tmp_path / "yok.md")["durum"] == sg.NO_RUN
    (tmp_path / "karar.md").write_text("x", encoding="utf-8")
    assert sg.payload([], [], [], verdict=tmp_path / "karar.md")["durum"] == sg.RUN


def test_path_view_sorts_cells_and_skips_groups_without_landmarks(tmp_path):
    d = sg.path_set(path_file(tmp_path))
    assert [c["model"] for c in d["hucreler"]] == ["a", "b"]
    b = d["hucreler"][1]
    assert [g["ad"] for g in b["gruplar"]] == ["kardes", "dil:hu_harmony"]  # en kötü anı olmayan grup yok; sıra çözümlemedeki tür sırası
    assert (b["gruplar"][1]["kuraladi"], b["gruplar"][1]["at_peak"], b["gruplar"][0]["kuraladi"]) == ("Macarca ünlü uyumu", 20.0, None)


def test_bench_view_matches_the_table_script(tmp_path):
    d = sg.bench_set(bench_file(tmp_path))
    models = d["gorevler"][0]["modeller"]
    assert [m["model"] for m in models] == ["kucuk", "buyuk"]  # küçükten büyüğe
    assert models[0]["olcu"]["spread"] == {"k": "0", "estimate": 0.9964, "lo": None, "hi": None, "seeds": 2}
    assert models[0]["olcu"]["own"]["estimate"] == 0.847 and models[1]["olcu"]["own"] is None  # ölçülmeyen karşıtlık boş kalır
    assert [o["anahtar"] for o in d["olculer"]] == ["spread", "own", "spill"]


def test_page_is_self_contained_and_survives_markup_in_names(tmp_path):
    data = sg.payload([quad_file(tmp_path / "dev")], [path_file(tmp_path)], [bench_file(tmp_path)], verdict=tmp_path / "yok.md")
    text = sg.page(data)
    assert embedded(text) == data  # gömülen veri, </script> içeren model adına karşın aynen geri okunuyor
    assert text.count("</script>") == 2
    for outside in ("https://", "<link", " src=", "@import", "url("):
        assert outside not in text  # ağdan hiçbir şey istemez


def test_tool_view_reads_the_records_and_skips_unfinished_ones(tmp_path):
    from test_arac_karar import dar, kayit

    for ad, r in (("a_t0", kayit("yeni-1b")), ("b_t0", dar(0, 0)), ("c_t0", kayit("yeni-1b", yon="onar", once=20.0, gercek=100.0))):
        r["istek"] |= {"kural": "en_number", "bicim": "be_present"}
        r["karar"]["kardes_korunur"] = r["istek"]["kapsam"] == "bicim"
        r["bildirim"] = {"n_params": 1e9}
        r["enerji"]["toplam"] = {"ongoru_sifir": {"joule": 64.2}, "duzeltme": {"joule": None}}
        (tmp_path / f"{ad}.json").write_text(json.dumps(r), encoding="utf-8")
    (tmp_path / "d_t0.json").write_text("{}", encoding="utf-8")  # yarım kayıt
    d = sg.tool_set(tmp_path)
    assert len(d["hucreler"]) == 3 and d["tur"] == "aracın ön kayıtlı sınaması"
    c = next(x for x in d["hucreler"] if x["yon"] == "ters" and not x["dar"])
    g = {x["ad"]: x for x in c["gruplar"]}
    assert set(g) == {"Aynı kuralın öteki biçimleri", "İspanyolca özne–fiil uyumu"}  # bilinmeyen kural ve istisna grubu yok
    assert g["İspanyolca özne–fiil uyumu"] | {"base": 0} == {"ad": "İspanyolca özne–fiil uyumu", "kendi": False, "base": 0, "ong": 20.0, "lo": 15.0, "hi": 25.0, "sifir": 20.0, "yalin": 20.0, "arac": 2.0, "korunan": True}
    assert c["joule"] == {"ongoru_sifir": 64, "ongoru_prova": None, "duzeltme": None} and c["bicim"] == "are/is"
    assert next(x for x in d["hucreler"] if x["dar"])["gruplar"][0]["korunan"] is True
    (tmp_path / "bos").mkdir()
    assert sg.tool_set(tmp_path / "bos") is None and sg.payload([], [], [], tools=[tmp_path / "bos"])["arac"] == []


def test_missing_sources_drop_their_view(tmp_path):
    data = sg.payload([tmp_path / "yok.json"], [path_file(tmp_path)], [], verdict=tmp_path / "yok.md")
    assert (data["dortgoz"], len(data["yol"]), data["takim"]) == ([], 1, [])


def test_check_mode_detects_a_stale_page(tmp_path, capsys):
    q, p, b, out = quad_file(tmp_path / "dev"), path_file(tmp_path), bench_file(tmp_path), tmp_path / "sayfa.html"
    args = ["--dortgoz", str(q), "--yol", str(p), "--takim", str(b), "--cikti", str(out)]
    assert sg.main(args + ["--denetle"]) == 1  # sayfa yok
    assert sg.main(args) == 0 and sg.main(args + ["--denetle"]) == 0
    b.write_text(CSV.replace("0.847", "0.848"), encoding="utf-8")
    assert sg.main(args + ["--denetle"]) == 1  # kaynak değişti, sayfa eskidi
    assert "ESKİMİŞ" in capsys.readouterr().out


def test_template_has_one_placeholder():
    assert sg.TEMPLATE.read_text(encoding="utf-8").count(sg.MARK) == 1
    try:
        sg.page({}, template="yer tutucu yok")
    except ValueError:
        return
    raise AssertionError("yer tutucusuz şablon kabul edildi")


def test_repo_page_is_fresh():
    """Depodaki sayfa varsa kaynak dosyalarla aynı olmalı: tablo yenilenince sayfa da yenilenir (elle sayı kopyalanmaz)."""
    if sg.OUT.exists():
        assert sg.main(["--denetle"]) == 0
