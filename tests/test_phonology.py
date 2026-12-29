"""Ses kuralları gerçek Türkçe kelimelerle sınanır: projenin doğru cevap anahtarı yanlış olamaz."""
import pytest
from hypothesis import given
from hypothesis import strategies as st

from nester import phonology as ph

REAL = {
    "plural": [("kitap", "kitaplar"), ("ev", "evler"), ("okul", "okullar"), ("göz", "gözler"), ("kız", "kızlar"),
               ("gül", "güller"), ("araba", "arabalar"), ("kedi", "kediler")],
    "locative": [("kitap", "kitapta"), ("ev", "evde"), ("okul", "okulda"), ("sınıf", "sınıfta"), ("ağaç", "ağaçta"),
                 ("göz", "gözde"), ("araba", "arabada")],
    "ablative": [("kitap", "kitaptan"), ("ev", "evden"), ("okul", "okuldan"), ("süt", "sütten"), ("gül", "gülden")],
    "with": [("tuz", "tuzlu"), ("şeker", "şekerli"), ("süt", "sütlü"), ("yağ", "yağlı"), ("kum", "kumlu"),
             ("göz", "gözlü"), ("akıl", "akıllı")],
    "without": [("tuz", "tuzsuz"), ("şeker", "şekersiz"), ("süt", "sütsüz"), ("akıl", "akılsız")],
    "past": [("gel", "geldi"), ("bak", "baktı"), ("gör", "gördü"), ("tut", "tuttu"), ("al", "aldı"), ("öl", "öldü"),
             ("kork", "korktu"), ("iç", "içti"), ("uyu", "uyudu"), ("bekle", "bekledi")],
    "agentive": [("süt", "sütçü"), ("kitap", "kitapçı"), ("göz", "gözcü"), ("yol", "yolcu"), ("diş", "dişçi"), ("av", "avcı")],
    "dative": [("ev", "eve"), ("okul", "okula")],
    "accusative": [("ev", "evi"), ("okul", "okulu"), ("gül", "gülü"), ("kız", "kızı")],
}


@pytest.mark.parametrize("suffix,word,expected", [(s, w, e) for s, pairs in REAL.items() for w, e in pairs])
def test_real_words(suffix, word, expected):
    assert ph.inflect(word, suffix) == expected


@pytest.mark.parametrize("word,template,expected", [
    ("kitap", "lArI", "kitapları"), ("ev", "lArDAn", "evlerden"), ("okul", "lArDA", "okullarda"),
    ("tuz", "sIzlIk", "tuzsuzluk"), ("göz", "lIlAr", "gözlüler"), ("kitap", "CIlAr", "kitapçılar"),
    ("süt", "CIDAn", "sütçüden"),
])
def test_suffix_chains(word, template, expected):
    assert ph.inflect(word, template) == expected


def test_flips():
    assert ph.resolve("lAr", "kitap", {"backness"}) == "ler"
    assert ph.resolve("lAr", "ev", {"backness"}) == "lar"
    assert ph.resolve("lAr", "kitap", {"rounding"}) == "lar"  # 2'li ek yuvarlaklığa bakmaz
    assert ph.resolve("lAr", "kitap", {"voicing"}) == "lar"
    assert ph.resolve("lI", "tuz", {"backness"}) == "lü"
    assert ph.resolve("lI", "tuz", {"rounding"}) == "lı"
    assert ph.resolve("lI", "tuz", {"backness", "rounding"}) == "li"
    assert ph.resolve("DA", "kitap", {"voicing"}) == "da"
    assert ph.resolve("DA", "ev", {"voicing"}) == "te"
    assert ph.resolve("DI", "bak", {"backness", "rounding", "voicing"}) == "dü"


def test_chain_modes():
    assert ph.resolve("lArDAn", "kitap", {"backness"}, mode="boundary") == "lerden"
    assert ph.resolve("lArDAn", "kitap", {"backness"}, mode="everywhere") == "lerdan"
    assert ph.resolve("lArDAn", "ev", {"backness"}, mode="everywhere") == "larden"
    with pytest.raises(ValueError):
        ph.resolve("lAr", "ev", mode="yanlış")
    with pytest.raises(ValueError):
        ph.resolve("lAr", "ev", {"renk"})


def test_candidates_and_relevance():
    assert ph.candidates("lAr") == ["lar", "ler"]
    assert sorted(ph.candidates("DA")) == ["da", "de", "ta", "te"]
    assert sorted(ph.candidates("with")) == ["li", "lu", "lü", "lı"]
    assert len(ph.candidates("past")) == 8
    assert ph.relevant_features("plural") == ("backness",)
    assert ph.relevant_features("with") == ("backness", "rounding")
    assert ph.relevant_features("locative") == ("backness", "voicing")
    assert ph.relevant_features("past") == ("backness", "rounding", "voicing")


def test_helpers():
    assert ph.lower_tr("IŞIK İL") == "ışık il"
    assert ph.is_harmonic("kitap") is False and ph.is_harmonic("okul") is True and ph.is_harmonic("çiçek") is True
    assert ph.features("süt") == {"backness": False, "rounding": True, "voicing": True}
    assert ph.flip_all_vowels("balun") == "belün"
    with pytest.raises(ValueError):
        ph.last_vowel("brr")


stems = st.builds(
    lambda a, v1, b, v2, c: a + v1 + b + v2 + c,
    st.sampled_from("bcçdfghklmnprsştvyz"), st.sampled_from(ph.VOWELS), st.sampled_from("bcçdfghklmnprsştvyz"),
    st.sampled_from(ph.VOWELS), st.sampled_from("lrnmztksş"),
)


@given(stems, st.sampled_from(sorted(ph.SUFFIXES)))
def test_resolved_form_is_a_candidate(stem, suffix):
    assert ph.resolve(ph.SUFFIXES[suffix], stem) in ph.candidates(suffix)


@given(stems, st.sampled_from(("backness", "rounding")))
def test_twin_flips_exactly_one_feature(stem, feature):
    twin = ph.flip_last_vowel(stem, feature)
    other = "rounding" if feature == "backness" else "backness"
    assert ph.features(twin)[feature] != ph.features(stem)[feature]
    assert ph.features(twin)[other] == ph.features(stem)[other]
    assert ph.features(twin)["voicing"] == ph.features(stem)["voicing"]
    assert ph.flip_last_vowel(twin, feature) == stem


@given(stems, st.sampled_from(sorted(ph.SUFFIXES.values())), st.sampled_from(("backness", "rounding")))
def test_flipping_the_rule_equals_inflecting_the_twin(stem, template, feature):
    """Sınırda ters kural = özelliği çevrilmiş ikizin olağan eki (zincirlerde de)."""
    assert ph.resolve(template, stem, {feature}, mode="boundary") == ph.resolve(template, ph.flip_last_vowel(stem, feature))
