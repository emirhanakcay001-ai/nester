"""Zaman planındaki bir 3B çekimi kurar ve karelerini çizer. Çizilmiş kareler atlanır; yarıda kesilen iş kaldığı yerden sürer.

  blender -b --factory-startup -P anlatim/video/sahne3b/cek.py -- <çekim> <hedef klasör> [--oran 100] [--kare 10,40] [--parca 0/2] [--adim 1]
"""
import argparse
import importlib
import json
import sys
import time
from pathlib import Path

B = Path(__file__).resolve().parent
sys.path.insert(0, str(B))


def kur(ad: str):
    """Çekimi, plandaki süresi ve anlarıyla kurar."""
    c = {"modul": "fon:kur", "bas": 0, "bit": 20, "an": {}} if ad == "fon" else next(x for x in json.loads((B.parent / "zaman.json").read_text(encoding="utf-8"))["cekim"] if x["ad"] == ad)
    modul, islev = c["modul"].split(":")
    return getattr(importlib.import_module(modul), islev)(sure=c["bit"] - c["bas"], **c["an"]), c


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("cekim")
    p.add_argument("hedef", type=Path)
    p.add_argument("--oran", type=int, default=100)
    p.add_argument("--kare", default="", help="yalnız bu kareler (önizleme; üstüne yazar)")
    p.add_argument("--parca", default="0/1", help="işi bölmek için: sıra/toplam")
    p.add_argument("--adim", type=int, default=1)
    p.add_argument("--ornek", type=int, default=0, help="piksel başına örnek (0: sahnenin kendi değeri)")
    p.add_argument("--iz", action="store_true", help="yalnız ekran izlerini ve olay anlarını yazar (iz.json)")
    a = p.parse_args(sys.argv[sys.argv.index("--") + 1:])
    t0 = time.time()
    s, c = kur(a.cekim)
    a.hedef.mkdir(parents=True, exist_ok=True)
    if a.ornek:
        s.s.eevee.taa_render_samples = a.ornek
    n = round((c["bit"] - c["bas"]) * 30)
    print(f"KURULDU {a.cekim} {time.time() - t0:.1f} sn, {n} kare", flush=True)
    if a.iz:
        (a.hedef / "iz.json").write_text(json.dumps(s.izle(), ensure_ascii=False), encoding="utf-8")
        print(f"IZ {a.cekim} {time.time() - t0:.1f} sn", flush=True)
    elif a.kare:
        for f in map(int, a.kare.split(",")):
            t = time.time()
            s.ciz(a.hedef, f, f, 1, a.oran, True)
            print(f"KARE {f} {time.time() - t:.1f} sn", flush=True)
    else:
        i, k = map(int, a.parca.split("/"))
        s.ciz(a.hedef, i * a.adim, n - 1, k * a.adim, a.oran)
        print(f"BITTI {a.cekim} {a.parca} {time.time() - t0:.0f} sn", flush=True)
