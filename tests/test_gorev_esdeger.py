"""Görev eşdeğerliği: kayıttaki görev özeti, aynı görev bugünkü kodla yeniden kurulunca aynı çıkmalı; değişen görev ve eksik belirteçleyici yakalanmalı (model gerekmez)."""
import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

from nester.bench.tasks import load_task
from nester.rules import RULES

spec = importlib.util.spec_from_file_location("gorev_esdeger", Path(__file__).parents[1] / "analysis" / "gorev_esdeger.py")
ge = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ge)


def fake(name: str):
    """Kuralların eklerini tek belirteç sayan, geri kalanı harf harf bölen uyduruk belirteçleyici (her model için aynı)."""
    if name == "org/yok":
        raise OSError("bu bilgisayarda kayıtlı değil")
    ids = {v: 10_000 + i for i, v in enumerate(sorted({x for r in RULES.values() for t in r.targets for x in (t.one, t.zero)}, key=len, reverse=True))}

    def enc(s: str) -> list[int]:
        for v, i in ids.items():
            if s.endswith(v):
                return [ord(c) for c in s[: -len(v)]] + [i]
        return [ord(c) for c in s]

    return enc


def put(root: Path, model: str, task: str, dokun: str | None = None, seed: str = "bench-v1") -> Path:
    t = load_task(task, seed, n_test=400, enc=fake(model))
    names = [f.name for f in t.forms]
    i = names.index(dokun or names[0])
    t.forms = (t.forms[i], *t.forms[:i], *t.forms[i + 1 :])
    p = root / f"{model.split('/')[-1]}_{task}_ters{'_' + dokun if dokun else ''}.json"
    p.write_text(json.dumps({"model": model, "task": task, "dokun": t.forms[0].name, "digest": t.digest(), "manifest": {"data_seed": seed, "code_sha256": "eskikod"}}))
    np.savez(p.with_suffix(".npz"), x=np.zeros(1))
    return p


def test_recorded_tasks_are_rebuilt_with_the_same_digest(tmp_path):
    a, b = tmp_path / "a", tmp_path / "b"
    a.mkdir(), b.mkdir()
    put(a, "org/M", "tr_harmony"), put(a, "org/M", "en_number", "have"), put(b, "org/N", "tr_harmony", seed="bench-v2")
    (a / "doz_ozet.json").write_text("[]")  # türetilmiş dosya hücre sayılmaz
    K = ge.compare([a, b], fake)
    assert K["ok"] and K["n"] == 3 and K["same"] == 3 and K["different"] == [] and K["recorded_codes"] == ["eskikod"] and len(K["code_now"]) == 16
    assert {r["cell"] for r in K["rows"]} == {"a/M_tr_harmony_ters", "a/M_en_number_ters_have", "b/N_tr_harmony_ters"}
    ge.main(tmp_path / "çıktı", a, b, tokenizer=fake)
    md = (tmp_path / "çıktı" / "gorev_esdeger.md").read_text()
    assert "görev özeti aynı olan hücre 3 / 3." in md and json.loads((tmp_path / "çıktı" / "gorev_esdeger.json").read_text())["ok"]


def test_a_changed_task_and_a_missing_tokenizer_are_reported(tmp_path):
    p = put(tmp_path, "org/M", "tr_harmony")
    rec = json.loads(p.read_text())
    rec["digest"] = "0" * 16  # kayıttaki görev bugünkü kodun kurduğundan farklı olsun
    p.write_text(json.dumps(rec))
    q = put(tmp_path, "org/M", "en_number")
    rec = json.loads(q.read_text())
    rec["model"] = "org/yok"  # bu modelin belirteçleyicisi yok
    q.write_text(json.dumps(rec))
    K = ge.compare([tmp_path], fake)
    assert not K["ok"] and K["n"] == 1 and K["same"] == 0 and K["different"][0]["cell"].endswith("M_tr_harmony_ters") and K["no_tokenizer"][0].startswith("org/yok")
    with pytest.raises(SystemExit):
        ge.main(tmp_path / "çıktı", tmp_path, tokenizer=fake)
    assert "EN AZ BİR GÖREV FARKLI YA DA KARŞILAŞTIRILAMADI" in (tmp_path / "çıktı" / "gorev_esdeger.md").read_text()
    assert ge.compare([tmp_path / "boş"], fake)["ok"] is False  # hiç hücre yoksa "aynı" denmez
