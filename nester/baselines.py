"""Rakip: LoRA ince ayarı (gradyanla), sıradan metni koruyan KL terimiyle.

Kayıp = ters biçime çapraz entropi + β · KL(özgün ‖ uyarlanmış), ikincisi sıradan metinde.
Uyarlayıcılar kancayla eklenir: çıkış ← çıkış + (α/r) · (giriş A) B. Bu, ağırlığa ΔW = (α/r) A B eklemekle aynıdır.
"""
from __future__ import annotations

import math
import random
from collections.abc import Callable, Sequence
from contextlib import contextmanager

import torch
import torch.nn.functional as F

from .model import LM


def target_modules(lm: LM, where: str, layers: Sequence[int] | None = None) -> list[tuple[str, torch.nn.Module]]:
    """``mlp_out``: MLP çıkış izdüşümü; ``all``: dikkat ve MLP'deki bütün doğrusal katmanlar."""
    out = []
    for l in range(len(lm.blocks)) if layers is None else layers:
        for name, mod in lm.blocks[l].named_modules():
            if not hasattr(mod, "weight") or getattr(mod, "weight", None) is None or mod.weight.ndim != 2:
                continue
            last = name.split(".")[-1]
            is_mlp_out = name.startswith("mlp") and last in ("c_proj", "down_proj")
            if where == "all" or (where == "mlp_out" and is_mlp_out):
                out.append((f"{l}.{name}", mod))
    if not out:
        raise ValueError(f"uygun katman yok: {where}")
    return out


class LoRA:
    """Seçilen matrislere takılan düşük rütbeli uyarlayıcı (LoRA); takılıp çıkarılabilir."""
    def __init__(self, lm: LM, rank: int = 4, alpha: float | None = None, where: str = "mlp_out", layers: Sequence[int] | None = None, seed: int = 0):
        self.lm, self.scale = lm, (alpha if alpha is not None else 2.0 * rank) / rank
        gen = torch.Generator().manual_seed(seed)
        self.params, self.pairs, self.handles, self.enabled = [], [], [], True
        for name, mod in target_modules(lm, where, layers):
            conv1d = mod.__class__.__name__ == "Conv1D"  # GPT-2: ağırlık (giriş, çıkış)
            din, dout = mod.weight.shape if conv1d else mod.weight.shape[::-1]
            A = torch.nn.Parameter((torch.randn(din, rank, generator=gen) / math.sqrt(din)).to(lm.device))
            B = torch.nn.Parameter(torch.zeros(rank, dout, device=lm.device))
            self.params += [A, B]
            self.pairs.append((name, mod, A, B, conv1d))
            self.handles.append(mod.register_forward_hook(self._hook(A, B)))
        self.n_params = sum(p.numel() for p in self.params)

    def _hook(self, A, B):
        def fn(mod, inp, out):
            return out + (((inp[0].float() @ A) @ B) * self.scale).to(out.dtype) if self.enabled else None

        return fn

    @contextmanager
    def disabled(self):
        """Uyarlayıcı geçici olarak kapalı: özgün model (öğretmen) aynı ağırlıklarla çalışır."""
        self.enabled = False
        try:
            yield
        finally:
            self.enabled = True

    def remove(self) -> None:
        for h in self.handles:
            h.remove()
        self.handles = []

    @torch.no_grad()
    def merge(self) -> Callable[[], None]:
        """Uyarlayıcıları gerçek ağırlığa yazar, kancaları kaldırır; geri alma işlevini döndürür."""
        old = [(mod, mod.weight.detach().clone()) for _, mod, _, _, _ in self.pairs]
        for _, mod, A, B, conv1d in self.pairs:
            d = (A @ B) * self.scale
            mod.weight.add_((d if conv1d else d.T).to(mod.weight.dtype))
        self.remove()

        def undo() -> None:
            with torch.no_grad():
                for mod, w in old:
                    mod.weight.copy_(w)

        return undo


def continuation_loss(lm: LM, prompts: Sequence[str], conts: Sequence[str]) -> torch.Tensor:
    """Ortalama −log P(devam | istem); çok belirteçli devamlar için belirteçlerin toplamı."""
    p, c = [lm.encode(x) for x in prompts], [lm.encode_continuation(x) for x in conts]
    h = lm.hidden([a + b for a, b in zip(p, c)])
    rows = [i for i, b in enumerate(c) for _ in b]
    cols = [len(a) - 1 + j for a, b in zip(p, c) for j in range(len(b))]
    tgt = torch.tensor([t for b in c for t in b], device=lm.device)
    sel = h[torch.tensor(rows, device=lm.device), torch.tensor(cols, device=lm.device)]
    return F.cross_entropy(lm.logits(sel), tgt, reduction="sum") / len(p)


def preservation_loss(lm: LM, refs: Sequence[dict]) -> torch.Tensor:
    """Sıradan metinde KL(özgün ‖ uyarlanmış).

    ``keep`` yoksa bütün konumların ortalaması. ``keep`` varsa o konumların ortalaması; ``shield`` da varsa ona, korunması
    istenen kural konumlarının AYRI ortalaması eklenir (az sayıdaki kural konumu kalabalıkta erimesin diye).
    """
    h = lm.hidden([r["ids"] for r in refs])
    parts: dict[str, list[torch.Tensor]] = {"keep": [], "shield": []}
    for i, r in enumerate(refs):
        q = r["lp"].to(lm.device).float().log_softmax(-1)
        lp = F.log_softmax(lm.logits(h[i, : len(r["ids"])]), -1)
        kl = (q.exp() * (q - lp)).sum(-1)
        parts["keep"].append(kl if r.get("keep") is None else kl[r["keep"].to(lm.device)])
        if r.get("shield") is not None:
            parts["shield"].append(kl[r["shield"].to(lm.device)])
    loss = h.new_zeros((), dtype=torch.float32)
    for v in parts.values():
        v = torch.cat(v) if v else None
        if v is not None and v.numel():
            loss = loss + v.mean()
    return loss


def alternating_tokens(lm: LM, swap: dict[int, int]) -> list[int]:
    """Sözlükte, sınıfı çevrilmiş ikizi de tek belirteç olan ek parçaları (kuralın yönettiği BÜTÜN biçimler).

    ``swap`` harf eşlemesidir (str.maketrans). Boşlukla başlayan (kelime başı) belirteçler alınmaz.
    """
    vocab = {lm.tok.decode([i]): i for i in range(lm.model.lm_head.weight.shape[0]) if i < len(lm.tok)}
    return sorted({i for s, i in vocab.items() if s and not s[0].isspace() and s.isalpha() and s.islower() and s.translate(swap) != s and s.translate(swap) in vocab})


def mask_rule_positions(refs: Sequence[dict], tokens: Sequence[int], threshold: float = 0.01, shield: Sequence[int] | None = None) -> list[dict]:
    """Özgün modelin, kuralın yönettiği biçimlere toplam > ``threshold`` olasılık verdiği konumları korumadan çıkar.

    ``shield`` belirteçleri verilirse, o biçimlerin geldiği konumlar ayrıca ve özel olarak korunur.
    """
    p = lambda r, tk: r["lp"][:, torch.tensor(list(tk))].float().exp().sum(-1) > threshold
    out = []
    for r in refs:
        q = {**r, "keep": ~p(r, tokens)}
        if shield is not None:
            q["shield"] = p(r, shield)
            q["keep"] = q["keep"] & ~q["shield"]
        out.append(q)
    return out


def train_lora(lm: LM, lora: LoRA, prompts: Sequence[str], conts: Sequence[str], refs: Sequence[dict], *, steps: int, beta: float = 1.0,
               lr: float = 1e-3, batch: int = 16, n_ref: int = 4, seed: int = 0, marks: Sequence[int] = (), on_mark: Callable[[int], None] | None = None,
               must: Sequence[dict] = ()) -> None:
    """Adam ile eğitim. ``marks`` adımlarında ``on_mark(adım)`` çağrılır (ölçüm; eğitim süresine sayılmamalı).

    ``must``: her adımda koruma cümlelerinin yarısı buradan seçilir (az geçen kalkan konumları her adımda bulunsun diye).
    """
    opt = torch.optim.Adam(lora.params, lr=lr)
    rng = random.Random(seed)
    order: list[int] = []
    for step in range(1, steps + 1):
        if len(order) < batch:
            order = rng.sample(range(len(prompts)), len(prompts))
        idx, order = order[:batch], order[batch:]
        loss = continuation_loss(lm, [prompts[i] for i in idx], [conts[i] for i in idx])
        if beta > 0:
            k = min(n_ref // 2, len(must))
            pick = rng.sample(list(must), k) + rng.sample(list(refs), min(n_ref - k, len(refs)))
            loss = loss + beta * preservation_loss(lm, pick)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(lora.params, 1.0)
        opt.step()
        if step in marks and on_mark:
            on_mark(step)
