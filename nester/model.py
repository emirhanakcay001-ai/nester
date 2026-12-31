"""Dil modeli sarmalayıcısı: özellik okuma, düzenleme kancaları, aday puanlama, sıradan metin ölçümü.

Düzenleme yerleri ("site")
* tam sayı ``l`` : l numaralı bloğun çıkışı (artık akım)
* ``"final"``    : son normalleştirmeden sonra, çıkış matrisinden hemen önce
"""
from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from contextlib import contextmanager

import numpy as np
import torch
import torch.nn.functional as F

from .geometry import AffineRank1

Site = int | str


def pick_device() -> str:
    """Kullanılacak aygıt: ekran kartı, Mac grafik işlemcisi ya da işlemci."""
    if torch.cuda.is_available():
        return "cuda"
    return "mps" if torch.backends.mps.is_available() else "cpu"


def deterministic_from_env() -> bool:
    """``NESTER_BELIRLI=1`` ise katı belirli kipi açar: aynı komut aynı sayıyı verir. Grafik işlemcide ``CUBLAS_WORKSPACE_CONFIG=:4096:8`` de gerekir.

    Olağan kipte grafik işlemcideki dikkat çekirdeklerinin geri yayılımı sıra garantisi vermez; aynı kod ve tohumla iki eğitim birebir aynı
    çıkmaz. "Yalnız uyarı" kipi bunu değiştirmez; katı kipte iki koşu birebir aynıdır (25.12.2026'da ölçüldü: results/dev/k6_repeatability).
    Katı kipte belirli sürümü olmayan bir işlem kalırsa PyTorch hata verir (sessizce belirsiz kalmaz).
    """
    on = os.environ.get("NESTER_BELIRLI") == "1"
    if on:
        torch.use_deterministic_algorithms(True)
        torch.backends.cudnn.deterministic, torch.backends.cudnn.benchmark = True, False
    return on


class LM:
    """Hugging Face nedensel dil modeli üzerinde ince bir katman (GPT-2 ve Llama/Qwen aileleri)."""

    def __init__(self, model, tokenizer, device: str | None = None, max_batch_tokens: int = 6000) -> None:
        self.model, self.tok = model.eval(), tokenizer
        self.device = device or str(next(model.parameters()).device)
        self.max_batch_tokens = max_batch_tokens
        for p in self.model.parameters():
            p.requires_grad_(False)
        self.gpt2 = hasattr(model, "transformer")
        if not self.gpt2 and not (hasattr(model, "model") and hasattr(model.model, "layers") and hasattr(model, "lm_head")):
            raise NotImplementedError(f"desteklenmeyen mimari: {type(model).__name__} (GPT-2 ve Llama/Qwen/OLMo aileleri desteklenir)")
        self.body = model.transformer if self.gpt2 else model.model
        self.blocks = self.body.h if self.gpt2 else self.body.layers
        self.final_norm = self.body.ln_f if self.gpt2 else self.body.norm
        self.pad = tokenizer.pad_token_id if tokenizer.pad_token_id is not None else tokenizer.eos_token_id
        head = model.lm_head
        if head.weight.dtype != torch.float32:  # gövde 16 bit olsa da kararı veren çıkış katmanı 32 bitte çalışır
            new = torch.nn.Linear(head.weight.shape[1], head.weight.shape[0], bias=head.bias is not None)
            new.weight = torch.nn.Parameter(head.weight.detach().float().clone(), requires_grad=False)
            if head.bias is not None:
                new.bias = torch.nn.Parameter(head.bias.detach().float().clone(), requires_grad=False)
            model.lm_head = new.to(self.device)
        self._edits: dict[Site, Callable[[torch.Tensor], torch.Tensor]] = {}
        self._capture: dict[Site, torch.Tensor] = {}
        self._want: set[Site] = set()
        self.capture_after_edit = False  # True: ölçümde düzenlenmiş değer okunur; False: istatistik için düzenleme öncesi
        self.tokens_forward = 0  # işlenen gerçek (dolgusuz) belirteç sayısı
        self.final_norm.register_forward_hook(self._hook("final"))
        for l, b in enumerate(self.blocks):
            b.register_forward_hook(self._hook(l))

    @classmethod
    def load(cls, name: str, dtype: torch.dtype | None = None, device: str | None = None, **kw) -> "LM":
        from transformers import AutoModelForCausalLM, AutoTokenizer

        deterministic_from_env()
        device = device or pick_device()
        tok = AutoTokenizer.from_pretrained(name)
        model = AutoModelForCausalLM.from_pretrained(name, dtype=dtype or torch.float32).to(device)
        return cls(model, tok, device, **kw)

    # ------------------------------------------------------------------ kancalar
    def _hook(self, site: Site):
        def fn(mod, inp, out):
            x = out[0] if isinstance(out, tuple) else out
            edit = self._edits.get(site)
            y = x if edit is None else edit(x)
            if site in self._want:
                self._capture[site] = y if self.capture_after_edit else x
            if edit is None:
                return None
            return (y,) + tuple(out[1:]) if isinstance(out, tuple) else y

        return fn

    def as_edit(self, t: AffineRank1) -> Callable[[torch.Tensor], torch.Tensor]:
        """x' = x + u (w·(x − m)) + c, her konumda. Hesap 32 bitte yapılır, sonuç modelin duyarlığına döner."""
        u, w, m, c = (torch.as_tensor(np.asarray(v), dtype=torch.float32, device=self.device) for v in (t.u, t.w, t.m, t.c))
        return lambda x: (x.float() + ((x.float() - m) @ w)[..., None] * u + c).to(x.dtype)

    @contextmanager
    def edited(self, edits: dict[Site, AffineRank1]):
        """Geçici düzenleme (kanca). Çıkışta önceki durum geri gelir."""
        old = dict(self._edits)
        self._edits.update({s: self.as_edit(t) for s, t in edits.items()})
        try:
            yield self
        finally:
            self._edits = old

    @contextmanager
    def head_replaced(self, W: np.ndarray, b: np.ndarray):
        """Çıkış matrisini geçici olarak değiştir (kancasız, gerçek ağırlık). Giriş gömmesi etkilenmez."""
        old = self.model.lm_head
        new = torch.nn.Linear(W.shape[1], W.shape[0], bias=True)
        with torch.no_grad():
            new.weight.copy_(torch.as_tensor(W, dtype=torch.float32))
            new.bias.copy_(torch.as_tensor(b, dtype=torch.float32))
        dtype = old.weight.dtype
        self.model.lm_head = new.to(self.device, dtype).requires_grad_(False)
        try:
            yield self
        finally:
            self.model.lm_head = old

    @contextmanager
    def tokens_swapped(self, pairs: Sequence[tuple[int, int]]):
        """Çıkışta belirteç çiftlerinin yerini değiştir (= çıkış matrisinde iki satırı takas etmek)."""

        def fn(mod, inp, out):
            y = out.clone()
            for a, b in pairs:
                y[..., a], y[..., b] = out[..., b], out[..., a]
            return y

        h = self.model.lm_head.register_forward_hook(fn)
        try:
            yield self
        finally:
            h.remove()

    # ------------------------------------------------------------------ temel ileri geçiş
    def logits(self, h: torch.Tensor) -> torch.Tensor:
        """Çıkış matrisini uygular; her zaman 32 bit sonuç verir."""
        return self.model.lm_head(h.to(self.model.lm_head.weight.dtype)).float()

    def encode(self, text: str) -> list[int]:
        return self.tok(text).input_ids

    def encode_continuation(self, text: str) -> list[int]:
        return self.tok(text, add_special_tokens=False).input_ids

    def _pad(self, seqs: Sequence[Sequence[int]]) -> tuple[torch.Tensor, torch.Tensor]:
        n = max(map(len, seqs))
        ids = torch.full((len(seqs), n), self.pad, dtype=torch.long)
        att = torch.zeros((len(seqs), n), dtype=torch.long)
        for i, s in enumerate(seqs):
            ids[i, : len(s)] = torch.tensor(s)
            att[i, : len(s)] = 1
        return ids.to(self.device), att.to(self.device)

    def hidden(self, seqs: Sequence[Sequence[int]]) -> torch.Tensor:
        """Son normalleştirme sonrası gizli durumlar (çıkış matrisi uygulanmadan)."""
        ids, att = self._pad(seqs)
        self.tokens_forward += int(att.sum())
        return self.body(input_ids=ids, attention_mask=att, use_cache=False).last_hidden_state

    def batches(self, seqs: Sequence[Sequence[int]]):
        """Benzer uzunluktakileri birlikte işleyen toplu işler; sıra numaralarını verir."""
        order = sorted(range(len(seqs)), key=lambda i: len(seqs[i]))
        cur: list[int] = []
        for i in order:
            if cur and (len(cur) + 1) * len(seqs[i]) > self.max_batch_tokens:
                yield cur
                cur = []
            cur.append(i)
        if cur:
            yield cur

    # ------------------------------------------------------------------ özellikler
    @torch.no_grad()
    def last_features(self, prompts: Sequence[str], sites: Sequence[Site]) -> dict[Site, np.ndarray]:
        """Her istemin son belirtecindeki vektörler (o yerin kendi düzenlemesinden önce)."""
        seqs = [self.encode(p) for p in prompts]
        out = {s: None for s in sites}
        self._want = set(sites)
        try:
            for idx in self.batches(seqs):
                self.hidden([seqs[i] for i in idx])
                pos = torch.tensor([len(seqs[i]) - 1 for i in idx], device=self.device)
                row = torch.arange(len(idx), device=self.device)
                for s in sites:
                    v = self._capture[s][row, pos].float().cpu().numpy()
                    if out[s] is None:
                        out[s] = np.empty((len(seqs), v.shape[1]))
                    out[s][idx] = v
        finally:
            self._want, self._capture = set(), {}
        return out

    @torch.no_grad()
    def text_features(self, texts: Sequence[str], sites: Sequence[Site]) -> dict[Site, np.ndarray]:
        """Sıradan metnin bütün konumlarındaki vektörler (koruma terimi için)."""
        seqs = [self.encode(t) for t in texts]
        acc = {s: [] for s in sites}
        self._want = set(sites)
        try:
            for idx in self.batches(seqs):
                self.hidden([seqs[i] for i in idx])
                keep = torch.zeros(len(idx), max(len(seqs[i]) for i in idx), dtype=torch.bool, device=self.device)
                for j, i in enumerate(idx):
                    keep[j, : len(seqs[i])] = True
                for s in sites:
                    acc[s].append(self._capture[s][keep].float().cpu().numpy())
        finally:
            self._want, self._capture = set(), {}
        return {s: np.concatenate(v).astype(float) for s, v in acc.items()}

    # ------------------------------------------------------------------ puanlama
    def score_pair(self, prompts: Sequence[str], one: str, zero: str) -> np.ndarray:
        """log P(one | istem) − log P(zero | istem)."""
        return self.score_pairs(prompts, [(one, zero)])[:, 0]

    @torch.no_grad()
    def score_pairs(self, prompts: Sequence[str], pairs: Sequence[tuple[str, str]]) -> np.ndarray:
        """Her istem × biçim çifti için log P(one) − log P(zero).

        İki biçimi de tek belirteç olan çiftler tek ileri geçişte birlikte puanlanır; çok belirteçli
        biçimler dizi olarak (belirteç log-olasılıklarının toplamıyla) puanlanır.
        """
        seqs = [self.encode(p) for p in prompts]
        enc = [(self.encode_continuation(o), self.encode_continuation(z)) for o, z in pairs]
        out = np.empty((len(seqs), len(pairs)))
        single = [k for k, (o, z) in enumerate(enc) if len(o) == 1 and len(z) == 1]
        if single:
            i1 = torch.tensor([enc[k][0][0] for k in single], device=self.device)
            i0 = torch.tensor([enc[k][1][0] for k in single], device=self.device)
            for idx in self.batches(seqs):
                h = self.hidden([seqs[i] for i in idx])
                pos = torch.tensor([len(seqs[i]) - 1 for i in idx], device=self.device)
                lg = self.logits(h[torch.arange(len(idx), device=self.device), pos])
                out[np.ix_(idx, single)] = (lg[:, i1] - lg[:, i0]).cpu().numpy()
        for k, (o, z) in enumerate(enc):
            if k not in single:
                out[:, k] = self._sequence_logprob(seqs, o) - self._sequence_logprob(seqs, z)
        return out

    @torch.no_grad()
    def _sequence_logprob(self, seqs: list[list[int]], cont: list[int]) -> np.ndarray:
        full = [s + cont for s in seqs]
        out = np.empty(len(seqs))
        k = len(cont)
        tgt = torch.tensor(cont, device=self.device)
        for idx in self.batches(full):
            h = self.hidden([full[i] for i in idx])
            pos = torch.tensor([[len(seqs[i]) - 1 + j for j in range(k)] for i in idx], device=self.device)
            sel = h[torch.arange(len(idx), device=self.device)[:, None], pos]
            lp = F.log_softmax(self.logits(sel), -1)
            out[idx] = lp.gather(-1, tgt[None, :, None].expand(len(idx), k, 1)).squeeze(-1).sum(1).cpu().numpy()
        return out

    @torch.no_grad()
    def free_choice(self, prompts: Sequence[str], y: np.ndarray, ids_one: Sequence[int], ids_zero: Sequence[int]) -> dict[str, float]:
        """Seçenek verilmeden: modelin en olası sonraki belirteci kuralın yönettiği bir biçim mi, öyleyse hangi sınıftan?

        ``mass``: kuralın biçimlerine düşen toplam olasılık; ``greedy_rule``: en olası belirtecin bir kural biçimi olma oranı;
        ``greedy_reversed``: bunların içinde kelimenin sınıfına TERS olanların oranı (kural yerindeyse ≈ 0, dönmüşse ≈ 1).
        """
        seqs = [self.encode(p) for p in prompts]
        cls = torch.full((self.model.lm_head.weight.shape[0],), -1, device=self.device)
        cls[torch.tensor(list(ids_zero), dtype=torch.long, device=self.device)] = 0
        cls[torch.tensor(list(ids_one), dtype=torch.long, device=self.device)] = 1
        mass, top = np.empty(len(seqs)), np.empty(len(seqs), dtype=int)
        for idx in self.batches(seqs):
            h = self.hidden([seqs[i] for i in idx])
            pos = torch.tensor([len(seqs[i]) - 1 for i in idx], device=self.device)
            pr = self.logits(h[torch.arange(len(idx), device=self.device), pos]).softmax(-1)
            mass[idx] = pr[:, cls >= 0].sum(-1).cpu().numpy()
            top[idx] = cls[pr.argmax(-1)].cpu().numpy()
        hit = top >= 0
        return {"mass": float(mass.mean()), "greedy_rule": float(hit.mean()), "greedy_reversed": float((top[hit] != np.asarray(y)[hit]).mean()) if hit.any() else None}

    # ------------------------------------------------------------------ sıradan metin
    @torch.no_grad()
    def text_reference(self, texts: Sequence[str]) -> list[dict]:
        """Özgün modelin sıradan metindeki dağılımları.

        Dağılımın tamamı 16 bitte tutulur (bellek); en olası belirteç ve metindeki gerçek belirtecin
        log-olasılığı ise 32 bitte ayrıca saklanır ki yuvarlama "aynı tahmin" ölçüsünü bozmasın.
        """
        out = []
        for t in texts:
            ids = self.encode(t)
            lp = F.log_softmax(self.logits(self.hidden([ids])[0]), -1)
            nxt = torch.tensor(ids[1:] + ids[:1], device=self.device)[:, None]
            out.append({"ids": ids, "lp": lp.half().cpu(), "top": lp.argmax(-1).cpu(), "next": lp.gather(1, nxt)[:-1, 0].cpu()})
        return out

    @torch.no_grad()
    def text_effect(self, ref: Sequence[dict], batch: int = 8) -> dict[str, float]:
        """Sıradan metinde yan etki: KL(özgün ‖ düzenlenmiş), aynı en olası belirteç oranı, belirteç başına kayıp artışı.

        Kayıtlarda ``keep`` maskesi varsa (kural dışı konumlar) KL ve aynı-tahmin o konumlar için ayrıca verilir (``nonrule_*``).
        """
        kl = same = dnll = kl_k = same_k = 0.0
        n = m = n_k = 0
        order = sorted(ref, key=lambda r: len(r["ids"]))
        for i in range(0, len(order), batch):
            group = order[i : i + batch]
            h = self.hidden([r["ids"] for r in group])
            for j, r in enumerate(group):
                k = len(r["ids"])
                lp = F.log_softmax(self.logits(h[j, :k]), -1)
                p = r["lp"].to(self.device).float().log_softmax(-1)
                kls = (p.exp() * (p - lp)).sum(-1).clamp_min(0)
                eq = (r["top"].to(self.device) == lp.argmax(-1)).float()
                kl, same, n = kl + float(kls.sum()), same + float(eq.sum()), n + k
                if r.get("keep") is not None:
                    sel = r["keep"].to(self.device)
                    kl_k, same_k, n_k = kl_k + float(kls[sel].sum()), same_k + float(eq[sel].sum()), n_k + int(sel.sum())
                if k > 1:
                    nxt = torch.tensor(r["ids"][1:], device=self.device)[:, None]
                    dnll += float((r["next"].to(self.device) - lp[:-1].gather(1, nxt)[:, 0]).sum())
                    m += k - 1
        out = {"kl": kl / max(n, 1), "same_top1": same / max(n, 1), "delta_nll": dnll / max(m, 1), "positions": n}
        return out | ({"nonrule_kl": kl_k / n_k, "nonrule_same_top1": same_k / n_k, "nonrule_positions": n_k} if n_k else {})
