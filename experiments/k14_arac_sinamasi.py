"""K14: aracın sınaması. Her hücrede araç uçtan uca koşar; yanında aynı düzeltmenin yalın ve kesintisiz hâli de koşar ki öngörü ve koruma onunla karşılaştırılabilsin.

Bir hücre × tohumda sıra (kayıttaki zaman damgaları bu sırayı gösterir):
  1. sıfır adım öngörüsü ve prova öngörüsü (yoklama kelimeleri)  → diske yazılır
  2. karar (hangi kural korunacak)                                → diske yazılır
  3. aracın düzeltmesi (gerekirse korumalı, erken durabilir)      → sınama kelimelerinde ölçülür
  4. yalın düzeltme: korumasız, 160 adım                          → sınama kelimelerinde yol boyunca ve sonda ölçülür

Enerji her evrede ayrı okunur; kart bu sırada yalnız bu işi koşmalıdır (``--paylasik`` verilirse kayda "tek başına değil" yazılır).

  python experiments/k14_arac_sinamasi.py --model M --hucre es_gender:low:onar --hucre en_number:be_present:ters --kelime TOHUM --tohum 0-1 --out results/…
"""
from __future__ import annotations

import argparse
import gc
import json
import re
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

YOL = (30, 60, 160)  # yalın düzeltmenin sınama kelimelerinde ölçüldüğü adımlar (yan zararın çoğu 20–60. adımlarda doruğa çıkıyor)
SIRADAKI = {"16": "b16", "b16": "32"}  # model bir duyarlıkta taşarsa hücre bir sonrakinde baştan koşar


def yalin_kos(lm, istek, k: dict, dizi: dict, sayac) -> dict:
    """Yalın düzeltme: aynı tohum, korumasız, kesintisiz 160 adım; aracın düzeltmesinden bağımsız olarak baştan koşar. Sonucu kayda ekler."""
    from nester.arac import akis, olcum as o
    from nester.arac.duzeltme import YALIN, Duzeltme, metin_kaymasi

    s = akis.Oturum.__new__(akis.Oturum)
    s.lm, s.istek, s.sayac = lm, istek, sayac
    s.gorev = o.gorev_yukle(lm, istek.kural, istek.kelime, istek.bicim, 200)
    s.bakilan = o.bakilan_yukle(lm, list(k["karar"]["risk"]), istek.kelime)  # aracın izlediği (modelin bildiği) kurallar
    PS = o.paneller(lm, s.gorev, s.bakilan, "sinama")
    B = {n: dizi[f"base|{n}"] for n in PS}
    with sayac("yalin_metin_hazirlik"):
        metin = akis.MetinHavuzu(lm, s.gorev)
    yol = {}
    with Duzeltme(lm, s.gorev, metin, YALIN, istek.tohum, istek.yon == "onar") as d:
        for t in YOL:
            with sayac("yalin_egitim"):
                list(d.adimlar(t))
            with sayac("yalin_sinama" if t == YALIN.adim else "yalin_yol_olcum"):
                S = o.puanla(lm, PS)
            yol[str(t)] = s.ozet(S, B, PS)
        dizi |= {f"yalin|{n}": v for n, v in S.items()}
        kl = metin_kaymasi(lm, d.lora, akis.metin_satirlari_eval(_Takili(s, d)))
    k["yalin"] = {"yol": yol, "metin_kl": kl, "yazildi_utc": akis.simdi()}
    k["enerji"] = akis.enerji_ozeti(sayac)
    return k


def hucre_kos(lm, istek, ad: str, model: str, bilgi: dict, sayac, tablo, out: Path) -> dict:
    """Bir hücre: araç uçtan uca, ardından yalın düzeltme. Kapsam yalnız aracın düzeltmesini değiştirir; aynı biçimin yalın düzeltmesi öteki kapsamda
    koşulduysa oradan alınır (aynı tohum, aynı kelimeler)."""
    from nester.arac import akis

    k = akis.kos(lm, istek, out, ad, model, bilgi, sayac, tablo, uyarlayici=False)
    dizi = dict(np.load(out / f"{ad}.npz"))
    es = out / f"{ad.replace('_bicim', '') if '_bicim' in ad else re.sub(r'_t(\d+)$', r'_bicim_t\1', ad)}.json"
    if es.exists() and "yalin" in (z := json.loads(es.read_text())) and "kaynak" not in z["yalin"] and z["bildirim"].get("precision") == bilgi.get("precision"):
        k["yalin"] = z["yalin"] | {"kaynak": es.name}
        dizi |= {a: v for a, v in np.load(es.with_suffix(".npz")).items() if a.startswith("yalin|")}
    else:
        k = yalin_kos(lm, istek, k, dizi, sayac)
    akis.yaz(out, ad, k, dizi)
    return k


def main(argv: list[str] | None = None) -> None:
    import torch

    from nester.arac import akis, olcum as o, ongoru as og, yukle as yk
    from nester.arac.enerji import Sayac
    from nester.manifest import manifest

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True)
    ap.add_argument("--hucre", action="append", required=True, help="kural:biçim:yön[:kapsam]")
    ap.add_argument("--tohum", default="0")
    ap.add_argument("--kelime", required=True)
    ap.add_argument("--duyarlik", default="oto")
    ap.add_argument("--paylasik", action="store_true")
    ap.add_argument("--bosta", type=float, default=10.0, help="boşta gücün ölçüleceği süre (saniye)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    ts = [i for p in a.tohum.split(",") for i in range(int(p.split("-")[0]), int(p.split("-")[-1]) + 1)]
    kisa, out = a.model.rstrip("/").split("/")[-1], Path(a.out)
    isler = []
    for h in a.hucre:
        kural, bicim, yon, kapsam = (h.split(":") + ["", "", "", ""])[:4]
        for t in ts:
            ad = f"{kisa}_{kural}_{bicim or 'olagan'}_{yon or 'onar'}{'_bicim' if kapsam == 'bicim' else ''}_t{t}"
            p = out / f"{ad}.json"
            if not (p.exists() and "yalin" in json.loads(p.read_text())):
                isler.append((akis.Istek(kural, bicim, yon or "onar", kapsam or "kural", kelime=a.kelime, tohum=t), ad))
    if not isler:
        print(f"{kisa}: hepsi tamam, atlandı")
        return
    tablo = og.Tablo.oku()

    def ac(duyarlik: str):
        t0 = time.time()
        lm = yk.yukle(a.model, duyarlik)
        bosta = Sayac(lm, a.bosta if torch.cuda.is_available() else 0.0).bosta
        print(f"== {kisa} ({lm.n_parametre / 1e9:.2f} milyar, {lm.duyarlik} bit, {time.time() - t0:.0f} sn) boşta {bosta and round(bosta, 1)} W", flush=True)
        return lm, manifest(a.model, precision=lm.duyarlik, data_seed=a.kelime, n_params=lm.n_parametre), bosta

    lm, bilgi, bosta = ac(a.duyarlik)
    for istek, ad in isler:
        while True:
            t1, sayac, tasti = time.time(), Sayac(lm, tek_basina=not a.paylasik), ""
            sayac.bosta = bosta
            try:
                ozet_yaz(hucre_kos(lm, istek, ad, a.model, bilgi, sayac, tablo, out), ad, t1)
            except o.Tasma as e:
                if lm.duyarlik not in SIRADAKI:
                    raise
                tasti = str(e)[:80]
            except (ValueError, RuntimeError) as e:
                if "yeterli gövde" not in str(e) and "tek parça" not in str(e) and "tek belirteç" not in str(e):
                    raise
                print(f"  {ad}: kurulamadı: {str(e)[:140]}", flush=True)
            if not tasti:
                break
            yeni = SIRADAKI[lm.duyarlik]
            print(f"  {ad}: {lm.duyarlik} duyarlığında taştı ({tasti}); {yeni} ile baştan", flush=True)
            lm = sayac = None  # eski model, yenisi açılmadan bellekten düşsün
            gc.collect()
            torch.cuda.empty_cache()
            lm, bilgi, bosta = ac(yeni)


def ozet_yaz(k: dict, ad: str, t1: float) -> None:
    """Koşunun günlüğe düşen tek satırlık özeti."""
    g, y = k["sonuc"]["gruplar"], k["yalin"]["yol"][max(k["yalin"]["yol"], key=int)]
    ong = (k["ongoru"].get("prova") or k["ongoru"]["sifir"])["gruplar"]
    hata = np.mean([abs((y[n]["yanlis"] - y[n]["yanlis_once"]) - v["son"]["deger"]) for n, v in ong.items() if n in y])
    d = lambda z, n: z[n]["yanlis"] - z[n]["yanlis_once"]  # noqa: E731
    kor = k["karar"]["korunan"] + (["öteki biçimler"] if k["karar"]["kardes_korunur"] else []) + (["istisnalar"] if k["karar"]["istisna_korunur"] else [])
    print(f"  {ad} {time.time() - t1:.0f} sn | düzeltilen %{g['dokunulan']['yanlis_once']:.0f}→araç %{g['dokunulan']['yanlis']:.0f} yalın %{y['dokunulan']['yanlis']:.0f} | korunan {', '.join(kor) or '-'} | dur {k['duzeltme']['son_adim']} | öngörü hatası {hata:.1f} | araç/yalın "
          + " ".join(f"{n}:{d(g, n):+.0f}/{d(y, n):+.0f}" for n in g if n != "dokunulan" and max(abs(d(g, n)), abs(d(y, n))) >= 3), flush=True)


class _Takili:
    """``metin_satirlari_eval`` için: maskeler, takılı düzeltme kapatılarak çıkarılsın."""

    def __init__(self, s, d):
        self.lm, self.gorev, self.duzeltme = s.lm, s.gorev, d


if __name__ == "__main__":
    main()
