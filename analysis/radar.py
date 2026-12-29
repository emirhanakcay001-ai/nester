"""Radar (keşif): yayılma ve korumanın etkisi, eğitimden ÖNCE özgün modelin gradyanlarından öngörülebilir mi?

Fikir yeni değildir (gradyan benzerliği, teğet çekirdek): her davranış için "ağırlıklar hangi yöne oynarsa bu davranış değişir" vektörü
hesaplanır. Düzeltmenin ilk adımı bir biçimin vektörüyle aynı yöne bakıyorsa o biçim de değişir; koruma, kendi vektörleri yönündeki hareketi kısar.

Vektörler (LoRA'nın dokunduğu MLP çıkış ağırlıklarına göre gradyan; yalnız özgün model, eğitim yok):
  edit         düzeltme kaybının (ters biçime çapraz entropi, eğitim kelimeleri) eksi gradyanı
  read:<b>     b biçiminin sınıf ayrımının gradyanı (doğrulama kelimeleri + sınama cümle kalıpları; sınama kelimeleri kullanılmaz)
  guard:<b>:±  b biçiminin koruma kelimelerindeki ortalama tercihinin gradyanı, sınıf sınıf

Kullanım:
  python analysis/radar.py gram --models Qwen/Qwen3-0.6B-Base --tasks en_number --out results/dev/k2_radar    (model gerekir)
  python analysis/radar.py ongoru results/dev/k2_radar                                                          (sonuçlar gelmeden kaydedilecek öngörüler)
  python analysis/radar.py karsilastir results/dev/k2_radar results/bench-dev                                   (yalnız numpy)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np

LAMS = (0.1, 0.3, 1.0, 3.0, 10.0, 30.0, 100.0, 1e6)  # koruma gücü taraması; hiçbiri sonuca bakılarak seçilmez, hepsi raporlanır
K = 16
FIXED = 10.0  # henüz sonucu olmayan hücrelerde kullanılacak tek değer; 24 Aralık 2026'da, o sonuçlar gelmeden sabitlendi


# ---------------------------------------------------------------- doğrusal öngörü (yalnız numpy)
def moves(G: np.ndarray, labels: list[str], guard: str | None = None, lam: float = 0.0, edit: str = "edit") -> dict[str, float]:
    """Her biçimin sınıf ayrımındaki öngörülen değişim (ölçeği keyfîdir; yalnız oranlar anlamlıdır).

    Güncelleme Δθ = M⁻¹·e;  M = I + μ Σ c cᵀ;  c: korunan biçimin koruma vektörleri;  μ = lam / (ortalama ‖c‖²).
    lam = 0 korumasız düzeltmedir; lam → ∞ koruma vektörlerine dik izdüşümdür. Hesap yalnız iç çarpımları (Gram matrisi) kullanır.
    """
    ix = {l: i for i, l in enumerate(labels)}
    e = ix[edit]
    reads = {l[5:]: i for l, i in ix.items() if l.startswith("read:")}
    if guard is None or lam == 0:
        return {n: float(G[i, e]) for n, i in reads.items()}
    C = [ix[f"guard:{guard}:+"], ix[f"guard:{guard}:-"]]
    Gcc = G[np.ix_(C, C)]
    mu = lam * len(C) / np.trace(Gcc)
    S = np.linalg.solve(np.eye(len(C)) / mu + Gcc, G[C, e])
    return {n: float(G[i, e] - G[i, C] @ S) for n, i in reads.items()}


def relative(mv: dict[str, float], sep: dict[str, float], fit: str) -> dict[str, float]:
    """Göreli hareket: dokunulan biçim kendi ayrımı kadar oynadığında, bu biçim kendi ayrımının kaç katı oynar?"""
    return {n: (mv[n] / sep[n]) / (mv[fit] / sep[fit]) for n in mv}


def predict(G: np.ndarray, labels: list[str], sep: dict[str, float], fit: str, siblings: list[str], lams=LAMS) -> dict:
    """Yayılma öngörüsü (1 tam döner, −1 hiç değişmez) ve koruma öngörüsü: P[lam][g][i] = g korunursa i'nin hareketinin kesilen payı."""
    r0 = relative(moves(G, labels), sep, fit)
    out = {"relative": {n: r0[n] for n in siblings}, "spread": {n: float(np.clip(2 * r0[n] - 1, -1, 1)) for n in siblings}, "protect": {}}
    for lam in lams:
        out["protect"][str(lam)] = {g: {i: 1 - rg[i] / r0[i] for i in siblings} for g in siblings for rg in [relative(moves(G, labels, g, lam), sep, fit)]}
    return out


# ---------------------------------------------------------------- Gram matrisi (torch; model gerekir)
def vectors(lm, task, n: int = 128, batch: int = 32, half: bool = False) -> tuple[dict, dict[str, float], dict[str, float]]:
    """Etiket → düzleştirilmiş gradyan vektörü (işlemcide), her biçimin özgün sınıf ayrımı ve vektörlerin ölçeği.

    ``half``: büyük modellerde bellek için vektörler ölçeklenip 16 bitte tutulur; gerçek vektör = saklanan × ölçek.
    """
    import torch

    from nester.baselines import continuation_loss, target_modules
    from nester.bench.tasks import Split

    if len({f.frame for f in task.forms}) != 1:
        raise ValueError("bütün biçimler aynı çerçevede sorulmalı")
    W = [m.weight for _, m in target_modules(lm, "mlp_out")]
    for w in W:
        w.requires_grad_(True)
    acc: dict[str, torch.Tensor] = {}
    sep: dict[str, float] = {}
    scale: dict[str, float] = {}

    def add(label: str, scalar) -> None:
        gs = torch.autograd.grad(scalar, W, retain_graph=True, allow_unused=True)
        g = torch.cat([(torch.zeros_like(w) if x is None else x).detach().float().flatten().cpu() for x, w in zip(gs, W)])
        if label not in acc:
            scale[label] = (float(g.square().mean().sqrt()) or 1.0) if half else 1.0
            acc[label] = (g / scale[label]).half() if half else g
        else:
            acc[label] = (acc[label].float() + g / scale[label]).half() if half else acc[label] + g

    def last_logits(prompts: list[str]):
        p = [lm.encode(x) for x in prompts]
        h = lm.hidden(p)
        return lm.logits(h[torch.arange(len(p), device=lm.device), torch.tensor([len(x) - 1 for x in p], device=lm.device)])

    tok = lambda s: lm.encode_continuation(s)[0]
    try:
        pr, y = task.cal.prompts(task.fit)[:n], task.cal.y[:n]
        for i in range(0, len(pr), batch):  # düzeltme: eğitimin gördüğü kaybın kendisi
            loss = continuation_loss(lm, pr[i : i + batch], [task.fit.zero if c else task.fit.one for c in y[i : i + batch]])
            add("edit", -loss * (len(pr[i : i + batch]) / len(pr)))
        read = Split(task.val.items[:n], task.val.y[:n], task.test.carriers)
        guard = Split(task.guard.items[:n], task.guard.y[:n], task.guard.carriers)
        for kind, sp, forms in (("read", read, task.forms), ("guard", guard, task.siblings)):
            yt = torch.tensor(np.asarray(sp.y, dtype=bool), device=lm.device)
            w1, w0 = yt.float() / yt.sum(), (~yt).float() / (~yt).sum()
            prompts = sp.prompts(forms[0])
            for i in range(0, len(prompts), batch):
                lg = last_logits(prompts[i : i + batch])
                for f in forms:
                    m = lg[:, tok(f.one)] - lg[:, tok(f.zero)]
                    a, b = (m * w1[i : i + batch]).sum(), (m * w0[i : i + batch]).sum()
                    if kind == "read":
                        add(f"read:{f.name}", a - b)
                        sep[f.name] = sep.get(f.name, 0.0) + float((a - b).detach())
                    else:
                        add(f"guard:{f.name}:+", a)
                        add(f"guard:{f.name}:-", b)
    finally:
        for w in W:
            w.requires_grad_(False)
    acc["edit_sign"], scale["edit_sign"] = torch.sign(acc["edit"]), 1.0  # Adam'ın ilk adımına benzer yön (her ağırlık eşit boyda oynar)
    return acc, sep, scale


def dot(a, b, chunk: int = 1 << 22) -> float:
    """Parça parça iç çarpım; toplam 64 bitte tutulur (yüz milyonlarca terimde yuvarlama birikmesin)."""
    import torch

    return float(sum(float(torch.dot(a[i : i + chunk].float(), b[i : i + chunk].float())) for i in range(0, a.numel(), chunk)))


def gram_cell(lm, task, n: int = 128, batch: int = 32, half: bool = False) -> dict:
    """Bir hücrede biçimlerin gradyanları arasındaki iç çarpım matrisi."""
    acc, sep, scale = vectors(lm, task, n, batch, half)
    labels = list(acc)
    G = np.zeros((len(labels), len(labels)))
    for i, a in enumerate(labels):
        for j in range(i, len(labels)):
            G[i, j] = G[j, i] = dot(acc[a], acc[labels[j]]) * scale[a] * scale[labels[j]]
    return {"labels": labels, "gram": G.tolist(), "sep": sep, "n": n, "n_weights": int(acc["edit"].numel()), "half": half}


def free_gpu() -> None:
    """Bir hücreden sonra kart belleğini bırakır ve tepe sayacını sıfırlar; kart yoksa hiçbir şey yapmaz."""
    import torch

    if torch.cuda.is_available():
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()


def cmd_gram(a) -> None:
    """``gram`` komutu: matrisleri hesaplar ve kaydeder."""
    import gc

    import torch

    from nester.bench.tasks import load_task
    from nester.manifest import manifest
    from nester.model import LM

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.threads:
        torch.set_num_threads(a.threads)
    if a.gpu_frac and torch.cuda.is_available():
        torch.cuda.set_per_process_memory_fraction(a.gpu_frac)  # aynı kartta koşan başka işi bellek dolmasından korur
    for model in a.models.split(","):
        todo = [k for k in a.tasks.split(",") if not (out / f"gram_{model.split('/')[-1]}_{k}.json").exists()]
        if not todo:
            continue
        lm = LM.load(model, dtype=torch.float32, device=a.device or None)
        for key in todo:
            info = manifest(model, precision="32", data_seed=a.data_seed, n=a.n)
            try:
                task = load_task(key, a.data_seed, enc=lm.encode_continuation)
                rec = gram_cell(lm, task, a.n, a.batch, a.half)
            except ValueError as e:
                print(f"{model} · {key}: atlandı: {str(e)[:160]}", flush=True)
                continue
            rec |= {"model": model, "task": key, "digest": task.digest(), "forms": [f.name for f in task.forms], "manifest": info,
                    "finished_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
            p = out / f"gram_{model.split('/')[-1]}_{key}.json"
            p.with_suffix(".tmp").write_text(json.dumps(rec))
            p.with_suffix(".tmp").replace(p)
            peak = torch.cuda.max_memory_allocated() / 2**30 if torch.cuda.is_available() else 0.0
            print(f"{model} · {key}: {len(rec['labels'])} vektör, {rec['n_weights']} ağırlık, GPU tepe {peak:.1f} GB", flush=True)
        del lm
        gc.collect()  # model kendi kancalarıyla döngü kurar; toplanmazsa bir sonraki modelle birlikte bellekte kalır
        free_gpu()


# ---------------------------------------------------------------- öngörü ile gerçekleşenin karşılaştırılması
def actual(cell: dict) -> dict:
    """Gerçekleşen değerler, iki birimde (hepsi aynı tohum içinde, plaseboya göre).

    J birimi (karar ölçüsü; −1'de doyar): yayılma −J/J_özgün; koruma A[g][i] = J_i(koruma g) − J_i(plasebo) ve oransal hâli.
    ρ birimi (sürekli; öngörünün doğal birimi): göreli hareket (1 − ρ_i) / (1 − ρ_dokunulan); koruma = g korunduğunda bu oranın düşen payı.
    """
    from nester.bench.report import usable

    names, runs = cell["names"], cell["runs"]
    base = np.array([cell["info"]["base_j"][n] for n in names])
    sib = [i for i in range(1, len(names)) if cell["ok"][i]]
    lo = [r for r in runs.get("lora", {}).values() if usable(r, base[0])]
    out = {"siblings": [names[i] for i in sib], "seeds_spread": len(lo), "spread": {names[i]: float(-np.mean([r["j"][i] for r in lo]) / base[i]) for i in sib} if lo else {}}
    rm = lambda r, i: (1 - r["rho"][i]) / (1 - r["rho"][0])  # kardeşin hareketi, dokunulan biçimin hareketine oranla
    out |= {"rho_fit": float(np.mean([r["rho"][0] for r in lo])) if lo else None, "rel_move": {names[i]: float(np.mean([rm(r, i) for r in lo])) for i in sib} if lo else {}}
    one = lambda e: next(iter(runs[e].values()))["j"] if runs.get(e) else None
    for key, e in (("geometry", "head"), ("feature", "mirror")):
        out[key] = {names[i]: float(-one(e)[i] / base[i]) for i in sib} if one(e) is not None else {}
    plc = {s: r for s, r in runs.get(f"lora:k={K},guard=placebo", {}).items() if usable(r, base[0])}
    A, F, R, n = {}, {}, {}, {}
    for g in sib:
        rs = {s: r for s, r in runs.get(f"lora:k={K},guard={names[g]}", {}).items() if s in plc and usable(r, base[0])}
        if rs:
            n[names[g]] = len(rs)
            A[names[g]] = {names[i]: float(np.mean([r["j"][i] - plc[s]["j"][i] for s, r in rs.items()])) for i in sib}
            F[names[g]] = {names[i]: float(np.mean([(r["j"][i] - plc[s]["j"][i]) / max(base[i] - plc[s]["j"][i], 0.3) for s, r in rs.items()])) for i in sib}
            R[names[g]] = {names[i]: float(np.mean([1 - rm(r, i) / rm(plc[s], i) for s, r in rs.items()])) for i in sib}
    return out | {"guard_abs": A, "guard_frac": F, "guard_rho": R, "seeds_guard": n}


def rank(x, y) -> float | None:
    """Sıra korelasyonu; veri azsa ya da değişmiyorsa boş."""
    from scipy.stats import spearmanr

    x, y = np.asarray(x, float), np.asarray(y, float)
    return None if len(x) < 4 or len(set(np.round(x, 6))) < 3 or len(set(np.round(y, 6))) < 3 else float(spearmanr(x, y).statistic)


def compare(rec: dict, cell: dict) -> dict:
    """Bir hücrede öngörü ↔ gerçekleşen: yayılma; koruma matrisinin köşegeni (kendi), köşegen dışı (taşma) ve taşıyıcı sırası."""
    act = actual(cell)
    sib = [n for n in act["siblings"] if f"read:{n}" in rec["labels"]]
    G, fit = np.array(rec["gram"]), cell["names"][0]
    out = {"model": rec["model"].split("/")[-1], "task": rec["task"], "siblings": sib, "actual": act, "edits": {}}
    for edit in ("edit", "edit_sign"):
        labels = [("edit" if l == edit else "_" + l if l in ("edit", "edit_sign") else l) for l in rec["labels"]]
        pr = predict(G, labels, rec["sep"], fit, sib)
        res = {"spread": pr["spread"], "relative": pr["relative"], "by_lambda": {}}
        for lam, P in pr["protect"].items():
            gs = [g for g in sib if g in act["guard_frac"]]
            off = [(P[g][i], act["guard_frac"][g][i]) for g in gs for i in sib if i != g]
            own = [(P[g][g], act["guard_frac"][g][g]) for g in gs]
            car = [(float(np.mean([P[g][i] for i in sib if i != g])), float(np.mean([act["guard_abs"][g][i] for i in sib if i != g]))) for g in gs] if len(sib) > 2 else []
            res["by_lambda"][lam] = {"spill_rank": rank(*zip(*off)) if off else None, "own_rank": rank(*zip(*own)) if own else None, "carrier_rank": rank(*zip(*car)) if car else None,
                                     "carrier_top_hit": bool(np.argmax([c[0] for c in car]) == np.argmax([c[1] for c in car])) if car else None,
                                     "carrier_pred": {g: c[0] for g, c in zip(gs, car)}, "carrier_actual": {g: c[1] for g, c in zip(gs, car)}, "protect": P} | choice(gs, car)
            offr = [(P[g][i], act["guard_rho"][g][i]) for g in gs for i in sib if i != g]
            ownr = [(P[g][g], act["guard_rho"][g][g]) for g in gs]
            carr = [(float(np.mean([P[g][i] for i in sib if i != g])), float(np.mean([act["guard_rho"][g][i] for i in sib if i != g]))) for g in gs] if len(sib) > 2 else []
            res["by_lambda"][lam]["rho"] = {"spill_rank": rank(*zip(*offr)) if offr else None, "all_rank": rank(*zip(*(offr + ownr))) if offr else None, "own_rank": rank(*zip(*ownr)) if ownr else None,
                                            "carrier_rank": rank(*zip(*carr)) if carr else None, "pairs": len(offr) + len(ownr)} | choice(gs, carr)
        out["edits"][edit] = res
    return out


def choice(gs: list[str], car: list[tuple[float, float]]) -> dict:
    """Seçim kazancı: radarın önerdiği koruyucunun GERÇEK taşması; rastgele seçimin beklenen değeri (ortalama) ve en iyi seçimle birlikte."""
    if not car:
        return {}
    act = [c[1] for c in car]
    return {"pick": gs[int(np.argmax([c[0] for c in car]))], "pick_actual": act[int(np.argmax([c[0] for c in car]))], "mean_actual": float(np.mean(act)), "best_actual": float(np.max(act))}


def cmd_compare(a) -> None:
    """``karsilastir`` komutu: öngörüleri sınama takımının sonuçlarıyla karşılaştırır."""
    from nester.bench.report import load_cell

    root, bench = Path(a.radar), Path(a.bench)
    cells = []
    for p in sorted(root.glob("gram_*.json")):
        rec = json.loads(p.read_text())
        sess = bench / rec["model"].split("/")[-1] / rec["task"] / "_session.json"
        if not sess.exists():
            print(f"{p.name}: sınama takımında karşılığı yok (öngörü önceden hesaplanmış olabilir)")
            continue
        cell = load_cell(sess)
        if cell["info"]["key"]["digest"] != rec["digest"]:
            raise SystemExit(f"{p.name}: görev özeti sınama takımındakiyle aynı değil; karşılaştırılamaz")
        if cell["valid"]:
            cells.append(compare(rec, cell))
    (root / "karsilastirma.json").write_text(json.dumps({"k": K, "lams": LAMS, "cells": cells}, ensure_ascii=False, indent=1), encoding="utf-8")
    for edit in ("edit", "edit_sign"):
        rows = [(c, n) for c in cells for n in c["siblings"] if n in c["actual"]["spread"]]
        y = np.array([c["actual"]["spread"][n] for c, n in rows])
        print(f"\n[{edit}] yayılma: {len(rows)} kardeş, {len(cells)} hücre")
        for name, get in (("radar", lambda c, n: c["edits"][edit]["spread"][n]), ("geometry", lambda c, n: c["actual"]["geometry"].get(n, np.nan)), ("feature", lambda c, n: c["actual"]["feature"].get(n, np.nan))):
            x = np.array([get(c, n) for c, n in rows])
            print(f"  {name:9s} Spearman {rank(x, y) if rank(x, y) is not None else float('nan'):+.2f} | ortalama mutlak hata {np.nanmean(np.abs(np.clip(x, -1, 1) - y)):.2f}")
        print(f"  {'sabit':9s} hep ortancayı tahmin etmenin hatası {np.abs(np.median(y) - y).mean():.2f}")
        f = lambda v: "  –  " if v is None else f"{v:+.2f}"
        print(f"[{edit}] koruma (hücre içi sıra korelasyonu; taşma / kendi / taşıyıcı; * = en çok taşıyan doğru bulundu)")
        print("  " + " " * 34 + "  ".join(f"λ={l:<12g}" for l in LAMS))
        for c in cells:
            bl = c["edits"][edit]["by_lambda"]
            print(f"  {c['model'][:20]:20s} {c['task']:12s} " + "  ".join(f"{f(bl[str(l)]['spill_rank'])}/{f(bl[str(l)]['own_rank'])}/{f(bl[str(l)]['carrier_rank'])}{'*' if bl[str(l)]['carrier_top_hit'] else ' '}" for l in LAMS))
        print(f"[{edit}] seçim kazancı, λ={FIXED:g}: radarın seçtiği koruyucunun gerçek taşması | rastgele seçimin ortalaması | en iyi seçim")
        for c in cells:
            b = c["edits"][edit]["by_lambda"][str(FIXED)]
            if "pick" in b:
                print(f"  {c['model'][:20]:20s} {c['task']:12s} {b['pick']:14s} {b['pick_actual']:+.2f} | {b['mean_actual']:+.2f} | {b['best_actual']:+.2f}")
        rows = [(c, n) for c in cells for n in c["siblings"] if n in c["actual"]["rel_move"]]
        x, y = np.array([c["edits"][edit]["relative"][n] for c, n in rows]), np.array([c["actual"]["rel_move"][n] for c, n in rows])
        inner = [v for c in cells if (v := rank([c["edits"][edit]["relative"][n] for n in c["siblings"]], [c["actual"]["rel_move"][n] for n in c["siblings"]])) is not None]
        print(f"[{edit}] ρ birimi. Göreli hareket: Spearman {rank(x, y):+.2f} | ortalama mutlak hata {np.abs(x - y).mean():.2f} | sabit {np.abs(np.median(y) - y).mean():.2f} | hücre içi sıra ortancası {np.median(inner):+.2f} ({len(inner)} hücre)")
        print(f"[{edit}] ρ birimi, λ={FIXED:g}. Koruma matrisi: taşma sırası / bütün gözeler / çift sayısı | seçilen koruyucu: gerçek taşması | rastgele | en iyi")
        for c in cells:
            b = c["edits"][edit]["by_lambda"][str(FIXED)]["rho"]
            print(f"  {c['model'][:20]:20s} {c['task']:12s} {f(b['spill_rank'])} / {f(b['all_rank'])} / {b['pairs']:2d} | " + (f"{b['pick']:12s} {b['pick_actual']:+.2f} | {b['mean_actual']:+.2f} | {b['best_actual']:+.2f}" if "pick" in b else "–"))
        ar = [c["edits"][edit]["by_lambda"][str(FIXED)]["rho"]["all_rank"] for c in cells]
        print(f"  bütün gözeler sırası: ortanca {np.median([v for v in ar if v is not None]):+.2f}; ≥ 0,6 olan hücre {sum(v is not None and v >= 0.6 for v in ar)}/{len(ar)}")


def cmd_predict(a) -> None:
    """Sonuçlar gelmeden önce kaydedilecek öngörü: her hücre için yayılma, koruma matrisi ve önerilen koruyucu (λ = FIXED, yön = edit)."""
    import hashlib

    root, out = Path(a.radar), {}
    for p in sorted(root.glob("gram_*.json")):
        rec = json.loads(p.read_text())
        fit, sib = rec["forms"][0], rec["forms"][1:]
        pr = predict(np.array(rec["gram"]), rec["labels"], rec["sep"], fit, sib, lams=(FIXED,))
        P = pr["protect"][str(FIXED)]
        car = {g: float(np.mean([P[g][i] for i in sib if i != g])) for g in sib} if len(sib) > 1 else {}
        out[f"{rec['model'].split('/')[-1]}|{rec['task']}"] = {"digest": rec["digest"], "gram_sha256": hashlib.sha256(p.read_bytes()).hexdigest()[:16], "computed_utc": rec["finished_utc"], "fit": fit,
                                                               "relative": pr["relative"], "spread": pr["spread"], "own": {g: P[g][g] for g in sib}, "carrier": car, "pick": max(car, key=car.get) if car else None, "protect": P}
        print(f"{rec['model'].split('/')[-1][:34]:34s} {rec['task']:12s} seçim: {(max(car, key=car.get) if car else '–'):14s} taşıyıcı " + " ".join(f"{g}:{v:+.2f}" for g, v in car.items()))
    (root / "ongoruler.json").write_text(json.dumps({"lam": FIXED, "edit": "edit", "cells": out}, ensure_ascii=False, indent=1), encoding="utf-8")


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gram")
    g.add_argument("--models", required=True)
    g.add_argument("--tasks", required=True)
    g.add_argument("--out", default="results/dev/k2_radar")
    g.add_argument("--data-seed", default="bench-v1")
    g.add_argument("--n", type=int, default=128)
    g.add_argument("--batch", type=int, default=32)
    g.add_argument("--device", default="")
    g.add_argument("--gpu-frac", type=float, default=0.0)
    g.add_argument("--threads", type=int, default=0)
    g.add_argument("--half", action="store_true", help="vektörleri 16 bitte tut (büyük modeller)")
    c = sub.add_parser("karsilastir")
    c.add_argument("radar")
    c.add_argument("bench")
    o = sub.add_parser("ongoru")
    o.add_argument("radar")
    a = ap.parse_args(argv)
    {"gram": cmd_gram, "karsilastir": cmd_compare, "ongoru": cmd_predict}[a.cmd](a)


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    main()
