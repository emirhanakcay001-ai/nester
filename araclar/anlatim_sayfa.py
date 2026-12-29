"""Anlatım belgesini tek dosyalık bir sayfaya çevirir: çift tıklayınca tarayıcıda açılır, görseller içine gömülüdür, internet istemez.

  python araclar/anlatim_sayfa.py   →  anlatim/NESTER_nedir.html

Kaynak ``anlatim/NESTER_nedir.md`` dosyasıdır; sayfa ondan üretilir ve elle düzenlenmez (metni değiştirmek için kaynağı değiştir, betiği yeniden çalıştır).
Hiçbir sayı üretmez ve değiştirmez. Kaynakta henüz yazılmamış bir bölüm varsa (``<!-- AD -->`` işareti) sayfada o bölümün yazılmadığı söylenir.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "anlatim" / "NESTER_nedir.md"
PENDING = "*(Bu bölüm henüz yazılmadı: doğrulayıcı deney bitince yazılacak.)*"
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml", ".gif": "image/gif"}
CSS = """
:root{color-scheme:light dark;--bg:#fdfdfc;--fg:#1c1c1a;--muted:#5d5d58;--line:#dcdcd6;--accent:#1f5fa8;--soft:#f3f3ef}
@media (prefers-color-scheme:dark){:root{--bg:#161617;--fg:#e6e6e3;--muted:#a6a6a0;--line:#3a3a3c;--accent:#7fb2ee;--soft:#222224}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
main{max-width:46rem;margin:0 auto;padding:2.5rem 1.25rem 5rem}
h1{font-size:1.9rem;line-height:1.25;margin:0 0 1rem}
h2{font-size:1.4rem;line-height:1.3;margin:2.6rem 0 .6rem;padding-top:1rem;border-top:1px solid var(--line)}
h3{font-size:1.12rem;margin:1.8rem 0 .4rem}
a{color:var(--accent)}
blockquote{margin:1rem 0;padding:.6rem 1rem;border-left:4px solid var(--line);background:var(--soft);color:var(--muted)}
blockquote p{margin:.3rem 0}
code{font:.88em ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:var(--soft);padding:.1em .3em;border-radius:4px;overflow-wrap:anywhere}
pre{background:var(--soft);padding:.8rem 1rem;border-radius:8px;overflow-x:auto}
pre code{background:none;padding:0;overflow-wrap:normal}
.tablo{overflow-x:auto;margin:1rem 0}
table{border-collapse:collapse;font-size:.93rem;min-width:100%}
th,td{border-bottom:1px solid var(--line);padding:.45rem .6rem;text-align:left;vertical-align:top}
th{border-bottom:2px solid var(--line)}
figure{margin:1.5rem 0;text-align:center}
figure img{max-width:100%;height:auto;background:#fff;border:1px solid var(--line);border-radius:8px}
figcaption{font-size:.88rem;color:var(--muted);margin-top:.4rem}
nav{background:var(--soft);border-radius:10px;padding:.8rem 1.2rem;margin:1.5rem 0}
nav strong{display:block;margin-bottom:.2rem}
nav ul{list-style:none;margin:0;padding:0;columns:2;column-gap:2rem}
nav li{margin:.15rem 0;break-inside:avoid}
footer{margin-top:3rem;padding-top:1rem;border-top:1px solid var(--line);font-size:.85rem;color:var(--muted)}
@media (max-width:560px){nav ul{columns:1}body{font-size:16px}}
@media print{body{font-size:11pt}nav{display:none}a{color:inherit;text-decoration:none}main{max-width:none;padding:0}}
"""
ASCII = str.maketrans("çğıöşüâîû", "cgiosuaiu")


def slug(text: str) -> str:
    """Başlıktan sayfa içi bağlantı adı (Türkçe harfler sadeleştirilir)."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower().replace("İ", "i").replace("i̇", "i").translate(ASCII)).strip("-") or "bolum"


def render(text: str, base: Path, note: str = "") -> tuple[str, list[str]]:
    """Markdown metninden tek dosyalık sayfa. Dönen: (sayfa, gömülemeyen görsellerin yolları). ``base``: görsel yollarının göreli olduğu klasör."""
    try:
        from markdown_it import MarkdownIt
    except ImportError:  # deney kodunun bağımlılığı değildir; yalnız bu sayfayı üretmek için gerekir
        raise SystemExit("markdown-it-py kurulu değil: uv pip install --python .venv/bin/python markdown-it-py")
    text = re.sub(r"<!--[^>]*?:(?:BAŞ|SON)[^>]*?-->\n?", "", text)  # betiğin yazdığı bölümün baş ve son işaretleri: sayfada görünmez
    text = re.sub(r"<!--\s*[^>]*?-->", PENDING, text)
    md = MarkdownIt("commonmark", {"html": False}).enable("table")
    tokens, toc, missing, used = md.parse(text), [], [], set()
    title = "NEŞTER"
    for i, t in enumerate(tokens):
        if t.type == "heading_open":
            name = "".join(c.content for c in tokens[i + 1].children or [] if c.type in ("text", "code_inline"))
            sid = slug(name)
            while sid in used:
                sid += "-2"
            used.add(sid)
            t.attrSet("id", sid)
            if t.tag == "h1":
                title = name
            elif t.tag == "h2":
                toc.append((sid, name))
        for c in t.children or []:
            if c.type == "image":
                src = str(c.attrGet("src") or "")
                f = base / src
                if not re.match(r"[a-z]+:", src) and f.is_file() and f.suffix.lower() in MIME:
                    c.attrSet("src", f"data:{MIME[f.suffix.lower()]};base64,{base64.b64encode(f.read_bytes()).decode()}")
                else:
                    missing.append(src)
    body = md.renderer.render(tokens, md.options, {})
    body = re.sub(r'<p>(<img [^>]*?alt="([^"]*)"[^>]*>)</p>', r"<figure>\1<figcaption>\2</figcaption></figure>", body)
    body = body.replace("<table>", '<div class="tablo"><table>').replace("</table>", "</table></div>")
    nav = "<nav><strong>İçindekiler</strong><ul>" + "".join(f'<li><a href="#{s}">{html.escape(n)}</a></li>' for s, n in toc) + "</ul></nav>"
    body = body.replace("</h1>", "</h1>\n" + nav, 1) if toc else body
    page = (f'<!DOCTYPE html>\n<html lang="tr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f"<title>{html.escape(title)}</title>\n<style>{CSS}</style>\n</head>\n<body>\n<main>\n{body}"
            f"<footer>{html.escape(note)}</footer>\n</main>\n</body>\n</html>\n")
    return page, missing


def day(d: dt.date) -> str:
    """Türkçe tarih: 28 Aralık 2026."""
    return f"{d.day} {('Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık')[d.month - 1]} {d.year}"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--kaynak", type=Path, default=SRC)
    ap.add_argument("--cikti", type=Path, default=None, help="olağan: kaynağın yanında, .html uzantısıyla")
    a = ap.parse_args(argv)
    out = a.cikti or a.kaynak.with_suffix(".html")
    note = f"NEŞTER · {day(dt.date.today())}. Kaynak: {a.kaynak.name}; sayfa araclar/anlatim_sayfa.py ile üretilir ve elle düzenlenmez. Görseller sayfanın içine gömülüdür."
    page, missing = render(a.kaynak.read_text(encoding="utf-8"), a.kaynak.parent, note)
    out.write_text(page, encoding="utf-8")
    print(f"{out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}: {len(page) // 1024} KB" + (f"; gömülemeyen görsel: {', '.join(missing)}" if missing else ""))
    if PENDING in a.kaynak.read_text(encoding="utf-8") or re.search(r"<!--(?![^>]*:(?:BAŞ|SON))", a.kaynak.read_text(encoding="utf-8")):
        print("UYARI: kaynakta henüz yazılmamış bölüm işareti var; sayfada o bölümlerin yazılmadığı söyleniyor")


if __name__ == "__main__":
    main()
