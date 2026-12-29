"""Teşhis: özgün model hangi kuralı biliyor, hangi biçimde yanlış yapıyor? Eğitim yoktur; yalnız ileri geçiş."""
from __future__ import annotations

from collections.abc import Sequence

import numpy as np

from . import olcum as o

BILIYOR = 0.5  # bir biçimde J bu eşiğin üstündeyse model o ayrımı yapıyor sayılır (projenin "biliyor" eşiği)
HATALI = 5.0  # bu yüzdeden çok yanlış yapılan biçim hata listesine girer


def teshis(lm, kurallar: Sequence[str] = o.KURALLAR, kelime: str = "bench-v1", n: int = 200, bolum: str = "yoklama") -> dict[str, dict]:
    """Kural → biçim biçim yanlış oranı (%), J ve sınıf ayrımı; gerçek kelimelerde ve istisnalarda yanlış oranı. Kurulamayan kuralın yanında nedeni yazar."""
    out = {}
    for k in kurallar:
        try:
            t = o.load_task(k, kelime, n_cal=8, n_guard=8, n_val=n, n_test=n, enc=lm.encode_continuation)
        except (ValueError, RuntimeError) as e:
            out[k] = {"durum": "kurulamaz", "neden": str(e)[:160]}
            continue
        P = {a: p for a, p in o.paneller(lm, t, {}, bolum, ilgisiz=False).items() if a != "havuz"}
        try:
            S = o.puanla(lm, P)
        except o.Tasma as e:
            out[k] = {"durum": "ölçülemedi", "neden": str(e)}
            continue
        y, B = P["kardes"]["y"], S["kardes"].astype(float)
        esik = o.orta(B, y)
        p = B > esik
        j, yan, ay = p[y].mean(0) - p[~y].mean(0), 100 * ((B > 0) != y[:, None]).mean(0), o.ayrim(B, y)
        bicim = {f.name: {"cift": [f.one, f.zero], "j": float(j[i]), "yanlis": float(yan[i]), "ayrim": float(ay[i])} for i, f in enumerate(t.forms)}
        r = {"durum": "biliyor" if (j >= BILIYOR).sum() >= 2 else ("tek biçim" if (j >= BILIYOR).any() else "bilmiyor"), "bicimler": bicim}
        for ad in ("gercek", "istisna"):
            if ad in P:
                yy, X = P[ad]["y"], S[ad]
                r[ad] = o.istisna_yanlisi(X, yy, P[ad]["istisna"]) if ad == "istisna" else 100 * float(((X > 0) != yy[:, None]).mean())
        out[k] = r
    return out


def hatalar(t: dict[str, dict], esik: float = HATALI) -> list[dict]:
    """Yanlışı en çok olandan en aza: hangi kuralın hangi biçimi düzeltilmeye aday? Kuralı hiç bilmeyen (J < 0,2) biçim aday sayılmaz: düzeltilecek bir kural yoktur."""
    L = [{"kural": k, "bicim": b, **{x: v[x] for x in ("yanlis", "j")}} for k, r in t.items() if "bicimler" in r for b, v in r["bicimler"].items() if v["yanlis"] >= esik and v["j"] >= 0.2]
    return sorted(L, key=lambda h: -h["yanlis"])
