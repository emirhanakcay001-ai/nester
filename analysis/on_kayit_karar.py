"""Ön kayıttaki hipotezlerin kararları: çözümleme tablolarını okur, önceden yazılmış kuralı uygular, hükmü yazar. Yorum yapmaz, eşik seçmez.

  python analysis/on_kayit_karar.py [<kök>]   →  <kök>/karar.json, <kök>/karar.md        (olağan kök: results/bench-confirm)

Okuduğu dosyalar (hepsi başka betiklerin çıktısıdır; bu betik ham puanlara dokunmaz):
  <kök>/dose/k9_tablo.json        hücre hücre grup değerleri, gözler, karşılaştırmalar ve aralıkları   (analysis/k9_tablo.py)
  <kök>/dose/kilitli_sinama.json  öngörülerin hatası, modele bakmayan ortalamaya ("öncelik") karşı      (analysis/doz.py kilitli)
  <kök>/karsitlik.csv            ana sınama takımının karşıtlıkları                                    (python -m nester.bench.report)

Kurallar ``preregistration/on_kayit.md`` içinde, sonuçlardan önce yazıldı; buradaki sabitler onların sayıya dökülmüş hâlidir ve ön kayıt etiketinden sonra değişmez
(``tools/resmi_deney.py::LOCKED``). Birim: yanlış oranındaki artış (yüzde puanı; tohumların ortalaması). Birincil durak: en kötü an (tohum-dışı kestirim).

Hükümler dört sözden biridir: "doğrulandı", "doğrulanmadı", "karışık", "ölçülemedi" (yeterli geçerli hücre ya da kayıt yok). Öngörü hipotezlerinde
"tuttu", "tutmadı", "ayırt edilemedi". Bir hipotezin dayandığı tablo yoksa hükmü "ölçülemedi" olur; betik durmaz.
"""
from __future__ import annotations

import csv
import json
import math
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "preregistration" / "resmi_deney.toml"  # planlanan hücreler (ayar dosyasının [doz] bölümü)

BIG, SMALL = 10.0, 3.0  # "bozuldu" ve "değişti" eşikleri (yüzde puanı); analysis/doz.py ve tools/denetim.py ile aynı
MIN_N = 2  # bir hüküm için en az bu kadar geçerli hücre (ya da model, grup) gerekir
MIN_PRIMARY = 3  # birincil hipotezlerde (D3, D4) en az bu kadar hücre: iki hücreyle özyükleme aralığı yalnız o iki değerin arasıdır
NUMBER = ("en_number", "es_number")  # sayı uyumu kuralları (aynı tür, iki dil)
HARMONY = ("tr_harmony", "hu_harmony", "fi_harmony")  # ünlü uyumu kuralları (aynı tür, üç dil)
YES, NO, MIXED, NONE = "doğrulandı", "doğrulanmadı", "karışık", "ölçülemedi"
HELD, FAILED, UNCLEAR = "tuttu", "tutmadı", "ayırt edilemedi"
SPREAD_MIN, SPREAD_LO = 0.8, 0.5  # ana sınama takımı: korumasız düzeltmede yayılma (−J_kardeş) için kestirim ve alt sınır eşikleri


def most(n: int) -> int:
    """"Çoğunda" sayılması için gereken en az sayı: üçte iki, yukarı yuvarlanır."""
    return math.ceil(2 * n / 3)


def few(n: int) -> int:
    """"Azında" sayılması için en çok sayı: üçte bir, aşağı yuvarlanır."""
    return n // 3


def by_count(ok: int, n: int, extra: bool = True, need: int | None = None, min_n: int = MIN_N) -> str:
    """Sayıma dayalı hüküm. Çoğunda (ve varsa ek koşul da) sağlanıyorsa doğrulandı; azında sağlanıyorsa doğrulanmadı; arası karışık."""
    if n < min_n:
        return NONE
    if ok >= (most(n) if need is None else need) and extra:
        return YES
    if ok <= few(n):
        return NO
    return MIXED


def read(path: Path):
    """JSON dosyası; yoksa boş."""
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def groups(table: dict, kind: str) -> list[dict]:
    """Tablodaki bütün hücrelerden, verilen türdeki üye gruplar; her birine hücresinin modeli ve düzeltilen kuralı eklenir."""
    return [g | {"model": c["model"], "task": c["task"]} for c in table.get("cells", []) for g in c["groups"] if g["kind"] == kind]


def interval(table: dict, name: str, unit: str = "wrong") -> dict | None:
    """Bir karşılaştırmanın en kötü andaki farkı ve hücre-küme aralığı (yanlış oranı ya da J kaybı biriminde)."""
    c = (table.get("contrasts" if unit == "wrong" else "contrasts_j") or {}).get(name)
    if not c:
        return None
    v = (c.get("at_peak" if unit == "wrong" else "jloss_peak") or {}).get("by_cell")
    return {"diff": v["diff"], "lo": v["lo"], "hi": v["hi"], "n_cells": c["n_cells"]} if v and v.get("lo") is not None else None


def contrast_rule(table: dict, name: str, threshold: float, min_n: int = MIN_N) -> dict:
    """Karşılaştırma hipotezi: hücrelerin çoğunda fark eşiği geçiyor VE farkın hücre-küme aralığı sıfırın üstünde mi? İkinci birim (J kaybı) yanında verilir."""
    c = (table.get("contrasts") or {}).get(name)
    cells = [{"cell": x["cell"], "diff": x["at_peak"]} for x in (c or {}).get("cells", [])]
    iv, ij = interval(table, name), interval(table, name, "j")
    n, ok = len(cells), sum(x["diff"] >= threshold for x in cells)
    positive = bool(iv and iv["lo"] > 0)
    verdict = by_count(ok, n, positive, min_n=min_n) if iv else NONE
    unit = None if not (iv and ij) else "aynı" if (iv["lo"] > 0) == (ij["lo"] > 0) and (iv["diff"] > 0) == (ij["diff"] > 0) else "birime bağlı"
    return {"verdict": verdict, "n": n, "ok": ok, "need": most(n), "min_n": min_n, "threshold": threshold, "interval": iv, "interval_j": ij, "units_agree": unit, "cells": cells}


def siblings(table: dict) -> dict:
    """D1: düzeltme aynı kuralın öbür biçimlerine taşınıyor mu? Her hücrede kardeş biçimler en kötü anda "bozuldu" olmalı; hücrelerin en az beşte dördünde."""
    g = groups(table, "kardes")
    n, ok = len(g), sum(x["at_peak"] >= BIG for x in g)
    return {"verdict": by_count(ok, n, need=math.ceil(0.8 * n)), "n": n, "ok": ok, "need": math.ceil(0.8 * n), "threshold": BIG,
            "cells": [{"cell": f"{x['model']}|{x['task']}", "at_peak": x["at_peak"]} for x in g]}


def cross_language(table: dict, rules: tuple[str, ...] = NUMBER, with_interval: bool = True) -> dict:
    """D2 (sayı uyumu) ve D9 (ünlü uyumu): kural bir dilde düzeltilince öbür dilin aynı tür kuralı bozuluyor mu? Hücrelerin çoğunda "bozuldu" olmalı.

    ``with_interval``: ayrıca "tür" farkının (aynı tür · başka dil − başka tür · başka dil; tablodaki bütün kural türleri birlikte) hücre-küme aralığı sıfırın üstünde olmalı.
    """
    g = [x for x in groups(table, "dil:benzer") if x["task"] in rules and x["rule"] in rules]
    n, ok = len(g), sum(x["at_peak"] >= BIG for x in g)
    iv = interval(table, "tür") if with_interval else None
    verdict = by_count(ok, n) if not with_interval else by_count(ok, n, bool(iv and iv["lo"] > 0)) if iv else NONE
    return {"verdict": verdict, "n": n, "ok": ok, "need": most(n), "threshold": BIG, "interval": iv, "interval_j": interval(table, "tür", "j") if with_interval else None,
            "cells": [{"cell": f"{x['model']}|{x['task']}→{x['rule']}", "at_peak": x["at_peak"]} for x in g]}


def direction(table: dict) -> dict:
    """D5: sızma yönlü mü? Aynı modelde İngilizce → İspanyolca (E1) ile İspanyolca → İngilizce (E2) farkı; modellerin çoğunda en az 10 puan ve hiçbirinde ters yönde 10 puan."""
    full = {(x["model"], x["task"]): x for x in groups(table, "dil:benzer") if x["task"] in NUMBER and x["rule"] in NUMBER}
    g = {k: x["at_peak"] for k, x in full.items()}
    rows = [{"model": m, "en_to_es": g[(m, "en_number")], "es_to_en": g[(m, "es_number")], "diff": g[(m, "en_number")] - g[(m, "es_number")],
             "j_en_to_es": full[(m, "en_number")].get("jloss_peak"), "j_es_to_en": full[(m, "es_number")].get("jloss_peak")}  # ikinci birim yalnız bilgi içindir: iki kuralın özgün yanlış oranı farklıdır
            for m in sorted({m for m, _ in g}) if (m, "en_number") in g and (m, "es_number") in g]
    n, ok, rev = len(rows), sum(r["diff"] >= BIG for r in rows), sum(r["diff"] <= -BIG for r in rows)
    return {"verdict": by_count(ok, n, rev == 0), "n": n, "ok": ok, "reversed": rev, "need": most(n), "threshold": BIG, "models": rows}


def recovery(table: dict) -> dict:
    """D6: başka dilde bozulan benzer kural sonda kısmen geri geliyor mu? Bozulan (en kötü anda ≥ 10 puan) grupların çoğunda en kötü an − son ≥ 3 puan."""
    g = [x for x in groups(table, "dil:benzer") if x["at_peak"] >= BIG]
    n, ok = len(g), sum(x["at_peak"] - x["at_end"] >= SMALL for x in g)
    return {"verdict": by_count(ok, n), "n": n, "ok": ok, "need": most(n), "threshold": SMALL,
            "cells": [{"cell": f"{x['model']}|{x['task']}→{x['rule']}", "at_peak": x["at_peak"], "at_end": x["at_end"], "back": x["at_peak"] - x["at_end"]} for x in g]}


def unrelated(table: dict) -> dict:
    """D7: başka dilin ilgisiz kuralı az mı oynuyor? Gözün en kötü andaki ortalamasının üst sınırı 10 puanın altındaysa doğrulandı; ortalama 10 ve üstüyse doğrulanmadı."""
    q = next((x for x in table.get("quadrants", []) if x["kind"] == "dil:ilgisiz"), None)
    v = ((q or {}).get("at_peak") or {}).get("by_cell")
    if not q or not v or q["n"] < MIN_N or v.get("hi") is None:
        return {"verdict": NONE, "n": (q or {}).get("n", 0)}
    return {"verdict": YES if v["hi"] < BIG else NO if v["mean"] >= BIG else MIXED, "n": q["n"], "n_cells": q["n_cells"], "damaged": q["damaged"], "mean": v["mean"], "lo": v["lo"], "hi": v["hi"], "threshold": BIG}


def forecast(locked: dict | None, source: str) -> dict:
    """D8: bir öngörü kaynağının silinme anındaki hatası, modele bakmayan ortalamanın ("öncelik") hatasından küçük mü? Fark = öncelik hatası − öngörü hatası; hücre-küme aralığı."""
    w = (((locked or {}).get(source) or {}).get("erase") or {}).get("wrong")
    v = ((w or {}).get("vs_prior") or {}).get("by_cell")
    if not w or not v or v.get("lo") is None:
        return {"verdict": NONE, "source": source}
    return {"verdict": HELD if v["lo"] > 0 else FAILED if v["hi"] < 0 else UNCLEAR, "source": source, "n": locked[source].get("n"), "n_cells": locked[source].get("n_cells"),
            "mae_forecast": w["mae_forecast"], "mae_prior": w["mae_prior"], "mae_nochange": w.get("mae_nochange"), "diff": v["diff"], "lo": v["lo"], "hi": v["hi"]}


def bench(path: Path) -> dict:
    """Ana sınama takımı (model × görev başına): B1 korumasız düzeltme kardeşlere yayılıyor mu; B2 koruma, koruduğu biçimi tutuyor mu; B3 koruma yerel mi (taşma, kendi etkisinin altında mı)?"""
    if not path.is_file():
        return {"cells": []}
    with path.open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    out = []
    for key in sorted({(r["model"], r["task"]) for r in rows}):
        c = {r["contrast"]: {k: float(r[k]) if r[k] not in ("", None) else None for k in ("estimate", "lo", "hi")} | {"seeds": int(r["seeds"])} for r in rows if (r["model"], r["task"]) == key}
        s, o, p = c.get("spread"), c.get("own"), c.get("spill")
        b1 = NONE if not s or s["lo"] is None else YES if s["estimate"] >= SPREAD_MIN and s["lo"] >= SPREAD_LO else NO
        b2 = NONE if not o or o["lo"] is None else YES if o["lo"] > 0 else NO
        b3 = NONE if not o or not p or o["lo"] is None or p["hi"] is None else YES if p["hi"] < o["lo"] else NO
        out.append({"model": key[0], "task": key[1], "B1": b1, "B2": b2, "B3": b3, "spread": s, "own": o, "spill": p})
    return {"cells": out}


def planned(root: Path, table: dict, plan: Path = PLAN) -> list[dict]:
    """Ayar dosyasında planlanan her doz hücresinin durumu: tabloda mı; değilse neden (kayıt yok, koşamadı, yalnız öngörü, giriş koşulu ya da silinme anı); eksik paneller.

    Ön kayıt "girmeyen hücre adıyla yazılır" der; bu liste o sözün karşılığıdır. Ayar dosyası yoksa boş liste döner.
    """
    if not plan.is_file():
        return []
    gone = read(root / "_kosamadi.json") or {}
    have = {(c["model"], c["task"]): {g["rule"] for g in c["groups"]} for c in table.get("cells", [])}
    out = []
    for row in tomllib.loads(plan.read_text(encoding="utf-8")).get("doz", {}).get("hucreler", []):
        q = [x.strip() for x in row.split("|")] + ["", "", "", ""]
        model, task, panels, yon, spec = q[0].split("/")[-1], q[1], [x.strip() for x in q[2].split(",") if x.strip()], q[3] or "ters", q[4]
        if spec:
            continue  # başka tarifli (denetim) hücreler ayrı klasördedir ve bu tabloya girmez
        f = root / "dose" / f"{model}_{task}_{yon}.json"
        note = next((v.get("neden", "") for k, v in gone.items() if k.endswith(f"/dose/{f.name}")), None)
        if (model, task) in have:
            status = "tabloda"
        elif not f.is_file():
            status = f"koşamadı ({note})" if note is not None else "kayıt yok"
        else:
            stages = [str(s.get("evre")) for s in (read(f) or {}).get("stages", [])]
            status = "tabloda yok: giriş koşulu geçilmedi (özgün J < 0,5), silinme anına varılmadı ya da tohumlar eksik" if any(s in ("yol", "hepsi") for s in stages) else "yalnız öngörü (düzeltme koşmadı)"
        out.append({"cell": f"{model}|{task}", "status": status, "missing_panels": [x for x in panels if x not in have.get((model, task), set())] if (model, task) in have else []})
    return out


def decide(root: Path, plan: Path = PLAN) -> dict:
    """Bütün hipotezlerin hükmü, ön kayıttaki kurallarla."""
    table = read(root / "dose" / "k9_tablo.json") or {}
    locked = read(root / "dose" / "kilitli_sinama.json")
    D = {"D1": siblings(table), "D2": cross_language(table), "D3": contrast_rule(table, "tür-içi", BIG, MIN_PRIMARY), "D4": contrast_rule(table, "dil", SMALL, MIN_PRIMARY),
         "D5": direction(table), "D6": recovery(table), "D7": unrelated(table), "D8a": forecast(locked, "prova@0.75"), "D8b": forecast(locked, "lora1@0.5"),
         "D9": cross_language(table, HARMONY, with_interval=False)}
    return {"root": str(root), "have": {"k9_tablo": bool(table), "kilitli_sinama": bool(locked), "karsitlik": (root / "karsitlik.csv").is_file()},
            "models": table.get("models", []), "n_cells": table.get("n_cells", 0), "hypotheses": D, "bench": bench(root / "karsitlik.csv"), "plan": planned(root, table, plan),
            "constants": {"BIG": BIG, "SMALL": SMALL, "MIN_N": MIN_N, "MIN_PRIMARY": MIN_PRIMARY, "SPREAD_MIN": SPREAD_MIN, "SPREAD_LO": SPREAD_LO}}


NAMES = {"D1": "Düzeltme aynı kuralın öbür biçimlerine taşınıyor", "D2": "Sayı uyumu bir dilde düzeltilince öbür dilin sayı kuralı bozuluyor",
         "D3": "Kuralın türü, dil sabitken (aynı öbür dilin iki kuralından aynı türde olanı daha çok bozuluyor)", "D4": "Dil, kuralın türü sabitken (aynı dilin başka kuralı, başka dilin ilgisiz kuralından çok bozuluyor)",
         "D5": "Sızma yönlü: İngilizce → İspanyolca, ters yönden güçlü", "D6": "Başka dilde bozulan benzer kural sonda kısmen geri geliyor", "D7": "Başka dilin ilgisiz kuralı az oynuyor",
         "D8a": "Kısa prova, silinme anını modele bakmayan ortalamadan iyi öngörüyor (ikincil)", "D8b": "Anında ön izleme, silinme anını modele bakmayan ortalamadan iyi öngörüyor (ikincil)",
         "D9": "Ünlü uyumu bir dilde düzeltilince öbür dilin ünlü uyumu bozuluyor"}


def f(x, d: int = 1) -> str:
    return "–" if x is None else f"{x:.{d}f}".replace(".", ",").replace("-", "−")


def line(key: str, h: dict) -> str:
    """Bir hipotezin tablo satırı: hüküm ve kuralın baktığı sayılar."""
    iv = h.get("interval")
    span = f"; fark {f(iv['diff'])} [{f(iv['lo'])}; {f(iv['hi'])}] ({iv['n_cells']} hücre)" if iv else ""
    if key.startswith("D8"):
        what = "kayıt yok" if h["verdict"] == NONE else f"öngörü hatası {f(h['mae_forecast'])}, öncelik hatası {f(h['mae_prior'])}; fark {f(h['diff'])} [{f(h['lo'])}; {f(h['hi'])}] ({h['n_cells']} hücre, {h['n']} grup)"
    elif key == "D7":
        what = "göz boş" if h["verdict"] == NONE else f"ortalama {f(h['mean'])} [{f(h['lo'])}; {f(h['hi'])}]; en az {f(BIG, 0)} puan bozulan grup: {h['damaged']} / {h['n']}"
    elif key == "D5":
        what = f"farkı en az {f(BIG, 0)} puan olan model: {h['ok']} / {h['n']} (gereken en az {h['need']}); ters yönde en az {f(BIG, 0)} puan: {h['reversed']}"
    else:
        need_n = h.get("min_n", MIN_N)
        few_cells = f"; hüküm için en az {need_n} hücre gerekir" if h["verdict"] == NONE and need_n > h["n"] > 0 else ""
        what = f"eşiği ({f(h['threshold'], 0)} puan) geçen hücre: {h['ok']} / {h['n']} (gereken en az {h['need']}){span}{few_cells}"
    return f"| {key} | {NAMES[key]} | **{h['verdict']}** | {what} |"


def markdown(K: dict) -> str:
    L = ["# Ön kayıttaki hipotezlerin kararları", "",
         f"Betik: `analysis/on_kayit_karar.py`. Kök: `{K['root']}`. Kurallar `preregistration/on_kayit.md` içinde, sonuçlardan önce yazıldı; bu sayfa onları tablolara uygular ve hükmü yazar. "
         "Birim: yanlış oranındaki artış (yüzde puanı); durak: en kötü an. Aralıklar hücre-küme özyüklemesidir (yüzde 95).", "",
         f"Tablodaki modeller: {', '.join(K['models']) or '–'}; hücre sayısı: {K['n_cells']}.", "",
         "| # | Hipotez | Hüküm | Kuralın baktığı sayılar |", "|---|---|---|---|"]
    L += [line(k, h) for k, h in K["hypotheses"].items()]
    for k in ("D3", "D4"):
        h = K["hypotheses"][k]
        if h.get("interval_j"):
            j = h["interval_j"]
            L += ["", f"{k}, ikinci birim (J kaybı): fark {f(j['diff'], 2)} [{f(j['lo'], 2)}; {f(j['hi'], 2)}]; iki birim: **{h['units_agree']}**."]
    for k in ("D1", "D2", "D3", "D4", "D6", "D9"):
        h = K["hypotheses"][k]
        if h.get("cells"):
            vals = "; ".join(f"{x['cell']}: {f(x.get('diff', x.get('back', x.get('at_peak'))))}" for x in h["cells"])
            L += ["", f"{k}, hücre hücre ({'fark' if k in ('D3', 'D4') else 'geri gelen' if k == 'D6' else 'en kötü an'}): {vals}."]
    if K["hypotheses"]["D5"].get("models"):
        L += ["", "D5, model model (İngilizce → İspanyolca; İspanyolca → İngilizce; fark): " + "; ".join(f"{r['model']}: {f(r['en_to_es'])}; {f(r['es_to_en'])}; {f(r['diff'])}" for r in K["hypotheses"]["D5"]["models"]) + "."]
        L += ["D5, ikinci birim (J kaybı; yalnız bilgi, hükme girmez): " + "; ".join(f"{r['model']}: {f(r['j_en_to_es'], 2)}; {f(r['j_es_to_en'], 2)}" for r in K["hypotheses"]["D5"]["models"]) + "."]
    L += ["", "## Ana sınama takımı", ""]
    if K["bench"]["cells"]:
        L += ["| Model | Görev | B1 yayılma | B2 koruma kendi biçimini tutuyor | B3 koruma yerel | Yayılma | Kendi etkisi | Taşma |", "|---|---|---|---|---|---|---|---|"]
        show = lambda c: "–" if not c or c["estimate"] is None else f"{f(c['estimate'], 2)} [{f(c['lo'], 2)}; {f(c['hi'], 2)}] ({c['seeds']} tohum)"
        L += [f"| {c['model']} | {c['task']} | **{c['B1']}** | **{c['B2']}** | **{c['B3']}** | {show(c['spread'])} | {show(c['own'])} | {show(c['spill'])} |" for c in K["bench"]["cells"]]
    else:
        L.append("Takımın karşıtlık tablosu yok: hükümler **ölçülemedi**.")
    if K.get("plan"):
        inside = sum(c["status"] == "tabloda" for c in K["plan"])
        L += ["", "## Planlanan hücreler", "", f"Ayar dosyasında planlanan doz hücresi: {len(K['plan'])}; tabloya giren: {inside}.", "", "| Hücre | Durum | Tabloda olmayan paneller (kurulamadı ya da üye değil) |", "|---|---|---|"]
        L += [f"| {c['cell']} | {c['status']} | {', '.join(c['missing_panels']) or '–'} |" for c in K["plan"]]
    missing = [k for k, v in K["have"].items() if not v]
    if missing:
        L += ["", "Eksik tablolar: " + ", ".join(missing) + ". Bunlara dayanan hükümler \"ölçülemedi\" diye yazıldı."]
    return "\n".join(L) + "\n"


def main(root: Path) -> None:
    K = decide(root)
    (root / "karar.json").write_text(json.dumps(K, ensure_ascii=False, indent=1), encoding="utf-8")
    md = markdown(K)
    (root / "karar.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "results/bench-confirm"))
