"""Koşul denetimi: kayıtların bildirimi ön kayıttaki koşullarla karşılaştırılıyor mu; her fark kendi ölçütünde yakalanıyor mu? (ağ ve model yok)"""
import copy
import importlib.util
import json
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("kosul_denetim", Path(__file__).parents[1] / "analysis" / "kosul_denetim.py")
kd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kd)

TEXT = """## 4. Modeller
| Model | Parametre | Aile | Lisans | Hücreler | Açık kayıttaki sürüm |
|---|---|---|---|---|---|
| `Qwen/Qwen2.5-0.5B` | 0,49 milyar | Qwen2.5 | Apache-2.0 | E1, E2, E3 | `060db6499f` |
| `openai-community/gpt2-medium` | 0,38 milyar | gpt2 | MIT | G1 ve ana sınama takımı | `6dcaa7a952` |

- **Donanım:** Colab A100 (40 GB). Küçük modellerin hücreleri üçer üçer yan yana koşar.
Düz yazıda geçen `preregistration/on_kayit.md` ve `abc1234` gibi sözcükler tabloya girmez.
"""
EXP = {"surum": {"Qwen/Qwen2.5-0.5B": "060db6499f", "openai-community/gpt2-medium": "6dcaa7a952"}, "kart": "A100", "duyarlik": 32, "yarim": [],
       "belirli": True, "tohum": "282f708c", "kod": "47f1bc9bd64fea14", "etiket": "on-kayit-1"}
GOOD = "aaaa1111"  # kilitten sonraki bir sürüm
CELL = {"model": "Qwen/Qwen2.5-0.5B", "task": "en_number", "seeds": {},
        "manifest": {"model": "Qwen/Qwen2.5-0.5B", "model_revision": "060db6499f" + "0" * 30, "device": "NVIDIA A100-SXM4-40GB", "precision": "32", "deterministic": True,
                     "data_seed": "282f708c", "code_sha256": "47f1bc9bd64fea14", "git": GOOD},
        "stages": [{"evre": "ongoru", "git": GOOD, "code_sha256": "47f1bc9bd64fea14", "device": "NVIDIA A100-SXM4-40GB", "deterministic": True},
                   {"evre": "yol", "git": GOOD, "code_sha256": "47f1bc9bd64fea14", "device": "NVIDIA A100-SXM4-40GB", "deterministic": True}]}
SESSION = {"key": {"bench": "1.1", "precision": "32", "status": "confirmatory", "deterministic": True}, "args": {"data_seed": "282f708c", "full_precision": "True"},
           "manifest": {"model": "openai-community/gpt2-medium", "model_revision": "6dcaa7a952" + "1" * 30, "device": "NVIDIA A100-SXM4-40GB", "precision": 32,
                        "deterministic": True, "code_sha256": "47f1bc9bd64fea14", "git": GOOD}}


def _root(tmp_path, cell=CELL, session=SESSION) -> Path:
    (tmp_path / "dose").mkdir(parents=True, exist_ok=True)
    (tmp_path / "gpt2-medium" / "en_number").mkdir(parents=True, exist_ok=True)
    if cell is not None:
        (tmp_path / "dose" / "Qwen2.5-0.5B_en_number_ters.json").write_text(json.dumps(cell))
    if session is not None:
        (tmp_path / "gpt2-medium" / "en_number" / "_session.json").write_text(json.dumps(session))
    (tmp_path / "gpt2-medium" / "en_number" / "lora__s100.json").write_text(json.dumps({"j": 0.5}))  # bildirimi olmayan dosya: kayıt sayılmaz
    (tmp_path / "karar.json").write_text(json.dumps({"hipotezler": []}))
    (tmp_path / "bozuk.json").write_text("{yarım")
    return tmp_path


def _audit(root, planned=("Qwen/Qwen2.5-0.5B", "openai-community/gpt2-medium")):
    return kd.audit(root, EXP, list(planned), lambda c: c == GOOD)


def test_table_and_card_are_read_from_the_preregistration_text():
    assert kd.revisions(TEXT) == EXP["surum"] and kd.card(TEXT) == "A100"
    with pytest.raises(SystemExit, match="donanım cümlesi"):
        kd.card("donanımdan söz etmeyen bir metin")


def test_records_made_under_the_registered_conditions_pass(tmp_path):
    a = _audit(_root(tmp_path))
    assert a["kayit_sayisi"] == 2 and a["farklar"] == [] and a["kaydi_olmayan"] == []
    assert a["olcutler"]["model sürümü"] == [2, 2] and a["olcutler"]["durum"] == [1, 1]  # "durum" yalnız sınama takımında bakılır
    assert a["modeller"]["Qwen/Qwen2.5-0.5B"]["kayit"] == 1
    md = kd.markdown(a)
    assert "Fark yok" in md and "| ekran kartı | A100 | 2 / 2 |" in md and "nan" not in md.lower()


CASES = [  # (değişiklik, yakalaması gereken ölçüt)
    (lambda c, s: c["manifest"].update(model_revision="ffff" + "0" * 36), "model sürümü"),
    (lambda c, s: c["manifest"].update(model_revision=None), "model sürümü"),
    (lambda c, s: c["stages"][1].update(device="Tesla T4"), "ekran kartı"),  # yalnız ikinci evre başka kartta
    (lambda c, s: s["manifest"].update(device="NVIDIA L4"), "ekran kartı"),
    (lambda c, s: c["manifest"].update(precision="16"), "duyarlık"),
    (lambda c, s: c["stages"][0].update(deterministic=False), "belirli kip"),
    (lambda c, s: s["key"].pop("deterministic"), "belirli kip"),
    (lambda c, s: c["manifest"].update(data_seed="bench-v1"), "kelime tohumu"),
    (lambda c, s: s["args"].update(data_seed="bench-v1"), "kelime tohumu"),
    (lambda c, s: c["stages"][1].update(code_sha256="0000000000000000"), "kod özeti"),
    (lambda c, s: c["stages"][0].update(git="bbbb2222"), "sürüm"),  # kilitten önceki (ya da bilinmeyen) sürüm
    (lambda c, s: s["manifest"].update(git="None"), "sürüm"),
    (lambda c, s: s["key"].update(status="development"), "durum"),
]


@pytest.mark.parametrize("i", range(len(CASES)))
def test_each_departure_is_caught_by_its_own_criterion(tmp_path, i):
    change, name = CASES[i]
    c, s = copy.deepcopy(CELL), copy.deepcopy(SESSION)
    change(c, s)
    a = _audit(_root(tmp_path, c, s))
    assert [d["olcut"] for d in a["farklar"]] == [name]  # tek fark, kendi ölçütünde; diğer ölçütler etkilenmez
    assert "## Farklar" in kd.markdown(a) and a["farklar"][0]["dosya"] in kd.markdown(a)


def test_a_model_outside_the_table_and_a_half_finished_cell(tmp_path):
    c = copy.deepcopy(CELL)
    c["manifest"]["model"] = "baska/model"
    assert [d["olcut"] for d in _audit(_root(tmp_path, c))["farklar"]] == ["model sürümü"]  # ön kayıtta olmayan model
    c = copy.deepcopy(CELL)
    c["stages"] = c["stages"][:1]  # yalnız öngörü evresi koşmuş hücre de denetlenir
    a = _audit(_root(tmp_path, c))
    assert a["farklar"] == [] and a["kayit_sayisi"] == 2


def test_planned_model_without_records_is_named_not_failed(tmp_path):
    a = _audit(_root(tmp_path, session=None))
    assert a["farklar"] == [] and a["kaydi_olmayan"] == ["openai-community/gpt2-medium"]
    assert "kayıt yok" in kd.markdown(a)
    empty = kd.audit(tmp_path / "bos", EXP, [], lambda c: True)
    assert empty["kayit_sayisi"] == 0 and "Denetlenecek kayıt yok" in kd.markdown(empty)


def test_expected_conditions_come_from_the_locked_files():
    exp, planned = kd.expected()
    assert exp["kart"] == "A100" and exp["duyarlik"] == 32 and exp["belirli"] is True and exp["etiket"] == "on-kayit-1"
    assert set(planned) == set(exp["surum"]) and len(exp["surum"]) == 5  # ön kayıt tablosundaki beş model, ayar dosyasındaki modellerle aynı
    assert len(exp["tohum"]) == 64 and exp["kod"] == "47f1bc9bd64fea14"  # kod özeti kilit anındaki kodundur; sonradan düzenlenen metinler onu değiştirmez


H100 = "NVIDIA H100 80GB HBM3"
DEV = {"sapma": "1", "kart": "H100", "bellek": "80GB"}


def _on(card: str):
    """Bütün evreleri verilen kartta koşmuş hücre ve oturum kaydı."""
    c, s = copy.deepcopy(CELL), copy.deepcopy(SESSION)
    c["manifest"]["device"] = s["manifest"]["device"] = card
    for st in c["stages"]:
        st["device"] = card
    return c, s


def test_card_memory_and_declared_deviation_are_read_from_the_texts():
    assert kd.card_memory(TEXT) == "40GB" and kd.card_memory("- **Donanım:** Colab A100. Bellek yazılmamış.") == ""
    assert kd.declared_card("| Tarih | Ne değişti |\n|---|---|\n") is None  # boş sapma tablosu
    one = "## Sapma 1\n\n**Donanım (sapma 1):** Colab H100 (80 GB). Gerekçe aşağıda.\n"
    assert kd.declared_card(one) == DEV
    assert kd.declared_card(one + "\n**Donanım (sapma 2):** Colab A100 (80 GB).\n") == {"sapma": "2", "kart": "A100", "bellek": "80GB"}  # sonuncusu geçerli
    assert kd.declared_card("**Donanım (sapma 3):** Colab L4 kartı") == {"sapma": "3", "kart": "L4", "bellek": ""}
    assert kd.fits("NVIDIA A100-SXM4-40GB", "A100", "40GB") and not kd.fits("NVIDIA A100-SXM4-80GB", "A100", "40GB") and kd.fits(H100, "H100", "80GB")
    assert not kd.fits(None, "A100") and not kd.fits("None", "A100") and not kd.fits("arm", "A100")


def test_registered_memory_size_is_checked_when_the_text_gives_one(tmp_path):
    exp = EXP | {"bellek": "40GB"}
    a = kd.audit(_root(tmp_path), exp, [], lambda c: c == GOOD)
    assert a["farklar"] == [] and "| ekran kartı | A100 40 GB | 2 / 2 |" in kd.markdown(a)
    c, s = _on("NVIDIA A100-SXM4-80GB")  # aynı kartın 80 GB'lık türü: ön kayıttaki "(40 GB)" sözünden ayrılır
    a = kd.audit(_root(tmp_path, c, s), exp, [], lambda c: c == GOOD)
    assert [d["olcut"] for d in a["farklar"]] == ["ekran kartı", "ekran kartı"] and a["bildirilen_sapmayla"] == 0


def test_declared_card_deviation_is_shown_and_checked_against_the_declared_card(tmp_path):
    exp = EXP | {"bellek": "40GB", "sapma_kart": DEV}
    a = kd.audit(_root(tmp_path, *_on(H100)), exp, [], lambda c: c == GOOD)
    assert a["farklar"] == [] and a["bildirilen_sapmayla"] == 2 and a["olcutler"]["ekran kartı"] == [2, 2]
    md = kd.markdown(a)
    assert "**Sapma 1 (ekran kartı).**" in md and "A100 40 GB; koşudan önce bildirilen sapma 1: H100 80 GB" in md and "nan" not in md.lower()
    # bildirilen karttan da ayrılan kayıt farktır: koşunun bir kısmı ön kayıttaki kartta ya da üçüncü bir kartta
    a = kd.audit(_root(tmp_path), exp, [], lambda c: c == GOOD)  # iki kayıt da A100'de (bildirilen H100 değil)
    assert [d["olcut"] for d in a["farklar"]] == ["ekran kartı", "ekran kartı"] and a["bildirilen_sapmayla"] == 0
    c, s = _on(H100)
    c["stages"][1]["device"] = "NVIDIA L4"  # ikinci evre başka kartta
    a = kd.audit(_root(tmp_path, c, s), exp, [], lambda c: c == GOOD)
    assert [(d["dosya"], d["olcut"]) for d in a["farklar"]] == [("dose/Qwen2.5-0.5B_en_number_ters.json", "ekran kartı")] and a["bildirilen_sapmayla"] == 1
    assert "sapma 1 ile bildirilen: H100 80GB" in a["farklar"][0]["beklenen"]


def test_expected_conditions_include_memory_and_any_declared_card():
    exp, _ = kd.expected()
    assert exp["bellek"] == "40GB" and (exp["sapma_kart"] is None or set(exp["sapma_kart"]) == {"sapma", "kart", "bellek"})
