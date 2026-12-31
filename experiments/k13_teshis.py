"""K13: sınama için aday modellerin teşhisi. Eğitim yok; yalnız özgün modelin hangi kuralı bildiği ve hangi biçimde yanlış yaptığı ölçülür.

Bu tarama hücreleri SEÇMEK içindir ve ön kayıttan önce yapılır: bir düzeltmenin sonucuna dair hiçbir şey ölçmez.

  python experiments/k13_teshis.py --model stabilityai/stablelm-2-1_6b --out results/dev/k13_diagnosis
  python experiments/k13_teshis.py --tablo --out results/dev/k13_diagnosis        kayıtların özet tablosu: teshis.md (model gerekmez)
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


BASLIK = {"tr_harmony": "Türkçe uyum", "hu_harmony": "Macarca uyum", "fi_harmony": "Fince uyum", "en_number": "İngilizce sayı", "es_number": "İspanyolca sayı", "es_gender": "İspanyolca cinsiyet"}


def tablo(kok: Path) -> str:
    """Kayıtların özeti: her kuralda biçimlerin ortalama yanlış oranı; model kuralı bilmiyorsa ayraç içinde."""
    from nester.tool.rapor import KURAL, bicim_adi, sayi

    L = ["# K13: aday modellerin teşhisi", "", "Betik: `experiments/k13_teshis.py`. Eğitim yok; özgün modelin yanlış oranı (%), kuralın biçimlerinin ortalaması. Ayraç içi: model o kuralı bilmiyor (en az iki biçimde J ≥ 0,5 değil). Çizgi: kural o modelin kelime bölücüsüyle kurulamadı.", "",
         "| Model | Parametre (milyar) | " + " | ".join(BASLIK.values()) + " | En çok yanlış yapılan biçim |", "|" + "---|" * (len(BASLIK) + 3)]
    for r in sorted((json.loads(p.read_text(encoding="utf-8")) for p in kok.glob("*.json")), key=lambda r: r["manifest"]["n_params"]):
        h = []
        for k in BASLIK:
            t = r["teshis"].get(k, {})
            o = sum(v["yanlis"] for v in t["bicimler"].values()) / len(t["bicimler"]) if t.get("bicimler") else None
            h.append("–" if o is None else sayi(o) if t["durum"] == "biliyor" else f"({sayi(o)})")
        e = r["hatalar"][0] if r["hatalar"] else None
        L.append(f"| {r['model']} | {sayi(r['manifest']['n_params'] / 1e9, 2)} | " + " | ".join(h) + f" | {KURAL[e['kural']] + ' ' + bicim_adi(e['kural'], e['bicim']) + ' %' + sayi(e['yanlis']) if e else '–'} |")
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> None:
    from nester.tool import teshis as th, yukle as yk
    from nester.baselines import target_modules
    from nester.manifest import manifest

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="")
    ap.add_argument("--tablo", action="store_true")
    ap.add_argument("--kelime", default="bench-v1")
    ap.add_argument("--duyarlik", default="oto")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    if a.tablo:
        m = tablo(Path(a.out))
        (Path(a.out) / "teshis.md").write_text(m, encoding="utf-8")
        print(m)
        return
    if not a.model:
        ap.error("--model gerekli")
    p = Path(a.out) / f"{a.model.split('/')[-1]}.json"
    if p.exists():
        print(f"{p.name}: var, atlandı")
        return
    t0 = time.time()
    lm = yk.yukle(a.model, a.duyarlik)
    n_mlp = len(target_modules(lm, "mlp_out"))  # uyarlayıcı takılabiliyor mu?
    r = th.teshis(lm, kelime=a.kelime)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"model": a.model, "katman": len(lm.blocks), "uyarlayici_yeri": n_mlp, "teshis": r, "hatalar": th.hatalar(r), "saniye": time.time() - t0,
                             "manifest": manifest(a.model, precision=lm.duyarlik, data_seed=a.kelime, n_params=lm.n_parametre)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{a.model} ({lm.n_parametre / 1e9:.2f} milyar, {time.time() - t0:.0f} sn): " + " · ".join(f"{k} {v['durum']}" for k, v in r.items()), flush=True)
    print("   en çok yanlış: " + ", ".join(f"{h['kural']}[{h['bicim']}] %{h['yanlis']:.0f} (J {h['j']:+.2f})" for h in th.hatalar(r)[:6]), flush=True)


if __name__ == "__main__":
    main()
