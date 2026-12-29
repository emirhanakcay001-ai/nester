"""Aracın sınamasının BAĞIMSIZ yeniden hesabı: hükümlerin dayandığı sayılar, ham puanlardan ayrı bir kodla.

  python analysis/arac_capraz.py results/arac-sinama --yaz        →  capraz_denetim.json, capraz_denetim.md  (tek sayı farklıysa çıkış kodu 1)

Neden: bütün hükümler tek bir betikten (``analysis/arac_karar.py``) ve aracın kayda yazdığı grup özetlerinden geçiyor. Bu betik ikisinden de hiçbir şey kullanmaz:

  doğru cevaplar   her modelin kelime bölücüsüyle görevler yeniden kurulur (kör tohum kayıttadır); görev özeti kayıttakiyle aynı olmalıdır
  yanlış oranı     ham puan dosyasından (``.npz``) cümle cümle sayılır; kayıttaki özetlere bakılmaz
  modelin bildiği  yoklama puanlarından yeniden bulunur ve kararın baktığı kurallarla karşılaştırılır (puanı saklanmayan kural, kayıtta "bilinmeyen" yazılı olmalıdır)
  öncelik          öngörücünün tablosundan, burada yazılmış bir ortalamayla
  hüküm sayıları   önce hücre, sonra model ailesi ortalaması ve t aralığı; pandas ile

Kayıttan alınan: öngörülerin kendisi (düzeltmeden önce yazıldılar), korunan kuralların listesi, enerji sayaçları. Model ağırlığı gerekmez; kelime bölücü gerekir
(``modeller/`` arşivi ya da Hugging Face önbelleği). Hüküm kurallarının metni karşılaştırılmaz: karşılaştırılan, kuralların baktığı sayılardır.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from nester.bench.tasks import load_task  # noqa: E402 — yalnız kelime üreteci: ölçüm ve özet kodu kullanılmaz

RULES = {"tr_harmony": ("uyum", "tr"), "hu_harmony": ("uyum", "hu"), "fi_harmony": ("uyum", "fi"), "en_number": ("sayı", "en"), "es_number": ("sayı", "es"), "es_gender": ("cinsiyet", "es")}
RELATIVES = ("SmolLM3", "Qwen3.5", "AMD-OLMo")
PAY = 1e-6  # izin verilen fark (öngörüler kayda üç basamakla yazıldığı için karşılaştırılan iki taraf da aynı yuvarlanmış sayıyı okur)


def tokenizer(model: str) -> Callable[[str], list[int]]:
    """Modelin kelime bölücüsü: önce proje arşivinden, yoksa önbellekten."""
    from transformers import AutoTokenizer

    yer = ROOT / "modeller" / model
    t = AutoTokenizer.from_pretrained(str(yer) if (yer / "config.json").is_file() else model)
    return lambda s: t(s, add_special_tokens=False).input_ids


def halves(y: np.ndarray) -> np.ndarray:
    """Gerçek kelime listesinin sınamaya ayrılan yarısı: her sınıfın ikinci, dördüncü, … kelimesi."""
    m = np.zeros(len(y), bool)
    for c in (0, 1):
        m[np.flatnonzero(y == c)[1::2]] = True
    return m


KURULAN: dict[tuple, object] = {}  # (model, tohum, kural) → izlenen görev; aynı modelin bütün düzeltmelerinde aynıdır, bir kez kurulur


def watched(model: str, seed: str, rule: str, enc):
    """Düzeltilmeyen bir kuralın görevi; bu kelime bölücüyle kurulamıyorsa None."""
    k = (model, seed, rule)
    if k not in KURULAN:
        try:
            KURULAN[k] = load_task(rule, seed, n_cal=8, n_guard=64, n_val=96, n_test=200, enc=enc)
        except (ValueError, RuntimeError):
            KURULAN[k] = None
    return KURULAN[k]


def answers(r: dict, enc) -> tuple[dict[str, np.ndarray], dict[str, np.ndarray]]:
    """(grup → sınama cümlelerinin doğru cevabı, başka kural → yoklama cümlelerinin doğru cevabı); görevler kör tohumla yeniden kurulur."""
    i = r["istek"]
    own = load_task(i["kural"], i["kelime"], n_test=200, enc=enc)
    k = [f.name for f in own.forms].index(i["bicim"])
    own.forms = (own.forms[k], *own.forms[:k], *own.forms[k + 1:])
    if own.digest() != r["gorev_ozeti"]:
        raise SystemExit(f"{r['model']} · {i['kural']}: görev yeniden kurulamadı (özet kayıttakinden farklı)")
    Y, probe = {"kardes": own.test.y, "havuz": own.test.y}, {}
    tasks = {"": own}
    for rule in RULES:
        t = watched(r["model"], i["kelime"], rule, enc) if rule != i["kural"] else None
        if t is not None:
            tasks[rule] = t
            Y[f"dil:{rule}"], probe[rule] = tasks[rule].test.y, tasks[rule].val.y
    for rule, t in tasks.items():
        if "regular" in t.extra:
            y = np.asarray(t.extra["regular"].y).astype(int)
            Y["gercek" + (f":{rule}" if rule else "")] = y[halves(y)]
    return {n: np.asarray(y).astype(bool) for n, y in Y.items()}, probe


def discrimination(S: np.ndarray, B: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Biçim başına J: eşik, özgün puanların iki sınıf ortalamasının ortası."""
    t = 0.5 * (B[y].mean(0) + B[~y].mean(0))
    return (S[y] > t).mean(0) - (S[~y] > t).mean(0)


def wrong(S: np.ndarray, y: np.ndarray) -> float:
    return 100.0 * float(np.mean((S > 0) != y.reshape(-1, 1)))


def group_type(group: str, edited: str) -> str:
    """Tablodaki tür adı: aynı kural mı, benzer kural mı, aynı dil mi, gerçek kelime mi?"""
    if ":" not in group:
        return group
    head, rule = group.split(":")
    (ka, da), (kb, db) = RULES[edited], RULES[rule]
    return ("ayni-dil" if da == db else "dil") + ("-gercek" if head == "gercek" else "") + (":benzer" if ka == kb else ":ilgisiz")


def prior(table: pd.DataFrame, direction: str, kind: str) -> float:
    d = table[(table.yon == direction) & (table.tarif == "yalin")]
    same = d[d.tur == kind]
    return round(float((same if len(same) else d).son.mean()), 3)  # kayda da üç basamakla yazılır


def rows(folder: Path, encoder=tokenizer) -> tuple[pd.DataFrame, pd.DataFrame, list[str]]:
    """(grup satırları, hücre satırları, tutarsızlıklar). Modeller yan yana işlenir: birinin görevleri ötekini ilgilendirmez."""
    models: dict[str, list[Path]] = {}
    for p in sorted(folder.glob("*_t*.json")):
        models.setdefault(json.loads(p.read_text(encoding="utf-8")).get("model", ""), []).append(p)
    if encoder is tokenizer and len(models) > 1:
        with ProcessPoolExecutor(min(8, len(models))) as ex:
            parts = list(ex.map(model_rows, models.values()))
    else:
        parts = [model_rows(v, encoder) for v in models.values()]
    return pd.DataFrame([x for g, _, _ in parts for x in g]), pd.DataFrame([x for _, c, _ in parts for x in c]), [x for _, _, t in parts for x in t]


def model_rows(paths: list[Path], encoder=tokenizer) -> tuple[list[dict], list[dict], list[str]]:
    """Tek modelin kayıtları."""
    z = np.load(ROOT / "nester" / "arac" / "ongoru_tablosu.npz")
    table = pd.DataFrame({k: z[k] for k in ("yon", "tarif", "tur", "son")})
    G, C, trouble, enc = [], [], [], {}
    for p in paths:
        r = json.loads(p.read_text(encoding="utf-8"))
        if "yalin" not in r or "sonuc" not in r:
            continue
        i, m = r["istek"], r["model"]
        enc.setdefault(m, encoder(m))
        Y, probe = answers(r, enc[m])
        Z = np.load(p.with_suffix(".npz"))
        kept = {k for k in probe if f"yoklama|dil:{k}" in Z.files}  # araç, modelin bilmediği kuralın puanını saklamaz; o kurallar kayıtta adıyla yazılıdır
        known = {k for k in kept if discrimination(Z[f"yoklama|dil:{k}"], Z[f"yoklama|dil:{k}"], np.asarray(probe[k]).astype(bool)).mean() >= 0.5}
        if known != set(r["karar"]["risk"]) or set(probe) - kept != set(r["karar"]["bilinmeyen"]):
            trouble.append(f"{p.stem}: modelin bildiği kurallar farklı ({sorted((known ^ set(r['karar']['risk'])) | ((set(probe) - kept) ^ set(r['karar']['bilinmeyen'])))})")
        cell = f"{i['kural']}|{i['bicim']}|{i['yon']}|{i['kapsam']}"
        y = Y["kardes"]
        one = lambda part: Z[f"{part}|kardes"][:, :1]  # noqa: B023, E731 — düzeltilen biçim
        before, tool, plain = (wrong(one(x), y) for x in ("base", "son", "yalin"))
        j = float(discrimination(one("base"), one("base"), y)[0])
        ok = j >= 0.5 if i["yon"] == "ters" else j >= 0.2 and before >= 5
        C.append({"model": m, "hucre": cell, "yon": i["yon"], "kapsam": i["kapsam"], "once": before, "arac": tool, "yalin": plain, "gecerli": ok, "koruma": bool(r["karar"]["korunan"]), "enerji": energy(r)})
        for g in ["kardes", "havuz", "gercek"] + [f"{h}:{k}" for k in sorted(known) for h in ("dil", "gercek")]:
            if f"base|{g}" not in Z.files:
                continue
            b, a, u = (Z[f"{x}|{g}"][:, 1:] if g == "kardes" else Z[f"{x}|{g}"] for x in ("base", "son", "yalin"))
            f, f0 = (r["ongoru"][x]["gruplar"][g]["son"] for x in ("prova", "sifir"))
            G.append({"model": m, "hucre": cell, "yon": i["yon"], "kapsam": i["kapsam"], "grup": g, "baska": ":" in g, "korunan": g.partition(":")[2] in r["karar"]["korunan"], "gecerli": ok, "yalin": wrong(u, Y[g]) - wrong(b, Y[g]), "arac": wrong(a, Y[g]) - wrong(b, Y[g]),
                      "prova": f["deger"], "sifir": f0["deger"], "oncelik": prior(table, i["yon"], group_type(g, i["kural"])), **{k: f[k] for k in ("alt80", "ust80", "alt95", "ust95")}})
    return G, C, trouble


def energy(r: dict) -> tuple[float, float] | None:
    """(sıfır adımın payı, provanın payı): yalın düzeltmenin eğitimi, hazırlığı ve sınama ölçümüne oranla."""
    e = r["enerji"]["evreler"]
    if "yalin_egitim" not in e or not r["enerji"]["tek_basina"] or any(v["joule"] is None for v in e.values()):
        return None
    s = lambda names: sum(e[n]["joule"] for n in names.split())  # noqa: E731
    full = s("yalin_metin_hazirlik yalin_egitim sinama_ozgun yalin_sinama")
    return s("yoklama_ozgun hesap_sifir") / full, s("yoklama_ozgun hesap_sifir metin_hazirlik prova_egitim prova_olcum hesap_prova") / full


def family_means(d: pd.DataFrame, value: str) -> pd.Series:
    """Önce hücre içinde, sonra aile içinde ortalama. Hücre, bir modeldeki bir düzeltmedir: aynı aile sayılan iki modelin aynı adlı düzeltmeleri ayrı hücrelerdir."""
    return d.groupby(["aile", "model", "hucre"])[value].mean().groupby("aile").mean()


def interval(x: pd.Series) -> list[float]:
    """Ortalama ve yüzde 95 t aralığı."""
    n = len(x)
    if n < 2:
        return [float(x.mean()) if n else float("nan"), float("nan"), float("nan")]
    h = float(stats.t.isf(0.025, n - 1) * x.sem())
    return [float(x.mean()), float(x.mean()) - h, float(x.mean()) + h]


def recompute(G: pd.DataFrame, C: pd.DataFrame, family: Callable[[str], str]) -> dict[str, float | list[float]]:
    """Hüküm kurallarının baktığı bütün sayılar. ``family``: model → aile."""
    G, C = (d[d.gecerli].assign(aile=lambda x: x.model.map(family)) for d in (G, C))
    out: dict[str, float | list[float]] = {}
    rev = G[(G.yon == "ters") & (G.kapsam == "kural")]
    for name, level in (("A1", "prova"), ("A2", "sifir")):
        e, p = (rev[level] - rev.yalin).abs(), (rev.oncelik - rev.yalin).abs()
        d = rev.assign(kazanc=p - e, hata=e, oncelikhata=p, degismez=rev.yalin.abs())
        out |= {f"{name}.fark": interval(family_means(d, "kazanc")), f"{name}.hata": float(family_means(d, "hata").mean()), f"{name}.oncelik_hatasi": float(family_means(d, "oncelikhata").mean()), f"{name}.degismez_hatasi": float(family_means(d, "degismez").mean())}
    for a, w in (("80", "kapsama80"), ("95", "kapsama95")):
        out[f"A3.{w}"] = float(family_means(rev.assign(ic=((rev.yalin >= rev[f"alt{a}"] - 1e-6) & (rev.yalin <= rev[f"ust{a}"] + 1e-6)).astype(float)), "ic").mean())
    rep, crep = G[G.yon == "onar"], C[C.yon == "onar"]
    out["A4.yayilma"] = interval(family_means(rep[rep.grup == "kardes"].assign(iyi=lambda x: -x.arac), "iyi"))
    out["A4.onarilan_pay"] = float(family_means(crep.assign(tut=(crep.arac <= np.maximum(10.0, crep.once / 5)).astype(float)), "tut").mean())
    held = G[(G.yon == "ters") & G.korunan]
    out |= {"A5.azalma": interval(family_means(held.assign(f=held.yalin - held.arac), "f")), "A5.yalin_zarar": float(family_means(held, "yalin").mean()), "A5.arac_zarar": float(family_means(held, "arac").mean()),
            "A5.duzeltme_yapildi": float((C[(C.yon == "ters") & C.koruma].arac >= 80).mean())}
    oth = rep[rep.baska]
    out["A6.zararli_pay"] = float(family_means(oth.assign(z=(oth.arac >= 5).astype(float)), "z").mean())
    out["A6.ortalama"] = interval(family_means(oth, "arac"))
    nar = G[(G.yon == "ters") & (G.kapsam == "bicim") & ~G.baska]
    out |= {"A8.azalma": interval(family_means(nar.assign(f=nar.yalin - nar.arac), "f")), "A8.yalin_yayilma": float(family_means(nar, "yalin").mean()), "A8.arac_yayilma": float(family_means(nar, "arac").mean()),
            "A8.duzeltme_yapildi": float((C[(C.yon == "ters") & (C.kapsam == "bicim")].arac >= 80).mean())}
    en = C[C.enerji.notna()]
    if len(en):
        x = en.assign(s0=en.enerji.str[0], pr=en.enerji.str[1]).groupby("aile")[["s0", "pr"]].mean()
        out |= {"A7.sifir_orani": interval(x.s0), "A7.prova_orani": interval(x.pr)}
    return out


def compare(mine: dict, h: dict) -> list[tuple[str, float, float]]:
    """Karar betiğinin yazdığı sayılarla karşılaştırır: (ad, burada, orada) yalnız farklı olanlar. Ölçülemeyen hipotez atlanır."""
    bad = []
    for name, v in mine.items():
        hyp, key = name.split(".")
        if h.get(hyp, {}).get("hukum") in (None, "ölçülemedi") or key not in h[hyp]:
            continue
        a, b = np.atleast_1d(np.asarray(v, float)), np.atleast_1d(np.asarray(h[hyp][key], float))
        if a.shape != b.shape or not np.allclose(a, b, atol=PAY, rtol=0, equal_nan=True):
            bad += [(name, float(x), float(y)) for x, y in zip(a, b) if not np.isclose(x, y, atol=PAY, rtol=0, equal_nan=True)]
    return bad


def main(argv: list[str] | None = None, encoder=tokenizer) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kok", type=Path)
    ap.add_argument("--yaz", action="store_true")
    a = ap.parse_args(argv)
    G, C, trouble = rows(a.kok, encoder)
    short = lambda m: m.rstrip("/").split("/")[-1]  # noqa: E731 — her aileden tek model vardır: model adı aileyi belirler
    H = json.loads((a.kok / "karar.json").read_text(encoding="utf-8"))
    near = lambda m: short(m).startswith(RELATIVES)  # noqa: E731
    counts = (("ana sayım", H, G, C, short), ("HPLT tek aile", H.get("duyarlilik_hplt_tek_aile"), G, C, lambda m: "HPLT" if short(m).startswith("hplt") else short(m)),
              ("akrabası olan aileler çıkarılınca", H.get("duyarlilik_akrabasiz"), G[~G.model.map(near)], C[~C.model.map(near)], short))
    L, out, n = [], {}, 0
    for name, h, g, c, fam in counts:
        if not h or not len(c):
            continue
        mine = recompute(g, c, fam)
        bad = compare(mine, h)
        k = sum(np.size(v) for x, v in mine.items() if h.get(x.split(".")[0], {}).get("hukum") not in (None, "ölçülemedi"))
        n += k
        out[name] = {"sayi": int(k), "farkli": bad, "degerler": mine}
        L.append(f"| {name} | {k} | {len(bad)} |")
    wrongs = sum(len(v["farkli"]) for v in out.values()) + len(trouble)
    M = ["# Aracın sınaması: bağımsız yeniden hesap", "", "Betik: `analysis/arac_capraz.py`. Hüküm betiğinden ve aracın yazdığı özetlerden hiçbir şey kullanmaz: doğru cevaplar kör tohumla yeniden üretildi, yanlışlar ham puanlardan sayıldı.", "",
         f"Okunan: {len(C)} düzeltme, {len(G)} grup, {C.model.nunique()} model.", "", "| Sayım | Karşılaştırılan sayı | Farklı |", "|---|---|---|", *L, "",
         f"**Sonuç: {'karşılaştırılacak sayı yok (hiçbir hüküm verilmemiş)' if not n else 'iki kod her sayıda aynı sonucu verdi' if not wrongs else str(wrongs) + ' fark var'}** ({n} sayı; izin verilen fark {PAY:g})."]
    M += [f"- {t}" for t in trouble] + [f"- {k}: {x}: burada {p:.6f}, hüküm sayfasında {q:.6f}" for k, v in out.items() for x, p, q in v["farkli"]]
    text = "\n".join(M) + "\n"
    print(text)
    if a.yaz:
        (a.kok / "capraz_denetim.md").write_text(text, encoding="utf-8")
        (a.kok / "capraz_denetim.json").write_text(json.dumps(out | {"tutarsizlik": trouble}, ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if wrongs or not n else 0


if __name__ == "__main__":
    sys.exit(main())
