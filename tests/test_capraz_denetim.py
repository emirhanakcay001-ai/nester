"""Çapraz denetim: bağımsız yeniden hesap, çözümlemenin yazdığı satırlarla aynı sayıyı veriyor mu; farkı ve eksik grubu yakalıyor mu (model gerekmez)."""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).parent))
from test_doz import doz, record  # noqa: E402

spec = importlib.util.spec_from_file_location("capraz_denetim", Path(__file__).parents[1] / "analysis" / "capraz_denetim.py")
cd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cd)


def _write(root: Path, model: str, sib: float, hu: float, stages: list | None = None) -> Path:
    """Yapay hücre: yol 0,5 → 1 → 2 doz; tek adımlık ön izleme yolun ilk iki ölçümüyle aynı."""
    rec, Z = record(model=model, sib=sib, hu=hu)
    rec["lora_k"] = [1]
    for sd in ("0", "1"):
        rec["seeds"][sd] = {"lora_rays": {"1": {"points": [{"target": 0.5, "reached": True}, {"target": 1.0, "reached": True}]}}}
        for i, t in enumerate((1, 2)):
            Z |= {f"lora1|s{sd}|{i}|{n}": Z[f"s{sd}|t{t}|{n}"] for n in rec["panels"]}
    if stages:
        rec["stages"] = stages
    p = root / f"{model.split('/')[-1]}_tr_harmony_ters.json"
    p.write_text(json.dumps(rec))
    np.savez(p.with_suffix(".npz"), **Z)
    return p


def test_does_not_use_the_analysis_script():
    src = (Path(__file__).parents[1] / "analysis" / "capraz_denetim.py").read_text()
    assert "import doz" not in src and "from doz" not in src  # bağımsızlık: çözümleme betiğinden hiçbir şey alınmaz
    assert cd.NEAR == doz.NEAR and cd.MIN_J == doz.MIN_J and cd.REHEARSAL_MAX == doz.REHEARSAL_MAX  # tanımların sabitleri iki dosyada aynı sayı


def test_recomputed_numbers_match_the_analysis(tmp_path):
    for m, sib, hu in (("org/Qwen3-0.6B-Base", 0.6, 0.3), ("org/mGPT", 0.9, 0.5), ("org/gpt2", 0.7, 0.2)):
        _write(tmp_path, m, sib, hu)
    doz.main(tmp_path)
    k = cd.check(tmp_path)
    assert k["ok"] and set(k["sources"]) == {"lora1@0.5", "prova@0.75"}
    for s in k["sources"].values():
        assert s["cells"] == 3 and s["groups"] == 6 and s["numbers"] == 6 * len(cd.FIELDS) and s["different"] == 0 and s["max_abs_diff"] < 1e-9
        assert not s["only_recomputed"] and not s["only_analysis"] and abs(s["mae_forecast"] - s["mae_forecast_analysis"]) < 1e-9 and s["mae_nochange"] > 1.0
    rec, Z = json.loads((tmp_path / "mGPT_tr_harmony_ters.json").read_text()), dict(np.load(tmp_path / "mGPT_tr_harmony_ters.npz"))
    got = cd.recompute(rec, {k_: v.astype(float) for k_, v in Z.items()}, "lora1@0.5")
    assert set(got) == {"kardes", "dil:hu_harmony"} and got["kardes"]["erase_wrong"] > got["dil:hu_harmony"]["erase_wrong"] > 0  # kardeş dozun 0,9'unu, Macarca 0,5'ini alıyor
    assert abs(got["kardes"]["f_wrong"] - got["kardes"]["erase_wrong"]) < 1e-6  # bu yapay kayıtta pay dozla doğrusal: öngörü tutar
    cd.main(tmp_path)
    md = (tmp_path / "capraz_denetim.md").read_text()
    assert "iki hesap her sayıda aynı" in md and "| `" + tmp_path.name + "` | `lora1@0.5` | 3 | 6 | 24 | 0 |" in md and json.loads((tmp_path / "capraz_denetim.json").read_text())["folders"][0]["ok"]


def test_a_changed_or_missing_number_is_caught(tmp_path):
    for m, sib, hu in (("org/Qwen3-0.6B-Base", 0.6, 0.3), ("org/mGPT", 0.9, 0.5)):
        _write(tmp_path, m, sib, hu)
    doz.main(tmp_path)
    f = tmp_path / "doz_beceri.json"
    B = json.loads(f.read_text())
    B["forecast_rows"]["lora1@0.5"][0]["erase_wrong"] += 0.5  # çözümlemenin yazdığı bir sayı değişmiş olsun
    dropped = B["forecast_rows"]["prova@0.75"].pop()  # bir grup da çözümlemede eksik olsun
    f.write_text(json.dumps(B))
    k = cd.check(tmp_path)
    a, b = k["sources"]["lora1@0.5"], k["sources"]["prova@0.75"]
    assert not k["ok"] and a["different"] == 1 and abs(a["max_abs_diff"] - 0.5) < 1e-9 and a["examples"][0]["field"] == "erase_wrong"
    assert b["different"] == 0 and b["only_recomputed"] == [f"{dropped['cell']} · {dropped['panel']}"]
    with pytest.raises(SystemExit):
        cd.main(tmp_path)
    assert "EN AZ BİR SAYI FARKLI YA DA EKSİK" in (tmp_path / "capraz_denetim.md").read_text()


def test_cells_the_analysis_leaves_out_are_left_out_here_too(tmp_path):
    _write(tmp_path, "org/mGPT", 0.9, 0.5)
    _write(tmp_path, "org/gpt2", 0.7, 0.2, stages=[{"evre": "hepsi", "seeds": [0, 1, 2]}])  # üç tohum istendi, yol iki tohumda: koşusu süren hücre
    p = _write(tmp_path, "org/Qwen3-0.6B-Base", 0.6, 0.3)
    Z = {k: v for k, v in np.load(p.with_suffix(".npz")).items() if not k.startswith(("s0|", "s1|"))}  # yalnız öngörüsü olan hücre: yol yok
    np.savez(p.with_suffix(".npz"), **Z)
    doz.main(tmp_path)
    k = cd.check(tmp_path)
    assert k["ok"] and all(s["cells"] == 1 and s["groups"] == 2 for s in k["sources"].values())
    rec = json.loads(p.read_text())
    assert cd.recompute(rec, {k_: v.astype(float) for k_, v in Z.items()}, "lora1@0.5") == {}


def test_locked_test_errors_are_rebuilt_from_the_recomputed_rows(tmp_path):
    """Kilitli sınamanın öngörü, öncelik ve 'değişmez' hataları (hepsi birlikte ve kilit kilit) bu betiğin kendi satırlarından yeniden kurulur."""
    dev, test = tmp_path / "dev", tmp_path / "test"
    dev.mkdir(), test.mkdir()
    for m, sib, hu in (("org/Qwen3-0.6B-Base", 0.6, 0.3), ("org/mGPT", 0.9, 0.5), ("org/gpt2", 0.7, 0.2)):
        _write(dev, m, sib, hu)
    for m, sib, hu in (("org/SmolLM2-360M", 0.5, 0.45), ("org/Phi-4-mini", 0.8, 0.1)):
        _write(test, m, sib, hu)
    a, b = "a" * 40, "b" * 40
    cells = [{"file": "SmolLM2-360M_tr_harmony_ters", "commit": a[:10]}, {"file": "Phi-4-mini_tr_harmony_ters", "commit": b[:10]}]
    (test / "kilitli_denetim.json").write_text(json.dumps({"commits": [a, b], "order": {"cells": cells}}))
    doz.main(dev), doz.main(test)
    doz.main_freeze(dev, min_seeds=2)
    doz.main_locked(dev, test)
    assert cd.kind_of("dil:hu_harmony", "tr_harmony") == "dil:benzer" == doz.group_of("dil:hu_harmony", "tr_harmony") and cd.kind_of("gercek:en_number", "tr_harmony") == "dil-gercek:ilgisiz" and cd.kind_of("kardes", "x") == "kardes"
    for panel, task in (("dil:es_gender", "es_number"), ("gercek:es_number", "es_gender"), ("denetim:es_gender", "es_number"), ("dil:es_number", "en_number"), ("dil:es_gender", "en_number"), ("gercek:hu_harmony", "fi_harmony"), ("havuz", "en_number")):
        assert cd.kind_of(panel, task) == doz.group_of(panel, task), (panel, task)  # iki dosya aynı sınıflamayı ayrı ayrı uyguluyor
    assert cd.kind_of("dil:es_gender", "es_number") == "ayni-dil:ilgisiz" and cd.RULE_KIND == doz.KIND and cd.RULE_LANGUAGE == doz.LANG
    k = cd.locked_check(dev, test)
    assert k["ok"] and k["full_seeds"] == 2 and set(k["sources"]) == {"lora1@0.5", "prova@0.75"}
    for z in k["sources"].values():
        assert z["dev_groups"] == 6 and [r["part"] for r in z["parts"]] == ["hepsi", a[:10], b[:10]] and [r["groups"] for r in z["parts"]] == [4, 2, 2]
        assert all(r["max_abs_diff"] < 1e-9 and r["recomputed"]["mae_prior"] > 0 for r in z["parts"])
    cd.main(test, dev, locked=(dev, test))
    out = json.loads((test / "capraz_denetim.json").read_text())
    assert out["ok"] and len(out["folders"]) == 2 and "## Kilitli sınamanın hata ölçüleri" in (test / "capraz_denetim.md").read_text()
    K = json.loads((test / "kilitli_sinama.json").read_text())
    K["prova@0.75"]["erase"]["wrong"]["mae_prior"] += 0.25  # çözümlemenin yazdığı öncelik hatası değişmiş olsun
    (test / "kilitli_sinama.json").write_text(json.dumps(K))
    bad = cd.locked_check(dev, test)
    assert not bad["ok"] and abs(bad["sources"]["prova@0.75"]["parts"][0]["max_abs_diff"] - 0.25) < 1e-9 and bad["sources"]["lora1@0.5"]["parts"][0]["max_abs_diff"] < 1e-9
    with pytest.raises(SystemExit):
        cd.main(test, dev, locked=(dev, test))


def test_path_landmarks_and_kind_summaries_are_recomputed(tmp_path):
    """Yolun durakları (silinme anı, en kötü an, hedef anı, son) ve tür özetleri bağımsız kodla yeniden hesaplanır; değişen sayı, eksik grup ve farklı sayım yakalanır."""
    assert cd.GOAL_J == doz.GOAL_J and (cd.SMALL, cd.DAMAGED) == doz.WARN_PP and cd.TIE == doz.TIE  # tanımların sabitleri iki dosyada aynı sayı
    assert cd.differs(None, 1.0) and cd.differs(2.0, None) and not cd.differs(None, None) and not cd.differs(1.0, 1.0 + 1e-12) and cd.differs(1.0, 1.001)
    for m, sib, hu in (("org/Qwen3-0.6B-Base", 0.6, 0.3), ("org/mGPT", 0.9, 0.5), ("org/gpt2", 0.7, 0.2)):
        _write(tmp_path, m, sib, hu)
    p = tmp_path / "Qwen3-0.6B-Base_tr_harmony_ters.json"  # tek tohumda, ilk adımda sıçrama: tohum içi en büyük değer ile tohum-dışı kestirim ayrışsın
    rec, Z = json.loads(p.read_text()), dict(np.load(p.with_suffix(".npz")))
    y = np.array(rec["panels"]["dil:hu_harmony"]["y"], bool)
    S = Z["s0|t1|dil:hu_harmony"].copy()
    S[y] -= 50.0
    Z["s0|t1|dil:hu_harmony"] = S
    np.savez(p.with_suffix(".npz"), **Z)
    q = tmp_path / "gpt2_tr_harmony_ters.json"  # bu hücrede yol ikinci ölçümde (doz 1) bitsin: hedefe (tam ters) varılamaz
    rec2, Z2 = json.loads(q.read_text()), dict(np.load(q.with_suffix(".npz")))
    rec2["steps"] = [1, 2]
    q.write_text(json.dumps(rec2))
    np.savez(q.with_suffix(".npz"), **{a: b for a, b in Z2.items() if "|t3|" not in a})
    doz.main(tmp_path)
    k = cd.path_check(tmp_path)
    assert k["ok"] and k["cells"] == 3 and k["groups"] == 6 and k["numbers"] == 6 * len(cd.PATH_FIELDS) and k["different"] == 0 and k["max_abs_diff"] < 1e-9
    assert set(k["kinds"]) == {"kardes", "dil:benzer"} and k["kind_different"] == 0 and k["kinds"]["kardes"]["n"] == 3 == k["kinds"]["kardes"]["n_analysis"]
    mine = cd.landmarks_of(rec, {a: b.astype(float) for a, b in Z.items()})
    g = mine["groups"]["dil:hu_harmony"]
    assert g["at_peak_max"] > g["at_peak"] + 1 and g["kind"] == "dil:benzer" and g["at_goal"] is not None and mine["touched_known"]  # sıçrama yalnız tohum içi en büyük değeri şişirir
    short = cd.landmarks_of(rec2, {a: b.astype(float) for a, b in Z2.items() if "|t3|" not in a})["groups"]["kardes"]
    assert short["at_goal"] is None and short["at_erase"] is not None  # hedefe varılamayan hücre: iki hesapta da "yok"
    cd.main(tmp_path)
    md = (tmp_path / "capraz_denetim.md").read_text()
    out = json.loads((tmp_path / "capraz_denetim.json").read_text())
    assert "## Yolun durakları" in md and out["ok"] and out["paths"][0]["numbers"] == 36 and f"| `{tmp_path.name}` | 3 | 6 | 36 | 0 |" in md
    f = tmp_path / "doz_beceri.json"
    B = json.loads(f.read_text())
    next(r for r in B["landmarks"] if r["model"] == "mGPT")["groups"]["kardes"]["at_peak"] += 1.0  # çözümlemenin yazdığı bir durak değişmiş olsun
    B["dynamics"]["by_kind"]["dil:benzer"]["halved"] += 1  # bir sayım da
    del next(r for r in B["landmarks"] if r["model"] == "Qwen3-0.6B-Base")["groups"]["dil:hu_harmony"]  # bir grup çözümlemede eksik olsun
    f.write_text(json.dumps(B))
    bad = cd.path_check(tmp_path)
    assert not bad["ok"] and bad["different"] == 1 and bad["examples"][0]["field"] == "at_peak" and abs(bad["max_abs_diff"] - 1.0) < 1e-9
    assert bad["kinds"]["dil:benzer"]["different"] == ["halved"] and bad["kinds"]["kardes"]["different"] == [] and bad["only_recomputed"] == ["Qwen3-0.6B-Base|tr_harmony|plural · dil:hu_harmony"]
    with pytest.raises(SystemExit):
        cd.main(tmp_path)
    md = (tmp_path / "capraz_denetim.md").read_text()
    assert "EN AZ BİR SAYI FARKLI YA DA EKSİK" in md and "Tür özeti farklı" in md and "at_peak: bu betik" in md


def test_a_tied_peak_is_counted_and_the_analysis_step_is_used_only_if_it_is_one_of_the_peaks():
    """Diğer tohumların eğrisinde tepe iki adımda aynıysa seçim belirsizdir: kural en erken tepe; çözümlemenin adımı yalnız tepelerden biriyse kullanılır."""
    rec, Z = record(sib=0.6, hu=0.3)
    Z = {k: v.astype(float) for k, v in Z.items()}
    for n in rec["panels"]:
        Z[f"s1|t2|{n}"] = Z[f"s1|t3|{n}"].copy()  # 1. tohumda ikinci ve üçüncü ölçüm aynı: 0. tohumun adımı seçilirken tepe iki adımda eşit
    plain = cd.landmarks_of(rec, Z)
    assert plain["ties"] >= 1 and plain["tie_hints"] == 0
    late = cd.landmarks_of(rec, Z, {"0": {"dil:hu_harmony": 3}})  # çözümleme geç tepeyi seçmiş olsun: tepelerden biri, kullanılır
    assert late["tie_hints"] == 1 and late["groups"]["dil:hu_harmony"]["at_peak"] > plain["groups"]["dil:hu_harmony"]["at_peak"]
    off = cd.landmarks_of(rec, Z, {"0": {"dil:hu_harmony": 1}})  # tepe olmayan bir adım: ipucu yok sayılır
    assert off["tie_hints"] == 0 and off["groups"]["dil:hu_harmony"]["at_peak"] == plain["groups"]["dil:hu_harmony"]["at_peak"]


def test_j_loss_is_recomputed_at_the_same_landmarks(tmp_path):
    """İkinci birim (J kaybı) de bağımsız kodla yeniden hesaplanır; değişen sayı yakalanır; J alanı taşımayan eski bir çözümleme çıktısı karşılaştırılmaz ve hata sayılmaz."""
    for m, sib, hu in (("org/Qwen3-0.6B-Base", 0.6, 0.3), ("org/mGPT", 0.9, 0.5), ("org/gpt2", 0.7, 0.2)):
        _write(tmp_path, m, sib, hu)
    doz.main(tmp_path)
    k = cd.path_check(tmp_path)
    assert k["ok"] and k["j_numbers"] == 6 * len(cd.J_FIELDS) and k["j_different"] == 0 and k["j_max_abs_diff"] < 1e-9
    assert k["kind_j_numbers"] == 2 * len(cd.J_FIELDS) and k["kind_j_different"] == 0 and k["numbers"] == 6 * len(cd.PATH_FIELDS)  # yanlış oranı birimindeki sayım değişmedi
    rec, Z = json.loads((tmp_path / "mGPT_tr_harmony_ters.json").read_text()), dict(np.load(tmp_path / "mGPT_tr_harmony_ters.npz"))
    g = cd.landmarks_of(rec, {a: b.astype(float) for a, b in Z.items()})["groups"]
    assert g["kardes"]["j_base"] > 0.5 and g["kardes"]["jloss_end"] > g["dil:hu_harmony"]["jloss_end"] > 0  # kardeş dozun 0,9'unu, Macarca 0,5'ini alıyor
    assert g["kardes"]["jloss_erase"] is not None and g["kardes"]["jloss_goal"] is not None and g["kardes"]["jloss_peak"] <= 2.0 + 1e-9
    f = tmp_path / "doz_beceri.json"
    B = json.loads(f.read_text())
    next(r for r in B["landmarks"] if r["model"] == "mGPT")["groups"]["kardes"]["jloss_peak"] += 0.25  # çözümlemenin yazdığı bir J kaybı değişmiş olsun
    B["dynamics"]["by_kind"]["dil:benzer"]["jloss_end"] += 0.1  # bir tür ortalaması da
    f.write_text(json.dumps(B))
    bad = cd.path_check(tmp_path)
    assert not bad["ok"] and bad["different"] == 0 and bad["j_different"] == 1 and bad["j_examples"][0]["field"] == "jloss_peak" and abs(bad["j_max_abs_diff"] - 0.25) < 1e-9
    assert bad["kinds"]["dil:benzer"]["j_different"] == ["jloss_end"] and bad["kinds"]["kardes"]["j_different"] == [] and bad["kind_different"] == 0
    with pytest.raises(SystemExit):
        cd.main(tmp_path)
    assert "jloss_peak: bu betik" in (tmp_path / "capraz_denetim.md").read_text()
    for r in B["landmarks"]:
        for v in r["groups"].values():
            for key in cd.J_FIELDS:
                v.pop(key, None)
    for a in B["dynamics"]["by_kind"].values():
        for key in cd.J_FIELDS:
            a.pop(key, None)
    f.write_text(json.dumps(B))
    old = cd.path_check(tmp_path)
    assert old["ok"] and old["j_numbers"] == 0 and old["kind_j_numbers"] == 0 and old["numbers"] == 6 * len(cd.PATH_FIELDS)


def test_four_quadrant_table_is_rebuilt_from_raw_records(tmp_path):
    """Dört göz çözümlemesinin göz ortalamaları ve gözler arası farkları, bu betiğin kendi duraklarından yeniden kurulur; değişen sayı, değişen sayım ve eksik karşılaştırma yakalanır."""
    from test_k9_tablo import k9, put

    assert set(cd.QUADS) == set(k9.QUAD) and set(cd.QUADS.values()) == set(k9.REAL) and {n: (a, b, s) for n, a, b, s in k9.CONTRASTS} == cd.GAPS  # gözler ve karşılaştırmalar iki dosyada aynı tanım
    assert (cd.WRONG_STOPS, cd.J_STOPS) == (k9.STOPS, k9.STOPS_J)
    src = (Path(__file__).parents[1] / "analysis" / "capraz_denetim.py").read_text()
    assert "import k9_tablo" not in src and "from k9_tablo" not in src  # bağımsızlık: dört göz betiğinden de hiçbir şey alınmaz
    put(tmp_path, "org/Qwen3-0.6B-Base", "en_number", {"es_number": 0.5, "es_gender": 0.1, "tr_harmony": 0.02})
    put(tmp_path, "org/Qwen3-0.6B-Base", "es_number", {"en_number": 0.4, "es_gender": 0.2, "tr_harmony": 0.02})
    put(tmp_path, "org/mGPT", "en_number", {"es_number": 0.6, "es_gender": 0.05, "tr_harmony": 0.02})
    put(tmp_path, "org/mGPT", "es_gender", {"es_number": 0.3, "en_number": 0.1, "tr_harmony": 0.02})
    assert cd.quad_check(tmp_path) is None  # dört göz tablosu yokken denetim de yok
    doz.main(tmp_path)
    k9.main(tmp_path, min_seeds=2)
    q = cd.quad_check(tmp_path)
    assert q["ok"] and q["cells"] == 4 and q["different"] == 0 and not q["missing"] and q["max_abs_diff"] < 1e-9
    assert set(q["parts"]) == {"quadrants", "quadrants_j", "contrasts", "contrasts_j", "pairs", "leave_one_out"} and q["parts"]["quadrants"] == 4 * 6 and q["parts"]["contrasts"] == 4 * 9 and q["parts"]["contrasts_j"] == 4 * 8
    assert q["parts"]["pairs"] == 12 * 11  # 3 + 2 + 2 + 5 kural çifti (düzeltilen → bakılan), her birinde 11 sayı
    assert q["parts"]["leave_one_out"] == 7 * 8  # Qwen3 dışarıda: üç karşılaştırma kalır (iki tarafı da olan hücre yoksa satır yok); mGPT dışarıda: dördü de
    for m in ("gpt2", "openai-community/gpt2-large", "Qwen/Qwen3-0.6B-Base", "Qwen/Qwen3-1.7B-Base", "ai-forever/mGPT", "HuggingFaceTB/SmolLM2-360M", "ytu-ce-cosmos/turkish-gpt2-large",
              "microsoft/Phi-4-mini-instruct", "allenai/OLMo-2-0425-1B", "Finnish-NLP/gpt2-finnish", "datificate/gpt2-small-spanish",
              "openai-community/gpt2-medium", "Qwen/Qwen2.5-0.5B", "Qwen/Qwen2.5-1.5B", "Qwen/Qwen3-4B-Base", "BSC-LT/salamandra-2b"):
        assert cd.family_of(m) == doz.family(m), m  # aile kuralı iki dosyada ayrı ayrı yazılı, aynı sonucu veriyor
    assert cd.family_of("Qwen/Qwen2.5-0.5B") == cd.family_of("Qwen/Qwen2.5-1.5B") == "Qwen2.5" != cd.family_of("Qwen/Qwen3-4B-Base") and cd.family_of("BSC-LT/salamandra-2b") == "salamandra-2b"
    rows = cd.member_rows(cd.own_landmarks(tmp_path)[0])
    assert {r["kind"] for r in rows} == {"kardes", "dil:benzer", "ayni-dil:ilgisiz", "dil:ilgisiz"} and {r["rule"] for r in rows} == {"en_number", "es_number", "es_gender", "tr_harmony"}
    inner, outer = cd.quad_gap(rows, "dil:benzer", "dil:ilgisiz", True, cd.WRONG_STOPS), cd.quad_gap(rows, "dil:benzer", "dil:ilgisiz", False, cd.WRONG_STOPS)
    assert inner["n_cells"] == 2 and inner["n_b"] == 2 and outer["n_cells"] == 3 and outer["n_b"] == 5  # "aynı diğer dil": İngilizce düzeltilirken yalnız İspanyolca cinsiyet; İspanyolca düzeltilirken eşi yok
    assert cd.quad_gap(rows, "dil:benzer", "yok", False, cd.WRONG_STOPS) is None
    cd.main(tmp_path)
    out, md = json.loads((tmp_path / "capraz_denetim.json").read_text()), (tmp_path / "capraz_denetim.md").read_text()
    assert out["ok"] and out["quads"][0]["numbers"] == q["numbers"] and "## Dört göz (kuralın türü × dil)" in md and "None" not in md
    f = tmp_path / "k9_tablo.json"
    T = json.loads(f.read_text())
    T["contrasts"]["tür"]["at_peak"]["by_cell"]["diff"] += 1.0  # çözümlemenin yazdığı bir fark değişmiş olsun
    T["quadrants"][0]["damaged"] += 1  # bir sayım da
    next(r for r in T["pairs"] if (r["task"], r["rule"]) == ("en_number", "es_number"))["peak_max"] += 2.0  # kural çifti dökümünde bir sayı da
    next(r for r in T["leave_one_out"] if (r["left_out"], r["contrast"]) == ("mGPT", "tür"))["jloss_peak"]["diff"] -= 0.5  # bir aile dışarıda dökümünde bir sayı da
    del T["contrasts_j"]["dil"]  # bir karşılaştırma da çözümlemede eksik olsun
    f.write_text(json.dumps(T))
    bad = cd.quad_check(tmp_path)
    assert not bad["ok"] and bad["different"] == 4 and {b["field"] for b in bad["examples"]} == {"at_peak", "damaged", "peak_max", "jloss_peak"} and bad["missing"] == ["contrasts_j · dil: yalnız bu betikte"]

    with pytest.raises(SystemExit):
        cd.main(tmp_path)
    md = (tmp_path / "capraz_denetim.md").read_text()
    assert "EN AZ BİR SAYI FARKLI YA DA EKSİK" in md and "contrasts · tür · at_peak: bu betik" in md and "Eksik (`" in md
    k9.main(tmp_path, min_seeds=2)  # tablo yeniden üretilince denetim yine geçer; döküm taşımayan eski bir tabloda o bölüm karşılaştırılmaz ve hata sayılmaz
    assert cd.quad_check(tmp_path)["ok"]
    f.write_text(json.dumps({k: v for k, v in json.loads(f.read_text()).items() if k != "pairs"}))
    old = cd.quad_check(tmp_path)
    assert old["ok"] and "pairs" not in old["parts"] and old["numbers"] == q["numbers"] - 12 * 11


def test_a_forecast_source_missing_in_both_computations_is_not_an_error(tmp_path):
    """Bir öngörü kaynağı klasörde hiç yoksa (iki hesapta da sıfır grup) denetim bundan düşmez; ama bütün kaynakları boş olan klasör "aynı" sayılmaz; tek tarafta kalan grup yine yakalanır."""
    for m, sib, hu in (("org/Qwen3-0.6B-Base", 0.6, 0.3), ("org/mGPT", 0.9, 0.5)):
        p = _write(tmp_path, m, sib, hu)
        rec, Z = json.loads(p.read_text()), dict(np.load(p.with_suffix(".npz")))
        rec["lora_k"] = []
        for sd in rec["seeds"]:
            rec["seeds"][sd] = {}  # tek adımlık ön izleme hiç kaydedilmemiş
        p.write_text(json.dumps(rec))
        np.savez(p.with_suffix(".npz"), **{k: v for k, v in Z.items() if not k.startswith("lora1|")})
    doz.main(tmp_path)
    k = cd.check(tmp_path)
    assert k["ok"] and k["sources"]["lora1@0.5"]["groups"] == 0 and k["sources"]["prova@0.75"]["groups"] == 4
    cd.main(tmp_path)  # düşmez
    assert "| `lora1@0.5` | 0 | 0 | 0 | 0 |" in (tmp_path / "capraz_denetim.md").read_text()
    f = tmp_path / "doz_beceri.json"
    B = json.loads(f.read_text())
    B["forecast_rows"]["lora1@0.5"] = [dict(B["forecast_rows"]["prova@0.75"][0])]  # çözümlemede bu kaynağın bir satırı olsaydı: yalnız çözümlemede kalan grup
    f.write_text(json.dumps(B))
    assert not cd.check(tmp_path)["ok"]
    B["forecast_rows"] = {"lora1@0.5": [], "prova@0.75": []}  # hiçbir kaynakta karşılaştırılacak grup yok
    f.write_text(json.dumps(B))
    assert not cd.check(tmp_path)["ok"]


def test_a_count_that_differs_only_by_a_floating_point_tie_is_not_a_difference():
    """Bir sayım iki kodda yalnız kayan nokta eşitliği yüzünden ayrışabilir (son, en kötü anın tam yarısı; değer tam eşikte). Böyle bir fark sayılmaz ama adıyla yazılır;
    eşitlikle açıklanamayan fark yine fark sayılır (27 Aralık provasında zincir böyle bir eşitlikte durmuştu)."""
    row = lambda peak, end: {"kind": "k", "at_peak": peak, "at_end": end, "base": 1.0, "at_erase": 1.0, "at_peak_max": peak, "at_goal": 1.0} | {f: 1.0 for f in cd.J_FIELDS}
    half = 25.0 / 3  # 8,333…; yarısı 4,1666… ikili gösterimde tam yarı olmayabilir
    rows = [row(half * 2, half), row(30.0, 29.0), row(10.0, 2.0), row(4.0, 1.0)]
    base = cd.kind_summary(rows)
    with cd.edge(-cd.TIE):
        lo = cd.kind_summary(rows)
    with cd.edge(cd.TIE):
        hi = cd.kind_summary(rows)
    assert cd.EDGE == 0.0  # pay yalnız blok içinde geçerli
    assert (lo["damaged"], hi["damaged"]) == (2, 3) and base["damaged"] == 3  # üçüncü satır tam eşikte: eşitlik hariç sayılmaz, dahil sayılır
    assert lo["halved"] <= base["halved"] <= hi["halved"] and hi["halved"] - lo["halved"] >= 1  # birinci satır tam yarıda
    assert cd.between(2, lo["damaged"], hi["damaged"]) and cd.between(3, lo["damaged"], hi["damaged"]) and not cd.between(4, lo["damaged"], hi["damaged"]) and not cd.between(None, 1, 2)
    assert cd.ge(10.0, 10.0) and cd.le(5.0, 5.0) and not cd.lt(3.0, 3.0) and not cd.gt(0.0, 0.0)
    with cd.edge(cd.TIE):
        assert cd.lt(3.0, 3.0) and cd.gt(0.0, 0.0) and cd.ge(10.0 - 1e-12, 10.0)
    with cd.edge(-cd.TIE):
        assert not cd.ge(10.0, 10.0) and not cd.le(5.0, 5.0)
