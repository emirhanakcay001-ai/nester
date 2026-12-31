"""Başlık sayıları sayfası: diğer betiklerin yazdığı dosyaları okur, yeni bir şey hesaplamaz; eksik dosyada çökmez (model gerekmez)."""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from test_doz import doz, record  # noqa: E402

spec = importlib.util.spec_from_file_location("k7_ozet", Path(__file__).parents[1] / "analysis" / "k7_ozet.py")
oz = importlib.util.module_from_spec(spec)
spec.loader.exec_module(oz)


def put(root: Path, model: str, sib: float, hu: float, yon: str = "ters") -> None:
    rec, Z = record(model=model, sib=sib, hu=hu)
    if yon == "onar":
        rec |= {"yon": "onar", "direction": 1.0, "ray": {"points": []}}
    root.mkdir(parents=True, exist_ok=True)
    stem = f"{model.split('/')[-1]}_tr_harmony_{yon}"
    (root / f"{stem}.json").write_text(json.dumps(rec))
    np.savez(root / f"{stem}.npz", **Z)


def test_empty_root_gives_a_page_that_says_missing(tmp_path):
    D = oz.digest(tmp_path)
    assert D["path"] == [] and D["skill"] == [] and D["recipes"] == [] and D["repair"] is None and D["integrity"] is None and D["steps"] == [] and D["peaks"] == []
    md = oz.markdown(D, tmp_path)
    assert md.count("yok") >= 6 and "## H. Kilitli sınamanın bütünlüğü" in md
    assert "## J." not in md  # verisi olmayan ek bölüm yazılmaz


def test_page_collects_numbers_from_the_other_scripts(tmp_path):
    dev, held, slow, rep = (tmp_path / n for n in (oz.DEV, oz.HELD, "k7_dose_slow", oz.REPAIR))
    for m, sib, hu in (("org/Qwen3-0.6B-Base", 0.6, 0.3), ("org/mGPT", 0.9, 0.5), ("org/gpt2", 0.7, 0.2)):
        put(dev, m, sib, hu)
    put(held, "org/Phi-4-mini", 0.5, 0.45)
    put(slow, "org/mGPT", 0.9, 0.25)  # diğer tarifte Macarca yarı yarıya etkileniyor
    put(rep, "org/mGPT", 0.9, 0.5, "onar")
    doz.main(dev), doz.main(held)
    doz.main_freeze(dev, "ray", min_seeds=2)
    doz.main_locked(dev, held, "ray@0.5", "adim1")
    doz.main_compare(dev, slow)
    doz.main_repair(rep, min_seeds=2)
    (held / "kilitli_denetim.json").write_text(json.dumps({"ok": True, "commits": ["a" * 40], "arrays": {"n_files": 1, "numbers": 1234567}, "order": {"n_with_path": 1}}))
    oz.main(tmp_path)
    D = json.loads((tmp_path / "k7_ozet.json").read_text())
    md = (tmp_path / "k7_ozet.md").read_text()
    sets = {(r["set"], r["kind"]) for r in D["path"]}
    assert ("geliştirme", "kardes") in sets and ("görülmemiş modeller", "dil:benzer") in sets
    B = json.loads((dev / "doz_beceri.json").read_text())
    k = next(r for r in D["path"] if r["set"] == "geliştirme" and r["kind"] == "kardes")
    assert k["at_end"] == B["dynamics"]["by_kind"]["kardes"]["at_end"] and k["n"] == 3  # sayı aynen okunur, yeniden hesaplanmaz
    slow_row = next(r for r in D["recipes"] if r["kind"] == "dil:benzer")
    assert slow_row["recipe"].startswith("yavaş") and slow_row["at_end_alt"] < slow_row["at_end_std"] and slow_row["models"] == ["mGPT"]
    rf = D["recipe_forecasts"]  # tarif değişince öngörü: ortak hücrede, kaydı olan birincil öngörü (yapay kayıtta yalnız kısa prova)
    G = json.loads((slow / "tarif_ongoru.json").read_text())["prova@0.75"]["mGPT|tr_harmony|plural"]
    assert len(rf) == 1 and rf[0]["recipe"].startswith("yavaş") and rf[0]["source"] == "prova@0.75" and rf[0]["cells"] == 1 and rf[0]["mae_alt"] == G["mae"][1] and rf[0]["actual_gap"] == G["actual_gap"] > 0
    assert "Tarif değişince silinme anı öngörüsü" in md and "tarif_ongoru.json" in md
    rl = D["recipe_labels"]  # etiket uyumu ve örüntü denetimi: çözümlemenin yazdığı dosyadan aynen
    E = json.loads((slow / "tarif_etiket.json").read_text())["cells"]["mGPT|tr_harmony|plural"]
    assert len(rl) == 1 and rl[0]["recipe"].startswith("yavaş") and rl[0]["n"] == E["n"] == 2 and rl[0]["pattern"] == E["pattern"] and rl[0]["same_peak"] == E["same_peak"]
    assert "Etiket uyumu ve örüntü denetimi, hücre hücre" in md and "| mGPT · tr_harmony [plural] | 2 |" in md and "tarif_etiket.json" in md
    assert D["repair"]["summary"]["n_cells"] == 1 and D["integrity"]["numbers"] == 1234567 and "1.234.567 öngörü sayısı" in md
    assert D["later"] and all(r["tier"].startswith(("geliştirme", "kilitli")) for r in D["later"])
    for head in ("## A.", "## B.", "## C.", "## D.", "## E.", "## F.", "## G.", "## H.", "## J."):
        assert head in md
    assert D["cross_check"] is None and "Çapraz denetim" not in md  # çapraz denetim dosyası yokken satırı yazılmaz
    (held / "capraz_denetim.json").write_text(json.dumps({"ok": True, "folders": [{"root": str(held), "sources": {"lora1@0.5": {"numbers": 512, "groups": 128, "max_abs_diff": 2e-14}}}],
                                                          "locked": {"sources": {"lora1@0.5": {"parts": [{"max_abs_diff": 3e-15}, {"max_abs_diff": 1e-15}]}}}}))
    X = oz.digest(tmp_path)["cross_check"]
    assert X["ok"] and X["numbers"] == 512 and X["groups"] == 128 and X["locked_parts"] == 2 and X["max_abs_diff"] == 2e-14 and X["folders"] == [oz.HELD]
    assert "Çapraz denetim (çözümleme betiğini kullanmayan bağımsız bir kodla" in oz.markdown(oz.digest(tmp_path), tmp_path) and "iki hesap her sayıda aynı; `k7_dose_locked` klasörlerinde 128 grup satırı, 512 sayı" in oz.markdown(oz.digest(tmp_path), tmp_path)
    st = {r["set"]: r for r in D["steps"]}
    T = json.loads((dev / "doz_ozet.json").read_text())
    assert st["geliştirme"]["n_cells"] == 3 and st["geliştirme"]["n_seeds"] == 6 and st["görülmemiş modeller"]["n_cells"] == 1
    assert st["geliştirme"]["erase_n"] == 6 and st["geliştirme"]["erase_min"] == st["geliştirme"]["erase_max"] == 2  # yapay yolda doz 1'e ikinci ölçümde varılır
    assert st["geliştirme"]["goal_all"] + st["geliştirme"]["goal_some"] + st["geliştirme"]["goal_none"] == 3
    assert st["geliştirme"]["goal_all"] == sum(all(t["goal"].get(sd) for sd in t["seeds"]) for t in T)
    pk = next(r for r in D["peaks"] if r["set"] == "geliştirme" and r["kind"] == "kardes")
    assert pk["out_of_seed"] == B["dynamics"]["by_kind"]["kardes"]["at_peak"] and pk["in_seed_max"] == B["dynamics"]["by_kind"]["kardes"]["at_peak_max"] >= pk["out_of_seed"]
    assert "None" not in md and "nan" not in md
    V = D["path_intervals"]  # yol bulgularının belirsizliği: çözümlemenin yazdığı aralık aynen okunur; tek hücreli kümede aralık yoktur
    pi = next(r for r in V["kinds"] if r["set"] == "geliştirme" and r["kind"] == "dil:benzer")
    assert pi["at_peak"] == B["dynamics"]["intervals"]["by_kind"]["dil:benzer"]["at_peak"] and pi["at_peak"]["by_cell"]["n_clusters"] == 3
    assert next(r for r in V["kinds"] if r["set"] == "görülmemiş modeller")["at_end"]["by_cell"]["lo"] is None and V["contrasts"] == []
    assert "Aynı gruplar, J kaybı biriminde" in md and k["jloss_end"] == B["dynamics"]["by_kind"]["kardes"]["jloss_end"] > 0
    assert "Aynı ortalamaların belirsizliği" in md and "(tek küme)" in md and "| geliştirme | başka dilde benzer kural | 3 | 3 / 3 |" in md and "İki grup türü arasındaki fark" not in md
    held_json = held / "capraz_denetim.json"  # çapraz denetim yolun duraklarını da kapsıyorsa satırı onu da söyler
    held_json.write_text(json.dumps(json.loads(held_json.read_text()) | {"paths": [{"cells": 21, "groups": 128, "numbers": 768, "kind_numbers": 77, "ties": 75, "choices": 384, "tie_hints": 0, "max_abs_diff": 3e-14,
                                                                                    "kinds": {"kardes": {"max_abs_diff": 1e-14}}}]}))
    X2 = oz.digest(tmp_path)["cross_check"]
    assert X2["path"] == {"cells": 21, "groups": 128, "numbers": 768, "kind_numbers": 77, "ties": 75, "choices": 384, "tie_hints": 0, "max_abs_diff": 3e-14,
                          "j_numbers": 0, "kind_j_numbers": 0, "j_max_abs_diff": 0.0} and X["path"] is None  # J kaybı sayıları eski dosyada yoktur: sıfır
    md2 = oz.markdown(oz.digest(tmp_path), tmp_path)
    assert "Yolun durakları (A tablosu): 21 hücrede 128 grup satırı, 768 sayı ve tür özetlerinde 77 sayı aynı" in md2 and "384 seçimin 75'inde tepe birden çok adımda eşitti" in md2 and "; yolun durakları ve tür özetleri. Kapsam dışı:" in md2
    assert "İkinci birim (J kaybı)" not in md2
    C = json.loads(held_json.read_text())  # çapraz denetim J kaybını da kapsıyorsa satırı onu da söyler
    C["paths"][0] |= {"j_numbers": 640, "kind_j_numbers": 35, "j_max_abs_diff": 2e-16}
    held_json.write_text(json.dumps(C))
    md3 = oz.markdown(oz.digest(tmp_path), tmp_path)
    assert "İkinci birim (J kaybı) aynı duraklarda: grup başına 640 sayı ve tür özetlerinde 35 sayı aynı (en büyük fark 2.0e-16)" in md3 and "yolun durakları ve tür özetleri (yanlış oranında ve J kaybında). Kapsam dışı:" in md3


def test_refresh_runs_the_whole_chain_in_order(tmp_path):
    dev, slow, rep = (tmp_path / n for n in (oz.DEV, "k7_dose_slow", oz.REPAIR))
    put(dev, "org/Qwen3-0.6B-Base", 0.6, 0.3), put(dev, "org/mGPT", 0.9, 0.5), put(slow, "org/mGPT", 0.9, 0.25), put(rep, "org/gpt2", 0.7, 0.2, "onar")
    for sd_fix in (dev, slow, rep):  # 'onarim' ve tamlık kuralı üç tohum ister: yapay kayıtlardaki iki tohuma üçüncüsü eklenir
        for f in sd_fix.glob("*.json"):
            rec = json.loads(f.read_text())
            Z = dict(np.load(f.with_suffix(".npz")))
            rec["seeds"]["2"] = {}
            Z |= {k.replace("s1|", "s2|", 1): v for k, v in Z.items() if k.startswith("s1|")}
            f.write_text(json.dumps(rec))
            np.savez(f.with_suffix(".npz"), **Z)
    done = oz.refresh(tmp_path)
    assert done == ["doz.py k7_dose_full", "doz.py k7_dose_repair", "doz.py k7_dose_slow", "karsilastir k7_dose_slow", "onarim"]  # kilitli sınama ve görseller: dosyası/isteği yoksa atlanır
    assert (dev / "doz.md").is_file() and (slow / "tarif_karsilastirma.md").is_file() and (rep / "onarim_ozet.md").is_file() and (tmp_path / "k7_ozet.md").is_file()
    D = json.loads((tmp_path / "k7_ozet.json").read_text())
    assert D["repair"]["summary"]["n_cells"] == 1 and any(r["recipe"].startswith("yavaş") for r in D["recipes"])


def test_seed_spread_table_needs_a_many_seed_cell(tmp_path):
    many = tmp_path / oz.SEEDS
    put(many, "org/mGPT", 0.9, 0.5)
    f = next(many.glob("*.json"))
    rec, Z = json.loads(f.read_text()), dict(np.load(f.with_suffix(".npz")))
    for sd in ("2", "3", "4", "5"):  # altı tohum: sonuncular 1. tohumun kopyası, biri biraz oynatılmış
        rec["seeds"][sd] = {}
        Z |= {k.replace("s1|", f"s{sd}|", 1): v + (0.3 if sd == "5" and k.endswith("|kardes") else 0.0) for k, v in Z.items() if k.startswith("s1|")}
    f.write_text(json.dumps(rec))
    np.savez(f.with_suffix(".npz"), **Z)
    doz.main(many)
    rows = oz.seed_rows(tmp_path)
    k = next(r for r in rows if r["panel"] == "kardes" and r["where"] == "son")
    assert k["n_seeds"] == 6 and k["min"] <= k["mean"] <= k["max"] and k["sd"] >= 0 and {r["where"] for r in rows} == {"silinme anı", "son"}
    assert "## I. Tohumdan tohuma yayılım" in oz.markdown(oz.digest(tmp_path), tmp_path)
    assert oz.seed_rows(tmp_path / "yok") == [] and "## I." not in oz.markdown(oz.digest(tmp_path / "yok"), tmp_path)


def test_cells_without_a_path_are_not_counted_in_the_step_table(tmp_path):
    held = tmp_path / oz.HELD
    put(held, "org/gpt2", 0.7, 0.2)
    put(held, "org/Phi-4-mini", 0.5, 0.45)
    f = held / "Phi-4-mini_tr_harmony_ters.json"  # bu hücrede yalnız öngörü var: yol dizileri silinir
    Z = {k: v for k, v in np.load(f.with_suffix(".npz")).items() if not k.startswith(("s0|", "s1|"))}
    np.savez(f.with_suffix(".npz"), **Z)
    doz.main(held)
    rows = oz.step_rows(tmp_path)
    assert len(rows) == 1 and rows[0]["set"] == "görülmemiş modeller" and rows[0]["n_cells"] == 1 and rows[0]["n_seeds"] == 2


def test_locked_test_is_also_listed_lock_by_lock(tmp_path):
    """İki kilit varsa özet sayfası kilitli sınamayı hem birlikte (3) hem kilit kilit (3a, 3b) verir; sayılar kilitli sınama dosyasından aynen okunur."""
    dev, held = tmp_path / oz.DEV, tmp_path / oz.HELD
    for m, sib, hu in (("org/Qwen3-0.6B-Base", 0.6, 0.3), ("org/mGPT", 0.9, 0.5), ("org/gpt2", 0.7, 0.2)):
        put(dev, m, sib, hu)
    put(held, "org/SmolLM2-360M", 0.5, 0.45), put(held, "org/Phi-4-mini", 0.8, 0.1)
    a, b = "a" * 40, "b" * 40
    cells = [{"file": "SmolLM2-360M_tr_harmony_ters", "commit": a[:10]}, {"file": "Phi-4-mini_tr_harmony_ters", "commit": b[:10]}]
    (held / "kilitli_denetim.json").write_text(json.dumps({"ok": True, "commits": [a, b], "arrays": {"n_files": 2, "numbers": 10}, "order": {"n_with_path": 2, "cells": cells}}))
    doz.main(dev), doz.main(held)
    doz.main_freeze(dev, "prova@0.75", min_seeds=2)
    doz.main_locked(dev, held, "prova@0.75")
    D = oz.digest(tmp_path)
    tiers = [r["tier"] for r in D["skill"] if r["tier"].startswith("3")]
    assert len(tiers) == 3 and tiers[0].startswith("3. kilitli") and tiers[1] == f"3a. kilit 1 (`{a[:10]}`): SmolLM2-360M" and tiers[2] == f"3b. kilit 2 (`{b[:10]}`): Phi-4-mini"
    rows = {r.get("lock"): r for r in D["skill"] if r["tier"].startswith("3")}
    K = json.loads((held / "kilitli_sinama.json").read_text())["prova@0.75"]
    assert rows[a[:10]]["n"] + rows[b[:10]]["n"] == rows[None]["n"] and rows[b[:10]]["mae"] == K["by_lock"][b[:10]]["erase"]["wrong"]["mae_forecast"]  # sayı aynen okunur
    assert {r["lock"] for r in D["warning"] if r.get("lock")} == {a[:10], b[:10]} and all(r["scope"] == "bütün gruplar" for r in D["warning"] if r.get("lock"))
    md = oz.markdown(D, tmp_path)
    assert "3a, 3b, …: kilitli sınamanın kilitlere göre dökümü" in md and f"kilitli sınama · kilit 2 (`{b[:10]}`)" in md and "None" not in md and "nan" not in md
    mr = {r["model"]: r for r in D["models"]}  # model model: anında ön izlemesi olmayan yapay hücrede o göz boş kalır, kısa prova dolu
    assert set(mr) == {"SmolLM2-360M", "Phi-4-mini"} and mr["Phi-4-mini"]["locks"] == [b[:10]] and mr["Phi-4-mini"]["lora1@0.5"] is None
    assert mr["Phi-4-mini"]["prova@0.75"]["mae"] == K["by_model"]["Phi-4-mini"]["erase"]["wrong"]["mae_forecast"] and "Kilitli sınama, model model" in md and f"| Phi-4-mini | Phi-4-mini | – | `{b[:10]}` | 1 |" in md
    (held / "kilitli_denetim.json").write_text(json.dumps({"ok": True, "commits": [a], "arrays": {"n_files": 2, "numbers": 10}, "order": {"n_with_path": 2, "cells": [c | {"commit": a[:10]} for c in cells]}}))
    doz.main_locked(dev, held, "prova@0.75")
    one = oz.digest(tmp_path)
    assert [r["tier"][:2] for r in one["skill"] if r["tier"].startswith("3")] == ["3."] and "3a, 3b" not in oz.markdown(one, tmp_path)  # tek kilit: döküm yok


def test_unfinished_cells_are_named_at_the_top_of_the_page(tmp_path):
    """Koşusu süren hücre tablolara girmez; özet sayfası bunu en başta, hücrenin adıyla söyler (ara durum olduğu görülsün)."""
    dev = tmp_path / oz.DEV
    put(dev, "org/Qwen3-0.6B-Base", 0.6, 0.3), put(dev, "org/mGPT", 0.9, 0.5)
    f = dev / "mGPT_tr_harmony_ters.json"
    rec = json.loads(f.read_text())
    rec["stages"] = [{"evre": "hepsi", "seeds": [0, 1, 2]}]  # üç tohum istendi, yol iki tohumda var
    f.write_text(json.dumps(rec))
    doz.main(dev)
    D = oz.digest(tmp_path)
    assert D["unfinished"] == [{"file": f"{oz.DEV}/doz_beceri.json", "folder": oz.DEV, "cell": "mGPT_tr_harmony_ters (2 / 3 tohum)"}]
    assert next(r for r in D["path"] if r["kind"] == "kardes")["n_cells"] == 1  # yarım hücre sayılmadı
    md = oz.markdown(D, tmp_path)
    assert "**Ara durum.**" in md and f"`{oz.DEV}/mGPT_tr_harmony_ters (2 / 3 tohum)`" in md
    rec["stages"] = [{"evre": "hepsi", "seeds": [0, 1]}]  # iki tohum istendiyse hücre tamdır
    f.write_text(json.dumps(rec))
    doz.main(dev)
    assert oz.digest(tmp_path)["unfinished"] == [] and "**Ara durum.**" not in oz.markdown(oz.digest(tmp_path), tmp_path)


def test_a_recipe_can_be_compared_against_another_base_folder(tmp_path):
    """Phi-4-mini 32 bit denetimi geliştirme kümesiyle değil, aynı hücrelerin kilitli sınama kayıtlarıyla karşılaştırılır (BASE)."""
    dev, held, phi = (tmp_path / n for n in (oz.DEV, oz.HELD, "k7_dose_phi32"))
    put(dev, "org/mGPT", 0.9, 0.5), put(held, "org/Phi-4-mini", 0.5, 0.45), put(phi, "org/Phi-4-mini", 0.5, 0.25)
    assert oz.BASE["k7_dose_phi32"] == oz.HELD and "k7_dose_phi32" in dict(oz.RECIPES)
    done = oz.refresh(tmp_path)
    assert "karsilastir k7_dose_phi32" in done and "kilitli" not in done  # ayar eğrisi yok: kilitli sınama atlanır, karşılaştırma yine yapılır
    C = json.loads((phi / "tarif_karsilastirma.json").read_text())
    assert len(C) == 1 and C[0]["model"] == "Phi-4-mini"  # ortak hücre kilitli sınama klasöründen geldi (geliştirme kümesinde bu model yok)
    row = next(r for r in oz.digest(tmp_path)["recipes"] if r["recipe"].startswith("Phi-4-mini 32 bit") and r["kind"] == "dil:benzer")
    assert row["models"] == ["Phi-4-mini"] and row["at_end_alt"] < row["at_end_std"]  # ikinci klasörde Macarca yarı yarıya etkileniyor


def test_four_quadrant_section_is_read_from_the_k9_table_and_refreshed_by_the_chain(tmp_path):
    """K bölümü: dört göz (kuralın türü × dil) tablosu, bağımsız yeniden hesabı ve yan yana koşu denetimi; zincir K9 klasörünü de yeniden üretir. Klasör yoksa bölüm de yok."""
    import test_k9_tablo as tk

    assert oz.quad_rows(tmp_path) is None and "## K." not in oz.markdown(oz.digest(tmp_path), tmp_path)
    quad = tmp_path / oz.QUAD
    quad.mkdir()
    tk.put(quad, "org/Qwen3-0.6B-Base", "en_number", {"es_number": 0.5, "es_gender": 0.1, "tr_harmony": 0.02})
    tk.put(quad, "org/Qwen3-0.6B-Base", "es_number", {"en_number": 0.4, "es_gender": 0.2, "tr_harmony": 0.02})
    tk.put(quad, "org/mGPT", "en_number", {"es_number": 0.6, "es_gender": 0.05, "tr_harmony": 0.02})
    tk.put(quad, "org/mGPT", "es_gender", {"es_number": 0.3, "en_number": 0.1, "tr_harmony": 0.02})
    for f in quad.glob("*.json"):  # dört göz çözümlemesi yolu üç tohumda bitmiş hücre ister: yapay kayıtlardaki iki tohuma üçüncüsü eklenir
        rec, Z = json.loads(f.read_text()), dict(np.load(f.with_suffix(".npz")))
        rec["seeds"]["2"] = {}
        Z |= {k.replace("s1|", "s2|", 1): v for k, v in Z.items() if k.startswith("s1|")}
        f.write_text(json.dumps(rec))
        np.savez(f.with_suffix(".npz"), **Z)
    done = oz.refresh(tmp_path)
    assert done == [f"dört göz {oz.QUAD}"] and (quad / "doz.md").is_file() and (quad / "k9_tablo.md").is_file() and json.loads((quad / "capraz_denetim.json").read_text())["ok"]
    Q = oz.digest(tmp_path)["quad"]
    assert Q["n_cells"] == 4 and Q["models"] == ["Qwen3-0.6B-Base", "mGPT"] and [q["kind"] for q in Q["quadrants"]] == ["kardes", "dil:benzer", "ayni-dil:ilgisiz", "dil:ilgisiz"]
    assert [c["name"] for c in Q["contrasts"]] == ["tür", "tür-içi", "dil", "tür-dil"] and all(c["jloss_peak"] is not None and c["peak_positive"] is not None for c in Q["contrasts"])
    assert Q["cross_check"]["ok"] and Q["cross_check"]["quad_numbers"] > 0 and Q["cross_check"]["quad_different"] == 0 and Q["cross_check"]["j_numbers"] > 0 and Q["solo"] is None
    md = (tmp_path / "k7_ozet.md").read_text()
    assert "## K. Kuralın türü mü, dil mi?" in md and "| aynı tür · başka dil | 3 | 3 | 2 |" in md and "| başka tür · aynı dil | 2 | 2 | 2 |" in md and "iki hesap her sayıda aynı" in md
    assert "Yan yana koşu denetimi" not in md and "None" not in md and "nan" not in md
    solo = tmp_path / oz.SOLO
    solo.parent.mkdir()
    solo.write_text(json.dumps({"a": "x", "b": "y", "cells": {"Qwen3-0.6B-Base_en_number_ters": {}},
                                "summary": {"base": {"cells": 1, "numbers": 10, "max_abs_diff": 0.0, "identical": True}, "path": {"cells": 1, "numbers": 90, "max_abs_diff": 0.0, "identical": True}}}))
    S = oz.digest(tmp_path)["quad"]["solo"]
    assert S == {"file": oz.SOLO, "cells": ["Qwen3-0.6B-Base_en_number_ters"], "numbers": 100, "max_abs_diff": 0.0, "identical": True}
    assert "Yan yana koşu denetimi" in oz.markdown(oz.digest(tmp_path), tmp_path) and "birebir aynı; 1 hücre (`Qwen3-0.6B-Base_en_number_ters`), 100 sayı" in oz.markdown(oz.digest(tmp_path), tmp_path)
    one = json.loads(next(quad.glob("mGPT_es_gender_ters.json")).read_text())  # yarım hücre: sayfanın başında adı yazılır, tabloya girmez
    one["stages"] = [{"evre": "hepsi", "seeds": [0, 1, 2, 3]}]
    (quad / "mGPT_es_gender_ters.json").write_text(json.dumps(one))
    oz.refresh(tmp_path)
    D = oz.digest(tmp_path)
    assert D["quad"]["n_cells"] == 3 and [r["folder"] for r in D["unfinished"]] == [oz.QUAD] and "**Ara durum.**" in oz.markdown(D, tmp_path)
