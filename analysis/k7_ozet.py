"""Doz–yanıt deneyinin başlık sayıları tek sayfada; her sayı, hangi dosyadan okunduğuyla birlikte.

  python analysis/k7_ozet.py [results/dev]                    →  <kök>/k7_ozet.md, k7_ozet.json
  python analysis/k7_ozet.py yenile [results/dev] [--gorsel]  →  önce bütün zinciri sırayla yeniden çalıştırır (aşağıdaki komutlar), sonra bu sayfayı yazar

Hiçbir şeyi yeniden hesaplamaz: diğer betiklerin yazdığı özet dosyalarını okur ve yan yana koyar. Önce onlar çalıştırılmalıdır:
  analysis/doz.py <kök>/k7_dose_full · analysis/doz.py <kök>/k7_dose_locked · analysis/kilit_denetim.py … · analysis/doz.py kilitli … · analysis/capraz_denetim.py kilitli … ·
  analysis/doz.py karsilastir <kök>/k7_dose_full <kök>/k7_dose_<tarif> · analysis/doz.py onarim <kök>/k7_dose_repair <kök>/k7_dose_full
  analysis/doz.py <kök>/k9_rule_language · analysis/k9_tablo.py <kök>/k9_rule_language · analysis/capraz_denetim.py <kök>/k9_rule_language   (dört göz: kuralın türü × dil; bölüm K)
Eksik dosyanın bölümü "yok" diye yazılır. Notlara sayı taşırken bu sayfa kullanılır (elle kopyalama hatası olmasın diye).
Yorum içermez.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np

DEV, HELD, REPAIR = "k7_dose_full", "k7_dose_locked", "k7_dose_repair"
RECIPES = (("k7_dose_unprotected", "metin koruması kapalı (beta=0)"), ("k7_dose_slow", "yavaş öğrenme (0,0003; 480 adım)"), ("k7_dose_long", "uzun eğitim (480 adım)"), ("k7_dose_rank16", "rütbe 16"),
           ("k7_dose_all_layers", "uyarlayıcı bütün doğrusal katmanlarda"), ("k7_dose_single_layer", "uyarlayıcı tek katmanda"), ("k7_dose_data2", "başka uydurma kelimeler (veri tohumu bench-v2)"), ("k7_dose_seeds10", "on tohum (olağan tarif; ilk üç tohum aynı)"),
           ("k7_dose_half", "16 bit (olağan: 32 bit; gradyan ışını yok)"), ("k7_dose_hardware", "başka ekran kartı (olağan: T4; aynı kod, tohum ve tarif)"),
           ("k7_dose_phi32", "Phi-4-mini 32 bit, A100 (olağan: aynı hücrelerin kilitli sınama kayıtları; 16 bit, T4)"))
BASE = {"k7_dose_phi32": HELD}  # bir tarifin karşılaştırıldığı "olağan" klasör; yazılmamışsa geliştirme kümesi
SEEDS = "k7_dose_seeds10"  # tohumdan tohuma yayılımın ölçüldüğü klasör (aynı hücre, çok tohum)
KINDS = ("kardes", "havuz", "gercek", "dil:benzer", "dil-gercek:benzer", "dil:ilgisiz", "dil-gercek:ilgisiz")
NAME = {"kardes": "aynı kuralın diğer biçimleri", "havuz": "listede olmayan fiiller", "gercek": "gerçek kelimeler (aynı kural)", "dil:benzer": "başka dilde benzer kural",
        "dil-gercek:benzer": "başka dilde benzer kural, gerçek kelimeler", "dil:ilgisiz": "başka dilde ilgisiz kural", "dil-gercek:ilgisiz": "başka dilde ilgisiz kural, gerçek kelimeler",
        "ayni-dil:ilgisiz": "aynı dilde ilgisiz kural", "ayni-dil-gercek:ilgisiz": "aynı dilde ilgisiz kural, gerçek kelimeler"}
QUAD = "k9_rule_language"  # dört göz hücreleri (kuralın türü × dil); çözümlemesi analysis/k9_tablo.py
SOLO = "k9_equivalence/_esdeger_yanyana_tek.json"  # aynı hücre yan yana ve tek başına koştu: ham puanlar aynı mı (analysis/esdeger.py npz)
QUAD_NAME = {"kardes": "aynı tür · aynı dil (aynı kuralın diğer biçimleri)", "dil:benzer": "aynı tür · başka dil", "ayni-dil:ilgisiz": "başka tür · aynı dil", "dil:ilgisiz": "başka tür · başka dil"}
CONTRAST_NAME = {"tür": "kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil", "tür-içi": "kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet)",
                 "dil": "dil (tür sabit): başka tür · aynı dil − başka tür · başka dil", "tür-dil": "aynı tür · başka dil − başka tür · aynı dil"}
PRIMARY = ("lora1@0.5", "prova@0.75")
LABEL = {"lora1@0.5": "anında ön izleme (1 adım)", "prova@0.75": "kısa prova (doz 0,75'e kadar)"}


def read(p: Path):
    """JSON dosyası; yoksa boş."""
    return json.loads(p.read_text()) if p.is_file() else None


def f(v, d: int = 1) -> str:
    return "–" if v is None else f"{v:.{d}f}".replace(".", ",")


def path_rows(root: Path) -> list[dict]:
    """Grup türüne göre yol (ters öğretme): geliştirme ve görülmemiş hücreler."""
    out = []
    for folder, name in ((DEV, "geliştirme"), (HELD, "görülmemiş modeller")):
        B = read(root / folder / "doz_beceri.json")
        for k in KINDS if B else ():
            a = (B.get("dynamics") or {}).get("by_kind", {}).get(k)
            if a:
                out.append({"set": name, "file": f"{folder}/doz_beceri.json", "kind": k} | {x: a[x] for x in ("n_families", "n", "n_cells", "base", "at_erase", "at_peak", "at_goal", "at_end", "damaged", "transient", "halved", "recovery_ratio")}
                           | {x: a.get(x) for x in ("j_base", "jloss_erase", "jloss_peak", "jloss_goal", "jloss_end")})
    return out


def interval_rows(root: Path) -> dict:
    """Yol bulgularının belirsizliği (küme özyüklemesi; çözümlemenin yazdığı aralıklar aynen okunur): tür ortalamaları ve iki tür arasındaki fark; geliştirme ve görülmemiş hücreler."""
    out: dict = {"kinds": [], "contrasts": []}
    for folder, name in ((DEV, "geliştirme"), (HELD, "görülmemiş modeller")):
        I = ((read(root / folder / "doz_beceri.json") or {}).get("dynamics") or {}).get("intervals") or {}
        out["kinds"] += [{"set": name, "file": f"{folder}/doz_beceri.json", "kind": k} | z for k in KINDS if (z := (I.get("by_kind") or {}).get(k))]
        for key, z in (I.get("contrasts") or {}).items():
            a, b = key.split("|")
            out["contrasts"].append({"set": name, "file": f"{folder}/doz_beceri.json", "first": a, "second": b} | z)
    return out


def skill_rows(root: Path) -> list[dict]:
    """Silinme anı öngörüsü, üç basamak: bütün geliştirme hücreleri (aile dışarıda öncelik), seçimden sonra gelenler, kilitli sınama."""
    out = []
    B = read(root / DEV / "doz_beceri.json") or {}
    for src in PRIMARY:
        w, r = (B.get("forecast_skill") or {}).get(f"ters|{src}|wrong|0"), (B.get("forecast_skill") or {}).get(f"ters|{src}|received|0")
        if w and r:
            out.append({"tier": "1. geliştirme (bütün hücreler; öncelik: başka ailelerin ortalaması)", "file": f"{DEV}/doz_beceri.json", "source": src, "n_cells": w["n_cells"], "n": w["n"], "n_families": w["n_families"],
                        "mae": w["mae_forecast"], "prior": w["mae_prior"], "blend": w.get("mae_blend"), "nochange": w["mae_nochange"], "ceiling": w["mae_seed_ceiling"], "spearman": w.get("spearman_forecast"),
                        "share_mae": r["mae_forecast"], "share_prior": r["mae_prior"], "vs_prior": w.get("vs_prior")})
    tiers = (("2. seçimden sonra gelen geliştirme hücreleri", f"{DEV}/doz_beceri.json", B.get("after_selection") or {}), ("3. kilitli sınama (görülmemiş modeller)", f"{HELD}/kilitli_sinama.json", read(root / HELD / "kilitli_sinama.json") or {}))
    for tier, file, K in tiers:
        for src in PRIMARY:
            k = K.get(src)
            if k and k.get("n"):
                w, r = k["erase"]["wrong"], k["erase"]["received"]
                out.append({"tier": tier, "file": file, "source": src, "n_cells": k["n_cells"], "n": k["n"], "n_families": k["n_families"], "mae": w["mae_forecast"], "prior": w["mae_prior"], "blend": w.get("mae_blend"),
                            "nochange": w["mae_nochange"], "ceiling": w["mae_seed_ceiling"], "spearman": w.get("spearman_forecast"), "share_mae": r["mae_forecast"], "share_prior": r["mae_prior"], "beats": w.get("forecast_beats_prior_in"), "vs_prior": w.get("vs_prior")})
    file, K = tiers[-1][1], tiers[-1][2]  # kilitli sınama, kilit kilit (hücreler birden çok seferde kilitlendiyse; her kilit ayrı bir sınamadır)
    for i, c in enumerate(lock_order(K)):
        for src in PRIMARY:
            k = ((K.get(src) or {}).get("by_lock") or {}).get(c)
            if k:
                w, r = k["erase"]["wrong"], k["erase"]["received"]
                out.append({"tier": f"3{LETTERS[i]}. kilit {i + 1} (`{c}`): {', '.join(k['models'])}", "file": file, "source": src, "lock": c, "n_cells": k["n_cells"], "n": k["n"], "n_families": k["n_families"], "mae": w["mae_forecast"],
                            "prior": w["mae_prior"], "blend": w.get("mae_blend"), "nochange": w["mae_nochange"], "ceiling": w["mae_seed_ceiling"], "spearman": w.get("spearman_forecast"), "share_mae": r["mae_forecast"], "share_prior": r["mae_prior"],
                            "beats": w.get("forecast_beats_prior_in"), "vs_prior": w.get("vs_prior")})
    return out


def model_rows(root: Path) -> list[dict]:
    """Kilitli sınama, model model (betimleyici): iki birincil öngörünün ve önceliğin silinme anı hatası yan yana. Öngörüsü olmayan kaynak boş kalır."""
    K = read(root / HELD / "kilitli_sinama.json") or {}
    by = {src: (K.get(src) or {}).get("by_model") or {} for src in PRIMARY}
    out = []
    for m in sorted({m for b in by.values() for m in b}):
        z = next(b[m] for b in by.values() if m in b)
        row = {"file": f"{HELD}/kilitli_sinama.json", "model": m, "family": z.get("family"), "precision": z.get("precision") or [], "locks": z.get("locks") or [], "n_cells": z["n_cells"]}
        for src in PRIMARY:
            e = (by[src].get(m) or {}).get("erase", {}).get("wrong")
            r = (by[src].get(m) or {}).get("erase", {}).get("received")
            row[src] = None if not e else {"n": by[src][m]["n"], "mae": e["mae_forecast"], "prior": e["mae_prior"], "nochange": e["mae_nochange"], "ceiling": e["mae_seed_ceiling"], "share_mae": r["mae_forecast"], "share_prior": r["mae_prior"]}
        out.append(row)
    return out


LETTERS = "abcdefgh"


def lock_order(K: dict) -> list[str]:
    """Kilitli sınama dosyasındaki kilit kayıtları, yazıldıkları sırayla (eskiden yeniye); döküm yoksa boş."""
    out: list[str] = []
    for src in PRIMARY:
        out += [c for c in ((K.get(src) or {}).get("by_lock") or {}) if c not in out]
    return out[:len(LETTERS)]


def warning_rows(root: Path) -> list[dict]:
    """Uyarı olarak öngörü: doğruluk (öngörü, 'kural türü benzerse uyar', 'her zaman uyar'); bütün gruplar ve yalnız başka dil grupları."""
    out = []
    B, K = read(root / DEV / "doz_beceri.json") or {}, read(root / HELD / "kilitli_sinama.json") or {}
    for tier, file, get in (("geliştirme (bütün hücreler)", f"{DEV}/doz_beceri.json", lambda s: (B.get("warning_skill") or {}).get(s)), ("kilitli sınama", f"{HELD}/kilitli_sinama.json", lambda s: (K.get(s) or {}).get("warning"))):
        for src in PRIMARY:
            W = get(src)
            for th, w in (W or {}).items():
                for scope, n_key in (("all", "n"), ("other", "n_other")):
                    t = w.get(scope) or {}
                    if t:
                        out.append({"tier": tier, "file": file, "source": src, "threshold": float(th), "scope": "bütün gruplar" if scope == "all" else "yalnız başka dil grupları", "n": w.get(n_key),
                                    "forecast": t["öngörü"]["accuracy"], "kind_rule": t["kural türü benzerse uyar"]["accuracy"], "always": t["her zaman uyar"]["accuracy"], "recall": t["öngörü"]["recall"], "precision": t["öngörü"]["precision"]})
    for i, c in enumerate(lock_order(K)):  # kilitli sınama, kilit kilit (yalnız bütün gruplar: alt kümeler küçük)
        for src in PRIMARY:
            W = (((K.get(src) or {}).get("by_lock") or {}).get(c) or {}).get("warning")
            for th, w in (W or {}).items():
                t = w.get("all") or {}
                if t:
                    out.append({"tier": f"kilitli sınama · kilit {i + 1} (`{c}`)", "file": f"{HELD}/kilitli_sinama.json", "source": src, "lock": c, "threshold": float(th), "scope": "bütün gruplar", "n": w.get("n"),
                                "forecast": t["öngörü"]["accuracy"], "kind_rule": t["kural türü benzerse uyar"]["accuracy"], "always": t["her zaman uyar"]["accuracy"], "recall": t["öngörü"]["recall"], "precision": t["öngörü"]["precision"]})
    return out


def later_rows(root: Path) -> list[dict]:
    """Sondaki ve en kötü andaki yan etkinin öngörüsü: geliştirmede (aile dışarıda) ve kilitli sınamada, önceliğe karşı."""
    out = []
    A = read(root / DEV / "doz_ayar.json") or {}
    for src, cal in [(A.get("source"), A)] + list((A.get("others") or {}).items()):
        for target, c in (cal.get("curves") or {}).items():
            out.append({"tier": "geliştirme (dondurulmuş ayar eğrisi; aile dışarıda)", "file": f"{DEV}/doz_ayar.json", "source": src, "target": target, "mae": c["mae_leave_family_out"], "prior": c["mae_prior_leave_family_out"], "beats_prior": c["beats_prior"]})
    K = read(root / HELD / "kilitli_sinama.json") or {}
    for src in PRIMARY:
        for target, c in ((K.get(src) or {}).get("later") or {}).items():
            out.append({"tier": "kilitli sınama", "file": f"{HELD}/kilitli_sinama.json", "source": src, "target": target, "mae": c["mae_calibrated"], "prior": c["mae_prior"], "beats_prior": c["mae_calibrated"] < c["mae_prior"], "coverage_80": c["coverage_80"], "n": c["n"]})
    return out


def recipe_rows(root: Path) -> list[dict]:
    """Sağlamlık: olağan tarif ↔ başka tarif, ortak hücrelerde, grup türüne göre ortalama (yanlış oranındaki artış, puan)."""
    out = []
    for folder, name in RECIPES:
        C = read(root / folder / "tarif_karsilastirma.json")
        if not C:
            continue
        for k in KINDS:
            G = [g for c in C for g in c["groups"].values() if g["kind"] == k]
            if G:
                m = lambda key, i: (lambda v: float(np.mean(v)) if v else None)([g[key][i] for g in G if g[key][0] is not None and g[key][1] is not None])
                out.append({"recipe": name, "file": f"{folder}/tarif_karsilastirma.json", "cells": len(C), "models": sorted({c["model"] for c in C}), "kind": k, "n": len(G)}
                           | {f"{key}_{tag}": m(key, i) for key in ("at_erase", "at_peak", "at_end") for i, tag in enumerate(("std", "alt"))})
    return out


def recipe_forecast_rows(root: Path) -> list[dict]:
    """Tarif değişince silinme anı öngörüsü: ortak hücrelerde öngörü hatası (olağan / diğer tarif), iki tarifin öngörüleri ve gerçekleşenleri arasındaki ortalama fark; hücrelerin ortalaması."""
    out = []
    for folder, name in RECIPES:
        F = read(root / folder / "tarif_ongoru.json") or {}
        for src in PRIMARY:
            cells = F.get(src) or {}
            if cells:
                m = lambda key: float(np.mean([key(z) for z in cells.values()]))
                out.append({"recipe": name, "file": f"{folder}/tarif_ongoru.json", "source": src, "cells": len(cells), "n": sum(z["n"] for z in cells.values()), "mae_std": m(lambda z: z["mae"][0]), "mae_alt": m(lambda z: z["mae"][1]),
                            "forecast_gap": m(lambda z: z["forecast_gap"]), "actual_gap": m(lambda z: z["actual_gap"])})
    return out


def recipe_label_rows(root: Path) -> list[dict]:
    """Tarif değişince etiket uyumu ve örüntü denetimi, hücre hücre (çözümlemenin yazdığı ``tarif_etiket.json`` dosyasından aynen okunur)."""
    out = []
    for folder, name in RECIPES:
        for cell, z in ((read(root / folder / "tarif_etiket.json") or {}).get("cells") or {}).items():
            out.append({"recipe": name, "file": f"{folder}/tarif_etiket.json", "cell": cell, "changed": len(z["changed"])}
                       | {k: z.get(k) for k in ("n", "same_peak", "same_end", "mean_abs_diff_peak", "mean_abs_diff_end", "pattern", "pattern_holds", "pattern_holds_first")})
    return out


def text_rows(root: Path) -> list[dict]:
    """Sıradan metindeki değişim (KL, nat; kendi dili, kuralın geçmediği konumlar): tepe ve son; hücrelerin ortancası ve aralığı."""
    out = []
    for folder, name in ((DEV, "geliştirme, ters öğretme"), (HELD, "görülmemiş modeller, ters öğretme"), ("k7_dose_unprotected", "metin koruması kapalı")):
        X = [x for x in ((read(root / folder / "doz_beceri.json") or {}).get("text") or []) if x.get("yon") == "ters" and x.get("own_peak") is not None]
        if X:
            pk, en = [x["own_peak"] for x in X], [x["own_end"] for x in X]
            out.append({"set": name, "file": f"{folder}/doz_beceri.json", "n_cells": len(X), "peak_median": float(np.median(pk)), "peak_min": min(pk), "peak_max": max(pk), "end_median": float(np.median(en)), "end_min": min(en), "end_max": max(en),
                        "peak_step_median": float(np.median([x["own_peak_step"] for x in X])), "ratio_min": min(p / e for p, e in zip(pk, en) if e > 0), "ratio_max": max(p / e for p, e in zip(pk, en) if e > 0)})
    return out


def seed_rows(root: Path) -> list[dict]:
    """Tohumdan tohuma yayılım: çok tohumlu hücrede, grup başına yanlış oranındaki artışın (puan) ortalaması, standart sapması ve aralığı; silinme anında ve sonda."""
    out = []
    for t in read(root / SEEDS / "doz_ozet.json") or []:
        if t["yon"] != "ters" or len(t["seeds"]) < 5:
            continue
        for n, g in t["groups"].items():
            if not g["member"]:
                continue
            for where, name in (("erase", "silinme anı"), ("final", "son")):
                v = [t[where][sd]["groups"][n]["wrong"] - t[where][sd]["groups"][n]["wrong_base"] for sd in t["seeds"] if t[where].get(sd) and n in t[where][sd]["groups"]]
                if len(v) >= 5:
                    out.append({"file": f"{SEEDS}/doz_ozet.json", "cell": f"{t['model']} · {t['task']}", "panel": n, "kind": g["kind"], "where": name, "n_seeds": len(v), "mean": float(np.mean(v)), "sd": float(np.std(v, ddof=1)),
                                "min": float(min(v)), "max": float(max(v)), "mean_first3": float(np.mean(v[:3]))})
    return out


def step_rows(root: Path) -> list[dict]:
    """Duraklar kaçıncı adımda geliyor (ters öğretme; yolu olan hücreler): silinme adımı tohum tohum, hedef adımı hücre hücre (varan tohumların ortalaması), kısa provanın bittiği adım.

    Hedefe varamayan hücreler ayrıca sayılır; hedef adımının özeti yalnız en az bir tohumu varan hücreleri içerir.
    """
    out = []
    for folder, name in ((DEV, "geliştirme"), (HELD, "görülmemiş modeller")):
        T = [(t, [sd for sd in t["seeds"] if (t.get("final") or {}).get(sd)]) for t in read(root / folder / "doz_ozet.json") or [] if t["yon"] == "ters"]
        T = [(t, sds) for t, sds in T if sds]
        if not T:
            continue
        hit = [[t["goal"][sd]["step"] for sd in sds if (t.get("goal") or {}).get(sd)] for t, sds in T]
        goal = [float(np.mean(h)) for h in hit if h]
        erase = [v for t, sds in T for sd in sds if (v := (t.get("steps_to_erase") or {}).get(sd)) is not None]
        reh = [v for t, _ in T if (v := (t.get("rehearsal_steps") or {}).get("0.75")) is not None]
        out.append({"set": name, "file": f"{folder}/doz_ozet.json", "n_cells": len(T), "n_seeds": sum(len(sds) for _, sds in T),
                    "goal_all": sum(len(h) == len(sds) for h, (_, sds) in zip(hit, T)), "goal_some": sum(0 < len(h) < len(sds) for h, (_, sds) in zip(hit, T)), "goal_none": sum(not h for h in hit),
                    "goal_min": min(goal) if goal else None, "goal_median": float(np.median(goal)) if goal else None, "goal_max": max(goal) if goal else None,
                    "erase_n": len(erase), "erase_mean": float(np.mean(erase)) if erase else None, "erase_min": min(erase) if erase else None, "erase_max": max(erase) if erase else None,
                    "rehearsal_cells": len(reh), "rehearsal_mean": float(np.mean(reh)) if reh else None})
    return out


def peak_rows(root: Path) -> list[dict]:
    """En kötü anın iki ölçümü, grup türüne göre (yanlış oranındaki artış, puan): her tohumda en büyük değer (yukarı yanlı) ve tablolarda kullanılan tohum-dışı kestirim. İkisi de tür özetinden okunur."""
    out = []
    for folder, name in ((DEV, "geliştirme"), (HELD, "görülmemiş modeller")):
        dyn = ((read(root / folder / "doz_beceri.json") or {}).get("dynamics") or {}).get("by_kind", {})
        for k in KINDS:
            a = dyn.get(k)
            if a and a.get("at_peak_max") is not None and a.get("at_peak") is not None:
                out.append({"set": name, "file": f"{folder}/doz_beceri.json", "kind": k, "n": a["n"], "in_seed_max": a["at_peak_max"], "out_of_seed": a["at_peak"]})
    return out


def quad_rows(root: Path) -> dict | None:
    """Dört göz (kuralın türü × dil): gözlerin durak ortalamaları ve gözler arası farklar, iki birimde; ``k9_tablo.json`` dosyasından okunur. Hücre yoksa None.

    Yanına iki denetim eklenir (dosyaları varsa): bağımsız kodla yeniden hesap (``capraz_denetim.json``) ve aynı hücrenin yan yana ve tek başına koşmuş kayıtlarının karşılaştırması.
    """
    T = read(root / QUAD / "k9_tablo.json")
    if not T or not T.get("quadrants"):
        return None
    J, CJ = {q["kind"]: q for q in T.get("quadrants_j") or []}, T.get("contrasts_j") or {}
    quads = [{k: q[k] for k in ("kind", "n", "n_cells", "n_families", "damaged", "at_erase", "at_peak", "at_end")} | {k: (J.get(q["kind"]) or {}).get(k) for k in ("jloss_peak", "jloss_end")} for q in T["quadrants"]]
    cons = [{"name": k} | {z: c[z] for z in ("n_cells", "n_families", "n_a", "n_b", "at_erase", "at_peak", "at_end", "peak_at_least_small", "peak_at_least_big", "peak_reversed")}
            | {z: (CJ.get(k) or {}).get(z) for z in ("jloss_peak", "peak_positive", "peak_negative")} for k, c in (T.get("contrasts") or {}).items()]
    X, S = read(root / QUAD / "capraz_denetim.json"), read(root / SOLO)
    cross = None
    if X:
        src, P = [s for k in X["folders"] for s in k["sources"].values()], X.get("paths") or []
        G = X.get("quads") or []  # göz ortalamaları ve gözler arası farklar (eski çıktıda yoktur)
        cross = {"file": f"{QUAD}/capraz_denetim.json", "ok": X["ok"], "groups": sum(s["groups"] for s in src), "numbers": sum(s["numbers"] for s in src), "path_cells": sum(p["cells"] for p in P),
                 "path_numbers": sum(p["numbers"] + p["kind_numbers"] for p in P), "j_numbers": sum(p.get("j_numbers", 0) + p.get("kind_j_numbers", 0) for p in P),
                 "quad_numbers": sum(g["numbers"] for g in G), "quad_different": sum(g["different"] + len(g["missing"]) for g in G),
                 "max_abs_diff": max([s["max_abs_diff"] for s in src] + [p["max_abs_diff"] for p in P] + [p.get("j_max_abs_diff", 0.0) for p in P] + [g["max_abs_diff"] for g in G], default=0.0)}
    solo = None
    if S and S.get("summary"):
        Z = S["summary"].values()
        solo = {"file": SOLO, "cells": sorted(S["cells"]), "numbers": sum(z["numbers"] for z in Z), "max_abs_diff": max(z["max_abs_diff"] for z in Z), "identical": all(z["identical"] for z in Z)}
    return {"file": f"{QUAD}/k9_tablo.json", "n_cells": T["n_cells"], "models": T["models"], "quadrants": quads, "contrasts": cons, "cross_check": cross, "solo": solo}


def unfinished_rows(root: Path) -> list[dict]:
    """Koşusu süren ya da yarıda kalan, bu yüzden hiçbir tabloya alınmayan hücreler (her klasörün özetinden okunur)."""
    out = []
    for folder in [DEV, HELD, REPAIR] + [r for r, _ in RECIPES] + [QUAD]:
        for name in (read(root / folder / "doz_beceri.json") or {}).get("unfinished_cells") or []:
            out.append({"file": f"{folder}/doz_beceri.json", "folder": folder, "cell": name})
    return out


def cross_check(root: Path) -> dict | None:
    """Çapraz denetimin özeti (bağımsız kodla yeniden hesap): kaç sayı karşılaştırıldı, en büyük fark, kilitli sınamanın kaç bölümü doğrulandı."""
    C = read(root / HELD / "capraz_denetim.json")
    if not C:
        return None
    S = [s for k in C["folders"] for s in k["sources"].values()]
    parts = [r for z in ((C.get("locked") or {}).get("sources") or {}).values() for r in z["parts"]]
    P = C.get("paths") or []  # yolun durakları ve tür özetleri (eski dosyada yoktur)
    kinds = [k for p in P for k in p["kinds"].values()]
    path = None if not P else {"cells": sum(p["cells"] for p in P), "groups": sum(p["groups"] for p in P), "numbers": sum(p["numbers"] for p in P), "kind_numbers": sum(p["kind_numbers"] for p in P),
                               "ties": sum(p["ties"] for p in P), "choices": sum(p["choices"] for p in P), "tie_hints": sum(p["tie_hints"] for p in P),
                               "max_abs_diff": max([p["max_abs_diff"] for p in P] + [k["max_abs_diff"] for k in kinds], default=0.0),
                               "j_numbers": sum(p.get("j_numbers", 0) for p in P), "kind_j_numbers": sum(p.get("kind_j_numbers", 0) for p in P), "j_max_abs_diff": max([p.get("j_max_abs_diff", 0.0) for p in P], default=0.0)}
    return {"file": f"{HELD}/capraz_denetim.json", "ok": C["ok"], "folders": [Path(k["root"]).name for k in C["folders"]], "numbers": sum(s["numbers"] for s in S), "groups": sum(s["groups"] for s in S),
            "max_abs_diff": max([s["max_abs_diff"] for s in S] + [r["max_abs_diff"] for r in parts], default=0.0), "locked_parts": len(parts), "path": path}


def digest(root: Path) -> dict:
    """Özet sayfasının bütün bölümleri, diğer betiklerin yazdığı dosyalardan."""
    R = read(root / REPAIR / "onarim_ozet.json") or {}
    I = read(root / HELD / "kilitli_denetim.json")
    return {"path": path_rows(root), "path_intervals": interval_rows(root), "skill": skill_rows(root), "models": model_rows(root), "warning": warning_rows(root), "later": later_rows(root), "recipes": recipe_rows(root), "recipe_forecasts": recipe_forecast_rows(root), "recipe_labels": recipe_label_rows(root), "text": text_rows(root), "seeds": seed_rows(root), "steps": step_rows(root), "peaks": peak_rows(root), "unfinished": unfinished_rows(root), "cross_check": cross_check(root), "quad": quad_rows(root),
            "repair": {"file": f"{REPAIR}/onarim_ozet.json", "cells": R.get("cells"), "summary": R.get("summary")} if R else None,
            "integrity": None if not I else {"file": f"{HELD}/kilitli_denetim.json", "ok": I["ok"], "commits": I["commits"], "files": I["arrays"]["n_files"], "numbers": I["arrays"]["numbers"], "cells_with_path": I["order"]["n_with_path"]}}


def markdown(D: dict, root: Path) -> str:
    L = ["# Doz–yanıt deneyi: başlık sayıları (geliştirme koşuları)", "",
         f"Betik: `analysis/k7_ozet.py`. Kök: `{root}`. Bu sayfa yeni bir şey hesaplamaz; diğer betiklerin yazdığı dosyaları okur. Her tablonun altında kaynağı yazılıdır. Hiçbiri doğrulayıcı (resmî) sonuç değildir.", "",
         "\"Görülmemiş modeller\": doz–yanıt deneyinin geliştirme kümesinde (seçim, ayar eğrisi, öncelik) bulunmayan modeller. Projenin önceki aşamalarında kullanılmışlardı (orada yalnız eğitimin sonu ölçülmüştü); "
         "kilitten önce görülmeyen, bu modellerde düzeltmenin yolu ve silinme anındaki değerlerdir.", ""]
    if D.get("unfinished"):
        L += ["**Ara durum.** Koşusu süren ya da yarıda kalan şu hücreler hiçbir tabloya alınmadı (dosyaları durur): " + "; ".join(f"`{r['folder']}/{r['cell']}`" for r in D["unfinished"]) + ".", ""]
    L += ["## A. Yol boyunca ne oluyor? (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)", "",
          "| Küme | Grup türü | Aile | Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda yarıya inen | Toparlanma oranı |", "|---" * 13 + "|"]
    L += [f"| {r['set']} | {NAME[r['kind']]} | {r['n_families']} | {r['n']} | {r['n_cells']} | {f(r['base'], 0)} | {f(r['at_erase'], 0)} | {f(r['at_peak'], 0)} | {f(r['at_goal'], 0)} | {f(r['at_end'], 0)} | {r['damaged']} | {r['halved']} | {f(r['recovery_ratio'], 2)} |"
          for r in D["path"]] or ["| yok |" + " |" * 12]
    L += ["", "Kaynak: " + ", ".join(sorted({f"`{r['file']}`" for r in D["path"]})) + " (bölüm 10: `doz.md`)."]
    if any(r.get("jloss_peak") is not None for r in D["path"]):
        L += ["", "Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. J projenin karar ölçüsüdür ve grubun özgün yanlış oranına duyarlı değildir "
              "(yanlış oranındaki artış duyarlıdır: model bir seçeneğe yanlıysa artabileceği pay küçülür). Betimleyicidir; sonradan eklendi.", "",
              "| Küme | Grup türü | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |", "|---" * 8 + "|"]
        L += [f"| {r['set']} | {NAME[r['kind']]} | {r['n']} | {f(r.get('j_base'), 2)} | {f(r.get('jloss_erase'), 2)} | {f(r.get('jloss_peak'), 2)} | {f(r.get('jloss_goal'), 2)} | {f(r.get('jloss_end'), 2)} |"
              for r in D["path"] if r.get("jloss_peak") is not None]
    V = D.get("path_intervals") or {}
    if V.get("kinds"):
        rng = lambda z: f"[{f(z['lo'])}; {f(z['hi'])}]" if z.get("lo") is not None else "(tek küme)"
        two = lambda z, key="mean": f"{f(z['by_cell'][key])} {rng(z['by_cell'])} · {rng(z['by_family'])}"
        L += ["", "Aynı ortalamaların belirsizliği (yüzde 95 aralık; her gözde: ortalama [gruplar hücre hücre yeniden örneklenince] · [aile aile yeniden örneklenince]; 10.000 kez, tohumlu). "
              "Betimleyicidir: hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.", "",
              "| Küme | Grup türü | Grup | Küme sayısı: hücre / aile | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |", "|---" * 8 + "|"]
        L += [f"| {r['set']} | {NAME[r['kind']]} | {r['at_end']['by_cell']['n']} | {r['at_end']['by_cell']['n_clusters']} / {r['at_end']['by_family']['n_clusters']} | {two(r['at_erase'])} | {two(r['at_peak'])} | {two(r['at_end'])} | {two(r['recovered'])} |"
              for r in V["kinds"]]
        if V.get("contrasts"):
            L += ["", "İki grup türü arasındaki fark (birinci − ikinci; puan; aynı hücrenin grupları birlikte yeniden örneklenir):", "",
                  "| Küme | Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |", "|---" * 6 + "|"]
            L += [f"| {r['set']} | {NAME[r['first']]} − {NAME[r['second']]} | {r['at_end']['by_cell']['n_a']} / {r['at_end']['by_cell']['n_b']} | {two(r['at_erase'], 'diff')} | {two(r['at_peak'], 'diff')} | {two(r['at_end'], 'diff')} |"
                  for r in V["contrasts"]]
        L += ["", "Kaynak: " + ", ".join(sorted({f"`{r['file']}`" for r in V["kinds"]})) + " (`dynamics.intervals`)."]
    L += ["",
          "## B. Silinme anı öngörüsü ne kadar tutuyor? (yanlış oranındaki değişim, puan; ortalama mutlak hata)", "",
          "| Basamak | Öngörü | Hücre | Grup | Aile | Öngörü | Öncelik (modele bakmaz) | İkisinin ortalaması | 'Değişmez' | Tohum tavanı | Sıra uyumu | Pay hatası: öngörü / öncelik | Öngörünün öncelikten iyi olduğu grup | Öncelik − öngörü farkı [%95 aralık]: hücreler küme · aileler küme |", "|---" * 14 + "|"]
    iv = lambda b: "–" if not b else (f"{f(b['diff'])} [{f(b['lo'])}; {f(b['hi'])}]" if b.get("lo") is not None else f"{f(b['diff'])} (tek küme)")
    gap = lambda r: "–" if not r.get("vs_prior") else f"{iv(r['vs_prior']['by_cell'])} · {iv(r['vs_prior']['by_family'])}"
    L += [f"| {r['tier']} | {LABEL[r['source']]} | {r['n_cells']} | {r['n']} | {r['n_families']} | **{f(r['mae'])}** | {f(r['prior'])} | {f(r['blend'])} | {f(r['nochange'])} | {f(r['ceiling'])} | {f(r['spearman'], 2)} | "
          f"{f(r['share_mae'], 2)} / {f(r['share_prior'], 2)} | {(str(r['beats']) + ' / ' + str(r['n'])) if r.get('beats') is not None else '–'} | {gap(r)} |" for r in D["skill"]] or ["| yok |" + " |" * 13]
    L += ["", "Son sütun: artı fark öngörünün daha isabetli olduğunu gösterir; aralık, gruplar hücre hücre (ya da aile aile) yeniden örneklenerek bulunur (10.000 kez, tohumlu). Aralık sıfırı içeriyorsa fark gürültüden ayırt edilemez."]
    if any(r.get("lock") for r in D["skill"]):
        L += ["", "3a, 3b, …: kilitli sınamanın kilitlere göre dökümü. Her kilit ayrı bir sınamadır (öngörüler o sürümde, düzeltmeler koşmadan önce kaydedildi); 3. basamak hepsinin birleşimidir. "
                  "Öncelik hepsinde aynı geliştirme hücrelerinden gelir. Alt kümeler küçüktür: aralıklar geniştir, aile sayısı azdır."]
    if D.get("models"):
        cell = lambda e: "–" if not e else f"{f(e['mae'])} / {f(e['prior'])}"
        share = lambda e: "–" if not e else f"{f(e['share_mae'], 2)} / {f(e['share_prior'], 2)}"
        a, b = PRIMARY
        L += ["", "Kilitli sınama, model model (betimleyicidir: modellerin çoğunda hücre sayısı azdır; her gözde öngörü hatası / öncelik hatası):", "",
              "| Model | Aile | Duyarlık (bit) | Kilit | Hücre | Grup | Anında ön izleme: yanlış oranı (puan) | Kısa prova: yanlış oranı (puan) | Anında ön izleme: pay | Kısa prova: pay | 'Değişmez' (puan) | Tohum tavanı (puan) |", "|---" * 12 + "|"]
        L += [f"| {r['model']} | {r['family']} | {', '.join(map(str, r['precision'])) or '–'} | {', '.join(f'`{c}`' for c in r['locks']) or '–'} | {r['n_cells']} | {(r[a] or r[b])['n']} | {cell(r[a])} | {cell(r[b])} | {share(r[a])} | {share(r[b])} | "
              f"{f((r[a] or r[b])['nochange'])} | {f((r[a] or r[b])['ceiling'])} |" for r in D["models"]]
    L += [
          "", "Kaynak: " + ", ".join(sorted({f"`{r['file']}`" for r in D["skill"]})) + ".", "",
          "## C. Uyarı olarak öngörü (silinme anında eşiği geçecek mi?): doğruluk", "",
          "| Basamak | Öngörü | Eşik (puan) | Kapsam | Grup | Öngörü | 'Kural türü benzerse uyar' | 'Her zaman uyar' | Öngörünün yakalaması | Öngörünün isabeti |", "|---" * 10 + "|"]
    L += [f"| {r['tier']} | {LABEL[r['source']]} | {f(r['threshold'], 0)} | {r['scope']} | {r['n']} | **{f(r['forecast'], 2)}** | {f(r['kind_rule'], 2)} | {f(r['always'], 2)} | {f(r['recall'], 2)} | {f(r['precision'], 2)} |" for r in D["warning"]] or ["| yok |" + " |" * 9]
    L += ["", "Kaynak: " + ", ".join(sorted({f"`{r['file']}`" for r in D["warning"]})) + ".", "",
          "## D. Sondaki ve en kötü andaki yan etki önceden bilinebiliyor mu? (ayarlı öngörünün hatası, önceliğe karşı)", "",
          "| Basamak | Öngörü | Hedef | Ayarlı öngörü | Öncelik | Önceliği geçti mi | %80 aralığın tuttuğu oran |", "|---" * 7 + "|"]
    tn = {"end_wrong": "sondaki yanlış oranı (puan)", "peak_wrong": "en kötü andaki yanlış oranı (puan)", "end_received": "sondaki pay", "peak_received": "en kötü andaki pay"}
    L += [f"| {r['tier']} | {LABEL.get(r['source'], r['source'])} | {tn.get(r['target'], r['target'])} | {f(r['mae'], 2 if r['target'].endswith('received') else 1)} | {f(r['prior'], 2 if r['target'].endswith('received') else 1)} | "
          f"{'evet' if r['beats_prior'] else '**hayır**'} | {f(r.get('coverage_80'), 2)} |" for r in D["later"]] or ["| yok |" + " |" * 6]
    L += ["", "Kaynak: " + ", ".join(sorted({f"`{r['file']}`" for r in D["later"]})) + ".", "",
          "## E. Sağlamlık: tarif değişince (ortak hücreler; yanlış oranındaki artış, puan; olağan tarif / diğer tarif)", "",
          "| Diğer tarif | Modeller | Grup türü | Grup | Silinme anı | En kötü an | Son |", "|---" * 7 + "|"]
    L += [f"| {r['recipe']} | {', '.join(r['models'])} | {NAME[r['kind']]} | {r['n']} | {f(r['at_erase_std'], 0)} / {f(r['at_erase_alt'], 0)} | {f(r['at_peak_std'], 0)} / {f(r['at_peak_alt'], 0)} | {f(r['at_end_std'], 0)} / {f(r['at_end_alt'], 0)} |"
          for r in D["recipes"]] or ["| yok |" + " |" * 6]
    L += ["", "Kaynak: her tarifin klasöründeki `tarif_karsilastirma.json`. 'Son', uzun tariflerde 480. adımdır."]
    if D.get("recipe_forecasts"):
        L += ["", "Tarif değişince silinme anı öngörüsü (ortak hücreler; yanlış oranındaki değişim, puan; hücrelerin ortalaması). Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur:", "",
              "| Diğer tarif | Öngörü | Hücre | Grup | Öngörü hatası: olağan / diğer tarif | İki tarifin öngörüleri arasındaki fark | İki tarifin gerçekleşenleri arasındaki fark |", "|---" * 7 + "|"]
        L += [f"| {r['recipe']} | {LABEL[r['source']]} | {r['cells']} | {r['n']} | {f(r['mae_std'])} / {f(r['mae_alt'])} | {f(r['forecast_gap'])} | {f(r['actual_gap'])} |" for r in D["recipe_forecasts"]]
        L += ["", "Kaynak: her tarifin klasöründeki `tarif_ongoru.json`."]
    if D.get("recipe_labels"):
        yn = lambda v: "uygulanamaz" if v is None else "evet" if v else "**hayır**"
        nm = lambda c: (lambda m, t, d: f"{m} · {t}" + ("" if d == "None" else f" [{d}]"))(*c.split("|"))
        L += ["", "Etiket uyumu ve örüntü denetimi, hücre hücre (etiketler: yanlış oranındaki artış en az 10 puansa 'bozuldu', 3–10 puansa 'değişti', 3 puanın altındaysa 'değişmedi'). "
              "Örüntü: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor; (b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor; "
              "(c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor. İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette; ilgisiz kuralın daha az bozulmasını da "
              "değişiklik saydığı için, ek hücrelerin sonucu görülmeden değiştirildi; sonucu son iki sütunda yine verilir. Olağan tarifte koşulu sağlayan grup yoksa 'uygulanamaz'. Büyüklük için eşik yoktur:", "",
              "| Diğer tarif | Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre |", "|---" * 12 + "|"]
        L += [f"| {r['recipe']} | {nm(r['cell'])} | {r['n']} | {r['same_peak']} | {r['same_end']} | {f(r['mean_abs_diff_peak'])} / {f(r['mean_abs_diff_end'])} | {yn(r['pattern']['a'])} | {yn(r['pattern']['b'])} | {yn(r['pattern'].get('c2'))} | "
              f"{yn(r['pattern_holds'])} | {yn(r['pattern']['c'])} | {yn(r.get('pattern_holds_first'))} |" for r in D["recipe_labels"]]
        L += ["", "Kaynak: her tarifin klasöründeki `tarif_etiket.json` (etiketi değişen gruplar tek tek: `tarif_karsilastirma.md`)."]
    L += ["", "## F. Onarım yönü (doğrusu öğretildi; yanlış oranındaki değişim, puan; eksi = düzeldi)", ""]
    Q = (D["repair"] or {}).get("summary")
    if Q and Q.get("n"):
        L += [f"{Q['n_cells']} hücre, {Q['n_families']} model ailesi.", "",
              "| Grup türü | Aile | Grup | Önce % | Doz 1 | En kötü an | Hedef anı | Son | Sonda ≥3 puan düzelen | Yolda ≥3 puan kötüleşen | Sonda ≥3 puan kötü kalan | Giderilen hata oranı |", "|---" * 12 + "|"]
        L += [f"| {NAME[k]} | {a['n_families']} | {a['n']} | {f(a['base'], 0)} | {f(a['at_erase'], 0)} | {f(a['at_peak'], 0)} | {f(a['at_goal'], 0)} | {f(a['at_end'], 0)} | {a['improved_end']} | {a['worse_peak']} | {a['worse_end']} | {f(a['fixed_share'], 2)} |"
              for k in KINDS if (a := Q["by_kind"].get(k))]
        L += ["", f"Kaynak: `{D['repair']['file']}`."]
    else:
        L += ["yok"]
    L += ["", "## G. Sıradan metindeki değişim yol boyunca (KL, nat; düzeltilen dilde, kuralın geçmediği konumlar)", "",
          "| Küme | Hücre | Tepe: ortanca (en az – en çok) | Tepenin adımı (ortanca) | Son: ortanca (en az – en çok) | Tepe / son (en az – en çok) |", "|---" * 6 + "|"]
    L += [f"| {r['set']} | {r['n_cells']} | {f(r['peak_median'], 2)} ({f(r['peak_min'], 2)} – {f(r['peak_max'], 2)}) | {f(r['peak_step_median'], 0)} | {f(r['end_median'], 3)} ({f(r['end_min'], 3)} – {f(r['end_max'], 3)}) | {f(r['ratio_min'], 0)} – {f(r['ratio_max'], 0)} |"
          for r in D["text"]] or ["| yok |" + " |" * 5]
    L += ["", "Kaynak: " + ", ".join(sorted({f"`{r['file']}`" for r in D["text"]})) + " (bölüm 13: `doz.md`).", "", "## H. Kilitli sınamanın bütünlüğü", ""]
    seed_block = []
    if D.get("seeds"):
        seed_block = ["", "## I. Tohumdan tohuma yayılım (aynı hücre, çok tohum; yanlış oranındaki artış, puan)", "",
                      "| Hücre | Grup | Durak | Tohum | Ortalama | Standart sapma | En az – en çok | İlk üç tohumun ortalaması |", "|---" * 8 + "|"]
        seed_block += [f"| {r['cell']} | {NAME.get(r['kind'], r['kind'])} ({r['panel']}) | {r['where']} | {r['n_seeds']} | {f(r['mean'])} | {f(r['sd'])} | {f(r['min'])} – {f(r['max'])} | {f(r['mean_first3'])} |" for r in D["seeds"]]
        seed_block += ["", f"Kaynak: `{D['seeds'][0]['file']}`. İlk üç tohum ana kümedeki hücreyle aynıdır (birebir eşdeğerlik: `{SEEDS}/_esdeger_tam_tohum10.json`)."]
    step_block = []
    if D.get("steps"):
        step_block = ["", "## J. Duraklar kaçıncı adımda? (ters öğretme; yolu olan hücreler)", "",
                      "| Küme | Hücre | Tohum | Hedefe bütün tohumlarda varan hücre | Bir kısmında varan | Hiç varamayan | Hedef adımı: en erken – ortanca – en geç (hücre ortalamaları) | Silinme adımı: ortalama (en erken – en geç; tohum) | Kısa provanın bittiği adım: ortalama (hücre) |",
                      "|---" * 9 + "|"]
        step_block += [f"| {r['set']} | {r['n_cells']} | {r['n_seeds']} | {r['goal_all']} | {r['goal_some']} | {r['goal_none']} | {f(r['goal_min'], 0)} – {f(r['goal_median'], 0)} – {f(r['goal_max'], 0)} | "
                       f"{f(r['erase_mean'])} ({f(r['erase_min'], 0)} – {f(r['erase_max'], 0)}; {r['erase_n']}) | {f(r['rehearsal_mean'])} ({r['rehearsal_cells']}) |" for r in D["steps"]]
        step_block += ["", "Hedef: düzeltilen biçimde J ≤ −0,9. Adımlar ölçülen adımlardır (1, 2, …, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 120, 160). Kaynak: " + ", ".join(sorted({f"`{r['file']}`" for r in D["steps"]})) + "."]
    if D.get("peaks"):
        step_block += ["", "En kötü anın iki ölçümü (yanlış oranındaki artış, puan): her tohumda en büyük değeri seçmek gürültüyü de seçer; tablolar tohum-dışı kestirimi kullanır (adım diğer tohumlardan, değer o tohumdan).", "",
                       "| Küme | Grup türü | Grup | Tohum içi en büyük değer | Tohum-dışı kestirim | Fark |", "|---" * 6 + "|"]
        step_block += [f"| {r['set']} | {NAME[r['kind']]} | {r['n']} | {f(r['in_seed_max'])} | {f(r['out_of_seed'])} | {f(r['in_seed_max'] - r['out_of_seed'])} |" for r in D["peaks"]]
        step_block += ["", "Kaynak: " + ", ".join(sorted({f"`{r['file']}`" for r in D["peaks"]})) + " (bölüm 10 ile aynı gruplar)."]
    I = D["integrity"]
    num = lambda v: f"{v:,}".replace(",", ".")
    L += [f"{'Bütün denetimler geçti' if I['ok'] else '**EN AZ BİR DENETİM GEÇMEDİ**'}: {I['files']} dosyada {num(I['numbers'])} öngörü sayısı kilit sürümündekiyle birebir aynı; yolu olan {I['cells_with_path']} hücrede yol kilitten sonra koştu; "
          f"kilit sürümündeki çözümleme koduyla da aynı sayılar çıkıyor. Kilit sürümleri: {', '.join('`' + c[:10] + '`' for c in I['commits'])}. Kaynak: `{I['file']}`." if I else "yok"]
    X = D.get("cross_check")
    if X:
        L += ["", f"Çapraz denetim (çözümleme betiğini kullanmayan bağımsız bir kodla, ham kayıtlardan yeniden hesap): {'iki hesap her sayıda aynı' if X['ok'] else '**EN AZ BİR SAYI FARKLI**'}; "
                  f"{', '.join('`' + n + '`' for n in X['folders'])} klasörlerinde {num(X['groups'])} grup satırı, {num(X['numbers'])} sayı; kilitli sınamanın hata ölçüleri {X['locked_parts']} bölümde (hepsi ve kilit kilit) yeniden kuruldu; "
                  f"en büyük fark {X['max_abs_diff']:.1e}."
                  + (f" Yolun durakları (A tablosu): {X['path']['cells']} hücrede {num(X['path']['groups'])} grup satırı, {num(X['path']['numbers'])} sayı ve tür özetlerinde {X['path']['kind_numbers']} sayı aynı "
                     f"(en büyük fark {X['path']['max_abs_diff']:.1e}); en kötü anın adımı seçilirken {num(X['path']['choices'])} seçimin {num(X['path']['ties'])}'inde tepe birden çok adımda eşitti (kural: en erken tepe), "
                     f"{X['path']['tie_hints']} seçimde çözümlemenin adımı kullanıldı." if X.get("path") else "")
                  + (f" İkinci birim (J kaybı) aynı duraklarda: grup başına {num(X['path']['j_numbers'])} sayı ve tür özetlerinde {X['path']['kind_j_numbers']} sayı aynı (en büyük fark {X['path']['j_max_abs_diff']:.1e})."
                     if (X.get("path") or {}).get("j_numbers") else "")
                  + " Kapsamı: grup başına öngörü ve gerçekleşen değerler; öngörü, öncelik ve 'değişmez' hataları" + ("; yolun durakları ve tür özetleri" if X.get("path") else "")
                  + (" (yanlış oranında ve J kaybında)" if (X.get("path") or {}).get("j_numbers") else "")
                  + f". Kapsam dışı: belirsizlik aralıkları, uyarı tabloları, sondaki ve en kötü andaki öngörüler, sıradan metin ölçümü. Kaynak: `{X['file']}`."]
    quad_block = []
    Q4 = D.get("quad")
    if Q4:
        rng = lambda z, d=1: f"[{f(z['lo'], d)}; {f(z['hi'], d)}]" if z.get("lo") is not None else "(tek küme)"
        two = lambda z, key="mean": f"{f(z['by_cell'][key])} {rng(z['by_cell'])} · {rng(z['by_family'])}"
        one = lambda z, key="mean": "–" if not z else f"{f(z['by_cell'][key], 2)} {rng(z['by_cell'], 2)}"
        quad_block = ["", "## K. Kuralın türü mü, dil mi? (dört göz; ters öğretme; yanlış oranındaki artış, puan; uydurma kelimeler)", "",
                      f"{Q4['n_cells']} hücre; modeller: {', '.join(Q4['models']) or '–'}. Her üye grup, düzeltilen kurala göre dört gözden birine düşer (kuralın türü × dil). "
                      "Her gözde: ortalama [yüzde 95 aralık, hücreler küme alınınca] · [aileler küme alınınca]. J kaybı: (özgün J − o andaki J) / özgün J; aralığı hücreler küme alınarak. "
                      "Okuma kuralı hücreler koşmadan önce yazıldı (`docs/research/K9_rule_or_language.md`, bölüm 5).", "",
                      "| Göz | Grup | Hücre | Aile | En kötü anda ≥10 puan bozulan | Silinme anı | En kötü an | Son | J kaybı: en kötü an | J kaybı: son |", "|---" * 10 + "|"]
        quad_block += [f"| {QUAD_NAME[q['kind']]} | {q['n']} | {q['n_cells']} | {q['n_families']} | {q['damaged']} | {two(q['at_erase'])} | {two(q['at_peak'])} | {two(q['at_end'])} | {one(q.get('jloss_peak'))} | {one(q.get('jloss_end'))} |"
                       for q in Q4["quadrants"]]
        if Q4["contrasts"]:
            quad_block += ["", "Gözler arasındaki fark (birinci − ikinci; yalnız iki tarafı da olan hücreler; aynı hücrenin grupları birlikte yeniden örneklenir):", "",
                           "| Karşılaştırma | Hücre | Aile | Grup: birinci / ikinci | Silinme anı | En kötü an | Son | En kötü anda fark ≥3 / ≥10 / ≤−3 puan olan hücre | J kaybı farkı: en kötü an | J kaybı farkı artı / eksi olan hücre |",
                           "|---" * 10 + "|"]
            quad_block += [f"| {CONTRAST_NAME.get(c['name'], c['name'])} | {c['n_cells']} | {c['n_families']} | {c['n_a']} / {c['n_b']} | {two(c['at_erase'], 'diff')} | {two(c['at_peak'], 'diff')} | {two(c['at_end'], 'diff')} | "
                           f"{c['peak_at_least_small']} / {c['peak_at_least_big']} / {c['peak_reversed']} | {one(c.get('jloss_peak'), 'diff')} | "
                           f"{'–' if c.get('peak_positive') is None else str(c['peak_positive']) + ' / ' + str(c['peak_negative'])} |" for c in Q4["contrasts"]]
        quad_block += ["", f"Kaynak: `{Q4['file']}` (hücre hücre ve gerçek kelimeler: `{QUAD}/k9_tablo.md`)."]
        C = Q4.get("cross_check")
        if C:
            quad_block += ["", f"Çapraz denetim (bağımsız kodla, ham kayıtlardan yeniden hesap): {'iki hesap her sayıda aynı' if C['ok'] else '**EN AZ BİR SAYI FARKLI YA DA EKSİK**'}; öngörü satırlarında {num(C['groups'])} grup satırı, "
                           f"{num(C['numbers'])} sayı; yolun duraklarında {C['path_cells']} hücre, {num(C['path_numbers'])} sayı"
                           + (f", J kaybında {num(C['j_numbers'])} sayı" if C.get("j_numbers") else "")
                           + (f"; bu tablodaki göz ortalamaları, sayımlar ve gözler arası farklar (iki birimde, gerçek kelimeler dahil) {num(C['quad_numbers'])} sayı, farklı ya da eksik {C['quad_different']}" if C.get("quad_numbers") else "")
                           + f"; en büyük fark {C['max_abs_diff']:.1e}. Kaynak: `{C['file']}`. Kapsam dışı: belirsizlik aralıkları (özyükleme) ve aile sayıları."]
        S = Q4.get("solo")
        if S:
            quad_block += ["", f"Yan yana koşu denetimi (aynı hücre bir kez diğer hücrelerle yan yana, bir kez tek başına koştu; ham puanlar öğe öğe): {'birebir aynı' if S['identical'] else '**AYNI DEĞİL**'}; "
                           f"{len(S['cells'])} hücre ({', '.join('`' + c + '`' for c in S['cells'])}), {num(S['numbers'])} sayı, en büyük fark {S['max_abs_diff']:.1e}. Kaynak: `{S['file']}`."]
    return "\n".join(L + seed_block + step_block + quad_block) + "\n"


def refresh(root: Path, figures: bool = False) -> list[str]:
    """Bütün zinciri sırayla yeniden çalıştırır (her adım ayrı süreç): hücre özetleri → bütünlük → kilitli sınama → tarif karşılaştırmaları → onarım özeti → dört göz → (istenirse görseller) → bu sayfa.

    Bütünlük denetimi, önceki ``kilitli_denetim.json`` içindeki kilit sürümleriyle yinelenir (yoksa atlanır: ilk kez elle çalıştırılır). Klasörde sürüm geçmişi
    yoksa öngörü dizileri kilit kaydıyla denetlenir. Sayfalar en sonda düzenlenir (``analysis/sayfa_duzeni.py``). Dönen liste, çalışan adımlardır.
    """
    here = Path(__file__).resolve().parent
    run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, capture_output=True, text=True)
    done = []
    for f in [DEV, HELD, REPAIR] + [r for r, _ in RECIPES]:
        if (root / f).is_dir():
            run(here / "doz.py", root / f)
            done.append(f"doz.py {f}")
    if (root / DEV / "doz_ayar.json").is_file() and (root / HELD).is_dir():
        old = read(root / HELD / "kilitli_denetim.json")
        if old and old.get("commits"):  # önce bütünlük: hangi hücrenin hangi kilide ait olduğunu da bu yazar; kilitli sınama kilit kilit dökümü oradan okur
            history = (here.parent / ".git").exists()
            run(*((here / "kilit_denetim.py", root / DEV, root / HELD, *old["commits"]) if history else (here.parent / "tools" / "kilit_kaydi.py", "denetle")))
            done.append("kilit_denetim" if history else "kilit_kaydi")
        run(here / "doz.py", "kilitli", root / DEV, root / HELD)
        done.append("kilitli")
        run(here / "capraz_denetim.py", "kilitli", root / DEV, root / HELD)  # bağımsız kodla yeniden hesap; tek sayı farklıysa zincir burada durur
        done.append("capraz_denetim")
    for f, _ in RECIPES:
        if (root / f).is_dir():
            run(here / "doz.py", "karsilastir", root / BASE.get(f, DEV), root / f)
            done.append(f"karsilastir {f}")
    if (root / REPAIR).is_dir():
        run(here / "doz.py", "onarim", root / REPAIR, root / DEV)
        done.append("onarim")
    if (root / QUAD).is_dir():  # dört göz: hücre özetleri → gözler ve farklar → bağımsız yeniden hesap (tek sayı farklıysa zincir burada durur)
        run(here / "doz.py", root / QUAD)
        run(here / "k9_tablo.py", root / QUAD)
        run(here / "capraz_denetim.py", root / QUAD)
        done.append(f"dört göz {QUAD}")
    for f in (DEV, HELD, REPAIR) if figures else ():
        if (root / f).is_dir():
            run(here / "fig_doz.py", root / f)
            done.append(f"fig_doz.py {f}")
    if figures and (root / QUAD / "k9_tablo.json").is_file():
        run(here / "fig_doz.py", root / QUAD)
        run(here / "fig_k9.py", root / QUAD)
        done.append(f"fig_k9.py {QUAD}")
    main(root)
    run(here / "sayfa_duzeni.py", root / "k7_ozet.md", *[root / f for f in (DEV, HELD, REPAIR, QUAD, *(r for r, _ in RECIPES)) if (root / f).is_dir()])
    return done


def main(root: Path) -> None:
    D = digest(root)
    (root / "k7_ozet.json").write_text(json.dumps(D, ensure_ascii=False, indent=1), encoding="utf-8")
    md = markdown(D, root)
    (root / "k7_ozet.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args and args[0] == "yenile":
        print("\n".join(refresh(Path(args[1] if len(args) > 1 else "results/dev"), "--gorsel" in sys.argv)), file=sys.stderr)
    else:
        main(Path(args[0] if args else "results/dev"))
