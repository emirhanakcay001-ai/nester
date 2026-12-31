"""Model sarmalayıcısı, rastgele ağırlıklı küçük modellerde sınanır; ağ erişimi ve indirme yoktur."""
import numpy as np
import pytest

torch = pytest.importorskip("torch")
transformers = pytest.importorskip("transformers")

from nester import geometry as g  # noqa: E402
from nester.model import LM  # noqa: E402


class CharTok:
    """Her karakter bir belirteç; 'AB' tek belirteçtir (çok/single belirteçli yolu sınamak için)."""

    pad_token_id = 0
    eos_token_id = 0

    def __call__(self, text, add_special_tokens=True):
        ids, i = [], 0
        while i < len(text):
            if text[i : i + 2] == "AB":
                ids.append(60)
                i += 2
            else:
                ids.append(1 + ord(text[i]) % 50)
                i += 1
        return type("E", (), {"input_ids": ids})()


def tiny(kind):
    torch.manual_seed(0)
    if kind == "gpt2":
        cfg = transformers.GPT2Config(vocab_size=64, n_positions=64, n_embd=16, n_layer=3, n_head=2, bos_token_id=0, eos_token_id=0)
        m = transformers.GPT2LMHeadModel(cfg)
    else:
        cfg = transformers.Qwen3Config(vocab_size=64, hidden_size=16, intermediate_size=32, num_hidden_layers=3, num_attention_heads=2,
                                       num_key_value_heads=1, head_dim=8, max_position_embeddings=64)
        m = transformers.Qwen3ForCausalLM(cfg)
    return LM(m.float(), CharTok(), "cpu", max_batch_tokens=40)


PROMPTS = ["abc", "hello", "zq", "longer one", "x"]


@pytest.mark.parametrize("kind", ["gpt2", "qwen3"])
def test_scores_match_plain_forward_pass(kind):
    lm = tiny(kind)
    got = lm.score_pair(PROMPTS, "p", "q")
    for p, v in zip(PROMPTS, got):
        lg = lm.model(input_ids=torch.tensor([lm.encode(p)])).logits[0, -1]
        assert v == pytest.approx((lg[lm.encode("p")[0]] - lg[lm.encode("q")[0]]).item(), abs=1e-4)


@pytest.mark.parametrize("kind", ["gpt2", "qwen3"])
def test_multi_token_scoring(kind):
    lm = tiny(kind)
    got = lm.score_pair(PROMPTS, "pqr", "AB")
    for p, v in zip(PROMPTS, got):
        def seq(cont):
            ids = lm.encode(p) + cont
            lp = lm.model(input_ids=torch.tensor([ids])).logits[0].log_softmax(-1)
            return sum(lp[len(lm.encode(p)) - 1 + j, c].item() for j, c in enumerate(cont))
        assert v == pytest.approx(seq(lm.encode("pqr")) - seq([60]), abs=1e-4)
    single = lm.score_pair(PROMPTS, "p", "q")
    seqs = [lm.encode(p) for p in PROMPTS]
    both = lm._sequence_logprob(seqs, lm.encode("p")) - lm._sequence_logprob(seqs, lm.encode("q"))
    assert np.allclose(single, both, atol=1e-4)  # tek belirteçte iki yol aynı sonucu verir


@pytest.mark.parametrize("kind", ["gpt2", "qwen3"])
def test_features_edit_and_restore(kind):
    lm = tiny(kind)
    X = lm.last_features(PROMPTS, [0, 2, "final"])
    assert X[2].shape == (5, 16)
    base = lm.score_pair(PROMPTS, "p", "q")
    rng = np.random.default_rng(0)
    t = g.AffineRank1(u=rng.normal(size=16), w=rng.normal(size=16), m=rng.normal(size=16), c=rng.normal(size=16))
    with lm.edited({1: t}):
        assert not np.allclose(lm.score_pair(PROMPTS, "p", "q"), base)
        assert np.allclose(lm.last_features(PROMPTS, [1])[1], lm.last_features(PROMPTS, [1])[1])
    assert np.allclose(lm.score_pair(PROMPTS, "p", "q"), base)
    with lm.edited({"final": t}):  # son yerde kanca = formülün kendisi
        W = lm.model.lm_head.weight.numpy()
        z = t.apply(X["final"]) @ W.T
        assert np.allclose(lm.score_pair(PROMPTS, "p", "q"), z[:, lm.encode("p")[0]] - z[:, lm.encode("q")[0]], atol=1e-4)


@pytest.mark.parametrize("kind", ["gpt2", "qwen3"])
def test_head_folding_equals_hook_and_leaves_embeddings_alone(kind):
    lm = tiny(kind)
    rng = np.random.default_rng(1)
    X = rng.normal(size=(200, 16))
    y = rng.random(200) < 0.5
    X[y] += 1.0
    t = g.mirror(g.class_stats(X, y, 0.3))
    emb = lm.model.get_input_embeddings().weight.clone()
    W2, b2 = g.fold_into_head(lm.model.lm_head.weight.numpy(), None, t)
    with lm.edited({"final": t}):
        a = lm.score_pair(PROMPTS, "p", "q")
    with lm.head_replaced(W2, b2):
        b = lm.score_pair(PROMPTS, "p", "q")
    assert np.allclose(a, b, atol=1e-4)
    assert torch.equal(emb, lm.model.get_input_embeddings().weight)


def test_token_swap_negates_the_pair_and_touches_nothing_else():
    lm = tiny("qwen3")
    i, j = lm.encode("p")[0], lm.encode("q")[0]
    base, other = lm.score_pair(PROMPTS, "p", "q"), lm.score_pair(PROMPTS, "r", "s")
    with lm.tokens_swapped([(i, j)]):
        assert np.allclose(lm.score_pair(PROMPTS, "p", "q"), -base, atol=1e-5)
        assert np.allclose(lm.score_pair(PROMPTS, "r", "s"), other, atol=1e-5)


@pytest.mark.parametrize("kind", ["gpt2", "qwen3"])
def test_text_effect_is_zero_without_edit_and_positive_with_one(kind):
    lm = tiny(kind)
    texts = ["some text", "more"]
    ref = lm.text_reference(texts)
    r = lm.text_effect(ref)
    assert r["same_top1"] == 1.0 and abs(r["kl"]) < 1e-3 and abs(r["delta_nll"]) < 1e-6 and r["positions"] == 13
    assert lm.text_features(texts, [0])[0].shape == (13, 16)
    rng = np.random.default_rng(2)
    t = g.AffineRank1(u=3 * rng.normal(size=16), w=rng.normal(size=16), m=np.zeros(16), c=np.zeros(16))
    with lm.edited({"final": t}):
        assert lm.text_effect(ref)["kl"] > 1e-3


@pytest.mark.parametrize("kind", ["gpt2", "qwen3"])
@pytest.mark.parametrize("where", ["mlp_out", "all"])
def test_lora_trains_and_merging_equals_the_hook(kind, where):
    from nester.baselines import LoRA, train_lora

    lm = tiny(kind)
    base = lm.score_pair(PROMPTS, "p", "q")
    refs = lm.text_reference(["some text", "more words", "abc abc", "zzz"])
    lora = LoRA(lm, rank=2, where=where)
    assert np.allclose(lm.score_pair(PROMPTS, "p", "q"), base, atol=1e-5)  # B = 0: başta etkisiz
    marks = []
    train_lora(lm, lora, PROMPTS, ["q"] * 5, refs, steps=30, batch=4, n_ref=2, lr=1e-2, marks=(10, 30), on_mark=marks.append)
    trained = lm.score_pair(PROMPTS, "p", "q")
    assert marks == [10, 30] and (trained < base - 0.05).all()
    undo = lora.merge()
    assert np.allclose(lm.score_pair(PROMPTS, "p", "q"), trained, atol=1e-3)
    undo()
    assert np.allclose(lm.score_pair(PROMPTS, "p", "q"), base, atol=1e-5)


def test_lora_multi_token_continuation_loss_matches_scoring():
    from nester.baselines import continuation_loss

    lm = tiny("qwen3")
    seqs = [lm.encode(p) for p in PROMPTS]
    expected = -lm._sequence_logprob(seqs, lm.encode("pqr")).mean()
    assert continuation_loss(lm, PROMPTS, ["pqr"] * 5).item() == pytest.approx(expected, abs=1e-4)


def test_energy_integral():
    from nester.energy import EnergyMeter, integrate

    assert integrate([(0.0, 10.0), (1.0, 10.0), (3.0, 20.0)]) == pytest.approx(10 + 30)
    with EnergyMeter(idle_watts=5.0) as e:
        pass
    assert e.result["seconds"] >= 0


def test_sentence_picker():
    from nester.text import pick_sentences

    good = "This is a perfectly ordinary sentence with enough words in it."
    assert pick_sentences(good + " Too short. lower case start is not taken even when it is long enough for us.\n== Head ==") == [good]


def test_score_pairs_equals_one_by_one():
    lm = tiny("gpt2")
    pairs = [("p", "q"), ("pqr", "AB"), ("r", "s")]
    both = lm.score_pairs(PROMPTS, pairs)
    assert np.allclose(both, np.stack([lm.score_pair(PROMPTS, *x) for x in pairs], 1), atol=1e-4)


def test_half_precision_body_keeps_a_full_precision_head():
    lm = tiny("qwen3")
    full = lm.score_pair(PROMPTS, "p", "q")
    m = tiny("qwen3").model.half()
    half = LM(m, CharTok(), "cpu")
    assert half.model.lm_head.weight.dtype == torch.float32
    assert np.allclose(half.score_pair(PROMPTS, "p", "q"), full, atol=0.02)


def test_masked_preservation_ignores_rule_positions():
    from nester.baselines import mask_rule_positions, preservation_loss

    lm = tiny("qwen3")
    refs = lm.text_reference(["some text", "more words"])
    every = mask_rule_positions(refs, range(64), 0.5)
    assert not any(r["keep"].any() for r in every)
    none = mask_rule_positions(refs, [1], 1.0)
    assert all(r["keep"].all() for r in none)
    rng = np.random.default_rng(3)
    t = g.AffineRank1(u=3 * rng.normal(size=16), w=rng.normal(size=16), m=np.zeros(16), c=np.zeros(16))
    with lm.edited({"final": t}):
        assert float(preservation_loss(lm, none)) == pytest.approx(lm.text_effect(refs)["kl"], abs=2e-3)
        assert float(preservation_loss(lm, every)) == 0.0


def test_shield_adds_a_separate_average_for_the_protected_positions():
    from nester.baselines import mask_rule_positions, preservation_loss

    lm = tiny("qwen3")
    refs = lm.text_reference(["some text", "more words"])
    every = list(range(64))
    sh = mask_rule_positions(refs, every, 0.5, shield=every)
    assert not any(r["keep"].any() for r in sh) and all(r["shield"].all() for r in sh)
    rng = np.random.default_rng(3)
    t = g.AffineRank1(u=3 * rng.normal(size=16), w=rng.normal(size=16), m=np.zeros(16), c=np.zeros(16))
    with lm.edited({"final": t}):
        assert float(preservation_loss(lm, sh)) == pytest.approx(lm.text_effect(refs)["kl"], abs=2e-3)


def test_mirror_equals_leace_switch_on_balanced_data():
    """Bağımsız denetim: arXiv 2605.05220 Teorem 4.2 (LEACE-Switch), toplam kovaryansla; dengeli iki sınıfta aynı dönüşüm."""
    rng = np.random.default_rng(5)
    X = rng.normal(size=(800, 7)) @ rng.normal(size=(7, 7))
    y = np.arange(800) < 400
    X[y] += rng.normal(size=7)
    Z = y - y.mean()
    Xc = X - X.mean(0)
    Sxx, Sxz = Xc.T @ Xc / len(X), Xc.T @ Z[:, None] / len(X)
    val, vec = np.linalg.eigh(Sxx)
    W, Wi = vec @ np.diag(val**-0.5) @ vec.T, vec @ np.diag(val**0.5) @ vec.T
    P = (W @ Sxz) @ np.linalg.pinv(W @ Sxz)
    A = np.eye(7) - 2 * Wi @ P @ W
    ours = g.mirror(g.class_stats(X, y, 0.0))
    assert np.allclose(A, ours.matrix(), atol=1e-8)
    assert np.allclose(X @ A.T + X.mean(0) - A @ X.mean(0), ours.apply(X), atol=1e-8)


def test_free_choice_reports_the_models_own_top_token():
    lm = tiny("qwen3")
    tops = [int(lm.model(input_ids=torch.tensor([lm.encode(p)])).logits[0, -1].argmax()) for p in PROMPTS]
    y = np.array([True] * 5)
    r = lm.free_choice(PROMPTS, y, sorted(set(tops)), [])
    assert r["greedy_rule"] == 1.0 and r["greedy_reversed"] == 0.0 and 0 < r["mass"] < 1
    r = lm.free_choice(PROMPTS, y, [], sorted(set(tops)))
    assert r["greedy_reversed"] == 1.0
    rest = [i for i in range(64) if i not in tops]
    assert lm.free_choice(PROMPTS, y, rest, [])["greedy_reversed"] is None
