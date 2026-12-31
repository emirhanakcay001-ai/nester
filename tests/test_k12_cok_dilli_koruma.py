"""K12: çok dilli koruma tarifi yalnız metin havuzunu mu değiştiriyor ve sonra geri mi koyuyor; okuma kuralı önceden yazıldığı gibi mi uygulanıyor?"""
import importlib.util
import json
import sys
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).parents[1]


def load(name: str, folder: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / folder / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def session(n: int = 8, lang: str = "en"):
    return SimpleNamespace(text={"fit": [{"own": i} for i in range(n)]}, task=SimpleNamespace(language=lang), _mask=lambda texts: [{"text": t} for t in texts])


def test_recipe_only_mixes_the_text_pool_and_puts_it_back(monkeypatch):
    pytest.importorskip("torch")
    k12 = load("k12_cok_dilli_koruma", "experiments")
    ed, seen = k12.ed, {}

    @contextmanager
    def fake(s, seed, **kw):  # kilitli döngünün yerine: düzeltme sırasında havuzu ve gelen seçenekleri kaydeder
        seen.update(pool=list(s.text["fit"]), kw=kw, seed=seed)
        if kw.get("steps") == 13:
            raise RuntimeError("düzeltme yarıda kesildi")
        yield {"reached": True}

    monkeypatch.setitem(ed.EDITORS, "lora", fake)
    s = session()
    own = s.text["fit"]
    with ed.apply("lora_cd:langs=es+tr,steps=3", s, 7) as extra:
        assert extra == {"reached": True}
    es, tr = k12.ntext.load("es")["fit"], k12.ntext.load("tr")["fit"]
    assert seen["pool"][:8] == own and [r["text"] for r in seen["pool"][8:]] == es[:4] + tr[:4]  # yarısı diğer diller, diller arasında eşit
    assert seen["kw"] == {"steps": 3} and seen["seed"] == 7  # tarifin kendi seçenekleri dışındakiler kilitli döngüye aynen geçer
    assert s.text["fit"] is own  # düzeltme bitince havuz eski hâlinde
    with ed.apply("lora_cd:langs=es,share=0.2", s, 0):
        pass
    assert len(seen["pool"]) == 10  # payı 0,2: 8 satıra 2 satır eklenir
    with pytest.raises(RuntimeError):
        with ed.apply("lora_cd:langs=es,steps=13", s, 0):
            pass
    assert s.text["fit"] is own  # hata olsa da havuz geri konur
    for bad in ("lora_cd:langs=en", "lora_cd:share=1"):
        with pytest.raises(ValueError):
            with ed.apply(bad, s, 0):
                pass
    assert k12.split(5, 2) == [3, 2] and "en" not in k12.default_langs("en") and "es" in k12.default_langs("en")


def test_targeted_guard_adds_its_loss_inside_the_locked_loop_and_restores_it(monkeypatch):
    pytest.importorskip("torch")
    k12 = load("k12_cok_dilli_koruma", "experiments")
    ed, seen = k12.ed, {"loss": [], "loaded": []}
    form = SimpleNamespace(name="f")
    part = lambda tag: SimpleNamespace(prompts=lambda f: [f"{tag}{i}" for i in range(8)])  # noqa: E731

    def fake_task(name, words, **kw):
        seen["loaded"].append((name, words, kw["n_cal"], kw["n_guard"], kw["n_val"], kw["n_test"]))
        return SimpleNamespace(forms=(form,), guard=part("g"), cal=part("c"))

    @contextmanager
    def fake(s, seed, **kw):  # kilitli döngünün yerine: her "adımda" metin kaybı işlevini çağırır
        seen["loss"] += [ed.text_loss("lm", "lora", "rows") for _ in range(2)]
        if kw.get("steps") == 13:
            raise RuntimeError("yarıda kesildi")
        yield {}

    monkeypatch.setattr(k12, "load_task", fake_task)
    monkeypatch.setitem(ed.EDITORS, "lora", fake)
    monkeypatch.setattr(ed, "text_loss", lambda lm, lora, rows: 1.0)
    monkeypatch.setattr(ed, "guard_loss", lambda lm, lora, prompts, f: 2.0 if (len(prompts), f) == (12, form) else -99.0)
    base = ed.text_loss
    s = SimpleNamespace(task=SimpleNamespace(key="en_number"), lm=SimpleNamespace(encode_continuation=None))
    with ed.apply("lora_hk:koru=es_number,k=12,gamma=3,beta=2", s, 0):
        pass
    assert seen["loss"] == [4.0, 4.0]  # metin kaybı 1 + (gamma / beta) × koruma kaybı 2; döngü beta ile çarpınca koruma ağırlığı gamma olur
    assert seen["loaded"] == [("es_number", "bench-v1", 8, 8, 8, 200)] and ed.text_loss is base  # ölçüm paneliyle aynı yükleme; işlev geri kondu
    with pytest.raises(RuntimeError):
        with ed.apply("lora_hk:koru=es_number,steps=13", s, 0):
            pass
    assert ed.text_loss is base
    for bad in ("lora_hk", "lora_hk:koru=en_number", "lora_hk:koru=es_number,beta=0", "lora_hk:koru=es_number,k=40"):
        with pytest.raises(ValueError):
            with ed.apply(bad, s, 0):
                pass


def row(model, similar, unrelated, goal, seeds=(3, 3), sibling=90.0):
    g = lambda kind_, v: {"kind": kind_, "at_peak": v, "at_end": v / 2}  # noqa: E731
    return {"model": model, "task": "en_number", "dokun": "be", "n_seeds": seeds[1], "seeds_goal": seeds[0], "goal_step": goal,
            "groups": {"dil:es_number": g("dil:benzer", similar), "dil:es_gender": g("dil:ilgisiz", unrelated), "dil:tr_harmony": g("dil:ilgisiz", unrelated + 2), "kardes": g("kardes", sibling)}}


def test_reading_rule_is_applied_as_written(tmp_path):
    k = load("k12_koruma", "analysis")
    good = k.compare(row("m1", 50.0, 5.0, 20.0), row("m1", 10.0, 6.0, 25.0))
    assert (good["k1_gecerli"], good["k1"], good["k3"], good["k4"]) == (True, True, True, True) and good["ilgisiz_at_peak"] == [6.0, 7.0]
    not_half = k.compare(row("m2", 40.0, 5.0, 20.0), row("m2", 30.0, 5.0, 20.0))  # 10 puan azaldı ama yarıya inmedi
    small = k.compare(row("m3", 5.0, 5.0, 20.0), row("m3", 1.0, 5.0, 20.0))  # A'da bozulma eşiğin altında: K1'e sayılmaz
    slow = k.compare(row("m4", 50.0, 5.0, 20.0), row("m4", 10.0, 5.0, 31.0))  # hedefe 1,5 kattan geç ulaştı
    missed = k.compare(row("m5", 50.0, 5.0, 20.0), row("m5", 10.0, 5.0, 20.0, seeds=(2, 3)))  # bir tohum hedefe ulaşmadı
    worse = k.compare(row("m6", 50.0, 5.0, 20.0), row("m6", 10.0, 9.0, 20.0))  # ilgisiz kurallar tohum tavanından çok kötüleşti
    assert (not_half["k1_gecerli"], not_half["k1"], small["k1_gecerli"], slow["k3"], missed["k3"], worse["k4"]) == (True, False, False, False, False, False)
    assert k.decide([good, good, small])["hukum"].startswith("geliştirmede işe yaradı") and k.decide([good, good, small])["k1_gecerli_hucre"] == 2
    assert k.decide([good, not_half])["k1"] == k.MIXED and k.decide([not_half, not_half, good])["k1"] == k.NO and k.decide([good, small])["k1"] == k.NONE
    assert "K3 sağlanmadı" in k.decide([good, slow])["hukum"] and "K4 sağlanmadı" in k.decide([good, worse])["hukum"]
    for name, rows in (("standard", [row("m1", 50.0, 5.0, 20.0), row("m3", 5.0, 5.0, 20.0), row("yalniz", 50.0, 5.0, 20.0)]), ("cd", [row("m1", 10.0, 6.0, 25.0), row("m3", 1.0, 5.0, 20.0)])):
        (tmp_path / "k12" / name).mkdir(parents=True)
        (tmp_path / "k12" / name / "doz_beceri.json").write_text(json.dumps({"landmarks": rows}), encoding="utf-8")
    assert k.main([str(tmp_path / "k12" / "standard"), str(tmp_path / "k12" / "cd")]) == 0
    page = (tmp_path / "k12" / "k12_koruma.md").read_text(encoding="utf-8")
    assert "ölçülemedi" in page and "sayılmaz" in page and "yalniz" in page and "(geliştirme koşuları)" in page
    (tmp_path / "k12" / "hk").mkdir()
    (tmp_path / "k12" / "hk" / "doz_beceri.json").write_text(json.dumps({"landmarks": [row("m1", 10.0, 6.0, 25.0)]}), encoding="utf-8")
    assert k.main([str(tmp_path / "k12" / "standard"), str(tmp_path / "k12" / "hk")]) == 0 and (tmp_path / "k12" / "k12_koruma_hk.md").exists()  # ikinci tarifin sayfası ilkinin üstüne yazmaz
