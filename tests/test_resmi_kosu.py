"""Koşu yardımcısı: bölükler ön kayıttaki yan yana düzeni izliyor mu; meşgul makineye kuyruk konuyor mu; birim kuralı doğru yerde mi duruyor?"""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("resmi_kosu", ROOT / "tools" / "resmi_kosu.py")
rk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rk)

P = "NESTER_BELIRLI=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 "


def _official():
    sys.path.insert(0, str(ROOT / "tools"))
    ep_spec = importlib.util.spec_from_file_location("ekran_karti_provasi", ROOT / "tools" / "ekran_karti_provasi.py")
    ep = importlib.util.module_from_spec(ep_spec)
    ep_spec.loader.exec_module(ep)
    return ep.official()[0]


class Fake:
    """Sahte Colab aracı: sayaç, bakiye ve bölük çağrılarını kaydeder."""

    def __init__(self, done=0, total=0, units="463.11"):
        self.done, self.total, self.units, self.blocks = done, total, units, []

    def poll_code(self):
        return "say"

    def remote(self, code, timeout=45):
        return f"SAY {self.done} {self.total}"

    def parse_poll(self, r):
        _, a, b = r.split()
        return int(a), int(b)

    def cli(self, *args, timeout=40):
        return f"Current balance: {self.units} compute units\nUsage rate: 9.59/hr\nActive assignments: 1\n"

    def run_blocks(self, cmds, spec, done, every):
        self.blocks.append((list(cmds), spec, done))
        self.done = self.total = done + len(cmds)
        return self.done


def test_blocks_follow_the_registered_parallelism_for_the_real_commands():
    cmds = _official()
    assert rk.spec(rk.blocks(cmds["ongoru"])) == "9:3,3:2,3:1"  # 15 öngörü: küçük modeller üçer, salamandra ikişer, Qwen3-4B tek
    assert rk.spec(rk.blocks(cmds["egitim"])) == "10:3,3:2,3:1"  # sınama takımı + 15 yol
    assert [rk.width(c) for c in cmds["egitim"][:1]] == [3] and "nester.bench.run" in cmds["egitim"][0]
    assert rk.width("python x.py --model BSC-LT/salamandra-2b --task a") == 2 and rk.width("python x.py --model Qwen/Qwen3-4B-Base") == 1 and rk.width("python x.py") == 3
    text = (ROOT / "preregistration" / "on_kayit.md").read_text(encoding="utf-8")  # düzen ön kayıttaki cümleyle aynı
    assert "Küçük modellerin hücreleri üçer üçer yan yana, salamandra-2b ikişer, Qwen3-4B tek başına koşar" in text and "en az 8 birim" in text
    assert rk.MIN_UNITS == 8.0 and rk.DEFAULT_WIDTH == 3


def test_command_lines_are_taken_from_the_tool_output_only():
    out = ("1. evre: eğitimden ÖNCEKİ öngörüler (yalnız özgün modele bakılır)\n\n" + P + "python experiments/k7_doz.py --model a/b --evre ongoru\npython analysis/radar.py ongoru x\n\n"
           "Bitince: python tools/colab.py al  →  git add x && git commit -m 'Öngörüler' && git push  →  python tools/resmi_deney.py egit\n")
    assert rk.command_lines(out) == [P + "python experiments/k7_doz.py --model a/b --evre ongoru", "python analysis/radar.py ongoru x"]


def test_queue_runs_block_by_block_and_refuses_a_busy_machine():
    cmds = _official()["ongoru"]
    f = Fake(done=3, total=3)  # makinede daha önce 3 komut bitmiş (ör. prova)
    done, left = rk.queue(f, cmds)
    assert (done, left) == (18, []) and [(len(c), s, d) for c, s, d in f.blocks] == [(9, "9:3", 3), (3, "3:2", 12), (3, "3:1", 15)]
    assert [c for b in f.blocks for c in b[0]] == cmds  # sıra değişmez, komut eksilmez
    with pytest.raises(SystemExit, match="süren ya da bekleyen komut var"):
        rk.queue(Fake(done=2, total=5), cmds)


def test_unit_rule_stops_only_the_largest_model_and_only_below_the_threshold():
    cmds = _official()["egitim"]
    rich, said = Fake(done=18, total=18, units="120.5"), []
    done, left = rk.queue(rich, cmds, rk.unit_gate(rich, lambda *a, **k: said.append(a[0])))
    assert left == [] and done == 34 and len(said) == 1 and "120.50 birim" in said[0] and "koşuyor" in said[0]  # yalnız Qwen3-4B bölüğünden önce sorulur
    poor = Fake(done=18, total=18, units="7.99")
    done, left = rk.queue(poor, cmds, rk.unit_gate(poor, lambda *a, **k: None))
    assert done == 31 and len(left) == 3 and all("Qwen/Qwen3-4B-Base" in c for c in left) and [s for _, s, _ in poor.blocks] == ["10:3", "3:2"]
    assert rk.balance(Fake(units="1,463.11")) == 1463.11
    edge = Fake(done=0, total=0, units="8.00")
    assert rk.queue(edge, cmds[-3:], rk.unit_gate(edge, lambda *a, **k: None))[1] == []  # tam eşikte koşar ("en az 8")


def test_records_report_and_failed_commands(tmp_path):
    ok, bad = rk.records_report("evre1", tmp_path)  # hiç kayıt yok: 15 hücrenin hepsi adıyla eksik
    assert ok == [] and len(bad) == 15 and all("kayıt yok" in b for b in bad)
    d = tmp_path / "results" / "bench-confirm" / "dose"
    d.mkdir(parents=True)
    (d / "Qwen2.5-0.5B_en_number_ters.json").write_text(json.dumps({"stages": [{"evre": "ongoru"}]}))
    (d / "Qwen2.5-0.5B_es_number_ters.json").write_text(json.dumps({"stages": [{"evre": "ongoru"}, {"evre": "yol"}]}))
    ok1, bad1 = rk.records_report("evre1", tmp_path)
    assert ok1 == ["Qwen/Qwen2.5-0.5B | en_number", "Qwen/Qwen2.5-0.5B | es_number"] and len(bad1) == 13
    ok2, bad2 = rk.records_report("evre2", tmp_path)
    assert ok2 == ["Qwen/Qwen2.5-0.5B | es_number"] and "Qwen/Qwen2.5-0.5B | en_number: evreler ['ongoru'], beklenen ['ongoru', 'yol']" in bad2
    log = tmp_path / "kosu.log"
    log.write_text(">>> " + P + "python a.py --model m1\nçıktı\nCIKIS 0\n>>> python b.py --model m2\nTraceback\nCIKIS 1\n", encoding="utf-8")
    assert rk.failed_commands(log) == ["çıkış 1: python b.py --model m2"] and rk.failed_commands(tmp_path / "yok.log") == []


def test_resume_takes_the_remaining_commands_from_the_start_record_verbatim(tmp_path):
    """Kesilen evre sürdürülürken komutlar yeniden üretilmez: başlatma kaydındaki listeden, ilk N tanesi atlanarak alınır; bölükler ön kayıttaki gibi kalır."""
    small = [f"python experiments/k7_doz.py --model Qwen/Qwen2.5-0.5B --task t{i} --evre yol" for i in range(2)]
    big = [f"python experiments/k7_doz.py --model BSC-LT/salamandra-2b --task t{i} --evre yol" for i in range(3)] + \
          [f"python experiments/k7_doz.py --model Qwen/Qwen3-4B-Base --task t{i} --evre yol" for i in range(3)]
    record = tmp_path / "_baslatma.json"
    record.write_text(json.dumps({"komutlar": {"ongoru": ["a", "b", "c"], "egitim": small + big}}), encoding="utf-8")
    left = rk.resume_commands("evre2", 2, record)
    assert left == big and rk.spec(rk.blocks(left)) == "3:2,3:1"
    assert rk.resume_commands("evre1", 1, record) == ["b", "c"]
    for bad in (0, 3, 8):
        with pytest.raises(SystemExit):
            rk.resume_commands("evre1" if bad == 3 else "evre2", bad, record)
