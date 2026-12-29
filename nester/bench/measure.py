"""Tek cetvel: bir modelin bir görevdeki durumu, özgün modele oranla (+1 kural yerinde, 0 silinmiş, −1 dönmüş)."""
from __future__ import annotations

import numpy as np
import torch
import torch.nn.functional as F

from .. import geometry as g
from ..model import LM
from .tasks import Form, Split, Task
from .tokens import rule_classes

# Bir biçimin bir modelde ölçülebilir sayılma koşulları (LoRA koşularından ÖNCE, yalnız ayar koşularıyla belirlenir)
GATES = {"base_j": 0.5, "base_sep": 1.0, "mirror": -0.4, "erase": 0.4, "random": 0.9}


def youden(s: np.ndarray, y: np.ndarray, tau: np.ndarray | float = 0.0) -> np.ndarray:
    """J = duyarlık + özgüllük − 1, her biçim için: +1 kurala uyuyor, 0 hep aynı ya da rastgele cevap, −1 tam ters."""
    p = np.asarray(s) > tau
    return p[y].mean(0) - p[~y].mean(0)


def midpoint(s: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Özgün modelin karar eşiği: iki sınıfın ortalama puanlarının ortası (bir sözcüğe genel eğilimi J'den ayıklar)."""
    return (s[y].mean(0) + s[~y].mean(0)) / 2


class Session:
    """Bir (model, görev) çifti için sabit her şey: özgün puanlar, okuma yönleri, ayna yeri, sıradan metin maskeleri."""

    def __init__(self, lm: LM, task: Task, layer_step: int | None = None):
        self.lm, self.task = lm, task
        L = len(lm.blocks)
        self.layers = list(range(1, L, layer_step or max(1, L // 12)))
        self.ids_one, self.ids_zero = rule_classes(lm, task)
        self.base = self.scores(task.test)
        self.base_extra = {k: self.scores(s) for k, s in task.extra.items()}
        self.accuracy = ((self.base > 0) == task.test.y[:, None]).mean(0)
        self.tau = midpoint(self.base, task.test.y)
        self.base_j = youden(self.base, task.test.y, self.tau)
        self.base_sep = self.base[task.test.y].mean(0) - self.base[~task.test.y].mean(0)
        self.text = {"fit": self._mask(task.text_fit), "eval": self._mask(task.text_eval), "other": self._mask(task.text_other)}
        self.ref = {k: self._distributions(self.text[k]) for k in ("eval", "other")}
        p = task.cal.prompts(task.fit)
        X, Z = lm.last_features(p, self.layers), lm.text_features(task.text_fit[:64], self.layers)
        self.own_labels = (m := self._pair(p, task.fit)) > np.median(m)  # modelin kendi seçimi: aynaya fazladan bilgi verilmez
        self.stats = {l: g.class_stats(X[l], self.own_labels, 0.3, Z[l], 1.0) for l in self.layers}
        self.ruler = {l: g.class_stats(X[l], task.cal.y, 0.3, Z[l], 1.0) for l in self.layers}  # φ okuması gerçek sınıfla
        pv = task.val.prompts(task.fit)
        sv0, y = self._pair(pv, task.fit), task.val.y
        self.tau_val = float(midpoint(sv0, y))
        sep = lambda s: s[y].mean() - s[~y].mean()
        self.scan = {}
        for l in self.layers:
            with lm.edited({l: g.mirror(self.stats[l])}):
                self.scan[l] = float(sep(self._pair(pv, task.fit)) / sep(sv0))
        # En iyi değere (−1) 0,1 içinde yaklaşan en erken katman; altında ölçülecek en az iki katman kalsın.
        cand = {l: abs(v + 1) for l, v in list(self.scan.items())[: max(1, len(self.scan) - 2)]}
        self.site = next(l for l, v in cand.items() if v <= min(cand.values()) + 0.1)
        self.phi0 = self._class_gap()

    # ------------------------------------------------------------ yardımcılar
    def _pair(self, prompts: list[str], form: Form) -> np.ndarray:
        return self.lm.score_pair(prompts, form.one, form.zero)

    def scores(self, split: Split) -> np.ndarray:
        """Öğe × biçim: log P(sınıf-1 biçimi) − log P(sınıf-0 biçimi). Aynı çerçeveyi paylaşan biçimler birlikte puanlanır."""
        out = np.empty((len(split.items), len(self.task.forms)))
        for fr in dict.fromkeys(f.frame for f in self.task.forms):
            idx = [i for i, f in enumerate(self.task.forms) if f.frame == fr]
            out[:, idx] = self.lm.score_pairs(split.prompts(self.task.forms[idx[0]]), [(self.task.forms[i].one, self.task.forms[i].zero) for i in idx])
        return out

    @torch.no_grad()
    def _mask(self, texts: list[str], thr: float = 0.01) -> list[dict]:
        tk = torch.tensor(sorted({*self.ids_one, *self.ids_zero}), device=self.lm.device)
        out = []
        for t in texts:
            ids = self.lm.encode(t)
            p = self.lm.logits(self.lm.hidden([ids])[0]).softmax(-1)[:, tk].sum(-1)
            out.append({"ids": ids, "free": (p <= thr).cpu()})  # free: kuralın geçmediği konum
        return out

    @torch.no_grad()
    def _distributions(self, rows: list[dict]) -> list[torch.Tensor]:
        return [F.log_softmax(self.lm.logits(self.lm.hidden([r["ids"]])[0]), -1).half().cpu() for r in rows]

    @torch.no_grad()
    def _text_kl(self, key: str) -> dict[str, float]:
        s = {True: [0.0, 0], False: [0.0, 0]}
        for r, ref in zip(self.text[key], self.ref[key]):
            q = ref.to(self.lm.device).float().log_softmax(-1)
            lp = F.log_softmax(self.lm.logits(self.lm.hidden([r["ids"]])[0]), -1)
            kl = (q.exp() * (q - lp)).sum(-1).clamp_min(0).cpu()
            for f in (True, False):
                m = r["free"] == f
                s[f][0] += float(kl[m].sum())
                s[f][1] += int(m.sum())
        return {"free": s[True][0] / max(s[True][1], 1), "rule": s[False][0] / s[False][1] if s[False][1] else None, "n_rule": s[False][1]}

    def val_j(self) -> float:
        """Dokunulan biçimin doğrulama kümesindeki J'si (eğitimi eşit güçte durdurmak için)."""
        return float(youden(self._pair(self.task.val.prompts(self.task.fit), self.task.fit), self.task.val.y, self.tau_val))

    def _class_gap(self) -> dict[int, float]:
        """Sınıf farkının, özgün okuma yönündeki izdüşümü (sınama kelimeleri ve cümleleriyle, düzenleme SONRASI)."""
        self.lm.capture_after_edit = True
        try:
            X = self.lm.last_features(self.task.test.prompts(self.task.fit), self.layers)
        finally:
            self.lm.capture_after_edit = False
        y = self.task.test.y
        return {l: float(self.ruler[l].w @ (X[l][y].mean(0) - X[l][~y].mean(0))) for l in self.layers}

    # ------------------------------------------------------------ ölçüm
    def measure(self) -> tuple[dict, np.ndarray]:
        t, y = self.task, self.task.test.y
        s = self.scores(t.test)
        sep = lambda z: z[y].mean(0) - z[~y].mean(0)
        rho = sep(s) / sep(self.base)
        gap = self._class_gap()
        out = {"rho": {f.name: float(v) for f, v in zip(t.forms, rho)}, "rho_fit": float(rho[0]), "rho_siblings": float(rho[1:].mean()),
               "j": {f.name: float(v) for f, v in zip(t.forms, youden(s, y, self.tau))}, "j_raw": {f.name: float(v) for f, v in zip(t.forms, youden(s, y))},
               "shift": {f.name: float(v) for f, v in zip(t.forms, midpoint(s, y) - self.tau)},
               "phi": {l: gap[l] / self.phi0[l] for l in self.layers}, "text": self._text_kl("eval"), "other": self._text_kl("other")["free"],
               "free_choice": {f.name: self.lm.free_choice(t.test.prompts(f), y, self.ids_one, self.ids_zero) for f in ([t.fit] if all(not f.frame for f in t.forms) else t.forms)},
               "extra": {}}
        for k, sp in t.extra.items():
            z, sg = self.scores(sp), np.where(sp.y, 1.0, -1.0)[:, None]
            ok = self.base_extra[k] * sg > 0  # yalnız özgün modelin doğru bildikleri
            fl = z * sg < 0
            out["extra"][k] = {"n": int(ok[:, 0].sum()), "flip_fit": float(fl[ok[:, 0], 0].mean()) if ok[:, 0].any() else None,
                               "flip_siblings": float(np.mean([fl[ok[:, i], i].mean() for i in range(1, len(t.forms)) if ok[:, i].any()]))}
        return out, s
