"""K13: aracın yeni sürümü için geliştirme koşuları (keşif). Aynı hücrede birkaç tarif, aynı kelimeler ve aynı tohumlarla yan yana koşar.

Hücre: model × kural × biçim × yön. Tarif: ``nester/tool/duzeltme.py`` (yalın tarif kilitli deneyin tarifidir; ötekiler ona hedefli koruma ekler).
Her tarifin kaydı ayrı klasöre, kilitli deneyin kayıt biçiminde yazılır; ``analysis/doz.py`` bu kayıtları da okur.

  python experiments/k13_arac_gelistirme.py --model Qwen/Qwen3-0.6B-Base --hucre en_number:be_present:ters --tarif yalin --tarif "kl4:koru_kl=4" --tohum 0-1 --out results/dev/k13_protection

``--hucre`` birden çok kez verilebilir (model bir kez yüklenir). ``--kapsam``: kural (öteki biçimler serbest; yalnız başka kurallar korunur) ya da bicim
(aynı kuralın öteki biçimleri de korunur). ``--koru``: hepsi (modelin bildiği bütün izlenen kurallar) ya da ``+`` ile kural adları.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import time
from dataclasses import asdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

ADIMLAR = (5, 10, 20, 30, 40, 60, 80, 120, 160)  # ölçülen adımlar
METIN = (10, 20, 80, 160)  # sıradan metindeki kaymanın ölçüldüğü adımlar


def tohumlar(s: str) -> list[int]:
    return [i for p in s.split(",") for i in range(int(p.split("-")[0]), int(p.split("-")[-1]) + 1)]


def yaz(yol: Path, kayit: dict, dizi: dict[str, np.ndarray]) -> None:
    """Önce geçici dosyaya, sonra yerine: yarıda kesilen koşu bozuk kayıt bırakmaz."""
    yol.parent.mkdir(parents=True, exist_ok=True)
    npz = yol.with_suffix(".npz")
    gecici = npz.with_name(npz.stem + ".tmp.npz")
    np.savez_compressed(gecici, **dizi)
    gecici.replace(npz)
    yol.with_suffix(".tmp").write_text(json.dumps(kayit, ensure_ascii=False))
    yol.with_suffix(".tmp").replace(yol)


def main(argv: list[str] | None = None) -> None:
    from nester.tool import SURUM, duzeltme as dz, olcum as o, yukle as yk
    from nester.manifest import manifest

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True)
    ap.add_argument("--hucre", action="append", required=True, help="kural:biçim:yön (biçim boşsa kuralın olağan biçimi; yön: ters | onar)")
    ap.add_argument("--tarif", action="append", required=True, help="yalin ya da ad:alan=değer,…")
    ap.add_argument("--koru", default="hepsi")
    ap.add_argument("--kapsam", default="kural", choices=["kural", "bicim"])
    ap.add_argument("--istisna", action="store_true", help="düzeltilen kuralın istisna kelimeleri de korunur (listenin yoklama yarısı; ölçüm sınama yarısında)")
    ap.add_argument("--tohum", default="0-2")
    ap.add_argument("--istisnasiz", action="store_true", help="korunan kuralların istisna kelimeleri havuza alınmaz (yalnız uydurma kelimelerle koruma)")
    ap.add_argument("--kelime", default="bench-v1")
    ap.add_argument("--duyarlik", default="oto", choices=["oto", "32", "16"])
    ap.add_argument("--n-sinama", type=int, default=200)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    tarifler = [dz.tarif_oku(t) for t in a.tarif]
    ts, kisa = tohumlar(a.tohum), a.model.split("/")[-1]
    isler = []
    for h in a.hucre:
        kural, bicim, yon = (h.split(":") + ["", ""])[:3]
        for t in tarifler:
            folder = {'yalin': 'plain', 'asim': 'overshoot', 'dar10': 'narrow10', 'doz4': 'dose4', 'doz4z': 'dose4z', 'ikisi': 'both', 'karma': 'mixed', 'kisa': 'short', 'tek4': 'single4', 'tek4p': 'single4p', 'tek4z': 'single4z'}.get(t.ad, t.ad)
            p = Path(a.out) / folder / f"{kisa}_{kural}_{yon or 'ters'}{'_' + bicim if bicim else ''}.json"
            eski = json.loads(p.read_text()) if p.exists() else None
            eksik = [s for s in ts if not eski or str(s) not in eski["seeds"]]
            if eksik:
                isler.append((kural, bicim, yon or "ters", t, p, eski, eksik))
    if not isler:
        print(f"{kisa}: hepsi tamam, atlandı")
        return
    t0 = time.time()
    lm = yk.yukle(a.model, a.duyarlik)
    bilgi = manifest(a.model, precision=lm.duyarlik, data_seed=a.kelime, n_params=lm.n_parametre, arac=SURUM)
    print(f"{kisa}: yüklendi ({time.time() - t0:.0f} sn; {lm.duyarlik} bit; {lm.n_parametre / 1e9:.2f} milyar parametre)", flush=True)
    for kural, bicim, yon in dict.fromkeys((x[0], x[1], x[2]) for x in isler):
        try:
            g = o.gorev_yukle(lm, kural, a.kelime, bicim, a.n_sinama)
        except (ValueError, RuntimeError) as e:
            print(f"{kisa} · {kural}[{bicim}]: atlandı: {str(e)[:160]}", flush=True)
            continue
        bakilan = o.bakilan_yukle(lm, [k for k in o.KURALLAR if k != kural], a.kelime, n_sinama=a.n_sinama)
        P = o.paneller(lm, g, bakilan)
        if a.istisna and (q := o._istisna(g, "yoklama")):  # korumanın gördüğü istisnalar; "istisna" grubu ise hiç görülmeyen yarısıdır
            P["korunan-istisna"] = q
        B = o.puanla(lm, P)
        onar, isaret = yon == "onar", 1.0 if yon == "onar" else -1.0
        metin, deger = dz.metin_satirlari(lm, g), dz.metin_satirlari(lm, g, "eval")
        # J: korunacak kural, modelin bildiği kuraldır (bilinmeyen kuralın "özgün hâli" gürültüdür)
        bilinen = [k for k in bakilan if (lambda S, y: o.ozet(S, S, y, o.uyeler("dil", S.shape[1]), isaret)["j"])(B[f"dil:{k}"].astype(float), P[f"dil:{k}"]["y"]) >= 0.5]
        kurallar = bilinen if a.koru == "hepsi" else [k for k in a.koru.split("+") if k in bakilan]
        print(f"== {kisa} · {kural}[{g.fit.name}] · {yon} | gruplar {len(P)} | korunabilen: {', '.join(kurallar)}", flush=True)
        havuz = None
        for _, _, _, t, p, eski, eksik in [x for x in isler if x[:3] == (kural, bicim, yon)]:
            dizi = dict(np.load(p.with_suffix(".npz"))) if eski else {f"base|{n}": v for n, v in B.items()}
            if t.korumali and havuz is None:
                havuz = dz.koruma_havuzu(lm, g, bakilan, kurallar, kardes=a.kapsam == "bicim", istisna=a.istisna, kural_istisna=not a.istisnasiz)
            olculen = tuple(x for x in ADIMLAR if x < t.adim) + (t.adim,)
            if eski and (eski["steps"] != list(olculen) or eski["digest"] != g.digest()):
                raise SystemExit(f"{p}: buradaki kayıt başka ölçüm adımlarıyla ya da başka kelimelerle üretilmiş; yeni bir --out klasörü ver")
            kayit = eski or {"model": a.model, "task": kural, "yon": yon, "dokun": g.fit.name, "digest": g.digest(), "direction": isaret, "steps": list(olculen), "tarif": asdict(t),
                             "koru": [q.ad for q in havuz] if t.korumali else [], "kapsam": a.kapsam, "manifest": bilgi | {"spec": t.ad}, "seeds": {},
                             "panels": {n: {"pairs": [q[0] for q in v["pairs"]], "kind": v["kind"], "n": len(v["prompts"]), "y": np.asarray(v["y"]).astype(int).tolist()}
                                        | ({"istisna": np.asarray(v["istisna"]).astype(int).tolist()} if "istisna" in v else {}) for n, v in P.items()}}
            for s in eksik:
                t1, olc, metinler = time.time(), 0.0, {}
                with dz.Duzeltme(lm, g, metin, t, s, onar, havuz or ()) if t.korumali else dz.Duzeltme(lm, g, metin, t, s, onar) as d:
                    for adim in d.adimlar():
                        if adim in olculen:
                            t2 = time.time()
                            dizi |= {f"s{s}|t{adim}|{n}": v for n, v in o.puanla(lm, P).items()}
                            if adim in METIN or adim == t.adim:
                                metinler[str(adim)] = {"own": dz.metin_kaymasi(lm, d.lora, deger), "other": None}
                            olc += time.time() - t2
                    son = d.kayiplar()
                kayit["seeds"][str(s)] = {"text": metinler, "kayip": son, "seconds_total": time.time() - t1, "seconds_measuring": olc}
                kayit["finished_utc"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
                yaz(p, kayit, dizi)
                z = {n: o.ozet(dizi[f"s{s}|t{t.adim}|{n}"], B[n], P[n]["y"], o.uyeler(n, B[n].shape[1]), isaret) for n in P if P[n]["kind"][0] == "uye"}
                k = o.dokunulan(dizi[f"s{s}|t{t.adim}|kardes"], B["kardes"], P["kardes"]["y"], isaret)
                print(f"  {t.ad} s{s} {time.time() - t1:.0f} sn | düzeltilen: %{k['yanlis_once']:.0f}→%{k['yanlis']:.0f} J {k['j']:+.2f} | "
                      + " ".join(f"{n}:{v['yanlis'] - v['yanlis_once']:+.0f}" for n, v in z.items() if abs(v["yanlis"] - v["yanlis_once"]) >= 2), flush=True)


if __name__ == "__main__":
    main()
