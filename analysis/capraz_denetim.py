"""Çapraz denetim: silinme anı öngörüleri ve gerçekleşenler, ham kayıtlardan BAĞIMSIZ bir kodla yeniden hesaplanır ve çözümlemenin yazdığı sayılarla karşılaştırılır.

  python analysis/capraz_denetim.py <klasör> [<klasör> …]            →  <ilk klasör>/capraz_denetim.json, capraz_denetim.md
  python analysis/capraz_denetim.py kilitli <geliştirme> <sınama>     →  <sınama>/capraz_denetim.json, capraz_denetim.md  (iki klasör + kilitli sınamanın hata ölçüleri)

Neden: bütün başlık sayıları tek bir çözümleme betiğinden (``analysis/doz.py``) geçiyor. Oradaki bir toplama hatası (yanlış grup, yanlış tohum, yanlış ara değer)
her tabloya aynı anda sızar ve hiçbir tablo diğerini yalanlamaz. Bu betik ``doz.py`` içinden HİÇBİR ŞEY kullanmaz; tanımları K7 notundaki (bölüm 2 ve 3) hâliyle
baştan uygular:

  doz           dokunulan biçimin (kardeş panelinin ilk çifti) sınıf ayrımındaki değişim, kendi özgün ayrımına oranla, düzeltme yönünde
  silinme anı   dozun ilk kez 1'i aştığı yer; komşu iki ölçümün öğe öğe ara değeri (özgün model 0. ölçümdür)
  yanlış oranı  puanı 0'ın yanlış tarafında kalan öğelerin oranı; grup = dokunulan biçim dışındaki çiftlerin ortalaması
  pay           çiftin aldığı doz / dokunulan biçimin aldığı doz
  öngörü        okunan pay doz 1'e taşınır; her sınıfın ortalaması orta noktaya o oranda yaklaştırılır (sınıf içi dağılım sabit)

Karşılaştırılan: çözümlemenin ``doz_beceri.json`` dosyasındaki grup satırları (``forecast_rows``): özgün yanlış oranı, öngörülen ve gerçekleşen değişim (silinme anı),
sondaki değişim. Ayrıca bu satırlardan ortalama mutlak hata yeniden hesaplanır. Hiçbir sayı yuvarlanmadan karşılaştırılır; izin verilen fark 1e-9'dur.

Yolun durakları da (``path_check``) aynı biçimde yeniden hesaplanır: grup başına silinme anı, en kötü an (tohum-dışı kestirim ve tohum içi en büyük değer), hedef anı ve
sondaki artış (``landmarks``); bunlardan grup türüne göre ortalamalar ve sayımlar (``dynamics.by_kind``: kaç grup yolda en az 10 puan bozuldu, kaçı sonda toparlandı).

  hedef anı     dokunulan biçimde J ≤ −0,9 olan ilk ölçüm adımı (J: özgün modelin iki sınıf ortalamasının orta noktası eşik alınarak)
  en kötü an    tohum-dışı kestirim: adım, diğer tohumların ortalama eğrisinin tepesidir; değer o tohumdan okunur (tek tohumda: o tohumun en büyük değeri)

İkinci birim de yeniden hesaplanır: J kaybı = (özgün J − o andaki J) / özgün J (grubun J'si: üye çiftlerin J ortalaması; eşik özgün modelin orta noktası), aynı duraklarda.

Klasörde ``k9_tablo.json`` varsa (dört göz çözümlemesi: ``analysis/k9_tablo.py``) gözlerin ortalamaları ve gözler arasındaki farklar da (``quad_check``) bu betiğin kendi
duraklarından ve kendi sınıflamasından yeniden kurulur: göz başına grup, hücre ve bozulan grup sayısı, üç durakta ortalama; karşılaştırma başına hücre ve grup sayıları,
üç durakta fark ve hücre sayımları; iki birimde. Aralıklar (özyükleme) kapsam dışıdır.

``kilitli`` biçiminde, kilitli sınamanın hata ölçüleri de (öngörü, "değişmez" ve öncelik: aynı tür grubun geliştirme hücrelerindeki ortalaması) bu betiğin kendi
satırlarından yeniden kurulur ve ``kilitli_sinama.json`` ile karşılaştırılır; kilit kilit döküm varsa her kilit için ayrıca. Belirsizlik aralıkları (özyükleme),
uyarı tabloları, sondaki/en kötü andaki öngörüler ve sıradan metin ölçümü bu denetimin kapsamında DEĞİLDİR.
"""
from __future__ import annotations

import contextlib
import json
import sys
from pathlib import Path

import numpy as np

SOURCES = {"lora1@0.5": ("lora1", 0.5), "prova@0.75": ("prova", 0.75)}  # öngörü kaynağı → (eğri, payın okunduğu doz)
RULE_KIND = {"tr_harmony": "uyum", "hu_harmony": "uyum", "fi_harmony": "uyum", "en_number": "sayı", "es_gender": "cinsiyet", "es_number": "sayı", "en_sentiment": "duygu"}  # kuralın türü
RULE_LANGUAGE = {"tr_harmony": "tr", "hu_harmony": "hu", "fi_harmony": "fi", "en_number": "en", "es_gender": "es", "es_number": "es", "en_sentiment": "en"}  # kuralın dili
FULL_SEEDS = 3  # önceliğe yalnız yolu bu kadar tohumda bitmiş geliştirme hücreleri girer
NEAR, MIN_J, REHEARSAL_MAX, TOL = 0.03, 0.5, 16, 1e-9  # tanımların sabitleri (K7 notu; çözümlemeyle aynı olmalı, ama oradan okunmaz)
FIELDS = ("wrong_base", "f_wrong", "erase_wrong", "end_wrong")
GOAL_J, SMALL, DAMAGED, TIE = -0.9, 3.0, 10.0, 1e-9  # hedef (dokunulan biçimde J); "değişti" ve "bozuldu" eşikleri (puan); tepe eşitliği payı
PATH_FIELDS = ("base", "at_erase", "at_peak", "at_peak_max", "at_goal", "at_end")
KIND_FIELDS = ("n", "base", "at_erase", "at_peak", "at_peak_max", "at_goal", "at_end", "damaged", "transient", "halved", "recovery_ratio")
J_FIELDS = ("j_base", "jloss_erase", "jloss_peak", "jloss_goal", "jloss_end")  # ikinci birim: J kaybı (0 = değişmedi, 1 = kural yok, 2 = tam ters); grup başına ve tür özetinde
# Dört göz (K9 notu bölüm 3): uydurma kelimeli grup türü → gerçek kelimeli karşılığı; karşılaştırmalar (bölüm 5): ad → (birinci göz, ikinci göz, ikinci gözden yalnız birinciyle aynı diğer dildeki kurallar mı)
QUADS = {"kardes": "gercek", "dil:benzer": "dil-gercek:benzer", "ayni-dil:ilgisiz": "ayni-dil-gercek:ilgisiz", "dil:ilgisiz": "dil-gercek:ilgisiz"}
GAPS = {"tür": ("dil:benzer", "dil:ilgisiz", False), "tür-içi": ("dil:benzer", "dil:ilgisiz", True), "dil": ("ayni-dil:ilgisiz", "dil:ilgisiz", False), "tür-dil": ("dil:benzer", "ayni-dil:ilgisiz", False)}
WRONG_STOPS, J_STOPS = ("at_erase", "at_peak", "at_end"), ("jloss_erase", "jloss_peak", "jloss_end")


def gap(S: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Çift başına sınıf ayrımı: iki sınıfın puan ortalamaları arasındaki fark."""
    return S[y].mean(axis=0) - S[~y].mean(axis=0)


def wrong_pct(S: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Çift başına yanlış yüzdesi: puan 0'ın yanlış tarafında."""
    return 100.0 * ((S > 0) != y[:, None]).mean(axis=0)


def youden(S: np.ndarray, y: np.ndarray, base: np.ndarray) -> np.ndarray:
    """Çift başına J: özgün modelin iki sınıf ortalamasının orta noktası eşik alınır."""
    tau = (base[y].mean(axis=0) + base[~y].mean(axis=0)) / 2
    above = S > tau
    return above[y].mean(axis=0) - above[~y].mean(axis=0)


class Raw:
    """Bir hücrenin ham kaydı; yalnız dosya biçimini bilir."""

    def __init__(self, rec: dict, Z: dict[str, np.ndarray]):
        self.rec, self.Z = rec, Z
        self.names = list(rec["panels"])
        self.y = {n: np.asarray(rec["panels"][n]["y"], dtype=bool) for n in self.names}
        self.sign = float(rec["direction"])
        self.base = self.snapshot("base")
        self.gap0 = float(gap(self.base["kardes"], self.y["kardes"])[0])
        self.last = rec["steps"][-1]
        self.path_seeds = [sd for sd in sorted(rec["seeds"], key=int) if f"s{sd}|t{self.last}|kardes" in Z]

    def snapshot(self, prefix: str) -> dict[str, np.ndarray] | None:
        return {n: self.Z[f"{prefix}|{n}"] for n in self.names} if f"{prefix}|kardes" in self.Z else None

    def dose(self, snap: dict[str, np.ndarray]) -> float:
        return self.sign * (float(gap(snap["kardes"], self.y["kardes"])[0]) - self.gap0) / abs(self.gap0)

    def members(self) -> dict[str, np.ndarray]:
        """Üye gruplar ve tutulacak çiftler: dokunulan biçim (kardeş panelinin ilk çifti) dışarıda; kuralla ilgisiz çiftlerin panelleri girmez."""
        out = {}
        for n in self.names:
            keep = np.ones(self.base[n].shape[1], dtype=bool)
            if n == "kardes":
                keep[0] = False
            if keep.any() and self.rec["panels"][n]["kind"][0] == "uye":
                out[n] = keep
        return out

    def knows(self, n: str, keep: np.ndarray) -> bool:
        """Özgün model bu grubun kuralını biliyor mu (ortalama J ≥ 0,5)?"""
        return float(youden(self.base[n], self.y[n], self.base[n])[keep].mean()) >= MIN_J

    def touched_known(self) -> bool:
        return float(youden(self.base["kardes"], self.y["kardes"], self.base["kardes"])[0]) >= MIN_J

    def at(self, snaps: list[dict[str, np.ndarray]], target: float) -> dict[str, np.ndarray] | None:
        """Ölçüm dizisinde (özgün model başta) dozun ``target`` değerini ilk aştığı yerdeki durum: komşu iki ölçümün ara değeri."""
        d = [self.dose(s) for s in snaps]
        for i in range(1, len(snaps)):
            if d[i - 1] < target <= d[i]:
                w = (target - d[i - 1]) / (d[i] - d[i - 1])
                return {n: (1 - w) * snaps[i - 1][n] + w * snaps[i][n] for n in self.names}
        top = int(np.argmax(d))
        if len(snaps) > 1 and d[top] < target <= d[top] * (1 + NEAR):  # eğrinin tepesi hedefin hemen altında kaldıysa o nokta hedef sayılır
            return snaps[top]
        return None

    def path(self, sd: str) -> list[dict[str, np.ndarray]]:
        return [self.base] + [s for t in self.rec["steps"] if (s := self.snapshot(f"s{sd}|t{t}")) is not None]

    def preview(self, sd: str) -> list[dict[str, np.ndarray]] | None:
        """Tek adımlık ön izlemenin ölçüm dizisi (uyarlayıcının ölçeği büyütülerek ulaşılan dozlar); kayıtta yoksa None."""
        pts = (self.rec["seeds"][sd].get("lora_rays") or {}).get("1", {}).get("points")
        if not pts:
            return None
        return [self.base] + [s for i, p in enumerate(pts) if p["reached"] and (s := self.snapshot(f"lora1|s{sd}|{i}")) is not None]

    def rehearsal(self, sd: str) -> list[dict[str, np.ndarray]] | None:
        """Kısa provanın ölçüm dizisi: öngörü evresinde ayrıca kaydedildiyse o, yoksa yolun ilk adımları (en çok 16. adıma kadar)."""
        own = sorted(int(k.split("|")[2][1:]) for k in self.Z if k.startswith(f"prova|s{sd}|t") and k.endswith("|kardes"))
        if own:
            return [self.base] + [self.snapshot(f"prova|s{sd}|t{t}") for t in own]
        if sd in self.path_seeds:
            return [self.base] + [s for t in self.rec["steps"] if int(t) <= REHEARSAL_MAX and (s := self.snapshot(f"s{sd}|t{t}")) is not None]
        return None

    def forecast(self, snaps: list[dict[str, np.ndarray]] | None, read_at: float) -> dict[str, float] | None:
        """Grup başına silinme anında öngörülen yanlış yüzdesi: pay ``read_at`` dozunda okunur, doz 1'e taşınır, grubun özgün puanlarına uygulanır."""
        snap = self.at(snaps, read_at) if snaps else None
        if snap is None:
            return None
        out = {}
        for n, keep in self.members().items():
            g0 = gap(self.base[n], self.y[n])
            share = (self.sign * (gap(snap[n], self.y[n]) - g0) / np.abs(g0) / read_at)[keep]
            pull = np.minimum(-self.sign * share, 1.0)  # ters öğretmede sınıflar orta noktaya pay kadar yaklaşır (en çok tam üst üste)
            B = self.base[n][:, keep]
            mu1, mu0 = B[self.y[n]].mean(axis=0), B[~self.y[n]].mean(axis=0)
            mid = (mu1 + mu0) / 2
            moved = np.where(self.y[n][:, None], B - pull * (mu1 - mid), B - pull * (mu0 - mid))
            out[n] = float(wrong_pct(moved, self.y[n]).mean())
        return out

    def group_wrong(self, snap: dict[str, np.ndarray]) -> dict[str, float]:
        return {n: float(wrong_pct(snap[n], self.y[n])[keep].mean()) for n, keep in self.members().items()}

    def group_j(self, snap: dict[str, np.ndarray]) -> dict[str, float]:
        """Grup başına J: üye çiftlerin (dokunulan biçim dışındakilerin) J ortalaması; eşik özgün modelin iki sınıf ortalamasının orta noktası."""
        return {n: float(youden(snap[n], self.y[n], self.base[n])[keep].mean()) for n, keep in self.members().items()}


def kind_of(panel: str, task: str) -> str:
    """Grubun türü: aynı kuralın biçimleri (kardes, havuz, gercek) ya da başka bir kural; kuralın türü aynıysa 'benzer', değilse 'ilgisiz'.

    Başka kural düzeltilen kuralla aynı dildeyse önek 'ayni-dil', başka dildeyse 'dil' (ör. İspanyolca sayı uyumu düzeltilirken İspanyolca cinsiyet uyumu: 'ayni-dil:ilgisiz')."""
    head, _, other = panel.partition(":")
    if not other:
        return head
    lang_a, lang_b = RULE_LANGUAGE.get(other), RULE_LANGUAGE.get(task)
    prefix = "ayni-dil" if lang_a is not None and lang_a == lang_b else "dil"
    name = prefix if head == "dil" else f"{prefix}-{head}"  # dil | dil-gercek | dil-denetim (ya da ayni-dil…)
    return name + (":benzer" if RULE_KIND.get(other) == RULE_KIND.get(task) else ":ilgisiz")


def unfinished(rec: dict, Z: dict[str, np.ndarray]) -> bool:
    """Yolu başlamış ama istenen tohumların hepsinde bitmemiş hücre (çözümleme de bunları almaz)."""
    want = {str(x) for st in rec.get("stages") or [] for x in st.get("seeds") or []}
    have = {sd for sd in rec["seeds"] if f"s{sd}|t{rec['steps'][-1]}|kardes" in Z}
    return bool(have) and bool(want - have)


def recompute(rec: dict, Z: dict[str, np.ndarray], source: str) -> dict[str, dict[str, float]]:
    """Bir hücre ve bir öngörü kaynağı için grup başına: özgün yanlış yüzdesi, öngörülen ve gerçekleşen değişim (silinme anı), sondaki değişim (puan)."""
    c = Raw(rec, Z)
    curve, read_at = SOURCES[source]
    if rec["yon"] != "ters" or not c.path_seeds or not c.touched_known():
        return {}
    every = sorted(rec["seeds"], key=int)
    fseeds = [sd for sd in every if (c.rec["seeds"][sd].get("lora_rays"))] if curve == "lora1" else [sd for sd in every if c.rehearsal(sd) is not None]
    per = [c.forecast(c.preview(sd) if curve == "lora1" else c.rehearsal(sd), read_at) for sd in fseeds]
    if not per or any(p is None for p in per):  # öngörü bütün tohumlarda okunamadıysa hücre bu kaynağın tablosuna girmez
        return {}
    erased = {sd: c.at(c.path(sd), 1.0) for sd in c.path_seeds}
    erased = {sd: s for sd, s in erased.items() if s is not None}
    if not erased:
        return {}
    base = c.group_wrong(c.base)
    at_erase = {sd: c.group_wrong(s) for sd, s in erased.items()}
    at_end = {sd: c.group_wrong(c.snapshot(f"s{sd}|t{c.last}")) for sd in c.path_seeds}
    out = {}
    for n, keep in c.members().items():
        if not c.knows(n, keep):
            continue
        out[n] = {"wrong_base": base[n], "f_wrong": float(np.mean([p[n] for p in per])) - base[n],
                  "erase_wrong": float(np.mean([v[n] for v in at_erase.values()])) - base[n], "end_wrong": float(np.mean([v[n] for v in at_end.values()])) - base[n],
                  "kind": kind_of(n, rec["task"]), "n_seeds": len(c.path_seeds)}
    return out


def landmarks_of(rec: dict, Z: dict[str, np.ndarray], chosen: dict | None = None) -> dict:
    """Bir ters öğretme hücresinin üye gruplarında yolun durakları: yanlış oranındaki artış (puan), tohumların ortalaması.

    Diğer tohumların ortalama eğrisinde tepe birden çok adımda aynıysa (fark ≤ 1e-9) adım seçimi tanımca belirsizdir (yuvarlama belirler): ``chosen`` verilmişse
    (çözümlemenin seçtiği adımlar: {tohum: {grup: adım}}) ve o adım tepelerden biriyse o kullanılır, değilse en erken tepe. Belirsiz seçimler sayılır (``ties``);
    bunlardan çözümlemenin adımı en erken tepeden FARKLI olduğu için ipucunun gerçekten kullanıldığı seçimler ayrıca sayılır (``tie_hints``).
    Aynı duraklarda J kaybı da verilir: (özgün J − o andaki J) / özgün J, tohum tohum hesaplanıp ortalanır. En kötü anda J, yanlış oranına göre seçilen adımdan okunur
    (tohum-dışı kestirimde diğer tohumların seçtiği adım; tek tohumda o tohumun yanlış oranının ilk kez en büyük olduğu adım). Özgün J sıfırsa oran tanımsızdır (None).
    Dönen: {"groups": {grup: değerler}, "ties", "tie_hints", "touched_known": özgün model dokunulan biçimde kuralı biliyor mu}; yolu olmayan ya da ters öğretme olmayan hücrede boş.
    """
    c = Raw(rec, Z)
    if rec["yon"] != "ters" or not c.path_seeds:
        return {}
    base, j0 = c.group_wrong(c.base), c.group_j(c.base)
    snaps = {sd: {int(t): s for t in rec["steps"] if (s := c.snapshot(f"s{sd}|t{t}")) is not None} for sd in c.path_seeds}  # tohum → ölçüm adımı → ham puanlar
    series = {sd: {t: c.group_wrong(s) for t, s in v.items()} for sd, v in snaps.items()}  # tohum → ölçüm adımı → grup → yanlış %
    jseries = {sd: {t: c.group_j(s) for t, s in v.items()} for sd, v in snaps.items()}  # tohum → ölçüm adımı → grup → J
    at_one = {sd: s for sd in c.path_seeds if (s := c.at(c.path(sd), 1.0)) is not None}  # silinme anı: komşu iki ölçümün ara değeri
    erased, jerased = {sd: c.group_wrong(s) for sd, s in at_one.items()}, {sd: c.group_j(s) for sd, s in at_one.items()}
    reached, jreached = {}, {}
    for sd in c.path_seeds:
        for t, s in snaps[sd].items():
            if float(youden(s["kardes"], c.y["kardes"], c.base["kardes"])[0]) <= GOAL_J:
                reached[sd], jreached[sd] = series[sd][t], jseries[sd][t]
                break
    mean = lambda v: float(np.mean(v))
    out, ties, hinted = {}, 0, 0
    for n, keep in c.members().items():
        own_top, off_seed, own_top_j, off_seed_j = [], [], [], []
        for sd in c.path_seeds:
            own = series[sd]
            own_top.append(max(v[n] for v in own.values()))
            own_top_j.append(jseries[sd][next(t for t, v in own.items() if v[n] == own_top[-1])][n])  # o tohumun yanlış oranının ilk kez en büyük olduğu adımdaki J
            rest = [series[x] for x in c.path_seeds if x != sd]
            common = [t for t in own if all(t in r for r in rest)]
            if not rest or not common:
                continue
            pooled = [mean([r[t][n] for r in rest]) for t in common]
            peaks = [t for t, v in zip(common, pooled) if v >= max(pooled) - TIE]
            pick = peaks[0]
            if len(peaks) > 1:
                ties += 1
                hint = ((chosen or {}).get(sd) or {}).get(n)
                if hint in peaks and hint != pick:
                    pick, hinted = hint, hinted + 1
            off_seed.append(own[pick][n])
            off_seed_j.append(jseries[sd][pick][n])
        loss = lambda js, b=j0[n]: mean([(b - j) / b for j in js]) if js and b else None  # J kaybı: tohum tohum oran, sonra ortalama
        out[n] = {"kind": kind_of(n, rec["task"]), "known": c.knows(n, keep), "base": base[n],
                  "at_erase": mean([v[n] for v in erased.values()]) - base[n] if erased else None,
                  "at_peak": mean(off_seed or own_top) - base[n], "at_peak_max": mean(own_top) - base[n],
                  "at_goal": mean([v[n] for v in reached.values()]) - base[n] if reached else None,
                  "at_end": mean([series[sd][int(c.last)][n] for sd in c.path_seeds]) - base[n],
                  "j_base": j0[n], "jloss_erase": loss([v[n] for v in jerased.values()]), "jloss_peak": loss(off_seed_j or own_top_j),
                  "jloss_goal": loss([v[n] for v in jreached.values()]), "jloss_end": loss([jseries[sd][int(c.last)][n] for sd in c.path_seeds])}
    return {"groups": out, "ties": ties, "tie_hints": hinted, "touched_known": c.touched_known()}


EDGE = 0.0  # eşik kıyaslarındaki pay. Olağan hesapta 0; ``edge(+TIE)`` "eşitlik dahil", ``edge(-TIE)`` "eşitlik hariç" yeniden hesap içindir
COUNT_FIELDS = ("damaged", "transient", "halved", "peak_at_least_small", "peak_at_least_big", "peak_reversed", "peak_positive", "peak_negative")  # eşiğe göre sayımlar


@contextlib.contextmanager
def edge(e: float):
    """Eşik kıyaslarını geçici olarak ``e`` payıyla yapar. Bir sayım, iki ayrı kodda yalnız kayan nokta eşitliği yüzünden ayrışabilir (ör. son, en kötü anın tam yarısı;
    27 Aralık provasında görüldü): o zaman sayım iki uçta ("eşitlik dahil", "eşitlik hariç") yeniden hesaplanır ve çözümlemenin değeri bu ikisinin arasındaysa fark sayılmaz."""
    global EDGE
    old, EDGE = EDGE, e
    try:
        yield
    finally:
        EDGE = old


def ge(x: float, t: float) -> bool:
    """``x ≥ t``; eşikteki yuvarlama farkı kadar pay bırakır."""
    return x >= t - EDGE


def le(x: float, t: float) -> bool:
    """``x ≤ t``; eşikteki yuvarlama farkı kadar pay bırakır."""
    return x <= t + EDGE


def lt(x: float, t: float) -> bool:
    """``x < t``; eşikteki değer de sayılır (yuvarlama payıyla)."""
    return x < t + EDGE


def gt(x: float, t: float) -> bool:
    """``x > t``; eşikteki değer de sayılır (yuvarlama payıyla)."""
    return x > t - EDGE


def between(b, lo, hi) -> bool:
    """Çözümlemenin sayımı, bu betiğin iki uçtaki sayımının arasında mı?"""
    return b is not None and lo is not None and hi is not None and min(lo, hi) <= b <= max(lo, hi)


def differs(a, b) -> bool:
    """İki değer farklı mı? İkisi de yoksa aynıdır; biri yoksa farklıdır; sayılarda izin verilen fark TOL."""
    if a is None or b is None:
        return (a is None) != (b is None)
    return abs(a - b) > TOL


def kind_summary(rows: list[dict]) -> dict:
    """Bir grup türünün özeti: durak ortalamaları; en kötü anda en az 10 puan bozulan grup sayısı; onlardan sonda 3 puanın altına inen ve yarıya inenler; ortalama toparlanma oranı."""
    avg = lambda key: float(np.mean(v)) if (v := [r[key] for r in rows if r[key] is not None]) else None
    hit = [r for r in rows if ge(r["at_peak"], DAMAGED)]
    return {"n": len(rows)} | {key: avg(key) for key in PATH_FIELDS} | {
        "damaged": len(hit), "transient": sum(lt(r["at_end"], SMALL) for r in hit), "halved": sum(le(r["at_end"], r["at_peak"] / 2) for r in hit),
        "recovery_ratio": float(np.mean([1 - r["at_end"] / r["at_peak"] for r in hit])) if hit else None} | {key: avg(key) for key in J_FIELDS}


def cell_files(root: Path) -> list[Path]:
    """Klasördeki hücre kayıtları: yanında ham puan dosyası olan, özet olmayan JSON dosyaları."""
    return sorted(p for p in root.glob("*_*.json") if not p.name.startswith(("doz_", "kilitli_", "kilit_", "tarif_", "capraz_", "onarim_", "_", ".")) and p.with_suffix(".npz").exists())


def own_landmarks(root: Path) -> tuple[dict, dict]:
    """Klasördeki bitmiş hücrelerin durakları (bu betiğin hesabı) ve çözümlemenin en kötü an için seçtiği adımlar (yalnız tepe eşitliğinde ipucu olarak kullanılır)."""
    S = root / "doz_ozet.json"
    tables = json.loads(S.read_text()) if S.is_file() else []
    picked = {(t["model"], t["task"], t.get("dokun")): {sd: {n: g["step"] for n, g in v["groups"].items()} for sd, v in (t.get("peak_cv") or {}).items() if v} for t in tables}
    mine = {}
    for p in cell_files(root):
        rec = json.loads(p.read_text())
        Z = {k: v.astype(float) for k, v in np.load(p.with_suffix(".npz")).items()}
        if unfinished(rec, Z):
            continue
        key = (rec["model"].split("/")[-1], rec["task"], rec.get("dokun"))
        got = landmarks_of(rec, Z, picked.get(key))
        if got:
            mine[key] = got
    return mine, picked


def family_of(model: str) -> str:
    """Model ailesi: aynı modelin boyları tek ailedir (gpt2'nin boyları; Qwen3, Qwen2.5, SmolLM2 ve turkish-gpt2 ile başlayanlar); geri kalan her model kendi ailesidir."""
    name = model.split("/")[-1]
    if name in {"gpt2", "gpt2-medium", "gpt2-large", "gpt2-xl"}:
        return "gpt2"
    return next((head for head in ("Qwen3", "SmolLM2", "turkish-gpt2", "Qwen2.5") if name.startswith(head)), name)


def member_rows(mine: dict) -> list[dict]:
    """Tür özetlerine ve dört göze giren grup satırları: özgün model hem dokunulan biçimde hem o grupta kuralı biliyor (J ≥ 0,5) ve silinme anına varılmış."""
    return [g | {"cell": "|".join(map(str, key)), "family": family_of(key[0]), "task": key[1], "rule": n.partition(":")[2] or key[1]} for key, m in mine.items() if m["touched_known"]
            for n, g in m["groups"].items() if g["known"] and g["at_erase"] is not None]


def path_check(root: Path, own: tuple[dict, dict] | None = None) -> dict:
    """Yolun durakları ve tür özetleri bu betikle yeniden hesaplanır; çözümlemenin ``landmarks`` ve ``dynamics.by_kind`` sayılarıyla karşılaştırılır.

    Tür özetine giren gruplar: özgün model hem dokunulan biçimde hem o grupta kuralı biliyor (J ≥ 0,5) ve silinme anına varılmış.
    J kaybı alanları (``J_FIELDS``) ayrı sayılır (``j_numbers``, ``j_different``; tür özetinde ``kind_j_numbers``, ``kind_j_different``): yanlış oranı birimindeki sayım eskisiyle aynı kalır.
    Çözümlemenin eski bir çıktısında J alanı hiç yoksa (grup satırında anahtar yok) o alan karşılaştırılmaz.
    """
    B = json.loads((root / "doz_beceri.json").read_text())
    mine, picked = own or own_landmarks(root)
    theirs = {(r["model"], r["task"], r.get("dokun")): r["groups"] for r in B.get("landmarks") or []}
    ties, hinted = sum(m["ties"] for m in mine.values()), sum(m["tie_hints"] for m in mine.values())
    name = lambda key, n: f"{key[0]}|{key[1]}|{key[2]} · {n}"
    A = {(key, n) for key, m in mine.items() for n in m["groups"]}
    T = {(key, n) for key, g in theirs.items() for n, v in g.items() if v.get("at_end") is not None}  # yolu olmayan hücrenin boş satırları sayılmaz
    both = sorted(A & T)
    pairs = [(key, n, f, mine[key]["groups"][n][f], theirs[key][n][f]) for key, n in both for f in PATH_FIELDS]
    jpairs = [(key, n, f, mine[key]["groups"][n][f], theirs[key][n][f]) for key, n in both for f in J_FIELDS if f in theirs[key][n]]
    wrong = lambda ps: [{"cell": "|".join(map(str, key)), "panel": n, "field": f, "recomputed": a, "analysis": b} for key, n, f, a, b in ps if differs(a, b)]
    bad, jbad = wrong(pairs), wrong(jpairs)
    far = lambda ps: max([abs(a - b) for _, _, _, a, b in ps if a is not None and b is not None], default=0.0)
    rows = member_rows(mine)
    summarize = lambda: {k: kind_summary([r for r in rows if r["kind"] == k]) for k in sorted({r["kind"] for r in rows})}
    K = summarize()
    with edge(-TIE):
        Klo = summarize()
    with edge(TIE):
        Khi = summarize()
    Kt = (B.get("dynamics") or {}).get("by_kind") or {}
    kinds, tied = {}, []
    for k in sorted(set(K) | set(Kt)):
        a, b = K.get(k) or {}, Kt.get(k) or {}
        d = [f for f in KIND_FIELDS if differs(a.get(f), b.get(f))]
        lo, hi = Klo.get(k) or {}, Khi.get(k) or {}
        ok_tie = [f for f in d if (f in COUNT_FIELDS and between(b.get(f), lo.get(f), hi.get(f))) or (f == "recovery_ratio" and (not differs(b.get(f), lo.get(f)) or not differs(b.get(f), hi.get(f))))]
        tied += [f"{k} · {f}" for f in ok_tie]  # yalnız kayan nokta eşitliğiyle açıklanan farklar: sayılmaz, ama adlarıyla yazılır
        d = [f for f in d if f not in ok_tie]
        g = [abs(a[f] - b[f]) for f in KIND_FIELDS if a.get(f) is not None and b.get(f) is not None and f not in ok_tie]
        jf = [f for f in J_FIELDS if f in b]
        kinds[k] = {"n": a.get("n"), "n_analysis": b.get("n"), "numbers": len(KIND_FIELDS), "different": d, "max_abs_diff": max(g, default=0.0),
                    "j_numbers": len(jf), "j_different": [f for f in jf if differs(a.get(f), b.get(f))], "j_max_abs_diff": max([abs(a[f] - b[f]) for f in jf if a.get(f) is not None and b.get(f) is not None], default=0.0)}
    out = {"root": str(root), "cells": len({key for key, _ in both}), "groups": len(both), "numbers": len(pairs), "different": len(bad), "max_abs_diff": far(pairs), "examples": bad[:5],
           "only_recomputed": sorted(name(*x) for x in A - T), "only_analysis": sorted(name(*x) for x in T - A), "ties": ties, "tie_hints": hinted, "choices": sum(len(m["groups"]) * len(picked.get(key) or {}) for key, m in mine.items()), "kinds": kinds,
           "kind_numbers": sum(k["numbers"] for k in kinds.values()), "kind_different": sum(len(k["different"]) for k in kinds.values()), "kind_tie_explained": tied,
           "j_numbers": len(jpairs), "j_different": len(jbad), "j_max_abs_diff": max([far(jpairs)] + [k["j_max_abs_diff"] for k in kinds.values()]), "j_examples": jbad[:5],
           "kind_j_numbers": sum(k["j_numbers"] for k in kinds.values()), "kind_j_different": sum(len(k["j_different"]) for k in kinds.values())}
    out["ok"] = out["groups"] > 0 and not bad and not jbad and not out["only_recomputed"] and not out["only_analysis"] and out["kind_different"] == 0 and out["kind_j_different"] == 0
    return out


def quad_means(rows: list[dict], kinds, stops: tuple[str, ...]) -> dict:
    """Göz başına: grup ve hücre sayısı, en kötü anda en az 10 puan bozulan grup sayısı, üç durakta ortalama (yalnız üç durağı da olan gruplar)."""
    out = {}
    for kind in kinds:
        R = [r for r in rows if r["kind"] == kind and all(r[s] is not None for s in stops)]
        if R:
            out[kind] = {"n": len(R), "n_cells": len({r["cell"] for r in R}), "damaged": sum(ge(r["at_peak"], DAMAGED) for r in R)} | {s: float(np.mean([r[s] for r in R])) for s in stops}
    return out


def quad_gap(rows: list[dict], first: str, second: str, same_other_language: bool, stops: tuple[str, ...]) -> dict | None:
    """İki göz arasındaki fark (birinci − ikinci), yalnız iki gözün de grubu bulunan hücrelerde: bütün grupların ortalamaları arasındaki fark ve hücre hücre sayımlar.

    ``same_other_language``: ikinci gözden yalnız, o hücrede birinci gözdeki bir kuralla aynı dilde olan kurallar alınır (ör. İngilizce düzeltilirken İspanyolca sayı − İspanyolca cinsiyet).
    Sayımlar en kötü andaki hücre farkına göredir: yanlış oranı biriminde en az 3 puan, en az 10 puan, en çok −3 puan; J biriminde artı ve eksi.
    """
    by_cell: dict[str, tuple[list, list]] = {}
    for r in rows:
        if r["kind"] in (first, second) and all(r[s] is not None for s in stops):
            by_cell.setdefault(r["cell"], ([], []))[0 if r["kind"] == first else 1].append(r)
    A, B, peak = [], [], []
    for cell in sorted(by_cell):
        ga, gb = by_cell[cell]
        if same_other_language:
            gb = [r for r in gb if RULE_LANGUAGE.get(r["rule"]) in {RULE_LANGUAGE.get(x["rule"]) for x in ga}]
        if ga and gb:
            A, B = A + ga, B + gb
            peak.append(float(np.mean([r[stops[1]] for r in ga]) - np.mean([r[stops[1]] for r in gb])))
    if not peak:
        return None
    count = ({"peak_at_least_small": sum(ge(v, SMALL) for v in peak), "peak_at_least_big": sum(ge(v, DAMAGED) for v in peak), "peak_reversed": sum(le(v, -SMALL) for v in peak)} if stops == WRONG_STOPS
             else {"peak_positive": sum(gt(v, 0.0) for v in peak), "peak_negative": sum(lt(v, 0.0) for v in peak)})
    return {"n_cells": len(peak), "n_a": len(A), "n_b": len(B)} | count | {s: float(np.mean([r[s] for r in A]) - np.mean([r[s] for r in B])) for s in stops}


def quad_check(root: Path, own: tuple[dict, dict] | None = None) -> dict | None:
    """Dört göz çözümlemesinin (``k9_tablo.json``) göz ortalamaları ve gözler arası farkları, bu betiğin kendi duraklarından ve sınıflamasından yeniden kurulur. Dosya yoksa None.

    Karşılaştırılan: göz başına grup, hücre ve bozulan grup sayısı ile üç durakta ortalama (uydurma kelimeler, gerçek kelimeler, J kaybı); karşılaştırma başına hücre ve grup sayıları,
    üç durakta fark ve hücre sayımları (iki birimde); varsa kural çifti kural çifti döküm (``pairs``) ve bir aile dışarıda bırakılarak yapılan karşılaştırmalar (``leave_one_out``).
    Kapsam dışı: belirsizlik aralıkları (özyükleme) ve aile sayıları.
    """
    f = root / "k9_tablo.json"
    if not f.is_file():
        return None
    T = json.loads(f.read_text())
    rows = member_rows((own or own_landmarks(root))[0])
    pairs, missing = _quad_pairs(T, rows)  # (bölüm, ad, alan, bu betik, çözümleme)
    bad = [{"part": part, "name": name, "field": k, "recomputed": a, "analysis": b} for part, name, k, a, b in pairs if differs(a, b)]
    tied = []
    if any(x["field"] in COUNT_FIELDS for x in bad):  # sayım farkı yalnız kayan nokta eşitliğinden mi? iki uçta yeniden hesapla
        with edge(-TIE):
            lo = {(p_, n_, k_): a for p_, n_, k_, a, _ in _quad_pairs(T, rows)[0]}
        with edge(TIE):
            hi = {(p_, n_, k_): a for p_, n_, k_, a, _ in _quad_pairs(T, rows)[0]}
        tied = [x for x in bad if x["field"] in COUNT_FIELDS and between(x["analysis"], lo.get((x["part"], x["name"], x["field"])), hi.get((x["part"], x["name"], x["field"])))]
        bad = [x for x in bad if x not in tied]
    out = {"root": str(root), "rows": len(rows), "cells": len({r["cell"] for r in rows}), "numbers": len(pairs), "different": len(bad), "missing": missing, "examples": bad[:5],
           "tie_explained": [f"{x['part']} · {x['name']} · {x['field']}" for x in tied],
           "max_abs_diff": max([abs(a - b) for p_, n_, k_, a, b in pairs if a is not None and b is not None and (p_, n_, k_) not in {(x["part"], x["name"], x["field"]) for x in tied}], default=0.0),
           "parts": {part: sum(1 for x in pairs if x[0] == part) for part in sorted({x[0] for x in pairs})}}
    out["ok"] = out["numbers"] > 0 and not bad and not missing
    return out


def _quad_pairs(T: dict, rows: list[dict]) -> tuple[list[tuple], list[str]]:
    """Dört göz denetiminin karşılaştırma listesi: (bölüm, ad, alan, bu betiğin değeri, çözümlemenin değeri) ve tek tarafta kalanlar. Eşik kıyasları o anki ``EDGE`` payıyla yapılır."""
    pairs, missing = [], []

    def put(part: str, name: str, a: dict | None, b: dict | None, fields) -> None:
        if a is None or b is None:
            if (a is None) != (b is None):
                missing.append(f"{part} · {name}: " + ("yalnız çözümlemede" if a is None else "yalnız bu betikte"))
            return
        pairs.extend((part, name, k, a.get(k), b.get(k)) for k in fields)

    for part, kinds, stops in (("quadrants", list(QUADS), WRONG_STOPS), ("quadrants_real", list(QUADS.values()), WRONG_STOPS), ("quadrants_j", list(QUADS), J_STOPS)):
        mine = quad_means(rows, kinds, stops)
        theirs = {q["kind"]: {k: q[k] for k in ("n", "n_cells", "damaged")} | {s: q[s]["by_cell"]["mean"] for s in stops} for q in T.get(part) or []}
        for kind in sorted(set(mine) | set(theirs)):
            put(part, kind, mine.get(kind), theirs.get(kind), ("n", "n_cells", "damaged") + stops)
    for part, stops, counts in (("contrasts", WRONG_STOPS, ("peak_at_least_small", "peak_at_least_big", "peak_reversed")), ("contrasts_j", J_STOPS, ("peak_positive", "peak_negative"))):
        theirs = {k: {z: c[z] for z in ("n_cells", "n_a", "n_b") + counts} | {s: c[s]["by_cell"]["diff"] for s in stops} for k, c in (T.get(part) or {}).items()}
        mine = {k: g for k, (a, b, same) in GAPS.items() if (g := quad_gap(rows, a, b, same, stops))}
        for k in sorted(set(mine) | set(theirs)):
            put(part, k, mine.get(k), theirs.get(k), ("n_cells", "n_a", "n_b") + counts + stops)
    if "pairs" in T:  # kural çifti kural çifti döküm (düzeltilen → bakılan); eski çıktıda yoktur
        fields = ("n", "n_cells", "damaged") + WRONG_STOPS + ("peak_min", "peak_max") + J_STOPS
        theirs = {(r["kind"], r["task"], r["rule"]): r for r in T["pairs"]}
        mine = {}
        for key in sorted({(r["kind"], r["task"], r["rule"]) for r in rows if r["kind"] in QUADS}):
            R = [r for r in rows if (r["kind"], r["task"], r["rule"]) == key and all(r[s] is not None for s in WRONG_STOPS)]
            if R:
                J = [r for r in R if all(r[s] is not None for s in J_STOPS)]
                mine[key] = ({"n": len(R), "n_cells": len({r["cell"] for r in R}), "damaged": sum(ge(r["at_peak"], DAMAGED) for r in R), "peak_min": min(r["at_peak"] for r in R), "peak_max": max(r["at_peak"] for r in R)}
                             | {s: float(np.mean([r[s] for r in R])) for s in WRONG_STOPS} | {s: float(np.mean([r[s] for r in J])) if J else None for s in J_STOPS})
        for key in sorted(set(mine) | set(theirs)):
            put("pairs", f"{key[0]} · {key[1]} → {key[2]}", mine.get(key), theirs.get(key), fields)
    if "leave_one_out" in T:  # her karşılaştırma, bir model ailesi dışarıda bırakılarak (en kötü an; iki birimde); eski çıktıda yoktur
        theirs = {(r["left_out"], r["contrast"]): {k: r[k] for k in ("n_cells", "peak_at_least_small", "peak_at_least_big", "peak_reversed", "peak_positive", "peak_negative")}
                  | {"at_peak": r["at_peak"]["diff"], "jloss_peak": (r["jloss_peak"] or {}).get("diff")} for r in T["leave_one_out"]}
        mine, fams = {}, sorted({r["family"] for r in rows})
        for fam in fams if len(fams) > 1 else []:
            rest = [r for r in rows if r["family"] != fam]
            for k, (a, b, same) in GAPS.items():
                g, gj = quad_gap(rest, a, b, same, WRONG_STOPS), quad_gap(rest, a, b, same, J_STOPS)
                if g:
                    mine[(fam, k)] = ({z: g[z] for z in ("n_cells", "peak_at_least_small", "peak_at_least_big", "peak_reversed", "at_peak")}
                                      | {"jloss_peak": gj["jloss_peak"] if gj else None, "peak_positive": gj["peak_positive"] if gj else None, "peak_negative": gj["peak_negative"] if gj else None})
        for key in sorted(set(mine) | set(theirs)):
            put("leave_one_out", f"{key[0]} dışarıda · {key[1]}", mine.get(key), theirs.get(key), ("n_cells", "peak_at_least_small", "peak_at_least_big", "peak_reversed", "at_peak", "jloss_peak", "peak_positive", "peak_negative"))
    return pairs, missing


def rows_of(root: Path, source: str) -> dict[tuple[str, str], dict]:
    """Klasördeki bütün (bitmiş) hücrelerin grup satırları: {(hücre, grup): değerler}."""
    out = {}
    for p in cell_files(root):
        rec = json.loads(p.read_text())
        Z = {k: v.astype(float) for k, v in np.load(p.with_suffix(".npz")).items()}
        if unfinished(rec, Z):
            continue
        cell = f"{rec['model'].split('/')[-1]}|{rec['task']}|{rec.get('dokun')}"
        for n, v in recompute(rec, Z, source).items():
            out[(cell, n)] = v
    return out


def errors(dev: list[dict], test: list[dict]) -> dict[str, float]:
    """Silinme anındaki yanlış oranı değişiminde ortalama mutlak hata: öngörü, 'değişmez' ve öncelik (aynı tür grubun geliştirme satırlarındaki ortalaması; o türden satır yoksa hepsinin)."""
    by = {}
    for r in dev:
        by.setdefault(r["kind"], []).append(r["erase_wrong"])
    every = [r["erase_wrong"] for r in dev] or [0.0]
    prior = [float(np.mean(by.get(r["kind"]) or every)) for r in test]
    act = np.array([r["erase_wrong"] for r in test])
    return {"mae_forecast": float(np.abs(np.array([r["f_wrong"] for r in test]) - act).mean()), "mae_prior": float(np.abs(np.array(prior) - act).mean()), "mae_nochange": float(np.abs(act).mean())}


def locked_check(dev: Path, test: Path) -> dict:
    """Kilitli sınamanın hata ölçüleri bu betiğin kendi satırlarından yeniden kurulur ve ``kilitli_sinama.json`` ile karşılaştırılır (hepsi birlikte ve kilit kilit)."""
    K = json.loads((test / "kilitli_sinama.json").read_text())
    frozen = dev / "doz_ayar.json"  # "tam hücre" için tohum sayısı, ayar eğrisi dondurulurken yazılan değerdir (olağan 3)
    full = int(json.loads(frozen.read_text()).get("min_seeds", FULL_SEEDS)) if frozen.is_file() else FULL_SEEDS
    out = {"dev": str(dev), "test": str(test), "full_seeds": full, "sources": {}}
    for source in SOURCES:
        k = K.get(source) or {}
        if not k.get("n"):
            continue
        D = [v for v in rows_of(dev, source).values() if v["n_seeds"] >= full]
        T = rows_of(test, source)
        parts = [("hepsi", None, k)] + [(c, set(z["cells"]), z) for c, z in (k.get("by_lock") or {}).items()]
        rows = []
        for name, cells, z in parts:
            mine = errors(D, [v for (cell, _), v in T.items() if cells is None or cell in cells])
            theirs = {key: z["erase"]["wrong"][key] for key in mine}
            rows.append({"part": name, "groups": sum(1 for (cell, _) in T if cells is None or cell in cells), "groups_analysis": z["n"], "recomputed": mine, "analysis": theirs,
                         "max_abs_diff": max(abs(mine[key] - theirs[key]) for key in mine)})
        out["sources"][source] = {"dev_groups": len(D), "parts": rows}
    out["ok"] = bool(out["sources"]) and all(r["max_abs_diff"] <= TOL and r["groups"] == r["groups_analysis"] for s in out["sources"].values() for r in s["parts"])
    return out


def check(root: Path) -> dict:
    """Bir klasördeki bütün hücreleri yeniden hesaplar ve çözümlemenin satırlarıyla karşılaştırır.

    Geçme koşulu: en az bir öngörü kaynağında karşılaştırılan grup var; hiçbir kaynakta farklı sayı ya da yalnız bir hesapta bulunan grup yok.
    İki hesapta da hiç grubu olmayan kaynak (o klasörde kaydedilmemiş) tabloda sıfır olarak görünür ve hata sayılmaz.
    """
    B = json.loads((root / "doz_beceri.json").read_text())
    out = {"root": str(root), "sources": {}}
    for source in SOURCES:
        mine = rows_of(root, source)
        theirs = {(r["cell"], r["panel"]): r for r in (B.get("forecast_rows") or {}).get(source, [])}
        both = sorted(set(mine) & set(theirs))
        diffs = [abs(mine[k][f] - theirs[k][f]) for k in both for f in FIELDS]
        bad = [{"cell": k[0], "panel": k[1], "field": f, "recomputed": mine[k][f], "analysis": theirs[k][f]} for k in both for f in FIELDS if abs(mine[k][f] - theirs[k][f]) > TOL]
        mae = lambda rows, a, b: float(np.mean([abs(r[a] - r[b]) for r in rows])) if rows else None
        R = [mine[k] for k in both]
        out["sources"][source] = {"cells": len({k[0] for k in both}), "groups": len(both), "numbers": len(diffs), "max_abs_diff": max(diffs, default=0.0), "different": len(bad), "examples": bad[:5],
                                  "only_recomputed": sorted(f"{a} · {b}" for a, b in set(mine) - set(theirs)), "only_analysis": sorted(f"{a} · {b}" for a, b in set(theirs) - set(mine)),
                                  "mae_forecast": mae(R, "f_wrong", "erase_wrong"), "mae_nochange": float(np.mean([abs(r["erase_wrong"]) for r in R])) if R else None,
                                  "mae_forecast_analysis": mae([theirs[k] for k in both], "f_wrong", "erase_wrong")}
    # Bir öngörü kaynağı klasörde hiç yoksa (iki hesapta da sıfır grup: ör. tek adımlık ön izlemesi kaydedilmemiş hücreler) o kaynak hata sayılmaz;
    # ama en az bir kaynakta karşılaştırılan grup olmalı (boş klasör "aynı" sayılmasın) ve hiçbir kaynakta fark ya da tek tarafta kalan grup olmamalı.
    S = out["sources"].values()
    out["ok"] = any(s["groups"] > 0 for s in S) and all(s["different"] == 0 and not s["only_recomputed"] and not s["only_analysis"] for s in S)
    return out


def markdown(K: list[dict], L2: dict | None = None, P: list[dict] | None = None, Q: list[dict] | None = None, kind: str = "geliştirme koşuları") -> str:
    f = lambda v, d=1: "–" if v is None else f"{v:.{d}f}".replace(".", ",")
    ok = all(k["ok"] for k in K) and (L2 is None or L2["ok"]) and all(p["ok"] for p in P or []) and all(q["ok"] for q in Q or [])
    L = [f"# Çapraz denetim: başlık sayıları bağımsız bir kodla yeniden hesaplandı ({kind})", "",
         "Betik: `analysis/capraz_denetim.py`. Çözümleme betiğinden (`analysis/doz.py`) hiçbir şey kullanmaz; tanımları baştan uygular ve ham kayıtlardan (`.json` + `.npz`) hesaplar. "
         "Karşılaştırılan: grup başına özgün yanlış oranı, silinme anında öngörülen ve gerçekleşen değişim, sondaki değişim; yolun durakları ve grup türüne göre özetleri (yanlış oranında ve J kaybında); "
         "dört göz çözümlemesi varsa göz ortalamaları ve gözler arası farklar. İzin verilen fark: 1e-9.", "",
         f"**Sonuç: {'iki hesap her sayıda aynı' if ok else 'EN AZ BİR SAYI FARKLI YA DA EKSİK'}.**", "",
         "| Klasör | Öngörü | Hücre | Grup | Karşılaştırılan sayı | Farklı | En büyük fark | Yalnız bu betikte olan grup | Yalnız çözümlemede olan grup | Öngörü hatası: bu betik / çözümleme (puan) | 'Değişmez' hatası (puan) |", "|---" * 11 + "|"]
    for k in K:
        for src, s in k["sources"].items():
            L.append(f"| `{Path(k['root']).name}` | `{src}` | {s['cells']} | {s['groups']} | {s['numbers']} | {s['different']} | {s['max_abs_diff']:.1e} | {len(s['only_recomputed'])} | {len(s['only_analysis'])} | "
                     f"{f(s['mae_forecast'], 2)} / {f(s['mae_forecast_analysis'], 2)} | {f(s['mae_nochange'], 2)} |")
    for k in K:
        for src, s in k["sources"].items():
            for b in s["examples"]:
                L.append(f"\nFark: `{Path(k['root']).name}` · `{src}` · {b['cell']} · {b['panel']} · {b['field']}: bu betik {b['recomputed']:.6f}, çözümleme {b['analysis']:.6f}")
            for name, rows in (("yalnız bu betikte", s["only_recomputed"]), ("yalnız çözümlemede", s["only_analysis"])):
                if rows:
                    L.append(f"\nGrup {name} (`{Path(k['root']).name}` · `{src}`): " + "; ".join(rows[:8]))
    if L2 is not None:
        L += ["", "## Kilitli sınamanın hata ölçüleri (silinme anı, yanlış oranı, puan): bu betik / çözümleme", "",
              "Öncelik: aynı tür grubun, yolu üç tohumda bitmiş geliştirme hücrelerindeki ortalaması. Belirsizlik aralıkları, uyarı tabloları ve sondaki/en kötü andaki öngörüler bu denetimin kapsamında değildir.", "",
              "| Öngörü | Bölüm | Grup: bu betik / çözümleme | Öngörü hatası | Öncelik hatası | 'Değişmez' hatası | En büyük fark |", "|---" * 7 + "|"]
        for src, z in L2["sources"].items():
            for r in z["parts"]:
                pair = lambda key: f"{f(r['recomputed'][key], 2)} / {f(r['analysis'][key], 2)}"
                L.append(f"| `{src}` | {'hepsi' if r['part'] == 'hepsi' else 'kilit `' + r['part'] + '`'} | {r['groups']} / {r['groups_analysis']} | {pair('mae_forecast')} | {pair('mae_prior')} | {pair('mae_nochange')} | {r['max_abs_diff']:.1e} |")
    if P:
        L += ["", "## Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): bu betik ↔ çözümleme", "",
              "Grup başına: özgün yanlış oranı, silinme anı, en kötü an (tohum-dışı kestirim ve tohum içi en büyük değer), hedef anı, son. Tür özetleri: ortalamalar ve sayımlar "
              "(en kötü anda en az 10 puan bozulan; onlardan sonda 3 puanın altına inen ve yarıya inen; toparlanma oranı). \"Tepesi eşit seçim\": en kötü anın adımı seçilirken diğer tohumların ortalama eğrisinde tepe "
              "birden çok adımda aynıydı (ör. değer uzun süre aynı kalıyor); kural, en erken tepedir. \"İpucu kullanılan\": bu betiğin en erken tepesi çözümlemeninkinden farklıydı (yuvarlama); "
              "çözümlemenin adımı, tepelerden biri olduğu doğrulanarak kullanıldı. Son üç sütun ikinci birimdir: J kaybı = (özgün J − o andaki J) / özgün J (grup başına özgün J ve dört durakta kayıp; tür özetinde ortalamaları).", "",
              "| Klasör | Hücre | Grup | Karşılaştırılan sayı | Farklı | En büyük fark | Yalnız bu betikte | Yalnız çözümlemede | Tepesi eşit seçim / bütün seçimler | İpucu kullanılan | Tür özeti: tür / sayı / farklı | Tür özetinde en büyük fark | "
              "J kaybı, grup başına: sayı / farklı | J kaybı, tür özeti: sayı / farklı | J kaybında en büyük fark |", "|---" * 15 + "|"]
        for p in P:
            L.append(f"| `{Path(p['root']).name}` | {p['cells']} | {p['groups']} | {p['numbers']} | {p['different']} | {p['max_abs_diff']:.1e} | {len(p['only_recomputed'])} | {len(p['only_analysis'])} | {p['ties']} / {p['choices']} | {p['tie_hints']} | "
                     f"{len(p['kinds'])} / {p['kind_numbers']} / {p['kind_different']} | {max((k['max_abs_diff'] for k in p['kinds'].values()), default=0.0):.1e} | "
                     f"{p['j_numbers']} / {p['j_different']} | {p['kind_j_numbers']} / {p['kind_j_different']} | {p['j_max_abs_diff']:.1e} |")
        for p in P:
            show = lambda v: "yok" if v is None else f"{v:.6f}"
            for b in p["examples"] + p["j_examples"]:
                L.append(f"\nFark: `{Path(p['root']).name}` · {b['cell']} · {b['panel']} · {b['field']}: bu betik {show(b['recomputed'])}, çözümleme {show(b['analysis'])}")
            for k, z in p["kinds"].items():
                if z["different"] or z["j_different"]:
                    L.append(f"\nTür özeti farklı (`{Path(p['root']).name}` · {k}): " + ", ".join(z["different"] + z["j_different"]))
            for name, rows in (("yalnız bu betikte", p["only_recomputed"]), ("yalnız çözümlemede", p["only_analysis"])):
                if rows:
                    L.append(f"\nGrup {name} (`{Path(p['root']).name}`, yol): " + "; ".join(rows[:8]))
            if p.get("kind_tie_explained"):
                L.append(f"\nYalnız kayan nokta eşitliğiyle açıklanan sayım farkı (`{Path(p['root']).name}`; fark sayılmadı: çözümlemenin değeri, eşitlik dahil ve eşitlik hariç iki hesabın arasında): " + "; ".join(p["kind_tie_explained"][:12]))
    if Q:
        L += ["", "## Dört göz (kuralın türü × dil): bu betik ↔ `k9_tablo.json`", "",
              "Göz başına: grup, hücre ve en kötü anda en az 10 puan bozulan grup sayısı; silinme anında, en kötü anda ve sonda ortalama (uydurma kelimeler, gerçek kelimeler, J kaybı). "
              "Karşılaştırma başına: hücre ve grup sayıları, üç durakta fark, hücre sayımları (iki birimde). Kural çifti başına (düzeltilen → bakılan): sayımlar, durak ortalamaları, en kötü anda en küçük ve en büyük değer. "
              "Bir aile dışarıda bırakılınca: her karşılaştırmanın en kötü andaki farkı ve sayımları (iki birimde). "
              "Gruplar bu betiğin kendi duraklarından ve kendi sınıflamasından gelir. "
              "Kapsam dışı: belirsizlik aralıkları ve aile sayıları.", "",
              "| Klasör | Hücre | Grup satırı | Karşılaştırılan sayı | Farklı | Eksik göz ya da karşılaştırma | En büyük fark | Bölümler (sayı) |", "|---" * 8 + "|"]
        for q in Q:
            L.append(f"| `{Path(q['root']).name}` | {q['cells']} | {q['rows']} | {q['numbers']} | {q['different']} | {len(q['missing'])} | {q['max_abs_diff']:.1e} | {', '.join(f'{k}: {v}' for k, v in q['parts'].items())} |")
        for q in Q:
            show = lambda v: "yok" if v is None else f"{v:.6f}"
            for b in q["examples"]:
                L.append(f"\nFark: `{Path(q['root']).name}` · {b['part']} · {b['name']} · {b['field']}: bu betik {show(b['recomputed'])}, çözümleme {show(b['analysis'])}")
            if q["missing"]:
                L.append(f"\nEksik (`{Path(q['root']).name}`): " + "; ".join(q["missing"][:8]))
            if q.get("tie_explained"):
                L.append(f"\nYalnız kayan nokta eşitliğiyle açıklanan sayım farkı (`{Path(q['root']).name}`; fark sayılmadı): " + "; ".join(q["tie_explained"][:12]))
    return "\n".join(L) + "\n"


def main(*roots: Path, locked: tuple[Path, Path] | None = None) -> None:
    K = [check(r) for r in roots]
    own = {r: own_landmarks(r) for r in roots}  # duraklar bir kez hesaplanır; yol denetimi ve dört göz denetimi aynı satırları kullanır
    P = [path_check(r, own[r]) for r in roots]
    Q = [q for r in roots if (q := quad_check(r, own[r])) is not None]
    L2 = locked_check(*locked) if locked else None
    home = locked[1] if locked else roots[0]
    ok = all(k["ok"] for k in K) and all(p["ok"] for p in P) and all(q["ok"] for q in Q) and (L2 is None or L2["ok"])
    (home / "capraz_denetim.json").write_text(json.dumps({"folders": K, "paths": P, "quads": Q, "locked": L2, "ok": ok}, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from gorsel_notu import kind  # koşunun türü klasörden okunur (çözümlemeyle ilgisi yok; yalnız başlığa yazılır)

    md = markdown(K, L2, P, Q, kind(home))
    (home / "capraz_denetim.md").write_text(md, encoding="utf-8")
    print(md)
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "kilitli":  # python analysis/capraz_denetim.py kilitli <geliştirme> <sınama>
        main(Path(sys.argv[3]), Path(sys.argv[2]), locked=(Path(sys.argv[2]), Path(sys.argv[3])))
    else:
        main(*[Path(a) for a in sys.argv[1:]] or [Path("results/dev/k7_dose_locked")])
