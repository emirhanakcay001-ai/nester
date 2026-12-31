"""Model yükleme: çıkış puanı bölmesi ağırlığa doğru işleniyor mu, 16 bitte taşan model 32 bite alınıyor mu? (indirme yok)"""
import pytest

torch = pytest.importorskip("torch")
transformers = pytest.importorskip("transformers")

from nester.tool import yukle as yk  # noqa: E402
from test_model import tiny  # noqa: E402


@pytest.fixture
def sahte(monkeypatch):
    """Hugging Face yüklemesi yerine minik modeli verir; istenen türü kaydeder."""
    lm = tiny("qwen3")
    istenen = []

    def model(ad, dtype=None, **k):
        istenen.append(dtype)
        m = tiny("qwen3").model
        if ad == "bolen":
            m.config.logits_scaling = 8.0
        if ad == "tasan" and dtype != torch.float32:
            with torch.no_grad():
                m.model.norm.weight.fill_(float("inf"))
        return m

    monkeypatch.setattr(transformers.AutoModelForCausalLM, "from_pretrained", staticmethod(model))
    monkeypatch.setattr(transformers.AutoTokenizer, "from_pretrained", staticmethod(lambda ad: lm.tok))
    monkeypatch.setattr(yk, "DENEME", ("abc", "gh jk"))
    return istenen


def test_logit_division_is_folded_into_the_head(sahte):
    a, b = yk.yukle("olagan", "32", "cpu"), yk.yukle("bolen", "32", "cpu")
    h = a.hidden([a.encode("abc")])
    assert torch.allclose(b.logits(h) * 8.0, a.logits(h), atol=1e-4) and b.model.config.logits_scaling == 8.0  # modelin kendi ayarı değiştirilmez
    assert a.duyarlik == "32" and a.n_parametre == b.n_parametre > 0 and a.katman_yolu == "model.layers"


def test_merged_model_is_saved_with_its_own_head_and_reproduces_the_edit(sahte, tmp_path, monkeypatch):
    """Düzeltilmiş modelin dosyası: ölçüm için değiştirilen çıkış katmanı değil, modelin kendi katmanı yazılır; düzeltme ağırlıklardadır."""
    from nester.tool import __main__ as cli, duzeltme as dz
    from nester.baselines import LoRA

    lm = yk.yukle("bolen", "32", "cpu")
    p = ["abc", "hello"]
    lora = LoRA(lm, rank=2, seed=0)
    with torch.no_grad():
        for x in lora.params:
            x.add_(0.05)
    takili = lm.score_pair(p, "p", "q")
    d = dz.Duzeltme.__new__(dz.Duzeltme)
    d.lm, d.lora, d.tarif, d.adim = lm, lora, dz.Tarif(rutbe=2), 1
    d.kaydet(tmp_path / "u")
    lora.remove()
    monkeypatch.setattr(lm.tok, "save_pretrained", lambda k: None, raising=False)
    cli.birlesik_yaz(lm, tmp_path / "u", tmp_path / "m")
    from safetensors.torch import load_file

    w = load_file(tmp_path / "m" / "model.safetensors")
    yeni = tiny("qwen3").model
    yeni.load_state_dict(w, strict=False)
    lg = lambda c: yeni(input_ids=torch.tensor([lm.encode(c)])).logits[0, -1]  # noqa: E731
    for c, v in zip(p, takili):
        assert (lg(c)[lm.encode("p")[0]] - lg(c)[lm.encode("q")[0]]).item() / 8.0 == pytest.approx(v, abs=1e-3)  # bölme (8) modelin ayarındadır, ağırlıkta değil


def test_cpu_defaults_to_32_bit_and_bad_values_are_refused(sahte):
    assert yk.yukle("olagan", aygit="cpu").duyarlik == "32" and sahte == [torch.float32]
    with pytest.raises(ValueError):
        yk.yukle("olagan", "8", "cpu")


def test_overflow_falls_back_to_32_bit(sahte, monkeypatch, capsys):
    monkeypatch.setattr(yk, "_onalti", lambda: ["b16"])
    asil = yk._sonlu
    # "oto" yalnız ekran kartında 16 biti seçer; burada kart yok, seçim taklit edilir
    monkeypatch.setattr(yk, "pick_device", lambda: "cpu")
    lm = _oto16("tasan")
    assert lm.duyarlik == "32" and asil(lm) and "taştı" in capsys.readouterr().out
    assert _oto16("olagan").duyarlik == "b16"


def _oto16(ad):
    """``yukle(ad, "oto")``nun ekran kartındaki yolunu işlemcide koşar."""
    class Aygit(str):
        def startswith(self, x):  # "cuda" sayılsın; tensörler işlemcide kalsın
            return x == "cuda" or str.startswith(self, x)

    return yk.yukle(ad, "oto", Aygit("cpu"))
