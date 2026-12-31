"""Doz–yanıt (keşif): düzeltme ilerledikçe her grup ne kadar değişiyor ve bu eğri eğitimden ÖNCE (ya da tek adımdan sonra) görülebiliyor mu?

Doz: dokunulan biçimin sınıf ayrımının, kendi özgün ayrımına oranla ne kadar oynadığı (1 = kural o biçimde silindi, 2 = tam ters döndü).
Harita deneyi (k3_harita.py) yalnız eğitimin SONUNA bakar; orada doz hücreden hücreye 3 ile 18 arasında değişiyor. Bu betik üç şeyi kaydeder:
  1. Gradyan ışını (eğitimsiz): özgün modelin ağırlıkları, düzeltme kaybının gradyanı yönünde ADIM ADIM büyüyen miktarlarda oynatılır;
     her dozda bütün paneller ölçülür; ağırlıklar aynen geri alınır. Eğitim yok, yalnız ileri geçiş. (Bilinen "ilk adım" öngörüsünün sonlu boyu.)
  2. Uyarlayıcı ışını (k adım): gerçek düzeltmenin yalnız ilk k adımı atılır (k = 1, 3); sonra uyarlayıcının ÖLÇEĞİ büyütülür (yön sabit kalır)
     ve her dozda paneller ölçülür. "Düzeltme başladığı yönde sürseydi ne olurdu?" sorusunun cevabı.
  3. Yol (gerçek düzeltme): sınama takımının LoRA yöntemi; seçilmiş adımlarda bütün paneller ve sıradan metindeki değişim ölçülür.
Çözümleme (analysis/doz.py) üçünü AYNI dozda karşılaştırır.

Öğe öğe puanlar <ad>.npz dosyasına, özetler <ad>.json dosyasına yazılır. Geliştirme koşusudur. Sınama takımının kodu (nester/) değiştirilmez.

  python experiments/k7_doz.py --model ytu-ce-cosmos/turkish-gpt2 --task tr_harmony --panel-tasks hu_harmony,en_number --seeds 0-2
  ... --evre ongoru   yalnız öngörüler (ışınlar); kayıt depoya eklenir, SONRA:
  ... --evre yol      gerçek düzeltme; kayıtlı öngörüye dokunulmaz
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

STEPS = (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 120, 160)  # yolun ölçüldüğü adımlar (ilk evre sık)
DOSES = (0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0)  # gradyan ışınının hedef dozları
TEXT_STEPS = (1, 3, 5, 7, 10, 15, 20, 30, 40, 60, 80, 160)  # sıradan metindeki değişimin ölçüldüğü adımlar (pahalı ölçüm: sözlük boyunda dağılımlar)
LORA_K = (1, 3)  # uyarlayıcı ışını: kaç gerçek adımdan sonra ölçek büyütülür
REHEARSAL_MAX = 16  # kısa prova en çok kaç adım sürer (dokunulan biçim hedef doza daha önce varırsa ölçüm orada biter)
LORA_DOSES = (0.25, 0.5, 0.75, 1.0)  # 1'in ötesine ölçekle gidilemiyor (ışın doyuyor); ön izleme 0,5 ve 0,75'teki paydan hesaplanır


def _k3():
    spec = importlib.util.spec_from_file_location("k3_harita_doz", ROOT / "experiments" / "k3_harita.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def score_all(lm, panels: dict) -> dict[str, np.ndarray]:
    """Bütün panellerin öğe × çift puanları. Aynı istemleri paylaşan paneller tek ileri geçişte puanlanır (sayılar aynıdır; yalnız daha hızlı)."""
    groups: dict[tuple, list[str]] = {}
    for n, p in panels.items():
        groups.setdefault(tuple(p["prompts"]), []).append(n)
    out = {}
    for prompts, names in groups.items():
        S = lm.score_pairs(list(prompts), [(o, z) for n in names for _, o, z in panels[n]["pairs"]])
        at = 0
        for n in names:
            k = len(panels[n]["pairs"])
            out[n] = S[:, at : at + k].astype(np.float32)
            at += k
    return out


def find_lora(lm):
    """Modele o an takılı LoRA uyarlayıcısı (düzeltme yöntemi onu içeride kurar; kancasının kapanışından bulunur)."""
    from nester.baselines import target_modules

    for _, mod in target_modules(lm, "all"):
        for fn in mod._forward_hooks.values():
            cells = dict(zip(fn.__code__.co_freevars, fn.__closure__ or ()))
            if "self" in cells and type(cells["self"].cell_contents).__name__ == "LoRA":
                return cells["self"].cell_contents
    raise RuntimeError("takılı bir LoRA uyarlayıcısı bulunamadı")


def separation(S: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Çift başına sınıf ayrımı: sınıf-1 öğelerinin ortalama puanı − sınıf-0 öğelerinin ortalama puanı."""
    return S[y].mean(0) - S[~y].mean(0)


def dose_of(sep_now: float, sep_base: float, direction: float) -> float:
    """Dokunulan biçimin dozu. ``direction``: ters öğretmede −1 (ayrım küçülür), onarımda +1 (ayrım büyür)."""
    return direction * (sep_now - sep_base) / abs(sep_base)


def find_etas(f, doses, eta0: float, d0: float = 0.0, grow: float = 2.0, scan: int = 40, bisect: int = 7) -> list[dict]:
    """Her hedef doz için adım boyu. ``f(eta)`` küçük bir alt kümede dozu döndürür; ağırlıkları kendisi geri almaz.

    Adım geometrik büyütülür; hedef aşılınca iki adım arasında ikiye bölme yapılır. Doz artmayı bırakırsa (model bozuldu ya da doydu)
    ulaşılamayan hedefler ``reached = False`` ile bildirilir. ``d0``: adım sıfırken doz (yeniden nişan alınan parçalarda sıfır değildir).
    """
    pts = [(0.0, d0)]
    eta, best = eta0, d0
    top = max(doses)
    for _ in range(scan):
        d = f(eta)
        if not np.isfinite(d):
            break
        pts.append((eta, d))
        best = max(best, d)
        if d >= top or (len(pts) > 6 and d < 0.5 * best):
            break
        eta *= grow
    out = []
    for target in doses:
        hi = next((i for i, (_, d) in enumerate(pts) if d >= target), None)
        if hi is None or hi == 0:
            out.append({"target": target, "reached": False, "eta": None})
            continue
        (lo_e, lo_d), (hi_e, hi_d) = pts[hi - 1], pts[hi]
        for _ in range(bisect):
            if abs(hi_d - target) <= 0.03 * target:
                break
            mid = (lo_e * hi_e) ** 0.5 if lo_e > 0 else hi_e / 2
            d = f(mid)
            if np.isfinite(d) and d >= target:
                hi_e, hi_d = mid, d
            else:
                lo_e, lo_d = mid, d
        out.append({"target": target, "reached": True, "eta": hi_e, "sub_dose": hi_d})
    return out


def ray(lm, task, panels: dict, direction: float, repair: bool, doses=DOSES, reaim_from: float | None = None, tag: str = "ray") -> tuple[list[dict], dict[str, np.ndarray]]:
    """Eğitimsiz öngörü: ağırlıklar düzeltme kaybının gradyanı yönünde oynatılır, her hedef dozda paneller ölçülür, sonunda ağırlıklar aynen geri gelir.

    ``reaim_from`` yoksa tek gradyan kullanılır (özgün modelin gradyanı; hep aynı doğru boyunca gidilir). Varsa, o dozdan başlayarak ulaşılan her
    hedefte gradyan varılan noktada yeniden hesaplanır ve oradan devam edilir (parça parça doğru). Eniyileyici, LoRA ya da adım sayısı yoktur.
    """
    import torch

    k3 = _k3()
    W0, g = k3.edit_gradient(lm, task, repair=repair)
    origin = [w.detach().clone() for w in W0]
    start = [w.clone() for w in origin]  # o anki parçanın başlangıcı
    k = panels["kardes"]
    sub = {"prompts": k["prompts"][:96], "pairs": k["pairs"][:1]}
    ysub = np.asarray(k["y"][:96], bool)
    s0 = float(separation(k3.score(lm, sub), ysub)[0])
    norm = lambda xs: float(sum((x.float() ** 2).sum() for x in xs) ** 0.5)

    def move(e: float) -> None:
        with torch.no_grad():
            for w, w0, x in zip(W0, start, g):
                w.copy_(w0 - e * x.to(w.dtype))

    def f(e: float) -> float:
        move(e)
        return dose_of(float(separation(k3.score(lm, sub), ysub)[0]), s0, direction)

    arrays: dict[str, np.ndarray] = {}
    found: list[dict] = []
    grads, at = 1, 0.0  # at: o anki parçanın başlangıç dozu (alt kümede)
    try:
        for i, target in enumerate(doses):
            r = find_etas(f, [target], 1e-4 * norm(origin) / max(norm(g), 1e-30), d0=at)[0] if target > at else {"target": target, "reached": False, "eta": None}
            found.append(r | {"gradients": grads})
            if not r["reached"]:
                break
            move(r["eta"])
            arrays |= {f"{tag}|{i}|{name}": v for name, v in score_all(lm, panels).items()}
            if reaim_from is not None and target >= reaim_from:
                start = [w.detach().clone() for w in W0]
                at = r["sub_dose"]
                _, g = k3.edit_gradient(lm, task, repair=repair)  # gradyan, varılan noktada yeniden
                grads += 1
        found += [{"target": t, "reached": False, "eta": None} for t in doses[len(found):]]
    finally:
        with torch.no_grad():
            for w, w0 in zip(W0, origin):
                w.copy_(w0)
    return found, arrays


def lora_ray(lm, s, panels: dict, seed: int, k: int, direction: float, spec: str = "lora", doses=LORA_DOSES, tag: str = "lora1") -> tuple[list[dict], dict[str, np.ndarray]]:
    """Gerçek düzeltmenin ilk ``k`` adımı atılır; sonra uyarlayıcının ölçeği büyütülerek her hedef doza gidilir (yön sabit), paneller ölçülür.

    Uyarlayıcı çıkışta kaldırılır; model özgün hâline döner. ``found[i]["eta"]``: ölçeğin kaç katına çıkarıldığı (1 = k adımın kendisi).
    """
    from nester.bench.editors import apply

    k3 = _k3()
    kp = panels["kardes"]
    sub = {"prompts": kp["prompts"][:96], "pairs": kp["pairs"][:1]}
    ysub = np.asarray(kp["y"][:96], bool)
    s0 = float(separation(k3.score(lm, sub), ysub)[0])
    arrays: dict[str, np.ndarray] = {}
    with apply(f"{spec}{',' if ':' in spec else ':'}steps={k},check={k}", s, seed):
        lora = find_lora(lm)
        scale0 = lora.scale

        def f(a: float) -> float:
            lora.scale = scale0 * a
            return dose_of(float(separation(k3.score(lm, sub), ysub)[0]), s0, direction)

        try:
            found = find_etas(f, doses, 0.25)
            for i, r in enumerate(found):
                if r["reached"]:
                    lora.scale = scale0 * r["eta"]
                    arrays |= {f"{tag}|{i}|{name}": v for name, v in score_all(lm, panels).items()}
        finally:
            lora.scale = scale0
    return found, arrays


def summary(arrays: dict[str, np.ndarray], prefix: str, panels: dict, y: dict, tau: dict) -> dict:
    """Bir ölçüm anının panel özetleri (k3_harita ile aynı alanlar): sınıf ortalamaları, yanlış oranı, J."""
    k3 = _k3()
    return {name: k3.stats(arrays[f"{prefix}|{name}"].astype(float), y[name], tau[name]) for name in panels if f"{prefix}|{name}" in arrays}


def run_cell(lm, task, panels: dict, seeds: list[int], repair: bool = False, steps=STEPS, doses=DOSES, lora_k=LORA_K, lora_doses=LORA_DOSES, spec: str = "lora",
             on_seed=None, old: dict | None = None, text_steps=TEXT_STEPS, stage: str = "hepsi", old_rec: dict | None = None, gradient_ray: bool = True,
             rehearsal: float | None = None) -> tuple[dict, dict]:
    """Gradyan ışını + uyarlayıcı ışınları (öngörü evresi) ve gerçek düzeltmenin yolu (yol evresi). Dönen: (özet kaydı, öğe öğe puan dizileri).

    ``stage``: 'ongoru' yalnız öngörüleri, 'yol' yalnız yolu, 'hepsi' ikisini de üretir. ``old_rec`` verilirse oradaki öngörüler ve tohumlar korunur:
    kayıtlı bir öngörü yeniden HESAPLANMAZ (öngörü, yol ortada yokken kaydedilmiş olarak kalır).
    ``gradient_ray`` yanlışsa gradyan ışını atlanır (16 bitlik ağırlıklar küçük adımı taşıyamaz); uyarlayıcı ışını 16 bitte de çalışır (ağırlıklara dokunmaz).
    ``rehearsal`` (ör. 0,75): öngörü evresine KISA PROVA eklenir: gerçek düzeltmenin ilk adımları atılır ve dokunulan biçim bu doza varana dek her adımda
    paneller ölçülür (en çok REHEARSAL_MAX adım); sonra uyarlayıcı kaldırılır. Yolun başıyla aynı hesaptır; ayrı anahtarla ("prova|…") saklanır.
    """
    import torch

    from nester.bench.editors import apply
    from nester.bench.measure import Session
    from nester.bench.tasks import Split

    direction = 1.0 if repair else -1.0
    s = Session(lm, task)
    y = {n: np.asarray(p["y"], bool) for n, p in panels.items()}
    arrays: dict[str, np.ndarray] = dict(old or {})
    arrays |= {f"base|{n}": v for n, v in score_all(lm, panels).items()}
    tau = {n: (arrays[f"base|{n}"][y[n]].mean(0) + arrays[f"base|{n}"][~y[n]].mean(0)) / 2 for n in panels}
    rec = {"panels": {n: {"pairs": [q[0] for q in p["pairs"]], "kind": p["kind"], "n": len(p["prompts"]), "y": y[n].astype(int).tolist()} for n, p in panels.items()},
           "base": summary(arrays, "base", panels, y, tau), "steps": list(steps), "doses": list(doses), "lora_k": list(lora_k), "lora_doses": list(lora_doses), "direction": direction,
           "seeds": dict((old_rec or {}).get("seeds", {}))}
    pts = lambda tag, found: {str(i): summary(arrays, f"{tag}|{i}", panels, y, tau) for i, r in enumerate(found) if r["reached"]}
    # 1) Gradyan ışını: eğitim yok
    if old_rec and "ray" in old_rec:
        rec["ray"] = old_rec["ray"]
    elif stage in ("hepsi", "ongoru") and gradient_ray:
        t0, tok0 = time.time(), lm.tokens_forward
        found, ra = ray(lm, task, panels, direction, repair, doses)
        arrays |= ra
        rec["ray"] = {"points": found, "panels": pts("ray", found), "seconds": time.time() - t0, "tokens_forward": lm.tokens_forward - tok0}
    real, cal = s.val_j, task.cal
    want = set(steps)
    for sd in seeds:
        out = dict(rec["seeds"].get(str(sd), {}))
        need_forecast = stage in ("hepsi", "ongoru") and "lora_rays" not in out
        need_path = stage in ("hepsi", "yol") and "path" not in out
        # Kısa prova, öngörüsü önceden kaydedilmiş bir tohuma SONRADAN da eklenebilir (yol henüz yokken); kayıtlı öngörüye dokunulmaz.
        need_rehearsal = bool(rehearsal) and stage in ("hepsi", "ongoru") and "rehearsal" not in out and "path" not in out
        if repair:
            task.cal = Split(cal.items, ~cal.y, cal.carriers)  # yöntem "sınıfın tersini" öğretir; etiketler çevrilince doğrusunu öğretir
        try:
            if need_forecast:  # 2) Uyarlayıcı ışınları: ilk k adım + ölçek
                out["lora_rays"] = {}
                for k in lora_k:
                    torch.manual_seed(sd)
                    t0, tok0 = time.time(), lm.tokens_forward
                    found, ra = lora_ray(lm, s, panels, sd, k, direction, spec, lora_doses, tag=f"lora{k}|s{sd}")
                    arrays |= ra
                    out["lora_rays"][str(k)] = {"points": found, "panels": pts(f"lora{k}|s{sd}", found), "seconds": time.time() - t0, "tokens_forward": lm.tokens_forward - tok0}
            if need_rehearsal:  # 2b) Kısa prova: ilk adımlar, dokunulan biçim hedef doza varana dek her adımda ölçüm
                b0 = float(separation(arrays["base|kardes"].astype(float), y["kardes"])[0])
                reh = {"step": 0, "reached": None, "doses": {}}

                def watch() -> float:
                    reh["step"] += 1
                    if reh["reached"] is None:
                        got = score_all(lm, panels)
                        arrays.update({f"prova|s{sd}|t{reh['step']}|{n}": v for n, v in got.items()})
                        d = dose_of(float(separation(got["kardes"].astype(float), y["kardes"])[0]), b0, direction)
                        reh["doses"][str(reh["step"])] = d
                        if d >= rehearsal:
                            reh["reached"] = reh["step"]
                    return 0.0

                s.val_j = watch
                torch.manual_seed(sd)
                t0 = time.time()
                with apply(f"{spec}{',' if ':' in spec else ':'}check=1,steps={REHEARSAL_MAX}", s, sd):
                    pass
                s.val_j = real
                out["rehearsal"] = {"target": rehearsal, "reached_at": reh["reached"], "doses": reh["doses"], "seconds": time.time() - t0}
            if need_path:  # 3) Yol: gerçek düzeltme, seçilmiş adımlarda bütün paneller ve sıradan metin
                state = {"step": 0, "last": 0.0, "tok": 0, "sec": 0.0, "text": {}}

                def hook() -> float:
                    state["step"] += 1
                    if state["step"] in want:
                        a, b = time.time(), lm.tokens_forward
                        arrays.update({f"s{sd}|t{state['step']}|{n}": v for n, v in score_all(lm, panels).items()})
                        if state["step"] in text_steps:
                            state["text"][str(state["step"])] = {"own": s._text_kl("eval"), "other": s._text_kl("other")["free"]}
                        state["last"] = real()
                        state["tok"] += lm.tokens_forward - b
                        state["sec"] += time.time() - a
                    return state["last"]

                s.val_j = hook
                torch.manual_seed(sd)
                t0, tok0 = time.time(), lm.tokens_forward
                with apply(f"{spec}{',' if ':' in spec else ':'}check=1,steps={max(steps)}", s, sd) as extra:
                    pass
                out |= {"edit": {k: v for k, v in extra.items() if k != "val_j"}, "path": {str(t): summary(arrays, f"s{sd}|t{t}", panels, y, tau) for t in steps}, "text": state["text"],
                        "seconds_total": time.time() - t0, "seconds_measuring": state["sec"], "tokens_total": lm.tokens_forward - tok0, "tokens_measuring": state["tok"]}
        finally:
            task.cal, s.val_j = cal, real
        rec["seeds"][str(sd)] = out
        if on_seed:
            on_seed(rec, arrays)
        if need_path:
            b0 = float(separation(arrays["base|kardes"].astype(float), y["kardes"])[0])
            d = [dose_of(float(separation(arrays[f"s{sd}|t{t}|kardes"].astype(float), y["kardes"])[0]), b0, direction) for t in steps]
            print(f"  s{sd} | doz: " + " ".join(f"{t}:{v:.2f}" for t, v in zip(steps, d)), flush=True)
        else:
            print(f"  s{sd} | öngörü kaydedildi", flush=True)
    return rec, arrays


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
    ap.add_argument("--spec", default="lora")
    ap.add_argument("--data-seed", default="bench-v1")
    ap.add_argument("--n-test", type=int, default=400)
    ap.add_argument("--out", default="results/dev/k7_dose_full")
    ap.add_argument("--dokun", default="")
    ap.add_argument("--adimlar", type=int, default=160, help="eğitim adımı (olağan 160). Daha uzunu için yola 240, 320, 480, 640 adımları eklenir; kayıt ayrı bir --out klasörüne yazılmalı")
    ap.add_argument("--prova", type=float, default=0.0, help="öngörü evresine kısa prova ekler: gerçek düzeltmenin ilk adımları, dokunulan biçim bu doza (ör. 0.75) varana dek ölçülür")
    ap.add_argument("--half", action="store_true", help="16 bit: büyük modeller için; gradyan ışını yapılmaz (uyarlayıcı ışını ve yol yapılır)")
    ap.add_argument("--evre", default="hepsi", choices=["hepsi", "ongoru", "yol"], help="ongoru: yalnız öngörüler (eğitimden önce kaydetmek için); yol: yalnız gerçek düzeltme; hepsi: ikisi")
    a = ap.parse_args(argv)
    seeds = [i for part in a.seeds.split(",") for i in range(int(part.split("-")[0]), int(part.split("-")[-1]) + 1)]
    out = Path(a.out) / f"{a.model.split('/')[-1]}_{a.task}_{a.yon}{'_' + a.dokun if a.dokun else ''}.json"
    old = json.loads(out.read_text()) if out.exists() else None
    if old and "steps" not in old:
        raise SystemExit(f"{out}: bu dosya başka bir deneyin (eski biçimli) kaydı. Yeni bir --out klasörü ver.")
    has = lambda sd, key: bool(old) and key in old["seeds"].get(str(sd), {})
    todo = [sd for sd in seeds if (a.evre != "yol" and not has(sd, "lora_rays")) or (a.evre != "ongoru" and not has(sd, "path"))
            or (a.prova and a.evre != "yol" and not has(sd, "rehearsal") and not has(sd, "path"))]  # yalnız kısa provası eksik olan tohum da iştir
    if not todo:
        print(f"{out.name}: tamam, atlandı")
        return
    lm = LM.load(a.model, dtype=torch.float16 if a.half else torch.float32)  # gradyan ışını küçük adımlar ister: 16 bitte yuvarlamada kaybolur
    info = manifest(a.model, precision="16" if a.half else "32", data_seed=a.data_seed, spec=a.spec, yon=a.yon, dokun=a.dokun or None)
    if old and old["manifest"].get("precision") != info["precision"]:
        raise SystemExit(f"{out}: buradaki kayıt {old['manifest'].get('precision')} bitte üretilmiş. Yeni bir --out klasörü ver.")
    if old and bool(old["manifest"].get("deterministic")) != bool(info.get("deterministic")):
        raise SystemExit(f"{out}: buradaki tohumlar başka bir kipte (belirli / olağan) üretilmiş. Yeni bir --out klasörü ver.")
    k3 = _k3()
    try:
        task = load_task(a.task, a.data_seed, n_test=a.n_test, enc=lm.encode_continuation)
    except (ValueError, RuntimeError) as e:
        print(f"{a.model} · {a.task}: atlandı: {str(e)[:160]}", flush=True)
        return
    if a.dokun:
        names = [f.name for f in task.forms]
        if a.dokun not in names:
            print(f"{a.model} · {a.task}: atlandı: '{a.dokun}' bu belirteçleyicide yok; var olanlar {names}", flush=True)
            return
        i = names.index(a.dokun)
        task.forms = (task.forms[i], *task.forms[:i], *task.forms[i + 1 :])
    panels = k3.build_panels(lm, task, [k for k in a.panel_tasks.split(",") if k], a.data_seed, a.n_test)
    print(f"== {a.model} · {a.task} · {a.yon} | paneller " + ", ".join(f"{n}:{len(p['pairs'])}" for n, p in panels.items()), flush=True)
    out.parent.mkdir(parents=True, exist_ok=True)
    npz = out.with_suffix(".npz")
    old_arrays = dict(np.load(npz)) if (old and npz.exists()) else {}

    def flush(rec: dict, arrays: dict) -> None:
        now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        full = dict(rec) | {"model": a.model, "task": a.task, "yon": a.yon, "dokun": task.forms[0].name, "digest": task.digest(), "manifest": info, "finished_utc": now,
                            "stages": (old.get("stages", []) if old else []) + [{"evre": a.evre, "prova": a.prova or None, "seeds": todo, "finished_utc": now, "git": info.get("git"), "code_sha256": info.get("code_sha256"),
                                                                                  "device": info.get("device"), "deterministic": info.get("deterministic")}]}
        tmp = npz.with_name(npz.stem + ".tmp.npz")
        np.savez_compressed(tmp, **arrays)
        tmp.replace(npz)
        out.with_suffix(".tmp").write_text(json.dumps(full, ensure_ascii=False))
        out.with_suffix(".tmp").replace(out)

    steps = tuple(t for t in STEPS if t <= a.adimlar) + tuple(t for t in (240, 320, 480, 640) if t <= a.adimlar)
    if steps[-1] != a.adimlar:
        steps += (a.adimlar,)
    if old and old["steps"] != list(steps):
        raise SystemExit(f"{out}: buradaki kayıt başka adım sayısıyla üretilmiş ({old['steps'][-1]}). Yeni bir --out klasörü ver.")
    run_cell(lm, task, panels, todo, a.yon == "onar", steps=steps, doses=DOSES, lora_k=LORA_K, lora_doses=LORA_DOSES, spec=a.spec, on_seed=flush, old=old_arrays, stage=a.evre, old_rec=old, gradient_ray=not a.half,
             text_steps=tuple(sorted({t for t in TEXT_STEPS if t <= a.adimlar} | {a.adimlar})), rehearsal=a.prova or None)
    import hashlib

    print(f"yazıldı: {out} (evre: {a.evre}; sha256 {hashlib.sha256(out.read_bytes() + npz.read_bytes()).hexdigest()[:16]})", flush=True)


if __name__ == "__main__":
    main()
