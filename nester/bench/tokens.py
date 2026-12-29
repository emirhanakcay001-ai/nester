"""Bir kuralın yönettiği belirteçler: hangi konumların "kural konumu" olduğunu ve serbest seçimin sınıfını belirler."""
from __future__ import annotations

from ..baselines import alternating_tokens
from ..model import LM
from .tasks import Task

SWAP = {"tr_harmony": ("aıou", "eiöü"), "hu_harmony": ("aáoóuú", "eéöőüű"), "fi_harmony": ("aou", "äöy")}
EN_SG = "is was has does needs seems goes makes takes comes gets says uses works looks wants shows includes contains provides means becomes remains stands lies exists begins runs plays helps".split()
EN_PL = "are were have do need seem go make take come get say use work look want show include contain provide mean become remain stand lie exist begin run play help".split()
POSITIVE = "good great excellent happy satisfied positive yes best love perfect wonderful amazing recommend nice".split()
NEGATIVE = "bad terrible poor unhappy disappointed negative no worst hate awful horrible useless avoid waste".split()


def rule_classes(lm: LM, task: Task) -> tuple[list[int], list[int]]:
    """(sınıf 1 biçimlerinin, sınıf 0 biçimlerinin) ilk belirteçleri; iki sınıfta da geçenler çıkarılır."""
    first = lambda s: lm.encode_continuation(s)[0]
    single = lambda ws: {i[0] for w in ws if len(i := lm.encode_continuation(" " + w)) == 1}
    one, zero = {first(f.one) for f in task.forms}, {first(f.zero) for f in task.forms}
    if task.key in SWAP:
        a, b = SWAP[task.key]
        for i in alternating_tokens(lm, str.maketrans(a + b, b + a)):
            v = next((c for c in lm.tok.decode([i]) if c in a + b), None)  # ek parçasında uyumu ilk ünlü gösterir
            if v:
                (one if v in a else zero).add(i)
    elif task.key == "en_number":
        one, zero = one | single(EN_PL), zero | single(EN_SG)
    elif task.key == "en_sentiment":
        one, zero = one | single(POSITIVE), zero | single(NEGATIVE)
    elif task.key == "es_gender":
        vocab = {lm.tok.decode([i]): i for i in range(len(lm.tok))}
        for s, i in vocab.items():
            if s.startswith(" ") and s[1:].isalpha() and s[-1:] == "o" and s[:-1] + "a" in vocab:
                one.add(i), zero.add(vocab[s[:-1] + "a"])
        one, zero = one | single(["el", "este", "un", "los"]), zero | single(["la", "esta", "una", "las"])
    both = one & zero
    return sorted(one - both), sorted(zero - both)
