"""Sıradan metin: Vikipedi cümleleri (CC BY-SA 3.0 ve GFDL). Hiçbiri bir dil modelinin çıktısı değildir.

Cümleler bir kez indirilip ``data/neutral/<dil>.json`` olarak saklanır; iki ayrı parça vardır:
``fit`` (koruma terimi ve LoRA'nın koruma kaybı) ve ``eval`` (yan etki ölçümü). Parçalar farklı maddelerdendir.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

SNAPSHOT = "20231101"
DATA = Path(__file__).resolve().parent.parent / "data" / "neutral"


def pick_sentences(article: str, lo: int = 8, hi: int = 28) -> list[str]:
    """Bir maddeden düzgün cümleler: lo–hi kelime, büyük harfle başlar, noktayla biter, liste/biçim artığı içermez."""
    out = []
    for par in article.split("\n"):
        for s in re.split(r"(?<=[.!?])\s+", par.strip()):
            n = len(s.split())
            if lo <= n <= hi and s[0].isupper() and s[-1] == "." and not re.search(r"[|=\[\]{}<>\\]|http", s):
                out.append(s)
    return out


def load(lang: str) -> dict[str, list[str]]:
    """Bir dilin Vikipedi cümleleri."""
    return json.loads((DATA / f"{lang}.json").read_text(encoding="utf-8"))


def _rows(lang: str, offset: int, length: int = 20) -> list[dict]:
    """Hugging Face veri kümesi satır arayüzünden ``length`` madde (tüm derlemi indirmeden)."""
    import subprocess

    url = f"https://datasets-server.huggingface.co/rows?dataset=wikimedia%2Fwikipedia&config={SNAPSHOT}.{lang}&split=train&offset={offset}&length={length}"
    r = subprocess.run(["curl", "-s", "--retry", "4", "--retry-delay", "3", "--max-time", "40", url], capture_output=True, text=True, check=True)
    return [x["row"] for x in json.loads(r.stdout).get("rows", [])]


def fetch(lang: str, n_fit: int = 200, n_eval: int = 100, per_article: int = 2, stride: int = 997) -> dict:
    """Derlemin farklı yerlerinden (her ``stride`` maddede 20 madde) cümle toplar; madde başına en çok ``per_article`` cümle."""
    sents, titles, offset = [], [], 101
    while len(sents) < n_fit + n_eval + per_article:
        for row in _rows(lang, offset):
            got = pick_sentences(row["text"])[1 : 1 + per_article]
            sents.extend(got)
            titles.extend([row["title"]] * len(got))
        offset += stride
        if offset > 101 + 60 * stride:
            raise RuntimeError(f"{lang}: yeterli cümle bulunamadı ({len(sents)})")
    cut = n_fit
    while cut < len(titles) and titles[cut] == titles[cut - 1]:
        cut += 1  # bir madde iki parçaya bölünmesin
    obj = {"source": f"wikimedia/wikipedia {SNAPSHOT}.{lang}", "licence": "CC BY-SA 3.0, GFDL", "stride": stride, "fit": sents[:cut],
           "eval": sents[cut : cut + n_eval], "titles_fit": sorted(set(titles[:cut])), "titles_eval": sorted(set(titles[cut : cut + n_eval]))}
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / f"{lang}.json").write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    return obj


if __name__ == "__main__":
    import sys

    for lg in sys.argv[1:] or ["tr", "hu", "fi", "en", "es"]:
        o = fetch(lg)
        print(lg, len(o["fit"]), len(o["eval"]), "|", o["eval"][0])
