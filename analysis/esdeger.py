"""İki koşu klasörü aynı sayıları mı veriyor? (kod özeti değişince, deney davranışının değişmediğini SAYIYLA göstermek için)

Aynı model, görev, tohum ve donanımda yeniden koşulan işlerin ham puanları eski kayıtlarla karşılaştırılır.
Kullanım: python analysis/esdeger.py <eski hücre> <yeni hücre> <çıktı.json>
          python analysis/esdeger.py json <a.json> <b.json> <çıktı.json>     (harita hücresi ya da radar çıktısı; zaman ve enerji alanları dışında)
          python analysis/esdeger.py npz <klasör A> <klasör B> <çıktı.json>   (doz–yanıt kayıtları: aynı adlı .npz dosyalarında öğe öğe puanlar)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np


def compare(old: Path, new: Path) -> dict:
    """Ortak kayıtlar için ham puan farkı, J farkı ve anahtar farkı."""
    ko, kn = (json.loads((d / "_session.json").read_text())["key"] for d in (old, new))
    b0, b1 = np.load(old / "_base.npz"), np.load(new / "_base.npz")
    out = {"old": str(old), "new": str(new), "key_diff": {k: [ko.get(k), kn.get(k)] for k in sorted(set(ko) | set(kn)) if ko.get(k) != kn.get(k)},
           "base": {"shape": list(b0["s"].shape), "max_abs_diff": float(np.abs(b0["s"].astype(float) - b1["s"].astype(float)).max()), "labels_equal": bool((b0["y"] == b1["y"]).all())}, "jobs": {}}
    for f in sorted(new.glob("*__s*.json")):
        if f.name.endswith(".failed.json") or not (old / f.name).exists():
            continue
        s0, s1 = (np.load((d / f.name).with_suffix(".npz"))["s"].astype(float) for d in (old, new))
        r0, r1 = (json.loads((d / f.name).read_text()) for d in (old, new))
        j0, j1 = (np.array(list(r["result"]["j"].values())) for r in (r0, r1))
        out["jobs"][f.stem] = {"max_abs_score_diff": float(np.abs(s0 - s1).max()), "score_std": float(s0.std()), "sign_agreement": float(np.mean(np.sign(s0) == np.sign(s1))),
                               "max_abs_j_diff": float(np.abs(j0 - j1).max()), "val_trace_equal": r0["edit"].get("val_j") == r1["edit"].get("val_j")}
    out["identical"] = bool(out["base"]["max_abs_diff"] == 0 and out["jobs"] and all(v["max_abs_score_diff"] == 0 for v in out["jobs"].values()))
    return out


IGNORE = ("manifest", "finished_utc", "started_utc", "energy", "fit_energy", "seconds", "tries", "eta")  # zaman, enerji ve bildirim: içerik değil


def compare_json(a, b, path: str = "") -> dict:
    """İki JSON kaydının (harita hücresi, radar çıktısı) içeriği aynı mı? Sayısal yapraklarda en büyük fark; yapı farkı varsa ilk örnekleri."""
    out = {"max_abs_diff": 0.0, "n_numbers": 0, "structure": []}

    def walk(x, y, where: str) -> None:
        if isinstance(x, dict) and isinstance(y, dict):
            for k in sorted(set(x) | set(y)):
                if k in IGNORE:
                    continue
                if k not in x or k not in y:
                    out["structure"].append(f"{where}/{k}: yalnız birinde")
                else:
                    walk(x[k], y[k], f"{where}/{k}")
        elif isinstance(x, list) and isinstance(y, list):
            if len(x) != len(y):
                out["structure"].append(f"{where}: uzunluk {len(x)} ve {len(y)}")
            for i, (u, v) in enumerate(zip(x, y)):
                walk(u, v, f"{where}[{i}]")
        elif isinstance(x, bool) or isinstance(y, bool) or not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
            if x != y:
                out["structure"].append(f"{where}: {str(x)[:30]} ≠ {str(y)[:30]}")
        else:
            out["n_numbers"] += 1
            out["max_abs_diff"] = max(out["max_abs_diff"], abs(float(x) - float(y)))

    walk(a, b, path)
    out["structure"] = out["structure"][:10]
    out["identical"] = bool(out["max_abs_diff"] == 0 and not out["structure"] and out["n_numbers"] > 0)
    return out


def compare_npz(a: Path, b: Path) -> dict:
    """İki klasörde aynı adı taşıyan doz–yanıt kayıtları (.npz): ortak diziler öğe öğe karşılaştırılır.

    Diziler türlerine göre ayrılır: ``base`` (özgün model), ``ray`` (eğitimsiz ışın), ``lora`` (ilk adım + ölçek), ``path`` (gerçek düzeltmenin yolu).
    Yalnız iki kayıtta da bulunan diziler karşılaştırılır (ör. bir kayıtta beş, diğerinde üç tohum varsa ortak üç tohum).
    """
    kind = lambda k: "base" if k.startswith("base|") else "ray" if k.startswith("ray") else "lora" if k.startswith("lora") else "path"
    out = {"a": str(a), "b": str(b), "cells": {}}
    for f in sorted(a.glob("*.npz")):
        g = b / f.name
        if not g.exists():
            continue
        x, y = np.load(f), np.load(g)
        res: dict[str, dict] = {}
        for k in sorted(set(x.files) & set(y.files)):
            u, v = x[k].astype(float), y[k].astype(float)
            r = res.setdefault(kind(k), {"arrays": 0, "numbers": 0, "max_abs_diff": 0.0, "shape_mismatch": 0})
            if u.shape != v.shape:
                r["shape_mismatch"] += 1
                continue
            r["arrays"] += 1
            r["numbers"] += int(u.size)
            r["max_abs_diff"] = max(r["max_abs_diff"], float(np.abs(u - v).max()) if u.size else 0.0)
        out["cells"][f.stem] = res | {"only_a": len(set(x.files) - set(y.files)), "only_b": len(set(y.files) - set(x.files))}
    kinds = sorted({k for c in out["cells"].values() for k in c if k not in ("only_a", "only_b")})
    out["summary"] = {k: {"cells": sum(k in c for c in out["cells"].values()), "numbers": sum(c[k]["numbers"] for c in out["cells"].values() if k in c),
                          "max_abs_diff": max([c[k]["max_abs_diff"] for c in out["cells"].values() if k in c] or [0.0]),
                          "identical": all(c[k]["max_abs_diff"] == 0 and not c[k]["shape_mismatch"] for c in out["cells"].values() if k in c)} for k in kinds}
    return out


if __name__ == "__main__":
    if sys.argv[1] == "npz":  # python analysis/esdeger.py npz <klasör A> <klasör B> <çıktı.json>
        r = compare_npz(Path(sys.argv[2]), Path(sys.argv[3]))
        Path(sys.argv[4]).parent.mkdir(parents=True, exist_ok=True)
        Path(sys.argv[4]).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{len(r['cells'])} ortak hücre")
        for k, v in r["summary"].items():
            print(f"  {k:5s}: {v['cells']} hücre, {v['numbers']} sayı, en büyük fark {v['max_abs_diff']:.6g}, birebir aynı: {v['identical']}")
        raise SystemExit(0)
    if sys.argv[1] == "json":  # python analysis/esdeger.py json <a.json> <b.json> <çıktı.json>
        r = compare_json(json.loads(Path(sys.argv[2]).read_text()), json.loads(Path(sys.argv[3]).read_text())) | {"a": sys.argv[2], "b": sys.argv[3]}
        Path(sys.argv[4]).parent.mkdir(parents=True, exist_ok=True)
        Path(sys.argv[4]).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{r['n_numbers']} sayı karşılaştırıldı; en büyük fark {r['max_abs_diff']}; yapı farkı {r['structure'] or 'yok'}; birebir aynı: {r['identical']}")
        raise SystemExit(0)
    r = compare(Path(sys.argv[1]), Path(sys.argv[2]))
    Path(sys.argv[3]).parent.mkdir(parents=True, exist_ok=True)
    Path(sys.argv[3]).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"anahtar farkı: {r['key_diff']}\nözgün puanlar: en büyük fark {r['base']['max_abs_diff']}\n" + "\n".join(f"{k}: puan farkı {v['max_abs_score_diff']}, J farkı {v['max_abs_j_diff']}" for k, v in r["jobs"].items()) + f"\nbirebir aynı: {r['identical']}")
