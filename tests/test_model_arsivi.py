"""Model arşivi: hangi dosyalar alınır, hangi (model, sürüm) çiftleri arşivlenir, doğrulayıcı deneyin modelleri bekletilir mi, özetler denetlenir mi? (ağ yok)"""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("model_arsivi", ROOT / "araclar" / "model_arsivi.py")
ma = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ma)

A, B = "a" * 40, "b" * 40


def _f(name, size=10, digest=None):
    return {"ad": name, "boyut": size, "sha256": digest}


def test_only_what_is_needed_to_load_the_model_is_taken():
    files = [_f("config.json"), _f("tokenizer.json"), _f("model.safetensors", 100, "x"), _f("pytorch_model.bin", 100, "y"), _f("tf_model.h5"), _f("flax_model.msgpack"),
             _f("onnx/model.onnx"), _f("model.onnx"), _f(".gitattributes"), _f("README.md"), _f("training_args.bin"), _f("spiece.model"), _f("64.tflite"), _f("rust_model.ot")]
    assert [f["ad"] for f in ma.wanted(files)] == ["config.json", "tokenizer.json", "model.safetensors", "README.md", "spiece.model"]
    old = [_f("config.json"), _f("pytorch_model.bin", 100, "y"), _f("training_args.bin"), _f("vocab.json")]  # safetensors yoksa ağırlık .bin alınır; eğitim ayarı alınmaz
    assert [f["ad"] for f in ma.wanted(old)] == ["config.json", "pytorch_model.bin", "vocab.json"]
    parts = [_f("model-00001-of-00002.safetensors"), _f("model-00002-of-00002.safetensors"), _f("pytorch_model-00001-of-00002.bin")]
    assert [f["ad"] for f in ma.wanted(parts)] == ["model-00001-of-00002.safetensors", "model-00002-of-00002.safetensors"]


def _results(tmp_path):
    def rec(path, model, rev):
        p = tmp_path / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"manifest": {"model": model, "model_revision": rev}}))
    rec("results/dev/k1/a.json", "org/m1", A)
    rec("results/dev/k1/b.json", "org/m1", A)
    rec("results/dev/k2/c.json", "org/m1", B)
    rec("results/bench-dev/m2/t/_session.json", "org/m2", B)
    rec("results/dev/k1/surumsuz.json", "org/m3", None)  # sürümü yazılmamış kayıt: hangi dosyalar olduğu bilinemez, sayılmaz
    (tmp_path / "results" / "dev" / "k1" / "bozuk.json").write_text("{yarım")
    return tmp_path


def test_every_model_and_revision_in_the_records_is_listed(tmp_path, monkeypatch):
    root = _results(tmp_path)
    u = ma.used(root)
    assert u == {"org/m1": {"surumler": {A: 2, B: 1}, "klasorler": ["results/dev/k1", "results/dev/k2"]}, "org/m2": {"surumler": {B: 1}, "klasorler": ["results/bench-dev"]}}
    monkeypatch.setattr(ma, "planned", lambda root=None: {"org/m2": B[:10], "yeni/model": "c" * 10})
    e = ma.entries(root)
    assert [(x["model"], x["klasor"], x["tur"]) for x in e] == [("org/m1", "modeller/org/m1", "kayıtlarda"), ("org/m1", f"modeller/org/m1@{B[:10]}", "kayıtlarda"),
                                                               ("org/m2", "modeller/org/m2", "kayıtlarda"), ("yeni/model", "modeller/yeni/model", "doğrulayıcı deney")]


def test_models_of_the_confirmatory_experiment_wait_until_it_is_finished(tmp_path, monkeypatch):
    monkeypatch.setattr(ma, "planned", lambda root=None: {"yeni/model": "c" * 10})
    assert ma.held_back("yeni/model", tmp_path) and not ma.held_back("org/m1", tmp_path)
    (tmp_path / "results" / "bench-confirm").mkdir(parents=True)
    (tmp_path / "results" / "bench-confirm" / "karar.md").write_text("hükümler")
    assert not ma.held_back("yeni/model", tmp_path)


def test_the_five_registered_models_are_held_back_in_this_repository_until_the_verdicts_exist():
    real = ma.planned()  # depodaki ön kayıt: beş model; hiçbiri deney bitmeden indirilmez
    assert len(real) == 5 and all(ma.held_back(m) == (not (ROOT / ma.GATE).is_file()) for m in real)
    assert not any(e["tur"] == "doğrulayıcı deney" and not ma.held_back(e["model"]) and not (ROOT / ma.GATE).is_file() for e in ma.entries())


class _Api:
    def __init__(self, files):
        self.files = files

    def model_info(self, model, revision=None, files_metadata=False, token=None):
        assert token is False and files_metadata  # kimlik gönderilmez
        sib = [SimpleNamespace(rfilename=n, size=len(c), lfs={"sha256": hashlib.sha256(c).hexdigest()} if big else None) for n, (c, big) in self.files.items()]
        return SimpleNamespace(siblings=sib, card_data={"license": "apache-2.0"}, gated=False, sha=revision if len(revision) == 40 else revision + "0" * (40 - len(revision)))


def test_fetch_takes_big_files_from_the_local_cache_and_checks_every_digest(tmp_path, monkeypatch):
    files = {"config.json": (b"{}", False), "model.safetensors": (b"agirlik" * 100, True), "tf_model.h5": (b"baska", True)}
    cache = tmp_path / "onbellek"
    (cache / "blobs").mkdir(parents=True)
    digest = hashlib.sha256(files["model.safetensors"][0]).hexdigest()
    (cache / "blobs" / digest).write_bytes(files["model.safetensors"][0])
    monkeypatch.setattr(ma, "CACHE", cache)
    asked = {}

    def download(repo_id, revision, local_dir, allow_patterns, token):
        asked.update(repo=repo_id, rev=revision, names=list(allow_patterns), token=token)
        for n in allow_patterns:  # önbellekten gelmeyen dosyalar "iner"
            p = Path(local_dir) / n
            if not p.exists():
                p.write_bytes(files[n][0])

    entry = {"model": "org/m1", "surum": A, "klasor": "modeller/org/m1", "kayit": 2, "kullanim": ["results/dev/k1"], "tur": "kayıtlarda"}
    rec = ma.fetch(entry, _Api(files), download, root=tmp_path, say=lambda *a, **k: None)
    assert asked == {"repo": "org/m1", "rev": A, "names": ["config.json", "model.safetensors"], "token": False}
    assert [(f["ad"], f["kaynakla_karsilastirildi"]) for f in rec["dosyalar"]] == [("config.json", False), ("model.safetensors", True)] and rec["lisans"] == "apache-2.0"
    assert (tmp_path / "modeller/org/m1/model.safetensors").read_bytes() == files["model.safetensors"][0] and not (tmp_path / "modeller/org/m1/tf_model.h5").exists()
    inv = {"modeller": [rec]}
    assert ma.verify(inv, tmp_path) == []
    (tmp_path / "modeller/org/m1/config.json").write_bytes(b"{degisti}")
    assert ma.verify(inv, tmp_path) == ["modeller/org/m1/config.json: özet ya da boyut dökümdekinden farklı"]
    (tmp_path / "modeller/org/m1/model.safetensors").unlink()
    assert "modeller/org/m1/model.safetensors: dosya yok" in ma.verify(inv, tmp_path)

    def corrupt(repo_id, revision, local_dir, allow_patterns, token):
        for n in allow_patterns:
            (Path(local_dir) / n).write_bytes(b"bozuk")

    with pytest.raises(SystemExit, match="özeti açık depodakiyle uyuşmuyor"):
        ma.fetch(entry | {"klasor": "modeller/org/bozuk"}, _Api({"model.safetensors": (b"asil", True)}), corrupt, root=tmp_path, say=lambda *a, **k: None)
    with pytest.raises(SystemExit, match="inmedi"):
        ma.fetch(entry | {"klasor": "modeller/org/eksik"}, _Api({"config.json": (b"{}", False)}), lambda **k: None, root=tmp_path, say=lambda *a, **k: None)


def test_seed_copies_a_file_with_the_same_digest_from_the_cache(tmp_path):
    cache = tmp_path / "c"
    (cache / "models--org--m1" / "blobs").mkdir(parents=True)
    (cache / "models--org--m1" / "blobs" / "d1").write_bytes(b"veri")
    assert ma.seed(tmp_path / "hedef" / "x.bin", "d1", cache, "org/m1") and (tmp_path / "hedef" / "x.bin").read_bytes() == b"veri"
    assert not ma.seed(tmp_path / "hedef" / "y.bin", "yok", cache, "org/m1") and not (tmp_path / "hedef" / "y.bin").exists()


def test_inventory_page_lists_models_and_says_what_is_held_back(tmp_path, monkeypatch):
    root = _results(tmp_path)
    monkeypatch.setattr(ma, "planned", lambda root=None: {"yeni/model": "c" * 10})
    inv = {"modeller": [{"model": "org/m1", "surum": A, "klasor": "modeller/org/m1", "kayit": 2, "kullanim": ["results/dev/k1", "results/dev/k2", "results/dev/k3", "results/dev/k4"], "tur": "kayıtlarda",
                         "lisans": None, "kapili": False, "an_utc": "2026-12-28T00:00:00+00:00", "dosyalar": [{"ad": "model.safetensors", "boyut": 1_500_000_000, "sha256": "x", "kaynakla_karsilastirildi": True}]}]}
    md = ma.markdown(inv, root)
    assert "| `org/m1` | `aaaaaaaaaa` | kartta yazmıyor | 1 | 1,50 | `modeller/org/m1/` | `results/dev/k1`, `results/dev/k2`, `results/dev/k3` ve 1 klasör daha |" in md
    assert "Doğrulayıcı deneyin modelleri deney bitmeden indirilmez" in md and "`yeni/model`" in md and "henüz arşive alınmayanlar:** `org/m2`" in md
    ma.write_inventory(inv, root)
    assert json.loads((root / "modeller" / "envanter.json").read_text())["modeller"][0]["model"] == "org/m1" and (root / "modeller" / "ENVANTER.md").is_file()
    assert any("org/m1" in line and "dosyaları burada yok" in line for line in ma.listing(root)) and any("yeni/model" in line and "deney bitince indirilecek" in line for line in ma.listing(root))


def test_usage_is_refreshed_and_the_tools_records_count(tmp_path):
    """Aracın kayıtları bildirimi ``bildirim`` adıyla yazar; döküm, indirmeden sonra yapılan koşuları da gösterir."""
    for yer, alan in (("results/dev/k1", "manifest"), ("results/arac-sinama", "bildirim")):
        (tmp_path / yer).mkdir(parents=True)
        (tmp_path / yer / "x.json").write_text(json.dumps({alan: {"model": "o/m", "model_revision": A}}), encoding="utf-8")
    now = ma.entries(tmp_path)
    assert [(e["model"], e["kayit"], e["kullanim"]) for e in now] == [("o/m", 2, ["results/arac-sinama", "results/dev/k1"])]
    eski = [{"model": "o/m", "surum": A, "klasor": "modeller/o/m", "kayit": 1, "kullanim": ["results/dev/k1"], "tur": "kayıtlarda", "dosyalar": [_f("a")]}, {"model": "o/yok", "surum": B, "kayit": 3, "kullanim": ["eski"], "dosyalar": []}]
    r = ma.refreshed(eski, now)
    assert r[0]["kullanim"] == ["results/arac-sinama", "results/dev/k1"] and r[0]["dosyalar"] == eski[0]["dosyalar"] and r[1] == eski[1]


def test_a_copy_without_the_weights_gets_them_back_and_checks_them_against_the_list(tmp_path, monkeypatch, capsys):
    """Yayımlanan kopyada döküm dolu, model klasörleri boştur: ``indir`` dosyalara bakmalı, yalnız döküme değil. İkinci çağrı bir şey indirmez."""
    files = {"config.json": (b"{}", False), "model.safetensors": (b"agirlik" * 100, True)}
    (tmp_path / "results/dev/k1").mkdir(parents=True)
    (tmp_path / "results/dev/k1/x.json").write_text(json.dumps({"manifest": {"model": "org/m1", "model_revision": A}}), encoding="utf-8")
    row = {"model": "org/m1", "surum": A, "klasor": "modeller/org/m1", "kayit": 1, "kullanim": ["results/dev/k1"], "tur": "kayıtlarda", "lisans": "apache-2.0", "kapili": False, "an_utc": "x",
           "dosyalar": [{"ad": n, "boyut": len(c), "sha256": hashlib.sha256(c).hexdigest(), "kaynakla_karsilastirildi": big} for n, (c, big) in files.items()]}
    ma.write_inventory({"modeller": [row]}, tmp_path)
    asked = []

    def download(repo_id, revision, local_dir, allow_patterns, token):
        asked.append((repo_id, revision, token))
        for n in allow_patterns:
            (Path(local_dir) / n).write_bytes(files[n][0])

    monkeypatch.setitem(sys.modules, "huggingface_hub", SimpleNamespace(HfApi=lambda token: _Api(files), snapshot_download=download))
    monkeypatch.setattr(ma, "CACHE", tmp_path / "bos")
    assert not ma.present(row, tmp_path) and "dosyaları burada yok" in ma.listing(tmp_path)[0]
    assert ma.main(["indir"], tmp_path) == 0 and asked == [("org/m1", A, False)]
    assert ma.present(row, tmp_path) and "arşivde" in ma.listing(tmp_path)[0] and ma.main(["dogrula"], tmp_path) == 0
    assert ma.main(["indir"], tmp_path) == 0 and len(asked) == 1 and "dosyaları burada olan 1 / 1" in capsys.readouterr().out

    files["config.json"] = (b"{ }", False)  # açık depodaki küçük dosya deneylerde kullanılandan farklı olsaydı
    (tmp_path / "modeller/org/m1/config.json").unlink()
    with pytest.raises(SystemExit, match="dökümde yazılı olanla uyuşmuyor"):
        ma.main(["indir"], tmp_path)
    assert ma.load_inventory(tmp_path)["modeller"][0]["dosyalar"] == row["dosyalar"]
