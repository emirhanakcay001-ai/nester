"""Kilitli sınamanın bütünlük denetimi: diziler, dondurulmuş dosyalar, sıra (kayıt zinciri) ve eski kodla eşdeğerlik. Model gerekmez; geçici bir depo kurar."""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from test_doz import record  # noqa: E402

REPO = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("kilit_denetim", REPO / "analysis" / "kilit_denetim.py")
kd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kd)

SOURCES = ("prova@0.5", "adim1")  # yapay kayıtlarda bulunan iki öngörü kaynağı
FIXED = kd.PATCHES[0][1]
OLD = kd.PATCHES[0][0]


def build(tmp_path: Path, old_code: bool = False):
    """Geçici depo: 1. kayıt geliştirme hücresi + çözümleme kodu, 2. kayıt (kilit) sınama hücresinin yalnız öngörüsü; sonra yol eklenir (kayıtsız)."""
    git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *a], cwd=tmp_path, check=True, capture_output=True, text=True).stdout.strip()
    git("init", "-q")
    (tmp_path / "analysis").mkdir()
    code = (REPO / "analysis" / "doz.py").read_text()
    assert code.count(FIXED) == 1
    (tmp_path / "analysis" / "doz.py").write_text(code.replace(FIXED, OLD) if old_code else code)  # eski kod: düzeltmeden önceki satırla
    dev, test = tmp_path / "results" / "dev" / "tam", tmp_path / "results" / "dev" / "kilitli"
    dev.mkdir(parents=True)
    test.mkdir(parents=True)
    rec, Z = record(model="org/mGPT", sib=0.9, hu=0.5)
    (dev / "mGPT_tr_harmony_ters.json").write_text(json.dumps(rec))
    np.savez(dev / "mGPT_tr_harmony_ters.npz", **Z)
    (dev / "doz_ayar.json").write_text(json.dumps({"source": "prova@0.5", "curves": {}}))
    git("add", "-A")
    git("commit", "-q", "-m", "geliştirme")
    c0 = git("rev-parse", "HEAD")
    c1 = put(tmp_path, test, "org/Qwen3-0.6B-Base", c0, git, path=False)
    put(tmp_path, test, "org/Qwen3-0.6B-Base", c0, git, path=c1)  # yol, kilitten sonra; depoya kaydedilmeden durur
    return git, dev, test, c0, c1


def put(tmp_path: Path, test: Path, model: str, forecast_git: str, git, path) -> str | None:
    """Sınama hücresini yaz. ``path`` False: yalnız öngörü (kısa prova dizileri) yazılır ve depoya kaydedilir; kayıt döner. ``path`` bir kayıt: yol o kayıtta koşmuş gibi eklenir."""
    rec, Z = record(model=model, sib=0.6, hu=0.3)
    prova = {f"prova|s{sd}|t{t}|{n}": Z[f"s{sd}|t{t}|{n}"] for sd in ("0", "1") for t in (1, 2) for n in rec["panels"]}
    only = {k: v for k, v in Z.items() if not k.startswith(("s0|", "s1|"))} | prova
    stages = [{"evre": "ongoru", "prova": 0.75, "git": forecast_git, "finished_utc": "2026-01-01T00:00:00+00:00"}]
    stem = f"{model.split('/')[-1]}_tr_harmony_ters"
    if path:
        stages.append({"evre": "yol", "git": path, "finished_utc": "2026-01-01T02:00:00+00:00"})
    (test / f"{stem}.json").write_text(json.dumps(rec | {"stages": stages}))
    np.savez(test / f"{stem}.npz", **((Z | prova) if path else only))
    if path:
        return None
    git("add", "-A")
    git("commit", "-q", "-m", f"öngörü: {stem}")
    return git("rev-parse", "HEAD")


def test_everything_passes_when_forecasts_were_committed_before_the_paths(tmp_path):
    git, dev, test, c0, c1 = build(tmp_path)
    k = kd.check(dev, test, [c1], cwd=tmp_path, sources=SOURCES)
    assert k["ok"] and k["commits"] == [c1]
    a = k["arrays"]
    assert a["ok"] and a["n_files"] == 1 and a["files"][0]["different"] == 0 and a["files"][0]["missing"] == 0 and a["files"][0]["identical"] == a["files"][0]["arrays_at_commit"]
    assert a["files"][0]["arrays_added_later"] == 2 * 3 * 3  # iki tohum × üç adım × üç grup: yol dizileri
    assert a["numbers"] > 0 and k["frozen"]["ok"] and [r["identical"] for r in k["frozen"]["files"]] == [True, False]  # seçim kaydı bu depoda yok: 'yoktu'
    o = k["order"]
    assert o["ok"] and o["n_cells"] == 1 and o["n_with_path"] == 1 and o["cells"][0]["path_after_commit"] and o["cells"][0]["forecast_before_commit"]
    c = k["code"][0]
    assert c["ok"] and c["patches_applied"] == [] and all(r["numbers_compared"] > 10 and r["different"] == 0 for r in c["sources"])
    md = kd.markdown(k)
    assert "bütün denetimler geçti" in md and "HAYIR" not in md and "| `prova@0.5` |" in md


def test_a_changed_forecast_array_is_caught(tmp_path):
    git, dev, test, c0, c1 = build(tmp_path)
    f = test / "Qwen3-0.6B-Base_tr_harmony_ters.npz"
    Z = dict(np.load(f))
    Z["prova|s0|t1|kardes"] = Z["prova|s0|t1|kardes"] + 1e-9  # öngörüye sonradan dokunuldu
    del Z["ray|0|kardes"]  # bir dizi de silindi
    np.savez(f, **Z)
    a = kd.arrays_check(test, [c1], cwd=tmp_path)
    assert not a["ok"] and a["files"][0]["different"] == 1 and a["files"][0]["missing"] == 1
    f.unlink()
    gone = kd.arrays_check(test, [c1], cwd=tmp_path)
    assert not gone["ok"] and gone["files"][0]["missing_file"]


def test_a_path_that_ran_before_the_lock_is_caught(tmp_path):
    git, dev, test, c0, c1 = build(tmp_path)
    put(tmp_path, test, "org/Qwen3-0.6B-Base", c0, git, path=c0)  # yol, kilitten ÖNCEKİ depo durumunda koşmuş
    o = kd.order_check(test, [c1], cwd=tmp_path)
    assert not o["ok"] and not o["cells"][0]["path_after_commit"] and o["cells"][0]["forecast_before_commit"]
    put(tmp_path, test, "org/Qwen3-0.6B-Base", "0" * 40, git, path=c1)  # öngörü evresinin kaydı bilinmiyor
    o = kd.order_check(test, [c1], cwd=tmp_path)
    assert not o["ok"] and o["cells"][0]["path_after_commit"] and not o["cells"][0]["forecast_before_commit"]
    assert "**HAYIR**" in kd.markdown(kd.check(dev, test, [c1], cwd=tmp_path, sources=SOURCES))
    assert kd.is_ancestor(c0, c1, tmp_path) and not kd.is_ancestor(c1, c0, tmp_path) and not kd.is_ancestor("", c1, tmp_path)


def test_a_changed_frozen_file_is_caught(tmp_path):
    git, dev, test, c0, c1 = build(tmp_path)
    (dev / "doz_ayar.json").write_text(json.dumps({"source": "prova@0.5", "curves": {}, "sonradan": 1}))
    z = kd.frozen_check(dev, c1, cwd=tmp_path)
    assert not z["ok"] and z["files"][0] == {"file": "doz_ayar.json", "at_commit": True, "exists_now": True, "identical": False}


def test_two_batches_each_cell_is_checked_against_its_own_lock(tmp_path):
    git, dev, test, c0, c1 = build(tmp_path)
    git("add", "-A")
    git("commit", "-q", "-m", "ilk hücrenin yolu")
    c2 = put(tmp_path, test, "org/OLMo-2", c1, git, path=False)  # ikinci parti: yalnız öngörü, yolu henüz yok
    rel = "results/dev/kilitli/"
    assert kd.lock_of(rel + "Qwen3-0.6B-Base_tr_harmony_ters.npz", [c1, c2], tmp_path) == c1 and kd.lock_of(rel + "OLMo-2_tr_harmony_ters.npz", [c1, c2], tmp_path) == c2
    assert kd.lock_of(rel + "yok.npz", [c1, c2], tmp_path) is None
    k = kd.check(dev, test, [c1, c2], cwd=tmp_path, sources=SOURCES)
    assert k["ok"] and k["arrays"]["n_files"] == 2 and {r["file"]: r["commit"] for r in k["arrays"]["files"]} == {"OLMo-2_tr_harmony_ters.npz": c2[:10], "Qwen3-0.6B-Base_tr_harmony_ters.npz": c1[:10]}
    assert k["order"]["n_cells"] == 2 and k["order"]["n_with_path"] == 1 and len(k["code"]) == 2
    alone = kd.order_check(test, [c1], cwd=tmp_path)  # ikinci hücre yalnız ilk kayda bakılırsa 'kayıtta yok' görünür; yolu olmadığı için sonucu bozmaz
    assert alone["ok"] and [r["commit"] for r in alone["cells"]] == [None, c1[:10]] and alone["n_chain_known"] == 1
    assert "sürümde yok" in kd.markdown(kd.check(dev, test, [c1], cwd=tmp_path, sources=SOURCES))


def test_old_code_gets_the_known_one_line_fix_and_main_writes_files(tmp_path):
    git, dev, test, c0, c1 = build(tmp_path, old_code=True)
    assert git("show", f"{c1}:analysis/doz.py").count(OLD) == 1
    c = kd.code_check(dev, test, c1, cwd=tmp_path, sources=SOURCES)
    assert c["ok"] and len(c["patches_applied"]) == 1 and c["patches_applied"][0]["old"] == OLD
    kd.main(dev, test, c1, cwd=tmp_path)
    out = json.loads((test / "kilitli_denetim.json").read_text())
    assert out["ok"] and "Eski koda uygulanan tek satırlık düzeltme" in (test / "kilitli_denetim.md").read_text()
    assert not any(p.name.startswith("kilitli_") for p in test.glob("*.npz"))


def test_unknown_stage_commit_does_not_fail_but_a_path_already_in_the_lock_does(tmp_path):
    """Uzak makinede koşan evrenin bildiriminde depo kaydı olmayabilir: 'bilinmiyor' sonucu bozmaz. Kilit kaydındaki dosyada yol dizisi varsa sıra bozuktur."""
    git, dev, test, c0, c1 = build(tmp_path)
    f = test / "Qwen3-0.6B-Base_tr_harmony_ters.json"
    rec = json.loads(f.read_text())
    for s in rec["stages"]:
        s["git"] = None  # depo kaydı bildirilmemiş makine
    f.write_text(json.dumps(rec))
    o = kd.order_check(test, [c1], cwd=tmp_path)
    cell = o["cells"][0]
    assert o["ok"] and o["n_chain_known"] == 0 and cell["path_after_commit"] is None and cell["forecast_before_commit"] is None and cell["path_arrays_at_commit"] == 0
    assert "bilinmiyor" in kd.markdown(kd.check(dev, test, [c1], cwd=tmp_path, sources=SOURCES)) and kd.check(dev, test, [c1], cwd=tmp_path, sources=SOURCES)["ok"]
    git("add", "-A")
    git("commit", "-q", "-m", "yol da kayıtta")
    c2 = git("rev-parse", "HEAD")  # bu kaydı 'kilit' saymak yanlıştır: dosyada yol dizileri var
    late = kd.order_check(test, [c2], cwd=tmp_path)
    assert not late["ok"] and late["cells"][0]["path_arrays_at_commit"] == 2 * 3 * 3
