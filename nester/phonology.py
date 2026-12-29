"""Türkçe ses uyumu kuralları: projenin "kesin doğru cevap" kaynağı.

Üç özellik, üç kural:

* ``backness``  (kalınlık)   — büyük ünlü uyumu: ek ünlüsü gövdenin son ünlüsüyle aynı sınıftan (kalın/ince).
* ``rounding``  (yuvarlaklık) — küçük ünlü uyumu: dar ek ünlüsü (ı, i, u, ü) son ünlünün düz/yuvarlak sınıfını alır.
* ``voicing``   (sertlik)    — ünsüz benzeşmesi: sert ünsüzden (f, s, t, k, ç, ş, h, p) sonra d → t, c → ç.

Ek şablonlarında büyük harfler kurala göre çözülür:
``A`` = a / e, ``I`` = ı / i / u / ü, ``D`` = d / t, ``C`` = c / ç. Küçük harfler olduğu gibi kalır.

Kapsam dışı (bilerek): kaynaştırma ünsüzleri (y, n, s), ünsüz yumuşaması (kitap → kitabı),
ünlü düşmesi ve istisna kelimeler. İstisnalar kuraldan çıkarılamaz; ayrı listededir (``data.py``).
"""
from __future__ import annotations

from itertools import product

BACK = "aıou"
FRONT = "eiöü"
ROUNDED = "ouöü"
UNROUNDED = "aıei"
VOWELS = BACK + FRONT
VOICELESS = "fstkçşhp"
FEATURES = ("backness", "rounding", "voicing")
_HIGH = {(True, False): "ı", (False, False): "i", (True, True): "u", (False, True): "ü"}

# Ek adları → şablon. Ünlüyle başlayan ekler yalnızca ünsüzle biten gövdelerde kullanılmalıdır.
SUFFIXES = {
    "plural": "lAr",  # çoğul: kitaplar, evler
    "locative": "DA",  # bulunma: kitapta, evde
    "ablative": "DAn",  # ayrılma: kitaptan, evden
    "with": "lI",  # -lI: tuzlu, şekerli, sütlü
    "without": "sIz",  # -sIz: tuzsuz, şekersiz
    "ness": "lIk",  # -lIk: tuzluk, güzellik
    "past": "DI",  # geçmiş zaman / ek fiil: baktı, geldi, gördü, tuttu (üç özelliği birden taşır)
    "agentive": "CI",  # -CI: sütçü, kitapçı, gözcü
    "dative": "A",  # yönelme (yalnız ünsüzle biten gövde): eve, okula
    "accusative": "I",  # belirtme (yalnız ünsüzle biten, yumuşamayan gövde): evi, okulu
}


def lower_tr(text: str) -> str:
    """Türkçe küçük harfe çevirme (I → ı, İ → i)."""
    return text.replace("I", "ı").replace("İ", "i").lower()


def last_vowel(word: str) -> str:
    """Kelimenin son ünlüsü."""
    for ch in reversed(lower_tr(word)):
        if ch in VOWELS:
            return ch
    raise ValueError(f"ünlü yok: {word!r}")


def first_vowel(word: str) -> str:
    """Kelimenin ilk ünlüsü."""
    for ch in lower_tr(word):
        if ch in VOWELS:
            return ch
    raise ValueError(f"ünlü yok: {word!r}")


def is_back(word: str) -> bool:
    """Son ünlü kalın mı (a, ı, o, u)?"""
    return last_vowel(word) in BACK


def is_rounded(word: str) -> bool:
    """Son ünlü yuvarlak mı (o, u, ö, ü)?"""
    return last_vowel(word) in ROUNDED


def ends_voiceless(word: str) -> bool:
    """Kelime sert ünsüzle mi bitiyor?"""
    return lower_tr(word)[-1] in VOICELESS


def is_harmonic(word: str) -> bool:
    """Gövdenin bütün ünlüleri aynı kalınlık sınıfında mı?"""
    classes = {ch in BACK for ch in lower_tr(word) if ch in VOWELS}
    return len(classes) == 1


def features(word: str) -> dict[str, bool]:
    """Kelimenin üç ses özelliği: kalınlık, yuvarlaklık, sertlik."""
    return {"backness": is_back(word), "rounding": is_rounded(word), "voicing": ends_voiceless(word)}


def _resolve(template: str, back: bool, rounded: bool, voiceless: bool, flip: frozenset[str], mode: str) -> str:
    if mode not in ("boundary", "everywhere"):
        raise ValueError("mode: 'boundary' ya da 'everywhere'")
    unknown = set(flip) - set(FEATURES)
    if unknown:
        raise ValueError(f"bilinmeyen özellik: {unknown}")
    out: list[str] = []
    vowel_done = cons_done = False
    for ch in template:
        if ch in "AI":
            flip_now = mode == "everywhere" or not vowel_done
            b = back ^ ("backness" in flip and flip_now)
            if ch == "A":
                v = "a" if b else "e"
            else:
                v = _HIGH[(b, rounded ^ ("rounding" in flip and flip_now))]
            out.append(v)
            vowel_done = True
        elif ch in "DC":
            flip_now = mode == "everywhere" or not cons_done
            hard = voiceless ^ ("voicing" in flip and flip_now)
            out.append({"D": "dt", "C": "cç"}[ch][int(hard)])
            cons_done = True
        else:
            out.append(ch)
        last = out[-1]
        if last in VOWELS:  # sonraki ek ünlüsü, kendinden önceki ünlüye uyar
            back, rounded = last in BACK, last in ROUNDED
        voiceless = last in VOICELESS
    return "".join(out)


def resolve(template: str, word: str, flip: frozenset[str] | set[str] = frozenset(), mode: str = "boundary") -> str:
    """Ek şablonunu kelimeye göre çöz ve ekin yüzey biçimini döndür.

    ``flip`` içindeki özellikler ters çevrilir (ör. {"backness"}: kitap + lAr → "ler").
    ``mode="boundary"``: ters çevirme yalnızca gövde sınırındaki ilk ünlüye/ünsüze uygulanır,
    sonraki ekler olağan kurala göre kendinden öncekine uyar (kitap + lArDAn → "lerden").
    ``mode="everywhere"``: kural her uygulamada terstir (kitap + lArDAn → "lerdan").
    """
    return _resolve(template, is_back(word), is_rounded(word), ends_voiceless(word), frozenset(flip), mode)


def inflect(word: str, suffix: str, flip: frozenset[str] | set[str] = frozenset(), mode: str = "boundary") -> str:
    """Kelime + ek. ``suffix`` bir ek adı (SUFFIXES) ya da doğrudan şablondur."""
    return word + resolve(SUFFIXES.get(suffix, suffix), word, flip, mode)


def candidates(template: str) -> list[str]:
    """Şablonun alabileceği bütün yüzey biçimleri (sıralı, yinelemesiz)."""
    template = SUFFIXES.get(template, template)
    forms = {_resolve(template, b, r, v, frozenset(), "boundary") for b, r, v in product((True, False), repeat=3)}
    return sorted(forms)


def relevant_features(template: str) -> tuple[str, ...]:
    """Şablonun gövde sınırında hangi özelliklere bağlı olduğu (ilk ünlü ve ilk ünsüz arkifonemi)."""
    template = SUFFIXES.get(template, template)
    feats: list[str] = []
    first_v = next((ch for ch in template if ch in "AI" or ch in VOWELS), None)
    if first_v in ("A", "I"):
        feats.append("backness")
    if first_v == "I":
        feats.append("rounding")
    if template[:1] in ("D", "C"):
        feats.append("voicing")
    return tuple(feats)


_SWAP = {
    "backness": str.maketrans("aıoueiöü", "eiöüaıou"),
    "rounding": str.maketrans("aeıioöuü", "oöuüaeıi"),
}


def flip_last_vowel(word: str, feature: str) -> str:
    """Son ünlünün verilen özelliğini çevirerek en küçük farklı ikizi üret (kalınlık ya da yuvarlaklık)."""
    if feature not in _SWAP:
        raise ValueError("feature: 'backness' ya da 'rounding'")
    w = lower_tr(word)
    for i in range(len(w) - 1, -1, -1):
        if w[i] in VOWELS:
            return w[:i] + w[i].translate(_SWAP[feature]) + w[i + 1 :]
    raise ValueError(f"ünlü yok: {word!r}")


def flip_all_vowels(word: str) -> str:
    """Bütün ünlülerin kalınlığını çevir (pilotlardaki "ikiz")."""
    return lower_tr(word).translate(_SWAP["backness"])
