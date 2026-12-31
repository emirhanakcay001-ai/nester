"""Bitmiş kareleri baştan sona denetler: eksik, donmuş, kararmış, ani sıçrayan kare ya da eksik 3B kare var mı?

  python guide/video/kontrol.py [--dil en]        sorun varsa çıkış kodu 1
"""
from __future__ import annotations

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

B = Path(__file__).resolve().parent
SCENES = json.loads((B / "scene_paths.json").read_text(encoding="utf-8"))
EK = f"_{sys.argv[sys.argv.index('--dil') + 1]}" if "--dil" in sys.argv else ""


def oku(p: Path) -> np.ndarray | None:
    if not p.is_file():
        return None
    im = Image.open(p)
    im.draft("RGB", (480, 270))
    return np.asarray(im.convert("L").resize((240, 135), Image.BILINEAR), np.float32)


def main() -> None:
    Z = json.loads((B / f"zaman{EK}.json").read_text(encoding="utf-8"))
    K, n = Z["kare"], round(Z["sure"] * Z["kare"])
    sorun = [f"3B kare eksik: {c['ad']} {i}" for c in Z["cekim"] for i in range(c["kare"]) if not (B / "renders/3d" / SCENES[c["ad"]] / f"{i:05d}.png").is_file()]
    with ThreadPoolExecutor(6) as h:
        F = list(h.map(oku, (B / f"renders/2d{EK}" / f"{i:05d}.jpg" for i in range(n))))
    sorun += [f"kare eksik: {i} ({i / K:.2f} sn)" for i, f in enumerate(F) if f is None]
    if any(f is None for f in F):
        print("\n".join(sorun[:20]), f"\ntoplam {len(sorun)} sorun")
        sys.exit(1)
    ad = lambda t: next(s["ad"] for s in reversed(Z["kesit"]) if t >= s["bas"])  # noqa: E731
    parlak = np.array([f.mean() for f in F])
    fark = np.array([0.0] + [np.abs(a - b).mean() for a, b in zip(F, F[1:])])
    gecis = np.zeros(n, bool)  # geçişlerde büyük değişim olağandır
    for s in Z["kesit"][1:]:
        g = Z["gecis"][s["gecis"]] / 2 + 0.15
        gecis[max(0, round((s["bas"] - g) * K)) : round((s["bas"] + g) * K)] = True
    ic = np.arange(n) / K
    # donma: görüntünün yarım saniyeden uzun süre hiç değişmemesi (gren yüzünden fark hiçbir zaman tam sıfır olmaz)
    dur, k = float(np.median(fark)), 0
    for i in range(1, n):
        k = k + 1 if fark[i] < 0.02 else 0
        if k == K // 2:
            sorun.append(f"donuk görüntü: {ic[i]:.1f} sn ({ad(ic[i])})")
    sorun += [f"karanlık kare: {ic[i]:.2f} sn ({ad(ic[i])}) parlaklık {parlak[i]:.1f}" for i in range(n) if parlak[i] < 5 and 1.2 < ic[i] < Z["sure"] - 1.8]
    for i in range(2, n - 2):  # tek karelik sıçrama: iki komşusundan da çok farklı, komşuları ise birbirine yakın
        if not gecis[i] and fark[i] > 9 and fark[i + 1] > 9 and np.abs(F[i - 1] - F[i + 1]).mean() < 3:
            sorun.append(f"tek kare sıçraması: {ic[i]:.2f} sn ({ad(ic[i])}) fark {fark[i]:.1f}")
    buyuk = [i for i in np.argsort(-fark) if not gecis[i]][:8]
    print(f"{n} kare; ortalama parlaklık {parlak.mean():.1f}; kareden kareye orta değişim {dur:.2f}")
    print("geçiş dışındaki en büyük değişimler:", ", ".join(f"{ic[i]:.2f} sn {ad(ic[i])} {fark[i]:.1f}" for i in buyuk))
    print("\n".join(sorun[:30]) if sorun else "sorun yok")
    sys.exit(bool(sorun))


if __name__ == "__main__":
    main()
