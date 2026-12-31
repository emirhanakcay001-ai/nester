"""Ekran kartı provası: komutlar resmî komutların aynısı mı (yalnız model, tohum sayısı, kelime tohumu ve klasör değişerek); denetim neyi yakalıyor?"""
import copy
import importlib.util
import re
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("ekran_karti_provasi", Path(__file__).parents[1] / "tools" / "ekran_karti_provasi.py")
ep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ep)

CODE = "47f1bc9bd64fea14"
GOOD = {"kart": "Tesla T4, 15360 MiB",
        "komutlar": [{"komut": "a /content/prova", "cikis": 0, "hata_satiri": 0, "son_hata": ""}] * 3,
        "doz": [{"dosya": "h.json", "evreler": [["ongoru", "Tesla T4", True, CODE], ["yol", "Tesla T4", True, CODE]], "duyarlik": "32", "tohumlar": ["100"]}],
        "takim": [{"klasor": "gpt2/en_number", "anahtar": {"precision": "32", "status": "confirmatory", "deterministic": True, "code": CODE}, "kart": "Tesla T4", "is": 9, "basarisiz": 0}]}


def test_smoke_commands_mirror_the_official_ones_except_four_things():
    cmds, seed = ep.official()
    smoke = ep.smoke_commands(cmds, seed)
    assert len(smoke) == 3 and "--evre ongoru --prova" in smoke[0] and "nester.bench.run" in smoke[1] and smoke[2].endswith("--evre yol")
    first = next(c for c in cmds["ongoru"] if "--panel-tasks" in c)
    bench = cmds["egitim"][0]
    path = next(c for c in cmds["egitim"] if c.startswith(first.split(" --evre")[0]) and c.endswith("--evre yol"))
    for s, o in zip(smoke, (first, bench, path)):
        model = re.search(r"--models? (\S+)", o).group(1)
        back = re.sub(r"(--models?) \S+", lambda m: f"{m.group(1)} {model}", s)  # dört değişikliği geri al: resmî komutun kendisi çıkmalı
        back = back.replace("--seeds 100", re.search(r"--seeds 100-\d+", o).group(0)).replace(ep.SEED, seed)
        back = back.replace(f"--out {ep.REMOTE}/dose", "--out results/bench-confirm/dose").replace(f"--out {ep.REMOTE}", "--out results/bench-confirm")
        assert back == o
    joined = " ".join(smoke)
    assert seed not in joined and "results/" not in joined and ep.SEED != seed and joined.count(ep.SEED) == 3
    for model in re.findall(r"--models? (\S+)", " ".join(cmds["ongoru"] + cmds["egitim"])):  # asıl deneyin hiçbir modeli provada geçmez
        assert f" {model} " not in joined + " "
    assert all(c.startswith("NESTER_BELIRLI=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 ") for c in smoke)


def test_adapt_refuses_a_command_it_does_not_understand():
    with pytest.raises(SystemExit, match="beklenen biçimde değil"):
        ep.adapt("python x.py --model a --seeds 100-102 --out results/bench-confirm/dose", "m", ep.SEED, "results/bench-confirm/dose", "/content/prova/dose")  # kelime tohumu yok
    with pytest.raises(SystemExit, match="aynı olamaz"):
        ep.smoke_commands({"ongoru": [], "egitim": []}, ep.SEED)


def test_a_clean_run_passes_every_criterion():
    rows = ep.verdict(GOOD, CODE)
    assert len(rows) == 7 and all(r["tamam"] for r in rows)
    rec = {"an_utc": "2026-12-27T19:00:00+00:00", "kod": CODE, "git": "a" * 40, "komutlar": ["k1", "k2", "k3"], "denetim": GOOD, "satirlar": rows, "gecti": True}
    md = ep.markdown(rec)
    assert "**geçti**" in md and "Bu bir deney değil" in md and "[" not in md and "nan" not in md.lower()


BREAK = [  # (bozma, düşmesi gereken ölçütün başı)
    (lambda g: g["komutlar"].__setitem__(1, {"komut": "b /content/prova", "cikis": 1, "hata_satiri": 2, "son_hata": "RuntimeError: deterministic"}), "komutların hepsi bitti"),
    (lambda g: g.__setitem__("komutlar", g["komutlar"][:2]), "komutların hepsi bitti"),
    (lambda g: g["doz"][0].__setitem__("evreler", g["doz"][0]["evreler"][:1]), "doz hücresi iki evreyi de"),
    (lambda g: g["doz"][0]["evreler"][1].__setitem__(2, False), "doz hücresi belirli kipte"),
    (lambda g: g["doz"][0]["evreler"][0].__setitem__(3, "0000000000000000"), "doz hücresi belirli kipte"),
    (lambda g: g["doz"][0].__setitem__("duyarlik", "16"), "doz hücresi 32 bitte"),
    (lambda g: g["takim"][0]["anahtar"].__setitem__("deterministic", None), "sınama takımı belirli kipte"),
    (lambda g: g["takim"][0]["anahtar"].__setitem__("status", "development"), "sınama takımı belirli kipte"),
    (lambda g: g["takim"][0].__setitem__("basarisiz", 1), "sınama takımında başarısız iş yok"),
    (lambda g: g["takim"][0].__setitem__("kart", "NVIDIA L4"), "bütün kayıtlar aynı ekran kartında"),
]


@pytest.mark.parametrize("i", range(len(BREAK)))
def test_each_failure_is_caught_by_its_criterion(i):
    change, name = BREAK[i]
    g = copy.deepcopy(GOOD)
    g["komutlar"] = [dict(c) for c in g["komutlar"]]
    change(g)
    bad = [r["olcut"] for r in ep.verdict(g, CODE) if not r["tamam"]]
    assert len(bad) == 1 and bad[0].startswith(name)
    rec = {"an_utc": "2026-12-27T19:00:00+00:00", "kod": CODE, "git": "a" * 40, "komutlar": ["k"], "denetim": g, "satirlar": ep.verdict(g, CODE), "gecti": False}
    assert "**GEÇMEDİ**" in ep.markdown(rec) and "**HAYIR**" in ep.markdown(rec)


def test_empty_inspection_fails_everything():
    assert not any(r["tamam"] for r in ep.verdict({}, CODE))
