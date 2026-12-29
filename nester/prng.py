"""Belirlenimli ve taşınabilir rastgelelik.

Neden ``random`` ya da ``numpy.random`` değil? Sınama kümesinin hangi kelimelerden
oluştuğunu herkes, açık girdilerden (ön kayıt etiketinin özeti ve açık bir kura değeri)
yeniden hesaplayabilmelidir. Kitaplık üreteçleri sürümden sürüme değişebilir; sayaç
kipinde SHA-256 ise burada eksiksiz tanımlıdır.

Kuruluş
-------
``anahtar = SHA256(tohum)``
``blok_j  = SHA256(anahtar || j)``      (j: 8 baytlık büyük-uçlu sayaç, j = 0, 1, ...)

Akış, blokların art arda eklenmesidir. ``n``'den küçük tam sayılar ret örneklemesiyle
(yansız), karıştırma Fisher–Yates ile yapılır.
"""
from __future__ import annotations

import hashlib
from typing import Sequence, TypeVar

T = TypeVar("T")

DOMAIN = b"NESTER-v1|"


class Sha256Prng:
    """Küçük, eksiksiz tanımlı sözde rastgele üreteç (gizlilik için değil, yeniden üretim için)."""

    def __init__(self, seed: bytes) -> None:
        if not isinstance(seed, (bytes, bytearray)):
            raise TypeError("seed must be bytes")
        self._key = hashlib.sha256(bytes(seed)).digest()
        self._counter = 0
        self._bits = 0
        self._nbits = 0

    def _refill(self) -> None:
        block = hashlib.sha256(self._key + self._counter.to_bytes(8, "big")).digest()
        self._counter += 1
        self._bits = (self._bits << 256) | int.from_bytes(block, "big")
        self._nbits += 256

    def randbits(self, k: int) -> int:
        """``k`` düzgün rastgele bitlik tam sayı (k >= 0)."""
        if k < 0:
            raise ValueError("k must be non-negative")
        if k == 0:
            return 0
        while self._nbits < k:
            self._refill()
        shift = self._nbits - k
        value = self._bits >> shift
        self._bits &= (1 << shift) - 1
        self._nbits = shift
        return value

    def randbelow(self, n: int) -> int:
        """``[0, n)`` aralığında düzgün tam sayı; ret örneklemesi (yansız)."""
        if n <= 0:
            raise ValueError("n must be positive")
        if n == 1:
            return 0
        k = (n - 1).bit_length()
        while True:
            r = self.randbits(k)
            if r < n:
                return r

    def choice(self, items: Sequence[T]) -> T:
        """Diziden düzgün rastgele bir öğe."""
        return items[self.randbelow(len(items))]

    def shuffle(self, items: Sequence[T]) -> list[T]:
        """Öğelerin düzgün rastgele bir sıralaması (Fisher–Yates)."""
        out = list(items)
        for i in range(len(out) - 1, 0, -1):
            j = self.randbelow(i + 1)
            out[i], out[j] = out[j], out[i]
        return out


def derive_seed(commit_hash: str, beacon_hex: str, context: str = "sinama") -> bytes:
    """Kör sınama kümesinin tohumu: ön kayıt etiketinin özeti VE sonradan yayımlanan açık kura.

    Yöntem önce dondurulur (etiket), kura değeri sonra ve kimsenin denetleyemediği bir
    kaynaktan gelir. Böylece sınama kelimeleri yönteme göre seçilemez.
    """
    a, b = commit_hash.strip().lower().encode(), beacon_hex.strip().lower().encode()
    h = hashlib.sha256()
    h.update(DOMAIN)
    h.update(context.encode("utf-8"))
    h.update(b"|")
    h.update(len(a).to_bytes(2, "big"))
    h.update(a)
    h.update(len(b).to_bytes(2, "big"))
    h.update(b)
    return h.digest()
