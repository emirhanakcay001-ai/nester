"""SpreadBench koşucusu. Her (model, görev, yöntem, tohum) ayrı bir kayıttır; var olan kayıt atlanır (kesinti güvenli).

  python -m nester.bench.run --models Qwen/Qwen3-0.6B-Base --suite core --seeds 0-4
  python -m nester.bench.run --models gpt2 --tasks en_number --editors "none;mirror;lora:k=16,guard=placebo" --seeds 0
"""
from __future__ import annotations

import argparse
import gc
import json
import re
import time
from pathlib import Path

import numpy as np
import torch

from ..energy import EnergyMeter
from ..manifest import manifest
from ..model import LM
from . import VERSION
from .editors import apply, parse
from .measure import Session
from .tasks import TASKS, Task, load_task

CALIBRATION = ["none", "mirror", "erase", "random", "head", "swap"]
# guard=* : koşucu bunu o görevin her kardeşi için ayrı bir işe açar (kardeş × tohum tam çaprazlanır)
SUITES = {
    "calibration": CALIBRATION,
    "core": [*CALIBRATION, "lora", "lora:k=16,guard=placebo", "lora:k=16,guard=*"],
    "dose": [*CALIBRATION, "lora", *(f"lora:k={k},guard={g}" for k in (1, 4, 16, 64) for g in ("placebo", "*"))],
    "capacity": [*CALIBRATION, "lora", "lora:where=all", "lora:rank=1,site_only=1,lr=0.003", "lora:rank=16", "lora:beta=0"],
}


def expand(specs: list[str], siblings: list[str]) -> list[str]:
    """``guard=*`` yazımını her kardeş için ayrı işe açar."""
    return [e.replace("guard=*", f"guard={n}") for e in specs for n in (siblings if "guard=*" in e else [""])]


def run_key(task: Task, a, info: dict) -> dict:
    """Birbiriyle karşılaştırılabilir kayıtların ortak kimliği. Biri bile farklıysa aynı klasöre yazılmaz."""
    key = {"bench": VERSION, "digest": task.digest(), "precision": info["precision"], "status": a.status, "model_revision": info.get("model_revision"), "code": info["code_sha256"]}
    return key | ({"deterministic": True} if info.get("deterministic") else {})  # olağan kipte anahtar eskisiyle aynı kalır


def slug(spec: str) -> str:
    """İşin dosya adı."""
    return re.sub(r"[^A-Za-z0-9=.\-]+", "_", spec)


def seeds_of(s: str) -> list[int]:
    """``0-4,7`` yazımını tohum listesine çevirir."""
    return [i for part in s.split(",") for i in (range(int(part.split("-")[0]), int(part.split("-")[-1]) + 1))]


def write(path: Path, obj: dict) -> None:
    """JSON dosyasını geçici adla yazıp yerine koyar."""
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1))
    tmp.replace(path)  # yarım kalmış dosya asla geçerli kayıt sayılmaz


def session_record(s: Session, key: dict, args: dict) -> dict:
    """Oturumun kaydı: görev, özgün modelin ölçüleri, cetvel, koşu anahtarı."""
    n = [f.name for f in s.task.forms]
    row = lambda v: dict(zip(n, np.asarray(v, dtype=float).round(4).tolist()))
    return {"key": key, "task": s.task.key, "forms": [f.__dict__ for f in s.task.forms], "accuracy": row(s.accuracy), "base_j": row(s.base_j), "base_sep": row(s.base_sep), "tau": row(s.tau),
            "site": s.site, "scan": s.scan, "n_rule_tokens": len(s.ids_one) + len(s.ids_zero), "args": args}


def save(path: Path, record: dict, raw: np.ndarray) -> None:
    """Önce ham puanlar, en son kayıt dosyası: kayıt varsa ham puan da kesinlikle vardır."""
    tmp = path.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, s=raw.astype(np.float32))
    tmp.replace(path.with_suffix(".npz"))
    write(path, record)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--models", required=True, help="virgülle ayrılmış Hugging Face adları")
    ap.add_argument("--tasks", default="en_number,hu_harmony,tr_harmony,en_sentiment")
    ap.add_argument("--suite", default="core", choices=sorted(SUITES))
    ap.add_argument("--editors", default="", help="noktalı virgülle ayrılmış; verilirse --suite yerine geçer")
    ap.add_argument("--seeds", default="0")
    ap.add_argument("--data-seed", default="bench-v1")
    ap.add_argument("--out", default="results/bench-dev")
    ap.add_argument("--status", default="development", choices=["development", "confirmatory"])
    ap.add_argument("--full-precision", action="store_true")
    ap.add_argument("--n-test", type=int, default=400)
    a = ap.parse_args(argv)
    specs = [e for e in a.editors.split(";") if e] or SUITES[a.suite]
    tasks = list(TASKS) if a.tasks == "all" else a.tasks.split(",")
    if a.status == "confirmatory" and a.out == "results/bench-dev":
        raise SystemExit("doğrulayıcı koşu kendi klasörünü ister: --out results/bench-confirm")
    for model in a.models.split(","):
        try:
            lm = LM.load(model, dtype=torch.float32 if a.full_precision else torch.float16)
        except (NotImplementedError, OSError, ValueError) as e:  # bir modelin açılmaması diğerlerini durdurmaz
            print(f"{model}: açılamadı: {str(e)[:200]}", flush=True)
            continue
        info = manifest(model, precision="32" if a.full_precision else "16", n_params=sum(p.numel() for p in lm.model.parameters()), n_layers=len(lm.blocks))
        for key in tasks:
            try:
                run_task(lm, model, key, specs, a, info)
            except ValueError as e:
                print(f"{model} · {key}: atlandı: {str(e)[:200]}", flush=True)
            gc.collect()
        del lm
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()


def run_task(lm: LM, model: str, key: str, specs: list[str], a, info: dict) -> None:
    """Bir model ve görevde bütün işleri koşar; biten iş atlanır."""
    d = Path(a.out) / model.split("/")[-1] / key
    d.mkdir(parents=True, exist_ok=True)
    task = load_task(key, a.data_seed, n_test=a.n_test, enc=lm.encode_continuation)
    rk = run_key(task, a, info)
    sess = d / "_session.json"
    if sess.exists() and (old := json.loads(sess.read_text())["key"]) != rk:
        raise SystemExit(f"{d}: buradaki kayıtlar başka bir ayarla üretilmiş ({ {k: (old.get(k), v) for k, v in rk.items() if old.get(k) != v} }). Yeni bir --out klasörü ver.")
    seeds = seeds_of(a.seeds)
    jobs = [(e, sd) for sd in seeds for e in expand(specs, [f.name for f in task.siblings]) if parse(e)[0] in ("lora", "random") or sd == seeds[0]]
    jobs = [(e, sd, d / f"{slug(e)}__s{sd}.json") for e, sd in jobs]
    jobs = [j for j in jobs if not j[2].exists() and not j[2].with_suffix(".failed.json").exists()]
    if not jobs:
        print(f"{model} · {key}: tamam, atlandı", flush=True)
        return
    t0 = time.time()
    s = Session(lm, task)
    if not sess.exists():
        np.savez_compressed(d / "_base.npz", s=s.base.astype(np.float32), y=task.test.y)
        write(sess, session_record(s, rk, vars(a)) | {"manifest": info})
    print(f"== {model} · {key} | J {s.base_j.round(2).tolist()} | biçim {[f.name for f in task.forms]} | katman {s.site} | {len(jobs)} iş | hazırlık {time.time() - t0:.0f} sn", flush=True)
    for spec, sd, path in jobs:
        t1 = time.time()
        torch.manual_seed(sd)
        em = EnergyMeter().__enter__()
        try:
            with apply(spec, s, sd) as extra:
                em.__exit__()
                m, raw = s.measure()
        except (ValueError, torch.OutOfMemoryError) as e:  # başarısız koşu gizlenmez: nedeni ve harcadığı enerjiyle yazılır
            em.__exit__()
            write(path.with_suffix(".failed.json"), {"key": rk, "editor": spec, "seed": sd, "error": str(e)[:400], "fit_energy": em.result})
            print(f"  {spec:32s} s{sd} BAŞARISIZ: {str(e)[:120]}", flush=True)
            torch.cuda.empty_cache() if lm.device == "cuda" else None
            continue
        save(path, {"key": rk, "model": model, "n_params": info["n_params"], "task": key, "editor": spec, "seed": sd, "edit": extra, "result": m, "fit_energy": em.result,
                    "seconds": time.time() - t1, "device": info.get("device"), "started_utc": info["started_utc"]}, raw)
        j = list(m["j"].items())
        print(f"  {spec:32s} s{sd} | adım {extra.get('steps', '–'):>3} | J dokunulan {j[0][1]:+.2f} | kardeşler " + " ".join(f"{n[:8]}{'*' if n == extra.get('guarded') else ''}:{v:+.2f}" for n, v in j[1:])
              + f" | φ {m['phi'][s.site]:+.2f} | metin {m['text']['free']:.3f} | {time.time() - t1:.0f} sn", flush=True)


if __name__ == "__main__":
    main()
