"""Tamlık denetimi: başlanmış her hücrede çekirdek takımın hangi işleri eksik?

Bellek yetmezliği yüzünden silinen ve hiçbir kuyruk satırının yeniden denemediği işler sessizce eksik kalabilir; bu betik onları gösterir.
Kaydı olan bir işin eski ``.failed.json`` kopyası eksik sayılmaz.

Kullanım: python analysis/eksik.py results/bench-dev [--seeds 0-4] [--suite core]   → eksik varsa çıkış kodu 1
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from nester.bench.editors import parse
from nester.bench.run import SUITES, expand, seeds_of, slug


def expected(names: list[str], suite: str, seeds: list[int]) -> list[str]:
    """Koşucunun aynı takım ve tohumlarla üreteceği kayıt adları (`names[0]` dokunulan biçimdir)."""
    return [f"{slug(e)}__s{sd}" for sd in seeds for e in expand(SUITES[suite], names[1:]) if parse(e)[0] in ("lora", "random") or sd == seeds[0]]


def missing(root: Path, suite: str = "core", seeds: list[int] | None = None) -> dict[str, dict]:
    """Her hücrede beklenip de kaydı bulunmayan ya da başarısız olan işler."""
    out = {}
    for sess in sorted(root.glob("*/*/_session.json")):
        d = sess.parent
        exp = expected([f["name"] for f in json.loads(sess.read_text())["forms"]], suite, seeds or list(range(5)))
        no = [n for n in exp if not (d / f"{n}.json").exists()]
        out[f"{d.parent.name}/{d.name}"] = {"beklenen": len(exp), "eksik": no, "hatali": [n for n in no if (d / f"{n}.failed.json").exists()]}
    return out


def nonfinite(root: Path) -> dict[str, int]:
    """Ham puanlarında sayı olmayan (NaN, sonsuz) değer bulunan kayıtlar → bozuk satır sayısı.

    16 bitte taşan tek bir puan eşiği NaN yapar ve J'yi yanlışlıkla 0 gösterir (25.12.2026'da SmolLM2-360M · Türkçe taramasında görüldü).
    """
    import numpy as np

    out = {}
    for f in sorted(root.rglob("*.npz")):
        try:
            s = np.load(f)["s"]
        except KeyError:  # başka biçimde eski dosya
            continue
        bad = int((~np.isfinite(s)).reshape(len(s), -1).any(1).sum())
        if bad:
            out[str(f.relative_to(root))] = bad
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", type=Path)
    ap.add_argument("--suite", default="core", choices=sorted(SUITES))
    ap.add_argument("--seeds", default="0-4")
    a = ap.parse_args()
    r = missing(a.root, a.suite, seeds_of(a.seeds))
    for k, v in r.items():
        print(f"{'tamam' if not v['eksik'] else 'EKSİK':6s} {k:40s} {v['beklenen'] - len(v['eksik'])}/{v['beklenen']}" + (f"  (hatalı {len(v['hatali'])})" if v["hatali"] else ""))
    n = sum(len(v["eksik"]) for v in r.values())
    print(f"toplam eksik: {n}")
    bad = nonfinite(a.root)
    for k, v in bad.items():
        print(f"BOZUK  {k}: {v} satırda sayı olmayan puan (16 bit taşması olabilir; 32 bitte yeniden koş)")
    print(f"sayı olmayan puan içeren kayıt: {len(bad)}")
    return int(n > 0 or bool(bad))


if __name__ == "__main__":
    raise SystemExit(main())
