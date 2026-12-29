"""Sayfa düzeni: hücre adındaki dikey çizgi tabloyu bölmüyor mu; sayılar, kod blokları ve başlık ayracı aynen kalıyor mu?"""
import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("sayfa_duzeni", ROOT / "analysis" / "sayfa_duzeni.py")
sd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sd)

PAGE = """# Sayfa

Kök: `/kok/proje/results/dev`. D1: m1|en_number: 96,6; m2|es_number→en_number: −1,0.

| Hücre | Değer | Not |
|---|---|---|
| m1|en_number|be | 1,5 | a\\|b |
| m2 | 2,5 | - |

```
a|b
```
"""


def test_names_with_pipes_no_longer_break_the_table():
    new = sd.tidy(PAGE, Path("/kok/proje"))
    assert sd.broken_rows(PAGE) == [7] and sd.broken_rows(new) == []
    assert "| m1 · en_number · be | 1,5 | a\\|b |" in new and "m2 · es_number→en_number: −1,0" in new and "`results/dev`" in new
    assert "\n|---|---|---|\n" in new and "```\na|b\n```" in new  # başlık ayracı ve kod bloğu olduğu gibi
    assert sd.tidy(new, Path("/kok/proje")) == new  # ikinci kez çalışınca değişmez
    assert re.findall(r"\d+,\d+", new) == re.findall(r"\d+,\d+", PAGE)


def test_negative_numbers_get_a_minus_sign_but_dates_and_names_do_not():
    old = "fark -4,1 [-5,1; -3,1] · -0 → -2; 2026-12-28; be-1; 100-104; `--x -3`; Qwen3-0.6B | -7,0 |"
    assert sd.tidy(old) == "fark −4,1 [−5,1; −3,1] · 0 → −2; 2026-12-28; be-1; 100-104; `--x -3`; Qwen3-0.6B | −7,0 |"


def test_the_result_pages_of_this_repository_have_no_broken_table():
    bad = [f"{p.relative_to(ROOT)}:{k}" for p in sorted((ROOT / "results").rglob("*.md")) for k in sd.broken_rows(p.read_text(encoding="utf-8"))]
    assert bad == []
