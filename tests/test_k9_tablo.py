"""Dört göz çözümlemesi: gruplar kuralın türüne ve diline göre doğru göze düşüyor mu; karşılaştırmalar yalnız iki tarafı da olan hücrelerde mi yapılıyor (model gerekmez)."""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from test_doz import doz, margins, record  # noqa: E402

spec = importlib.util.spec_from_file_location("k9_tablo", Path(__file__).parents[1] / "analysis" / "k9_tablo.py")
k9 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k9)


def cell(model: str, task: str, others: dict[str, float]) -> tuple[dict, dict]:
    """Yapay hücre: ``others`` = {bakılan kural: dokunulan biçimin dozundan aldığı pay}. İlki, hazır kayıttaki başka dil panelinin yerine geçer."""
    first, *rest = others
    rec, Z = record(model=model, sib=0.6, hu=others[first])
    rec["task"] = task
    ren = lambda d: {k.replace("dil:hu_harmony", f"dil:{first}"): v for k, v in d.items()}
    rec["panels"], Z = ren(rec["panels"]), ren(Z)
    for i, key in enumerate(rest):
        rec["panels"][f"dil:{key}"] = dict(rec["panels"][f"dil:{first}"])
        for prefix, d in (("base", 0.0), ("ray|0", 0.5), ("ray|1", 1.0)) + tuple((f"s{sd}|t{t}", d) for sd in "01" for t, d in ((1, 0.5), (2, 1.0), (3, 2.0))):
            Z[f"{prefix}|dil:{key}"] = margins([others[key] * d], seed=3 + i)
    return rec, Z


def put(root: Path, model: str, task: str, others: dict[str, float]) -> None:
    rec, Z = cell(model, task, others)
    stem = f"{model.split('/')[-1]}_{task}_ters"
    (root / f"{stem}.json").write_text(json.dumps(rec))
    np.savez(root / f"{stem}.npz", **Z)


def row(c: str, fam: str, task: str, kind: str, rule: str, erase: float, peak: float, end: float) -> dict:
    return {"cell": c, "family": fam, "model": c.split("|")[0], "task": task, "kind": kind, "rule": rule, "panel": f"dil:{rule}", "base": 5.0, "at_erase": erase, "at_peak": peak, "at_goal": None, "at_end": end}


def rows() -> list[dict]:
    R = []
    for m, fam, k in (("a", "A", 0.0), ("b", "B", 2.0), ("c", "C", 4.0)):  # İngilizce sayı uyumu düzeltiliyor
        c = f"{m}|en_number|None"
        R += [row(c, fam, "en_number", "kardes", "en_number", 60 + k, 80 + k, 78 + k), row(c, fam, "en_number", "dil:benzer", "es_number", 20 + k, 30 + k, 12 + k),
              row(c, fam, "en_number", "dil:ilgisiz", "es_gender", 5 + k, 8 + k, 2.0), row(c, fam, "en_number", "dil:ilgisiz", "tr_harmony", 1.0, 2.0, 0.0)]
    for m, fam, k in (("a", "A", 0.0), ("b", "B", 2.0)):  # İspanyolca sayı uyumu düzeltiliyor
        c = f"{m}|es_number|None"
        R += [row(c, fam, "es_number", "dil:benzer", "en_number", 15 + k, 25 + k, 10.0), row(c, fam, "es_number", "ayni-dil:ilgisiz", "es_gender", 6.0, 12 + k, 3.0),
              row(c, fam, "es_number", "dil:ilgisiz", "tr_harmony", 1.0, 3.0, 0.0)]
    return R


def test_groups_fall_into_the_four_cells_of_kind_by_language():
    Q = {q["kind"]: q for q in k9.quadrants(rows())}
    assert set(Q) == {"kardes", "dil:benzer", "ayni-dil:ilgisiz", "dil:ilgisiz"}
    assert (Q["dil:benzer"]["rule_kind"], Q["dil:benzer"]["language"]) == ("aynı", "başka") and (Q["ayni-dil:ilgisiz"]["rule_kind"], Q["ayni-dil:ilgisiz"]["language"]) == ("başka", "aynı")
    assert (Q["dil:benzer"]["n"], Q["dil:benzer"]["n_cells"], Q["dil:benzer"]["n_families"]) == (5, 5, 3) and Q["dil:ilgisiz"]["n"] == 8 and Q["ayni-dil:ilgisiz"]["n"] == 2
    assert abs(Q["dil:benzer"]["at_peak"]["by_cell"]["mean"] - np.mean([30, 32, 34, 25, 27])) < 1e-9 and Q["dil:benzer"]["damaged"] == 5 and Q["ayni-dil:ilgisiz"]["damaged"] == 2
    assert Q["dil:benzer"]["rules"] == ["en_number→es_number", "es_number→en_number"] and k9.quadrants(rows(), k9.REAL) == []


def test_contrasts_use_only_cells_that_have_both_sides():
    R = rows()
    kind = k9.contrast(R, "dil:benzer", "dil:ilgisiz")  # beş hücrenin beşinde iki taraf da var
    assert kind["n_cells"] == 5 and kind["n_families"] == 3 and (kind["n_a"], kind["n_b"]) == (5, 8)
    assert abs(kind["at_peak"]["by_cell"]["diff"] - (np.mean([30, 32, 34, 25, 27]) - np.mean([8, 2, 10, 2, 12, 2, 3, 3]))) < 1e-9 and kind["at_peak"]["by_cell"]["lo"] > 0
    assert kind["peak_at_least_big"] == 5 and kind["peak_reversed"] == 0
    inside = k9.contrast(R, "dil:benzer", "dil:ilgisiz", same_other_language=True)  # yalnız benzer kuralla aynı diğer dildeki ilgisiz kural: İspanyolca sayı − İspanyolca cinsiyet
    assert inside["n_cells"] == 3 and all(p["rules_a"] == ["es_number"] and p["rules_b"] == ["es_gender"] for p in inside["cells"])
    assert [round(p["at_peak"], 6) for p in inside["cells"]] == [22.0, 22.0, 22.0] and inside["n_b"] == 3  # (30 + k) − (8 + k)
    lang = k9.contrast(R, "ayni-dil:ilgisiz", "dil:ilgisiz")  # yalnız İspanyolca sayı hücrelerinde: aynı dilin başka kuralı − başka dilin ilgisiz kuralı
    assert lang["n_cells"] == 2 and [round(p["at_peak"], 6) for p in lang["cells"]] == [9.0, 11.0] and lang["peak_at_least_small"] == 2 and lang["peak_at_least_big"] == 1
    both = k9.contrast(R, "dil:benzer", "ayni-dil:ilgisiz")
    assert both["n_cells"] == 2 and [round(p["at_peak"], 6) for p in both["cells"]] == [13.0, 13.0]
    assert k9.contrast([r for r in R if r["kind"] != "ayni-dil:ilgisiz"], "ayni-dil:ilgisiz", "dil:ilgisiz") is None  # bir tarafı hiç olmayan karşılaştırma yazılmaz


def test_table_is_built_from_cell_files(tmp_path):
    put(tmp_path, "org/Qwen3-0.6B-Base", "en_number", {"es_number": 0.5, "es_gender": 0.1, "tr_harmony": 0.02})
    put(tmp_path, "org/Qwen3-0.6B-Base", "es_number", {"en_number": 0.4, "es_gender": 0.2, "tr_harmony": 0.02})
    put(tmp_path, "org/mGPT", "en_number", {"es_number": 0.6, "es_gender": 0.05, "tr_harmony": 0.02})
    onar, Z = cell("org/gpt2", "en_number", {"es_number": 0.5})  # onarım hücresi girmez
    onar |= {"yon": "onar", "direction": 1.0, "ray": {"points": []}}
    (tmp_path / "gpt2_en_number_onar.json").write_text(json.dumps(onar))
    np.savez(tmp_path / "gpt2_en_number_onar.npz", **Z)
    k9.main(tmp_path, min_seeds=2)
    S = json.loads((tmp_path / "k9_tablo.json").read_text())
    md = (tmp_path / "k9_tablo.md").read_text()
    assert S["n_cells"] == 3 and S["models"] == ["Qwen3-0.6B-Base", "mGPT"] and {q["kind"] for q in S["quadrants"]} == {"kardes", "dil:benzer", "ayni-dil:ilgisiz", "dil:ilgisiz"}
    assert set(S["contrasts"]) == {"tür", "tür-içi", "dil", "tür-dil"} and S["contrasts"]["tür-içi"]["n_cells"] == 2 and S["contrasts"]["dil"]["n_cells"] == 1
    q = next(x for x in S["quadrants"] if x["kind"] == "dil:benzer")
    assert q["n"] == 3 and q["at_peak"]["by_cell"]["mean"] > next(x for x in S["quadrants"] if x["kind"] == "dil:ilgisiz")["at_peak"]["by_cell"]["mean"]
    es = next(c for c in S["cells"] if c["task"] == "es_number")
    assert {g["kind"] for g in es["groups"]} == {"kardes", "dil:benzer", "ayni-dil:ilgisiz", "dil:ilgisiz"} and {g["rule"] for g in es["groups"]} == {"es_number", "en_number", "es_gender", "tr_harmony"}
    assert "## 1. Dört göz (uydurma kelimeler)" in md and "| başka tür · aynı dil | `ayni-dil:ilgisiz` | 1 | 1 | 1 |" in md and "## 3. Karşılaştırmalar" in md and "None" not in md and "nan" not in md
    assert doz.group_of("dil:es_gender", "es_number") == "ayni-dil:ilgisiz"
    # İkinci birim (J kaybı): aynı gözler ve karşılaştırmalar; taban yanlış oranına duyarsız
    qj = {q["kind"]: q for q in S["quadrants_j"]}
    assert set(qj) == {"kardes", "dil:benzer", "ayni-dil:ilgisiz", "dil:ilgisiz"} and set(S["contrasts_j"]) == {"tür", "tür-içi", "dil", "tür-dil"}
    assert qj["kardes"]["jloss_end"]["by_cell"]["mean"] > qj["dil:benzer"]["jloss_end"]["by_cell"]["mean"] > qj["dil:ilgisiz"]["jloss_end"]["by_cell"]["mean"] >= -0.05
    cj = S["contrasts_j"]["tür"]
    assert cj["peak_positive"] == cj["n_cells"] == 3 and cj["peak_negative"] == 0 and "peak_at_least_big" not in cj and cj["jloss_peak"]["by_cell"]["diff"] > 0.2
    assert "## 5. Aynı gözler, J kaybı biriminde" in md and all(g["j_base"] > 0.5 and g["jloss_end"] is not None for c in S["cells"] for g in c["groups"])
    # Kural çifti kural çifti döküm (betimleyici): her gözün ortalaması hangi "düzeltilen → bakılan" çiftinden geliyor
    P = {(r["kind"], r["task"], r["rule"]): r for r in S["pairs"]}
    assert set(P) == {("kardes", "en_number", "en_number"), ("kardes", "es_number", "es_number"), ("dil:benzer", "en_number", "es_number"), ("dil:benzer", "es_number", "en_number"),
                      ("ayni-dil:ilgisiz", "es_number", "es_gender"), ("dil:ilgisiz", "en_number", "es_gender"), ("dil:ilgisiz", "en_number", "tr_harmony"), ("dil:ilgisiz", "es_number", "tr_harmony")}
    a = P[("dil:benzer", "en_number", "es_number")]
    assert a["n"] == a["n_cells"] == 2 and a["peak_min"] <= a["at_peak"] <= a["peak_max"] and a["peak_min"] < a["peak_max"] and P[("dil:benzer", "es_number", "en_number")]["n"] == 1
    assert sum(r["n"] for r in S["pairs"] if r["kind"] == "dil:ilgisiz") == next(q for q in S["quadrants"] if q["kind"] == "dil:ilgisiz")["n"]  # döküm gözün bütün gruplarını kapsar
    assert "## 6. Aynı gözler, kural çifti kural çifti" in md and "| aynı tür · başka dil | en_number → es_number | 2 |" in md and "Betimleyicidir" in md
    # Bir aile dışarıda (betimleyici): her karşılaştırma, bir ailenin hücreleri çıkarılarak yeniden; iki tarafı da kalan hücre yoksa o satır yok
    O = {(r["left_out"], r["contrast"]): r for r in S["leave_one_out"]}
    assert {k[0] for k in O} == {"Qwen3", "mGPT"} and O[("mGPT", "tür")]["n_cells"] == 2 and O[("Qwen3", "tür")]["n_cells"] == 1 and ("Qwen3", "dil") not in O and ("mGPT", "dil") in O
    assert O[("mGPT", "tür")]["at_peak"]["diff"] > 0 and O[("Qwen3", "tür")]["at_peak"]["lo"] is None and O[("mGPT", "tür")]["jloss_peak"]["diff"] > 0 and O[("mGPT", "tür")]["peak_positive"] == 2
    assert "## 7. Bir model ailesi dışarıda bırakılınca" in md and "(tek küme)" in md
    assert k9.leave_one_out([r for r in k9.rows_of(doz.read_tables(tmp_path, 2)) if r["family"] == "mGPT"]) == []  # tek aile: dışarıda bırakılacak aile yok
