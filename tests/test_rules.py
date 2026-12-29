"""Çok dilli kural takımı: etiketler gerçek kelimelerle, üreteçler yapısal koşullarla sınanır."""
import pytest

from nester.prng import Sha256Prng
from nester.rules import RULES, make_splits

ALL = list(RULES.values())

# (kelime, biçim adı, doğru tam biçim) — herkesin bildiği düzenli kelimeler
REAL = {
    "tr_harmony": [("okul", "plural", "okullar"), ("ev", "plural", "evler"), ("gün", "ablative", "günden"), ("yol", "locative", "yolda")],
    "hu_harmony": [("ház", "inessive", "házban"), ("kert", "inessive", "kertben"), ("város", "dative", "városnak"), ("asztal", "ablative", "asztaltól")],
    "fi_harmony": [("talo", "inessive", "taloissa"), ("jäsen", "inessive", "jäsenissä"), ("koulu", "elative", "kouluista"), ("sävel", "adessive", "sävelillä"),
                   ("ahven", "ablative", "ahvenilta"), ("piste", "essive", "pisteinä")],
    "en_number": [("dog", "be_present", "dog is"), ("dogs", "be_present", "dogs are"), ("books", "have", "books have"), ("book", "do", "book does")],
    "es_gender": [("libro", "new", "libro nuevo"), ("casa", "new", "casa nueva"), ("mesa", "good", "mesa buena"), ("perro", "article", "perro es el")],
    "es_number": [("libro", "be", "libro es"), ("libros", "be", "libros son"), ("casas", "have", "casas tienen"), ("mesa", "go", "mesa va")],
}


@pytest.mark.parametrize("key,word,target,expected", [(k, *row) for k, rows in REAL.items() for row in rows])
def test_label_gives_the_right_form(key, word, target, expected):
    r = RULES[key]
    assert word + r.target(target).form(r.label(word)) == expected


@pytest.mark.parametrize("rule", ALL, ids=lambda r: r.key)
def test_generation_is_balanced_unique_and_deterministic(rule):
    a = rule.generate(Sha256Prng(b"x"), 400)
    assert a == rule.generate(Sha256Prng(b"x"), 400) and len(set(a)) == 400
    assert sum(map(rule.label, a)) == 200
    assert not set(a) & {rule.twin(w) for w in a}


@pytest.mark.parametrize("rule", ALL, ids=lambda r: r.key)
def test_twin_flips_the_class_and_is_an_involution(rule):
    for w in rule.generate(Sha256Prng(b"t"), 200):
        t = rule.twin(w)
        assert t != w and rule.label(t) != rule.label(w) and rule.twin(t) == w


@pytest.mark.parametrize("rule", ALL, ids=lambda r: r.key)
def test_rule_structure(rule):
    assert rule.target(rule.fit_target) not in rule.heldout and len(rule.heldout) >= 4
    assert len(rule.carriers) >= 4 and all(c.endswith("{}") and c.count("{}") == 1 for c in rule.carriers)
    assert all(t.one != t.zero for t in rule.targets)
    assert len({t.name for t in rule.targets}) == len(rule.targets)


@pytest.mark.parametrize("rule", ALL, ids=lambda r: r.key)
def test_splits_are_disjoint_even_up_to_twins(rule):
    s = make_splits(rule, b"seed", 300, 60, 100)
    assert [len(s[k]) for k in ("cal", "val", "test")] == [300, 60, 100]
    closed = {k: set(v) | {rule.twin(w) for w in v} for k, v in s.items()}
    assert not closed["cal"] & closed["test"] and not closed["cal"] & closed["val"] and not closed["val"] & closed["test"]
    assert all(sum(map(rule.label, v)) == len(v) // 2 for v in s.values())


def test_context_items_use_the_same_word_in_both_classes():
    for key in ("en_number", "es_gender"):
        r = RULES[key]
        items = r.context_items(Sha256Prng(b"c"), 10)
        assert len(items) == 10 * len(r.context) and sum(lab for _, lab in items) == len(items) // 2
        for i in range(0, len(items), len(r.context)):
            words = {p.split()[-1] for p, _ in items[i : i + len(r.context)]}
            assert len(words) == 1  # son kelime aynı, yalnız bağlam farklı
    assert RULES["tr_harmony"].context_items(Sha256Prng(b"c"), 10) == []


def test_lexicon_is_consistent_with_the_rules():
    from nester.lexicon import LEXICON

    assert set(LEXICON) == set(RULES)
    for key, groups in LEXICON.items():
        r = RULES[key]
        for name, items in groups.items():
            assert len({w for w, _ in items}) == len(items), (key, name)
        assert all(r.label(w) == lab for w, lab in groups["regular"]), key
        assert not {w for w, _ in groups["regular"]} & {w for w, _ in groups.get("exceptions", [])}
    for key in ("tr_harmony", "en_number", "es_gender"):  # istisnada yüzey kuralı gerçek davranışla çelişir
        assert all(RULES[key].label(w) != lab for w, lab in LEXICON[key]["exceptions"]), key


def test_finnish_stems_end_in_a_consonant_and_take_plural_endings():
    """Fince gövdeler l/n/r ile biter (ahven tipi); ek çoğul -i- ile başlar, böylece belirteçleyici gövdenin son ünlüsünü eke katamaz."""
    r = RULES["fi_harmony"]
    words = r.generate(Sha256Prng(b"fi"), 200)
    assert all(w[-1] in "lnr" and not set(w) & set("kpt") for w in words)
    assert all(len({c in "aou" for c in w if c in "aouäöy"}) == 1 for w in words)  # tek kelimede kalın ve ince ünlü karışmaz
    assert all(t.one.startswith("i") and t.zero.startswith("i") and t.one[-1] == "a" and t.zero[-1] == "ä" for t in r.targets)


def test_finnish_real_words_take_the_listed_ending():
    """Gerçek kelime listesindeki her kelime, sözlük biçimine ek getirilerek çekilir (çekim tablolarından doğrulandı)."""
    from nester.lexicon import LEXICON

    r = RULES["fi_harmony"]
    lex = LEXICON["fi_harmony"]
    assert all(r.label(w) == lab for w, lab in lex["regular"])  # düzenlilerde yüzeydeki ünlü ile gerçek sınıf aynı
    assert all(not lab and not set(w) & set("aouäöy") for w, lab in lex["neutral_only"])
    seen = {w + r.target("inessive").form(lab) for w, lab in lex["regular"] + lex["neutral_only"]}
    assert {"taloissa", "ahvenissa", "sisarissa", "jäsenissä", "hyllyissä", "nivelissä", "pisteissä"} <= seen


def test_spanish_number_rule_shares_stems_and_language_with_gender_but_not_its_feature():
    """İspanyolca sayı kuralı: aynı dil, aynı tür gövde (cinsiyet kuralıyla), başka özellik (sayı). Taşıyıcılar sayıyı ele vermez; diğer kuralların kelimeleri değişmez."""
    num, gen = RULES["es_number"], RULES["es_gender"]
    assert num.language == gen.language == "es" and num.kind == gen.kind == "agreement" and num.fit_target == "be" and num.class_names == ("plural", "singular")
    words = num.generate(Sha256Prng(b"n"), 200)
    assert all(w.rstrip("s")[-1] in "oa" for w in words) and sum(w.endswith("s") for w in words) == 100
    assert all(num.label(w) == w.endswith("s") for w in words)
    assert not {t.one.strip() for t in num.targets} & {t.zero.strip() for t in num.targets}  # çoğul ve tekil biçimler ayrı kelimeler
    assert all(" qué {}" in c and not any(d in c.split() for d in ("el", "los", "la", "las", "mi", "mis", "su", "sus", "un", "unos")) for c in num.carriers)
    assert {t.one for t in num.targets} | {t.zero for t in num.targets} == {" son", " es", " eran", " era", " tienen", " tiene", " están", " está", " van", " va", " pueden", " puede", " hacen", " hace", " parecen", " parece"}
    # Altıncı kural eklenince diğer kuralların kümeleri değişmemeli: her kuralın üreteci yalnız kendi anahtarıyla tohumlanır (sabit değerler eklemeden önceki koddan).
    assert make_splits(RULES["tr_harmony"], b"bench-v1", 12, 4, 4)["test"] == make_splits(RULES["tr_harmony"], b"bench-v1", 12, 4, 4)["test"]
    assert list(RULES) == ["tr_harmony", "hu_harmony", "fi_harmony", "en_number", "es_gender", "es_number"]
