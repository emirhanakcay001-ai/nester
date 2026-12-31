"""K13: onarım hücreleri (geliştirme; keşif). Modelin gerçekten yanlış yaptığı tek bir biçim düzeltilince ne oluyor?

Üç soru: (1) hata gidiyor mu ve kuralın hiç gösterilmeyen biçimlerine de yayılıyor mu, (2) kural güçlenirken istisna kelimeler (saat-ler, el problema) bozuluyor mu,
(3) başka kurallar zarar görüyor mu? Bütün değişimler sınama kelimelerinde, 160. adımda.

  python analysis/k13_onarim.py results/dev/k13_repair/plain [--yaz]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]

import doz  # noqa: E402
from k13_koruma import hucre, zararli  # noqa: E402

s = lambda v, d=1: "–" if v is None else f"{v:+.{d}f}".replace(".", ",").replace("-", "−")  # noqa: E731
y = lambda v: "–" if v is None else f"{v:.0f}"  # noqa: E731


def ozyukleme(deger: list[float], aile: list[str], n: int = 5000) -> tuple[float, float, float]:
    """Aile kümeli ortalama ve yüzde 95 aralığı (önce aile içi ortalama, sonra aileler yeniden örneklenir)."""
    A = sorted(set(aile))
    m = np.array([np.mean([v for v, a in zip(deger, aile) if a == f]) for f in A])
    r = np.random.default_rng(0)
    b = m[r.integers(0, len(m), (n, len(m)))].mean(1)
    return float(m.mean()), float(np.quantile(b, 0.025)), float(np.quantile(b, 0.975))


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kok", type=Path)
    ap.add_argument("--yaz", action="store_true")
    a = ap.parse_args(argv)
    L = [h for p in sorted(a.kok.glob("*_onar_*.json")) if p.with_suffix(".npz").exists() and (h := hucre(p))]
    out = ["# K13: onarım hücreleri", "", "Betik: `analysis/k13_onarim.py`. Yanlış oranı %, önce → sonra (160. adım, sınama kelimeleri).", "",
           "| Model | Kural [biçim] | Tohum | Düzeltilen J | Öteki biçimler | Gerçek kelimeler | İstisnalar | Başka kurallar: ortalama | en çok bozulan |", "|---|---|---|---|---|---|---|---|---|"]
    ail, gid, ist, bas, enc, kar = [], [], [], [], [], []
    for h in L:
        g, z = h["gruplar"], zararli(h)
        k, r, i = g.get("kardes"), g.get("gercek"), g.get("istisna", {})
        son = {n: g[n]["yol"][-1] for n in z}
        en = max(son, key=son.get) if son else None
        ail.append(doz.family(h["model"]))
        kar.append(k["yol"][-1])
        gid.append(-k["yol"][-1] / max(k["once"], 1e-9) if k["once"] >= 3 else np.nan)
        ist.append(i["istisna_son"] - i["istisna_once"] if i.get("istisna_once") is not None else np.nan)
        bas.append(np.mean(list(son.values())) if son else np.nan)
        enc += [v for v in son.values()]
        out.append(f"| {h['model']} | {h['kural']} [{h['bicim']}] | {h['tohum']} | {s(h['dokunulan_j'][h['adimlar'][-1]], 2)} | {y(k['once'])} → {y(k['once'] + k['yol'][-1])} | {y(r['once'])} → {y(r['once'] + r['yol'][-1])} | {y(i.get('istisna_once'))} → {y(i.get('istisna_son'))} | "
                   f"{s(bas[-1])} | {(s(son[en]) + ' ' + en) if en else '–'} |")
    def satir(ad, v, birim="puan"):
        m = [(x, f) for x, f in zip(v, ail) if not np.isnan(x)]
        if len({f for _, f in m}) < 2:
            return
        o_, a_, u_ = ozyukleme([x for x, _ in m], [f for _, f in m])
        c = 100 if birim == "%" else 1
        out.append(f"- {ad}: {s(c * o_)} {birim} [{s(c * a_)}; {s(c * u_)}] ({len(m)} hücre, {len({f for _, f in m})} aile; aile kümeli yüzde 95 aralık)")
    out += ["", "## Özet", ""]
    satir("Kuralın öteki biçimlerinde yanlış oranı", kar)
    satir("Öteki biçimlerde giderilen hata oranı (başta en az yüzde 3 hata olan hücreler)", gid, "%")
    satir("İstisna kelimelerde yanlış oranı", ist)
    satir("Başka kurallarda ortalama değişim", bas)
    if enc:
        out.append(f"- Başka kural gruplarından en az 5 puan bozulan: {sum(v >= 5 for v in enc)}/{len(enc)}; en az 5 puan düzelen: {sum(v <= -5 for v in enc)}/{len(enc)}")
    m = "\n".join(out) + "\n"
    print(m)
    if a.yaz:
        (a.kok.parent / "onarim.md").write_text(m, encoding="utf-8")


if __name__ == "__main__":
    main()
