"""Sonuç gezgini: sonuç tablolarını tek dosyalık, tıklanabilir bir sayfaya çevirir (``anlatim/NESTER_gezgin.html``).

Yeni bir şey hesaplamaz. Gözlerin ortalaması ve aralığı ``k9_tablo.json`` dosyasından, yol durakları ``doz_beceri.json`` dosyasından, sınama
takımının karşıtlıkları karşıtlık dosyasından, aracın sınamasında öngörü ve sonuçlar koşu kayıtlarından aynen okunur; adlar çözümleme betiklerindeki adlardır. Sayfa hangi dosyadan okuduğunu, o dosyanın
özetini ve koşunun türünü (geliştirme mi, doğrulayıcı mı; klasörden okunur) kendisi yazar. Ağ bağlantısı istemez; elle düzenlenmez.

    python araclar/sonuc_gezgini.py              # olağan kaynaklarla yazar
    python araclar/sonuc_gezgini.py --denetle    # yazmaz; sayfa kaynak dosyalarla aynı mı diye bakar (eskimişse çıkış kodu 1)

Bir görünüme ikinci bir koşu eklemek için (ör. doğrulayıcı koşunun tablosu) aynı seçenek yinelenir: ``--dortgoz A --dortgoz B``.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analysis"))
import bench_tablo  # noqa: E402
from gorsel_notu import kind  # noqa: E402
from k7_ozet import KINDS, NAME, QUAD_NAME  # noqa: E402

OUT = ROOT / "anlatim" / "NESTER_gezgin.html"
TEMPLATE = Path(__file__).with_name("gezgin_sablon.html")
MARK = "/*__VERI__*/"
CONFIRM = ROOT / "results" / "bench-confirm"  # doğrulayıcı (asıl) deney; koşmadıysa dosyalar yoktur ve görünümleri çıkmaz
# Her görünümün olağan kaynakları: önce doğrulayıcı koşu (varsa), sonra geliştirme koşuları. Sayfadaki "Koşu" seçeneği bu sırayla dizilir.
QUADS = (CONFIRM / "doz" / "k9_tablo.json", ROOT / "results" / "dev" / "k9_kural_dil" / "k9_tablo.json")
PATHS = (CONFIRM / "doz" / "doz_beceri.json", ROOT / "results" / "dev" / "k7_doz_tam" / "doz_beceri.json")
BENCHES = (CONFIRM / "karsitlik.csv", ROOT / "results" / "bench-dev2" / "karsitlik_birlesik.csv")
VERDICT = CONFIRM / "karar.md"
TOOLS = (ROOT / "results" / "arac-sinama",)  # aracın ön kayıtlı sınaması: her dosya bir model × düzeltme
STOPS = ("erase", "peak", "end")  # silinme anı, en kötü an, son
ORDER = KINDS + tuple(k for k in NAME if k not in KINDS)  # yol görünümünde grupların sırası
MEASURES = (
    ("spread", "Yayılma", "korumasız düzeltmeden sonra kardeş biçimlerin ne kadar ters döndüğü (−J; 1 = kural bütün biçimlerde ters döndü, 0 = hiç yayılmadı)."),
    ("own", "Kendi etkisi", "bir kardeş biçim koruma örnekleriyle korununca, o biçimin plasebo korumaya göre ne kadar yerinde kaldığı (en büyük olası etki 2)."),
    ("spill", "Taşma", "bir kardeşi korumanın diğer kardeşleri ne kadar tuttuğu; kendi etkisinden çok küçükse koruma yereldir."),
)
NO_RUN = "Doğrulayıcı deney henüz koşmadı. Bu sayfadaki sonuçların hepsi geliştirme koşularından gelir; keşif niteliğindedir, kanıt sayılmaz."
RUN = ("Doğrulayıcı deneyin hükümleri results/bench-confirm/karar.md, aracın ön kayıtlı sınamasının hükümleri results/arac-sinama/karar.md dosyasındadır. Her görünümün kaynak satırı, sonucun doğrulayıcı koşudan mı yoksa "
       "geliştirme koşularından mı geldiğini belirtir.")


def rel(path: Path) -> str:
    """Yolun proje köküne göre yazılışı; proje dışındaysa (ör. testte) yalnız dosya adı."""
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return path.name


def digest(path: Path) -> str:
    """Dosyanın sha256 özetinin ilk 12 hanesi: sayfanın hangi dosyadan üretildiği sonradan denetlenebilsin diye."""
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12]


def task_name(task: str | None) -> str | None:
    """Kuralın okunur adı."""
    return None if task is None else bench_tablo.TASKS.get(task, task)


def interval(z: dict | None) -> dict:
    """Bir gözün bir duraktaki özeti: ortalama, hücreleri küme alan aralık (lo, hi), aileleri küme alan aralık (alo, ahi)."""
    cell, family = (z or {}).get("by_cell") or {}, (z or {}).get("by_family") or {}
    return {"ort": cell.get("mean"), "lo": cell.get("lo"), "hi": cell.get("hi"), "alo": family.get("lo"), "ahi": family.get("hi")}


def source(path: Path) -> dict:
    """Bir kaynağın yolu, özeti ve koşunun türü."""
    return {"kaynak": rel(path), "ozet": digest(path), "tur": kind(path.parent)}


def quad_set(path: Path) -> dict:
    """Dört göz görünümü: gözlerin özetleri (yanlış oranı ve J kaybı; üç durak) ve gözlere giren grupların tek tek değerleri."""
    S = json.loads(path.read_text(encoding="utf-8"))
    Q = {q["kind"]: q for q in S.get("quadrants") or []}
    QJ = {q["kind"]: q for q in S.get("quadrants_j") or []}
    keys = [f"{unit}_{stop}" for unit in ("at", "jloss") for stop in STOPS]
    eyes = [{"kind": k, "ad": QUAD_NAME[k], "hucre": Q[k].get("n_cells"), "aile": Q[k].get("n_families"),
             "duraklar": {key: interval((Q[k] if key.startswith("at_") else QJ.get(k, {})).get(key)) for key in keys}} for k in QUAD_NAME if k in Q]
    dots = [{"kind": g["kind"], "model": c["model"], "duzeltilenadi": task_name(c["task"]), "olculenadi": task_name(g.get("rule") or c["task"]), "base": g.get("base")}
            | {key: g.get(key) for key in keys} for c in S.get("cells") or [] for g in c["groups"] if g["kind"] in Q]
    return source(path) | {"gozler": eyes, "noktalar": dots}


def path_set(path: Path) -> dict:
    """Yol görünümü: her hücrede (model × düzeltilen kural) grupların özgün yanlış oranı ve silinme anı, en kötü an, sondaki artışları."""
    S = json.loads(path.read_text(encoding="utf-8"))
    cells = []
    for r in sorted(S.get("landmarks") or [], key=lambda r: (r["model"], r["task"], str(r.get("dokun")))):
        groups = [{"ad": n, "tur": g["kind"], "turadi": NAME.get(g["kind"], g["kind"]), "kuraladi": task_name(n.split(":", 1)[1]) if ":" in n else None,
                   "base": g.get("base"), "at_erase": g.get("at_erase"), "at_peak": g.get("at_peak"), "at_end": g.get("at_end")}
                  for n, g in r["groups"].items() if g.get("at_peak") is not None and g.get("at_end") is not None]
        groups.sort(key=lambda g: (ORDER.index(g["tur"]) if g["tur"] in ORDER else len(ORDER), g["ad"]))
        if groups:
            cells.append({"model": r["model"], "gorevadi": task_name(r["task"]), "dokun": r.get("dokun"), "tohum": r.get("n_seeds"), "gruplar": groups})
    return source(path) | {"hucreler": cells}


def bench_set(path: Path) -> dict:
    """Sınama takımı görünümü: görev görev, modeller küçükten büyüğe; her ölçünün tablo betiğiyle aynı satırı (``bench_tablo.pick``)."""
    cells = bench_tablo.read(path)
    tasks = []
    for task, label in bench_tablo.TASKS.items():
        rows = sorted(((m, c) for (m, t), c in cells.items() if t == task), key=lambda x: (x[1]["n_params"], x[0]))
        models = []
        for m, c in rows:
            picked = {name: bench_tablo.pick(c, name) for name, _, _ in MEASURES}
            models.append({"model": m, "parametre": c["n_params"], "kardes": c["siblings"],
                           "olcu": {name: None if p is None or p[1]["estimate"] is None else {"k": p[0]} | p[1] for name, p in picked.items()}})
        if models:
            tasks.append({"ad": label, "modeller": models})
    return source(path) | {"gorevler": tasks, "olculer": [{"anahtar": k, "ad": a, "aciklama": d} for k, a, d in MEASURES]}


def tool_set(folder: Path) -> dict | None:
    """Aracın sınaması: her kayıtta (model × düzeltme) grupların özgün yanlış oranı; öngörülen, korumasız düzeltmede ve araçla gerçekleşen değişim; evrelerin
    enerjisi. Yalnız modelin bildiği kuralların grupları (hükümlerin saydığı gruplar) alınır. Bitmemiş kayıt atlanır."""
    from arac_karar import gecerli, gruplar  # hükümlerle aynı seçim

    sys.path.insert(0, str(ROOT))
    from nester.arac.rapor import KURAL, bicim_adi, grup_adi

    cells, ozet = [], hashlib.sha256()
    for p in sorted(folder.glob("*_t*.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        if "yalin" not in r or "sonuc" not in r:
            continue
        ozet.update(p.read_bytes())
        i, y, a = r["istek"], r["yalin"]["yol"][max(r["yalin"]["yol"], key=int)], r["sonuc"]["gruplar"]
        fark = lambda z, n: None if n not in z else round(z[n]["yanlis"] - z[n]["yanlis_once"], 2)  # noqa: B023, E731
        satir = []
        for n in gruplar(r):
            o, s0 = r["ongoru"]["prova"]["gruplar"][n]["son"], r["ongoru"]["sifir"]["gruplar"][n]["son"]
            kendi = ":" not in n
            satir.append({"ad": grup_adi(i["kural"], n), "kendi": kendi, "base": round(a[n]["yanlis_once"], 1) if n in a else None, "ong": round(o["deger"], 2), "lo": round(o["alt80"], 2), "hi": round(o["ust80"], 2),
                          "sifir": round(s0["deger"], 2), "yalin": fark(y, n), "arac": fark(a, n), "korunan": r["karar"]["kardes_korunur"] if kendi else n.partition(":")[2] in r["karar"]["korunan"]})
        d, e = a["dokunulan"], r["enerji"]["toplam"]
        cells.append({"model": r["model"].split("/")[-1], "parametre": r["bildirim"].get("n_params", 0), "kural": KURAL[i["kural"]], "bicim": bicim_adi(i["kural"], i["bicim"]), "yon": i["yon"], "dar": i["kapsam"] == "bicim", "gecerli": gecerli(r),
                      "once": round(d["yanlis_once"], 1), "sonra": round(d["yanlis"], 1), "yalinsonra": round(y["dokunulan"]["yanlis"], 1), "adim": r["duzeltme"]["son_adim"],
                      "joule": {k: None if e.get(k, {}).get("joule") is None else round(e[k]["joule"]) for k in ("ongoru_sifir", "ongoru_prova", "duzeltme")}, "gruplar": satir})
    if not cells:
        return None
    cells.sort(key=lambda c: (c["parametre"], c["model"], c["yon"] != "ters", c["kural"], c["dar"]))
    return {"kaynak": rel(folder) + "/", "ozet": ozet.hexdigest()[:12], "tur": "aracın ön kayıtlı sınaması", "hucreler": cells}


def payload(quads: list[Path], paths: list[Path], benches: list[Path], verdict: Path = VERDICT, tools: list[Path] | None = None) -> dict:
    """Sayfaya gömülen veri. Bulunmayan kaynak atlanır (görünümü sayfada çıkmaz)."""
    have = lambda ps: [p for p in ps if p.exists()]  # noqa: E731
    return {"durum": RUN if verdict.exists() else NO_RUN, "dortgoz": [quad_set(p) for p in have(quads)], "yol": [path_set(p) for p in have(paths)],
            "takim": [bench_set(p) for p in have(benches)], "arac": [t for t in map(tool_set, have(list(TOOLS) if tools is None else tools)) if t]}


def page(data: dict, template: str | None = None) -> str:
    """Şablondaki yer tutucuya veriyi koyar. ``</`` kaçırılır: bir model adı ``</script>`` içerse de sayfa bozulmaz."""
    text = TEMPLATE.read_text(encoding="utf-8") if template is None else template
    if text.count(MARK) != 1:
        raise ValueError(f"şablonda tam bir yer tutucu olmalı: {MARK}")
    return text.replace(MARK, json.dumps(data, ensure_ascii=False, allow_nan=False, sort_keys=True).replace("</", "<\\/"))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dortgoz", action="append", type=Path, help="k9_tablo.json (yinelenebilir)")
    ap.add_argument("--yol", action="append", type=Path, help="doz_beceri.json (yinelenebilir)")
    ap.add_argument("--takim", action="append", type=Path, help="karşıtlık dosyası, csv (yinelenebilir)")
    ap.add_argument("--cikti", type=Path, default=OUT)
    ap.add_argument("--denetle", action="store_true", help="yazma; sayfa kaynaklarla aynı mı diye bak")
    a = ap.parse_args(argv)
    data = payload(a.dortgoz or list(QUADS), a.yol or list(PATHS), a.takim or list(BENCHES))
    text = page(data)
    views = ", ".join(f"{name}: {len(data[key])}" for name, key in (("dört göz", "dortgoz"), ("yol", "yol"), ("sınama takımı", "takim"), ("araç", "arac")))
    if a.denetle:
        fresh = a.cikti.exists() and a.cikti.read_text(encoding="utf-8") == text
        print(f"{rel(a.cikti)}: " + ("kaynak dosyalarla aynı" if fresh else "ESKİMİŞ ya da yok; `python araclar/sonuc_gezgini.py` ile yeniden üret"))
        return 0 if fresh else 1
    a.cikti.parent.mkdir(parents=True, exist_ok=True)
    a.cikti.write_text(text, encoding="utf-8")
    print(f"{rel(a.cikti)} yazıldı ({len(text) / 1024:.0f} KB; {views})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
