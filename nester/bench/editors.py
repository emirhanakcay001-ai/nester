"""Düzeltme yöntemleri. Yeni yöntem: ``@editor("ad")`` ile süslenmiş, bağlam yöneticisi döndüren tek bir işlev.

Yöntem adı ayarlarıyla birlikte yazılır: ``lora:k=16,guard=one,steps=160``. Ayarlar sonuç dosyasına aynen geçer.
"""
from __future__ import annotations

import random
from collections.abc import Callable
from contextlib import contextmanager

import numpy as np
import torch
import torch.nn.functional as F

from .. import geometry as g
from ..baselines import LoRA, continuation_loss
from .measure import Session
from .tasks import Form

EDITORS: dict[str, Callable] = {}


def editor(name: str):
    """Bir düzeltme yöntemini adıyla kaydeden süsleyici."""
    def deco(fn):
        EDITORS[name] = fn
        return fn

    return deco


def parse(spec: str) -> tuple[str, dict]:
    """``ad:anahtar=değer,…`` yazımını ada ve seçeneklere ayırır."""
    name, _, rest = spec.partition(":")

    def conv(v: str):
        for t in (int, float):
            try:
                return t(v)
            except ValueError:
                pass
        return v

    return name, {k: conv(v) for k, v in (kv.split("=") for kv in rest.split(",") if kv)}


def apply(spec: str, s: Session, seed: int):
    """Adı ve seçenekleri verilen yöntemi uygular; çıkışta özgün model geri gelir."""
    name, kw = parse(spec)
    if name not in EDITORS:
        raise ValueError(f"bilinmeyen yöntem: {name}; var olanlar: {sorted(EDITORS)}")
    return EDITORS[name](s, seed, **kw)


# ---------------------------------------------------------------- cetvelin bilinen noktaları
@editor("none")
@contextmanager
def _none(s: Session, seed: int):
    yield {}


def _at_site(make):
    @contextmanager
    def fn(s: Session, seed: int, site: int | None = None):
        l = s.site if site is None else site
        with s.lm.edited({l: make(s, l, seed)}):
            yield {"site": l}

    return fn


EDITORS["mirror"] = _at_site(lambda s, l, seed: g.mirror(s.stats[l]))  # LEACE-Switch, arXiv:2605.05220
EDITORS["erase"] = _at_site(lambda s, l, seed: g.erase(s.stats[l]))  # LEACE ailesi, arXiv:2306.03819
EDITORS["random"] = _at_site(lambda s, l, seed: g.random_mirror(s.stats[l], np.random.default_rng(seed)))


@editor("swap")
@contextmanager
def _swap(s: Session, seed: int):
    """Çıkışta yalnız dokunulan biçimin iki belirtecini takas et (en sığ düzeltme)."""
    a, b = s.lm.encode_continuation(s.task.fit.one), s.lm.encode_continuation(s.task.fit.zero)
    if len(a) != 1 or len(b) != 1:
        raise ValueError("takas için iki biçim de tek belirteç olmalı")
    with s.lm.tokens_swapped([(a[0], b[0])]):
        yield {}


@editor("head")
@contextmanager
def _head(s: Session, seed: int):
    """En sığ doğrusal düzeltme: son vektörü, yalnız dokunulan çiftin çıkış satırları farkı boyunca yansıt.

    Dokunulan biçim tam döner; kardeşler yalnız çıkış satırları ona benzediği kadar değişir. Yayılmanın "sırf çıkış geometrisi" payını ölçer.
    """
    lm, f = s.lm, s.task.fit
    W = lm.model.lm_head.weight
    a, b = lm.encode_continuation(f.one)[0], lm.encode_continuation(f.zero)[0]
    u = (W[a] - W[b]).float().cpu().double().numpy()
    n = float(u @ u)
    with lm.edited({"final": g.AffineRank1(u=-2 * u / n, w=u, m=float(s.tau[0]) * u / n, c=np.zeros_like(u))}):
        yield {}


# ---------------------------------------------------------------- LoRA ailesi
def margins(lm, prompts: list[str], form: Form) -> torch.Tensor:
    """Türevlenebilir log P(one) − log P(zero)."""
    i1, i0 = lm.encode_continuation(form.one), lm.encode_continuation(form.zero)
    p = [lm.encode(x) for x in prompts]
    if len(i1) == len(i0) == 1:
        h = lm.hidden(p)
        lg = lm.logits(h[torch.arange(len(p), device=lm.device), torch.tensor([len(x) - 1 for x in p], device=lm.device)])
        return lg[:, i1[0]] - lg[:, i0[0]]

    def seq(c: list[int]) -> torch.Tensor:
        h = lm.hidden([x + c for x in p])
        pos = torch.tensor([[len(x) - 1 + j for j in range(len(c))] for x in p], device=lm.device)
        lp = F.log_softmax(lm.logits(h[torch.arange(len(p), device=lm.device)[:, None], pos]), -1)
        return lp.gather(-1, torch.tensor(c, device=lm.device)[None, :, None].expand(len(p), len(c), 1)).squeeze(-1).sum(1)

    return seq(i1) - seq(i0)


def guard_loss(lm, lora: LoRA, prompts: list[str], form: Form) -> torch.Tensor:
    """Koruma örnekleri: bu girdilerde bu KARDEŞ biçimin iki seçeneği arasındaki tercih özgün modeldeki gibi kalsın (ikili KL)."""
    with torch.no_grad(), lora.disabled():
        q = torch.sigmoid(margins(lm, prompts, form))
    m = margins(lm, prompts, form)
    ent = torch.special.entr(q) + torch.special.entr(1 - q)
    return (F.binary_cross_entropy_with_logits(m, q, reduction="none") - ent).mean()


def text_loss(lm, lora: LoRA, rows: list[dict]) -> torch.Tensor:
    """Kuralın GEÇMEDİĞİ sıradan metin konumlarında özgün modele KL; öğretmen, uyarlayıcı kapatılarak o anda hesaplanır."""
    seqs = [r["ids"] for r in rows]
    free = torch.zeros(len(seqs), max(map(len, seqs)), dtype=torch.bool, device=lm.device)
    for i, r in enumerate(rows):
        free[i, : len(r["ids"])] = r["free"].to(lm.device)
    if not free.any():
        return torch.zeros((), device=lm.device)
    with torch.no_grad(), lora.disabled():
        q = F.log_softmax(lm.logits(lm.hidden(seqs)[free]), -1)
    lp = F.log_softmax(lm.logits(lm.hidden(seqs)[free]), -1)
    return (q.exp() * (q - lp)).sum(-1).mean()


@editor("lora")
@contextmanager
def _lora(s: Session, seed: int, k: int = 0, guard: str = "none", rank: int = 4, where: str = "mlp_out", lr: float = 1e-3, beta: float = 1.0, gamma: float = 1.0,
          batch: int = 16, site_only: int = 0, target: float = -0.9, steps: int = 160, check: int = 40):
    """Tek biçimi ters öğreten LoRA + kural dışı metin koruması + ``k`` koruma örneği.

    ``guard``: korunan kardeşin adı, ``placebo`` (kuralla ilgisiz çift; aynı sayıda, aynı cümlelerle) ya da ``none``.
    Adım sayısı her koşulda aynıdır. J −1'de doyduğundan düzeltmenin gücü de eşitlenir; sonda doğrulama kümesinde J ≤ ``target``
    sağlanmadıysa ``reached`` yanlış olur ve o koşu karşıtlıklara girmez.
    """
    lm, t = s.lm, s.task
    names = {f.name: f for f in t.siblings} | {"placebo": Form("placebo", *t.placebo, t.fit.frame)}
    if (k > 0) != (guard != "none") or (guard != "none" and guard not in names):
        raise ValueError(f"k ve guard birlikte verilmeli; guard: {sorted(names)}")
    prompts = t.cal.prompts(t.fit)
    conts = [t.fit.zero if c else t.fit.one for c in t.cal.y]
    # Her iş için ayrı rastgelelik: aynı tohumda bütün koşullar aynı eğitim ve metin sırasını görür; dozlar iç içedir.
    r_batch, r_text, r_pool, r_guard = (random.Random(f"{seed}|{x}") for x in ("batch", "text", "pool", "guard"))
    pool = [t.guard.prompts(names[guard])[i] for i in r_pool.sample(range(len(t.guard.items)), len(t.guard.items))[:k]] if k else []
    lora = LoRA(lm, rank=rank, where=where, layers=[s.site] if site_only else None, seed=seed)
    opt = torch.optim.Adam(lora.params, lr=lr)
    order: list[int] = []
    log: dict = {}
    trace = []
    try:
        for step in range(1, steps + 1):
            if len(order) < batch:
                order = r_batch.sample(range(len(prompts)), len(prompts))
            idx, order = order[:batch], order[batch:]
            loss = task_l = continuation_loss(lm, [prompts[i] for i in idx], [conts[i] for i in idx])
            tl = text_loss(lm, lora, r_text.sample(s.text["fit"], 4))
            loss = loss + beta * tl
            if pool:
                gl = guard_loss(lm, lora, r_guard.sample(pool, min(batch, len(pool))), names[guard])
                loss = loss + gamma * gl
                log["guard_loss"] = float(gl.detach())
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(lora.params, 1.0)
            opt.step()
            if step % check == 0 or step == steps:
                trace.append(round(s.val_j(), 3))
        log.update(task_loss=float(task_l.detach()), text_loss=float(tl.detach()))
        yield {"guarded": guard, "k": k, "params": lora.n_params, "steps": steps, "reached": trace[-1] <= target, "val_j": trace, **log}
    finally:
        lora.remove()
