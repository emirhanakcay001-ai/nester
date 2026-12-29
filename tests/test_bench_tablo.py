"""SpreadBench sonuç tablosu: karşıtlık dosyasındaki sayılar aynen mi yazılıyor; eksik karşıtlık, az tohum ve başka k doğru gösteriliyor mu?"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("bench_tablo", ROOT / "analysis" / "bench_tablo.py")
bt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bt)

CSV = """model,n_params,task,siblings,contrast,k,seeds,estimate,lo,hi,geometry_only
kucuk,124000000,en_number,5,spread,0,5,0.9964,0.9912,1.0016,-0.2
kucuk,124000000,en_number,5,own,16,5,0.847,0.6,1.094,
kucuk,124000000,en_number,5,spill,16,5,0.0527,0.02,0.085,
buyuk,838000000,en_number,5,spread,0,2,0.5,,,
buyuk,838000000,en_number,5,own,1,5,0.11,0.05,0.17,
buyuk,838000000,en_number,5,own,4,5,0.12,0.06,0.18,
dilli,400000000,tr_harmony,4,spread,0,5,0.51,0.35,0.66,
dilli,400000000,yeni_gorev,4,spread,0,5,0.2,0.1,0.3,
"""


def test_numbers_are_written_as_in_the_file(tmp_path):
    (tmp_path / "results" / "dev").mkdir(parents=True)
    src = tmp_path / "results" / "dev" / "karsitlik.csv"
    src.write_text(CSV, encoding="utf-8")
    md = bt.markdown(src)
    assert md.startswith("# SpreadBench sonuç tablosu (geliştirme koşuları)") and "3 model, 4 hücre" in md
    assert "| kucuk | 124 | 5 | 1,00 [0,99; 1,00] (5 tohum) | 0,85 [0,60; 1,09] (5 tohum) | 0,05 [0,02; 0,09] (5 tohum) |" in md
    assert "| buyuk | 838 | 5 | 0,50 [aralık yok] (2 tohum) | 0,12 [0,06; 0,18] (5 tohum; k = 4) | – |" in md  # az tohumda aralık yok; k = 16 yoksa eldeki en büyük k, adıyla; eksik karşıtlık çizgi
    assert md.index("| kucuk |") < md.index("| buyuk |") and md.index("## İngilizce sayı uyumu") < md.index("## Türkçe ünlü uyumu")  # küçükten büyüğe; görev sırası sabit
    assert "Tabloda adı tanımlı olmayan görevler: `yeni_gorev`." in md
    assert bt.main([str(src)]) == 0 and (src.parent / "karsitlik_tablo.md").read_text(encoding="utf-8") == md


def test_confirmatory_folder_is_labelled_as_such(tmp_path):
    (tmp_path / "results" / "bench-confirm").mkdir(parents=True)
    src = tmp_path / "results" / "bench-confirm" / "karsitlik.csv"
    src.write_text(CSV, encoding="utf-8")
    assert bt.markdown(src).startswith("# SpreadBench sonuç tablosu (doğrulayıcı koşu)")


def test_the_development_table_in_this_repository_matches_its_source():
    src = ROOT / "results" / "bench-dev2" / "karsitlik_birlesik.csv"
    out = src.with_name("karsitlik_birlesik_tablo.md")
    assert out.is_file() and out.read_text(encoding="utf-8") == bt.markdown(src)  # kaynak değişirse tablo yeniden yazılmalı
