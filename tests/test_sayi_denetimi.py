"""Sayı denetimi: belgedeki ondalıklı sayı bir sonuç sayfasında geçmiyorsa yakalanıyor mu; yuvarlama, istisna ve bölük tarifi doğru ele alınıyor mu?"""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("sayi_denetimi", ROOT / "araclar" / "sayi_denetimi.py")
sd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sd)


def test_numbers_are_decimal_comma_tokens_only():
    text = "fark +52,2 [43,1; 61,7] puan; 160 adım; 27.12.2026; 22:40; bölük 9:3,3:2,3:1; 1e-3; 0,00011 ve yine 52,2"
    assert sd.numbers(text) == ["52,2", "43,1", "61,7", "0,00011"]  # tam sayı, tarih, saat ve bölük tarifi sayı sayılmaz; yineleme tek geçer


def test_english_pages_use_a_decimal_point():
    text = "by 49.2 [43.7; 56.1] points; Qwen3.5, Granite 4.1 and Apertus 1.1; arXiv:2605.05220; v2.0; 3.4 kilojoules"
    assert sd.numbers_en(text) == ["49,2", "43,7", "56,1", "3,4"]
    assert sd.check({"README.en.md": text}, {"49,2": "k.md", "43,7": "k.md", "56,1": "k.md"}, {})[0] == [("README.en.md", "3,4")]
    assert sd.check({"README.md": text}, {}, {})[2] == 0  # Türkçe belgede nokta ondalık sayılmaz


def test_number_must_appear_on_a_result_page(tmp_path):
    (tmp_path / "results" / "dev").mkdir(parents=True)
    (tmp_path / "results" / "dev" / "ozet.md").write_text("| ortalama | 44,94 | 0,9808 | 7,5 |", encoding="utf-8")
    pages = sd.corpus(tmp_path / "results")
    assert pages["44,94"].endswith("ozet.md")
    docs = {"a.md": "aynen: 7,5; yuvarlanmış: 44,9 ve 0,98; uydurma: 45,1; yanlış yuvarlama: 44,8"}
    missing, unused, seen = sd.check(docs, pages, {})
    assert missing == [("a.md", "45,1"), ("a.md", "44,8")] and unused == [] and seen == 5


def test_rounding_only_goes_from_more_digits_to_fewer():
    values = [0.98, 44.94]
    assert sd.rounded("44,9", values) and sd.rounded("0,98", values)
    assert not sd.rounded("0,981", values) and not sd.rounded("44,95", values)  # belge, sayfadan daha çok basamak yazamaz


def test_exceptions_need_a_reason_and_must_be_used(tmp_path):
    exc = tmp_path / "istisna.txt"
    exc.write_text("# açıklama\n\na.md | 9,59 | Colab'ın saatlik ücreti; sonuç değil\na.md | 1,23 | artık belgede yok\n", encoding="utf-8")
    allowed = sd.exceptions(exc)
    missing, unused, _ = sd.check({"a.md": "ücret 9,59 birim; b.md'de de 9,59 yazsa o ayrı satır ister"}, {}, allowed)
    assert missing == [] and unused == [("a.md", "1,23")]
    assert sd.check({"b.md": "9,59"}, {}, allowed)[0] == [("b.md", "9,59")]  # istisna belgeye özeldir
    exc.write_text("a.md | 9,59 |\n", encoding="utf-8")
    with pytest.raises(ValueError):
        sd.exceptions(exc)


def test_repo_documents_pass():
    """Depodaki belgelerde, hiçbir sonuç sayfasında geçmeyen ve istisna dosyasında açıklanmayan ondalıklı sayı olmamalı."""
    assert sd.main([]) == 0
