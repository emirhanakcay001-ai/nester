"""Aracın düzeltme döngüsü: yalın tarif kilitli deneyin döngüsüyle bit bit aynı mı, hedefli koruma işini yapıyor mu, uyarlayıcı temiz sökülüyor mu? (minik model)"""
import json

import numpy as np
import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("transformers")

from nester.arac import duzeltme as dz  # noqa: E402
from nester.bench import editors  # noqa: E402
from nester.bench.tasks import Split  # noqa: E402
from test_bench import sess, toy  # noqa: E402, F401


def params(lora):
    return [p.detach().clone() for p in lora.params]


@pytest.mark.parametrize("onar", [False, True])
def test_plain_recipe_matches_the_locked_loop_bit_for_bit(sess, onar):
    lm, t = sess.lm, sess.task
    yakala = []
    gercek = editors.LoRA

    class Casus(gercek):
        def remove(self):
            yakala.append(params(self))
            super().remove()

    cal = t.cal
    if onar:  # kilitli deney onarımı, etiketleri çevirerek yapar
        t.cal = Split(cal.items, ~cal.y, cal.carriers)
    editors.LoRA = Casus
    try:
        with editors.apply("lora:steps=6,check=6", sess, 3):
            pass
    finally:
        editors.LoRA, t.cal = gercek, cal
    with dz.Duzeltme(lm, t, sess.text["fit"], dz.Tarif(adim=6), tohum=3, onar=onar) as d:
        assert list(d.adimlar()) == [1, 2, 3, 4, 5, 6]
        biz = params(d.lora)
    assert len(yakala[-1]) == len(biz) and all(torch.equal(a, b) for a, b in zip(yakala[-1], biz))
    assert max(float(b.abs().max()) for b in biz) > 0


def test_pausing_and_measuring_does_not_change_the_path(sess):
    lm, t = sess.lm, sess.task
    with dz.Duzeltme(lm, t, sess.text["fit"], dz.Tarif(adim=5), tohum=1) as d:
        list(d.adimlar())
        tek = params(d.lora)
    with dz.Duzeltme(lm, t, sess.text["fit"], dz.Tarif(adim=5), tohum=1) as d:
        assert list(d.adimlar(2)) == [1, 2]
        lm.score_pairs(t.test.prompts(t.fit)[:20], [(t.fit.one, t.fit.zero)])  # arada ölçüm
        assert list(d.adimlar()) == [3, 4, 5]
        iki = params(d.lora)
    assert all(torch.equal(a, b) for a, b in zip(tek, iki))


def test_lazy_masks_give_the_same_path_and_skip_unused_sentences(sess, monkeypatch):
    from dataclasses import replace

    lm, t = sess.lm, replace(sess.task, text_fit=sess.task.text_fit * 5)  # 60 cümle: seçim bütün listeyi açmadan yapılır
    monkeypatch.setattr(dz, "rule_classes", lambda lm, g: ([lm.encode(c)[0] for c in "prtv"], [lm.encode(c)[0] for c in "qsuw"]))
    toplu = dz.metin_satirlari(lm, t)
    tembel = dz.MetinHavuzu(lm, t)
    yol = {}
    for ad, m in (("toplu", toplu), ("tembel", tembel)):
        with dz.Duzeltme(lm, t, m, dz.Tarif(adim=2, oran=5e-3, metin_cumle=2), tohum=1) as d:
            list(d.adimlar())
            yol[ad] = params(d.lora)
    assert all(torch.equal(a, b) for a, b in zip(yol["toplu"], yol["tembel"]))
    assert 0 < sum(r is not None for r in tembel._satir) <= 4 < len(tembel)  # 2 adım × 2 cümle
    assert all(torch.equal(tembel[i]["free"], r["free"]) for i, r in enumerate(toplu))


def test_rule_tokens_are_searched_once_per_model_and_rule(sess, monkeypatch):
    """Sözlük taraması pahalıdır: aynı modelde aynı kural için yinelenmez; başka biçimlerle kurulmuş kural için yeniden yapılır."""
    from dataclasses import replace

    kez, asil = [], dz.rule_classes
    monkeypatch.setattr(dz, "rule_classes", lambda lm, t: kez.append(1) or asil(lm, t))
    sess.lm.__dict__.pop("_kural_belirtecleri", None)
    a, b = dz._Hafif(sess.lm, sess.task), dz._Hafif(sess.lm, sess.task)
    assert len(kez) == 1 and (a.ids_one, a.ids_zero) == (b.ids_one, b.ids_zero) == tuple(asil(sess.lm, sess.task))
    dz._Hafif(sess.lm, replace(sess.task, forms=sess.task.forms[:2]))
    assert len(kez) == 2


def test_overflow_inside_training_is_an_explicit_error(sess):
    """Eğitimde sayı olmayan kayıp: sessizce sürmez, ağırlıklara da bulaşmaz."""
    from nester.arac.olcum import Tasma

    d = dz.Duzeltme(sess.lm, sess.task, sess.text["fit"], dz.YALIN, 0)
    list(d.adimlar(2))
    once = [p.detach().clone() for p in d.lora.params]
    asil = dz.continuation_loss
    try:
        dz.continuation_loss = lambda *a: asil(*a) * float("nan")
        with pytest.raises(Tasma, match="3. eğitim adımında"):
            list(d.adimlar(3))
    finally:
        dz.continuation_loss = asil
    assert all(torch.equal(a, b) for a, b in zip(once, d.lora.params))
    d.kaldir()


def test_adapter_is_removed_even_after_an_error(sess):
    lm, t = sess.lm, sess.task
    once = lm.score_pairs(t.test.prompts(t.fit)[:20], [(t.fit.one, t.fit.zero)])
    with pytest.raises(RuntimeError):
        with dz.Duzeltme(lm, t, sess.text["fit"], dz.Tarif(adim=3), tohum=0) as d:
            list(d.adimlar(2))
            raise RuntimeError("yarıda kaldı")
    assert np.array_equal(once, lm.score_pairs(t.test.prompts(t.fit)[:20], [(t.fit.one, t.fit.zero)]))


def _egit(sess, tarif, havuz, adim=40):
    lm, t = sess.lm, sess.task
    f = t.siblings[0]
    p, y = t.test.prompts(f), t.test.y
    b = lm.score_pairs(p, [(t.fit.one, t.fit.zero), (f.one, f.zero)])
    with dz.Duzeltme(lm, t, sess.text["fit"], tarif, tohum=0, havuz=havuz) as d:
        list(d.adimlar(adim))
        s = lm.score_pairs(p, [(t.fit.one, t.fit.zero), (f.one, f.zero)])
    ay = lambda S, k: S[y, k].mean() - S[~y, k].mean()
    return [1 - ay(s, k) / ay(b, k) for k in (0, 1)]  # doz: düzeltilen biçim, korunan biçim


def test_targeted_protection_holds_the_protected_form_back(sess):
    """Minik modelde bütün biçimler tek düğmeye bağlıdır; koruma burada düzeltmeyi de yavaşlatır. Sınanan: korunan biçim, korumasız hâline göre belirgin az oynar."""
    lm, t = sess.lm, sess.task
    f = t.siblings[0]
    havuz = [dz.koru_kurali(lm, "kardes", t.guard.prompts(f), t.guard.y, (f,))]
    yalin = _egit(sess, dz.Tarif(adim=100, oran=5e-3), [], 100)
    kor = {ad: _egit(sess, dz.Tarif(adim=100, oran=5e-3, **ek), havuz, 100) for ad, ek in (("zayıf", {"koru_kl": 1.0}), ("güçlü", {"koru_kl": 4.0}), ("doz", {"koru_doz": 3.0}), ("ikisi", {"koru_kl": 1.0, "koru_doz": 3.0, "koru_zor": True}))}
    assert yalin[1] > 1.2 and all(v[1] < 0.75 * yalin[1] for v in kor.values()), (yalin, kor)
    assert kor["güçlü"][1] < kor["zayıf"][1] and kor["ikisi"][1] < kor["zayıf"][1]


def test_batched_guard_equals_the_sentence_by_sentence_definition(sess):
    """Havuzda biçim sayısı farklı kurallar varken de kayıp, cümle cümle tanımıyla aynıdır."""
    import torch.nn.functional as F

    lm, t = sess.lm, sess.task
    f = t.siblings
    h = [dz.koru_kurali(lm, "a", t.guard.prompts(f[0]), t.guard.y, f[:2]), dz.koru_kurali(lm, "b", t.guard.prompts(f[0])[:20], t.guard.y[:20], (f[2],))]
    for ek in ({"koru_kl": 1.5}, {"koru_doz": 2.0}, {"koru_kl": 1.0, "koru_doz": 3.0, "koru_tek": True, "koru_iyi": 0.25, "koru_pay": 0.02}):
        T = dz.Tarif(adim=6, oran=5e-3, **ek)
        with dz.Duzeltme(lm, t, sess.text["fit"], T, tohum=4, havuz=h) as d:
            list(d.adimlar(6))
            durum = d._koru.getstate()
            toplu = float(d._koruma_kaybi().detach())
            d._koru.setstate(durum)
            kural = d._koru_sec()
            toplam = 0.0
            for k, i in [(k, d._koru.randrange(len(h[k].dizi))) for k in kural]:
                q = h[k]
                lg = lm.logits(lm.hidden([q.dizi[i]])[0, -1:])[0]
                m, m0 = lg[q.bir] - lg[q.sifir], q.ozgun[i]
                g = (m - m0) / (q.olcek / 2)
                g = torch.relu(-g * q.isaret[i] - T.koru_pay).square() + T.koru_iyi * torch.relu(g * q.isaret[i] - T.koru_pay).square() if T.koru_tek else torch.relu(g.abs() - T.koru_pay).square()
                p = torch.sigmoid(m0)
                kl = F.binary_cross_entropy_with_logits(m, p, reduction="none") - torch.special.entr(p) - torch.special.entr(1 - p)
                toplam += float((T.koru_doz * g.mean() + T.koru_kl * kl.mean()).detach())
            assert toplu == pytest.approx(toplam / len(kural), rel=2e-3, abs=1e-6), ek


def test_one_sided_guard_ignores_improvement_and_free_play(sess):
    """Tek yönlü ceza: doğruya kayma bedava, yanlışa kayma cezalı; pay içindeki kayma cezasız."""
    lm, t = sess.lm, sess.task
    f = t.siblings[0]
    q = dz.koru_kurali(lm, "k", t.guard.prompts(f), t.guard.y, (f,))
    def ceza(kay, **ek):
        h = dz.KoruKurali(q.ad, q.dizi, q.bir, q.sifir, q.ozgun - kay * q.isaret[:, None] * q.olcek / 2, q.olcek, q.isaret)  # özgün puanlar ters yönde kaydırılır: model şimdi ``kay`` kadar "doğruya" kaymış görünür
        with dz.Duzeltme(lm, t, sess.text["fit"], dz.Tarif(koru_doz=1.0, **ek), havuz=[h]) as d:
            return float(d._koruma_kaybi().detach())
    assert ceza(0.5) == pytest.approx(0.25, abs=1e-3) == ceza(-0.5)
    assert ceza(0.5, koru_tek=True) == pytest.approx(0.0, abs=1e-6) and ceza(-0.5, koru_tek=True) == pytest.approx(0.25, abs=1e-3)
    assert ceza(0.5, koru_tek=True, koru_iyi=0.2) == pytest.approx(0.05, abs=1e-3) and ceza(-0.5, koru_tek=True, koru_iyi=0.2) == pytest.approx(0.25, abs=1e-3)
    assert ceza(-0.5, koru_tek=True, koru_pay=0.1) == pytest.approx(0.16, abs=1e-3) and ceza(-0.05, koru_pay=0.1) == pytest.approx(0.0, abs=1e-6)


def test_guard_needs_a_pool_and_single_piece_forms(sess):
    lm, t = sess.lm, sess.task
    with pytest.raises(ValueError):
        dz.Duzeltme(lm, t, sess.text["fit"], dz.Tarif(koru_kl=1.0))
    from nester.bench.tasks import Form

    with pytest.raises(ValueError):
        dz.koru_kurali(lm, "x", t.guard.prompts(t.fit), t.guard.y, (Form("uzun", "pq", "r"),))


def test_hard_sampling_prefers_the_rule_that_drifts_most(sess):
    lm, t = sess.lm, sess.task
    h = [dz.koru_kurali(lm, str(i), t.guard.prompts(f), t.guard.y, (f,)) for i, f in enumerate(t.siblings)]
    with dz.Duzeltme(lm, t, sess.text["fit"], dz.Tarif(koru_kl=1.0, koru_zor=True, koru_yigin=12), havuz=h) as d:
        assert sorted(np.bincount(d._koru_sec(), minlength=3)) == [4, 4, 4]  # henüz kayma yok: eşit
        d._kayma = np.array([0.0, 0.0, 5.0])
        assert np.bincount(d._koru_sec(), minlength=3)[2] == 8  # yarısı eşit (2+2+2), öteki yarısı en çok kayana


def test_schedule_and_recipe_text():
    t = dz.tarif_oku("koru:koru_kl=1,koru_doz=2.5,isinma=4,sonme=1,adim=20,koru_zor=0")
    assert (t.ad, t.koru_kl, t.koru_doz, t.isinma, t.sonme, t.adim, t.koru_zor, t.oran) == ("koru", 1.0, 2.5, 4, True, 20, False, 1e-3)
    k = [t.oran_kati(i) for i in range(1, 21)]
    assert k[:4] == [0.25, 0.5, 0.75, 1.0] and all(a >= b for a, b in zip(k[3:], k[4:])) and k[-1] < 0.02
    assert [dz.YALIN.oran_kati(i) for i in (1, 80, 160)] == [1.0, 1.0, 1.0] and not dz.YALIN.korumali
    with pytest.raises(ValueError):
        dz.tarif_oku("x:hiz=3")


def test_saved_adapter_reproduces_the_edit_through_merge_and_file(sess, tmp_path):
    from safetensors.torch import load_file

    lm, t = sess.lm, sess.task
    p, c = t.test.prompts(t.fit)[:30], [(t.fit.one, t.fit.zero)]
    once = lm.score_pairs(p, c)
    with dz.Duzeltme(lm, t, sess.text["fit"], dz.Tarif(adim=8, oran=5e-3), tohum=0) as d:
        list(d.adimlar())
        takili = lm.score_pairs(p, c)
        yol = d.kaydet(tmp_path / "uyarlayici", "minik")
        w = load_file(yol / "adapter_model.safetensors")
        ayar = json.loads((yol / "adapter_config.json").read_text())
        assert ayar["target_modules"] == ["mlp.down_proj"] and ayar["lora_alpha"] / ayar["r"] == d.lora.scale
        for ad, mod, A, B, _ in d.lora.pairs:
            k = f"base_model.model.model.layers.{ad}"
            assert torch.allclose((w[k + ".lora_B.weight"] @ w[k + ".lora_A.weight"]) * d.lora.scale, ((A @ B) * d.lora.scale).T.cpu(), atol=1e-6)
        geri = d.birlestir()
        assert np.allclose(lm.score_pairs(p, c), takili, atol=1e-3)
        geri()
    assert np.allclose(lm.score_pairs(p, c), once, atol=1e-4) and np.abs(takili - once).max() > 0.2


def test_text_drift_matches_the_session_measure(sess):
    lm, t = sess.lm, sess.task
    with dz.Duzeltme(lm, t, sess.text["fit"], dz.Tarif(adim=6, oran=5e-3), tohum=0) as d:
        list(d.adimlar())
        a, b = dz.metin_kaymasi(lm, d.lora, sess.text["eval"]), sess._text_kl("eval")
    assert a["free"] == pytest.approx(b["free"], rel=2e-2, abs=1e-4)
