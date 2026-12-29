"""İstatistik araçları: oran aralıkları, eşleştirilmiş sınama, çoklu sınama düzeltmesi, etki büyüklüğü.

Her işlevin küçük sayılarda elle denetlenebilir bir testi vardır (tests/test_stats.py).
"""
from __future__ import annotations

import math
from typing import Sequence

import numpy as np
from scipy import stats as sps

from .prng import Sha256Prng


def clopper_pearson(k: int, n: int, conf: float = 0.95) -> tuple[float, float]:
    """Bir oran için kesin (Clopper–Pearson) güven aralığı."""
    if not 0 <= k <= n or n <= 0:
        raise ValueError("0 <= k <= n ve n > 0 olmalı")
    a = (1.0 - conf) / 2.0
    lo = 0.0 if k == 0 else float(sps.beta.ppf(a, k, n - k + 1))
    hi = 1.0 if k == n else float(sps.beta.ppf(1.0 - a, k + 1, n - k))
    return lo, hi


def wilson(k: int, n: int, conf: float = 0.95) -> tuple[float, float]:
    """Wilson puan aralığı (büyük n için hızlı ve iyi kapsayan)."""
    if not 0 <= k <= n or n <= 0:
        raise ValueError("0 <= k <= n ve n > 0 olmalı")
    z = float(sps.norm.ppf(1.0 - (1.0 - conf) / 2.0))
    p = k / n
    den = 1.0 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, centre - half), min(1.0, centre + half)


def mcnemar_exact(b: int, c: int) -> float:
    """Eşleştirilmiş ikili sonuçlar için kesin McNemar sınaması (iki yönlü p).

    b: önce doğru → sonra yanlış olan öğe sayısı; c: önce yanlış → sonra doğru.
    """
    n = b + c
    if n == 0:
        return 1.0
    return float(min(1.0, 2.0 * sps.binom.cdf(min(b, c), n, 0.5)))


def holm(pvalues: Sequence[float]) -> list[float]:
    """Holm–Bonferroni düzeltilmiş p değerleri (girdi sırasıyla)."""
    m = len(pvalues)
    order = sorted(range(m), key=lambda i: pvalues[i])
    adj = [0.0] * m
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * pvalues[i]))
        adj[i] = running
    return adj


def cohens_h(p1: float, p2: float) -> float:
    """İki oran arasındaki etki büyüklüğü (Cohen h)."""
    return 2.0 * math.asin(math.sqrt(p1)) - 2.0 * math.asin(math.sqrt(p2))


def noninferiority_p(k: int, n: int, threshold: float) -> float:
    """H0: gerçek oran <= threshold. Küçük p, oranın eşiğin üstünde olduğunu destekler (tek yönlü, kesin)."""
    if not 0 <= k <= n or n <= 0:
        raise ValueError("0 <= k <= n ve n > 0 olmalı")
    return float(sps.binom.sf(k - 1, n, threshold))


def cluster_bootstrap_rate(hits: Sequence[bool], clusters: Sequence[str], seed: bytes, n_boot: int = 2000, conf: float = 0.95) -> tuple[float, float, float]:
    """Kümelenmiş verilerde oran ve yüzdelik önyükleme aralığı. Kümeler (ör. ünsüz iskeleti) yerine koyarak çekilir.

    Döner: (oran, alt, üst).
    """
    hits_arr = np.asarray(hits, dtype=float)
    groups: dict[str, list[int]] = {}
    for i, c in enumerate(clusters):
        groups.setdefault(c, []).append(i)
    keys = sorted(groups)
    sums = np.array([hits_arr[groups[k]].sum() for k in keys])
    sizes = np.array([len(groups[k]) for k in keys], dtype=float)
    prng = Sha256Prng(seed)
    rates = np.empty(n_boot)
    for bi in range(n_boot):
        idx = [prng.randbelow(len(keys)) for _ in keys]
        rates[bi] = sums[idx].sum() / sizes[idx].sum()
    a = (1.0 - conf) / 2.0
    return float(hits_arr.mean()), float(np.quantile(rates, a)), float(np.quantile(rates, 1.0 - a))


def separation_ratio(s: np.ndarray, s0: np.ndarray, y: np.ndarray) -> np.ndarray:
    """ρ: düzenlenmiş modeldeki sınıf ayrımının özgün modeldekine oranı (+1 yerinde, 0 silinmiş, −1 dönmüş)."""
    y = np.asarray(y, dtype=bool)
    sep = lambda z: z[y].mean(0) - z[~y].mean(0)
    return sep(np.asarray(s, dtype=float)) / sep(np.asarray(s0, dtype=float))


def separation_ratio_ci(s: np.ndarray, s0: np.ndarray, y: np.ndarray, n_boot: int = 2000, conf: float = 0.95, seed: int = 0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """ρ ve yüzdelik önyükleme aralığı. Kelimeler sınıf içinde, iki modelde BİRLİKTE yeniden çekilir (eşleştirilmiş)."""
    s, s0, y = np.asarray(s, dtype=float), np.asarray(s0, dtype=float), np.asarray(y, dtype=bool)
    rng = np.random.default_rng(seed)
    i1, i0 = np.flatnonzero(y), np.flatnonzero(~y)
    b1, b0 = rng.choice(i1, (n_boot, len(i1))), rng.choice(i0, (n_boot, len(i0)))
    sep = lambda z: z[b1].mean(1) - z[b0].mean(1)
    r = sep(s) / sep(s0)
    a = (1 - conf) / 2
    return separation_ratio(s, s0, y), np.quantile(r, a, axis=0), np.quantile(r, 1 - a, axis=0)
