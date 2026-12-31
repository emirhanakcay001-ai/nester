"""Evre evre süre, belirteç ve enerji.

Enerji, ekran kartının kendi sayacından okunur (NVML; milijul). Yazılan sayı kartın çektiği toplam enerjidir; kart boştayken çekeceği pay ayrıca verilir.
İşlemci, bellek ve soğutma bu sayıya girmez. Ekran kartı ya da sayaç yoksa joule alanı boş kalır; tahmin yazılmaz.
Sayaç bütün kartı ölçer: aynı kartta başka bir iş koşuyorsa sayı o işi de içerir (``tek_basina`` yanlış yazılmalıdır).
"""
from __future__ import annotations

import time
from contextlib import contextmanager

from ..energy import EnergyMeter, idle_watts


class Sayac:
    """``with sayac("prova"): ...`` her evrenin süresini, işlenen belirteci ve joule'ünü toplar; aynı ad yeniden kullanılırsa üstüne ekler."""

    def __init__(self, lm=None, bosta_olc: float = 0.0, tek_basina: bool = True) -> None:
        self.lm, self.tek_basina = lm, tek_basina
        self.bosta = idle_watts(bosta_olc) if bosta_olc > 0 else None
        self.evreler: dict[str, dict] = {}

    @contextmanager
    def __call__(self, ad: str):
        jeton = self.lm.tokens_forward if self.lm is not None else 0
        self._esle()
        e = EnergyMeter(self.bosta)
        e.__enter__()
        try:
            yield
        finally:  # evre hatayla bitse de harcanan enerji yazılır
            self._esle()
            e.__exit__(None, None, None)
            r = self.evreler.setdefault(ad, {"saniye": 0.0, "joule": 0.0, "belirtec": 0, "kez": 0})
            j = e.result["joule_counter"] if e.result["joule_counter"] is not None else e.result["joule_sampled"]
            r["saniye"] += e.result["seconds"]
            r["joule"] = None if j is None or r["joule"] is None else r["joule"] + j
            r["belirtec"] += (self.lm.tokens_forward - jeton) if self.lm is not None else 0
            r["kez"] += 1

    @staticmethod
    def _esle() -> None:
        """Ekran kartındaki işler bitsin ki enerji doğru evreye yazılsın."""
        try:
            import torch

            if torch.cuda.is_available():
                torch.cuda.synchronize()
        except ImportError:
            pass

    def ozet(self) -> dict:
        """Kayda yazılacak hâli. ``net_joule``: kartın boşta zaten çekeceği enerji düşülmüş hâli (boşta güç ölçüldüyse)."""
        ev = {}
        for ad, r in self.evreler.items():
            net = None if r["joule"] is None or self.bosta is None else r["joule"] - self.bosta * r["saniye"]
            ev[ad] = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in (r | {"net_joule": net}).items()}
        return {"bosta_watt": None if self.bosta is None else round(self.bosta, 2), "tek_basina": self.tek_basina, "evreler": ev}


def topla(ozet: dict, adlar) -> dict:
    """Birkaç evrenin toplamı (süre, joule, belirteç)."""
    ev = [ozet["evreler"][a] for a in adlar if a in ozet["evreler"]]
    j = [e["joule"] for e in ev]
    return {"saniye": sum(e["saniye"] for e in ev), "joule": None if not j or any(x is None for x in j) else sum(j), "belirtec": sum(e["belirtec"] for e in ev)}


def simdi() -> float:
    """Tekdüze saat (saniye)."""
    return time.perf_counter()
