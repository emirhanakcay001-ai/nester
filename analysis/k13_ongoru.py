"""K13: öngörücünün tablosu ve sınaması.

``tablo``   Sonuna kadar izlenmiş düzeltmelerin ham kayıtlarından öngörücünün tablosunu kurar (nester/tool/ongoru_tablosu.npz). Her panelin cümleleri ikiye
            bölünür: öznitelikler bir yarıdan, sonuç öteki yarıdan hesaplanır. Aynı cümlenin şansı iki tarafa birden girmez.
``sina``    Her model ailesini sırayla dışarıda bırakarak öngörür ve taban çizgileriyle karşılaştırır (geliştirme verisi; keşif).
``secim``   Tasarım kararlarının dayanağı: hangi öznitelikler, kaç adım, sabit ayar mı kendi kendine ayar mı?

  python analysis/k13_ongoru.py tablo --yaz
  python analysis/k13_ongoru.py sina --yaz
  python analysis/k13_ongoru.py secim --yaz
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import json
import sys
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]

import doz  # noqa: E402
from nester.tool import olcum as o, ongoru as g  # noqa: E402

# Tabloya giren klasörler: yalın tarif, 160 adım. Doğrulayıcı deneyin kayıtları da GİRDİDİR (yalnız okunur; o deneyin hükümleri değişmez).
KOKLER = ("dev/k7_dose_full", "dev/k7_dose_locked", "dev/k9_rule_language", "bench-confirm/dose", "dev/k7_dose_repair",
          *(f"dev/{k}/plain" for k in ("k13_protection", "k13_protection2", "k13_protection_mac", "k13_scope", "k13_repair", "k13_repair2", "k13_exceptions", "k13_exceptions2", "k13_repair_rule")))
# results/dev/k13_selection tabloda yoktur: o koşular öngörücüyü SINAMAK içindir (hangi biçim öğretilmeli?) ve tablo dondurulduktan sonra bitti.
YOKLAMA = 48  # her sınıftan en çok bu kadar cümle öznitelik tarafına ayrılır (kısa listelerde yarısı)
EN_AZ_J = 0.5  # ters yönde grup ve düzeltilen biçim için: model bilmediği kuralı yitiremez
EN_AZ_J_ONAR = 0.2  # onarımda düzeltilen biçim için: ayrımın izi varsa onarılacak bir kural vardır


def bol(y: np.ndarray, ad: str) -> tuple[np.ndarray, np.ndarray]:
    """Panelin cümlelerini (öznitelik, sonuç) diye ayırır; sınıflar iki tarafta da vardır. Bölme panel adına göre sabittir."""
    r = np.random.default_rng(zlib.crc32(ad.encode()))
    a = np.concatenate([(i := r.permutation(np.where(y == c)[0]))[: min(YOKLAMA, len(i) // 2)] for c in (True, False)])
    return np.sort(a), np.setdiff1d(np.arange(len(y)), a)


def en_kotu(W: np.ndarray) -> np.ndarray:
    """En kötü anın tohum-dışı kestirimi: adımı öteki tohumların ortalama eğrisi seçer, değer bu tohumdan okunur (analysis/doz.py::peak_cv ile aynı kural)."""
    out = np.zeros(len(W))
    for a in range(len(W)):
        m = np.delete(W, a, 0).mean(0) if len(W) > 1 else W[0]
        out[a] = W[a, int(np.argmax(m >= m.max() - 1e-9))]
    return out


def satirlar(yol: Path) -> list[dict]:
    """Bir hücre kaydından öngörü satırları (tohum × grup). Provanın adımları ölçülmemişse ya da yol 160 adım değilse boş."""
    rec, Z = doz.load(yol)
    steps = [int(t) for t in rec.get("steps", [])]
    if not steps or steps[-1] != 160 or any(t not in steps for t in g.PROVA) or not (rec["panels"]["kardes"]["kind"] or [""])[0]:
        return []
    c = doz.Cell(rec, Z)
    isaret = c.direction
    ilk = np.arange(c.base["kardes"].shape[1]) == 0
    jd = o.ozet(c.base["kardes"], c.base["kardes"], c.y["kardes"], ilk, isaret)["j"]
    if jd < (EN_AZ_J if isaret < 0 else EN_AZ_J_ONAR):
        return []
    # Aynı cümleleri paylaşan gruplar aynı bölmeyi kullanır (kardeş ile havuz)
    I = {n: bol(c.y[n], f"{yol.stem}|{'kardes' if n == 'havuz' else n}") for n in c.panels}
    out = []
    for n in c.panels:
        if (rec["panels"][n]["kind"] or [""])[0] != "uye" or n == "korunan-istisna":
            continue
        uye, y, B = c.keep(n), c.y[n], c.base[n]
        if not uye.any() or (o.ozet(B, B, y, uye, isaret)["j"] < EN_AZ_J and isaret < 0):
            continue
        (a, b), (ka, _) = I[n], I["kardes"]
        once = o.ozet(B[b], B[b], y[b], uye, isaret)["yanlis"]
        yol_w = np.array([[o.ozet(c.Z[f"s{s}|t{t}|{n}"][b], B[b], y[b], uye, isaret)["yanlis"] - once for t in steps] for s in c.seeds])
        kotu = en_kotu(yol_w)
        for i, s in enumerate(c.seeds):
            pr = [(c.Z[f"s{s}|t{t}|{n}"][a], c.Z[f"s{s}|t{t}|kardes"][ka]) for t in g.PROVA]
            m = g.olc(B[a], y[a], uye, c.base["kardes"][ka], c.y["kardes"][ka], isaret, pr)
            out.append({"aile": doz.family(rec["model"]), "model": rec["model"].split("/")[-1], "kural": rec["task"], "bicim": rec.get("dokun") or rec["panels"]["kardes"]["pairs"][0], "yon": rec["yon"],
                        "tarif": "yalin", "grup": n, "tur": o.grup_turu(n, rec["task"]), "tohum": int(s), "hucre": f"{yol.parent.parent.name + '/' if yol.parent.name == 'plain' else ''}{yol.parent.name}/{yol.stem}",
                        "ham": m["ham"], "erken": m["erken"], "once": once, "son": yol_w[i, -1], "enkotu": kotu[i]})
    return out


def kur() -> g.Tablo:
    """Bütün kayıtlardan tablo; ``bilgi`` alanında her kaynak dosyanın özeti durur."""
    yollar = [p for k in KOKLER for p in sorted((ROOT / "results" / k).glob("*.json")) if p.with_suffix(".npz").exists() and not p.name.startswith(("doz_", "kilitli_", "_"))]
    with ProcessPoolExecutor(8) as ex:
        R = list(ex.map(satirlar, yollar))
    kullanilan = [p for p, r in zip(yollar, R) if r]
    L = [x for r in R for x in r]
    s = {k: np.array([x[k] for x in L]) for k in ("aile", "model", "kural", "bicim", "yon", "tarif", "grup", "tur", "hucre")}
    s |= {k: np.array([x[k] for x in L], dtype=np.float32) for k in ("ham", "erken", "once", "son", "enkotu")} | {"tohum": np.array([x["tohum"] for x in L], dtype=np.int16)}
    ozetler = {str(p.relative_to(ROOT)): hashlib.sha256(p.with_suffix(".npz").read_bytes()).hexdigest()[:16] for p in kullanilan}
    return g.Tablo(s, {"ne": "Öngörücünün tablosu: sonuna kadar izlenmiş düzeltmeler (analysis/k13_ongoru.py tablo)", "yazildi_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                       "prova": list(g.PROVA), "ham": list(g.HAM), "erken": list(g.ERKEN), "hucre": len(kullanilan), "kaynaklar": ozetler})


def ozet_satiri(t: g.Tablo) -> str:
    y = collections.Counter(zip(t.s["yon"].tolist(), t.s["hucre"].tolist()))
    n = collections.Counter(a for a, _ in y)
    return f"{len(t)} satır; " + "; ".join(f"{k}: {v} hücre, {len(set(t.s['aile'][t.s['yon'] == k].tolist()))} aile" for k, v in sorted(n.items()))


# ------------------------------------------------------------------ sınama ve tasarım kararları
def aile_araligi(d: np.ndarray, aile: np.ndarray, n: int = 5000) -> tuple[float, float, float]:
    """Aile ortalamalarının ortalaması ve aileler yeniden örneklenerek yüzde 95 aralığı."""
    m = np.array([d[aile == f].mean() for f in np.unique(aile)])
    b = m[np.random.default_rng(0).integers(0, len(m), (n, len(m)))].mean(1)
    return float(m.mean()), float(np.quantile(b, 0.025)), float(np.quantile(b, 0.975))


def oncelik(o_: g.Ongorucu) -> np.ndarray:
    """Her satır için, kendi ailesi dışındaki aynı tür grupların ortalaması."""
    return np.array([o_.oncelik(k, f) for k, f in zip(o_.tur, o_.aile)])


def sinama(t: g.Tablo) -> list[dict]:
    """Yön × hedef × düzey: aile dışarıda bırakılarak hata, taban çizgileri, kapsama, zarar uyarısı."""
    out = []
    for yon in ("ters", "onar"):
        for h in g.HEDEFLER:
            for d in g.DUZEYLER:
                p = t.ongorucu(d, h, yon)
                pr, e = oncelik(p), np.abs(p.disarida - p.y)
                ic = lambda A, U: float(np.mean([np.mean((p.y[i] >= A[i] - 1e-6) & (p.y[i] <= U[i] + 1e-6)) for i in [p.aile == f for f in np.unique(p.aile)]]))  # noqa: B023, E731
                yari = (p.aralik_disarida(0.80)[1] - p.aralik_disarida(0.80)[0]) / 2
                baska = np.array([":" in k for k in p.tur])
                k80 = np.array([np.quantile(p.oran[p.aile != f], 0.80) for f in p.aile])
                olas = np.array([g.Kestirim(0, 0, 0, 0, 0, z, k * s / 1.2816, 0).olasilik(5.0) for z, s, k in zip(p.disarida_kok, p.sd, k80)])
                zarar, isaret = (p.y >= 10) & baska, (olas >= 0.20) & baska
                out.append({"yon": yon, "hedef": h, "duzey": d, "satir": len(e), "aile": len(np.unique(p.aile)), "hata": float(e.mean()), "oncelik": float(np.abs(pr - p.y).mean()), "degismez": float(np.abs(p.y).mean()),
                            "hata_ayni": float(e[~baska].mean()), "hata_baska": float(e[baska].mean()), "oncelik_ayni": float(np.abs(pr - p.y)[~baska].mean()), "oncelik_baska": float(np.abs(pr - p.y)[baska].mean()),
                            "fark": aile_araligi(np.abs(pr - p.y) - e, p.aile), "iyi_aile": int(sum((np.abs(pr - p.y) - e)[p.aile == f].mean() > 0 for f in np.unique(p.aile))), "kapsama80": ic(*p.aralik_disarida(0.80)), "kapsama95": ic(*p.aralik_disarida(0.95)),
                            "yari_kucuk": float(np.median(yari[np.abs(p.disarida) < 3])), "yari_buyuk": float(np.median(yari[np.abs(p.disarida) > 20])) if (np.abs(p.disarida) > 20).any() else None,
                            "zarar_yakalanan": float((isaret & zarar).sum() / max(zarar.sum(), 1)), "yanlis_alarm": float((isaret & ~zarar).sum() / max((baska & ~zarar).sum(), 1)), "zarar_sayisi": int(zarar.sum())})
    return out


def tohum_payi(t: g.Tablo, n_aile: int = 18) -> list[dict]:
    """Kazancın (öncelik hatası − öngörü hatası) ne kadarı eğitim tohumundan geliyor? Tohum, hücre ve aile düzeyinde standart sapma; ``n_aile`` ailelik bir
    sınamada (aile başına iki hücre) yüzde 95 aralığın yarı genişliği, bir, iki ve üç tohumla."""
    from scipy import stats

    i, out = t.s["yon"] == "ters", []
    hucre, tohum = t.s["hucre"][i], t.s["tohum"][i]
    for d in g.DUZEYLER:
        p = t.ongorucu(d, "son", "ters")
        k = np.abs(oncelik(p) - p.y) - np.abs(p.disarida - p.y)
        H = {h: [k[(hucre == h) & (tohum == s)].mean() for s in np.unique(tohum[hucre == h])] for h in np.unique(hucre)}
        A = {f: [np.mean(H[h]) for h in np.unique(hucre[p.aile == f])] for f in np.unique(p.aile)}
        ss = lambda G: float(np.sqrt(np.mean([np.var(x, ddof=1) for x in G if len(x) > 1])))  # noqa: E731
        ts, hs, as_ = ss(H.values()), ss(A.values()), float(np.std([np.mean(x) for x in A.values()], ddof=1))
        out.append({"duzey": d, "tohum": ts, "hucre": hs, "aile": as_, "n_aile": n_aile, "yari": [float(stats.t.ppf(0.975, n_aile - 1) * np.sqrt((as_**2 + hs**2 / 2 + ts**2 / (2 * n)) / n_aile)) for n in (1, 2, 3)]})
    return out


def _cekirdekli(X: np.ndarray, tur: list[str], y: np.ndarray, aile: np.ndarray, once: np.ndarray, turlu: bool = True) -> np.ndarray:
    """Aynı süreç, başka özniteliklerle ya da tür bilgisi olmadan; aile-dışı öngörü (puan)."""
    k = g.kok(y)
    z = (k - k.mean()) / k.std()
    if turlu:
        K = g.cekirdek(X, tur, X, tur) if X.shape[1] else g.cekirdek(np.zeros((len(y), 1)), tur, np.zeros((len(y), 1)), tur)
    else:
        b = X / np.sqrt(X.shape[1])
        K = 2 * np.exp(-0.5 * np.maximum((b**2).sum(1)[:, None] + (b**2).sum(1)[None] - 2 * b @ b.T, 0)) + 0.3
    Ki = np.linalg.inv(K + g.GURULTU * np.eye(len(z)))
    a, p = Ki @ z, np.zeros(len(z))
    for f in np.unique(aile):
        i = np.where(aile == f)[0]
        p[i] = z[i] - np.linalg.solve(Ki[np.ix_(i, i)], a[i])
    return np.clip(g.kare(p * k.std() + k.mean()), -once, 100 - once)


def _kendi_ayarli(is_: tuple) -> tuple[np.ndarray, np.ndarray]:
    """Karmaşık sürüm: her özniteliğin ayrı ölçeği, eğitim kısmında marjinal olabilirlikle bulunur. Dönen: (dışarıdaki satırlar, öngörü)."""
    import torch

    torch.set_num_threads(1)
    X, tur, y, aile, tohum, f = is_
    tr = aile != f
    m, s = X[tr].mean(0), X[tr].std(0) + 1e-9
    A, k = torch.tensor((X - m) / s), g.kok(y)
    mu, sc = k[tr].mean(), k[tr].std()
    z = torch.tensor((k - mu) / sc)
    ayni = torch.tensor(np.array(tur)[:, None] == np.array(tur)[None], dtype=torch.float64)
    nf = X.shape[1]
    th = torch.cat([torch.full((nf,), float(np.log(2.5 * np.sqrt(nf)))), torch.tensor([0.0, 0.0, -1.0, -1.5])]).double().requires_grad_(True)
    alt = torch.tensor(np.where(tr & (tohum == tohum.min()))[0])  # hız için hücre başına tek tohum

    def K(i, j):
        b = torch.exp(-0.5 * (((A[i][:, None] - A[j][None]) / torch.exp(th[:nf])) ** 2).sum(-1))
        v = torch.exp(th[nf:])
        return v[0] * b + v[1] * b * ayni[i][:, j] + v[2] * ayni[i][:, j]

    e = torch.optim.LBFGS([th], lr=0.5, max_iter=50, history_size=8, line_search_fn="strong_wolfe")

    def kayip():
        e.zero_grad()
        L = torch.linalg.cholesky(K(alt, alt) + (torch.exp(th[-1]) + 1e-4) * torch.eye(len(alt), dtype=torch.float64))
        a = torch.cholesky_solve(z[alt][:, None], L)[:, 0]
        v = 0.5 * z[alt] @ a + torch.log(torch.diagonal(L)).sum() + ((th[:nf] - np.log(2.5 * np.sqrt(nf))) ** 2).sum() / 2 + (th[nf:] ** 2).sum() / 18
        v.backward()
        return v

    e.step(kayip)
    with torch.no_grad():
        i, j = torch.tensor(np.where(tr)[0]), torch.tensor(np.where(~tr)[0])
        p = K(j, i) @ torch.linalg.solve(K(i, i) + (torch.exp(th[-1]) + 1e-4) * torch.eye(len(i), dtype=torch.float64), z[i])
    return np.where(~tr)[0], g.kare(p.numpy() * sc + mu)


def secim(t: g.Tablo) -> list[dict]:
    """Yayılmayı ne belirliyor? Öngörücünün parçaları tek tek çıkarılır (ters yön, son)."""
    t = t.sec(t.s["yon"] == "ters")
    y, aile, once, tur = t.s["son"].astype(float), t.s["aile"], t.s["once"].astype(float), t.s["tur"].tolist()
    F, P = g.oznitelik(t.s["ham"]), g.oznitelik(t.s["ham"], t.s["erken"])
    o_ = t.ongorucu("sifir", "son")
    pr, kendi = oncelik(o_), np.array([":" not in k for k in tur])
    L = {"hiçbir şey değişmez": np.zeros(len(y)), "yalnız kuralın türü (öncelik)": pr, "yalnız grubun özgün durumu, tür yok": _cekirdekli(F, tur, y, aile, once, False), "tür + kırılganlık": _cekirdekli(F[:, [4, 5, 6, 7]], tur, y, aile, once),
         "tür + bugünkü yanlış oranı ve J": _cekirdekli(F[:, :4], tur, y, aile, once), "sıfır adım (hepsi)": o_.disarida, "prova, tür yok": _cekirdekli(P, tur, y, aile, once, False), "prova (hepsi)": t.ongorucu("prova", "son").disarida}
    with ProcessPoolExecutor(8) as ex:
        for ad, X in (("sıfır adım, kendi kendine ayarlanan sürüm", F), ("prova, kendi kendine ayarlanan sürüm", P)):
            q = np.zeros(len(y))
            for i, v in ex.map(_kendi_ayarli, [(X, tur, y, aile, t.s["tohum"], f) for f in np.unique(aile)]):
                q[i] = v
            L[ad] = np.clip(q, -once, 100 - once)
    return [{"ad": ad, "hata": float(np.abs(p - y).mean()), "ayni": float(np.abs(p - y)[kendi].mean()), "baska": float(np.abs(p - y)[~kendi].mean()), "fark": aile_araligi(np.abs(pr - y) - np.abs(p - y), aile)} for ad, p in L.items()]


v = lambda x, d=1, arti=False: "–" if x is None else (f"{x:+.{d}f}" if arti else f"{x:.{d}f}").replace(".", ",").replace("-", "−")  # noqa: E731
ar = lambda f: f"{v(f[0], 1, True)} [{v(f[1], 1, True)}; {v(f[2], 1, True)}]"  # noqa: E731


def md_sinama(S: list[dict], ozet_: str, T: list[dict]) -> str:
    ad = {"son": "sonda", "enkotu": "en kötü an", "sifir": "sıfır adım", "prova": "prova (20 adım)", "ters": "tersini öğretme", "onar": "onarım"}
    L = ["# K13: öngörücünün sınaması (geliştirme verisi; keşif)", "", "Betik: `analysis/k13_ongoru.py sina`. Her satırda, öngörülen modelin bütün ailesi öngörücüden çıkarılmıştır. Hata: ortalama mutlak hata, yanlış oranında puan. Öncelik: başka ailelerdeki aynı tür grupların ortalaması. Fark: öncelik hatası − öngörü hatası, aile kümeli yüzde 95 aralıkla. Hata sütunları bütün satırların (hücre × tohum × grup) ortalamasıdır; Fark'ta her aile eşit sayılır, bu yüzden sütunların farkına eşit değildir.", "", f"Tablo: {ozet_}.", "",
         "| Yön | Hedef | Bakılan | Hata | Aynı kural / başka kurallar | Öncelik | Değişmez | Fark | İyi olduğu aile | Yüzde 80 / 95 aralığın kapsaması | Yarı genişlik: küçük / büyük etki |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for s in S:
        L.append(f"| {ad[s['yon']]} | {ad[s['hedef']]} | {ad[s['duzey']]} | **{v(s['hata'])}** | {v(s['hata_ayni'])} / {v(s['hata_baska'])} | {v(s['oncelik'])} | {v(s['degismez'])} | {ar(s['fark'])} | {s['iyi_aile']}/{s['aile']} | {v(100 * s['kapsama80'], 0)} / {v(100 * s['kapsama95'], 0)} | {v(s['yari_kucuk'])} / {v(s['yari_buyuk'])} |")
    L += ["", "## Zarar uyarısı", "", "Aracın karar kuralı: başka bir kuralda sonda 5 puandan çok bozulma olasılığı en az yüzde 20 ise o kural korunur. Aşağıda, sonda en az 10 puan bozulan başka kural gruplarının kaçı yakalanıyor?", "", "| Bakılan | En az 10 puan bozulan grup | Yakalanan | Yanlış alarm |", "|---|---|---|---|"]
    L += [f"| {ad[s['duzey']]} | {s['zarar_sayisi']} | %{v(100 * s['zarar_yakalanan'], 0)} | %{v(100 * s['yanlis_alarm'], 0)} |" for s in S if s["yon"] == "ters" and s["hedef"] == "son"]
    L += ["", "## Kaç eğitim tohumu gerekir?", "", f"Kazancın (öncelik hatası − öngörü hatası) standart sapması, puan: aynı hücrenin tohumları, aynı ailenin hücreleri ve aileler arasında. Sağda, {T[0]['n_aile']} ailelik ve aile başına iki hücreli bir sınamada yüzde 95 aralığın beklenen yarı genişliği.", "",
          "| Bakılan | Tohumlar | Hücreler | Aileler | 1 tohumla | 2 tohumla | 3 tohumla |", "|---|---|---|---|---|---|---|"]
    L += [f"| {ad[x['duzey']]} | {v(x['tohum'])} | {v(x['hucre'])} | {v(x['aile'])} | " + " | ".join(v(y, 2) for y in x["yari"]) + " |" for x in T]
    L += ["", "Belirsizlik ailelerden gelir; tohum eklemek aralığı neredeyse hiç daraltmaz."]
    return "\n".join(L) + "\n"


def md_secim(S: list[dict]) -> str:
    L = ["# K13: yayılmayı ne belirliyor? Öngörücünün parçaları tek tek", "", "Betik: `analysis/k13_ongoru.py secim`. Tersini öğreten düzeltmelerde, sondaki yanlış oranı değişimi; her model ailesi sırayla dışarıda. Hata puan; fark önceliğe göre, aile kümeli yüzde 95 aralıkla.", "",
         "| Bakılan bilgi | Hata | Aynı kural | Başka kurallar | Önceliğe göre kazanç |", "|---|---|---|---|---|"]
    L += [f"| {s['ad']} | **{v(s['hata'])}** | {v(s['ayni'])} | {v(s['baska'])} | {ar(s['fark'])} |" for s in S]
    L += ["", "*Kırılganlık:* grubun puanları, kendi sınıf ayrımının yarısı ya da tamamı kadar itilse kaç cümle yanlışa dönerdi; yalnız özgün modelden hesaplanır. *Kendi kendine ayarlanan sürüm:* aynı süreç, her özniteliğin ölçeğini eğitim verisinden bulur; yeni ailelerde daha iyi çıkmadığı için sade olanı seçtim."]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("is_", metavar="iş", choices=["tablo", "sina", "secim"])
    ap.add_argument("--yaz", action="store_true", help="tablo: aracın tablosunu yeniler; sina, secim: sonucu --out klasörüne yazar")
    ap.add_argument("--out", type=Path, default=ROOT / "results/dev/k13_forecast")
    a = ap.parse_args(argv)
    if a.is_ == "tablo":
        t = kur()
        print(ozet_satiri(t))
        if a.yaz:
            t.yaz()
            print(f"yazıldı: {g.TABLO.relative_to(ROOT)} ({g.TABLO.stat().st_size / 1e6:.1f} MB)")
        return
    t = g.Tablo.oku()  # sınama ve seçim, aracın kullandığı tablonun kendisiyle yapılır
    S = sinama(t) if a.is_ == "sina" else secim(t)
    T = tohum_payi(t) if a.is_ == "sina" else []
    m = md_sinama(S, ozet_satiri(t), T) if a.is_ == "sina" else md_secim(S)
    print(m)
    if a.yaz:
        a.out.mkdir(parents=True, exist_ok=True)
        (a.out / f"{a.is_}.json").write_text(json.dumps(S, ensure_ascii=False, indent=1), encoding="utf-8")
        (a.out / f"{a.is_}.md").write_text(m, encoding="utf-8")
        if T:
            (a.out / "tohum.json").write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
