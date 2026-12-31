"""Karar kuralının sınaması (benzetim): ön kayıttaki birincil hipotezlerin (D3, D4) kuralı, fark yokken ne sıklıkla "doğrulandı" der?

Ölçüm değildir, benzetimdir. Ön kaydın parçası değildir; hiçbir kuralı, eşiği ya da kilitli kodu değiştirmez. Amacı, asıl deneyin hükmünün
nasıl okunacağını sonuç görülmeden yazmaktır: "doğrulandı" çıkarsa bunun şans eseri olma olasılığı kabaca nedir; geliştirmedeki fark gerçekse
kural onu yakalar mı?

Nasıl: geliştirmedeki dört göz tablosunun (``k9_tablo.json``) hücreleri model model yeniden örneklenir (bir modelin hücreleri birlikte gelir:
aynı modelin iki hücresi bağımsız sayılmaz), asıl deneyde planlanan model sayısı kadar. "Benzer" gözün en kötü andaki değerleri kaydırılarak
gerçek fark istenen değere getirilir (0, eşik kadar, geliştirmedekinin yarısı, geliştirmedeki). Her yapay veri kümesinde fark ve aralığı kilitli
``k9_tablo.contrast`` ile, hüküm kilitli ``on_kayit_karar.contrast_rule`` ile verilir; yani sınanan şey kuralın kendi kodudur.

Sınırları sayfaya da yazılır: gürültü örneği geliştirmedeki birkaç modelden gelir (kuyrukları eksik gösterir); asıl deneyin modelleri başkadır.

    python analysis/kural_sinamasi.py            # results/dev/k11_decision_simulation/kural_sinamasi.{json,md}
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import time
import tomllib
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import k9_tablo  # noqa: E402
import on_kayit_karar as karar  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TABLE = ROOT / "results" / "dev" / "k9_rule_language" / "k9_tablo.json"
PLAN = ROOT / "preregistration" / "resmi_deney.toml"
OUT = ROOT / "results" / "dev" / "k11_decision_simulation"
CONFIRM = ROOT / "results" / "bench-confirm"
# hipotez → (tablodaki karşılaştırmanın adı, eşik, asıl deneyde o karşılaştırmaya giren hücrelerin düzeltilen kuralı); on_kayit_karar.decide ile aynı eşleme
HYPOTHESES = {"D3": ("tür-içi", karar.BIG, ("en_number",)), "D4": ("dil", karar.SMALL, ("es_number", "es_gender"))}
SPANISH = {"es_number", "es_gender"}  # iki karşılaştırma da İspanyolcanın iki kuralını ister
TOL = 1e-9


def dev_rows(table: dict) -> list[dict]:
    """Tablodaki hücrelerden, ``k9_tablo.contrast`` işlevinin beklediği satırlar (grup başına bir satır)."""
    return [g | {"cell": f"{c['model']}|{c['task']}", "model": c["model"], "family": c["family"]} for c in table.get("cells", []) for g in c["groups"]]


def reproduce(table: dict, rows: list[dict], name: str) -> dict:
    """Yeniden kurulan satırlarla kilitli işlev, tablodaki karşılaştırmanın aynısını veriyor mu? Vermiyorsa benzetim kurala sadık değildir: durur."""
    stored = table["contrasts"][name]
    again = k9_tablo.contrast(rows, stored["a"], stored["b"], stored["same_other_language"])
    for key in ("diff", "lo", "hi"):
        if again is None or abs(again["at_peak"]["by_cell"][key] - stored["at_peak"]["by_cell"][key]) > TOL:
            raise SystemExit(f"{name}: yeniden kurulan satırlar tablodaki {key} değerini vermiyor; benzetim koşulmadı")
    return stored


def planned(plan: Path) -> dict[str, int]:
    """Asıl deneyin planında her hipoteze hücre veren model sayısı (hücre satırı: ``model | düzeltilen kural | diğer kurallar | yön``)."""
    cells = [[x.strip() for x in line.split("|")] for line in tomllib.loads(plan.read_text(encoding="utf-8"))["doz"]["hucreler"]]
    out = {}
    for key, (_, _, tasks) in HYPOTHESES.items():
        out[key] = len({c[0] for c in cells if c[1] in tasks and SPANISH <= ({c[1]} | {r.strip() for r in c[2].split(",")})})
    return out


def simulate(rows: list[dict], stored: dict, name: str, threshold: float, target: float, n_models: int, S: int, seed: int) -> dict:
    """``S`` yapay veri kümesi: ``n_models`` model yerine koyarak çekilir, gerçek fark ``target`` olacak biçimde kaydırılır, hüküm kilitli kuralla verilir."""
    a, b, same = stored["a"], stored["b"], stored["same_other_language"]
    inside = {x["cell"].rsplit("|", 1)[0] for x in stored["cells"]}  # tablodaki hücre adı "model|kural|biçim"; satırlardaki "model|kural"
    use = [r for r in rows if r["cell"] in inside and r["kind"] in (a, b)]
    by_model: dict[str, list[dict]] = {}
    for r in use:
        by_model.setdefault(r["model"], []).append(r)
    names = sorted(by_model)
    shift = target - stored["at_peak"]["by_cell"]["diff"]
    rng = np.random.default_rng(seed)
    counts = {karar.YES: 0, karar.MIXED: 0, karar.NO: 0, karar.NONE: 0}
    n_cells = []
    for _ in range(S):
        sample = []
        for j, i in enumerate(rng.integers(0, len(names), n_models)):
            for r in by_model[names[i]]:
                sample.append(r | {"cell": f"{j}|{r['cell']}", "family": f"{j}|{r['family']}", "at_peak": r["at_peak"] + (shift if r["kind"] == a else 0.0)})
        c = k9_tablo.contrast(sample, a, b, same)
        h = karar.contrast_rule({"contrasts": {name: c}}, name, threshold, karar.MIN_PRIMARY)
        counts[h["verdict"]] += 1
        n_cells.append(h["n"])
    p = counts[karar.YES] / S
    return {"target": target, "n_models": n_models, "n_cells": sorted(set(n_cells)), "S": S, "seed": seed, "counts": counts, "p_yes": p, "se": float(np.sqrt(p * (1 - p) / S)),
            "source_models": names}


def components(stored: dict) -> tuple[float, float, int]:
    """Hücre farklarının model içi ve modeller arası standart sapması (momentlerle) ve model başına hücre sayısı. Model başına tek hücre varsa hepsi modeller arasıdır."""
    by_model: dict[str, list[float]] = {}
    for x in stored["cells"]:
        by_model.setdefault(x["cell"].split("|")[0], []).append(x["at_peak"])
    k = round(float(np.mean([len(v) for v in by_model.values()])))
    within = float(np.mean([np.var(v, ddof=1) for v in by_model.values() if len(v) > 1])) if k > 1 else 0.0
    between = max(float(np.var([np.mean(v) for v in by_model.values()], ddof=1)) - within / k, 0.0)
    return float(np.sqrt(within)), float(np.sqrt(between)), k


def simulate_normal(stored: dict, name: str, threshold: float, target: float, n_models: int, S: int, seed: int) -> dict:
    """İkinci gürültü modeli: hücre farkı = gerçek fark + model etkisi + hücre gürültüsü (ikisi de normal; sapmalar geliştirmedeki hücre farklarından). Hüküm yine kilitli kuralla."""
    a, b, same = stored["a"], stored["b"], stored["same_other_language"]
    ra, rb = stored["cells"][0]["rules_a"][0], stored["cells"][0]["rules_b"][0]
    sd_w, sd_b, k = components(stored)
    rng = np.random.default_rng(seed)
    yes = 0
    for _ in range(S):
        u = rng.normal(0.0, sd_b, n_models) if sd_b > 0 else np.zeros(n_models)
        rows = []
        for j in range(n_models):
            for i in range(k):
                d = target + u[j] + (rng.normal(0.0, sd_w) if sd_w > 0 else 0.0)
                base = {"cell": f"{j}|{i}", "family": str(j), "at_erase": 0.0, "at_end": 0.0}
                rows += [base | {"kind": a, "rule": ra, "at_peak": float(d)}, base | {"kind": b, "rule": rb, "at_peak": 0.0}]
        c = k9_tablo.contrast(rows, a, b, same)
        yes += karar.contrast_rule({"contrasts": {name: c}}, name, threshold, karar.MIN_PRIMARY)["verdict"] == karar.YES
    return {"p_yes_normal": yes / S, "sd_within": sd_w, "sd_between": sd_b, "cells_per_model": k}


def run(table_path: Path = TABLE, plan: Path = PLAN, S: int = 2000, seed: int = 20261228, confirm: Path = CONFIRM) -> dict:
    """Bütün benzetim: iki hipotez, iki gürültü modeli, fark yokken ve fark varken."""
    table = json.loads(table_path.read_text(encoding="utf-8"))
    rows = dev_rows(table)
    models = planned(plan)
    started = time.strftime("%Y-%m-%dT%H:%M:%S")
    out = {"started": started, "table": str(table_path), "table_sha256": hashlib.sha256(table_path.read_bytes()).hexdigest(), "plan": str(plan), "S": S, "seed": seed,
           "confirmatory_results_existed": confirm.exists(), "hypotheses": {}}
    try:
        out["git"] = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip() or None
    except OSError:
        out["git"] = None
    for i, (key, (name, threshold, _)) in enumerate(HYPOTHESES.items()):
        stored = reproduce(table, rows, name)
        dev = stored["at_peak"]["by_cell"]
        targets = (("fark yok", 0.0), ("eşik kadar fark", threshold), ("geliştirmedeki farkın yarısı", dev["diff"] / 2), ("geliştirmedeki fark", dev["diff"]))
        out["hypotheses"][key] = {"contrast": name, "threshold": threshold, "dev": {"diff": dev["diff"], "lo": dev["lo"], "hi": dev["hi"], "n_cells": stored["n_cells"]},
                                  "dev_cells": [x["at_peak"] for x in stored["cells"]],
                                  "scenarios": [{"name": label} | simulate(rows, stored, name, threshold, t, models[key], S, seed + 100 * i + k)
                                                | simulate_normal(stored, name, threshold, t, models[key], S, seed + 100 * i + k + 50) for k, (label, t) in enumerate(targets)]}
    out["finished"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    return out


def f(x: float, d: int = 1) -> str:
    return f"{x:.{d}f}".replace(".", ",").replace("-", "−")


def markdown(R: dict) -> str:
    pct = lambda n, S: f"%{f(100 * n / S)}"  # noqa: E731
    L = ["# Karar kuralının sınaması (benzetim; geliştirme verisiyle)", "",
         "Betik: `analysis/kural_sinamasi.py`. **Bu bir ölçüm değil, benzetimdir.** Ön kaydın parçası değildir; hiçbir kuralı, eşiği ya da kilitli kodu değiştirmez. "
         "Soru şudur: ön kayıttaki birincil hipotezlerin kuralı, gerçekte fark yokken ne sıklıkla \"doğrulandı\" der; geliştirmede görülen fark gerçekse onu yakalar mı?", "",
         f"Benzetim çalıştırıldığında asıl deneyin sonuç klasörü {'vardı (sayfa sonuçlardan sonra yazıldı)' if R['confirmatory_results_existed'] else 'yoktu (sayfa sonuçlar görülmeden yazıldı)'}. "
         f"Her satır {f'{R['S']:,}'.replace(',', '.')} yapay veri kümesine dayanır; rastgelelik tohumludur (tohum {R['seed']}).", "",
         "**Kurulum.** Geliştirmedeki dört göz tablosunun hücreleri, asıl deneyin planındaki model sayısı kadar, model model yeniden örneklenir (yerine koyarak; bir modelin hücreleri birlikte gelir). "
         "\"Benzer\" gözün en kötü andaki değerleri kaydırılarak gerçek fark istenen değere getirilir. Farkı ve aralığını kilitli `analysis/k9_tablo.py`, hükmü kilitli "
         "`analysis/on_kayit_karar.py` hesaplar: fark, hücrelerin en az üçte ikisinde eşiği geçiyorsa **ve** aralığı sıfırın üstündeyse \"doğrulandı\".", ""]
    for key, h in R["hypotheses"].items():
        d = h["dev"]
        L += [f"## {key} (karşılaştırma: {h['contrast']}; eşik {f(h['threshold'], 0)} puan)", "",
              f"Geliştirmede: fark {f(d['diff'])} [{f(d['lo'])}; {f(d['hi'])}] puan, {d['n_cells']} hücre; hücre hücre: {', '.join(f(x) for x in h['dev_cells'])}.", "",
              "| Gerçek fark (varsayım) | Puan | Model | Hücre | doğrulandı (yeniden örnekleme) | karışık | doğrulanmadı | ölçülemedi | doğrulandı (normal gürültü modeli) |", "|---|---|---|---|---|---|---|---|---|"]
        for s in h["scenarios"]:
            c = s["counts"]
            L.append(f"| {s['name']} | {f(s['target'])} | {s['n_models']} | {', '.join(str(n) for n in s['n_cells'])} | **{pct(c[karar.YES], s['S'])}** (± {f(100 * s['se'])}) | "
                     f"{pct(c[karar.MIXED], s['S'])} | {pct(c[karar.NO], s['S'])} | {pct(c[karar.NONE], s['S'])} | %{f(100 * s['p_yes_normal'])} |")
        L.append("")
    L += ["**Nasıl okunur.** \"Fark yok\" satırındaki \"doğrulandı\" oranı, kuralın yanlış alarm oranının bu benzetimdeki kestirimidir. \"Geliştirmedeki fark\" satırı, o fark gerçekse kuralın "
          "onu yakalama olasılığını verir. Parantez içindeki değer, benzetimin örnekleme hatasıdır (bir standart hata).", "",
          "**İki gürültü modeli.** \"Yeniden örnekleme\" geliştirmedeki modelleri yerine koyarak çeker (aynı model bir veri kümesinde birden çok kez bulunabilir). \"Normal gürültü modeli\" hücre farkını "
          "\"gerçek fark + model etkisi + hücre gürültüsü\" olarak üretir; sapmalar geliştirmedeki hücre farklarından momentlerle kestirilir. İki model de kabadır: birbirine yakın sonuçlar, bulgunun tek bir "
          "gürültü modeline bağlı olmadığını; ayrışan sonuçlar, oranın o ölçüde belirsiz olduğunu gösterir.", "",
          "**Sınırlılıklar.** (1) Gürültü bilgisi geliştirmedeki beş modelden gelir; gerçek oranlar daha düşük ya da daha yüksek olabilir. "
          "(2) Asıl deneyin modelleri başkadır; hücreler arası dağılım orada farklı olabilir. (3) Kaydırma yalnız ortalamayı değiştirir, dağılımın biçimini değiştirmez. "
          "(4) Yalnız iki birincil hipotez sınandı. Bu sayfa hükmü değiştirmez: hüküm ön kayıttaki cümleyle yazılır, bu sayfa onun yanında okunur."]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--tablo", type=Path, default=TABLE)
    ap.add_argument("--plan", type=Path, default=PLAN)
    ap.add_argument("--cikti", type=Path, default=OUT)
    ap.add_argument("--S", type=int, default=2000)
    ap.add_argument("--tohum", type=int, default=20261228)
    a = ap.parse_args(argv)
    R = run(a.tablo, a.plan, a.S, a.tohum)
    a.cikti.mkdir(parents=True, exist_ok=True)
    (a.cikti / "kural_sinamasi.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    (a.cikti / "kural_sinamasi.md").write_text(markdown(R), encoding="utf-8")
    for key, h in R["hypotheses"].items():
        print(key, "; ".join(f"{s['name']}: doğrulandı %{f(100 * s['p_yes'])}" for s in h["scenarios"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
