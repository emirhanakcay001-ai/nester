"""Belgelerdeki ondalıklı sayılar, betiklerin yazdığı bir sonuç sayfasında da geçiyor mu?

Projenin kuralı: belgeye giren her sonuç, bir betiğin ``results/`` altına yazdığı dosyadan gelir. Bu araç projedeki Markdown belgelerini tarar ve
içlerindeki her ondalıklı sayıyı (``52,2`` gibi) ``results/`` altındaki sonuç sayfalarında (``*.md``) arar: aynı yazılışla ya da daha çok
basamaklı bir sayının yuvarlanmış hâli olarak (``44,9`` ← ``44,94``). İngilizce belgelerde (``*.en.md``) ondalık noktadır; model adına yapışık sürüm
numaraları (``Qwen3.5``, ``Granite 4.1``) sayı sayılmaz.

Denetim tek yönlüdür. Bir sayının sonuç sayfasında geçmesi, doğru yerde kullanıldığını göstermez (yüzlerce sayfa vardır; rastlantı olabilir).
Hiçbir sayfada geçmemesi ise ya bir yazım hatasını, ya eskimiş bir sayıyı, ya da sonuç olmayan bir sayıyı (ücret, bakiye gibi) gösterir.
Sonuncular ``araclar/sayi_istisnalari.txt`` dosyasına nedeniyle yazılır (``belge | sayı | neden``); kullanılmayan istisna da hata sayılır.

    python araclar/sayi_denetimi.py            # çıkış kodu 1: karşılıksız sayı ya da kullanılmayan istisna var
"""
from __future__ import annotations

import bisect
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from belge_denetimi import documents  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
EXCEPTIONS = Path(__file__).with_name("sayi_istisnalari.txt")
# Ondalık virgüllü sayı. İki nokta üst üste komşuluğu dışarıda bırakılır: "9:3,3:2,3:1" bir sayı dizisi değil, bölük tarifidir.
NUM = re.compile(r"(?<![\d,.:])(\d+,\d+)(?![\d:]|,\d)")


NUM_EN = re.compile(r"(?<![\w.:/-])(\d+\.\d+)(?![\w.])")  # İngilizce yazım; "Granite 4.1" gibi adlar aşağıda ayıklanır
MODEL_EN = re.compile(r"\b(?:Apertus|Granite|TinyLlama|StableLM|Pleias) \d+(?:\.\d+)?|arXiv:\d+\.\d+")


def numbers_en(text: str) -> list[str]:
    """İngilizce metindeki ondalıklı sayılar, sonuç sayfalarının yazılışıyla (virgüllü)."""
    return list(dict.fromkeys(m.group(1).replace(".", ",") for m in NUM_EN.finditer(MODEL_EN.sub(" ", text))))


def numbers(text: str) -> list[str]:
    """Metindeki ondalıklı sayılar, geçtikleri sırayla ve yinelenmeden."""
    return list(dict.fromkeys(m.group(1) for m in NUM.finditer(text)))


def corpus(root: Path) -> dict[str, str]:
    """Sonuç sayfalarında geçen her sayı → ilk geçtiği sayfa."""
    out: dict[str, str] = {}
    for p in sorted(root.rglob("*.md")):
        for t in numbers(p.read_text(encoding="utf-8", errors="replace")):
            out.setdefault(t, p.as_posix())
    return out


def rounded(token: str, values: list[float]) -> bool:
    """``token``, sıralı ``values`` içindeki bir sayının aynı basamağa yuvarlanmış hâli mi?"""
    d, v = len(token.split(",")[1]), float(token.replace(",", "."))
    half = 0.5 * 10 ** -d + 1e-12
    i = bisect.bisect_left(values, v - half)
    while i < len(values) and values[i] <= v + half:
        if f"{values[i]:.{d}f}" == f"{v:.{d}f}":
            return True
        i += 1
    return False


def exceptions(path: Path) -> dict[tuple[str, str], str]:
    """İstisna dosyası: ``belge | sayı | neden``. Nedeni olmayan satır kabul edilmez."""
    out: dict[tuple[str, str], str] = {}
    if not path.exists():
        return out
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = [x.strip() for x in line.split("|", 2)]
        if len(parts) != 3 or not all(parts):
            raise ValueError(f"{path.name}:{n}: 'belge | sayı | neden' biçiminde olmalı")
        out[(parts[0], parts[1])] = parts[2]
    return out


def check(docs: dict[str, str], pages: dict[str, str], allowed: dict[tuple[str, str], str]) -> tuple[list[tuple[str, str]], list[tuple[str, str]], int]:
    """(karşılıksız sayılar, kullanılmayan istisnalar, bakılan sayı adedi). ``docs``: belge adı → metni."""
    values = sorted({float(t.replace(",", ".")) for t in pages})
    missing, used, seen = [], set(), 0
    for name, text in docs.items():
        for t in (numbers_en if name.endswith(".en.md") else numbers)(text):
            seen += 1
            if t in pages or rounded(t, values):
                continue
            if (name, t) in allowed:
                used.add((name, t))
            else:
                missing.append((name, t))
    return missing, sorted(set(allowed) - used), seen


def main(argv: list[str] | None = None, root: Path = ROOT, exc: Path = EXCEPTIONS) -> int:
    pages = corpus(root / "results")
    docs = {d.relative_to(root).as_posix(): d.read_text(encoding="utf-8") for d in documents(root)}
    missing, unused, seen = check(docs, pages, exceptions(exc))
    for name, t in missing:
        print(f"KARŞILIKSIZ  {name}: {t} hiçbir sonuç sayfasında geçmiyor (yazım hatası, eskimiş sayı ya da sonuç olmayan bir sayı)")
    for name, t in unused:
        print(f"KULLANILMIYOR  {exc.name}: '{name} | {t}' satırının karşılığı belgede yok ya da sayı artık sonuç sayfalarında geçiyor; satırı sil")
    print(f"{len(docs)} belge, {seen} ondalıklı sayı, {len(pages)} farklı sayı içeren sonuç sayfaları; karşılıksız: {len(missing)}; kullanılmayan istisna: {len(unused)}")
    return 1 if missing or unused else 0


if __name__ == "__main__":
    sys.exit(main())
