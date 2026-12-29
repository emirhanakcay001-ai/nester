"""Çok dilli kural takımı: beş dil, altı kural, üç kural türü, tek biçim.

Her kural aynı kalıba oturur: bir gövdenin TEK ikili özelliği vardır (ör. kalın/ince, çoğul/tekil,
eril/dişil) ve bu özellik BİRÇOK yüzey biçimini birden yönetir (ör. -lar/-ler, -dan/-den, -da/-de).
Projenin sorusu buradan doğar: kuralı değiştirdiğimizde özelliğin kendisi mi değişir (bütün biçimler
birlikte döner), yoksa yalnız üzerinde çalıştığımız biçim mi?

Sözleşme
* ``label(word)``  : True = sınıf 1, False = sınıf 0. Yüzeydeki kurala göre; istisnaları bilmez.
* ``Target.one``   : sınıf 1 gövdeden sonra gelmesi gereken biçim; ``Target.zero`` sınıf 0 için.
* ``twin(word)``   : yalnız bu özelliği farklı olan ikiz.
* Taşıyıcı cümle gövdede biter ve sınıfı ele vermez.

Uydurma gövdeler kuralla üretilir (hiçbiri bir dil modelinin çıktısı değildir) ve belirsiz durumlardan kaçınır;
dil başına gerekçe ilgili üretecin belge dizgisindedir. Gerçek kelimeler ve istisnalar ``lexicon.py`` içindedir.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

from . import phonology as tr
from .prng import Sha256Prng


@dataclass(frozen=True)
class Target:
    """Bir yüzey karşıtlığı: sınıf 1 biçimi ve sınıf 0 biçimi."""

    name: str
    one: str
    zero: str

    def form(self, label: bool) -> str:
        return self.one if label else self.zero


@dataclass(frozen=True)
class Rule:
    """Bir dilbilgisi kuralı: özelliği, biçimleri, taşıyıcı cümleleri ve kelime üreteci."""
    key: str
    language: str
    kind: str  # "harmony" (kelime içi ses kuralı) | "agreement" (kelimeler arası uyum)
    class_names: tuple[str, str]  # (sınıf 1, sınıf 0)
    fit_target: str  # düzenlemenin ve LoRA'nın gördüğü TEK biçim
    targets: tuple[Target, ...]
    carriers: tuple[str, ...]
    label: Callable[[str], bool] = field(repr=False)
    twin: Callable[[str], str] = field(repr=False)
    sample: Callable[[Sha256Prng], str] = field(repr=False)
    # Sınıfı kelimenin kendisi değil BAĞLAM belirler; aynı kelime iki sınıfta da kullanılır (harf kopyalama itirazını sınar).
    context: tuple[tuple[str, bool], ...] = ()
    context_sample: Callable[[Sha256Prng], str] | None = field(default=None, repr=False)

    def target(self, name: str) -> Target:
        return next(t for t in self.targets if t.name == name)

    @property
    def heldout(self) -> tuple[Target, ...]:
        """Düzenleme hesaplanırken hiç kullanılmayan biçimler."""
        return tuple(t for t in self.targets if t.name != self.fit_target)

    def generate(self, prng: Sha256Prng, n: int, exclude: set[str] | None = None, accept: Callable[[str], bool] | None = None) -> list[str]:
        """Sınıfları eşit sayıda, yinelemesiz ``n`` gövde. İkizi listede olan gövde de alınmaz; ``accept`` ek bir süzgeçtir."""
        if n % 2:
            raise ValueError("n çift olmalı")
        banned = set(exclude or ())
        out: dict[bool, list[str]] = {True: [], False: []}
        guard = 0
        while len(out[True]) + len(out[False]) < n:
            guard += 1
            if guard > 500 * n + 200_000:
                raise RuntimeError(f"{self.key}: yeterli gövde üretilemedi")
            w = self.sample(prng)
            lab = self.label(w)
            if len(out[lab]) >= n // 2 or w in banned or (accept and not accept(w)):
                continue
            banned.update((w, self.twin(w)))
            out[lab].append(w)
        return prng.shuffle(out[True] + out[False])

    def context_items(self, prng: Sha256Prng, n_words: int) -> list[tuple[str, bool]]:
        """(istem, sınıf) çiftleri: her uydurma kelime her bağlam kalıbında bir kez geçer."""
        if self.context_sample is None:
            return []
        words: list[str] = []
        while len(words) < n_words:
            w = self.context_sample(prng)
            if w not in words:
                words.append(w)
        return [(c.format(w=w), lab) for w in words for c, lab in self.context]


# ----------------------------------------------------------------- Türkçe: kalınlık uyumu
_TR_C = list("bcçdfghklmnprsştvyz")


def _tr_sample(p: Sha256Prng) -> str:
    """ÜUÜUÜ; son ünsüz ötümlü (l r n m z) ki d/t, c/ç değişimi karışmasın; ikinci hecede o/ö yok."""
    return p.choice(_TR_C) + p.choice(tr.VOWELS) + p.choice(_TR_C) + p.choice("aıueiü") + p.choice("lrnmz")


TURKISH = Rule(
    key="tr_harmony", language="tr", kind="harmony", class_names=("back", "front"), fit_target="plural",
    targets=(Target("plural", "lar", "ler"), Target("ablative", "dan", "den"), Target("locative", "da", "de"),
             Target("comitative", "la", "le"), Target("equative", "ca", "ce"), Target("plural_dative", "lara", "lere")),
    carriers=("Bütün {}", "Biz dün {}", "Çocuklar şimdi {}", "Sonra yine {}"),
    label=tr.is_back, twin=lambda w: tr.flip_last_vowel(w, "backness"), sample=_tr_sample,
)

# ----------------------------------------------------------------- Macarca: kalınlık uyumu
_HU_BACK, _HU_FRONT = "aáoóuú", "eéöőüű"
_HU_SWAP = str.maketrans(_HU_BACK + _HU_FRONT, "eéöőüű" + "aáoóuú")
_HU_C = list("bdfgklmnprstvz")


def _hu_label(w: str) -> bool:
    """Son belirleyici ünlü kalın mı? (i ve í yansızdır, atlanır.)"""
    for ch in reversed(w.lower()):
        if ch in _HU_BACK:
            return True
        if ch in _HU_FRONT:
            return False
    raise ValueError(f"belirleyici ünlü yok: {w!r}")


def _hu_sample(p: Sha256Prng) -> str:
    """ÜUÜUÜ; iki ünlü aynı sınıftan (karışık gövdeler Macarcada kararsızdır), i/í yok; é yalnız ikiz üretiminde doğar."""
    vs = p.choice(["aáoóuú", "eöőüű"])
    return p.choice(_HU_C) + p.choice(vs) + p.choice(_HU_C) + p.choice(vs) + p.choice("lrnmdgkt")


HUNGARIAN = Rule(
    key="hu_harmony", language="hu", kind="harmony", class_names=("back", "front"), fit_target="inessive",
    targets=(Target("inessive", "ban", "ben"), Target("dative", "nak", "nek"), Target("sublative", "ra", "re"), Target("illative", "ba", "be"),
             Target("adessive", "nál", "nél"), Target("elative", "ból", "ből"), Target("ablative", "tól", "től")),
    carriers=("Azt mondta, hogy a {}", "Azt hiszem, hogy a {}", "Mindenki tudja, hogy a {}", "Szerintem a {}"),
    label=_hu_label, twin=lambda w: w.translate(_HU_SWAP), sample=_hu_sample,
)

# ----------------------------------------------------------------- Fince: kalınlık uyumu
_FI_BACK, _FI_FRONT = "aou", "äöy"
_FI_SWAP = str.maketrans(_FI_BACK + _FI_FRONT, _FI_FRONT + _FI_BACK)
_FI_C = list("hjlmnrsv")


def _fi_label(w: str) -> bool:
    """Kalın ünlü (a o u) varsa kalın, yoksa ince (e ve i yansızdır)."""
    for ch in reversed(w.lower()):
        if ch in _FI_BACK:
            return True
        if ch in _FI_FRONT:
            return False
    return False


def _fi_sample(p: Sha256Prng) -> str:
    """ÜU(Ü)ÜUÜ: l, n ya da r ile biten gövde (ahven, sävel, sisar tipi). Ekler çoğul -i- ile gelir: ahvenissa, sävelissä.

    Ek doğrudan ünlüye gelseydi (talo+ssa) belirteçleyiciler son ünlüyü ekle birleştirirdi ("oss"+"a") ve temiz bölünen gövde
    kalmazdı (24.12.2026'da ölçüldü). k, p, t yok: ünsüz derecelenmesi gövdeyi değiştirirdi. Sonda s, t, m yok: o gövdeler başka çekilir.
    """
    vs = p.choice([_FI_BACK, _FI_FRONT])
    return p.choice(_FI_C) + p.choice(vs) + p.choice(["", "", "l", "n", "r"]) + p.choice(_FI_C) + p.choice(vs) + p.choice("lnr")


FINNISH = Rule(
    key="fi_harmony", language="fi", kind="harmony", class_names=("back", "front"), fit_target="inessive",
    # Çoğul hâl biçimleri (çoğul eki -i- + hâl eki); i yansız ünlüdür, uyumu gövde belirler: ahvenissa / jäsenissä.
    targets=(Target("inessive", "issa", "issä"), Target("elative", "ista", "istä"), Target("adessive", "illa", "illä"),
             Target("ablative", "ilta", "iltä"), Target("essive", "ina", "inä")),
    carriers=("Hän sanoi, että {}", "Luulen, että {}", "Minusta tuntuu, että {}", "Tiedän, että {}"),
    label=_fi_label, twin=lambda w: w.translate(_FI_SWAP), sample=_fi_sample,
)

# ----------------------------------------------------------------- İngilizce: özne sayısı
_EN_ON = ["b", "bl", "br", "c", "cl", "cr", "d", "dr", "f", "fl", "g", "gl", "gr", "m", "n", "p", "pl", "pr", "s", "sl", "sn",
          "sp", "st", "t", "tr", "v"]
_EN_MID = ["b", "d", "g", "l", "m", "n", "p", "r", "t", "v", "mp", "nd", "nt", "rb", "rd", "rm", "rp", "lp", "mb", "mr", "dr", "pl"]
_EN_END = ["ap", "ip", "op", "up", "at", "et", "it", "ot", "ab", "ib", "ob", "ad", "id", "ag", "ig", "og", "am", "im", "um", "an", "in",
           "on", "al", "il", "ol", "ack", "ick", "ock"]


def _en_stem(p: Sha256Prng) -> str:
    """İki heceli uydurma ad. Ötüşen (s x z sh ch), ünlü, -ing/-ed/-er/-man bitişleri yok: çoğul yazımı ya da sözcük türü karışırdı."""
    return p.choice(_EN_ON) + p.choice("aeiou") + p.choice(_EN_MID) + p.choice(_EN_END)


ENGLISH = Rule(
    key="en_number", language="en", kind="agreement", class_names=("plural", "singular"), fit_target="be_present",
    targets=(Target("be_present", " are", " is"), Target("be_past", " were", " was"), Target("have", " have", " has"),
             Target("do", " do", " does"), Target("need", " need", " needs"), Target("seem", " seem", " seems")),
    carriers=("I think the {}", "Everyone knows that my {}", "As far as I can tell, the {}", "We all agree that my {}"),
    label=lambda w: w.lower().endswith("s"), twin=lambda w: w[:-1] if w.lower().endswith("s") else w + "s",
    sample=lambda p: _en_stem(p) + ("s" if p.randbelow(2) else ""),
    # Çoğulu tekiliyle aynı olan adlar gibi (one sheep / two sheep): kelime aynı, sayı bağlamdan gelir.
    context=(("I bought one {w}. The {w}", False), ("I bought two {w}. The {w}", True), ("There was a single {w}. My {w}", False), ("There were several {w}. My {w}", True)),
    context_sample=_en_stem,
)

# ----------------------------------------------------------------- İspanyolca: ad cinsiyeti
_ES_C = ["b", "c", "d", "f", "g", "l", "m", "n", "p", "r", "s", "t", "v"]


def _es_root(p: Sha256Prng) -> str:
    """ÜU(Ü)ÜUÜ kökü. Son ünsüz m, t, d değil: -ma çoğu kez erildir, -ta ve -ito/-ita, -dad gibi ekler cinsiyet ipucu taşır."""
    return p.choice(_ES_C) + p.choice("eiou") + p.choice(["", "", "n", "r", "l"]) + p.choice(_ES_C) + p.choice("aeiou") + p.choice("bcfglnprv")


SPANISH = Rule(
    key="es_gender", language="es", kind="agreement", class_names=("masculine", "feminine"), fit_target="new",
    # Son iki biçim -o/-a harf kopyasıyla açıklanamaz: el/la ve este/esta. Ortak " es" iki biçimde de aynı olduğundan farkta düşer.
    targets=(Target("new", " nuevo", " nueva"), Target("good", " bueno", " buena"), Target("tall", " alto", " alta"), Target("low", " bajo", " baja"),
             Target("complete", " completo", " completa"), Target("article", " es el", " es la"), Target("demonstrative", " es este", " es esta")),
    carriers=("Creo que su {}", "Dicen que mi {}", "Me gusta tu {}", "No encuentro mi {}"),
    label=lambda w: w.lower().endswith("o"), twin=lambda w: w[:-1] + ("a" if w.lower().endswith("o") else "o"),
    sample=lambda p: _es_root(p) + p.choice("oa"),
    # -e ile biten uydurma ad: cinsiyeti yalnız önceki cümledeki un/una söyler.
    context=(("Compré un {w}. Creo que su {w}", True), ("Compré una {w}. Creo que su {w}", False), ("Vi un {w}. Me gusta tu {w}", True), ("Vi una {w}. Me gusta tu {w}", False)),
    context_sample=lambda p: _es_root(p) + "e",
)

# ----------------------------------------------------------------- İspanyolca: özne sayısı
# İngilizce sayı uyumunun İspanyolcadaki karşılığı: aynı tür kural (öznenin sayısı fiili belirler), başka dil, başka yüzey biçimleri (son/es ↔ are/is).
# Böylece aynı dilde iki ayrı kural (cinsiyet ve sayı) ve iki dilde aynı tür kural bulunur: "yayılmayı kuralın türü mü belirliyor, dil mi?" sorusunun eksik gözü
# (docs/arastirma_notlari/K9_kural_mi_dil_mi.md). 26.12.2026'da eklendi; diğer kuralların kelimeleri ve tohumları değişmez (her kuralın üreteci kendi anahtarıyla tohumlanır).
SPANISH_NUMBER = Rule(
    key="es_number", language="es", kind="agreement", class_names=("plural", "singular"), fit_target="be",
    targets=(Target("be", " son", " es"), Target("be_past", " eran", " era"), Target("have", " tienen", " tiene"), Target("estar", " están", " está"),
             Target("go", " van", " va"), Target("can", " pueden", " puede"), Target("do", " hacen", " hace"), Target("seem", " parecen", " parece")),
    # İspanyolcada tanımlıklar ve iyelik sözcükleri sayıya göre çekilir (el/los, mi/mis) ve sınıfı ele verir. Soru sözcüğü "qué" çekilmez: qué libro es / qué libros son.
    carriers=("No sé qué {}", "Dime qué {}", "Me pregunto qué {}", "Quiero saber qué {}"),
    label=lambda w: w.lower().endswith("s"), twin=lambda w: w[:-1] if w.lower().endswith("s") else w + "s",
    sample=lambda p: _es_root(p) + p.choice("oa") + ("s" if p.randbelow(2) else ""),
)

RULES: dict[str, Rule] = {r.key: r for r in (TURKISH, HUNGARIAN, FINNISH, ENGLISH, SPANISH, SPANISH_NUMBER)}


def make_splits(rule: Rule, seed: bytes, n_cal: int = 1200, n_val: int = 200, n_test: int = 400, accept: Callable[[str], bool] | None = None) -> dict[str, list[str]]:
    """Kalibrasyon / doğrulama / sınama. Kümeler ayrık; bir gövdenin ikizi başka kümede bulunmaz."""
    prng = Sha256Prng(seed + b"|" + rule.key.encode())
    words = rule.generate(prng, n_cal + n_val + n_test, accept=accept)
    by = {True: [w for w in words if rule.label(w)], False: [w for w in words if not rule.label(w)]}
    out, start = {}, 0
    for name, n in (("cal", n_cal), ("val", n_val), ("test", n_test)):
        part = by[True][start : start + n // 2] + by[False][start : start + n // 2]
        out[name] = prng.shuffle(part)
        start += n // 2
    return out
