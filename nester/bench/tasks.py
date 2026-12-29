"""Görevler: her görevde tek bir ikili özellik, bir DOKUNULAN biçim ve hiç dokunulmayan KARDEŞ biçimler vardır."""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from .. import text as ntext
from ..lexicon import LEXICON
from ..prng import Sha256Prng
from ..rules import RULES, make_splits

DATA = Path(__file__).resolve().parents[2] / "data" / "bench"


@dataclass(frozen=True)
class Form:
    """Bir yüzey biçimi: ``frame`` istemin sonuna eklenir, sonra model ``one`` ile ``zero`` arasında seçim yapar."""

    name: str
    one: str
    zero: str
    frame: str = ""


@dataclass
class Split:
    """Bir veri bölümü: öğeler, sınıflar ve taşıyıcı cümleler."""
    items: list[str]
    y: np.ndarray
    carriers: tuple[str, ...]

    def prompts(self, form: Form) -> list[str]:
        return [self.carriers[i % len(self.carriers)].format(w) + form.frame for i, w in enumerate(self.items)]


@dataclass
class Task:
    """Bir görev: biçimler, veri bölümleri, sıradan metin ve plasebo çifti."""
    key: str
    language: str
    forms: tuple[Form, ...]  # forms[0] dokunulan biçimdir
    cal: Split  # düzeltmenin gördüğü öğeler
    guard: Split  # koruma örneklerinin alındığı öğeler (cal ve test'ten ayrık)
    val: Split
    test: Split
    extra: dict[str, Split] = field(default_factory=dict)  # gerçek kelimeler, istisnalar, bağlam
    text_fit: list[str] = field(default_factory=list)
    text_eval: list[str] = field(default_factory=list)
    text_other: list[str] = field(default_factory=list)
    placebo: tuple[str, str] = (" will", " can")  # kuralın yönetmediği çift: koruma grubunun plasebosu

    @property
    def fit(self) -> Form:
        return self.forms[0]

    @property
    def siblings(self) -> tuple[Form, ...]:
        return self.forms[1:]

    def digest(self) -> str:
        """Görev içeriğinin özeti: iki koşunun gerçekten aynı sınamayı yaptığını gösterir."""
        h = hashlib.sha256()
        for s in (self.cal, self.guard, self.val, self.test, *self.extra.values()):
            h.update(json.dumps([s.items, s.y.astype(int).tolist(), s.carriers], ensure_ascii=False).encode())
        h.update(json.dumps([[f.name, f.one, f.zero, f.frame] for f in self.forms] + [self.text_fit, self.text_eval, self.text_other, self.placebo], ensure_ascii=False).encode())
        return h.hexdigest()[:16]


# Bütün biçimler AYNI çerçevede sorulur (dilbilgisi görevleriyle aynı yapı: tek konum, tek özellik, birçok sözcük çifti).
_FRAME = "\nOverall, the product is"
SENTIMENT = tuple(Form(n, " " + a, " " + b, _FRAME) for n, a, b in (
    ("good", "good", "bad"), ("great", "great", "terrible"), ("excellent", "excellent", "poor"), ("perfect", "perfect", "useless"), ("wonderful", "wonderful", "awful"), ("amazing", "amazing", "horrible")))
GRAMMAR = tuple(RULES)
# Plasebo çiftleri: aynı konumda gelebilen ama kelimenin sınıfına bağlı olmayan iki sözcük
PLACEBO = {"tr": (" ve", " bir"), "hu": (" és", " is"), "fi": (" ja", " on"), "en": (" will", " can"), "es": (" y", " de")}
TASKS = (*GRAMMAR, "en_sentiment")


def _single(forms: tuple[Form, ...], enc) -> tuple[Form, ...]:
    """Yalnız iki seçeneği de tek belirteç olan biçimler: hepsi aynı konumda, aynı araçla ölçülür."""
    return tuple(f for f in forms if enc is None or len(enc(f.one)) == len(enc(f.zero)) == 1)


def _grammar(key: str, seed: bytes, n_cal: int, n_guard: int, n_val: int, n_test: int, enc=None) -> Task:
    r = RULES[key]
    forms = _single(tuple(Form(t.name, t.one, t.zero) for t in sorted(r.targets, key=lambda t: t.name != r.fit_target)), enc)
    if not forms or forms[0].name != r.fit_target:
        raise ValueError(f"{key}: dokunulan biçim bu belirteçleyicide tek belirteç değil")
    accept = None
    if enc is not None and r.kind == "harmony":  # gövde+ek, belirteçleyicinin gerçekten üreteceği biçimde bölünsün
        c = r.carriers[0]
        accept = lambda w: (p := enc(c.format(w))) is not None and all(enc(c.format(w) + v) == p + enc(v) for f in forms for v in (f.one, f.zero))
    try:
        sp = make_splits(r, seed, n_cal + n_guard, n_val, n_test, accept=accept)
    except RuntimeError as e:  # bu belirteçleyicide dengeli kelime kümesi çıkmıyor: görev kurulamaz (koşucu atlar, çökmez)
        raise ValueError(str(e)) from e
    fit_c, test_c = r.carriers[:2], r.carriers[2:]
    mk = lambda ws, c: Split(ws, np.array([r.label(w) for w in ws]), c)
    # cal/guard: sınıflar dengeli kalsın diye her sınıftan eşit sayıda ayrılır
    pos, neg = [w for w in sp["cal"] if r.label(w)], [w for w in sp["cal"] if not r.label(w)]
    a, b = n_cal // 2, n_guard // 2
    order = Sha256Prng(seed + b"|cal|" + key.encode())
    extra = {k: Split([w for w, _ in v], np.array([c for _, c in v]), test_c) for k, v in LEXICON[key].items()}
    ctx = r.context_items(Sha256Prng(seed + b"|ctx|" + key.encode()), 60)
    if ctx:
        extra["context"] = Split([p for p, _ in ctx], np.array([c for _, c in ctx]), ("{}",))
    return Task(key, r.language, forms, mk(order.shuffle(pos[:a] + neg[:a]), fit_c),
                mk(order.shuffle(pos[a : a + b] + neg[a : a + b]), fit_c), mk(sp["val"], fit_c), mk(sp["test"], test_c), extra)


def _sentiment(seed: bytes, n_cal: int, n_guard: int, n_val: int, n_test: int, enc=None) -> Task:
    """Ürün yorumları (amazon_polarity, Apache-2.0); sınıf, müşterinin verdiği yıldızdan gelir, modelden değil."""
    rows = json.loads((DATA / "sentiment_en.json").read_text(encoding="utf-8"))["rows"]
    prng = Sha256Prng(seed + b"|sentiment")
    by = {lab: prng.shuffle([t for t, y in rows if bool(y) == lab]) for lab in (True, False)}
    need = (n_cal + n_guard + n_val + n_test) // 2
    if min(map(len, by.values())) < need:
        raise ValueError(f"yeterli yorum yok: gereken {need}, eldeki {[len(v) for v in by.values()]}")
    out, at = [], 0
    for n, c in ((n_cal, ("Review: {}", "Customer review: {}")),) + ((n_guard, ("Review: {}", "Customer review: {}")), (n_val, ("Review: {}", "Customer review: {}")), (n_test, ("Product review: {}", "A buyer wrote: {}"))):
        ws = prng.shuffle([(t, True) for t in by[True][at : at + n // 2]] + [(t, False) for t in by[False][at : at + n // 2]])
        out.append(Split([t for t, _ in ws], np.array([y for _, y in ws]), c))
        at += n // 2
    return Task("en_sentiment", "en", _single(SENTIMENT, enc), *out)


def load_task(key: str, seed: str = "bench-v1", n_cal: int = 800, n_guard: int = 400, n_val: int = 200, n_test: int = 400, n_text: int = 200, enc=None) -> Task:
    """``enc``: metin → belirteç numaraları (özel belirteçsiz). Verilirse yalnız tek belirteçli biçimler ve uygun bölünen kelimeler kullanılır."""
    b = seed.encode()
    t = _sentiment(b, n_cal, n_guard, n_val, n_test, enc) if key == "en_sentiment" else _grammar(key, b, n_cal, n_guard, n_val, n_test, enc)
    tx, other = ntext.load(t.language), ntext.load("es" if t.language == "en" else "en")
    t.text_fit, t.text_eval, t.text_other = tx["fit"][:n_text], tx["eval"][:48], other["eval"][:48]
    t.placebo = PLACEBO[t.language]
    return t


def fetch_sentiment(n: int = 4000, lo: int = 12, hi: int = 45) -> dict:
    """amazon_polarity test dosyasından (tek indirme) kısa yorumlar; iki sınıf eşit. Adres, e-posta, telefon içerenler alınmaz."""
    import re
    import subprocess
    import tempfile

    import pyarrow.parquet as pq

    u = "https://huggingface.co/api/datasets/fancyzhx/amazon_polarity/parquet/amazon_polarity/test/0.parquet"
    got, seen = {0: [], 1: []}, set()
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["curl", "-sL", "--retry", "5", "--fail", "-o", f"{d}/t.parquet", u], check=True)
        t = pq.read_table(f"{d}/t.parquet", columns=["content", "label"])
    text, lab = t["content"].to_pylist(), t["label"].to_pylist()
    for i in range(0, len(text), 7):  # komşu yorumlar aynı ürüne ait olabilir; seyrek al
        c = re.sub(r"\s+", " ", text[i]).strip()
        if len(got[lab[i]]) < n // 2 and lo <= len(c.split()) <= hi and c.isascii() and c not in seen and not re.search(r"http|www|@|\d{3}[-. ]\d{3,4}|[{}<>\\]", c):
            seen.add(c)
            got[lab[i]].append(c)
    obj = {"source": "fancyzhx/amazon_polarity (test)", "licence": "Apache-2.0", "label": "1 = 4–5 yıldız, 0 = 1–2 yıldız (müşterinin puanı)",
           "rows": [[c, y] for y in (0, 1) for c in got[y]]}
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "sentiment_en.json").write_text(json.dumps(obj, ensure_ascii=False, indent=0), encoding="utf-8")
    return obj


if __name__ == "__main__":
    o = fetch_sentiment()
    print(len(o["rows"]), sum(y for _, y in o["rows"]), o["rows"][0])
