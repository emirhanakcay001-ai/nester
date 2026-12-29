"""Sonuç sayfalarının son düzeni: betiklerin yazdığı Markdown sayfalarında tablolar doğru görünsün, bilgisayara özgü yollar kalmasın.

Çözümleme betikleri hücre adlarını ``model|kural|biçim`` diye yazar; dikey çizgi, tablo satırını fazladan sütuna böler. Bu betik o çizgiyi orta noktaya
çevirir (``model · kural · biçim``), eksi sayıları eksi işaretiyle yazar (−4,1) ve proje klasörünün tam yolunu kısaltır. Sayıların değerine ve cümlelere
dokunmaz; ikinci kez çalışınca hiçbir şey değiştirmez.
Sonuç zincirlerinin son adımıdır (``araclar/resmi_sonuc.py``, ``analysis/k7_ozet.py yenile``).

  python analysis/sayfa_duzeni.py results/bench-confirm results/dev      →  klasörlerin altındaki bütün .md sayfaları (tek sayfa da verilebilir)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULE = re.compile(r"\s*\|?[-:| ]*-[-:| ]*\|?\s*")  # tablonun başlık ayracı: |---|---|
INNER = re.compile(r"(?<=[^\s|\\])\|(?=[^\s|])")  # iki yanı boşluksuz dikey çizgi: sütun ayracı değil, adın parçası
MINUS = re.compile(r"(?<![^\s\[(;·])-(?=\d)")  # sayının önündeki kısa çizgi (tarih, aralık ve model adlarındaki çizgiler değil)


def _line(line: str) -> str:
    """Tek satır: ters tırnak içindeki metin (kod, dosya adı) olduğu gibi kalır; sıfıra yuvarlanmış eksi sayı ("-0") sıfır yazılır."""
    parts = INNER.sub(" · ", line).split("`")
    parts[::2] = [MINUS.sub("−", re.sub(r"(?<![^\s\[(;·])-0(?![\d,.])", "0", x)) for x in parts[::2]]
    return "`".join(parts)


def tidy(text: str, root: Path = ROOT) -> str:
    """Sayfanın düzenlenmiş hâli. Kod blokları (```) olduğu gibi kalır."""
    out, code = [], False
    for line in text.replace(f"{root}/", "").split("\n"):
        code ^= line.startswith("```")
        out.append(line if code or RULE.fullmatch(line) else _line(line))
    return "\n".join(out)


def broken_rows(text: str) -> list[int]:
    """Sütun sayısı başlığınkinden farklı tablo satırları (1'den başlayan satır numaraları)."""
    L, out = text.split("\n"), []
    width = lambda x: len(re.sub(r"\\\|", "", x.strip()).strip("|").split("|"))  # noqa: E731
    for i in range(1, len(L)):
        if "|" in L[i] and RULE.fullmatch(L[i]) and L[i - 1].lstrip().startswith("|"):
            j = i + 1
            while j < len(L) and L[j].lstrip().startswith("|"):
                j += 1
            out += [k + 1 for k in (i - 1, *range(i + 1, j)) if width(L[k]) != width(L[i])]
    return out


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        raise SystemExit(__doc__)
    pages, changed, bad = 0, 0, []
    for page in sorted({p for a in args for p in ([Path(a)] if Path(a).is_file() else Path(a).rglob("*.md"))}):
        old = page.read_text(encoding="utf-8")
        new = tidy(old)
        pages, changed = pages + 1, changed + (new != old)
        if new != old:
            page.write_text(new, encoding="utf-8")
        bad += [f"{page}:{k}" for k in broken_rows(new)]
    print(f"{pages} sayfa; düzenlenen: {changed}; sütunu uymayan tablo satırı: {len(bad)}")
    for x in bad[:20]:
        print("  " + x)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
