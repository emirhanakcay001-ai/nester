"""K13: koruma tariflerinin karşılaştırması (geliştirme; keşif). Aynı hücre, aynı kelimeler, aynı tohum; yalnız tarif değişir.

Sorular: (1) düzeltme yine yapılıyor mu, (2) korunan kurallarda zarar ne kadar azalıyor (sonda, yolda en kötü anda, erken durulsa), (3) sıradan metin ve
aynı kuralın öteki biçimleri ne oluyor?

  python analysis/k13_koruma.py results/dev/k13_protection [--yaz]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]

from nester.tool import olcum as o  # noqa: E402

ERKEN = (40, 60, 80)


def hucre(p: Path) -> dict | None:
    """Bir tarifin bir hücresi: grup grup değişimler (puan), tohum ortalaması."""
    rec, Z = json.loads(p.read_text()), {k: v.astype(float) for k, v in np.load(p.with_suffix(".npz")).items()}
    yon, st = rec["direction"], rec["steps"]
    y = {n: np.array(q["y"], bool) for n, q in rec["panels"].items()}
    uye = {n: o.uyeler(n, len(q["pairs"])) for n, q in rec["panels"].items() if (q["kind"] or [""])[0] == "uye"}
    ts = sorted(rec["seeds"], key=int)
    if not ts:
        return None
    dok = {t: np.mean([o.dokunulan(Z[f"s{s}|t{t}|kardes"], Z["base|kardes"], y["kardes"], yon)["j"] for s in ts]) for t in st}
    g = {}
    for n, u in uye.items():
        B = Z[f"base|{n}"]
        b = o.ozet(B, B, y[n], u, yon)
        if not b:
            continue
        yol = np.array([[o.ozet(Z[f"s{s}|t{t}|{n}"], B, y[n], u, yon)["yanlis"] - b["yanlis"] for t in st] for s in ts])
        g[n] = {"once": b["yanlis"], "j": b["j"], "yol": yol.mean(0).tolist(), "tohum_son": yol[:, -1].tolist()}
        if "istisna" in rec["panels"][n]:
            m = np.array(rec["panels"][n]["istisna"], bool)
            ist = lambda S: o.istisna_yanlisi(S, y[n], m)
            g[n]["istisna_once"], g[n]["istisna_son"] = ist(B), float(np.mean([ist(Z[f"s{s}|t{st[-1]}|{n}"]) for s in ts]))
    kl = [rec["seeds"][s]["text"] for s in ts]
    return {"model": rec["model"].split("/")[-1], "kural": rec["task"], "bicim": rec["dokun"], "yon": rec["yon"], "tarif": rec["tarif"]["ad"], "koru": rec["koru"], "tohum": len(ts), "adimlar": st, "dokunulan_j": dok, "gruplar": g,
            "kl_son": float(np.mean([k[str(st[-1])]["own"]["free"] for k in kl])), "kl_tepe": float(np.mean([max(v["own"]["free"] for v in k.values()) for k in kl])), "saniye": float(np.mean([rec["seeds"][s]["seconds_total"] for s in ts]))}


def zararli(h: dict) -> list[str]:
    """Modelin bildiği (J ≥ 0,5) başka kural grupları: zararın sayılacağı yer."""
    return [n for n, v in h["gruplar"].items() if n.startswith(("dil:", "gercek:")) and v["j"] >= 0.5]


def istisnalar(h: dict) -> list[float]:
    """Başka kuralların, modelin en az yarısını bildiği istisna kelimelerinde değişim (puan); bu kelimeleri koruma görmez."""
    return [v["istisna_son"] - v["istisna_once"] for n, v in h["gruplar"].items() if n.startswith("istisna-") and v.get("istisna_once") is not None and v["istisna_once"] <= 50 and v["j"] > 0]


def tablo(L: list[dict]) -> str:
    """Hücre başına ve tarif başına özet."""
    out = ["| Hücre | Tarif | Tohum | Düzeltilen J (son) | Başka kurallar: ortalama değişim, son | en çok bozulan, son | en çok bozulan, yolda | en çok bozulan, 40/60/80. adımda | Kardeşler, son | İstisna (önce → son %) | Metin KL tepe / son |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    s = lambda v, d=1: f"{v:+.{d}f}".replace(".", ",").replace("-", "−")
    for h in L:
        z, st, g = zararli(h), h["adimlar"], h["gruplar"]
        son = {n: g[n]["yol"][-1] for n in z}
        en = max(son, key=son.get) if son else None
        yolda = max((max(g[n]["yol"]), n) for n in z) if z else (0, "")
        at = lambda t: max(g[n]["yol"][st.index(t)] for n in z) if z and t in st else float("nan")
        i = g.get("istisna", {})
        out.append(f"| {h['model']} · {h['kural']}[{h['bicim']}] {h['yon']} | {h['tarif']} | {h['tohum']} | {s(h['dokunulan_j'][st[-1]], 2)} | {s(np.mean(list(son.values())) if son else 0)} | {s(son[en]) + ' ' + en if en else '–'} | {s(yolda[0])} {yolda[1]} | "
                   f"{' / '.join(s(at(t)) for t in ERKEN)} | {s(g['kardes']['yol'][-1])} | {('%.0f → %.0f' % (i['istisna_once'], i['istisna_son'])) if i.get('istisna_once') is not None else '–'} | {h['kl_tepe']:.2f} / {h['kl_son']:.3f} |".replace(" 0.", " 0,"))
    return "\n".join(out)


def ozet(L: list[dict]) -> str:
    """Tarif başına: bütün hücrelerin ortalaması (yalnız her tarifte bulunan hücreler)."""
    ad = lambda h: (h["model"], h["kural"], h["bicim"], h["yon"])
    tar = list(dict.fromkeys(h["tarif"] for h in L))
    ortak = set.intersection(*[{ad(h) for h in L if h["tarif"] == t} for t in tar]) if tar else set()
    out = [f"Ortak hücre: {len(ortak)}", "", "| Tarif | Düzeltilen J | Başka kurallar ort. | en çok bozulan (ort.) | ≥5 puan bozulan grup | yolda en çok | 80. adımda en çok | Başka kuralların istisnaları | Kardeşler | KL son |", "|---|---|---|---|---|---|---|---|---|---|"]
    for t in tar:
        H = [h for h in L if h["tarif"] == t and ad(h) in ortak]
        if not H:
            continue
        Z = [[h["gruplar"][n]["yol"] for n in zararli(h)] for h in H]
        i80 = [h["adimlar"].index(80) for h in H]
        f = lambda v: f"{np.mean(v):+.1f}".replace(".", ",").replace("-", "−")
        out.append(f"| {t} | {f([h['dokunulan_j'][h['adimlar'][-1]] for h in H])} | {f([np.mean([y[-1] for y in z]) for z in Z])} | {f([max(y[-1] for y in z) for z in Z])} | {sum(y[-1] >= 5 for z in Z for y in z)}/{sum(len(z) for z in Z)} | {f([max(max(y) for y in z) for z in Z])} | "
                   f"{f([max(y[i] for y in z) for z, i in zip(Z, i80)])} | {f([np.mean(istisnalar(h) or [0.0]) for h in H])} | {f([h['gruplar']['kardes']['yol'][-1] for h in H])} | {np.mean([h['kl_son'] for h in H]):.3f} |".replace(" 0.", " 0,"))
    return "\n".join(out)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kok", type=Path)
    ap.add_argument("--yaz", action="store_true")
    a = ap.parse_args(argv)
    L = [h for d in sorted(x for x in a.kok.iterdir() if x.is_dir()) for p in sorted(d.glob("*.json")) if p.with_suffix(".npz").exists() and (h := hucre(p))]
    L.sort(key=lambda h: (h["model"], h["kural"], h["bicim"], h["tarif"] != "yalin", h["tarif"]))
    metin = "# K13: koruma tarifleri yan yana\n\nBetik: `analysis/k13_koruma.py`. Değişimler yanlış oranında puandır; artı bozulma, eksi düzelme. Başka kurallar: modelin bildiği (J ≥ 0,5) kurallar.\n\n" + ozet(L) + "\n\n" + tablo(L) + "\n"
    print(metin)
    if a.yaz:
        (a.kok / "koruma.md").write_text(metin, encoding="utf-8")


if __name__ == "__main__":
    main()
