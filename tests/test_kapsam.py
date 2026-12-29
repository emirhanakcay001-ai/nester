"""Kapsam tablosu: kurulabilirlik yalnız belirteçleyiciden, durum yalnız koşucunun yazdığı kayıtlardan çıkar."""
import json

import pytest

from analysis.kapsam import TASKS, buildable, harita_commands, harita_coverage, markdown, screening_commands, status, table
from nester.rules import RULES


def suffix_tokenizer(key: str):
    """Kuralın eklerini tek belirteç sayan, geri kalanı harf harf bölen uyduruk belirteçleyici."""
    ids = {v: 10_000 + i for i, v in enumerate(sorted({x for t in RULES[key].targets for x in (t.one, t.zero)}, key=len, reverse=True))}

    def enc(s: str) -> list[int]:
        for v, i in ids.items():
            if s.endswith(v):
                return [ord(c) for c in s[: -len(v)]] + [i]
        return [ord(c) for c in s]

    return enc


def test_character_tokenizer_cannot_build_any_task():
    r = buildable("tr_harmony", lambda s: [ord(c) for c in s])
    assert not r["ok"] and "tek belirteç" in r["reason"]


@pytest.mark.parametrize("key", ["tr_harmony", "fi_harmony"])
def test_suffix_tokenizer_builds_with_touched_form_first(key):
    r = buildable(key, suffix_tokenizer(key))
    assert r["ok"] and r["forms"][0] == RULES[key].fit_target and len(r["forms"]) >= 2


def test_status_follows_measurement_not_assumption():
    ok, no = {"ok": True, "forms": ["a", "b"]}, {"ok": False, "reason": "x"}
    assert status(no, None, 0.5) == "kurulamaz" and status(ok, None, 0.5) == "taranmadı"
    assert status(ok, {"j_touched": 0.49, "j": [0.49, 0.9]}, 0.5) == "bilmiyor" and status(ok, {"j_touched": 0.5, "j": [0.5, 0.6]}, 0.5) == "biliyor"
    assert status(ok, {"j_touched": 0.59, "j": [0.59, -0.04, -0.05]}, 0.5) == "tek biçim"  # tek bir biçimde alışkanlık: yayılma ölçülemez
    assert status(ok, {"j_touched": 0.0, "j": [0.0, 0.0], "nan": True}, 0.5) == "ölçülemedi"  # NaN yüzünden J = 0 görünen hücre "bilmiyor" sayılmaz


def cell(j: float, jobs: int, expected: int = 45) -> dict:
    return {"root": "kök", "forms": ["a", "b"], "j": [j, j - 0.1], "j_touched": j, "j_min": j - 0.1, "accuracy_touched": 0.9, "jobs": jobs, "expected": expected, "code": "abc", "precision": "16"}


def test_table_marks_complete_partial_and_screened_cells():
    ok = {"ok": True, "forms": ["a", "b"]}
    build = {"org/M": {k: ok for k in TASKS} | {"fi_harmony": {"ok": False, "reason": "tek belirteç değil"}}}
    run = {"M/en_number": cell(0.98, 45), "M/tr_harmony": cell(0.8, 26)}
    screen = {"M/hu_harmony": cell(0.9, 1), "M/es_gender": cell(0.1, 1)}
    row = table(build, run, screen)["org/M"]
    assert row["en_number"]["run"] == "tam" and row["tr_harmony"]["run"] == "yarım 26/45"
    assert row["hu_harmony"] == {"status": "biliyor", "j_touched": 0.9, "j_min": 0.8, "n_forms": 2, "n_known": 2, "run": "koşmadı"}
    assert row["es_gender"]["status"] == "bilmiyor" and "run" not in row["es_gender"]
    assert row["fi_harmony"] == {"status": "kurulamaz", "reason": "tek belirteç değil"} and row["en_sentiment"] == {"status": "taranmadı"} == row["es_number"]
    md = markdown({"org/M": row}, 0.5)
    assert "**tam** (J +0,98)" in md and "bilmiyor (J +0,10)" in md and "kurulamaz" in md
    assert screening_commands({"org/M": row}, "çıktı") == ["python -m nester.bench.run --models org/M --tasks es_number,en_sentiment --editors none --seeds 0 --out çıktı"]


def test_collect_reads_session_files_written_by_the_runner(tmp_path):
    pytest.importorskip("torch")
    from analysis.kapsam import collect

    d = tmp_path / "M" / "tr_harmony"
    d.mkdir(parents=True)
    names = ["plural", "ablative"]
    (d / "_session.json").write_text(json.dumps({"key": {"code": "abc", "precision": "16"}, "forms": [{"name": n} for n in names],
                                                 "base_j": {"plural": 0.8, "ablative": 0.6}, "accuracy": {"plural": 0.9, "ablative": 0.8}}))
    (d / "none__s0.json").write_text("{}")
    (d / "lora__s0.json").write_text("{}")
    bad = tmp_path / "kötü" / "M" / "tr_harmony"
    bad.mkdir(parents=True)
    (bad / "_session.json").write_text(json.dumps({"key": {"code": "abc", "precision": "16"}, "forms": [{"name": n} for n in names], "base_j": {"plural": 0.0, "ablative": 0.0},
                                                   "accuracy": {"plural": 0.9, "ablative": 0.8}, "base_sep": {"plural": float("nan"), "ablative": float("nan")}}))
    for n in ("none__s0", "lora__s0", "random__s0"):
        (bad / f"{n}.json").write_text("{}")
    assert collect([tmp_path / "kötü"])["M/tr_harmony"]["nan"] is True
    assert collect([tmp_path / "kötü", tmp_path])["M/tr_harmony"]["nan"] is False  # sayı olmayan kayıt, sağlam kaydın önüne geçmez
    other = tmp_path / "yeni" / "M" / "tr_harmony"
    other.mkdir(parents=True)
    (other / "_session.json").write_text((d / "_session.json").read_text())
    for n in ("lora__s0", "lora__s1", "random__s1"):
        (other / f"{n}.json").write_text("{}")
    both = collect([tmp_path, tmp_path / "yeni"])["M/tr_harmony"]
    assert both["jobs"] == 4 and len(both["roots"]) == 2  # iki kökteki işlerin birleşimi: none s0, lora s0, lora s1, random s1
    c = collect([tmp_path])["M/tr_harmony"]
    assert c["j_touched"] == 0.8 and c["j_min"] == 0.6 and c["j"] == [0.8, 0.6] and c["jobs"] == 2 and c["expected"] == 25 and c["code"] == "abc"


def test_harita_matrix_edits_every_known_rule_once_with_the_others_as_panels():
    known, no = {"status": "biliyor"}, {"status": "bilmiyor"}
    tab = {"org/A": {k: no for k in TASKS} | {"tr_harmony": known, "hu_harmony": known, "en_sentiment": known}, "org/B": {k: no for k in TASKS} | {"en_number": known}}
    cmds = harita_commands(tab, "çıktı", half=("org/B",))
    assert cmds == ["python experiments/k3_harita.py --model org/A --task tr_harmony --seeds 0-2 --out çıktı --panel-tasks hu_harmony",
                    "python experiments/k3_harita.py --model org/A --task hu_harmony --seeds 0-2 --out çıktı --panel-tasks tr_harmony",
                    "python experiments/k3_harita.py --model org/B --task en_number --seeds 0-2 --out çıktı --half"]


def test_harita_coverage_counts_seeds_and_panels(tmp_path):
    known, no = {"status": "biliyor"}, {"status": "bilmiyor"}
    tab = {"org/A": {k: no for k in TASKS} | {"tr_harmony": known, "hu_harmony": known, "en_sentiment": known}}
    (tmp_path / "A_tr_harmony_ters.json").write_text(json.dumps({"seeds": {"0": {}, "1": {}, "2": {}}, "panels": {"kardes": {}, "dil:hu_harmony": {}, "denetim:hu_harmony": {}}}))
    md = harita_coverage(tab, tmp_path)
    assert "| A | · | 3 tohum · 1 kural | **koşmadı** | · | · |" in md and "Koşan hücre: 1 / 2." in md  # ürün yorumu harita görevi değildir
