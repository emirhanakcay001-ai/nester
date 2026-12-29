"""Keşif soruları (karar ölçüsü değildir; hipotez kurmaya yarar).

  1. Koruma gücü çıkış geometrisiyle mi, model ailesiyle mi ilişkili?  → hücreler arası Spearman; bütün hücreler ve aile aile
  2. Hangi biçimi korumak diğer kardeşlere en çok taşıyor?              → koruyucu başına ortalama taşma, plaseboya göre, aynı tohumda
  3. Taşma, çıkışta dokunulan biçime daha uzak kardeşlere mi gidiyor?   → hücre başına Spearman(uzaklık farkı, taşma)

  4. Uydurma kelimede dönen kural gerçek (sık) kelimede de dönüyor mu?   → yanlış cevap yüzdesi, önce/sonra; gerçek kelimede dönen pay

  5. Yayılma, ince ayarın ayarlarına (rütbe, katmanlar, metin koruması) bağlı mı?   → her ayarda kardeşlerin göreli hareketi (ρ birimi)

Kullanım: python analysis/explore.py results/bench-dev   → <kök>/kesif.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

from nester.bench.editors import parse
from nester.bench.report import contrasts, load_cell, t_interval, usable

K = 16


def family(model: str) -> str:
    """Kaba aile ayrımı: GPT-2 türevleri ve diğerleri."""
    return "gpt2" if "gpt2" in model.lower() else "other"


def spearman(x, y) -> dict:
    """Sıra korelasyonu; veri azsa ya da değişmiyorsa boş."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    if len(x) < 4 or len(set(x)) < 3 or len(set(y)) < 3:
        return {"n": len(x), "rho": None, "p": None}
    r = spearmanr(x, y)
    return {"n": len(x), "rho": float(r.statistic), "p": float(r.pvalue)}


def geometry_vs_guard(rows: list[dict]) -> dict:
    """rows: contrasts() çıktısı. Her hücre için (geometri, kendi biçimini koruma) çifti."""
    cells: dict[tuple, dict] = {}
    for r in rows:
        c = cells.setdefault((r["model"], r["task"]), {})
        if r["contrast"] == "spread":
            c["geometry"], c["spread"] = r["geometry_only"], r["est"][0]
        elif r["contrast"] == "own" and r["k"] == K:
            c["own"], c["seeds"] = r["est"][0], r["seeds"]
    pts = [{"model": m, "task": t, "family": family(m)} | c for (m, t), c in cells.items() if c.get("geometry") is not None and "own" in c]
    pick = lambda f: [p for p in pts if f in (None, p["family"])]
    return {"cells": pts} | {name: spearman([p["geometry"] for p in pick(f)], [p["own"] for p in pick(f)]) for name, f in (("all", None), ("gpt2", "gpt2"), ("other", "other"))}


def spill_by_guard(cell: dict) -> list[dict]:
    """Koruyucu g için: diğer geçerli kardeşlerde J(g) − J(plasebo), tohum başına ortalama."""
    names, runs = cell["names"], cell["runs"]
    sib = [i for i in range(1, len(names)) if cell["ok"][i]]
    b0 = cell["info"]["base_j"][names[0]]
    plc = {s: r for s, r in runs.get(f"lora:k={K},guard=placebo", {}).items() if usable(r, b0)}
    out = []
    for g in sib if len(sib) > 1 else []:
        rs = runs.get(f"lora:k={K},guard={names[g]}", {})
        v = [float(np.mean([r["j"][i] - plc[s]["j"][i] for i in sib if i != g])) for s, r in sorted(rs.items()) if s in plc and usable(r, b0)]
        if v:
            out.append({"model": cell["info"]["manifest"]["model"].split("/")[-1], "task": cell["info"]["task"], "guard": names[g], "seeds": len(v), "est": t_interval(v)})
    return sorted(out, key=lambda r: -r["est"][0])


def spill_vs_distance(cell: dict) -> dict | None:
    """Her (koruyucu g, kardeş i) çifti: x = head sonrası J_i − J_g (özgüne oranla; büyükse i dokunulan biçime g'den uzak), y = i'ye taşan koruma."""
    names, runs = cell["names"], cell["runs"]
    sib = [i for i in range(1, len(names)) if cell["ok"][i]]
    base = np.array([cell["info"]["base_j"][n] for n in names])
    plc = {s: r for s, r in runs.get(f"lora:k={K},guard=placebo", {}).items() if usable(r, base[0])}
    if not runs.get("head") or not plc:
        return None
    far = next(iter(runs["head"].values()))["j"] / base
    x, y = [], []
    for g in sib:
        rs = {s: r for s, r in runs.get(f"lora:k={K},guard={names[g]}", {}).items() if s in plc and usable(r, base[0])}
        for i in sib:
            if i != g and rs:
                x.append(far[i] - far[g])
                y.append(np.mean([(r["j"][i] - plc[s]["j"][i]) / base[i] for s, r in rs.items()]))
    r = spearman(x, y)
    return None if r["rho"] is None else {"model": cell["info"]["manifest"]["model"].split("/")[-1], "task": cell["info"]["task"]} | r


def novel_vs_real(cell: dict) -> dict | None:
    """Korumasız düzeltmede kardeşler: uydurma kelimede yanlış yüzdesi (= 50·(1 − J), iki sınıf eşit ağırlıklı) ve gerçek düzenli kelimelerden dönenlerin yüzdesi.

    Gerçek kelimede pay, yalnız özgün modelin doğru bildikleri üzerinden hesaplanır; kelime sayısı azdır (n_real).
    """
    names = cell["names"]
    sib = [i for i in range(1, len(names)) if cell["ok"][i]]
    base = np.array([cell["info"]["base_j"][n] for n in names])
    rs = [r for r in cell["runs"].get("lora", {}).values() if usable(r, base[0])]
    if not rs:
        return None
    real = [x for r in rs if (x := r["rec"]["result"]["extra"].get("regular")) and x["flip_siblings"] is not None]
    pct = lambda v: float(100 * np.mean(v))
    return {"model": cell["info"]["manifest"]["model"].split("/")[-1], "task": cell["info"]["task"], "seeds": len(rs), "wrong_before": 50 * (1 - float(base[sib].mean())),
            "wrong_after": 50 * (1 - float(np.mean([r["j"][sib].mean() for r in rs]))), "real_flip_siblings": pct([x["flip_siblings"] for x in real]) if real else None,
            "real_flip_touched": pct([x["flip_fit"] for x in real]) if real else None, "n_real": real[0]["n"] if real else 0}


def capacity(cell: dict) -> list[dict]:
    """Korumasız LoRA'nın her ayarı için: dokunulan biçimin ρ'su ve kardeşlerin göreli hareketi (1 − ρ_i) / (1 − ρ_dokunulan), tohum ortalaması.

    J −1'de doyduğu için ayarlar arasındaki farkı gizler; göreli hareket sürekli bir ölçüdür. Düzeltmenin tutmadığı tohumlar da sayılır (oran yine tanımlıdır).
    """
    names = cell["names"]
    sib = [i for i in range(1, len(names)) if cell["ok"][i]]
    out = []
    for e, runs in cell["runs"].items():
        name, kw = parse(e)
        rs = list(runs.values())
        if name != "lora" or "guard" in kw or not rs or not sib:
            continue
        rel = np.mean([(1 - r["rho"][sib]) / (1 - r["rho"][0]) for r in rs], 0)
        out.append({"model": cell["info"]["manifest"]["model"].split("/")[-1], "task": cell["info"]["task"], "editor": e, "seeds": len(rs), "params": rs[0]["rec"]["edit"].get("params"),
                    "rho_fit": float(np.mean([r["rho"][0] for r in rs])), "j_siblings": float(np.mean([r["j"][sib].mean() for r in rs])), "rel_move": dict(zip([names[i] for i in sib], rel.round(4).tolist())),
                    "rel_mean": float(rel.mean()), "text_kl": float(np.mean([r["rec"]["result"]["text"]["free"] for r in rs]))})
    return out


def main(root: Path) -> None:
    cells = [c for c in map(load_cell, sorted(root.glob("*/*/_session.json"))) if c["valid"]]
    geo = geometry_vs_guard([r for c in cells for r in contrasts(c)])
    spill = [r for c in cells for r in spill_by_guard(c)]
    dist = [r for r in map(spill_vs_distance, cells) if r]
    real = [r for r in map(novel_vs_real, cells) if r]
    cap = [r for c in cells for r in capacity(c)]
    (root / "kesif.json").write_text(json.dumps({"k": K, "geometry_vs_guard": geo, "spill_by_guard": spill, "spill_vs_distance": dist, "novel_vs_real": real, "capacity": cap}, ensure_ascii=False, indent=1), encoding="utf-8")
    for name in ("all", "gpt2", "other"):
        g = geo[name]
        print(f"geometri ↔ koruma gücü, {name:5s}: n={g['n']}" + ("" if g["rho"] is None else f"  Spearman {g['rho']:+.2f} (p={g['p']:.3f})"))
    print(f"taşma ↔ uzaklık: {sum(r['rho'] > 0 for r in dist)}/{len(dist)} hücrede pozitif; " + ", ".join(f"{r['model']}·{r['task']} {r['rho']:+.2f}" for r in dist))
    for key in dict.fromkeys((r["model"], r["task"]) for r in spill):
        print(f"{key[0]:22s} {key[1]:13s} " + "  ".join(f"{r['guard']} {r['est'][0]:+.2f}" for r in spill if (r["model"], r["task"]) == key))

    print("kardeşlerde yanlış cevap % (uydurma kelime: önce → sonra) | gerçek kelimede dönen %")
    for r in real:
        print(f"{r['model']:22s} {r['task']:13s} {r['wrong_before']:5.1f} → {r['wrong_after']:5.1f} | " + ("–" if r["real_flip_siblings"] is None else f"{r['real_flip_siblings']:.0f} ({r['n_real']} kelime)") + f" | tohum {r['seeds']}")

    many = {(r["model"], r["task"]) for r in cap if r["editor"] != "lora"}
    print("ayarlara göre kardeşlerin göreli hareketi (ρ birimi; 1 = dokunulan biçimle aynı oranda)")
    for r in cap:
        if (r["model"], r["task"]) in many:
            print(f"{r['model']:22s} {r['task']:13s} {r['editor']:34s} parametre {r['params']:>8} | dokunulan ρ {r['rho_fit']:+.2f} | göreli hareket ort. {r['rel_mean']:.2f} | kardeş J {r['j_siblings']:+.2f} | metin KL {r['text_kl']:.3f}")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "results/bench-dev"))
