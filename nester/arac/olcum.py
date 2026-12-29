"""Ölçüm: düzeltmenin etkisine bakılacak gruplar ve sayıların özetlenmesi.

Bir grup (panel), aynı soruyu soran cümleler ile o cümlelerde yarışan biçim çiftleridir: düzeltilen kuralın öteki biçimleri ("kardes"), başka diller
("dil:<kural>"), gerçek kelimeler ("gercek"), kuralla ilgisiz çiftler ("denetim") ve kurala uymayan gerçek kelimeler ("istisna"). Adlar ve biçim,
kilitli deneyin kayıtlarıyla aynıdır (experiments/k3_harita.py, analysis/doz.py); eski çözümlemeler yeni kayıtları da okur.

Kelimeler iki ayrı parçadan gelir. "yoklama": öngörünün ve durma kararının gördüğü kelimeler. "sinama": yalnız sonucun ölçüldüğü kelimeler.
Araç bir sonucu, ona karar verirken baktığı kelimelerde ölçmez.
"""
from __future__ import annotations

import warnings
from collections.abc import Sequence

import numpy as np

from ..bench.tasks import Task, load_task
from ..bench.tokens import EN_PL, EN_SG

KURALLAR = ("tr_harmony", "hu_harmony", "fi_harmony", "en_number", "es_gender", "es_number")
TUR = {"tr_harmony": "uyum", "hu_harmony": "uyum", "fi_harmony": "uyum", "en_number": "sayı", "es_gender": "cinsiyet", "es_number": "sayı"}
DIL = {"tr_harmony": "tr", "hu_harmony": "hu", "fi_harmony": "fi", "en_number": "en", "es_gender": "es", "es_number": "es"}
# Her dilde, aynı konumda gelebilen ama kuralla ilgisi olmayan çiftler (experiments/k3_harita.py ile aynı liste; tests/test_arac_olcum.py denetler)
ILGISIZ = {"en": [(" and", " or"), (" the", " a"), (" very", " quite"), (" not", " also")], "tr": [(" bu", " o"), (" için", " gibi"), (" çok", " az")],
           "hu": [(" nem", " már"), (" egy", " két"), (" itt", " ott")], "es": [(" muy", " más"), (" no", " ya"), (" que", " como")], "fi": [(" ei", " jo"), (" nyt", " sitten"), (" myös", " vain")]}
BOLUMLER = ("yoklama", "sinama")
YOKLAMA = 96  # yoklamada grup başına cümle (öngörücünün tablosu da en çok bu kadar cümleyle kuruldu)


class Tasma(FloatingPointError):
    """Puanlarda sayı olmayan değer: model bu duyarlıkta taşıyor. Sessizce sürdürülmez."""


def gorev_yukle(lm, kural: str, kelime: str, dokunulan: str = "", n_sinama: int = 400) -> Task:
    """Düzeltilecek kural; ``dokunulan`` verilirse o biçim başa alınır (düzeltme yalnız ilk biçimi görür)."""
    t = load_task(kural, kelime, n_test=n_sinama, enc=lm.encode_continuation)
    if dokunulan:
        adlar = [f.name for f in t.forms]
        if dokunulan not in adlar:
            raise ValueError(f"{kural}: '{dokunulan}' bu belirteçleyicide tek parça değil; kullanılabilenler: {', '.join(adlar)}")
        i = adlar.index(dokunulan)
        t.forms = (t.forms[i], *t.forms[:i], *t.forms[i + 1 :])
    return t


def bakilan_yukle(lm, kurallar: Sequence[str], kelime: str, n_koruma: int = 64, n_yoklama: int = 96, n_sinama: int = 200) -> dict[str, Task]:
    """Düzeltilmeyen, yalnız izlenen (ve istenirse korunan) kurallar. Bu belirteçleyicide kurulamayan kural listeye girmez."""
    out = {}
    for k in kurallar:
        try:
            out[k] = load_task(k, kelime, n_cal=8, n_guard=n_koruma, n_val=n_yoklama, n_test=n_sinama, enc=lm.encode_continuation)
        except (ValueError, RuntimeError):
            continue
    return out


def _tek(lm, ciftler):
    return [c for c in ciftler if len(lm.encode_continuation(c[1])) == len(lm.encode_continuation(c[2])) == 1]


def _ilk(sp, n: int):
    """Her sınıfın ilk ``n``/2 cümlesi (sıra sabittir)."""
    from ..bench.tasks import Split

    y = np.asarray(sp.y, bool)
    i = np.sort(np.concatenate([np.where(y == c)[0][: n // 2] for c in (True, False)]))
    return Split([sp.items[j] for j in i], y[i], sp.carriers)


def _yari(sp, bolum: str) -> np.ndarray:
    """Gerçek kelime listeleri kısadır; her sınıfın bir yarısı yoklamaya, öteki yarısı sınamaya ayrılır (sıra sabittir)."""
    sec = np.zeros(len(sp.items), bool)
    for sinif in (True, False):
        i = np.where(np.asarray(sp.y, bool) == sinif)[0]
        sec[i[0 if bolum == "yoklama" else 1 :: 2]] = True
    return sec


def _gercek(sp, bicimler, bolum: str) -> dict | None:
    """Gerçek kelimelerden panel; bir sınıfı boş kalırsa None (sınıf ayrımı tanımsız olur)."""
    m = _yari(sp, bolum)
    y = np.asarray(sp.y, bool)[m]
    if y.all() or not y.any():
        return None
    p = sp.prompts(bicimler[0])
    return {"prompts": [q for q, v in zip(p, m) if v], "y": y, "pairs": [(f.name, f.one, f.zero) for f in bicimler], "kind": ["uye"] * len(bicimler)}


def _istisna(t: Task, bolum: str) -> dict | None:
    """Kurala uymayan gerçek kelimeler. Tek sınıflı listelerde (ör. saat-ler) aynı kalıptaki düzenli kelimeler de eklenir ki iki sınıf da bulunsun."""
    from ..bench.tasks import Split

    if "exceptions" not in t.extra:
        return None
    e = t.extra["exceptions"]
    ad, y, isaret = list(e.items), list(map(bool, e.y)), [True] * len(e.items)
    if len(set(y)) == 1:
        m = t.extra.get("matched")
        if m is None:
            return None
        ad, y, isaret = ad + list(m.items), y + list(map(bool, m.y)), isaret + [False] * len(m.items)
    p = _gercek(Split(ad, np.array(y), e.carriers), t.forms, bolum)
    if p is not None:
        p["istisna"] = np.array(isaret)[_yari(Split(ad, np.array(y), e.carriers), bolum)]
    return p


def paneller(lm, gorev: Task, bakilan: dict[str, Task], bolum: str = "sinama", ilgisiz: bool = True) -> dict[str, dict]:
    """Ad → {prompts, y, pairs, kind}: düzeltmenin etkisine bakılacak bütün gruplar. Yoklamada grup başına en çok YOKLAMA cümle okunur."""
    if bolum not in BOLUMLER:
        raise ValueError(f"bolum: {BOLUMLER}")
    sp = lambda t: _ilk(t.val, YOKLAMA) if bolum == "yoklama" else t.test
    uye = lambda fs: {"pairs": [(f.name, f.one, f.zero) for f in fs], "kind": ["uye"] * len(fs)}
    own = sp(gorev)
    P = {"kardes": {"prompts": own.prompts(gorev.fit), "y": np.asarray(own.y, bool), **uye(gorev.forms)}}
    if gorev.key == "en_number":
        var = {f.one.strip() for f in gorev.forms}
        havuz = _tek(lm, [(pl, " " + pl, " " + sg) for pl, sg in zip(EN_PL, EN_SG) if pl not in var])
        P["havuz"] = {"prompts": P["kardes"]["prompts"], "y": P["kardes"]["y"], "pairs": havuz, "kind": ["uye"] * len(havuz)}
    for ad, t in [("", gorev), *bakilan.items()]:
        son = f":{ad}" if ad else ""
        q = sp(t)
        if ad:
            P[f"dil:{ad}"] = {"prompts": q.prompts(t.fit), "y": np.asarray(q.y, bool), **uye(t.forms)}
        if ilgisiz:
            c = _tek(lm, [(f"{a.strip()}/{b.strip()}", a, b) for a, b in [t.placebo, *ILGISIZ.get(t.language, [])]])
            if c:
                P[f"denetim{son}"] = {"prompts": q.prompts(t.fit), "y": np.asarray(q.y, bool), "pairs": c, "kind": ["denetim"] * len(c)}
        if "regular" in t.extra and (g := _gercek(t.extra["regular"], t.forms, bolum)):
            P[f"gercek{son}"] = g
        if e := _istisna(t, bolum):
            P[f"istisna{'-' + ad if ad else ''}"] = e
    return P


def puanla(lm, P: dict[str, dict]) -> dict[str, np.ndarray]:
    """Grup → cümle × çift puanları: log P(sınıf 1 biçimi) − log P(sınıf 0 biçimi). Aynı cümleleri paylaşan gruplar tek geçişte okunur."""
    ayni: dict[tuple, list[str]] = {}
    for n, p in P.items():
        ayni.setdefault(tuple(p["prompts"]), []).append(n)
    out = {}
    for istem, adlar in ayni.items():
        S = lm.score_pairs(list(istem), [(o, z) for n in adlar for _, o, z in P[n]["pairs"]])
        if not np.isfinite(S).all():
            raise Tasma(f"{', '.join(adlar)}: puanlarda sayı olmayan değer çıktı; model bu duyarlıkta taşıyor (--duyarlik 32 ile dene)")
        at = 0
        for n in adlar:
            k = len(P[n]["pairs"])
            out[n] = S[:, at : at + k].astype(np.float32)
            at += k
    return out


# ------------------------------------------------------------------ özetler
def ayrim(S: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Sınıf ayrımı: iki sınıfın ortalama puanları arasındaki fark (biçim başına)."""
    return S[y].mean(0) - S[~y].mean(0)


def orta(S: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Özgün modelin karar eşiği: iki sınıf ortalamasının ortası."""
    return (S[y].mean(0) + S[~y].mean(0)) / 2


def uyeler(ad: str, n: int) -> np.ndarray:
    """Grubun ölçülen biçimleri: düzeltilen biçim (``kardes`` grubunun ilk çifti) kendi grubunun ortalamasına girmez."""
    return np.arange(n) != 0 if ad == "kardes" else np.ones(n, bool)


def ozet(S: np.ndarray, B: np.ndarray, y: np.ndarray, uye: np.ndarray, yon: float) -> dict[str, float]:
    """Bir grubun bir andaki hâli. ``B``: özgün puanlar. ``pay``: grubun kendi ayrımına oranla, düzeltme yönünde aldığı doz."""
    S, B = np.asarray(S, float), np.asarray(B, float)
    if not uye.any():
        return {}
    t = orta(B, y)
    b, s = ayrim(B, y), ayrim(S, y)
    J = lambda X: (X > t)[y].mean(0) - (X > t)[~y].mean(0)
    yan = lambda X: 100 * float(((X > 0) != y[:, None])[:, uye].mean())
    return {"yanlis": yan(S), "yanlis_once": yan(B), "j": float(J(S)[uye].mean()), "j_once": float(J(B)[uye].mean()),
            "doz": float((yon * (s - b) / np.maximum(np.abs(b), 1e-6))[uye].mean()), "kayma": float(np.abs(s - b)[uye].mean())}


def dokunulan(S: np.ndarray, B: np.ndarray, y: np.ndarray, yon: float) -> dict[str, float]:
    """Düzeltilen biçimin kendisi (``kardes`` grubunun ilk çifti)."""
    return ozet(S, B, y, np.arange(B.shape[1]) == 0, yon)


def grup_turu(ad: str, kural: str) -> str:
    """Grubun türü: düzeltilen kurala göre aynı kural mı, benzer kural mı, aynı dil mi? (analysis/doz.py::group_of ile aynı adlar)"""
    bas, _, k = ad.partition(":")
    if ad.startswith("istisna-"):
        bas, k = "istisna", ad[len("istisna-") :]
    if not k:
        return bas
    benzer = "benzer" if TUR.get(k) == TUR.get(kural) else "ilgisiz"
    yer = "ayni-dil" if DIL.get(k) == DIL.get(kural) else "dil"
    return {"dil": yer, "denetim": yer + "-denetim", "gercek": yer + "-gercek", "istisna": yer + "-istisna"}[bas] + ":" + benzer


def istisna_yanlisi(S: np.ndarray, y: np.ndarray, isaret: np.ndarray) -> float | None:
    """İstisna grubunda yalnız istisna olan kelimelerin yanlış oranı (%); aynı kalıptaki düzenli kelimeler sayılmaz."""
    if isaret is None or not np.any(isaret):
        return None
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return 100 * float(((np.asarray(S) > 0) != y[:, None])[np.asarray(isaret, bool)].mean())
