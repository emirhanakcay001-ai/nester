"""Öz sınama: tek adımlık ön bakış (yoklama), modele HİÇ bakmayan basit kurallardan ne kadar iyi?

Bir öngörünün "tuttuğunu" söylemek için, akla gelen en basit tahminleri geçmesi gerekir. Harita deneyinin özetinden (ozet.json) hesaplanır:

  1. Pay öngörüsü (çift düzeyinde): bir çiftin ayrımındaki değişimin, dokunulan biçimin değişimine oranı. Karşılaştırılanlar:
       ham yoklama            : yoklamanın söylediği oran, olduğu gibi
       grup önceliği          : aynı tür grubun BAŞKA model ailelerindeki ortalama oranı (modele bakmadan)
       grup eğimi × yoklama   : yoklama, grup türüne göre başka ailelerde ayarlanmış tek bir çarpanla düzeltilir
     Hepsi aile dışarıda bırakılarak sınanır (ayar, sınanan ailenin verisini görmez).
  2. Uyarı (grup düzeyinde): "bu grup değişecek" uyarısı. Karşılaştırılanlar: ön bakışın kuralı, "her zaman uyar", ve
     "kural türü benzerse uyar" (aynı kuralın grupları ve başka dildeki BENZER kural; modele bakmadan).

  3. Doz: her hücrede eğitimin SONUNDA dokunulan biçim ne kadar itilmiş? (doz = 1 − ρ; 1 = silindi, 2 = tam ters). Hücreler aynı adım sayısıyla
     eğitildiği için doz hücreden hücreye değişir; paylar ve modeller arası karşılaştırmalar buna bağlıdır.

Kullanım: python analysis/beceri.py results/dev/k5_map   →  <kök>/beceri.json, beceri.md
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

KIND = {"tr_harmony": "uyum", "hu_harmony": "uyum", "fi_harmony": "uyum", "en_number": "sayı", "es_gender": "cinsiyet", "en_sentiment": "duygu"}
CHANGED_PP = 3.0  # denetim aracının "değişti" eşiği (yanlış oranında yüzde puanı)


def family(model: str) -> str:
    """Model ailesi: aynı modelin boyları tek ailedir."""
    for head in ("Qwen3", "turkish-gpt2", "SmolLM2"):
        if model.startswith(head):
            return head
    return model


def group_of(panel: str, task: str) -> str:
    """Panelin grup türü; başka dilin panellerinde kuralın düzeltilenle aynı türde olup olmadığı eklenir (``:benzer`` / ``:ilgisiz``)."""
    head, _, key = panel.partition(":")
    if not key:
        return head
    return {"dil": "dil", "denetim": "dil-denetim", "gercek": "dil-gercek"}[head] + (":benzer" if KIND.get(key) == KIND.get(task) else ":ilgisiz")


def pair_rows(cells: list[dict], yon: str = "ters") -> list[dict]:
    """Yoklaması olan hücrelerin, dokunulan biçim dışındaki bütün çiftleri."""
    out = []
    for ci, c in enumerate(cells):
        if c["yon"] != yon:
            continue
        for r in c["rows"]:
            if r["kind"] == "dokunulan" or r["raw_probe"] is None:
                continue
            out.append({"cell": ci, "family": family(c["model"]), "group": group_of(r["panel"], c["task"]), "panel": r["panel"], "member": r["kind"] == "uye",
                        "pred": r["raw_probe"], "act": r["raw_actual"], "wrong_base": r["wrong_base"], "wrong_after": r["wrong_after"]})
    return out


def leave_family_out(rows: list[dict], fit) -> np.ndarray:
    """``fit(eğitim satırları)`` bir tahmin işlevi döndürür; her ailenin satırları, o aile DIŞINDAKİ satırlarla kurulan işlevle tahmin edilir."""
    out = np.zeros(len(rows))
    for fam in {r["family"] for r in rows}:
        f = fit([r for r in rows if r["family"] != fam])
        for i, r in enumerate(rows):
            if r["family"] == fam:
                out[i] = f(r)
    return out


def fit_prior(train: list[dict]):
    """Modele bakmayan tahmin: grup türünün eğitim hücrelerindeki ortalama payı."""
    every = float(np.mean([r["act"] for r in train])) if train else 0.0
    m = {g: float(np.mean([r["act"] for r in train if r["group"] == g])) for g in {r["group"] for r in train}}
    return lambda r: m.get(r["group"], every)


def fit_slope(train: list[dict]):
    """Grup türü başına kökten geçen en küçük kareler eğimi: pay ≈ k_grup · yoklama."""
    k = {}
    for g in {r["group"] for r in train}:
        p, a = np.array([r["pred"] for r in train if r["group"] == g]), np.array([r["act"] for r in train if r["group"] == g])
        k[g] = float(p @ a / max(p @ p, 1e-12))
    return lambda r: k.get(r["group"], 1.0) * r["pred"]


def _varies(values) -> bool:
    """Sabit ondalık dizilerde bile kayan nokta yuvarlaması standart sapmayı pozitif gösterebilir."""
    x = np.asarray(values)
    return len(x) >= 2 and bool(np.isfinite(x).all() and np.any(x != x[0]))


def _spearman(x, y) -> float | None:
    """Sıralanabilir iki dizi yoksa uyum tanımsızdır. JSON'da null olarak saklanır."""
    if not (_varies(x) and _varies(y)):
        return None
    from scipy.stats import spearmanr

    return float(spearmanr(x, y).statistic)


def scores(pred: np.ndarray, act: np.ndarray, cells: np.ndarray) -> dict:
    """Bir tahminin hata ve sıra uyumu ölçüleri (bütün çiftlerde ve hücre içinde)."""
    from scipy.stats import spearmanr

    inner = [float(spearmanr(np.abs(pred[cells == c]), np.abs(act[cells == c])).statistic) for c in np.unique(cells)
             if (cells == c).sum() >= 6 and len(set(np.round(np.abs(pred[cells == c]), 9))) > 1 and len(set(np.round(np.abs(act[cells == c]), 9))) > 1]
    return {"mae": float(np.abs(pred - act).mean()), "rmse": float(np.sqrt(((pred - act) ** 2).mean())), "spearman": _spearman(pred, act),
            "r2": float(1 - ((pred - act) ** 2).sum() / ((act - act.mean()) ** 2).sum()) if _varies(act) else None, "within_cell_rank_median": float(np.median(inner)) if inner else None,
            "within_cell_rank_min": float(np.min(inner)) if inner else None, "n_cells_ranked": len(inner)}


def share_skill(rows: list[dict]) -> dict:
    """Pay öngörüsünü, aileyi dışarıda bırakarak, basit tahminlerle karşılaştırır."""
    act, cells = np.array([r["act"] for r in rows]), np.array([r["cell"] for r in rows])
    preds = {"ham yoklama": np.array([r["pred"] for r in rows]), "grup önceliği (modele bakmadan)": leave_family_out(rows, fit_prior), "grup eğimi × yoklama": leave_family_out(rows, fit_slope),
             "sabit (genel ortalama)": leave_family_out(rows, lambda tr: (lambda r, m=float(np.mean([x["act"] for x in tr])): m))}
    out = {"n_pairs": len(rows), "n_cells": int(len(np.unique(cells))), "n_families": len({r["family"] for r in rows}), "predictors": {k: scores(v, act, cells) for k, v in preds.items()}}
    out["within_group"] = {}
    for g in sorted({r["group"] for r in rows}):
        group = [r for r in rows if r["group"] == g]
        if len(group) < 8:
            continue
        x, y = [r["pred"] for r in group], [r["act"] for r in group]
        out["within_group"][g] = {"n": len(group), "spearman": _spearman(x, y),
                                  "mean_abs_pred": float(np.mean(np.abs(x))), "mean_abs_act": float(np.mean(np.abs(y)))}
    return out


def warning_skill(rows: list[dict], changed_pp: float = CHANGED_PP) -> dict:
    """Grup düzeyinde uyarı kuralları. Yalnız üye gruplar ve ilgisiz çifti (aynı dil denetimi) olan hücreler girer (ön bakışın kuralı orada tanımlı)."""
    by: dict[tuple, list[dict]] = {}
    for r in rows:
        by.setdefault((r["cell"], r["panel"]), []).append(r)
    level = {c: max(abs(r["pred"]) for r in rs) for (c, p), rs in by.items() if p == "denetim"}
    G = []
    for (c, p), rs in by.items():
        if not rs[0]["member"] or c not in level:
            continue
        g = rs[0]["group"]
        G.append({"group": g, "changed": bool(100 * (np.mean([r["wrong_after"] for r in rs]) - np.mean([r["wrong_base"] for r in rs])) >= changed_pp),
                  "probe": bool(float(np.median([abs(r["pred"]) for r in rs])) > level[c]), "always": True, "kind": not g.endswith(":ilgisiz")})

    def table(rule: str, items: list[dict]) -> dict:
        tp = sum(x[rule] and x["changed"] for x in items)
        fp = sum(x[rule] and not x["changed"] for x in items)
        fn = sum(not x[rule] and x["changed"] for x in items)
        tn = sum(not x[rule] and not x["changed"] for x in items)
        f = lambda a, b: a / (a + b) if a + b else None
        return {"warned_changed": tp, "warned_unchanged": fp, "silent_changed": fn, "silent_unchanged": tn, "recall": f(tp, fn), "precision": f(tp, fp), "accuracy": f(tp + tn, fp + fn)}

    other = [x for x in G if x["group"].startswith("dil")]  # başka dil grupları: uyarının sıradan olmadığı tek yer
    names = {"probe": "ön bakış", "always": "her zaman uyar", "kind": "kural türü benzerse uyar"}
    return {"n_groups": len(G), "base_rate": float(np.mean([x["changed"] for x in G])) if G else None, "all": {names[k]: table(k, G) for k in names},
            "n_other_language": len(other), "base_rate_other_language": float(np.mean([x["changed"] for x in other])) if other else None, "other_language": {names[k]: table(k, other) for k in names}}


def dose_spread(cells: list[dict], yon: str = "ters") -> dict:
    """Eğitimin sonunda dokunulan biçimin dozu (1 − ρ), hücre hücre; ayrıca kardeşlerin payı ile dozun ilişkisi."""
    rows = []
    for c in cells:
        if c["yon"] != yon:
            continue
        t = next(r for r in c["rows"] if r["kind"] == "dokunulan")
        sib = [r["raw_actual"] for r in c["rows"] if r["panel"] == "kardes" and r["kind"] == "uye"]
        rows.append({"model": c["model"], "task": c["task"], "dokun": c.get("dokun"), "dose_end": 1 - t["rho"], "sibling_share": float(np.mean(sib)) if sib else None})
    d = np.array([r["dose_end"] for r in rows])
    out = {"n_cells": len(rows), "min": float(d.min()), "median": float(np.median(d)), "max": float(d.max()), "ratio_max_min": float(d.max() / d.min()) if d.min() != 0 else None, "cells": sorted(rows, key=lambda r: r["dose_end"])}
    both = [(r["dose_end"], r["sibling_share"]) for r in rows if r["sibling_share"] is not None]
    if len(both) >= 4:
        out["spearman_dose_vs_sibling_share"] = _spearman(*zip(*both))
    return out


def markdown(S: dict, W: dict, D: dict | None = None) -> str:
    f = lambda v, d=2: "–" if v is None else f"{v:.{d}f}".replace(".", ",")
    L = ["# Ön bakışın öz sınaması: basit kurallardan ne kadar iyi?", "", "Betik: `analysis/beceri.py`. Geliştirme koşuları; aile dışarıda bırakılarak.", "",
         f"## 1. Pay öngörüsü ({S['n_pairs']} çift, {S['n_cells']} hücre, {S['n_families']} model ailesi)", "",
         "| Tahmin | Ortalama mutlak hata | R² | Sıra uyumu (hepsi) | Hücre içi sıra uyumu: ortanca | en düşük |", "|---|---|---|---|---|---|"]
    for k, v in S["predictors"].items():
        L.append(f"| {k} | {f(v['mae'], 3)} | {f(v['r2'])} | {f(v['spearman'])} | {f(v['within_cell_rank_median'])} | {f(v['within_cell_rank_min'])} |")
    L += ["", "Grup türü içinde yoklamanın sıra uyumu (yoklama, aynı türdeki çiftleri birbirinden ayırabiliyor mu?):", "", "| Grup | Çift | Sıra uyumu | Yoklamanın söylediği pay | Gerçekleşen pay |", "|---|---|---|---|---|"]
    L += [f"| {g} | {v['n']} | {f(v['spearman'])} | {f(v['mean_abs_pred'])} | {f(v['mean_abs_act'])} |" for g, v in S["within_group"].items()]
    for title, key, n, base in (("bütün üye gruplar", "all", W["n_groups"], W["base_rate"]), ("yalnız başka dil grupları", "other_language", W["n_other_language"], W["base_rate_other_language"])):
        L += ["", f"## 2. Uyarı: {title} ({n} grup; değişenlerin oranı {f(base)})", "", "| Kural | Uyardı, değişti | Uyardı, değişmedi | Uyarmadı, değişti | Uyarmadı, değişmedi | Yakalama | İsabet | Doğruluk |", "|---|---|---|---|---|---|---|---|"]
        L += [f"| {k} | {v['warned_changed']} | {v['warned_unchanged']} | {v['silent_changed']} | {v['silent_unchanged']} | {f(v['recall'])} | {f(v['precision'])} | {f(v['accuracy'])} |" for k, v in W[key].items()]
    if D:
        lo, hi = D["cells"][0], D["cells"][-1]
        L += ["", f"## 3. Doz denetimsizdi ({D['n_cells']} hücre; hepsi aynı adım sayısıyla eğitildi)", "",
              f"Eğitimin sonunda dokunulan biçimin dozu (1 = kural silindi, 2 = tam ters): en az {f(D['min'], 1)} ({lo['model']} · {lo['task']}), ortanca {f(D['median'], 1)}, "
              f"en çok {f(D['max'], 1)} ({hi['model']} · {hi['task']}); en çok / en az = {f(D['ratio_max_min'], 1)} kat.",
              f"Kardeş biçimlerin payı ile doz arasındaki sıra ilişkisi: {f(D.get('spearman_dose_vs_sibling_share'))}"
              + (" (doz büyüdükçe pay küçülüyor: pay, dozdan bağımsız bir ölçü değil)." if (D.get("spearman_dose_vs_sibling_share") or 0) < 0 else ".")]
    return "\n".join(L) + "\n"


def main(root: Path) -> None:
    cells = json.loads((root / "ozet.json").read_text())
    rows = pair_rows(cells)
    S, W, D = share_skill(rows), warning_skill(rows), dose_spread(cells)
    (root / "beceri.json").write_text(json.dumps({"share": S, "warning": W, "dose": D}, ensure_ascii=False, indent=1), encoding="utf-8")
    (root / "beceri.md").write_text(markdown(S, W, D), encoding="utf-8")
    print(markdown(S, W, D))


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "results/dev/k5_map"))
