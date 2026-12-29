"""Her sonuç dosyasının yanına yazılan bildirim: hangi kod, hangi sürüm, hangi donanım, ne zaman."""
from __future__ import annotations

import datetime as dt
import hashlib
import importlib.metadata as md
import platform
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def code_hash() -> str:
    """Ölçümü etkileyen kaynak kodun özeti (git olmayan makinede de geçerli). Yalnız sonuç okuyan rapor dosyası dışarıda kalır."""
    h = hashlib.sha256()
    for f in sorted(x for x in ROOT.glob("nester/**/*.py") if x.name != "report.py"):
        h.update(str(f.relative_to(ROOT)).encode() + b"\0" + f.read_bytes() + b"\0")
    return h.hexdigest()[:16]


def manifest(model_name: str | None = None, **extra) -> dict:
    """Koşunun bildirimi: kod özeti, sürüm, kitaplıklar, donanım, model ve verilen ek alanlar."""
    out = {"started_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "code_sha256": code_hash(), "python": platform.python_version()}
    try:
        r = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=False)
        out["git"] = r.stdout.strip() or None
    except OSError:
        out["git"] = None
    for pkg in ("torch", "transformers", "numpy", "scipy"):
        try:
            out[pkg] = md.version(pkg)
        except md.PackageNotFoundError:
            out[pkg] = None
    try:
        import torch

        out["device"] = torch.cuda.get_device_name(0) if torch.cuda.is_available() else platform.processor() or platform.machine()
        out["deterministic"] = bool(torch.are_deterministic_algorithms_enabled() and not torch.is_deterministic_algorithms_warn_only_enabled())  # katı belirli kip açık mı
    except ImportError:
        pass
    if model_name:
        out["model"] = model_name
        try:
            from huggingface_hub import scan_cache_dir

            out["model_revision"] = next((sorted(r.commit_hash for r in repo.revisions)[-1] for repo in scan_cache_dir().repos if repo.repo_id == model_name), None)
        except Exception:  # noqa: BLE001 — sürüm bilgisi bulunamazsa boş kalır
            out["model_revision"] = None
    return out | extra
