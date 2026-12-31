"""Yeni mimariler: sarmalayıcıdan okunan puanlar modelin kendi puanlarıyla aynı mı, uyarlayıcı takılıp sökülüyor mu? (rastgele ağırlıklı minik modeller; indirme yok)

Çok kipli modellerde (Gemma 4, Ministral 3, Qwen3.5) yalnız metin kısmı kullanılır; Gemma'nın yumuşak tavanı ve Granite'in puan bölmesi korunur.
"""
import pytest

torch = pytest.importorskip("torch")
tf = pytest.importorskip("transformers")

from nester.tool import duzeltme as dz, yukle as yk  # noqa: E402
from nester.baselines import LoRA, target_modules  # noqa: E402
from test_model import PROMPTS, CharTok  # noqa: E402

METIN = dict(vocab_size=64, hidden_size=32, intermediate_size=64, num_hidden_layers=4, num_attention_heads=2, num_key_value_heads=1, head_dim=16, max_position_embeddings=128)


def gemma4():
    if not hasattr(tf, "Gemma4Config"):
        pytest.skip("bu transformers sürümünde Gemma 4 yok")
    c = tf.Gemma4Config(text_config=METIN | dict(hidden_size_per_layer_input=8, vocab_size_per_layer_input=64, final_logit_softcapping=2.0, layer_types=["sliding_attention", "full_attention"] * 2, sliding_window=16, pad_token_id=0, num_kv_shared_layers=0), vision_config=None, audio_config=None)
    return tf.Gemma4ForConditionalGeneration(c)


def ministral3():
    if not hasattr(tf, "Mistral3Config") or not hasattr(tf, "Ministral3Config"):
        pytest.skip("bu transformers sürümünde Ministral 3 yok")
    c = tf.Mistral3Config(text_config=tf.Ministral3Config(**METIN), vision_config=dict(model_type="pixtral", hidden_size=16, intermediate_size=16, num_hidden_layers=1, num_attention_heads=1, head_dim=16, image_size=16, patch_size=8))
    return tf.Mistral3ForConditionalGeneration(c)


def qwen35():
    if not hasattr(tf, "Qwen3_5Config"):
        pytest.skip("bu transformers sürümünde Qwen3.5 yok")
    c = tf.Qwen3_5Config(text_config=METIN | dict(layer_types=["linear_attention", "linear_attention", "linear_attention", "full_attention"]), vision_config=dict(depth=1, hidden_size=16, intermediate_size=16, num_heads=1, out_hidden_size=32))
    return tf.Qwen3_5ForConditionalGeneration(c)


def apertus():
    if not hasattr(tf, "ApertusConfig"):
        pytest.skip("bu transformers sürümünde Apertus yok")
    return tf.ApertusForCausalLM(tf.ApertusConfig(**{k: v for k, v in METIN.items() if k != "head_dim"}))


def granite():
    return tf.GraniteForCausalLM(tf.GraniteConfig(**{k: v for k, v in METIN.items() if k != "head_dim"}, logits_scaling=6.0, residual_multiplier=0.3, embedding_multiplier=10.0))


@pytest.fixture(params=[gemma4, ministral3, qwen35, apertus, granite], ids=lambda f: f.__name__)
def cift(request, monkeypatch):
    """(sarmalayıcı, dokunulmamış tam model): aynı ağırlıklar."""
    torch.manual_seed(0)
    asil = request.param().float().eval()
    torch.manual_seed(0)
    monkeypatch.setattr(yk, "_ac", lambda ad, tur: request.param().to(tur).eval())
    monkeypatch.setattr(tf.AutoTokenizer, "from_pretrained", staticmethod(lambda ad: CharTok()))
    return yk.yukle("minik", "32", "cpu", toplu=60), asil


def test_scores_equal_the_models_own_output(cift):
    lm, asil = cift
    got = lm.score_pairs(PROMPTS, [("p", "q"), ("r", "s")])
    for p, v in zip(PROMPTS, got):
        lg = asil(input_ids=torch.tensor([lm.encode(p)])).logits[0, -1]
        for j, (a, b) in enumerate((("p", "q"), ("r", "s"))):
            assert v[j] == pytest.approx((lg[lm.encode(a)[0]] - lg[lm.encode(b)[0]]).item(), abs=2e-4)


def test_adapter_changes_the_output_trains_and_comes_off_cleanly(cift, tmp_path):
    lm, _ = cift
    once = lm.score_pairs(PROMPTS, [("p", "q")])
    assert len(target_modules(lm, "mlp_out")) == 4  # her katmanda bir tane
    lora = LoRA(lm, rank=2, seed=0)
    e = torch.optim.Adam(lora.params, lr=1e-2)
    from nester.baselines import continuation_loss

    ilk = None
    for _ in range(12):
        k = continuation_loss(lm, PROMPTS, ["p"] * 5)
        ilk = ilk or float(k.detach())
        e.zero_grad()
        k.backward()
        e.step()
    assert float(continuation_loss(lm, PROMPTS, ["p"] * 5).detach()) < ilk - 1e-3 and all(torch.isfinite(p).all() for p in lora.params)
    d = dz.Duzeltme.__new__(dz.Duzeltme)
    d.lm, d.lora, d.tarif, d.adim = lm, lora, dz.Tarif(rutbe=2), 12
    from safetensors.torch import load_file

    ad = next(iter(load_file(d.kaydet(tmp_path / "u") / "adapter_model.safetensors")))
    yol = ad.removeprefix("base_model.model.").rsplit(".lora_", 1)[0]
    assert dict(lm.tam_model.named_modules())[yol] is lora.pairs[0][1]  # uyarlayıcı dosyası, özgün modeldeki doğru katmanı gösteriyor
    lora.remove()
    assert abs(lm.score_pairs(PROMPTS, [("p", "q")]) - once).max() < 1e-6


def test_padding_does_not_leak_into_scores(cift):
    """Kısa cümle, uzun cümleyle aynı yığında okununca da aynı puanı alır."""
    lm, _ = cift
    tek = lm.score_pair(["zq"], "p", "q")
    lm.max_batch_tokens = 10_000
    assert lm.score_pair(["zq", "a much longer prompt than that"], "p", "q")[0] == pytest.approx(tek[0], abs=2e-4)
