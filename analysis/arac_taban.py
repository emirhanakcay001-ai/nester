"""Aracın öngörüsü, daha güçlü basit tahminlerle karşılaştırılınca ne oluyor? Betimleyicidir: sonuçlar görüldükten sonra yazıldı, hüküm değiştirmez.

  python analysis/arac_taban.py results/tool-evaluation --yaz     →  taban.md, taban.json

Ön kayıttaki karşılaştırma tahmini ("öncelik"), aynı tür grupların geliştirme tablosundaki ortalamasıdır. Bir hakem haklı olarak sorar: daha ince bir tablo ya da
sıradan bir doğrusal model de aynı işi görmez miydi? Burada aynı tablodan üç rakip kurulur ve A1 ile A2'nin baktığı aynı satırlarda sınanır:

  kural çifti   düzeltilen kural ile bakılan grubun AYNI çiftinin ortalaması (ör. Türkçe uyum → Macarca uyum); o çift tabloda yoksa tür ortalaması
  provayı uzat  20. adımdaki değişimden sondaki değişime, her tür için ayrı doğru (en küçük kareler)
  doğrusal      aracın gördüğü bütün öznitelikler ve türler, sırt (ridge) bağlanımıyla; ceza katsayısı geliştirme ailelerinde, aile dışarıda bırakılarak seçilir

Rakipler de yalnız geliştirme tablosundan öğrenir; sınama modellerinin sonuçları hiçbirine girmez. Öznitelikler ham puanlardan yeniden kurulur ve aracın kayıttaki
öngörüleri onlarla birebir yeniden üretilir; üretilemezse betik durur.
"""
from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]

import arac_capraz as C  # noqa: E402
import arac_karar as K  # noqa: E402

from nester.tool import olcum as o  # noqa: E402
from nester.tool import ongoru as og  # noqa: E402
from nester.tool.akis import Istek  # noqa: E402
from nester.bench.tasks import load_task  # noqa: E402

CEZA = (0.1, 0.3, 1.0, 3.0, 10.0, 30.0, 100.0, 300.0)
RAKIP = {"oncelik": "tür ortalaması (ön kayıttaki öncelik)", "cift": "kural çiftinin ortalaması", "uzat": "provayı uzat (tür başına doğru)", "dogrusal_sifir": "doğrusal model, sıfır adım", "dogrusal_prova": "doğrusal model, prova"}


def cevaplar(r: dict, enc) -> dict[str, np.ndarray]:
    """Grup → yoklama cümlelerinin doğru cevabı; görevler kör tohumla yeniden kurulur."""
    i = r["istek"]
    own = load_task(i["kural"], i["kelime"], n_test=200, enc=enc)
    ilk = lambda t: np.asarray(o._ilk(t.val, o.YOKLAMA).y).astype(bool)  # noqa: E731, SLF001
    Y, T = {"kardes": ilk(own), "havuz": ilk(own)}, {"": own}
    for k in C.RULES:
        t = C.watched(r["model"], i["kelime"], k, enc) if k != i["kural"] else None
        if t is not None:
            T[k], Y[f"dil:{k}"] = t, ilk(t)
    for k, t in T.items():
        if "regular" in t.extra:
            y = np.asarray(t.extra["regular"].y).astype(int)
            Y["gercek" + (f":{k}" if k else "")] = y[~C.halves(y)].astype(bool)
    return Y


def model_satirlari(yollar: list[Path]) -> list[dict]:
    """A1 ve A2'nin baktığı satırlar (tersini öğretme, geniş kapsam, giriş koşulunu geçen); her birinin öznitelikleriyle."""
    out, enc = [], None
    for p in yollar:
        r = json.loads(p.read_text(encoding="utf-8"))
        if r["istek"]["yon"] != "ters" or r["istek"]["kapsam"] != "kural" or not K.gecerli(r):
            continue
        enc = enc or C.tokenizer(r["model"])
        S, Y, i = {s["grup"]: s for s in K.satirlar([r])}, cevaplar(r, enc), r["istek"]
        isaret = Istek(kural=i["kural"], bicim=i["bicim"], yon=i["yon"]).isaret
        with np.load(p.with_suffix(".npz"), allow_pickle=False) as z:
            al = lambda ad: np.asarray(z[ad], float)  # noqa: B023, E731
            for n, s in S.items():
                B = al(f"yoklama|{n}")
                m = og.olc(B, Y[n], o.uyeler(n, B.shape[1]), al("yoklama|kardes"), Y["kardes"], isaret, [(al(f"prova|t{t}|{n}"), al(f"prova|t{t}|kardes")) for t in og.PROVA])
                out.append(s | {"kural": i["kural"], "tur": o.grup_turu(n, i["kural"]), "ham": m["ham"], "erken": m["erken"]})
    return out


def sirt(X: np.ndarray, y: np.ndarray, c: float) -> np.ndarray:
    A = np.c_[np.ones(len(X)), X]
    P = c * np.eye(A.shape[1])
    P[0, 0] = 0.0
    return np.linalg.solve(A.T @ A + P, A.T @ y)


class Rakipler:
    """Üç rakip tahmin; hepsi yalnız geliştirme tablosundan."""

    def __init__(self, T: dict[str, np.ndarray]):
        m = (T["yon"] == "ters") & (T["tarif"] == "yalin")
        self.T = {k: v[m] for k, v in T.items()}
        self.turler = sorted(set(self.T["tur"].tolist()))
        d = self.T["erken"][:, -1, 0] - self.T["ham"][:, 0]
        self.dogru = {t: np.polyfit(d[q], self.T["son"][q], 1) for t in self.turler if len(set(self.T["aile"][q := self.T["tur"] == t].tolist())) >= 3}
        self.genel = np.polyfit(d, self.T["son"], 1)
        self.katsayi, self.ceza, self.gelistirme = {}, {}, {}  # gelistirme: doğrusal modelin, her aile sırayla dışarıdayken hatası
        for duzey in og.DUZEYLER:
            X, y, a = self.matris(self.T["ham"], self.T["erken"], self.T["tur"], duzey), og.kok(self.T["son"]), self.T["aile"]
            hata = [np.mean([np.abs(og.kare(np.c_[np.ones((q := a == f).sum()), X[q]] @ sirt(X[~q], y[~q], c)) - self.T["son"][q]).mean() for f in np.unique(a)]) for c in CEZA]
            self.ceza[duzey] = c = CEZA[int(np.argmin(hata))]
            self.katsayi[duzey] = sirt(X, y, c)
            w = self.T["ham"][:, 0]
            self.gelistirme[duzey] = float(np.mean([np.abs(np.clip(og.kare(np.c_[np.ones((q := a == f).sum()), X[q]] @ sirt(X[~q], y[~q], c)), -w[q], 100 - w[q]) - self.T["son"][q]).mean() for f in np.unique(a)]))

    def matris(self, ham, erken, tur, duzey: str) -> np.ndarray:
        X = og.oznitelik(np.asarray(ham), np.asarray(erken) if duzey == "prova" else None)
        return np.c_[X, np.array([[t == u for u in self.turler] for t in tur], float)]

    def tahmin(self, s: dict) -> dict[str, float]:
        T, w, d = self.T, s["ham"][0], s["erken"][-1][0] - s["ham"][0]
        m = (T["kural"] == s["kural"]) & (T["grup"] == s["grup"])
        kes = lambda x: float(np.clip(x, -w, 100 - w))  # noqa: E731
        ceviri = {f"dogrusal_{z}": kes(og.kare(np.r_[1.0, self.matris([s["ham"]], [s["erken"]], [s["tur"]], z)[0]] @ self.katsayi[z])) for z in og.DUZEYLER}
        return {"cift": float(T["son"][m].mean()) if m.any() else s["oncelik"], "cift_var": bool(m.any()), "uzat": kes(np.polyval(self.dogru.get(s["tur"], self.genel), d)), **ceviri}


def hesapla(kok: Path) -> dict:
    M: dict[str, list[Path]] = {}
    for p in sorted(kok.glob("*_t*.json")):
        M.setdefault(json.loads(p.read_text(encoding="utf-8")).get("model", ""), []).append(p)
    with ProcessPoolExecutor(4) as ex:
        S = [s for parca in ex.map(model_satirlari, M.values()) for s in parca]
    tablo = og.Tablo.oku()
    for duzey in og.DUZEYLER:  # denetim: yeniden kurulan özniteliklerle aracın kayıttaki öngörüleri birebir çıkmalı
        X = og.oznitelik(np.array([s["ham"] for s in S]), np.array([s["erken"] for s in S]) if duzey == "prova" else None)
        fark = max(abs(round(k.deger, 3) - s[duzey]) for k, s in zip(tablo.ongorucu(duzey, "son", "ters").kestir(X, [s["tur"] for s in S], [s["ham"][0] for s in S]), S))
        if fark > 2e-3:
            raise SystemExit(f"{duzey}: aracın kayıttaki öngörüleri yeniden üretilemedi (en büyük fark {fark:.4f} puan)")
    R = Rakipler(tablo.s)
    for s in S:
        s |= R.tahmin(s)
    e = lambda k: K.aileye_indir([(s["aile"], s["hucre"], abs(s[k] - s["yalin"])) for s in S])  # noqa: E731
    H = {k: e(k) for k in ("prova", "sifir", *RAKIP)}
    kiyas = lambda a, b: {"fark": K.aralik([H[b][f] - H[a][f] for f in H[a]]), "iyi": int(sum(H[a][f] < H[b][f] for f in H[a])), "model": len(H[a])}  # noqa: E731
    surec = {}
    for duzey in og.DUZEYLER:
        G = tablo.ongorucu(duzey, "son", "ters")
        surec[duzey] = float(np.mean([np.abs(G.disarida[G.aile == f] - G.y[G.aile == f]).mean() for f in np.unique(G.aile)]))
    bolum = {ad: {k: float(np.mean(list(K.aileye_indir([(s["aile"], s["hucre"], abs(s[k] - s["yalin"])) for s in S if s["baska"] == b]).values()))) for k in H} for ad, b in (("ayni_kural", False), ("baska_kural", True))}
    return {"gelistirme": {"arac": surec, "dogrusal": R.gelistirme}, "bolum": bolum, "satir": len(S), "cift_yok": int(sum(not s["cift_var"] for s in S)), "ceza": R.ceza, "hata": {k: float(np.mean(list(v.values()))) for k, v in H.items()},
            "prova": {k: kiyas("prova", k) for k in RAKIP}, "sifir": {k: kiyas("sifir", k) for k in ("oncelik", "cift", "dogrusal_sifir")}}


def md(d: dict) -> str:
    s, a = K.say, lambda v: f"{K.say(v[0], 1, True)} [{K.say(v[1], 1, True)}; {K.say(v[2], 1, True)}]"  # noqa: E731
    L = ["# Aracın öngörüsü ile daha güçlü basit tahminler (betimleyici)", "",
         "Betik: `analysis/arac_taban.py`; sonuçlar görüldükten sonra yazıldı, hüküm vermez. Hükümler: `karar.md`. Satırlar A1 ve A2'nin baktığı satırlardır (tersini öğretme, 18 model); hata, yanlış oranında puandır. "
         "\"Aracın kazancı\": rakibin hatası − aracın hatası, model ailelerinin ortalaması ve yüzde 95 t aralığı; artı, aracın daha isabetli olduğu anlamına gelir.", "",
         f"Rakipler de aracın öğrendiği aynı geliştirme tablosundan öğrendi. Aracın kayıttaki öngörüleri, ham puanlardan yeniden kurulan özniteliklerle birebir yeniden üretildi ({d['satir']} satır).", "",
         "| Tahmin | Eğitim ister mi? | Hata | Provalı aracın kazancı | Daha isabetli olduğu model |", "|---|---|---|---|---|"]
    ister = {"oncelik": "hayır", "cift": "hayır", "uzat": "20 adım", "dogrusal_sifir": "hayır", "dogrusal_prova": "20 adım"}
    L += [f"| {RAKIP[k]} | {ister[k]} | {s(d['hata'][k], 1)} | {a(v['fark'])} | {v['iyi']}/{v['model']} |" for k, v in d["prova"].items()]
    L += [f"| **araç, sıfır adım** | hayır | **{s(d['hata']['sifir'], 1)}** | | |", f"| **araç, prova** | 20 adım | **{s(d['hata']['prova'], 1)}** | | |", "",
          "Aracın sıfır adım öngörüsü, eğitim istemeyen rakiplere karşı:", "", "| Tahmin | Sıfır adımlı aracın kazancı | Daha isabetli olduğu model |", "|---|---|---|"]
    L += [f"| {RAKIP[k]} | {a(v['fark'])} | {v['iyi']}/{v['model']} |" for k, v in d["sifir"].items()]
    b, g = d["bolum"], d["gelistirme"]
    L += ["", "Hata, iki grup türünde ayrı ayrı:", "", "| Tahmin | Aynı kuralın öteki biçimleri | Başka kurallar |", "|---|---|---|"]
    L += [f"| {ad} | {s(b['ayni_kural'][k], 1)} | {s(b['baska_kural'][k], 1)} |" for k, ad in (*RAKIP.items(), ("sifir", "araç, sıfır adım"), ("prova", "araç, prova"))]
    L += ["", f"Geliştirme ailelerinde (her biri sırayla dışarıda) durum başkaydı: provada araç {s(g['arac']['prova'], 1)}, doğrusal model {s(g['dogrusal']['prova'], 1)} puan; sıfır adımda {s(g['arac']['sifir'], 1)} ve {s(g['dogrusal']['sifir'], 1)} puan. "
          "Aracın öngörücüsü o gün bu yüzden seçilmişti; yeni modellerde bu üstünlük görülmedi.", "",
          "**Nasıl okunmalı?** Önceden yazılmış karşılaştırmada hüküm değişmez: araç, benzer grupların ortalamasından isabetlidir. Ama kazancın kaynağı öngörücünün biçimi değil, prova ölçümüdür: aynı provaya bakan sade bir doğrusal model de en az onun kadar iyidir. "
          "Hiç eğitim yapmadan verilen öngörünün, aynı kural çiftinin geçmiş ortalamasını geçtiği ise gösterilemedi."]
    L += ["", f"Kural çifti {d['satir']} satırın {d['satir'] - d['cift_yok']} tanesinde tabloda vardı; ötekilerde tür ortalaması kullanıldı."]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kok", type=Path)
    ap.add_argument("--yaz", action="store_true")
    a = ap.parse_args(argv)
    d = hesapla(a.kok)
    print(md(d))
    if a.yaz:
        (a.kok / "taban.md").write_text(md(d), encoding="utf-8")
        (a.kok / "taban.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
