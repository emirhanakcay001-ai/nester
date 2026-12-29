"""Anlatım sayfası: tek dosya mı (görseller gömülü, dış kaynak yok), içindekiler başlıklarla eşleşiyor mu, yazılmamış bölüm söyleniyor mu?"""
import importlib.util
import re
from pathlib import Path

import pytest

pytest.importorskip("markdown_it")
ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("anlatim_sayfa", ROOT / "araclar" / "anlatim_sayfa.py")
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)

PNG = bytes.fromhex("89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6360000002000001e221bc330000000049454e44ae426082")
TEXT = """# Başlık: Çığ gibi

> Giriş notu.

## 1. Şişe ve ığdır

Bir paragraf ve `kod`.

| A | B |
|---|---|
| 1 | 2 |

![Görselin açıklaması](gorseller/a.png)

![Olmayan](gorseller/yok.png)

## 2. Sonuç

<!-- SONUÇ -->

## 2. Sonuç
"""


def test_page_is_a_single_file_with_embedded_figures(tmp_path):
    (tmp_path / "gorseller").mkdir()
    (tmp_path / "gorseller" / "a.png").write_bytes(PNG)
    page, missing = sp.render(TEXT, tmp_path, "alt not")
    assert missing == ["gorseller/yok.png"]  # gömülemeyen görsel adıyla bildirilir
    assert 'src="data:image/png;base64,' in page and "<figcaption>Görselin açıklaması</figcaption>" in page
    assert not re.search(r'(src|href)="https?://', page) and "<script" not in page  # dış kaynak ve betik yok
    assert '<html lang="tr">' in page and "<title>Başlık: Çığ gibi</title>" in page and "alt not" in page
    assert '<div class="tablo"><table>' in page


def test_contents_match_the_headings_and_ids_are_unique(tmp_path):
    page, _ = sp.render(TEXT, tmp_path)
    ids = re.findall(r'<h2 id="([^"]+)"', page)
    assert ids == ["1-sise-ve-igdir", "2-sonuc", "2-sonuc-2"]  # Türkçe harfler sadeleşir; aynı ad ikinci kez gelirse ayrışır
    assert re.findall(r'<li><a href="#([^"]+)"', page) == ids
    assert page.index("<nav>") > page.index("</h1>")


def test_unwritten_section_is_said_plainly_not_left_blank(tmp_path):
    page, _ = sp.render(TEXT, tmp_path)
    assert "Bu bölüm henüz yazılmadı" in page and "&lt;!--" not in page and "<!--" not in page


def test_the_real_document_renders_with_every_section_in_the_contents():
    text = sp.SRC.read_text(encoding="utf-8")
    page, missing = sp.render(text, sp.SRC.parent)
    assert missing == []
    heads = [h for h in re.findall(r"^## (.+)$", text, flags=re.M)]
    assert len(heads) >= 10 and re.findall(r'<li><a href="#[^"]+">([^<]+)</a></li>', page) == [sp.html.escape(h) for h in heads]


def test_markers_of_a_script_written_section_do_not_show_and_are_not_called_unwritten(tmp_path):
    text = "# Başlık\n\n## 1. Bölüm\n\n<!-- SONUÇ:BAŞ (bu bölümü bir betik yazar; elle düzenlenmez) -->\n\n| a | b |\n|---|---|\n| m1\\|k1 | 2 |\n\n<!-- SONUÇ:SON -->\n\nson söz\n"
    page, _ = sp.render(text, tmp_path)
    assert "Bu bölüm henüz yazılmadı" not in page and "BAŞ" not in page and "<!--" not in page and "&lt;!--" not in page
    assert "<td>m1|k1</td>" in page and "son söz" in page  # kaçış işaretli çizgi tek hücrede kalır
