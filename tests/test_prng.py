"""Tohumlu üreteç: yazılı tanımına uyuyor mu; türetilen tohumlar ayrı mı?"""
import hashlib

import pytest

from nester.prng import Sha256Prng, derive_seed


def test_stream_matches_the_written_definition():
    seed = b"nester"
    key = hashlib.sha256(seed).digest()
    block0 = hashlib.sha256(key + (0).to_bytes(8, "big")).digest()
    block1 = hashlib.sha256(key + (1).to_bytes(8, "big")).digest()
    p = Sha256Prng(seed)
    assert p.randbits(256) == int.from_bytes(block0, "big")
    assert p.randbits(256) == int.from_bytes(block1, "big")


def test_basic_properties():
    p = Sha256Prng(b"a")
    assert all(0 <= p.randbelow(7) < 7 for _ in range(500))
    assert p.randbelow(1) == 0 and p.randbits(0) == 0
    items = list(range(50))
    sh = Sha256Prng(b"b").shuffle(items)
    assert sorted(sh) == items and sh != items and sh == Sha256Prng(b"b").shuffle(items)
    assert Sha256Prng(b"c").choice("xyz") in "xyz"
    with pytest.raises(TypeError):
        Sha256Prng("metin")
    with pytest.raises(ValueError):
        p.randbelow(0)


def test_derived_seed_depends_on_both_inputs():
    a = derive_seed("abc123", "ff00")
    assert a == derive_seed("ABC123 ", " FF00") and len(a) == 32
    assert a != derive_seed("abc124", "ff00") and a != derive_seed("abc123", "ff01")
    assert a != derive_seed("abc123", "ff00", context="baska")
