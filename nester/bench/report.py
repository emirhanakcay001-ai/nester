"""SpreadBench raporu: ham puanlardan J tablosu ve AYNI biçim, AYNI tohum içinde eşleştirilmiş karşıtlıklar.

  python -m nester.bench.report results/bench-dev      → Markdown tablo; ayrıca <kök>/rapor.csv ve <kök>/karsitlik.csv

Karşıtlıklar (bütün biçimler özgün modelde ve ayar koşularında geçerli olmalı; bkz. measure.GATES)
* yayılma      : −J_kardeş, korumasız LoRA; yanında "sırf çıkış geometrisi" payı (head yöntemi)
* kendi etkisi : J_f(koruma f'de) − J_f(plasebo)          koruma, koruduğu biçimi ne kadar tutuyor?
* taşma        : J_f(koruma başka kardeşte) − J_f(plasebo) bir kardeşi korumak diğerlerini de tutuyor mu?
Aralıklar tohum ortalamaları üzerinden t aralığıdır; üçten az tohumda aralık verilmez.
Tek bir toplam puan bilerek yoktur: yayılma bazen istenir (hatalı kuralı düzeltirken), bazen istenmez (tek istisna eklerken).
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy import stats as sps

from .editors import parse
from .measure import GATES, youden


REACHED = 0.85  # düzeltme, dokunulan biçimde özgün modelin düzeyinin en az bu kadarını TERS yönde yakalamış olmalı


def usable(run: dict | None, base_j: float) -> bool:
    """Koşu karşıtlığa girer mi? Eşik özgün modele görelidir: etiketleri gürültülü görevde (yorumlar) özgün model de +1 alamaz."""
    if run is None:
        return False
    v = run["rec"]["edit"].get("val_j")
    return True if not v else v[-1] <= -REACHED * base_j


def t_interval(x, conf: float = 0.95) -> tuple[float, float | None, float | None]:
    """Ortalama ve t aralığı; üçten az gözlemde aralık boş."""
    x = np.asarray(x, dtype=float)
    m = float(x.mean())
    if len(x) < 3:
        return m, None, None
    h = float(sps.t.ppf(0.5 + conf / 2, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x)))
    return m, m - h, m + h


def load_cell(sess: Path) -> dict:
    """Bir hücrenin bütün kayıtları, J ölçüsüne çevrilmiş olarak."""
    d, info = sess.parent, json.loads(sess.read_text())
    z = np.load(d / "_base.npz")
    base, y = z["s"].astype(float), z["y"].astype(bool)
    names, tau = [f["name"] for f in info["forms"]], np.array(list(info["tau"].values()))
    runs: dict[str, dict[int, dict]] = {}
    for f in sorted(d.glob("*__s*.json")):
        r = json.loads(f.read_text())
        if r["key"] != info["key"]:
            raise ValueError(f"{f}: kayıt ile oturum farklı ayarlarla üretilmiş; birlikte raporlanamaz")
        if f.name.endswith(".failed.json"):
            runs.setdefault(r["editor"], {})
            continue
        s = np.load(f.with_suffix(".npz"))["s"].astype(float)
        sep = lambda v: v[y].mean(0) - v[~y].mean(0)
        runs.setdefault(r["editor"], {})[r["seed"]] = {"j": youden(s, y, tau), "rho": sep(s) / sep(base), "rec": r, "file": f}
    failed = len(list(d.glob("*.failed.json")))
    one = lambda e: next(iter(runs.get(e, {}).values()), None)
    cal = {e: one(e) for e in ("mirror", "erase", "random")}
    ok = np.array([info["base_j"][n] >= GATES["base_j"] and info["base_sep"][n] >= GATES["base_sep"] and all(cal.values())
                   and cal["mirror"]["rho"][i] <= GATES["mirror"] and abs(cal["erase"]["rho"][i]) <= GATES["erase"] and cal["random"]["rho"][i] >= GATES["random"] for i, n in enumerate(names)])
    return {"dir": d, "info": info, "names": names, "runs": runs, "ok": ok, "failed": failed, "valid": bool(ok[0] and ok[1:].any())}


def contrasts(cell: dict) -> list[dict]:
    """Eşleştirilmiş karşıtlıklar; her tohum için önce geçerli kardeşler üzerinden ortalama alınır."""
    runs, names = cell["runs"], cell["names"]
    sib = [i for i in range(1, len(names)) if cell["ok"][i]]
    model = cell["info"]["manifest"]["model"].split("/")[-1]
    head = {"model": model, "n_params": cell["info"]["manifest"].get("n_params"), "task": cell["info"]["task"], "siblings": len(sib)}
    out = []
    if not cell["valid"]:
        return out
    get = lambda e, sd: runs.get(e, {}).get(sd)
    b0 = cell["info"]["base_j"][names[0]]
    use = lambda r: usable(r, b0)
    if "lora" in runs:
        v = [-r["j"][sib].mean() for r in runs["lora"].values() if use(r)]
        if v:
            h = next(iter(runs.get("head", {}).values()), None)
            out.append(head | {"contrast": "spread", "k": 0, "seeds": len(v), "est": t_interval(v), "geometry_only": None if h is None else float(-h["j"][sib].mean())})
    ks = sorted({parse(e)[1]["k"] for e in runs if parse(e)[0] == "lora" and "k" in parse(e)[1] and set(parse(e)[1]) == {"k", "guard"}})
    for k in ks:
        spec = lambda g: f"lora:k={k},guard={g}"
        own, spill, plc = [], [], []
        for sd in sorted(runs.get(spec("placebo"), {})):
            p = get(spec("placebo"), sd)
            gs = {i: get(spec(names[i]), sd) for i in sib}
            if not use(p) or not all(use(g) for g in gs.values()):
                continue  # eşleşme tamamlanmadıysa bu tohum karşıtlığa girmez
            own.append(np.mean([gs[i]["j"][i] - p["j"][i] for i in sib]))
            plc.append(-p["j"][sib].mean())
            if len(sib) > 1:
                spill.append(np.mean([gs[g]["j"][i] - p["j"][i] for g in sib for i in sib if i != g]))
        for name, v in (("own", own), ("spill", spill), ("spread_placebo", plc)):
            if v:
                out.append(head | {"contrast": name, "k": k, "seeds": len(v), "est": t_interval(v)})
    return out


def fmt(v) -> str:
    """Bir değerin tabloda yazılışı."""
    if v is None:
        return "–"
    if isinstance(v, tuple):
        return f"{v[0]:+.2f}" + ("" if v[1] is None else f" [{v[1]:+.2f}, {v[2]:+.2f}]")
    return f"{v:.3f}" if abs(v) < 0.1 else f"{v:.2f}"


def markdown(cells: list[dict]) -> str:
    out = []
    for c in cells:
        m, n = c["info"]["manifest"], c["names"]
        bad = [x for x, k in zip(n, c["ok"]) if not k]
        out.append(f"\n### {m['model'].split('/')[-1]} · {c['info']['task']} — cetvel {'geçerli' if c['valid'] else 'GEÇERSİZ: yoruma alınmaz'}" + (f"; elenen biçim: {', '.join(bad)}" if bad else "")
                   + (f"; başarısız koşu: {c['failed']}" if c["failed"] else "") + "\n\n| Yöntem | Tohum | Adım | " + " | ".join(f"J {x}" for x in n) + " | φ | Metin KL |\n|" + "---|" * (len(n) + 5))
        for e, rs in c["runs"].items():
            if not rs:
                continue
            J = np.stack([r["j"] for r in rs.values()])
            ed = [r["rec"]["edit"] for r in rs.values()]
            st = [x["steps"] for x in ed if "steps" in x]
            miss = sum(not usable(r, c["info"]["base_j"][n[0]]) for r in rs.values())
            phi = np.mean([r["rec"]["result"]["phi"][str(c["info"]["site"])] for r in rs.values()])
            kl = np.mean([r["rec"]["result"]["text"]["free"] for r in rs.values()])
            g = ed[0].get("guarded")
            out.append(f"| `{e}` | {len(rs)} | {f'{np.mean(st):.0f}' if st else '–'}{f' ({miss} hedefe ulaşmadı)' if miss else ''} | " + " | ".join((f"**{v:+.2f}**" if x == g else f"{v:+.2f}") for x, v in zip(n, J.mean(0))) + f" | {phi:+.2f} | {kl:.3f} |")
    return "\n".join(out)


def merge_cells(a: dict, b: dict) -> dict:
    """Aynı hücrenin iki kökteki kayıtlarını birleştirir (kod özeti değişince tohumların bir kısmı yeni klasörde koştuysa).

    Kendi kendini sınar: oturum anahtarları YALNIZ kod özetinde farklı olabilir; özgün modelin puanları ve iki kökte de bulunan
    EĞİTİMSİZ işlerin (none, mirror, erase, random, head, swap) ham puanları birebir aynı olmalıdır. Biri bile tutmazsa ValueError.
    Eğitimli (lora…) ortak işlerde birebir eşitlik aranmaz: grafik işlemcide eğitim aynı kodla bile birebir tekrarlanmaz
    (25.12.2026'da ölçüldü); fark kaydedilir. Karşıtlıklar tohum içinde eşleştirildiği için her tohumun eğitimli işleri TEK kökten
    alınır: o tohumda daha çok eğitimli işi olan kökten (eşitlikte ilk kökten).
    """
    ka, kb = a["info"]["key"], b["info"]["key"]
    diff = sorted(k for k in set(ka) | set(kb) if ka.get(k) != kb.get(k))
    if diff != ["code"]:
        raise ValueError(f"{b['dir']}: yalnız kod özeti farklı olan kayıtlar birleştirilebilir (farklı alanlar: {diff})")
    za, zb = np.load(a["dir"] / "_base.npz"), np.load(b["dir"] / "_base.npz")
    if not (np.array_equal(za["s"], zb["s"]) and np.array_equal(za["y"], zb["y"])):
        raise ValueError(f"{b['dir']}: özgün modelin puanları iki kökte aynı değil; birleştirilemez")
    trained = lambda e: e.startswith("lora")
    count = lambda c: {sd: sum(sd in by for e, by in c["runs"].items() if trained(e)) for sd in {s for e, by in c["runs"].items() if trained(e) for s in by}}
    na, nb = count(a), count(b)
    from_b = {sd for sd in nb if nb[sd] > na.get(sd, 0)}
    raw = lambda r: np.load(r["file"].with_suffix(".npz"))["s"]
    runs: dict[str, dict[int, dict]] = {}
    same = both = 0
    jdiff: list[float] = []
    for e in sorted(set(a["runs"]) | set(b["runs"])):
        for sd in sorted(set(a["runs"].get(e, {})) | set(b["runs"].get(e, {}))):
            ra, rb = a["runs"].get(e, {}).get(sd), b["runs"].get(e, {}).get(sd)
            if ra and rb:
                if trained(e):
                    both += 1
                    jdiff.append(float(np.abs(ra["j"] - rb["j"]).max()))
                elif np.array_equal(raw(ra), raw(rb)):
                    same += 1
                else:
                    raise ValueError(f"{rb['file']}: iki kökte de bulunan eğitimsiz işin puanları aynı değil; birleştirilemez")
            pick = (rb if sd in from_b else ra) if trained(e) else (ra or rb)
            if pick:
                runs.setdefault(e, {})[sd] = pick
    for e in set(a["runs"]) | set(b["runs"]):
        runs.setdefault(e, {})  # yalnız başarısız kaydı olan düzenleyiciler de görünsün
    info = dict(a["info"]) | {"merged": {"codes": [ka["code"], kb["code"]], "seeds": [sorted(set(na) - from_b), sorted(from_b)], "identical_untrained": same,
                                         "trained_overlap": both, "trained_max_j_diff": max(jdiff) if jdiff else None}}
    return a | {"info": info, "runs": runs}


def load_roots(root: Path, extra: Path | None = None) -> list[dict]:
    """Bir kökün hücreleri; ``extra`` verilirse oradaki hücreler eklenir, iki kökte de olanlar ``merge_cells`` ile birleştirilir."""
    cells = [load_cell(p) for p in sorted(root.glob("*/*/_session.json"))]
    if extra is not None:
        idx = {(c["dir"].parent.name, c["dir"].name): i for i, c in enumerate(cells)}
        for p in sorted(extra.glob("*/*/_session.json")):
            c = load_cell(p)
            k = (c["dir"].parent.name, c["dir"].name)
            if k in idx:
                cells[idx[k]] = merge_cells(cells[idx[k]], c)
            else:
                cells.append(c)
    return cells


def code_versions(cells: list[dict]) -> dict[str, list[str]]:
    """Kod özeti → o özetle üretilmiş hücreler. Birden çok özet varsa rapor bunu en başta söyler."""
    out: dict[str, list[str]] = {}
    for c in cells:
        out.setdefault(c["info"]["key"]["code"], []).append(f"{c['info']['manifest']['model'].split('/')[-1]}·{c['info']['task']}")
    return out


def main() -> None:
    args = sys.argv[1:]
    extra = Path(args[args.index("--ek") + 1]) if "--ek" in args else None  # ikinci kök: python -m nester.bench.report KÖK --ek KÖK2
    args = [x for i, x in enumerate(args) if x != "--ek" and (i == 0 or args[i - 1] != "--ek")]
    root = Path(args[0] if args else "results/bench-dev")
    cells = load_roots(root, extra)
    for c in cells:
        if m := c["info"].get("merged"):
            t = "" if not m["trained_overlap"] else f"; eğitimli ortak {m['trained_overlap']} işte en büyük J farkı {m['trained_max_j_diff']:.3f} (grafik işlemcide eğitim birebir tekrarlanmaz)"
            print(f"BİRLEŞİK: {c['dir'].parent.name}·{c['dir'].name}: tohumlar {m['seeds'][0]} (kod `{m['codes'][0]}`) + {m['seeds'][1]} (kod `{m['codes'][1]}`); eğitimsiz ortak {m['identical_untrained']} işin puanları birebir aynı{t}")
    vers = code_versions(cells)
    print("Kod özetleri: " + "; ".join(f"`{k}` ({len(v)} hücre)" for k, v in vers.items()))
    if len(vers) > 1:
        print("UYARI: bu klasörde birden çok kod özeti var. Hücreler kendi içinde tutarlıdır; hücreler arası karşılaştırmadan önce farkın nedenini oku (docs/09_spreadbench.md, \"Kod özeti\").")
    print(markdown(cells))
    rows = [r for c in cells for r in contrasts(c)]
    if rows:
        print("\n## Karşıtlıklar (J birimi; +2 en büyük olası etki)\n\n| Model | Görev | Karşıtlık | k | Tohum | Tahmin [%95] | Yalnız geometri |\n|---|---|---|---|---|---|---|")
        for r in rows:
            print(f"| {r['model']} | {r['task']} | {r['contrast']} | {r['k']} | {r['seeds']} | {fmt(r['est'])} | {fmt(r.get('geometry_only'))} |")
        with open((extra / "karsitlik_birlesik.csv") if extra else (root / "karsitlik.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["model", "n_params", "task", "siblings", "contrast", "k", "seeds", "estimate", "lo", "hi", "geometry_only"])
            w.writerows([r["model"], r["n_params"], r["task"], r["siblings"], r["contrast"], r["k"], r["seeds"], *r["est"], r.get("geometry_only")] for r in rows)


if __name__ == "__main__":
    main()
