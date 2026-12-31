"""Kart denetimi: komutlar özgün komutların aynısı mı; önceden yazılmış kuralın her koşulu ayrı ayrı yakalanıyor mu; geçersiz karşılaştırma geçmiyor mu?"""
import copy
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("kart_denetimi", ROOT / "tools" / "kart_denetimi.py")
kd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kd)

P = "NESTER_BELIRLI=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 "
LOG = (">>> " + P + "python experiments/k7_doz.py --seeds 0-2 --out results/dev/k9_rule_language --model Qwen/Qwen3-0.6B-Base --task en_number --panel-tasks es_number,es_gender,tr_harmony\nCIKIS 0\n"
       ">>> " + P + "python experiments/k7_doz.py --seeds 0-2 --out results/dev/k9_rule_language --model Qwen/Qwen3-0.6B-Base --task es_number --panel-tasks en_number,es_gender,tr_harmony\nCIKIS 0\n"
       ">>> " + P + "python experiments/k7_doz.py --seeds 0-2 --out results/dev/k9_rule_language --model ai-forever/mGPT --task en_number --panel-tasks es_number,es_gender,tr_harmony\nCIKIS 0\n")
KEYS = ("Qwen3-0.6B-Base|en_number|be_present", "mGPT|en_number|be_present")
LABELS = {"cells": {k: {"n": 9, "mean_abs_diff_peak": 0.4, "mean_abs_diff_end": 1.1, "pattern": {"a": True, "b": True, "c": True, "c2": True}, "pattern_holds": True} for k in KEYS}}
FORECASTS = {src: {k: {"n": 9, "mae": [5.3, 6.0]} for k in KEYS} for src in ("lora1@0.5", "prova@0.75")}


def test_commands_are_the_original_ones_with_only_the_folder_changed():
    cmds = kd.commands("h100", LOG)
    assert len(cmds) == 2 and all("--out results/dev/k10_gpu_check_h100 " in c and "k9_rule_language" not in c for c in cmds)
    originals = [x[4:] for x in LOG.splitlines() if x.startswith(">>> ")]
    assert [c.replace("k10_gpu_check_h100", "k9_rule_language") for c in cmds] == [originals[0], originals[2]]
    with pytest.raises(SystemExit, match="tek değil"):
        kd.commands("h100", LOG.replace("ai-forever/mGPT", "baska/model"))  # özgün komut günlükte yoksa uydurulmaz
    with pytest.raises(SystemExit, match="kart adı"):
        kd.out_dir("H100 80GB")
    real = kd.commands("g4")  # depodaki makine günlüğünde iki özgün komut da duruyor
    assert len(real) == 2 and all(c.startswith(P + "python experiments/k7_doz.py --seeds 0-2 --out results/dev/k10_gpu_check_g4 ") for c in real)


def test_rule_passes_when_all_three_conditions_hold_in_both_cells():
    rows = kd.decide(LABELS, FORECASTS)
    assert [r["tamam"] for r in rows] == [True, True, True] and "5,30 / 6,00" in rows[2]["ayrinti"] and "en kötü an 0,40, son 1,10" in rows[1]["ayrinti"]
    edge = copy.deepcopy(LABELS)
    edge["cells"][KEYS[0]]["mean_abs_diff_end"] = 2.3  # "aşmamalı": tam eşikte geçer
    assert kd.decide(edge, FORECASTS)[1]["tamam"]


BREAK = [  # (bozma, düşmesi gereken koşulun sırası)
    (lambda L, F: L["cells"][KEYS[1]].update(pattern_holds=False), 0),
    (lambda L, F: L["cells"].pop(KEYS[1]), 0),  # tek hücre: örüntü de fark da "iki hücrede" sağlanmış sayılmaz
    (lambda L, F: L["cells"][KEYS[0]].update(mean_abs_diff_peak=2.31), 1),
    (lambda L, F: L["cells"][KEYS[1]].update(mean_abs_diff_end=None), 1),
    (lambda L, F: F["prova@0.75"][KEYS[0]].update(mae=[5.0, 7.3]), 2),  # tam 2,3 puan ayrışma: "az" değil
    (lambda L, F: F["lora1@0.5"][KEYS[1]].update(mae=[5.0, None]), 2),
    (lambda L, F: F["lora1@0.5"].pop(KEYS[1]), 2),
]


@pytest.mark.parametrize("i", range(len(BREAK)))
def test_each_broken_condition_is_caught(i):
    change, which = BREAK[i]
    L, F = copy.deepcopy(LABELS), copy.deepcopy(FORECASTS)
    change(L, F)
    rows = kd.decide(L, F)
    assert not rows[which]["tamam"]
    assert not kd.decide({}, {})[0]["tamam"] and not kd.decide({}, {})[2]["tamam"]


def _cell(card="NVIDIA H100 80GB HBM3", **over):
    m = {"code_sha256": "47f1bc9bd64fea14", "precision": "32", "deterministic": True, "data_seed": "bench-v1", "device": card} | over
    return {"manifest": m, "seeds": {"0": {}, "1": {}, "2": {}}, "finished_utc": "2026-12-28T01:00:00+00:00"}


def _folders(tmp_path, new_cells):
    base, new = tmp_path / "a", tmp_path / "b"
    base.mkdir(parents=True), new.mkdir(parents=True)
    for (model, task), rec in zip(kd.CELLS, new_cells):
        (base / f"{kd.stem(model, task)}.json").write_text(json.dumps(_cell("NVIDIA A100-SXM4-40GB")))
        if rec is not None:
            (new / f"{kd.stem(model, task)}.json").write_text(json.dumps(rec))
            (new / f"{kd.stem(model, task)}.npz").write_bytes(b"x")
    return base, new


def test_comparison_is_valid_only_for_complete_cells_run_under_the_same_conditions(tmp_path):
    assert all(r["tamam"] for r in kd.validity(*_folders(tmp_path / "1", [_cell(), _cell()])))
    half = _cell()
    half["seeds"].pop("2")
    cases = [[_cell(), None], [_cell(), half], [_cell(), _cell(code_sha256="0000")], [_cell(), _cell(precision="16")], [_cell(), _cell(deterministic=False)], [_cell(), _cell(data_seed="başka")]]
    for n, new_cells in enumerate(cases):
        rows = kd.validity(*_folders(tmp_path / f"c{n}", new_cells))
        assert [r["tamam"] for r in rows] == [True, False]
    unfinished = _cell()
    unfinished["finished_utc"] = None
    assert not kd.validity(*_folders(tmp_path / "u", [unfinished, _cell()]))[0]["tamam"]


def test_report_states_the_decision_in_the_words_of_the_rule():
    rec = {"kart": "h100", "an_utc": "2026-12-28T01:00:00+00:00", "taban": kd.BASE, "klasor": kd.out_dir("h100"), "kartlar": ["NVIDIA H100 80GB HBM3"], "gecerlilik": [],
           "kosullar": kd.decide(LABELS, FORECASTS), "ham": {"path": {"numbers": 10, "max_abs_diff": 1.2}}, "gecti": True}
    md = kd.markdown(rec)
    assert "GEÇTİ: bu iki hücrede kartın türü sonucu tohum farkından fazla oynatmadı" in md and "preregistration/sapmalar.md" in md and "düzeltmenin yolu (kısa prova dahil): 10 sayı, en büyük mutlak fark 1,2" in md
    assert "**Karar: GEÇMEDİ: asıl deney bu kartta koşulmaz.**" in kd.markdown(rec | {"gecti": False})
    text = (ROOT / "preregistration" / "sapmalar.md").read_text(encoding="utf-8")  # eşik ve hücreler kayıttaki kuralla aynı
    assert "2,3 puan" in text and "Qwen/Qwen3-0.6B-Base · en_number" in text and "ai-forever/mGPT · en_number" in text and kd.LIMIT == 2.3
