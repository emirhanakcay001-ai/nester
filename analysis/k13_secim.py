"""K13: "hangi biçimi öğretsem kural en çok düzelir?" sorusu, hiç eğitim yapmadan cevaplanabiliyor mu? (geliştirme; keşif)

Bir kuralın yanlış yapılan her biçimi ayrı ayrı onarıldı ve kuralın bütününde geriye ne kadar yanlış kaldığı ölçüldü. Üç seçim yolu karşılaştırılır: sıfır adım
öngörüsü en düşük olan biçim, bugün en çok yanlış yapılan biçim, rastgele biçim. Öngörücüden, sorulan modelin bütün ailesi çıkarılır. Pişmanlık: seçilen biçimin
bıraktığı yanlış − en iyi biçimin bıraktığı yanlış (puan).

  python analysis/k13_secim.py [--yaz]   →  results/dev/k13_selection/secim.md, secim.json
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]

import doz  # noqa: E402
from k13_ongoru import satirlar  # noqa: E402
from nester.tool import ongoru as g  # noqa: E402

KOK = ROOT / "results" / "dev" / "k13_selection"
v = lambda x, d=1, a=False: (f"{x:+.{d}f}" if a else f"{x:.{d}f}").replace(".", ",").replace("-", "−")  # noqa: E731


def kalan(p: Path) -> tuple[float, float, float]:
    """Yanlış oranı (%): kuralın bütün biçimlerinde ortalama, düzeltmeden önce ve sonra; öğretilen biçimde önce."""
    r, Z = json.loads(p.read_text()), np.load(p.with_suffix(".npz"))
    y = np.array(r["panels"]["kardes"]["y"], bool)
    w = lambda S: 100 * float(((S > 0) != y[:, None]).mean())  # noqa: E731
    return w(Z["base|kardes"]), float(np.mean([w(Z[f"s{s}|t{r['steps'][-1]}|kardes"]) for s in r["seeds"]])), w(Z["base|kardes"][:, :1])


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--yaz", action="store_true")
    a = ap.parse_args(argv)
    T = g.Tablo.oku()
    gr: dict[tuple, list[dict]] = defaultdict(list)
    for p in sorted((KOK / "plain").glob("*_onar_*.json")):
        L = satirlar(p)
        if not L:
            continue
        r = json.loads(p.read_text())
        f = doz.family(r["model"])
        haric = T.sec(T.s["aile"] != f)
        ong = haric.ongorucu("sifir", "son", "onar")
        L = [x for x in L if x["tohum"] == L[0]["tohum"]]  # sıfır adım öngörüsü tohuma bağlı değildir
        k = ong.kestir(g.oznitelik(np.array([x["ham"] for x in L])), [x["tur"] for x in L], [x["ham"][0] for x in L])
        n = len(r["panels"]["kardes"]["pairs"])
        kar = next((x, e) for x, e in zip(L, k) if x["grup"] == "kardes")
        zarar = max((e.deger for x, e in zip(L, k) if x["grup"].startswith(("dil:", "gercek:")) and x["ham"][1] >= 0.5), default=0.0)
        once, son, kendi = kalan(p)
        gr[(r["model"].split("/")[-1], r["task"])].append({"bicim": r["dokun"], "once": once, "gercek": son, "ongoru": max(0.0, kar[0]["ham"][0] + kar[1].deger) * (n - 1) / n, "zarar": zarar, "yanlis": kendi, "aile": f})
    out, M = [], ["# K13: hangi biçimi öğretmeli?", "", "Betik: `analysis/k13_secim.py`. Yanlış oranı, kuralın bütün biçimlerinin ortalamasıdır (%). Öngörü sıfır adımdadır ve modelin ailesi öngörücüden çıkarılmıştır.", "",
                  "| Model | Kural | Denenen biçim | Önce | Biçim: öngörülen kalan → ölçülen kalan | Öngörünün seçtiği | Pişmanlığı (puan) | En çok yanlış yapılanı seçmenin pişmanlığı | Rastgele seçmenin pişmanlığı |", "|---|---|---|---|---|---|---|---|---|"]
    for (m, k), L in sorted(gr.items()):
        if len(L) < 3:
            continue
        L.sort(key=lambda x: x["ongoru"])
        en, sec = min(x["gercek"] for x in L), L[0]
        r = {"model": m, "kural": k, "aile": sec["aile"], "bicim": len(L), "once": sec["once"], "secilen": sec["bicim"], "pismanlik": sec["gercek"] - en, "en_yanlis": max(L, key=lambda x: x["yanlis"])["gercek"] - en, "yayilma": max(x["gercek"] for x in L) - en, "rastgele": float(np.mean([x["gercek"] for x in L])) - en, "adaylar": L}
        out.append(r)
        M.append(f"| {m} | {k} | {len(L)} | {v(r['once'])} | {'; '.join(x['bicim'] + ' ' + v(x['ongoru']) + ' → ' + v(x['gercek']) for x in L)} | {sec['bicim']} | {v(r['pismanlik'])} | {v(r['en_yanlis'])} | {v(r['rastgele'])} |")
    if out:
        n = sum(r["bicim"] for r in out)
        o = lambda k: v(float(np.mean([r[k] for r in out])))  # noqa: E731
        M += ["", f"- {len(out)} seçim, {n} deneme. Ortalama pişmanlık: öngörü {o('pismanlik')} puan, en çok yanlış yapılan biçim {o('en_yanlis')} puan, rastgele seçim {o('rastgele')} puan.",
              f"- Kural hangi biçimden öğretilirse öğretilsin düzeldi: ortalama yanlış {o('once')} → {v(float(np.mean([x['gercek'] for r in out for x in r['adaylar']])))}; en iyi ve en kötü seçim arasındaki fark ortalama {o('yayilma')} puan."]
    m = "\n".join(M) + "\n"
    print(m)
    if a.yaz:
        (KOK / "secim.md").write_text(m, encoding="utf-8")
        (KOK / "secim.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
