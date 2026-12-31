"""Filmin gösterdiği bütün sayılar: kayıtlardan okunur, ``veri.json`` olarak yazılır. Animasyon yalnız bu dosyayı kullanır; elle sayı yazılmaz.

  python guide/video/veri.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]

import arac_karar as K  # noqa: E402
import doz  # noqa: E402

DENEY, SINAMA = ROOT / "results/bench-confirm", ROOT / "results/tool-evaluation"
YOL = "Qwen3-4B-Base_en_number_ters"  # adım adım gösterilen düzeltme: ilk deneyin en büyük modeli
ORNEK = ("google/gemma-4-E2B", "tr_harmony", "dil:hu_harmony")  # araç bölümünün örneği


def yol() -> dict:
    """Bir düzeltmenin eğitim adımları boyunca yanlış oranı: öğretilen biçim, kuralın geri kalanı ve başka kurallar (üç tohumun ortalaması)."""
    r, Z = doz.load(DENEY / "dose" / f"{YOL}.json")
    P, tohum = r["panels"], sorted({k.split("|")[0] for k in Z if re.fullmatch(r"s\d+", k.split("|")[0])})
    adim = sorted({int(k.split("|")[1][1:]) for k in Z if k.startswith(tohum[0] + "|t")})

    def yanlis(S: np.ndarray, n: str, sutun) -> float:
        y = np.asarray(P[n]["y"], bool)
        return 100 * float(((S > 0) != y[:, None])[:, sutun].mean())

    grup = {"ogretilen": ("kardes", slice(0, 1)), "kardes": ("kardes", slice(1, None)), "es_number": ("dil:es_number", slice(None)), "es_gender": ("dil:es_gender", slice(None)), "tr_harmony": ("dil:tr_harmony", slice(None))}
    seri = {a: [round(yanlis(Z[f"base|{n}"], n, s), 2)] + [round(float(np.mean([yanlis(Z[f"{t}|t{x}|{n}"], n, s) for t in tohum])), 2) for x in adim] for a, (n, s) in grup.items()}
    return {"model": r["manifest"]["model"], "adim": [0, *adim], "tohum": len(tohum), "seri": seri}


def deney() -> dict:
    H = json.loads((DENEY / "karar.json").read_text(encoding="utf-8"))["hypotheses"]
    D = json.loads((DENEY / "dose/k9_tablo.json").read_text(encoding="utf-8"))
    ar = lambda x, a="diff": [round(x[k], 1) for k in (a, "lo", "hi")]  # noqa: E731
    goz = {f"{q['rule_kind']}|{q['language']}": ar(q["at_peak"]["by_cell"], "mean") + [q["n"], q["damaged"]] for q in D["quadrants"]}
    return {"d1": [[c["cell"], round(c["at_peak"], 1)] for c in H["D1"]["cells"]], "d1_esik": H["D1"]["threshold"], "goz": goz, "d3": ar(H["D3"]["interval"]) + [H["D3"]["n"]], "d4": ar(H["D4"]["interval"]) + [H["D4"]["n"]],
            "d5": [[m["model"], round(m["en_to_es"], 1), round(m["es_to_en"], 1)] for m in H["D5"]["models"]], "d7": [round(H["D7"][k], 1) for k in ("mean", "lo", "hi")] + [H["D7"]["damaged"], H["D7"]["n"]],
            "d9": [[c["cell"], round(c["at_peak"], 1)] for c in H["D9"]["cells"]]}


def arac() -> dict:
    h = json.loads((SINAMA / "karar.json").read_text(encoding="utf-8"))
    R = [r for r in K.oku(SINAMA) if K.gecerli(r)]
    S = K.satirlar(R)
    ort = lambda L, f: K.aileye_indir([(s["aile"], s["hucre"], f(s)) for s in L])  # noqa: E731
    ters = [s for s in S if s["yon"] == "ters" and s["kapsam"] == "kural"]
    hata = {k: ort(ters, lambda s, k=k: abs(s[k] - s["yalin"])) for k in ("oncelik", "sifir", "prova")}
    kor = [s for s in S if s["yon"] == "ters" and s["korunan"]]
    dar = [s for s in S if s["yon"] == "ters" and s["kapsam"] == "bicim" and not s["baska"]]
    onar = [r for r in R if r["istek"]["yon"] == "onar"]
    kar = lambda r: r["sonuc"]["gruplar"]  # noqa: E731
    yalin, araca = ({a: ort(L, lambda s, a=a: s[a]) for a in ("yalin", "arac")} for L in (kor, dar))
    n = lambda x: {k: round(v, 1) for k, v in x.items()}  # noqa: E731
    s = next(s for s in ters if s["hucre"].startswith(ORNEK[0].split("/")[1] + "|" + ORNEK[1]) and s["grup"] == ORNEK[2])
    kardes = [r for r in onar if "kardes" in kar(r)]
    aile = lambda f, L: float(np.mean(list(K.aileye_indir([(K.aile(r["model"]), str(r["istek"]), f(r)) for r in L]).values())))  # noqa: E731
    return {"aile": sorted(hata["prova"], key=lambda a: hata["oncelik"][a]), "hata": {k: n(v) for k, v in hata.items()}, "a1": [round(h["A1"]["hata"], 1), round(h["A1"]["oncelik_hatasi"], 1)] + [round(x, 1) for x in h["A1"]["fark"]],
            "a2": round(h["A2"]["hata"], 1), "a3": [round(100 * h["A3"]["kapsama80"]), round(100 * h["A3"]["kapsama95"])], "a4": [round(x, 1) for x in h["A4"]["duzeltilen"]],
            "a4_gosterilmeyen": [round(aile(lambda r: kar(r)["kardes"]["yanlis_once"], kardes), 1), round(aile(lambda r: kar(r)["kardes"]["yanlis"], kardes), 1)],
            "onarim": [[round(kar(r)["dokunulan"]["yanlis_once"], 1), round(kar(r)["dokunulan"]["yanlis"], 1)] for r in onar], "a5": [round(h["A5"]["yalin_zarar"], 1), round(h["A5"]["arac_zarar"], 1)], "a5_model": {k: n(v) for k, v in yalin.items()},
            "a6": round(100 * h["A6"]["zararli_pay"], 1), "a7": [round(100 * h["A7"]["sifir_orani"][0], 1), round(100 * h["A7"]["prova_orani"][0], 1)], "a8": [round(h["A8"]["yalin_yayilma"], 1), round(h["A8"]["arac_yayilma"], 1)], "a8_model": {k: n(v) for k, v in araca.items()},
            "kayit": h["kapsam"]["kayit"], "gecerli": h["kapsam"]["gecerli"], "ornek": {"model": ORNEK[0], "once": round(s["once"], 1), "ongoru": round(s["prova"], 1), "aralik": [round(s["alt95"], 1), round(s["ust95"], 1)], "olasilik": round(s["p_zarar"], 2), "yalin": round(s["yalin"], 1), "arac": round(s["arac"], 1)}}


def hukumler() -> list[list[str]]:
    d, a = ((k / "karar.md").read_text(encoding="utf-8") for k in (DENEY, SINAMA))
    b = re.search(r"^\| gpt2-medium \| en_number \| (.*) \|$", d, re.M).group(1).split(" | ")
    return [[i, h] for i, h in re.findall(r"^\| (D\d+[ab]?) \| .*? \| \*\*(.+?)\*\* \|", d, re.M)] + [[f"B{i + 1}", b[i].strip("*")] for i in range(3)] + [[i, h] for i, h in re.findall(r"^\| (A\d)[^|]*\| .*? \| \*\*(.+?)\*\* \|", a, re.M)]


def kilit() -> dict:
    k = (ROOT / "preregistration/kilit_kaydi.md").read_text(encoding="utf-8")
    a, z = (json.loads((ROOT / f"preregistration/tool/{x}.json").read_text(encoding="utf-8")) for x in ("kilit", "kura"))
    return {"deney": {"ozet": re.search(r"kilit anındaki özeti:\*\* `(\w+)`", k).group(1), "tur": int(re.search(r"tur (\d+)", k).group(1)), "deger": re.search(r"değer `(\w+)`", k).group(1), "tohum": re.search(r"tohumu:\*\* `(\w+)`", k).group(1)},
            "arac": {"dosya": len(a["dosyalar"]), "tur": a["kura"]["tur"], "kura": {x: y for x, y in z.items() if isinstance(y, (str, int))}, "ozetler": [[f, h[:16]] for f, h in list(a["dosyalar"].items())[:14]]}}


def ornek_ongoru() -> dict:
    """Araç örneğinin (Gemma 4, Türkçe ünlü uyumu ters) her dildeki kural için öngörüsü ve sonucu: sıfır adım, 20 adımlık prova, yalın ve araçlı düzeltme."""
    m, kural, _ = ORNEK
    r = json.loads(next(SINAMA.glob(f"{m.split('/')[1]}_{kural}_plural_ters_t0.json")).read_text(encoding="utf-8"))
    y = r["yalin"]["yol"]
    out = {}
    for g in ("dil:hu_harmony", "dil:fi_harmony", "dil:en_number", "dil:es_number", "dil:es_gender"):
        o = {d: r["ongoru"][d]["gruplar"][g]["son"] for d in ("sifir", "prova")}
        once = r["sonuc"]["gruplar"][g]["yanlis_once"]
        out[g[4:]] = {d: [round(v["deger"], 1), round(v["alt95"], 1), round(v["ust95"], 1), round(v["p_zarar"], 3)] for d, v in o.items()} | {"once": round(once, 1), "yalin": round(y["160"][g]["yanlis"] - once, 1), "arac": round(r["sonuc"]["gruplar"][g]["yanlis"] - once, 1), "yol": {k: round(v[g]["yanlis"] - once, 1) for k, v in y.items()}}
    d = r["sonuc"]["gruplar"]["dokunulan"]
    return {"grup": out, "ogretilen": {"once": round(d["yanlis_once"], 1), "arac": round(d["yanlis"], 1), "yalin": round(y["160"]["dokunulan"]["yanlis"], 1)}}


def modeller() -> list[dict]:
    """Araç sınamasının modelleri: adı, ailesi, düzeltme sayısı."""
    say: dict[str, list] = {}
    for p in sorted(SINAMA.glob("*_t0.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        say.setdefault(r["model"], []).append(r["istek"]["yon"])
    return [{"model": m, "duzeltme": len(y)} for m, y in say.items()]


def kelimeler(n: int = 90) -> dict[str, list[str]]:
    """Kilitli tohumun ürettiği uydurma kelimeler: her kural için sınama kümesinin başı."""
    from nester.rules import RULES, make_splits

    tohum = bytes.fromhex(kilit()["deney"]["tohum"])
    return {k: make_splits(r, tohum)["test"][:n] for k, r in RULES.items()}


def gecmis() -> list[float]:
    """Öngörücünün karşılaştırdığı eski düzeltmeler: her birinde kuralın öteki biçimlerinde sonda eklenen yanlış (puan)."""
    with np.load(ROOT / "nester/tool/ongoru_tablosu.npz", allow_pickle=False) as t:
        h, k, f = t["hucre"], t["grup"] == "kardes", t["son"] - t["once"]
        return [round(float(np.nanmean(f[(h == x) & k])), 1) if ((h == x) & k).any() else 0.0 for x in sorted(set(h.tolist()))]


def capraz() -> list[float]:
    """Bağımsız kodla yeniden hesaplanan 120 sayının kendisi."""
    d = json.loads((SINAMA / "capraz_denetim.json").read_text(encoding="utf-8"))
    out = [float(x) for b in d.values() if isinstance(b, dict) for v in b["degerler"].values() for x in (v if isinstance(v, list) else [v])]
    if len(out) != sum(b["sayi"] for b in d.values() if isinstance(b, dict)):
        raise SystemExit("çapraz denetimdeki sayı adedi tutmuyor")
    return [round(x, 1) for x in out]


def karekod() -> list[str]:
    """Canlı sayfanın karekodu (``film/karekod.json``; guide/video/README.md)."""
    return json.loads(Path(__file__).with_name("film").joinpath("karekod.json").read_text(encoding="utf-8"))["kare"]


def parametre() -> dict[str, int]:
    """İlk deneyin en küçük ve en büyük modelindeki sayı adedi: ağırlık dosyalarının başlıklarından sayılır."""
    import struct

    out = {}
    for ad in ("Qwen2.5-0.5B", "Qwen3-4B-Base"):
        n = 0
        for p in sorted((ROOT / "models/Qwen" / ad).glob("*.safetensors")):
            with open(p, "rb") as f:
                h = json.loads(f.read(struct.unpack("<Q", f.read(8))[0]))
            n += sum(int(np.prod(v["shape"])) for k, v in h.items() if k != "__metadata__")
        out[ad] = n
    return out


def main() -> None:
    uctan = float(re.search(r"ölçmenin (\d+,\d+)", (SINAMA / "ek.md").read_text(encoding="utf-8")).group(1).replace(",", "."))
    v = {"yol": yol(), "deney": deney(), "arac": arac() | {"uctan_uca": uctan, "taban": {k: json.loads((SINAMA / "taban.json").read_text(encoding="utf-8"))["hata"][k] for k in ("cift", "dogrusal_prova")}}, "hukum": hukumler(), "kilit": kilit(), "ongoru": ornek_ongoru(), "modeller": modeller(), "kelime": kelimeler(), "parametre": parametre(), "capraz": capraz(), "gecmis": gecmis(), "kare_kod": karekod()}
    (Path(__file__).with_name("veri.json")).write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
    print("yazıldı: guide/video/veri.json")


if __name__ == "__main__":
    main()
