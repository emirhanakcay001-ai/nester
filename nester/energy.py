"""GPU enerjisi: sürücünün enerji sayacı ve/veya güç örneklerinin integrali.

GPU yoksa yalnız süre kaydedilir ve joule alanları None olur (uydurma tahmin yapılmaz).
"""
from __future__ import annotations

import threading
import time


def _handle():
    try:
        import pynvml

        pynvml.nvmlInit()
        return pynvml, pynvml.nvmlDeviceGetHandleByIndex(0)
    except Exception:  # noqa: BLE001 — GPU ya da sürücü yok
        return None, None


def integrate(samples: list[tuple[float, float]]) -> float:
    """(zaman, watt) örneklerinin yamuk integrali, joule."""
    return sum((t1 - t0) * (p0 + p1) / 2.0 for (t0, p0), (t1, p1) in zip(samples, samples[1:]))


class EnergyMeter:
    """``with EnergyMeter() as e: ...`` sonra ``e.result``. ``idle_watts`` verilirse net joule de yazılır."""

    def __init__(self, idle_watts: float | None = None, hz: float = 10.0) -> None:
        self.idle, self.dt = idle_watts, 1.0 / hz
        self.nv, self.h = _handle()
        self.result: dict = {}

    def _counter(self) -> float | None:
        try:
            return self.nv.nvmlDeviceGetTotalEnergyConsumption(self.h) / 1000.0 if self.nv else None
        except Exception:  # noqa: BLE001 — bu kartta sayaç yok
            return None

    def _sample(self) -> None:
        while not self._stop.is_set():
            self._samples.append((time.perf_counter(), self.nv.nvmlDeviceGetPowerUsage(self.h) / 1000.0))
            self._stop.wait(self.dt)

    def __enter__(self) -> "EnergyMeter":
        self._samples: list[tuple[float, float]] = []
        self._stop = threading.Event()
        self._e0, self._t0 = self._counter(), time.perf_counter()
        self._th = threading.Thread(target=self._sample, daemon=True) if self.nv else None
        if self._th:
            self._th.start()
        return self

    def __exit__(self, *exc) -> None:
        sec, e1 = time.perf_counter() - self._t0, self._counter()
        if self._th:
            self._stop.set()
            self._th.join()
        joule_c = None if self._e0 is None or e1 is None else e1 - self._e0
        joule_s = integrate(self._samples) if len(self._samples) > 1 else None
        best = joule_c if joule_c is not None else joule_s
        self.result = {"seconds": sec, "joule_counter": joule_c, "joule_sampled": joule_s, "idle_watts": self.idle,
                       "joule_net": None if best is None or self.idle is None else best - self.idle * sec}


def idle_watts(seconds: float = 20.0) -> float | None:
    """Boşta ortalama güç (watt)."""
    with EnergyMeter() as e:
        time.sleep(seconds)
    j = e.result["joule_sampled"]
    return None if j is None else j / e.result["seconds"]
