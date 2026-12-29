"""Uydurma kelime üreteci: dengeli, tekrarsız ve tohumla belirli mi?"""
from collections import Counter

from nester import data, phonology as ph
from nester.prng import Sha256Prng


def test_balanced_generation_is_deterministic_and_balanced():
    a = data.generate_balanced(Sha256Prng(b"deneme"), 5)
    b = data.generate_balanced(Sha256Prng(b"deneme"), 5)
    c = data.generate_balanced(Sha256Prng(b"baska"), 5)
    assert a == b and a != c
    assert len(a) == 24 * 5 == len(set(a))
    cells = Counter(data.cell_of(s) for s in a)
    assert len(cells) == 24 and set(cells.values()) == {5}
    assert all(len(s) == 5 for s in a)


def test_split_has_no_skeleton_leakage():
    stems = data.generate_balanced(Sha256Prng(b"bolme"), 40)
    parts = data.split_by_skeleton(stems, Sha256Prng(b"bolme-2"))
    assert sorted(parts["calibration"] + parts["validation"] + parts["test"]) == sorted(stems)
    sk = {name: {data.skeleton(s) for s in items} for name, items in parts.items()}
    assert not sk["calibration"] & sk["validation"]
    assert not sk["calibration"] & sk["test"]
    assert not sk["validation"] & sk["test"]
    assert 0.6 < len(parts["calibration"]) / len(stems) < 0.8
    assert len(parts["test"]) / len(stems) > 0.1


def test_excluded_skeletons_are_not_generated():
    first = data.generate_balanced(Sha256Prng(b"a"), 10)
    banned = {data.skeleton(s) for s in first}
    second = data.generate_balanced(Sha256Prng(b"b"), 10, exclude_skeletons=banned)
    assert not banned & {data.skeleton(s) for s in second}


def test_word_lists_have_the_intended_last_vowel():
    assert all(ph.is_back(w) for w in data.EXCEPTION_CANDIDATES)
    assert all(ph.is_back(w) for w in data.REGULAR_BACK_CANDIDATES)
    assert all(not ph.is_back(w) for w in data.REGULAR_FRONT_CANDIDATES)
    assert len(set(data.EXCEPTION_CANDIDATES)) == len(data.EXCEPTION_CANDIDATES)


def test_carriers_have_one_slot():
    for suffix, carriers in data.CARRIERS.items():
        assert suffix in ph.SUFFIXES
        assert len(carriers) >= 3
        assert all(c.count("{}") == 1 and c.endswith("{}") for c in carriers)
