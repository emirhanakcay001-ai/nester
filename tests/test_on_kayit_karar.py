"""Ön kayıt kararları: hüküm, önceden yazılmış kuralın sayıya dökülmüş hâlinden çıkar; sınır durumları ve eksik tablolar."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).parents[1]


def load():
    spec = importlib.util.spec_from_file_location("on_kayit_karar", ROOT / "analysis" / "on_kayit_karar.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ok = load()


def decide(root: Path, plan: Path = Path("/boyle-bir-ayar-dosyasi-yok.toml")) -> dict:
    """Testler asıl ayar dosyasına bakmasın: planlanan hücre dökümü ayrı testte, geçici bir ayar dosyasıyla sınanır."""
    return ok.decide(root, plan=plan)


def grp(kind: str, rule: str, peak: float, end: float | None = None) -> dict:
    return {"panel": kind, "kind": kind, "rule": rule, "at_peak": peak, "at_end": peak if end is None else end}


def cell(model: str, task: str, *groups: dict) -> dict:
    return {"model": model, "task": task, "family": model, "groups": list(groups)}


def con(diffs: list[float], lo: float, name: str = "x") -> dict:
    d = sum(diffs) / len(diffs)
    return {"n_cells": len(diffs), "cells": [{"cell": f"h{i}", "at_peak": v} for i, v in enumerate(diffs)], "at_peak": {"by_cell": {"diff": d, "lo": lo, "hi": d + (d - lo)}}}


def table(models: int = 3, en_es: float = 60.0, es_en: float = 20.0, same_kind_gap: float = 40.0, lang_gap: float = 12.0, lo_kind: float = 20.0, lo_lang: float = 4.0) -> dict:
    """Her modelde E1, E2, E3 hücreleri olan uydurma bir dört göz tablosu."""
    cells = []
    for i in range(models):
        m = f"m{i}"
        cells += [cell(m, "en_number", grp("kardes", "en_number", 90), grp("dil:benzer", "es_number", en_es, en_es - 8), grp("dil:ilgisiz", "es_gender", en_es - same_kind_gap), grp("dil:ilgisiz", "tr_harmony", 2)),
                  cell(m, "es_number", grp("kardes", "es_number", 70), grp("dil:benzer", "en_number", es_en, es_en - 9), grp("ayni-dil:ilgisiz", "es_gender", 2 + lang_gap), grp("dil:ilgisiz", "tr_harmony", 2)),
                  cell(m, "es_gender", grp("kardes", "es_gender", 60), grp("ayni-dil:ilgisiz", "es_number", 2 + lang_gap), grp("dil:ilgisiz", "en_number", 2), grp("dil:ilgisiz", "tr_harmony", 2))]
    j = {"n_cells": models, "jloss_peak": {"by_cell": {"diff": 1.0, "lo": 0.5, "hi": 1.5}}}
    return {"models": [f"m{i}" for i in range(models)], "n_cells": len(cells), "cells": cells,
            "contrasts": {"tür": con([en_es - 2] * models + [es_en - 2] * models, lo_kind), "tür-içi": con([same_kind_gap] * models, lo_kind), "dil": con([lang_gap] * (2 * models), lo_lang)},
            "contrasts_j": {"tür": j, "tür-içi": j, "dil": j},
            "quadrants": [{"kind": "dil:ilgisiz", "n": 5 * models, "n_cells": 3 * models, "damaged": 0, "at_peak": {"by_cell": {"mean": 4.0, "lo": 2.0, "hi": 6.0}}}]}


def root_with(tmp_path: Path, t: dict | None, locked: dict | None = None, bench: str | None = None) -> Path:
    (tmp_path / "dose").mkdir(exist_ok=True)
    if t is not None:
        (tmp_path / "dose" / "k9_tablo.json").write_text(json.dumps(t))
    if locked is not None:
        (tmp_path / "dose" / "kilitli_sinama.json").write_text(json.dumps(locked))
    if bench is not None:
        (tmp_path / "karsitlik.csv").write_text(bench)
    return tmp_path


def test_counting_rule_boundaries():
    assert [ok.most(n) for n in (2, 3, 4, 5, 6, 10)] == [2, 2, 3, 4, 4, 7] and [ok.few(n) for n in (2, 3, 4, 5, 6, 10)] == [0, 1, 1, 1, 2, 3]
    assert ok.by_count(3, 4) == ok.YES and ok.by_count(2, 4) == ok.MIXED and ok.by_count(1, 4) == ok.NO and ok.by_count(1, 1) == ok.NONE
    assert ok.by_count(4, 4, extra=False) == ok.MIXED and ok.by_count(0, 4, extra=False) == ok.NO  # ek koşul tutmazsa "doğrulandı" denmez
    assert ok.by_count(11, 14, need=12) == ok.MIXED and ok.by_count(12, 14, need=12) == ok.YES


def test_all_hypotheses_hold_on_a_clean_table(tmp_path):
    K = decide(root_with(tmp_path, table()))
    H = K["hypotheses"]
    assert [H[k]["verdict"] for k in ("D1", "D2", "D3", "D4", "D5", "D6", "D7")] == [ok.YES] * 7 and H["D9"]["verdict"] == ok.NONE and H["D9"]["n"] == 0  # ünlü uyumu hücresi yok
    assert H["D1"]["n"] == 9 and H["D2"]["n"] == 6 and H["D3"]["n"] == 3 and H["D4"]["n"] == 6 and H["D5"]["n"] == 3 and H["D6"]["n"] == 6
    assert H["D3"]["units_agree"] == "aynı" and H["D8a"]["verdict"] == ok.NONE and K["bench"]["cells"] == [] and K["have"] == {"k9_tablo": True, "kilitli_sinama": False, "karsitlik": False}
    md = ok.markdown(K)
    assert "| D3 |" in md and "**doğrulandı**" in md and "Eksik tablolar: kilitli_sinama, karsitlik" in md and "Takımın karşıtlık tablosu yok" in md


def test_each_rule_can_fail_or_be_mixed(tmp_path):
    H = decide(root_with(tmp_path, table(en_es=60, es_en=5)))["hypotheses"]  # ters yön bozulmuyor: 6 hücrenin 3'ü
    assert H["D2"]["verdict"] == ok.MIXED and H["D2"]["ok"] == 3 and H["D5"]["verdict"] == ok.YES and H["D6"]["n"] == 3
    H = decide(root_with(tmp_path, table(en_es=6, es_en=5)))["hypotheses"]  # hiçbir yönde sızma yok
    assert H["D2"]["verdict"] == ok.NO and H["D5"]["verdict"] == ok.NO and H["D6"]["verdict"] == ok.NONE
    H = decide(root_with(tmp_path, table(lo_kind=-1.0)))["hypotheses"]  # hücrelerin hepsi eşiği geçiyor ama aralık sıfırı içeriyor
    assert H["D3"]["verdict"] == ok.MIXED and H["D2"]["verdict"] == ok.MIXED and H["D3"]["units_agree"] == "birime bağlı"
    H = decide(root_with(tmp_path, table(same_kind_gap=4.0, lo_kind=1.0)))["hypotheses"]  # fark artı ama hiçbir hücrede 10 puan değil
    assert H["D3"]["verdict"] == ok.NO and H["D3"]["ok"] == 0
    H = decide(root_with(tmp_path, table(lang_gap=1.0, lo_lang=-0.5)))["hypotheses"]
    assert H["D4"]["verdict"] == ok.NO
    t = table(en_es=20, es_en=60)  # yön ters
    H = decide(root_with(tmp_path, t))["hypotheses"]
    assert H["D5"]["verdict"] == ok.NO and H["D5"]["reversed"] == 3 and H["D5"]["ok"] == 0
    t = table()
    t["cells"][0]["groups"][1]["at_peak"] = 20.0  # bir modelde iki yön eşit: 3 modelin 2'sinde fark var, ters yön yok
    D5 = decide(root_with(tmp_path, t))["hypotheses"]["D5"]
    assert D5["ok"] == 2 and D5["reversed"] == 0 and D5["verdict"] == ok.YES
    t = table(models=4)
    t["cells"][0]["groups"][1]["at_peak"] = 5.0  # dört modelin üçünde fark var, ama birinde ters yön 10 puandan büyük: çoğunluk yetmez
    D5 = decide(root_with(tmp_path, t))["hypotheses"]["D5"]
    assert D5["ok"] == 3 and D5["reversed"] == 1 and D5["verdict"] == ok.MIXED
    t = table()
    t["quadrants"][0]["at_peak"]["by_cell"] = {"mean": 9.0, "lo": 6.0, "hi": 12.0}
    assert decide(root_with(tmp_path, t))["hypotheses"]["D7"]["verdict"] == ok.MIXED
    t["quadrants"][0]["at_peak"]["by_cell"] = {"mean": 14.0, "lo": 11.0, "hi": 17.0}
    assert decide(root_with(tmp_path, t))["hypotheses"]["D7"]["verdict"] == ok.NO
    t = table()
    for c in t["cells"]:
        for g in c["groups"]:
            if g["kind"] == "kardes" and c["model"] != "m0":
                g["at_peak"] = 5.0  # dokuz hücrenin üçünde yayılma var
    assert decide(root_with(tmp_path, t))["hypotheses"]["D1"]["verdict"] == ok.NO
    t = table()
    t["cells"][0]["groups"][0]["at_peak"] = 5.0
    t["cells"][1]["groups"][0]["at_peak"] = 5.0  # 9'un 7'si: beşte dördün (8) altında, üçte birin (3) üstünde
    assert decide(root_with(tmp_path, t))["hypotheses"]["D1"]["verdict"] == ok.MIXED


def test_vowel_harmony_cells_have_their_own_rule_without_an_interval(tmp_path):
    t = table()
    t["cells"] += [cell("m0", "tr_harmony", grp("kardes", "tr_harmony", 70), grp("dil:benzer", "hu_harmony", 25, 12), grp("dil:ilgisiz", "en_number", 2)),
                   cell("m0", "hu_harmony", grp("kardes", "hu_harmony", 70), grp("dil:benzer", "tr_harmony", 14, 9), grp("dil:ilgisiz", "en_number", 2))]
    H = decide(root_with(tmp_path, t))["hypotheses"]
    assert H["D9"]["verdict"] == ok.YES and H["D9"]["n"] == 2 and H["D9"]["interval"] is None and H["D2"]["n"] == 6 and H["D6"]["n"] == 8 and H["D1"]["n"] == 11
    t["cells"][-1]["groups"][1]["at_peak"] = 4.0
    assert decide(root_with(tmp_path, t))["hypotheses"]["D9"]["verdict"] == ok.MIXED
    t["cells"][-2]["groups"][1]["at_peak"] = 4.0
    assert decide(root_with(tmp_path, t))["hypotheses"]["D9"]["verdict"] == ok.NO
    assert "| D9 |" in ok.markdown(decide(root_with(tmp_path, t)))


def test_recovery_counts_only_damaged_groups(tmp_path):
    t = table(en_es=60, es_en=30)
    for c in t["cells"]:
        for g in c["groups"]:
            if g["kind"] == "dil:benzer" and c["task"] == "es_number":
                g["at_end"] = g["at_peak"] - 1.0  # ters yönde geri gelme yok
    D6 = decide(root_with(tmp_path, t))["hypotheses"]["D6"]
    assert D6["n"] == 6 and D6["ok"] == 3 and D6["verdict"] == ok.MIXED


def test_forecast_and_bench_verdicts(tmp_path):
    lock = lambda lo, hi: {"n": 30, "n_cells": 6, "erase": {"wrong": {"mae_forecast": 5.0, "mae_prior": 7.0, "mae_nochange": 14.0, "vs_prior": {"by_cell": {"diff": 2.0, "lo": lo, "hi": hi}}}}}
    bench = "model,n_params,task,siblings,contrast,k,seeds,estimate,lo,hi,geometry_only\nm,1,en_number,5,spread,0,5,0.99,0.98,1.0,0.9\nm,1,en_number,5,own,16,5,0.8,0.6,1.0,\nm,1,en_number,5,spill,16,5,0.05,0.02,0.08,\n"
    K = decide(root_with(tmp_path, table(), {"prova@0.75": lock(0.4, 3.6), "lora1@0.5": lock(-0.7, 2.0)}, bench))
    assert K["hypotheses"]["D8a"]["verdict"] == ok.HELD and K["hypotheses"]["D8b"]["verdict"] == ok.UNCLEAR
    assert [K["bench"]["cells"][0][k] for k in ("B1", "B2", "B3")] == [ok.YES] * 3 and "| m | en_number | **doğrulandı**" in ok.markdown(K)
    K = decide(root_with(tmp_path, table(), {"prova@0.75": lock(-3.0, -0.5)}, bench.replace("0.05,0.02,0.08", "0.5,0.3,0.7").replace("0.99,0.98,1.0", "0.6,0.4,0.8").replace("0.8,0.6,1.0", "0.1,-0.2,0.4")))
    assert K["hypotheses"]["D8a"]["verdict"] == ok.FAILED and [K["bench"]["cells"][0][k] for k in ("B1", "B2", "B3")] == [ok.NO] * 3


def test_missing_tables_give_no_verdict_and_do_not_crash(tmp_path):
    K = decide(root_with(tmp_path, None))
    assert all(h["verdict"] == ok.NONE for h in K["hypotheses"].values()) and K["n_cells"] == 0
    ok.main(tmp_path)
    assert json.loads((tmp_path / "karar.json").read_text())["constants"] == {"BIG": 10.0, "SMALL": 3.0, "MIN_N": 2, "MIN_PRIMARY": 3, "SPREAD_MIN": 0.8, "SPREAD_LO": 0.5} and (tmp_path / "karar.md").is_file()
    one = table(models=1)
    H = decide(root_with(tmp_path, one))["hypotheses"]
    assert H["D5"]["verdict"] == ok.NONE and H["D3"]["verdict"] == ok.NONE and H["D1"]["verdict"] == ok.YES  # tek modelle karşılaştırma hükmü verilmez


def test_thresholds_match_the_analysis_code():
    """Eşikler çözümleme kodundaki etiket eşikleriyle aynı olmalı (iki ayrı dosyada yazılı)."""
    import sys

    sys.path.insert(0, str(ROOT / "analysis"))
    import doz

    assert (ok.SMALL, ok.BIG) == tuple(doz.WARN_PP)


def test_primary_hypotheses_need_three_cells(tmp_path):
    """Birincil hipotezlerde (D3, D4) iki hücreyle hüküm verilmez: özyükleme aralığı o iki değerin arasından ibarettir. İkincil sayım hükümleri iki hücreyle verilebilir."""
    two = table(models=2)
    H = decide(root_with(tmp_path, two))["hypotheses"]
    assert H["D3"]["verdict"] == ok.NONE and H["D3"]["n"] == 2 and H["D3"]["min_n"] == 3 and H["D4"]["verdict"] == ok.YES and H["D4"]["n"] == 4 and H["D5"]["verdict"] == ok.YES
    assert "hüküm için en az 3 hücre gerekir" in ok.markdown(decide(root_with(tmp_path, two)))
    assert decide(root_with(tmp_path, table(models=3)))["hypotheses"]["D3"]["verdict"] == ok.YES


def test_planned_cells_are_listed_with_what_happened_to_them(tmp_path):
    """Ayar dosyasında planlanan her hücre için: tabloda mı, değilse neden; tabloda olup paneli eksik olan da yazılır."""
    plan = tmp_path / "ayar.toml"
    plan.write_text('[doz]\nhucreler = ["org/m0 | en_number | es_number,es_gender,tr_harmony,hu_harmony | ters", "org/m0 | es_number | en_number | ters", "org/acilmadi | en_number | es_number | ters",\n'
                    ' "org/ongoru | en_number | es_number | ters", "org/giremedi | en_number | es_number | ters", "org/m0 | en_number | es_number | ters | lora:beta=0"]\ntohum_sayisi = 3\n', encoding="utf-8")
    root = root_with(tmp_path, table(models=1))
    (root / "dose" / "ongoru_en_number_ters.json").write_text(json.dumps({"stages": [{"evre": "ongoru"}]}))
    (root / "dose" / "giremedi_en_number_ters.json").write_text(json.dumps({"stages": [{"evre": "ongoru"}, {"evre": "yol"}]}))
    (root / "_kosamadi.json").write_text(json.dumps({"results/bench-confirm/dose/acilmadi_en_number_ters.json": {"neden": "model açılamadı"}}))
    K = decide(root, plan)
    got = {c["cell"]: c for c in K["plan"]}
    assert list(got) == ["m0|en_number", "m0|es_number", "acilmadi|en_number", "ongoru|en_number", "giremedi|en_number"]  # başka tarifli hücre bu dökümde yok
    assert got["m0|en_number"]["status"] == "tabloda" and got["m0|en_number"]["missing_panels"] == ["hu_harmony"] and got["m0|es_number"]["missing_panels"] == []
    assert got["acilmadi|en_number"]["status"] == "koşamadı (model açılamadı)" and got["ongoru|en_number"]["status"].startswith("yalnız öngörü") and got["giremedi|en_number"]["status"].startswith("tabloda yok")
    md = ok.markdown(K)
    assert "## Planlanan hücreler" in md and "planlanan doz hücresi: 5; tabloya giren: 2" in md and "| m0|en_number | tabloda | hu_harmony |" in md
    (root / "_kosamadi.json").unlink()
    assert {c["cell"]: c["status"] for c in decide(root, plan)["plan"]}["acilmadi|en_number"] == "kayıt yok"
    assert decide(root)["plan"] == []  # ayar dosyası yoksa döküm de yok


def test_page_is_written_for_every_shape_of_table(tmp_path):
    """Sayfa, tablonun her biçiminde yazılabilmeli: tek hücre, tek model, yalnız bir hücre türü, grubu olmayan hücre (27 Aralık provasında tek hücreli ikincil hipotezde çökmüştü)."""
    import itertools

    full = table(models=3)
    full["cells"] += [cell("m0", "tr_harmony", grp("kardes", "tr_harmony", 70), grp("dil:benzer", "hu_harmony", 25, 12), grp("dil:ilgisiz", "en_number", 2)),
                      cell("g", "en_number", grp("kardes", "en_number", 90)), cell("bos", "en_number")]
    seen = set()
    for keep in itertools.chain.from_iterable(itertools.combinations(range(len(full["cells"])), r) for r in (1, 2, 3)):
        t = {**full, "cells": [full["cells"][i] for i in keep]}
        for drop_contrasts, drop_quads in ((False, False), (True, False), (False, True)):
            v = {**t, "contrasts": {} if drop_contrasts else t["contrasts"], "contrasts_j": {} if drop_contrasts else t["contrasts_j"], "quadrants": [] if drop_quads else t["quadrants"]}
            K = decide(root_with(tmp_path, v))
            md = ok.markdown(K)
            assert md.count("| D") >= 10 and "Traceback" not in md
            seen |= {h["verdict"] for h in K["hypotheses"].values()}
    assert {ok.YES, ok.NONE} <= seen  # tarama hem hüküm verilen hem verilemeyen biçimleri kapsıyor
    one = table(models=1)
    one["cells"].append(cell("m0", "tr_harmony", grp("kardes", "tr_harmony", 70), grp("dil:benzer", "hu_harmony", 25, 12)))  # tek ünlü uyumu hücresi: D9 için bir hücre yetmez
    md = ok.markdown(decide(root_with(tmp_path, one)))
    assert "hüküm için en az 2 hücre gerekir" in md and "hüküm için en az 3 hücre gerekir" in md
