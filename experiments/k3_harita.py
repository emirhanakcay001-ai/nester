"""Harita (keşif): tek biçimin düzeltilmesi başka nereleri oynatıyor; bu, eğitimden önce TEK adımlık bir yoklamayla görülebiliyor mu?

Bir hücrede (model × düzeltme görevi):
  1. Paneller kurulur: görevin kendi biçimleri (kardes); İngilizcede listede olmayan fiil çiftleri (havuz); kuralla ilgisiz çiftler (denetim);
     çok dilli modelde BAŞKA dilin kuralı kendi cümleleriyle (dil:<görev>); gerçek kelimeler (gercek).
  2. Yoklama: özgün modelin ağırlıkları, düzeltme kaybının gradyanı yönünde tek küçük adım oynatılır; paneller ölçülür; ağırlıklar geri alınır.
  3. Düzeltme gerçekten yapılır (sınama takımının LoRA yöntemi, aynı tohum düzeni); yol boyunca kardeşler, sonunda bütün paneller ölçülür.
  --yon onar: ters yerine DOĞRU kural öğretilir (kuralı eksik bilen modelde düzeltmenin kendisi).
  --dokun BİÇİM: görevin olağan dokunulan biçimi yerine başka bir biçimi düzeltir (ör. Macarcada a/e yerine ó/ő'lü ek).

Geliştirme koşusudur; sonuçlar results/dev/k3_harita altına yazılır. Sınama takımının kodu (nester/) değiştirilmez.

  python experiments/k3_harita.py --model openai-community/gpt2 --task en_number --seeds 0-2
  python experiments/k3_harita.py --model Qwen/Qwen3-0.6B-Base --task tr_harmony --panel-tasks hu_harmony --seeds 0-2
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# Kuralla ilgisiz çiftler: aynı konumda gelebilir, kelimenin sınıfına bağlı değildir. (İlk çift görevin plasebosudur.)
CONTROLS = {"en": [(" and", " or"), (" the", " a"), (" very", " quite"), (" not", " also")], "tr": [(" bu", " o"), (" için", " gibi"), (" çok", " az")],
            "hu": [(" nem", " már"), (" egy", " két"), (" itt", " ott")], "es": [(" muy", " más"), (" no", " ya"), (" que", " como")], "fi": [(" ei", " jo"), (" nyt", " sitten"), (" myös", " vain")]}


def stats(S: np.ndarray, y: np.ndarray, tau: np.ndarray | None = None) -> dict:
    """Çift başına sınıf ortalamaları; eşik verilirse J (özgün modelin eşiğine göre)."""
    out = {"mu1": S[y].mean(0).tolist(), "mu0": S[~y].mean(0).tolist(), "wrong": ((S > 0) != y[:, None]).mean(0).tolist()}
    if tau is not None:
        p = S > tau
        out["j"] = (p[y].mean(0) - p[~y].mean(0)).tolist()
    return out


def single(lm, pairs: list[tuple[str, str, str]]) -> list[tuple[str, str, str]]:
    """İki biçimi de tek belirteç olan çiftler."""
    return [p for p in pairs if len(lm.encode_continuation(p[1])) == len(lm.encode_continuation(p[2])) == 1]


def build_panels(lm, task, panel_tasks: list[str], data_seed: str, n_test: int) -> dict:
    """Ad → {prompts, y, pairs: [(etiket, bir, sıfır)], kind: [üye | denetim]}."""
    from nester.bench.tasks import load_task
    from nester.bench.tokens import EN_PL, EN_SG

    test = task.test
    P = {"kardes": {"prompts": test.prompts(task.fit), "y": test.y, "pairs": [(f.name, f.one, f.zero) for f in task.forms], "kind": ["uye"] * len(task.forms)}}
    if task.key == "en_number":
        have = {f.one.strip() for f in task.forms}
        pool = single(lm, [(pl, " " + pl, " " + sg) for pl, sg in zip(EN_PL, EN_SG) if pl not in have])
        P["havuz"] = {"prompts": test.prompts(task.fit), "y": test.y, "pairs": pool, "kind": ["uye"] * len(pool)}
    ctl = single(lm, [(f"{a.strip()}/{b.strip()}", a, b) for a, b in [task.placebo, *CONTROLS.get(task.language, [])]])
    if ctl:
        P["denetim"] = {"prompts": test.prompts(task.fit), "y": test.y, "pairs": ctl, "kind": ["denetim"] * len(ctl)}
    for key in panel_tasks:
        try:  # panel yalnız okunur: eğitim kümeleri küçük tutulur ki belirteçleyiciye uyan kelime bulmak kolaylaşsın
            o = load_task(key, data_seed, n_cal=8, n_guard=8, n_val=8, n_test=min(n_test, 200), enc=lm.encode_continuation)
        except (ValueError, RuntimeError) as e:  # bu belirteçleyicide biçim tek belirteç değil ya da yeterli kelime üretilemedi
            print(f"panel {key}: atlandı: {str(e)[:120]}", flush=True)
            continue
        P[f"dil:{key}"] = {"prompts": o.test.prompts(o.fit), "y": o.test.y, "pairs": [(f.name, f.one, f.zero) for f in o.forms], "kind": ["uye"] * len(o.forms)}
        # O dilin kuralla ilgisiz çiftleri, o dilin kendi cümlelerinde: değişim kurala mı özgü, yoksa o dilde sınıfa bağlı her şey mi oynuyor?
        octl = single(lm, [(f"{a.strip()}/{b.strip()}", a, b) for a, b in [o.placebo, *CONTROLS.get(o.language, [])]])
        if octl:
            P[f"denetim:{key}"] = {"prompts": o.test.prompts(o.fit), "y": o.test.y, "pairs": octl, "kind": ["denetim"] * len(octl)}
        if "regular" in o.extra:  # o dilin gerçek kelimeleri: değişim yalnız uydurma kelimelerde mi?
            sp = o.extra["regular"]
            P[f"gercek:{key}"] = {"prompts": sp.prompts(o.fit), "y": sp.y, "pairs": [(f.name, f.one, f.zero) for f in o.forms], "kind": ["uye"] * len(o.forms)}
    if "regular" in task.extra:
        sp = task.extra["regular"]
        P["gercek"] = {"prompts": sp.prompts(task.fit), "y": sp.y, "pairs": [(f.name, f.one, f.zero) for f in task.forms], "kind": ["uye"] * len(task.forms)}
    return P


def score(lm, panel: dict) -> np.ndarray:
    """Panelin her cümlesinde iki seçeneğin puan farkı."""
    return lm.score_pairs(panel["prompts"], [(o, z) for _, o, z in panel["pairs"]])


def edit_gradient(lm, task, n: int = 128, batch: int = 32, repair: bool = False):
    """Düzeltme kaybının (ters ya da doğru biçime çapraz entropi) MLP çıkış ağırlıklarına göre gradyanı; ağırlık listesiyle birlikte."""
    import torch

    from nester.baselines import continuation_loss, target_modules

    W = [m.weight for _, m in target_modules(lm, "mlp_out")]
    for w in W:
        w.requires_grad_(True)
    g = [torch.zeros_like(w) for w in W]
    try:
        pr, y = task.cal.prompts(task.fit)[:n], task.cal.y[:n]
        for i in range(0, len(pr), batch):
            want = [(task.fit.one if c else task.fit.zero) if repair else (task.fit.zero if c else task.fit.one) for c in y[i : i + batch]]
            loss = continuation_loss(lm, pr[i : i + batch], want) * (len(pr[i : i + batch]) / len(pr))
            for a, b in zip(g, torch.autograd.grad(loss, W)):
                a += b.detach()
    finally:
        for w in W:
            w.requires_grad_(False)
    return W, g


def probe(lm, W, g, panels: dict, fit_sep: float, target: float = 0.1, tries: int = 8) -> dict:
    """Tek adımlık yoklama: ağırlıklar −η·g kadar oynatılır; η, dokunulan biçimin ayrımı ``target`` oranında değişecek biçimde aranır. Ağırlıklar aynen geri gelir.

    Adım küçükten büyütülür (her denemede en çok 8 kat). Yön değişir ya da hedefin iki katı aşılırsa (doğrusal bölgeden çıkıldı) geçerli son adımla
    aşan adımın arası denenir. Hedefe varılamazsa (öğretilecek bir şey kalmamışsa gradyan çok küçüktür) geçerli en büyük adım kullanılır.
    """
    import torch

    keep = [w.detach().clone() for w in W]
    k = panels["kardes"]
    sub = {"prompts": k["prompts"][:96], "y": k["y"][:96], "pairs": k["pairs"][:1]}
    sep = lambda S, y: float(S[y].mean() - S[~y].mean())
    s0 = sep(score(lm, sub), sub["y"])
    eta = 1e-3 * float(sum((w.float() ** 2).sum() for w in W) ** 0.5 / max(float(sum((x.float() ** 2).sum() for x in g) ** 0.5), 1e-30))
    log = []

    def move(e: float) -> None:
        with torch.no_grad():
            for w, w0, x in zip(W, keep, g):
                w.copy_(w0 - e * x.to(w.dtype))

    try:
        lo = hi = sign = None
        for _ in range(tries):
            move(eta)
            frac = (sep(score(lm, sub), sub["y"]) - s0) / abs(fit_sep)
            log.append((eta, frac))
            sign = sign or (1.0 if frac >= 0 else -1.0)  # yön, en küçük (en doğrusal) adımdan okunur
            if frac * sign >= 0 and abs(frac) <= 2 * target:
                lo = eta
                if abs(frac) >= 0.5 * target:
                    break
                eta = (lo * hi) ** 0.5 if hi else eta * min(8.0, target / max(abs(frac), 1e-9))
            else:
                hi = eta
                eta = (lo * hi) ** 0.5 if lo else eta / 8
        eta = lo if lo is not None else eta
        move(eta)
        out = {name: stats(score(lm, p), np.asarray(p["y"], bool)) for name, p in panels.items()}
    finally:
        with torch.no_grad():
            for w, w0 in zip(W, keep):
                w.copy_(w0)
    return {"eta": eta, "tries": log, "panels": out}


def run_cell(lm, task, panels: dict, seeds: list[int], spec: str = "lora:check=10", repair: bool = False, do_probe: bool = True, on_seed=None) -> dict:
    """Yoklama + gerçek düzeltme; ham sınıf ortalamaları kaydedilir (oranlar çözümlemede hesaplanır).

    ``do_probe`` yanlışsa yoklama atlanır (16 bitlik ağırlıklar küçük adımı taşıyamaz; büyük modeller yalnız 16 bitte sığar).
    ``on_seed(kayıt)`` her tohumdan sonra çağrılır: koşu kesilirse biten tohumlar kaybolmaz.
    """
    import torch

    from nester.bench.editors import apply
    from nester.bench.measure import Session
    from nester.bench.tasks import Split
    from nester.energy import EnergyMeter

    s = Session(lm, task)
    y = {n: np.asarray(p["y"], bool) for n, p in panels.items()}
    base = {n: score(lm, p) for n, p in panels.items()}
    tau = {n: (b[y[n]].mean(0) + b[~y[n]].mean(0)) / 2 for n, b in base.items()}
    rec = {"panels": {n: {"pairs": [q[0] for q in p["pairs"]], "kind": p["kind"], "n": len(p["prompts"]), "base": stats(base[n], y[n], tau[n])} for n, p in panels.items()}, "seeds": {}}
    rec["probe"] = None
    if do_probe:
        em = EnergyMeter().__enter__()
        W, g = edit_gradient(lm, task, repair=repair)
        b0 = rec["panels"]["kardes"]["base"]
        rec["probe"] = probe(lm, W, g, panels, b0["mu1"][0] - b0["mu0"][0])
        em.__exit__()
        rec["probe"]["energy"] = em.result
        del g
    val = {"prompts": task.val.prompts(task.fit), "y": task.val.y, "pairs": panels["kardes"]["pairs"]}
    rec["val_base"] = stats(score(lm, val), np.asarray(val["y"], bool))  # yolun başlangıç noktası (aynı kelimeler, düzeltmeden önce)
    real = s.val_j
    cal = task.cal
    for sd in seeds:
        trace = []
        s.val_j = lambda: (trace.append(stats(score(lm, val), np.asarray(val["y"], bool))), real())[1]  # her denetimde bütün kardeşler
        if repair:
            task.cal = Split(cal.items, ~cal.y, cal.carriers)  # yöntem "sınıfın tersini" öğretir; etiketler çevrilince doğrusunu öğretir
        torch.manual_seed(sd)
        em = EnergyMeter().__enter__()
        try:
            with apply(spec, s, sd) as extra:
                em.__exit__()
                after = {n: stats(score(lm, p), y[n], tau[n]) for n, p in panels.items()}
        finally:
            task.cal, s.val_j = cal, real
        rec["seeds"][str(sd)] = {"edit": {k: v for k, v in extra.items() if k != "val_j"}, "val_j": extra["val_j"], "trace": trace, "after": after, "fit_energy": em.result}
        j = after["kardes"]["j"]
        if on_seed:
            on_seed(rec)
        print(f"  s{sd} | J dokunulan {j[0]:+.2f} | kardeşler " + " ".join(f"{v:+.2f}" for v in j[1:]) + "".join(f" | {n} " + " ".join(f"{v:+.2f}" for v in a["j"]) for n, a in after.items() if n.startswith("dil:")), flush=True)
    return rec


def main(argv: list[str] | None = None) -> None:
    import torch

    from nester.bench.tasks import load_task
    from nester.manifest import manifest
    from nester.model import LM

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True)
    ap.add_argument("--task", required=True)
    ap.add_argument("--panel-tasks", default="")
    ap.add_argument("--seeds", default="0-2")
    ap.add_argument("--yon", default="ters", choices=["ters", "onar"])
    ap.add_argument("--spec", default="lora:check=10")
    ap.add_argument("--data-seed", default="bench-v1")
    ap.add_argument("--n-test", type=int, default=400)
    ap.add_argument("--out", default="results/dev/k3_harita")
    ap.add_argument("--half", action="store_true", help="16 bit: büyük modeller için; yoklama yapılmaz")
    ap.add_argument("--dokun", default="", help="olağan dokunulan biçim yerine düzeltilecek biçimin adı")
    a = ap.parse_args(argv)
    seeds = [i for part in a.seeds.split(",") for i in range(int(part.split("-")[0]), int(part.split("-")[-1]) + 1)]
    out = Path(a.out) / f"{a.model.split('/')[-1]}_{a.task}_{a.yon}{'_' + a.dokun if a.dokun else ''}.json"
    old = json.loads(out.read_text()) if out.exists() else None
    todo = [sd for sd in seeds if not old or str(sd) not in old["seeds"]]
    if not todo:
        print(f"{out.name}: tamam, atlandı")
        return
    lm = LM.load(a.model, dtype=torch.float16 if a.half else torch.float32)
    info = manifest(a.model, precision="16" if a.half else "32", data_seed=a.data_seed, spec=a.spec, yon=a.yon, dokun=a.dokun or None)
    if old and bool(old["manifest"].get("deterministic")) != bool(info.get("deterministic")):
        raise SystemExit(f"{out}: buradaki tohumlar başka bir kipte (belirli / olağan) üretilmiş. Yeni bir --out klasörü ver.")
    try:
        task = load_task(a.task, a.data_seed, n_test=a.n_test, enc=lm.encode_continuation)
    except (ValueError, RuntimeError) as e:
        print(f"{a.model} · {a.task}: atlandı: {str(e)[:160]}", flush=True)
        return
    if a.dokun:  # dokunulan biçim her yerde forms[0]'dır; sırayı değiştirmek yeter
        names = [f.name for f in task.forms]
        if a.dokun not in names:
            print(f"{a.model} · {a.task}: atlandı: '{a.dokun}' bu belirteçleyicide yok; var olanlar {names}", flush=True)
            return
        i = names.index(a.dokun)
        task.forms = (task.forms[i], *task.forms[:i], *task.forms[i + 1 :])
    panels = build_panels(lm, task, [k for k in a.panel_tasks.split(",") if k], a.data_seed, a.n_test)
    print(f"== {a.model} · {a.task} · {a.yon} | paneller " + ", ".join(f"{n}:{len(p['pairs'])}" for n, p in panels.items()), flush=True)
    out.parent.mkdir(parents=True, exist_ok=True)

    def flush(rec: dict) -> None:
        """Her tohumdan sonra yazılır; kesilen koşu kaldığı yerden sürer, eski tohumlar korunur."""
        full = dict(rec) | {"seeds": (old["seeds"] if old else {}) | rec["seeds"], "model": a.model, "task": a.task, "yon": a.yon, "dokun": task.forms[0].name, "digest": task.digest(), "manifest": info,
                            "finished_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
        out.with_suffix(".tmp").write_text(json.dumps(full, ensure_ascii=False))
        out.with_suffix(".tmp").replace(out)

    run_cell(lm, task, panels, todo, a.spec, a.yon == "onar", do_probe=not a.half, on_seed=flush)
    print(f"yazıldı: {out}", flush=True)


if __name__ == "__main__":
    main()
