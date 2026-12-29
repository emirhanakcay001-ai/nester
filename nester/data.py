"""Uydurma gövde üreteci, sızıntısız bölme ve kör sınama kümesi.

Tasarım ilkeleri
* Gövdeler bir kuralla üretilir; hiçbiri bir dil modelinin çıktısı değildir. Kalıp ÜUÜUÜ (Ü = ünsüz, U = ünlü).
* Dengeli hücreler: ilk ünlünün kalınlığı × son ünlü (a, ı, u, e, i, ü) × son ünsüzün sertliği.
  Böylece kalınlık, yuvarlaklık, sertlik ve "uyumlu/uyumsuz gövde" birbirinden ayrı ölçülebilir.
* Sızıntı yok: aynı ünsüz iskeleti (ör. ``b_l_n``) iki ayrı kümede bulunmaz.
* Kör sınama: doğrulayıcı sınama kümesi, ön kayıt etiketinin özeti ve sonradan yayımlanan açık bir
  kura değerinden türetilen tohumla üretilir (bkz. ``prng.derive_seed``).
"""
from __future__ import annotations

from .phonology import BACK, FRONT, VOWELS, lower_tr
from .prng import Sha256Prng

ONSETS = list("bcçdfghklmnprsştvyz")
VOICED_FINALS = list("lrnmz")
VOICELESS_FINALS = list("tksş")  # p ve ç ünlüyle başlayan eklerde yumuşar; f ve h seyrek
LAST_VOWELS = list("aıueiü")  # o ve ö, Türkçe kökenli kelimelerde ilk hece dışında pek bulunmaz

# Taşıyıcı cümleler: ek adı → kalıplar. Gövde {} yerine konur ve cümle orada biter.
CARRIERS = {
    "plural": ["Bütün {}", "Masadaki {}", "O küçük {}"],
    "ablative": ["Biz dün {}", "Hepsi o {}", "Sonra yine {}"],
    "locative": ["Çocuklar şimdi {}", "Herkes o {}", "Biz hâlâ {}"],
    "with": ["Annem çayı {}", "Bu yemek çok {}", "Ben her zaman {}"],
    "past": ["Dün hava çok {}", "O gün her yer {}", "Eskiden burası {}"],
}

# Aday listeler: kural dışı davranış bir kuraldan çıkarılamaz; listeler derlem sayımıyla doğrulanmadı (bkz. ``lexicon.py``).
EXCEPTION_CANDIDATES = (
    "saat hal rol gol alkol kalp harf petrol festival sinyal ampul kontrol terminal hayal ihtimal mahsul usul "
    "sual final general seyahat dikkat hakikat kabahat kabul normal ideal protokol sembol metal"
).split()
REGULAR_BACK_CANDIDATES = (
    "kitap okul çocuk duvar yol top kol dost sabah hayvan insan zaman taş yaprak bulut toprak orman balık "
    "kadın adam yıl ay kız çay"
).split()
REGULAR_FRONT_CANDIDATES = (
    "ev göz gül şehir deniz çiçek öğrenci kedi köpek gün süt yemek resim defter kalem ses söz dil el diş "
    "yüz göl köy iş"
).split()


def skeleton(stem: str) -> str:
    """Ünsüz iskeleti: ünlüler '_' ile değiştirilir (b_l_n)."""
    return "".join("_" if ch in VOWELS else ch for ch in lower_tr(stem))


def generate_balanced(prng: Sha256Prng, n_per_cell: int, exclude_skeletons: set[str] | None = None) -> list[str]:
    """24 hücrenin her birinden ``n_per_cell`` ayrı gövde üret (ÜUÜUÜ).

    Hücre = (ilk ünlü kalın/ince) × (son ünlü: a, ı, u, e, i, ü) × (son ünsüz yumuşak/sert).
    Dönen listede aynı gövde iki kez bulunmaz; ``exclude_skeletons`` içindeki iskeletler kullanılmaz.
    """
    banned = set(exclude_skeletons or ())
    seen: set[str] = set()
    out: list[str] = []
    for first_class in (BACK, FRONT):
        for v2 in LAST_VOWELS:
            for finals in (VOICED_FINALS, VOICELESS_FINALS):
                cell: list[str] = []
                guard = 0
                while len(cell) < n_per_cell:
                    guard += 1
                    if guard > 200 * n_per_cell + 10_000:
                        raise RuntimeError("hücre doldurulamadı; n_per_cell çok büyük")
                    stem = prng.choice(ONSETS) + prng.choice(first_class) + prng.choice(ONSETS) + v2 + prng.choice(finals)
                    if stem in seen or skeleton(stem) in banned:
                        continue
                    seen.add(stem)
                    cell.append(stem)
                out.extend(cell)
    return out


def split_by_skeleton(stems: list[str], prng: Sha256Prng, fractions: tuple[float, float, float] = (0.7, 0.1, 0.2)) -> dict[str, list[str]]:
    """Gövdeleri kalibrasyon / doğrulama / sınama olarak böl; bir iskelet yalnızca bir kümeye düşer."""
    if abs(sum(fractions) - 1.0) > 1e-9:
        raise ValueError("oranların toplamı 1 olmalı")
    groups: dict[str, list[str]] = {}
    for s in stems:
        groups.setdefault(skeleton(s), []).append(s)
    keys = prng.shuffle(sorted(groups))
    n = len(stems)
    targets = [fractions[0] * n, (fractions[0] + fractions[1]) * n]
    out: dict[str, list[str]] = {"calibration": [], "validation": [], "test": []}
    count = 0
    for k in keys:
        name = "calibration" if count < targets[0] else "validation" if count < targets[1] else "test"
        out[name].extend(groups[k])
        count += len(groups[k])
    return out


def cell_of(stem: str) -> tuple[bool, str, bool]:
    """Gövdenin hücresi: (ilk ünlü kalın mı, son ünlü, son ünsüz sert mi)."""
    s = lower_tr(stem)
    vowels = [ch for ch in s if ch in VOWELS]
    return (vowels[0] in BACK, vowels[-1], s[-1] in "fstkçşhp")
