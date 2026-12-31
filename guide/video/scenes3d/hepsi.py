"""Bütün 3B çekimleri sırayla (ya da yan yana birkaç süreçle) çizer; yarıda kesilirse kaldığı yerden sürer.

  python guide/video/scenes3d/hepsi.py [--iz] [--yan 2] [--cekim acilis,ucus] [--oran 100]
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

B = Path(__file__).resolve().parent
SCENES = json.loads((B.parent / "scene_paths.json").read_text(encoding="utf-8"))
BLENDER = os.environ.get("BLENDER", "/Applications/Blender.app/Contents/MacOS/Blender")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--iz", action="store_true", help="yalnız ekran izleri")
    p.add_argument("--yan", type=int, default=2, help="aynı anda kaç süreç")
    p.add_argument("--cekim", default="")
    p.add_argument("--oran", type=int, default=100)
    p.add_argument("--ornek", type=int, default=32, help="piksel başına örnek; 48 ile gözle fark görülmedi, 32 üçte bir daha hızlı")
    p.add_argument("--on", action="store_true", help="önizleme: renders/preview altına, yarı boy, her 15 karede bir")
    a = p.parse_args()
    C = json.loads((B.parent / "zaman.json").read_text(encoding="utf-8"))["cekim"]
    secili = a.cekim.split(",") if a.cekim else [c["ad"] for c in C]
    isler = [(c["ad"], f"{i}/{a.yan}") for c in C if c["ad"] in secili for i in range(1 if a.iz else a.yan)]

    def kos(i):
        ad, parca = i
        k = [BLENDER, "-b", "--factory-startup", "-P", str(B / "cek.py"), "--", ad, str(B.parent / ("renders/preview" if a.on else "renders/3d") / SCENES[ad]), "--oran", "50" if a.on else str(a.oran), "--parca", parca, "--adim", "15" if a.on else "1", "--ornek", str(a.ornek)] + (["--iz"] if a.iz else [])
        r = subprocess.run(k, capture_output=True, text=True)
        c = [s for s in (r.stdout + r.stderr).splitlines() if s.startswith(("BITTI", "IZ ")) or "Error" in s or "Traceback" in s]
        print(time.strftime("%H:%M:%S"), ad, parca, "; ".join(c)[:300] or f"çıkış {r.returncode}", flush=True)
    with ThreadPoolExecutor(a.yan * (3 if a.iz else 1)) as h:
        list(h.map(kos, isler))


if __name__ == "__main__":
    main()
