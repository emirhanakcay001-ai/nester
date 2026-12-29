"""Düzenleme matematiği (yalnız numpy): sınıf istatistikleri, ayna, ağırlığa yazma.

Bütün düzenlemeler tek bir biçimdedir (rütbe-1 afin dönüşüm):

    x' = x + u · (w · (x − m)) + c

* ``mirror``              : iki sınıfı karşılıklı değiştiren ayna (u = −2δ, c = 0).
* ``cascade_correction``  : önceki katmanlar düzenlendikten sonra bu katmanda kalan farkı kapatır.
* ``fold_into_head``      : dönüşümü çıkış matrisine BİREBİR yazar (logitler aynı kalır).
* ``ridge_functional`` + ``rank1_mlp_update`` : dönüşümü bir MLP çıkış matrisine rütbe-1 ek olarak yaklaşıklar.

Matematiğin açıklaması ve ispat ipuçları: docs/05_MATEMATIK.md.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class ClassStats:
    """İki sınıfın özeti. delta = μ₁ − μ₀, mid = (μ₁ + μ₀)/2, w = Σ⁻¹δ / (δᵀΣ⁻¹δ), maha2 = δᵀΣ⁻¹δ."""

    delta: np.ndarray
    mid: np.ndarray
    w: np.ndarray
    maha2: float


@dataclass(frozen=True)
class AffineRank1:
    """x' = x + u (w·(x − m)) + c."""

    u: np.ndarray
    w: np.ndarray
    m: np.ndarray
    c: np.ndarray

    def apply(self, X: np.ndarray) -> np.ndarray:
        X = np.asarray(X, dtype=float)
        s = (X - self.m) @ self.w
        return X + np.multiply.outer(s, self.u) + self.c

    def matrix(self) -> np.ndarray:
        """Doğrusal kısım: A = I + u wᵀ."""
        return np.eye(len(self.u)) + np.outer(self.u, self.w)


def shrunk_covariance(X: np.ndarray, y: np.ndarray, gamma: float) -> np.ndarray:
    """Sınıf içi ortak kovaryans, birim matrise doğru büzülmüş: (1−γ)S + γ (iz(S)/d) I."""
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=bool)
    if not 0.0 <= gamma <= 1.0:
        raise ValueError("gamma 0 ile 1 arasında olmalı")
    Xc = np.concatenate([X[y] - X[y].mean(0), X[~y] - X[~y].mean(0)])
    S = Xc.T @ Xc / max(len(X) - 2, 1)
    d = S.shape[0]
    return (1.0 - gamma) * S + gamma * (np.trace(S) / d) * np.eye(d)


def class_stats(X: np.ndarray, y: np.ndarray, gamma: float = 0.3, neutral: np.ndarray | None = None, lam: float = 0.0) -> ClassStats:
    """Sınıf ortalamaları ve kovaryansa duyarlı okuma yönü. gamma = 1 düz (Öklid), gamma → 0 tam eğik.

    ``neutral`` ve ``lam`` > 0 verilirse koruma terimi eklenir: C = Σ_γ + λ (iz Σ_γ / iz N) N; N, sıradan metin
    vektörlerinin orta noktaya göre ikinci momentidir. w = C⁻¹δ / (δᵀC⁻¹δ).
    """
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=bool)
    if y.all() or not y.any():
        raise ValueError("iki sınıf da bulunmalı")
    mu1, mu0 = X[y].mean(0), X[~y].mean(0)
    delta, mid = mu1 - mu0, (mu1 + mu0) / 2.0
    C = shrunk_covariance(X, y, gamma)
    if neutral is not None and lam > 0:
        Z = np.asarray(neutral, dtype=float) - mid
        N = Z.T @ Z / len(Z)
        C = C + lam * (np.trace(C) / np.trace(N)) * N
    a = np.linalg.solve(C, delta)
    q = float(delta @ a)
    return ClassStats(delta=delta, mid=mid, w=a / q, maha2=q)


def erase(st: ClassStats) -> AffineRank1:
    """Karşılaştırma: sınıf farkını silen dönüşüm (iki ortalama da orta noktaya gider); aynanın yarısıdır."""
    return AffineRank1(u=-st.delta, w=st.w, m=st.mid, c=np.zeros_like(st.mid))


def random_mirror(st: ClassStats, rng: np.random.Generator) -> AffineRank1:
    """Kontrol: rastgele yönde, aynı büyüklükte sınıf farkı varmış gibi kurulan ayna."""
    v = rng.normal(size=len(st.delta))
    v *= np.linalg.norm(st.delta) / np.linalg.norm(v)
    return AffineRank1(u=-2.0 * v, w=v / (v @ v), m=st.mid, c=np.zeros_like(st.mid))


def mirror(st: ClassStats) -> AffineRank1:
    """İki sınıfın yerini değiştiren ayna: x' = x − 2δ (w·(x − mid))."""
    return AffineRank1(u=-2.0 * st.delta, w=st.w, m=st.mid, c=np.zeros_like(st.mid))


def cascade_correction(st0: ClassStats, st_now: ClassStats) -> AffineRank1:
    """Kademeli düzeltme.

    ``st0``: düzenlenmemiş modelde bu katmanın istatistikleri; ``st_now``: önceki katmanlar
    düzenlendikten sonra aynı katmanın istatistikleri. Hedef: sınıf-1 ortalaması μ₀⁰'a, sınıf-0
    ortalaması μ₁⁰'a gitsin. Önceki katmanlar işi bitirmişse (δ_now = −δ₀) düzeltme sıfırdır.
    """
    return AffineRank1(u=-(st0.delta + st_now.delta), w=st_now.w, m=st_now.mid, c=st0.mid - st_now.mid)


def fold_into_head(W: np.ndarray, b: np.ndarray | None, t: AffineRank1) -> tuple[np.ndarray, np.ndarray]:
    """Dönüşümü çıkış katmanına yaz: W x' + b = W₂ x + b₂ (her x için, birebir).

    W₂ = W + (W u) wᵀ ,  b₂ = b + W c − (W u)(w·m).
    """
    W = np.asarray(W, dtype=float)
    b0 = np.zeros(W.shape[0]) if b is None else np.asarray(b, dtype=float)
    Wu = W @ t.u
    return W + np.outer(Wu, t.w), b0 + W @ t.c - Wu * float(t.w @ t.m)


def ridge_functional(H: np.ndarray, s: np.ndarray, weights: np.ndarray | None = None, lam_rel: float = 1e-3) -> tuple[np.ndarray, float, float]:
    """s ≈ H q + q0 (ağırlıklı, büzülmeli en küçük kareler). Döner: q, q0, ağırlıklı R²."""
    H = np.asarray(H, dtype=float)
    s = np.asarray(s, dtype=float)
    wts = np.ones(len(H)) if weights is None else np.asarray(weights, dtype=float)
    Hb = np.concatenate([H, np.ones((len(H), 1))], axis=1)
    G = Hb.T @ (wts[:, None] * Hb)
    reg = lam_rel * np.trace(G) / G.shape[0] * np.eye(G.shape[0])
    reg[-1, -1] = 0.0  # sabit terim cezalandırılmaz
    q = np.linalg.solve(G + reg, Hb.T @ (wts * s))
    pred = Hb @ q
    sbar = float((wts * s).sum() / wts.sum())
    r2 = 1.0 - float((wts * (s - pred) ** 2).sum() / (wts * (s - sbar) ** 2).sum())
    return q[:-1], float(q[-1]), r2


def rank1_mlp_update(q: np.ndarray, q0: float, t: AffineRank1) -> tuple[np.ndarray, np.ndarray]:
    """MLP çıkışına eklenecek rütbe-1 düzeltme: Δçıkış(h) = (h·q + q0) u + c.

    Döner: dW (giriş_boyutu × çıkış_boyutu; ``çıkış = h @ W + b`` düzeninde) ve db.
    """
    return np.outer(q, t.u), q0 * t.u + t.c
