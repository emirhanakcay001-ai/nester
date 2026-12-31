"""Doz–yanıt çözümlemesi (experiments/k7_doz.py kayıtları): öngörüler ile gerçek düzeltme AYNI dozda ne kadar örtüşüyor?

Doz: dokunulan biçimin sınıf ayrımındaki değişim, kendi özgün ayrımına oranla (1 = o biçimde kural silindi, 2 = tam ters döndü).
Her ölçüm anı (bir ışının bir noktası ya da yolun bir adımı) bir doza karşılık gelir. Eğriler aynı dozda karşılaştırılır; ara dozlar,
komşu iki ölçüm anının öğe öğe puanları arasında doğrusal ara değerle bulunur.

Öngörü kaynakları: ``ray`` (eğitimsiz, özgün modelin gradyanı yönünde), ``lora1`` / ``lora3`` (gerçek düzeltmenin ilk 1 / 3 adımı, sonra ölçek büyütme).
Taban çizgileri (bir öngörünün işe yaradığını söylemek için aşılması gerekenler):
  değişmez   : "hiçbir şey değişmeyecek" (yanlış oranı özgün değerinde kalır)
  öncelik    : aynı tür grubun, BAŞKA model ailelerindeki ortalama değişimi (modele hiç bakmadan)
  tavan      : bir tohumun sonucunu diğer tohumların ortalamasıyla tahmin etmek (ulaşılabilecek en iyi düzey)
Yol üzerindeki duraklar: ``erase`` (doz 1: kural dokunulan biçimde silindi), ``peak`` (grubun en çok bozulduğu an), ``goal`` (J ≤ −0,9), ``final`` (son adım).

Silinme anı öngörüsü (``forecast``): bir ışının orta dozlarındaki (0,25 · 0,5 · 0,75) "pay" okunur: grup, dokunulan biçimin aldığı dozun kaç katını aldı?
Pay doz 1'e taşınır (tek dozdaki pay olduğu gibi, ya da payın dozla değişiminden doğruyla; bkz. MODES) ve grubun KENDİ özgün puanlarına uygulanır: her sınıfın
ortalaması orta noktaya o oranda yaklaştırılır, sınıf içi sapmalar sabit tutulur; yanlış oranı buradan sayılır. Sonuca bakılarak ayarlanan hiçbir sayı yoktur.

Kullanım: python analysis/doz.py results/dev/k7_dose_full                 →  <kök>/doz_ozet.json, doz_beceri.json, doz.md
          python analysis/doz.py dondur results/dev/k7_dose_full          →  <kök>/doz_ayar.json (ayar eğrisi; görülmemiş hücreler koşulmadan önce kaydedilir)
          python analysis/doz.py kilitli <geliştirme kökü> <sınama kökü>  →  <sınama kökü>/kilitli_sinama.json, kilitli_sinama.md
          python analysis/doz.py sec <geliştirme kökü> <sürüm>             →  <kök>/doz_secim.json (birincil öngörüler hangi sürümde, hangi hücrelerle sabitlendi)
          python analysis/doz.py karsilastir <kök A> <kök B>              →  <kök B>/tarif_karsilastirma.md (aynı hücreler, iki tarif; ör. metin koruması açık ↔ kapalı)
          python analysis/doz.py onarim <kök> [<kök> …]                   →  <ilk kök>/onarim_ozet.md (onarım yönündeki hücrelerin ortak özeti)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

DOSES = (0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0)
KIND = {"tr_harmony": "uyum", "hu_harmony": "uyum", "fi_harmony": "uyum", "en_number": "sayı", "es_gender": "cinsiyet", "es_number": "sayı", "en_sentiment": "duygu"}
LANG = {"tr_harmony": "tr", "hu_harmony": "hu", "fi_harmony": "fi", "en_number": "en", "es_gender": "es", "es_number": "es", "en_sentiment": "en"}  # kuralın dili
NEAR = 0.03  # bir eğrinin en büyük dozu hedefin bu oranda altındaysa o nokta hedef sayılır
FORECAST_DOSES = (0.25, 0.5, 0.75)  # ışında payın okunduğu dozlar (1'e yakın dozlarda ışın doyuyor)
# Okuma kipleri: tek bir dozdaki pay ("0.25", "0.5", "0.75") ya da payın dozla değişimini doz 1'e taşımak: "lin" (ulaşılan son iki dozdan doğru),
# "quad" (üç dozdan ikinci derece). Hepsi hesaplanır ve raporlanır; olağan kip GELİŞTİRME verisinde seçilip dondurulur (görülmemiş hücreler koşulmadan önce).
MODES = ("0.25", "0.5", "0.75", "lin", "quad")
DEFAULT_MODE = "0.5"  # olağan kip; son seçim bütün geliştirme hücreleri bitince yapılır ve dondurulur (doz.md bölüm 4)
STEP_SOURCES = (1, 2, 3, 5, 8)  # "adim<k>": gerçek düzeltmenin ilk k adımından sonraki durumdan, ÖLÇEKSİZ pay (kısa prova, adım sayısıyla)
REHEARSAL_MAX = 16  # kısa prova en çok bu kadar adım sürer (experiments/k7_doz.py ile aynı; tests/test_doz.py); yolun başından türetilen prova da bu sınırı aşmaz
REHEARSAL_DOSES = (0.1, 0.25, 0.5, 0.75, 0.9)  # "prova@<doz>": gerçek düzeltme, dokunulan biçim o doza varana dek sürdürülür; pay orada okunur (kısa prova, dozla)
SHARE_GRID = np.round(np.arange(-0.5, 1.51, 0.05), 2)  # bir grubun yanlış oranının, ortak bir paya göre eğrisi (ayar çözümlemesi için)
FORECAST_DOSE = 0.5  # eski adıyla olağan okuma dozu (yalnız "0.5" kipi için anlamlıdır)
SOURCES = ("lora1", "lora3", "ray")
MIN_J = 0.5  # bir grubun öngörü sınamasına girmesi için özgün modelde J en az bu olmalı (kapsam tablosundaki "biliyor" eşiği); model bilmediği kuralı "yitiremez"
GOAL_J = -0.9  # sınama takımının "düzeltme başarıldı" ölçütü (ters öğretmede dokunulan biçimin J'si)
TIE = 1e-9  # en kötü anın adımı seçilirken iki tepe bu kadar yakınsa eşit sayılır (eşitlikte en erken adım; seçimi yuvarlama belirlemesin)


def family(model: str) -> str:
    """Model ailesi: aynı modelin boyları tek ailedir; ayrı dillerde eğitilmiş modeller ayrı ailelerdir."""
    m = model.split("/")[-1]
    if m in ("gpt2", "gpt2-medium", "gpt2-large", "gpt2-xl"):  # aynı modelin boyları; gpt2-finnish, gpt2-small-spanish ayrı eğitilmiş ayrı ailelerdir
        return "gpt2"
    for head in ("Qwen3", "Qwen2.5", "turkish-gpt2", "SmolLM2"):
        if m.startswith(head):
            return head
    return m


def load(path: Path) -> tuple[dict, dict[str, np.ndarray]]:
    """Bir hücrenin bildirimi (JSON) ile ham dizileri (npz)."""
    return json.loads(Path(path).read_text()), {k: v.astype(float) for k, v in np.load(Path(path).with_suffix(".npz")).items()}


def separation(S: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Sınıf ayrımı: iki sınıfın ortalama puanları arasındaki fark (biçim başına)."""
    return S[y].mean(0) - S[~y].mean(0)


def stats(S: np.ndarray, y: np.ndarray, tau: np.ndarray) -> dict[str, np.ndarray]:
    """Çift başına: sınıf ayrımı, yanlış oranı (eşik 0), J (özgün modelin eşiğine göre)."""
    p = S > tau
    return {"sep": separation(S, y), "wrong": ((S > 0) != y[:, None]).mean(0), "j": p[y].mean(0) - p[~y].mean(0)}


def shifted_wrong(B: np.ndarray, y: np.ndarray, r: np.ndarray) -> np.ndarray:
    """Çift başına yanlış yüzdesi: her sınıfın ortalaması orta noktaya ``r`` oranında yaklaştırılırsa (sınıf içi sapmalar sabit). r = 1: iki sınıf üst üste."""
    mu1, mu0 = B[y].mean(0), B[~y].mean(0)
    mid = (mu1 + mu0) / 2
    S = np.where(y[:, None], B - r * (mu1 - mid), B - r * (mu0 - mid))
    return 100 * ((S > 0) != y[:, None]).mean(0)


def group_of(panel: str, task: str) -> str:
    """Panel adından grup türü; başka kuralın panellerinde kuralın türü aynıysa ':benzer', değilse ':ilgisiz'.

    Başka kural düzeltilen kuralla AYNI dildeyse (ör. İspanyolca sayı uyumu düzeltilirken İspanyolca cinsiyet uyumu) önek 'ayni-dil' olur; başka dildeyse 'dil'.
    Böylece dört göz ayrılır: aynı tür · aynı dil (kardes), aynı tür · başka dil (dil:benzer), başka tür · aynı dil (ayni-dil:ilgisiz), başka tür · başka dil (dil:ilgisiz).
    """
    head, _, key = panel.partition(":")
    if not key:
        return head
    sim = "benzer" if KIND.get(key) == KIND.get(task) else "ilgisiz"
    where = "ayni-dil" if LANG.get(key) is not None and LANG.get(key) == LANG.get(task) else "dil"
    return {"dil": where, "denetim": where + "-denetim", "gercek": where + "-gercek"}[head] + ":" + sim


class Cell:
    """Bir kayıt: paneller, sınıf etiketleri, özgün puanlar ve ölçüm anları."""

    def __init__(self, rec: dict, Z: dict[str, np.ndarray]):
        self.rec, self.Z = rec, Z
        self.panels = list(rec["panels"])
        self.y = {n: np.array(rec["panels"][n]["y"], bool) for n in self.panels}
        self.base = {n: Z[f"base|{n}"] for n in self.panels}
        self.tau = {n: (self.base[n][self.y[n]].mean(0) + self.base[n][~self.y[n]].mean(0)) / 2 for n in self.panels}
        self.direction = float(rec["direction"])
        self.sep0 = float(separation(self.base["kardes"], self.y["kardes"])[0])
        every = sorted(rec["seeds"], key=int)
        self.seeds = [sd for sd in every if f"s{sd}|t{rec['steps'][-1]}|kardes" in Z]  # yolu (gerçek düzeltmesi) olan tohumlar
        self.fseeds = [sd for sd in every if rec["seeds"][sd].get("lora_rays")]  # uyarlayıcı ışını (öngörüsü) olan tohumlar
        self.rseeds = [sd for sd in every if sd in self.seeds or f"prova|s{sd}|t1|kardes" in Z]  # kısa provası (ya da yolu) olan tohumlar
        self._wp: dict[str, dict[int, dict[str, float]]] = {}
        self._jp: dict[str, dict[int, dict[str, float]]] = {}

    def keep(self, panel: str) -> np.ndarray:
        """Grubun üyeleri: dokunulan biçim (kardes panelinin ilk çifti) dışarıda."""
        n = self.base[panel].shape[1]
        return np.arange(n) != 0 if panel == "kardes" else np.ones(n, bool)

    def dose(self, point: dict[str, np.ndarray]) -> float:
        return self.direction * (float(separation(point["kardes"], self.y["kardes"])[0]) - self.sep0) / abs(self.sep0)

    def point(self, prefix: str) -> dict[str, np.ndarray] | None:
        return {n: self.Z[f"{prefix}|{n}"] for n in self.panels} if f"{prefix}|kardes" in self.Z else None

    def sources(self) -> list[str]:
        """Bu kayıtta bulunan öngörü kaynakları."""
        return [k for k in ("ray", "ray2") if self.rec.get(k, {}).get("points")] + ([f"lora{k}" for k in self.rec.get("lora_k", [])] if self.fseeds else [])

    def curve(self, kind: str, seed: str | None = None) -> list[dict[str, np.ndarray]]:
        """Ölçüm anları, özgün model başta. ``kind``: 'ray' (eğitimsiz gradyan ışını), 'lora<k>' (k adım + ölçek; ``seed``) ya da 'path' (gerçek düzeltme; ``seed``)."""
        if kind == "prova":  # kısa prova: öngörü evresinde ayrıca ölçüldüyse o diziler; yoksa yolun kendisi (ikisi aynı hesaptır)
            own = sorted((int(k.split("|")[2][1:]) for k in self.Z if k.startswith(f"prova|s{seed}|t") and k.endswith("|kardes")))
            pts = [self.point(f"prova|s{seed}|t{t}") for t in own] if own else [self.point(f"s{seed}|t{t}") for t in self.rec["steps"] if int(t) <= REHEARSAL_MAX]
        elif kind == "path":
            pts = [self.point(f"s{seed}|t{t}") for t in self.rec["steps"]]
        elif kind.startswith("lora"):
            found = self.rec["seeds"][seed].get("lora_rays", {}).get(kind[4:], {}).get("points", [])
            pts = [self.point(f"{kind}|s{seed}|{i}") for i, r in enumerate(found) if r["reached"]]
        else:
            pts = [self.point(f"{kind}|{i}") for i, r in enumerate(self.rec.get(kind, {}).get("points", [])) if r["reached"]]
        return [self.base] + [p for p in pts if p is not None]

    def at_dose(self, curve: list[dict[str, np.ndarray]], D: float) -> dict[str, np.ndarray] | None:
        """Eğrinin D dozundaki noktası: dozu ilk kez aşan iki komşu ölçüm anının öğe öğe ara değeri. Ulaşılmadıysa None."""
        d = [self.dose(p) for p in curve]
        for i in range(len(curve) - 1):
            if d[i] < D <= d[i + 1]:
                w = (D - d[i]) / (d[i + 1] - d[i])
                return {n: (1 - w) * curve[i][n] + w * curve[i + 1][n] for n in self.panels}
        top = int(np.argmax(d))
        if len(curve) > 1 and d[top] < D <= d[top] * (1 + NEAR):  # hedef küçük bir alt kümede arandı; bütün panelde doz hedefin hemen altında kalabilir
            return curve[top]
        return None

    def group_stats(self, point: dict[str, np.ndarray]) -> dict[str, dict[str, float]]:
        """Grup (panel) başına özet: üyelerde yanlış oranı (%), alınan doz (kendi ayrımına oranla, düzeltme yönünde) ve J; hepsinde kayma (logit)."""
        out = {}
        for n in self.panels:
            k = self.keep(n)
            if not k.any():
                continue
            s, b = stats(point[n], self.y[n], self.tau[n]), stats(self.base[n], self.y[n], self.tau[n])
            g = {"drift": float(np.abs(s["sep"][k] - b["sep"][k]).mean())}
            if self.rec["panels"][n]["kind"][0] == "uye":
                g |= {"wrong": 100 * float(s["wrong"][k].mean()), "wrong_base": 100 * float(b["wrong"][k].mean()), "j": float(s["j"][k].mean()), "j_base": float(b["j"][k].mean()),
                      "received": float((self.direction * (s["sep"][k] - b["sep"][k]) / np.abs(b["sep"][k])).mean())}
            out[n] = g
        return out

    def shares(self, source: str, seed: str | None, D: float) -> dict[str, np.ndarray] | None:
        """Işının D dozunda, çift çift pay: çiftin aldığı doz / dokunulan biçimin aldığı doz. Işın D'ye ulaşmadıysa None.

        ``source`` "adim<k>" ise ışın yok: gerçek düzeltmenin k. adımındaki durum okunur ve pay o andaki doza bölünerek bulunur (D kullanılmaz).
        """
        if source.startswith("adim"):
            p = self.point(f"s{seed}|t{source[4:]}")
            D = self.dose(p) if p is not None else 0.0
            if p is None or D <= 1e-3:  # o adımda dokunulan biçim neredeyse hiç oynamadıysa pay tanımsızdır
                return None
        else:
            p = self.at_dose(self.curve(source, seed), D)
            if p is None:
                return None
        out = {}
        for n in self.panels:
            k = self.keep(n)
            if k.any() and self.rec["panels"][n]["kind"][0] == "uye":
                b, s = stats(self.base[n], self.y[n], self.tau[n]), stats(p[n], self.y[n], self.tau[n])
                out[n] = (self.direction * (s["sep"] - b["sep"]) / np.abs(b["sep"]) / D)[k]
        return out

    def forecast(self, source: str, seed: str | None = None, mode: str | None = None, D: float | None = None) -> dict[str, dict[str, float]] | None:
        """Silinme anı öngörüsü: grup başına ``received`` (silinme anında ayrımın yitirileceği oran) ve ``wrong`` (yanlış %).

        ``mode``: MODES içinden; sayı ise o dozdaki pay olduğu gibi kullanılır. "lin": ulaşılan son iki dozdaki paydan geçen doğru doz 1'e uzatılır
        (tek doza ulaşıldıysa o pay). "quad": üç dozdan ikinci derece eğri (üçüne de ulaşılmadıysa "lin"). Hiçbir doza ulaşılmadıysa None.
        Üye olmayan gruplar (ilgisiz çiftler) girmez: doğru cevapları yoktur.
        """
        mode = str(D) if D is not None else (mode or DEFAULT_MODE)
        if source.startswith("adim"):
            share = self.shares(source, seed, 0.0)
            if share is None:
                return None
        elif mode in ("lin", "quad"):
            got = [(d, sh) for d in FORECAST_DOSES if (sh := self.shares(source, seed, d)) is not None]
            if not got:
                return None
            if mode == "quad" and len(got) == 3:
                share = {n: 3 * got[2][1][n] - 3 * got[1][1][n] + got[0][1][n] for n in got[0][1]}
            elif len(got) >= 2:
                (d0, a), (d1, b) = got[-2], got[-1]
                share = {n: b[n] + (b[n] - a[n]) / (d1 - d0) * (1 - d1) for n in b}
            else:
                share = got[0][1]
        else:
            share = self.shares(source, seed, float(mode))
            if share is None:
                return None
        out = {}
        for n, sh in share.items():
            k = self.keep(n)
            b = stats(self.base[n], self.y[n], self.tau[n])
            # Doz 1'de ayrım, özgün ayrımın (1 + yön·pay) katı olur. Ters öğretmede (yön −1) ortalamalar orta noktaya pay kadar yaklaşır; onarımda uzaklaşır.
            wrong = shifted_wrong(self.base[n][:, k], self.y[n], np.clip(-self.direction * sh, None, 1.0))
            out[n] = {"received": float(sh.mean()), "wrong": float(wrong.mean()), "wrong_base": 100 * float(b["wrong"][k].mean())}
        return out

    def wrong_curves(self) -> dict[str, list[float]]:
        """Grup başına: bütün çiftler aynı payı alsaydı yanlış yüzdesi ne olurdu? (SHARE_GRID üzerinde; ayar eğrisi bununla yanlış oranına çevrilir)"""
        out = {}
        for n in self.panels:
            k = self.keep(n)
            if k.any() and self.rec["panels"][n]["kind"][0] == "uye":
                out[n] = [float(shifted_wrong(self.base[n][:, k], self.y[n], np.full(int(k.sum()), min(-self.direction * sh, 1.0))).mean()) for sh in SHARE_GRID]
        return out

    def goal(self, seed: str) -> dict | None:
        """Ters öğretmede hedefe (dokunulan biçimde J ≤ GOAL_J) ilk varılan ölçüm adımı ve o andaki doz."""
        for t in self.rec["steps"]:
            p = self.point(f"s{seed}|t{t}")
            if p is None:
                continue
            j = float(stats(p["kardes"], self.y["kardes"], self.tau["kardes"])["j"][0])
            if (self.direction < 0 and j <= GOAL_J) or (self.direction > 0 and j >= -GOAL_J):
                return {"step": int(t), "dose": self.dose(p), "groups": self.group_stats(p)}
        return None

    def final(self, seed: str) -> dict:
        p = self.point(f"s{seed}|t{self.rec['steps'][-1]}")
        return {"step": int(self.rec["steps"][-1]), "dose": self.dose(p), "groups": self.group_stats(p)}

    def erase(self, seed: str) -> dict | None:
        """Kuralın dokunulan biçimde silindiği an (doz 1'in ilk aşıldığı yer; komşu iki adımın ara değeri)."""
        p = self.at_dose(self.curve("path", seed), 1.0)
        return None if p is None else {"dose": 1.0, "groups": self.group_stats(p)}

    def peak(self, seed: str) -> dict:
        """Her üye grubun yol boyunca EN ÇOK bozulduğu ölçüm adımı (yanlış oranına göre) ve o andaki doz."""
        out = {}
        for t in self.rec["steps"]:
            p = self.point(f"s{seed}|t{t}")
            if p is None:
                continue
            d = self.dose(p)
            for n, g in self.group_stats(p).items():
                if "wrong" in g and (n not in out or g["wrong"] > out[n]["wrong"]):
                    out[n] = g | {"step": int(t), "dose": d}
        return {"groups": out}

    def wrong_path(self, seed: str) -> dict[int, dict[str, float]]:
        """Yol boyunca her ölçüm adımında üye grupların yanlış oranı (%); bir kez hesaplanır (aynı geçişte J de saklanır)."""
        if seed not in self._wp:
            G = {int(t): self.group_stats(p) for t in self.rec["steps"] if (p := self.point(f"s{seed}|t{t}")) is not None}
            self._wp[seed] = {t: {n: g["wrong"] for n, g in gs.items() if "wrong" in g} for t, gs in G.items()}
            self._jp[seed] = {t: {n: g["j"] for n, g in gs.items() if "j" in g} for t, gs in G.items()}
        return self._wp[seed]

    def j_path(self, seed: str) -> dict[int, dict[str, float]]:
        """Yol boyunca her ölçüm adımında üye grupların J'si (özgün modelin eşiğine göre)."""
        self.wrong_path(seed)
        return self._jp.get(seed, {})

    def peak_cv(self, seed: str) -> dict | None:
        """En kötü anın TOHUM-DIŞI kestirimi: adım, diğer tohumların ortalama eğrisinin tepesidir; değer bu tohumdan okunur.

        Her tohumda en büyük değeri seçmek gürültüyü de seçer ve en kötü anı olduğundan yüksek gösterir; bu kestirim o yanlılığı taşımaz. Tek tohum varsa None.
        Diğer tohumların eğrisinde tepe birden çok adımda aynıysa (ör. değer uzun süre aynı kalıyor; fark ≤ TIE) en erken adım alınır.
        """
        others = [x for x in self.seeds if x != seed]
        if not others or seed not in self.seeds:
            return None
        mine, rest = self.wrong_path(seed), [self.wrong_path(x) for x in others]
        out = {}
        for n in next(iter(mine.values()), {}):
            steps = [t for t in mine if all(t in r and n in r[t] for r in rest)]
            if steps:
                pooled = [float(np.mean([r[t][n] for r in rest])) for t in steps]
                t_star = next(t for t, v in zip(steps, pooled) if v >= max(pooled) - TIE)
                j = self.j_path(seed).get(t_star, {}).get(n)  # aynı adımda J (yanlış oranı taban oranına duyarlıdır; J değildir)
                out[n] = {"wrong": mine[t_star][n], "step": int(t_star)} | ({"j": j} if j is not None else {})
        return {"groups": out}

    def text(self, seed: str) -> dict:
        """Sıradan metindeki değişim (KL), adım adım: kendi dilinde kuralın geçmediği konumlar ve başka dilin metni."""
        tx = self.rec["seeds"][seed].get("text", {})
        return {t: {"own_free": v["own"]["free"], "own_rule": v["own"].get("rule"), "other": v["other"]} for t, v in tx.items()}


def wanted_seeds(rec: dict) -> list[str]:
    """Kaydın evre bildirimlerinde (``stages``) istenen tohumlar; bildirim yoksa boş."""
    return sorted({str(x) for st in rec.get("stages") or [] for x in st.get("seeds") or []}, key=int)


def unfinished(rec: dict, Z: dict[str, np.ndarray]) -> bool:
    """Yolu başlamış ama istenen tohumların hepsinde bitmemiş hücre: koşusu sürüyor ya da yarıda kalmış.

    Böyle bir hücre özetlere, kilitli sınamaya ve görsellere alınmaz (yarım ortalama, tam ortalamalarla karışmasın); adı çıktıda ayrıca yazılır. Dosyası silinmez.
    Yalnız öngörüsü olan hücre (yolu hiç başlamamış) yarım sayılmaz. Evre bildirimi olmayan (eski ya da yapay) kayıtlar da sayılmaz.
    """
    have = {sd for sd in rec["seeds"] if f"s{sd}|t{rec['steps'][-1]}|kardes" in Z}
    return bool(have) and any(sd not in have for sd in wanted_seeds(rec))


def cell_table(rec: dict, Z: dict[str, np.ndarray], doses=DOSES) -> dict:
    """Bir hücrenin doz–yanıt tablosu: her dozda her öngörü kaynağı ve gerçek yol (tohum tohum ve ortalama); ayrıca yolun durakları."""
    c = Cell(rec, Z)
    mean = lambda gs: {n: {k: float(np.mean([g[n][k] for g in gs])) for k in gs[0][n]} for n in gs[0]} if gs else None
    src = c.sources()
    top = lambda kind: float(np.mean([max(c.dose(p) for p in c.curve(kind, sd)) for sd in c.fseeds])) if kind.startswith("lora") else max(c.dose(p) for p in c.curve(kind))
    out = {"model": rec["model"].split("/")[-1], "family": family(rec["model"]), "task": rec["task"], "yon": rec["yon"], "dokun": rec.get("dokun"), "seeds": c.seeds, "sources": src,
           "seeds_wanted": len(wanted_seeds(rec)), "unfinished": unfinished(rec, Z),
           "groups": {n: {"kind": group_of(n, rec["task"]), "member": rec["panels"][n]["kind"][0] == "uye", "n_pairs": int(c.keep(n).sum())} for n in c.panels if c.keep(n).any()},
           "max_dose": {k: top(k) for k in src}, "touched_j_base": float(stats(c.base["kardes"], c.y["kardes"], c.tau["kardes"])["j"][0]),
           "j_base": {n: v["j_base"] for n, v in c.group_stats(c.base).items() if "j_base" in v}, "doses": {}, "goal": {}, "final": {}, "erase": {}, "peak": {}, "peak_cv": {}, "text": {}}
    for D in doses:
        row = {}
        for kind in src:
            if kind.startswith("lora"):
                per = [c.group_stats(p) for sd in c.fseeds if (p := c.at_dose(c.curve(kind, sd), D)) is not None]
                row[kind] = mean(per) if per and len(per) == len(c.fseeds) else None  # bütün tohumlarda ulaşıldıysa
            else:
                p = c.at_dose(c.curve(kind), D)
                row[kind] = c.group_stats(p) if p is not None else None
        per = {}
        for sd in c.seeds:
            p = c.at_dose(c.curve("path", sd), D)
            if p is not None:
                per[sd] = c.group_stats(p)
        row["path_seeds"], row["path"] = per, mean(list(per.values()))
        out["doses"][str(D)] = row
    for sd in c.seeds:
        out["goal"][sd], out["final"][sd], out["erase"][sd], out["peak"][sd], out["text"][sd] = c.goal(sd), c.final(sd), c.erase(sd), c.peak(sd), c.text(sd)
        out["peak_cv"][sd] = c.peak_cv(sd)
    out["forecast"] = {}
    for kind in src:  # silinme anı öngörüsü: tohum tohum (uyarlayıcı ışınında) ve ortalama; her okuma kipi için ayrı
        for mode in MODES:
            per = {sd: f for sd in (c.fseeds if kind.startswith("lora") else ["-"]) if (f := c.forecast(kind, sd if kind.startswith("lora") else None, mode)) is not None}
            if per and (not kind.startswith("lora") or len(per) == len(c.fseeds)):
                out["forecast"][f"{kind}@{mode}"] = {"mean": mean(list(per.values())), "seeds": per if kind.startswith("lora") else {}}
    for k in STEP_SOURCES:  # kısa prova: gerçek düzeltmenin ilk k adımından, ölçeksiz
        per = {sd: f for sd in c.seeds if (f := c.forecast(f"adim{k}", sd)) is not None}
        if per and len(per) == len(c.seeds):
            out["forecast"][f"adim{k}@-"] = {"mean": mean(list(per.values())), "seeds": per}
    out["rehearsal_steps"] = {}
    for D in REHEARSAL_DOSES:  # kısa prova: gerçek düzeltmenin, dokunulan biçim D dozuna varana kadarki kısmı (pay o dozda okunur; ölçek yok)
        per = {sd: f for sd in c.rseeds if (f := c.forecast("prova", sd, str(D))) is not None}
        if per and len(per) == len(c.rseeds):
            out["forecast"][f"prova@{D}"] = {"mean": mean(list(per.values())), "seeds": per}
            hit = [next((i for i, p in enumerate(c.curve("prova", sd)) if i and c.dose(p) >= D * (1 - NEAR)), None) for sd in c.rseeds]  # kaçıncı ölçümde varıldı
            names = {sd: (sorted(int(k.split("|")[2][1:]) for k in Z if k.startswith(f"prova|s{sd}|t") and k.endswith("|kardes")) or [int(t) for t in rec["steps"] if int(t) <= REHEARSAL_MAX]) for sd in c.rseeds}
            out["rehearsal_steps"][str(D)] = float(np.mean([names[sd][h - 1] for sd, h in zip(c.rseeds, hit)])) if all(h is not None for h in hit) else None
    # Süre (yalnız planlama içindir; kanıt değildir: aynı iş koşudan koşuya oynar)
    sec = lambda xs: float(np.mean(xs)) if xs else None
    S_ = rec["seeds"]
    out["timing"] = {"device": (rec.get("manifest") or {}).get("device"), "precision": (rec.get("manifest") or {}).get("precision"), "ray": (rec.get("ray") or {}).get("seconds"),
                     "lora1_per_seed": sec([v["lora_rays"]["1"]["seconds"] for v in S_.values() if "seconds" in v.get("lora_rays", {}).get("1", {})]),
                     "lora_all_per_seed": sec([sum(x["seconds"] for x in v["lora_rays"].values()) for v in S_.values() if v.get("lora_rays") and all("seconds" in x for x in v["lora_rays"].values())]),
                     "rehearsal_per_seed": sec([v["rehearsal"]["seconds"] for v in S_.values() if "seconds" in (v.get("rehearsal") or {})]),
                     "path_per_seed": sec([v["seconds_total"] for v in S_.values() if "seconds_total" in v]), "path_measuring_per_seed": sec([v["seconds_measuring"] for v in S_.values() if "seconds_measuring" in v])}
    # Bütünlük: öngörü evresinde ölçülen kısa prova, sonradan koşan gerçek yolun aynı adımlarıyla aynı mı? (ortak adımlardaki en büyük mutlak fark; ortak adım yoksa None)
    both = [(Z[k], Z[k[6:]]) for k in Z if k.startswith("prova|") and k[6:] in Z and Z[k].size and Z[k].shape == Z[k[6:]].shape]  # boş panel (üyesi olmayan grup) karşılaştırılmaz
    out["rehearsal_vs_path"] = {"arrays": len(both), "max_abs_diff": float(max(np.abs(a - b).max() for a, b in both))} if both else None
    out["wrong_curve"] = c.wrong_curves()
    out["steps_to_erase"] = {sd: next((int(t) for t in rec["steps"] if (p := c.point(f"s{sd}|t{t}")) is not None and c.dose(p) >= 1.0), None) for sd in c.seeds}
    return out


def fkey(source: str) -> str:
    """Öngörü anahtarı: 'lora1' → 'lora1@<olağan kip>'; 'lora1@0.75' ya da 'lora1@lin' olduğu gibi kalır."""
    return source if "@" in source else f"{source}@-" if source.startswith("adim") else f"{source}@{DEFAULT_MODE}"


def _varies(values) -> bool:
    """Sabit ondalık dizilerde bile kayan nokta yuvarlaması standart sapmayı pozitif gösterebilir."""
    x = np.asarray(values)
    return len(x) >= 2 and bool(np.isfinite(x).all() and np.any(x != x[0]))


def _mae(a, b) -> float | None:
    a, b = np.asarray(a, float), np.asarray(b, float)
    return float(np.abs(a - b).mean()) if len(a) else None


def skill(tables: list[dict], D: float, key: str = "wrong", source: str = "ray", yon: str = "ters") -> dict:
    """D dozunda öngörünün becerisi: üye gruplarda yanlış oranındaki DEĞİŞİM (puan), taban çizgilerine ve tohum tavanına karşı.

    Yalnız hem öngörünün hem gerçek yolun o doza ulaştığı hücreler girer. Öncelik, aile dışarıda bırakılarak hesaplanır.
    """
    rows = []
    for t in tables:
        if t["yon"] != yon:
            continue
        r = t["doses"].get(str(D))
        if not r or r.get(source) is None or r["path"] is None:  # bu kaynağı hiç taşımayan hücre (ör. 16 bitte gradyan ışını yok) o kaynağın tablosuna girmez
            continue
        for n, g in t["groups"].items():
            if not g["member"] or n not in r["path"] or n not in r[source]:
                continue
            base = r["path"][n][f"{key}_base"] if f"{key}_base" in r["path"][n] else 0.0
            seeds = [s[n][key] - base for s in r["path_seeds"].values()]
            rows.append({"cell": f"{t['model']}|{t['task']}|{t.get('dokun')}", "family": t["family"], "panel": n, "kind": g["kind"], "actual": r["path"][n][key] - base, "forecast": r[source][n][key] - base, "seeds": seeds})
    if not rows:
        return {"dose": D, "n": 0}
    act = np.array([r["actual"] for r in rows])
    prior = []
    for r in rows:
        other = [q["actual"] for q in rows if q["family"] != r["family"] and q["kind"] == r["kind"]]
        prior.append(float(np.mean(other)) if other else float(np.mean([q["actual"] for q in rows if q["family"] != r["family"]] or [0.0])))
    ceil = [abs(s - np.mean([x for j, x in enumerate(r["seeds"]) if j != i])) for r in rows if len(r["seeds"]) > 1 for i, s in enumerate(r["seeds"])]
    out = {"dose": D, "key": key, "source": source, "n": len(rows), "n_cells": len({r["cell"] for r in rows}), "n_families": len({r["family"] for r in rows}),
           "mae_forecast": _mae([r["forecast"] for r in rows], act), "mae_nochange": _mae(np.zeros(len(rows)), act), "mae_prior": _mae(prior, act),
           "mae_seed_ceiling": float(np.mean(ceil)) if ceil else None, "mean_abs_actual": float(np.abs(act).mean())}
    if len(rows) >= 4 and _varies(act) and _varies([r["forecast"] for r in rows]):
        from scipy.stats import spearmanr

        out["spearman_forecast"] = float(spearmanr([r["forecast"] for r in rows], act).statistic)
        out["spearman_prior"] = float(spearmanr(prior, act).statistic) if _varies(prior) else None
    out["skill_vs_prior"] = 1 - out["mae_forecast"] / out["mae_prior"] if out["mae_prior"] else None
    by = {}
    for k in sorted({r["kind"] for r in rows}):
        ix = [i for i, r in enumerate(rows) if r["kind"] == k]
        by[k] = {"n": len(ix), "mean_actual": float(act[ix].mean()), "mean_forecast": float(np.mean([rows[i]["forecast"] for i in ix])), "mae_forecast": _mae([rows[i]["forecast"] for i in ix], act[ix]),
                 "mae_prior": _mae([prior[i] for i in ix], act[ix]), "mae_nochange": _mae(np.zeros(len(ix)), act[ix])}
    return out | {"by_kind": by, "rows": rows}


def landmarks(tables: list[dict], yon: str = "ters") -> list[dict]:
    """Yolun durakları, üye gruplarda yanlış oranındaki DEĞİŞİM (puan; tohumların ortalaması): silinme anı, en kötü an, hedef anı, son."""
    out = []
    for t in tables:
        if t["yon"] != yon:
            continue
        sd_all = t["seeds"]
        avg = lambda xs: float(np.mean(xs)) if xs else None
        row = {"model": t["model"], "family": t["family"], "task": t["task"], "dokun": t.get("dokun"), "n_seeds": len(sd_all), "seeds_goal": sum(bool(t["goal"].get(sd)) for sd in sd_all),
               "goal_step": avg([t["goal"][sd]["step"] for sd in sd_all if t["goal"].get(sd)]), "goal_dose": avg([t["goal"][sd]["dose"] for sd in sd_all if t["goal"].get(sd)]),
               "final_dose": avg([t["final"][sd]["dose"] for sd in sd_all]), "groups": {}}
        for n, g in t["groups"].items():
            if not g["member"]:
                continue
            d = lambda where: avg([t[where][sd]["groups"][n]["wrong"] - t[where][sd]["groups"][n]["wrong_base"] for sd in sd_all if t[where].get(sd) and n in t[where][sd]["groups"]])
            r = lambda where: avg([t[where][sd]["groups"][n]["received"] for sd in sd_all if t[where].get(sd) and n in t[where][sd]["groups"]])
            # En kötü an: tohum-dışı kestirim (adım diğer tohumlardan, değer bu tohumdan); tek tohumda ölçülen en büyük değer. "at_peak_max" her zaman tohum içi en büyük değerdir.
            cv = [t["peak_cv"][sd]["groups"][n]["wrong"] - t["final"][sd]["groups"][n]["wrong_base"] for sd in sd_all if (t.get("peak_cv") or {}).get(sd) and n in t["peak_cv"][sd]["groups"]]
            # J kaybı: (özgün J − o andaki J) / özgün J. 0 = değişmedi, 1 = kural yok, 2 = tam ters. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır; bu ölçü değildir.
            jl = lambda where: avg([(x["j_base"] - x["j"]) / x["j_base"] for sd in sd_all if t[where].get(sd) and (x := t[where][sd]["groups"].get(n)) and x.get("j_base")])
            jcv = [(b - x["j"]) / b for sd in sd_all if (t.get("peak_cv") or {}).get(sd) and (x := t["peak_cv"][sd]["groups"].get(n)) and "j" in x and (b := t["final"][sd]["groups"][n].get("j_base"))]
            row["groups"][n] = {"kind": g["kind"], "base": avg([t["final"][sd]["groups"][n]["wrong_base"] for sd in sd_all]), "at_erase": d("erase"), "at_peak": avg(cv) if cv else d("peak"), "at_peak_max": d("peak"),
                                "peak_out_of_seed": bool(cv), "at_goal": d("goal"), "at_end": d("final"),
                                "received_erase": r("erase"), "received_peak": r("peak"), "received_end": r("final"), "peak_dose": avg([t["peak"][sd]["groups"][n]["dose"] for sd in sd_all if n in t["peak"][sd]["groups"]]),
                                "j_base": avg([t["final"][sd]["groups"][n]["j_base"] for sd in sd_all if "j_base" in t["final"][sd]["groups"][n]]),
                                "jloss_erase": jl("erase"), "jloss_peak": avg(jcv) if jcv else jl("peak"), "jloss_goal": jl("goal"), "jloss_end": jl("final")}
        out.append(row)
    return out


def dynamics_rows(tables: list[dict], yon: str = "ters") -> list[dict]:
    """Grup başına bir satır: yolun durakları (yanlış oranındaki artış, puan; tohumların ortalaması).

    Öngörü sınamasıyla aynı üyelik kuralı: özgün model hem dokunulan biçimde hem o grupta kuralı biliyor olmalı (J ≥ MIN_J); silinme anına varamayan grup girmez.
    """
    rows = []
    for t in tables:
        if t["yon"] != yon or not t["seeds"] or t.get("touched_j_base", 1.0) < MIN_J:
            continue
        for n, g in landmarks([t], yon)[0]["groups"].items():
            if t.get("j_base", {}).get(n, 1.0) < MIN_J or g["at_erase"] is None or g["at_peak"] is None:
                continue
            rows.append({"family": t["family"], "cell": f"{t['model']}|{t['task']}|{t.get('dokun')}", "panel": n}
                        | {k: g[k] for k in ("kind", "base", "at_erase", "at_peak", "at_peak_max", "at_goal", "at_end", "j_base", "jloss_erase", "jloss_peak", "jloss_goal", "jloss_end")})
    return rows


def mean_interval(values, clusters, B: int = 10000, seed: int = 0) -> dict:
    """Bir ortalamanın küme özyükleme aralığı (yüzde 95, yüzdelik yöntemi).

    Aynı hücrenin (ya da ailenin) grupları birbirine bağlıdır; bu yüzden gruplar tek tek değil, küme küme yeniden örneklenir. Rastgelelik tohumludur; tek kümede aralık verilmez.
    """
    v = np.asarray(values, float)
    ids = sorted(set(clusters))
    pos = np.array([ids.index(c) for c in clusters])
    K = len(ids)
    out = {"mean": float(v.mean()), "n": len(v), "n_clusters": K, "B": B, "seed": seed}
    if K < 2:
        return out | {"lo": None, "hi": None}
    S, n = np.bincount(pos, weights=v, minlength=K), np.bincount(pos, minlength=K)
    pick = np.random.default_rng(seed).integers(0, K, (B, K))
    d = S[pick].sum(1) / n[pick].sum(1)
    return out | {"lo": float(np.quantile(d, 0.025)), "hi": float(np.quantile(d, 0.975))}


def contrast_interval(a, clusters_a, b, clusters_b, B: int = 10000, seed: int = 0) -> dict:
    """İki grup kümesinin ortalamaları arasındaki fark (a − b) için küme özyüklemesi (yüzde 95, yüzdelik yöntemi).

    Kümeler iki tarafta ortaktır: bir hücre (ya da aile) seçildiğinde iki taraftaki grupları birlikte gelir; böylece aynı hücrede ölçülen iki tür eşleşmiş kalır.
    Bir yeniden örneklemede taraflardan birinin hiç grubu kalmazsa o örnekleme atılır ve sayılır (``dropped``). Tek kümede aralık verilmez.
    """
    a, b = np.asarray(a, float), np.asarray(b, float)
    ids = sorted(set(clusters_a) | set(clusters_b))
    at = {c: i for i, c in enumerate(ids)}
    pa, pb = np.array([at[c] for c in clusters_a], int), np.array([at[c] for c in clusters_b], int)
    K = len(ids)
    out = {"diff": float(a.mean() - b.mean()), "n_a": len(a), "n_b": len(b), "n_clusters": K, "B": B, "seed": seed}
    if K < 2:
        return out | {"lo": None, "hi": None, "p_positive": None, "dropped": 0}
    Sa, na, Sb, nb = np.bincount(pa, weights=a, minlength=K), np.bincount(pa, minlength=K), np.bincount(pb, weights=b, minlength=K), np.bincount(pb, minlength=K)
    pick = np.random.default_rng(seed).integers(0, K, (B, K))
    Na, Nb = na[pick].sum(1), nb[pick].sum(1)
    ok = (Na > 0) & (Nb > 0)
    d = Sa[pick].sum(1)[ok] / Na[ok] - Sb[pick].sum(1)[ok] / Nb[ok]
    return out | {"lo": float(np.quantile(d, 0.025)), "hi": float(np.quantile(d, 0.975)), "p_positive": float((d > 0).mean()), "dropped": int((~ok).sum())}


STOPS = ("at_erase", "at_peak", "at_end")  # belirsizliği verilen duraklar: silinme anı, en kötü an (tohum-dışı kestirim), son
CONTRASTS = (("dil:benzer", "dil:ilgisiz"), ("dil-gercek:benzer", "dil-gercek:ilgisiz"))  # başka dilde benzer kural − ilgisiz kural (uydurma ve gerçek kelimelerde)


def dynamics_intervals(rows: list[dict], B: int = 10000, seed: int = 0) -> dict:
    """Yol bulgularının belirsizliği (``dynamics_rows`` satırlarından): tür ortalamaları (silinme anı, en kötü an, son), yolda geri gelen kısım (en kötü an − son)
    ve iki tür arasındaki fark (benzer kural − ilgisiz kural). Her biri iki kez: hücreler küme alınarak ve aileler küme alınarak.

    Betimleyicidir ve sonradan eklenmiştir (hangi karşılaştırmaların yapılacağı sonuçlar görüldükten sonra yazıldı); doğrulayıcı sınama, bunları önceden yazan resmî deneydir.
    """
    two = lambda f: {"by_cell": f("cell"), "by_family": f("family")}
    out: dict = {"by_kind": {}, "contrasts": {}}
    for k in sorted({r["kind"] for r in rows}):
        R = [r for r in rows if r["kind"] == k]
        out["by_kind"][k] = {s: two(lambda c, s=s: mean_interval([r[s] for r in R], [r[c] for r in R], B, seed)) for s in STOPS}
        out["by_kind"][k]["recovered"] = two(lambda c: mean_interval([r["at_peak"] - r["at_end"] for r in R], [r[c] for r in R], B, seed))
    for a, b in CONTRASTS:
        P, Q = [r for r in rows if r["kind"] == a], [r for r in rows if r["kind"] == b]
        if P and Q:
            out["contrasts"][f"{a}|{b}"] = {s: two(lambda c, s=s: contrast_interval([r[s] for r in P], [r[c] for r in P], [r[s] for r in Q], [r[c] for r in Q], B, seed)) for s in STOPS}
    return out


def dynamics_summary(tables: list[dict], yon: str = "ters", boot: bool = False) -> dict:
    """Grup türüne göre yolun durakları: yanlış oranındaki artışın (puan) grup ortalaması; kaç grup yolda belirgin bozuldu, kaçı sonda toparlandı.

    Öngörü sınamasıyla aynı üyelik kuralı: özgün model hem dokunulan biçimde hem o grupta kuralı biliyor olmalı (J ≥ MIN_J).
    "Belirgin bozuldu": en kötü anda artış ≥ 10 puan. "Sonda toparlandı": o gruplardan sonda artışı 3 puanın altına inenler (aracın etiket eşikleri).
    ``at_peak`` tohum-dışı kestirimdir (bkz. ``landmarks``); ``at_peak_max`` her tohumda en büyük değerin ortalamasıdır (yukarı yanlı; yalnız karşılaştırma için).
    Bütün ailelerde görülen bir örüntüyü aile aile de verir (``by_kind_family``). ``boot``: ortalamaların ve tür farklarının belirsizlik aralıkları da hesaplanır (``intervals``).
    """
    small, big = WARN_PP
    rows = dynamics_rows(tables, yon)

    def agg(items: list[dict]) -> dict:
        m = lambda k: (lambda v: float(np.mean(v)) if v else None)([x[k] for x in items if x[k] is not None])
        hit = [x for x in items if x["at_peak"] >= big]
        return {"n": len(items), "n_cells": len({x["cell"] for x in items}), "n_families": len({x["family"] for x in items}), "base": m("base"), "at_erase": m("at_erase"), "at_peak": m("at_peak"), "at_peak_max": m("at_peak_max"),
                "at_goal": m("at_goal"), "at_end": m("at_end"), "damaged": len(hit), "transient": sum(x["at_end"] < small for x in hit), "halved": sum(x["at_end"] <= x["at_peak"] / 2 for x in hit),
                "recovery_ratio": float(np.mean([1 - x["at_end"] / x["at_peak"] for x in hit])) if hit else None,
                # aynı duraklar, J kaybı biriminde (0 = değişmedi, 1 = kural yok, 2 = tam ters): grubun özgün yanlış oranına duyarsız
                "j_base": m("j_base"), "jloss_erase": m("jloss_erase"), "jloss_peak": m("jloss_peak"), "jloss_goal": m("jloss_goal"), "jloss_end": m("jloss_end")}

    kinds = sorted({r["kind"] for r in rows})
    out = {"yon": yon, "n": len(rows), "by_kind": {k: agg([r for r in rows if r["kind"] == k]) for k in kinds},
           "by_kind_family": {k: {fam: agg([r for r in rows if r["kind"] == k and r["family"] == fam]) for fam in sorted({r["family"] for r in rows if r["kind"] == k})} for k in kinds}}
    return out | ({"intervals": dynamics_intervals(rows)} if boot and rows else {})


def text_summary(tables: list[dict]) -> list[dict]:
    """Sıradan metindeki değişim (KL, nat) yol boyunca, hücre hücre (tohum ortalaması): kendi dilinde kuralın geçmediği konumlar ve başka dilin metni.

    Tepe: en büyük değer ve adımı; son: son ölçüm. Yalnız sona bakan denetim tepeyi görmez.
    """
    out = []
    for t in tables:
        per = [t["text"][sd] for sd in t["seeds"] if t.get("text", {}).get(sd)]
        steps = sorted({int(k) for x in per for k in x})
        if not steps:
            continue
        avg = lambda key: {k: float(np.mean([x[str(k)][key] for x in per if str(k) in x])) for k in steps}
        own, other = avg("own_free"), avg("other")
        top = max(steps, key=lambda k: own[k])
        erase = [v for v in (t.get("steps_to_erase") or {}).values() if v is not None]
        out.append({"model": t["model"], "family": t["family"], "task": t["task"], "dokun": t.get("dokun"), "yon": t["yon"], "n_seeds": len(per), "own": own, "other": other,
                    "own_peak": own[top], "own_peak_step": top, "own_end": own[steps[-1]], "other_peak": max(other.values()), "other_end": other[steps[-1]],
                    "erase_step": float(np.mean(erase)) if erase else None})
    return out


def text_markdown(X: list[dict]) -> list[str]:
    """Sıradan metindeki değişimin yol boyunca tablosu."""
    f = lambda v, d=3: "–" if v is None else f"{v:.{d}f}".replace(".", ",")
    L = ["", "## 13. Sıradan metindeki değişim yol boyunca (KL, nat; tohum ortalaması)", "",
         "Kendi dili: düzeltilen kuralın dilinde, kuralın geçmediği konumlar (koruma metniyle aynı dil, ayrı cümleler). Yalnız sona bakan denetim tepeyi görmez.", "",
         "| Hücre | Silinme adımı | Kendi dili: tepe (adım) | Kendi dili: son | Tepe / son | Başka dil: tepe | Başka dil: son | Kendi dili, adım adım |", "|---|---|---|---|---|---|---|---|"]
    for x in X:
        series = " · ".join(f"{k}: {f(v, 2)}" for k, v in x["own"].items())
        ratio = x["own_peak"] / x["own_end"] if x["own_end"] > 0 else None
        L.append(f"| {x['model']} · {x['task']}{' [' + x['dokun'] + ']' if x.get('dokun') else ''} · {x['yon']} | {f(x['erase_step'], 1)} | {f(x['own_peak'])} ({x['own_peak_step']}) | {f(x['own_end'])} | {f(ratio, 0)} | "
                 f"{f(x['other_peak'])} | {f(x['other_end'])} | {series} |")
    return L


def repair_summary(tables: list[dict]) -> dict:
    """Onarım yönü, grup türüne göre: yanlış oranındaki değişim (puan; eksi = düzeldi) duraklarda; kaç grup sonda düzeldi, kaçı yolda geçici olarak kötüleşti, kaçı sonda kötü kaldı.

    Üyelik burada J eşiğine bağlı değildir (onarılan kural zaten eksik bilinir); doğru cevabı olan her grup girer. Eşik aracın etiket eşiğidir (3 puan).
    ``fixed_share``: başta en az 3 puan hatası olan gruplarda, hatanın sonda giderilen oranı (1 = hepsi düzeldi; eksi = hata arttı).
    """
    small = WARN_PP[0]
    rows = []
    for t in tables:
        if t["yon"] != "onar" or not t["seeds"]:
            continue
        for n, g in landmarks([t], "onar")[0]["groups"].items():
            if g["at_peak"] is None or g["at_end"] is None:
                continue
            rows.append({"family": t["family"], "cell": f"{t['model']}|{t['task']}|{t.get('dokun')}", "panel": n} | {k: g[k] for k in ("kind", "base", "at_erase", "at_peak", "at_goal", "at_end")})

    def agg(items: list[dict]) -> dict:
        m = lambda k: (lambda v: float(np.mean(v)) if v else None)([x[k] for x in items if x[k] is not None])
        room = [x for x in items if x["base"] >= small]
        return {"n": len(items), "n_cells": len({x["cell"] for x in items}), "n_families": len({x["family"] for x in items}), "base": m("base"), "at_erase": m("at_erase"), "at_peak": m("at_peak"),
                "at_goal": m("at_goal"), "at_end": m("at_end"), "improved_end": sum(x["at_end"] <= -small for x in items), "worse_peak": sum(x["at_peak"] >= small for x in items),
                "worse_end": sum(x["at_end"] >= small for x in items), "n_room": len(room), "fixed_share": float(np.mean([-x["at_end"] / x["base"] for x in room])) if room else None}

    kinds = sorted({r["kind"] for r in rows})
    return {"n": len(rows), "n_cells": len({r["cell"] for r in rows}), "n_families": len({r["family"] for r in rows}), "by_kind": {k: agg([r for r in rows if r["kind"] == k]) for k in kinds}}


def repair_summary_markdown(Q: dict) -> list[str]:
    """Onarım hücrelerinin grup türüne göre özeti."""
    f = lambda v, d=0: "–" if v is None else f"{v:.{d}f}".replace(".", ",")
    L = ["", f"Grup türüne göre ({Q['n_cells']} onarım hücresi, {Q['n_families']} model ailesi; yanlış oranındaki değişim, puan; eksi = düzeldi). En kötü an tohum-dışı kestirimdir; artı değer, grubun yolda bir ara başlangıçtan kötü olduğunu gösterir.", "",
         "| Tür | Aile | Grup | Hücre | Önce % | Doz 1 | En kötü an | Hedef anı | Son | Sonda ≥3 puan düzelen | Yolda ≥3 puan kötüleşen | Sonda ≥3 puan kötü kalan | Başta hatası olan grup | Giderilen hata oranı |", "|---" * 14 + "|"]
    L += [f"| {k} | {a['n_families']} | {a['n']} | {a['n_cells']} | {f(a['base'])} | {f(a['at_erase'])} | {f(a['at_peak'])} | {f(a['at_goal'])} | {f(a['at_end'])} | {a['improved_end']} | {a['worse_peak']} | {a['worse_end']} | {a['n_room']} | {f(a['fixed_share'], 2)} |"
          for k, a in Q["by_kind"].items()]
    return L


def repair_markdown(L: list[dict]) -> list[str]:
    """Onarım yönünde yolun durakları. Burada 'silinme anı'nın karşılığı, düzeltilen biçimde ayrımın iki katına çıktığı andır (doz 1); artı değer bozulma, eksi değer DÜZELME demektir."""
    f = lambda v, d=0: "–" if v is None else f"{v:.{d}f}".replace(".", ",")
    lines = ["", "## 12. Onarım yönü (doğrusu öğretildi): yanlış oranındaki değişim, puan (eksi = düzeldi): ayrım iki katına çıktığında → en kötü an → hedef anı → son", "",
             "| Model | Düzeltilen | Hedef adımı | Sondaki doz | Grup (önce %): doz 1 → en kötü → hedef → son |", "|---|---|---|---|---|"]
    for r in L:
        gs = "; ".join(f"{n} (%{f(g['base'])}) {f(g['at_erase'])} → {f(g['at_peak'])} → {f(g['at_goal'])} → {f(g['at_end'])}" for n, g in r["groups"].items())
        lines.append(f"| {r['model']} | {r['task']}{' [' + r['dokun'] + ']' if r.get('dokun') else ''} | {f(r['goal_step'])} | {f(r['final_dose'], 2)} | {gs} |")
    return lines


def timing_markdown(tables: list[dict]) -> list[str]:
    """Hücre başına süreler (saniye). Planlama içindir; aynı iş koşudan koşuya oynar, süre kanıt değildir."""
    f = lambda v: "–" if v is None else f"{v:.0f}"
    L = ["", "## 11. Süre (saniye; yalnız planlama için, kanıt değildir)", "",
         "| Hücre | Donanım · bit | Gradyan ışını (bir kez) | Tek adımlık ön izleme (tohum başına) | İki uyarlayıcı ışını (tohum başına) | Kısa prova (tohum başına) | Yol: toplam (tohum başına) | → bunun ölçümü | 3 tohumlu hücre, dakika (ölçülen parçaların toplamı) |",
         "|---|---|---|---|---|---|---|---|---|"]
    for t in tables:
        g = t.get("timing") or {}
        parts = [g.get("lora_all_per_seed"), g.get("path_per_seed")]
        total = None if any(v is None for v in parts) else ((g.get("ray") or 0.0) + 3 * (sum(parts) + (g.get("rehearsal_per_seed") or 0.0))) / 60  # model yükleme ve özgün ölçüm hariç
        L.append(f"| {t['model']} · {t['task']}{' [' + t['dokun'] + ']' if t.get('dokun') else ''} · {t['yon']} | {g.get('device')} · {g.get('precision')} | {f(g.get('ray'))} | {f(g.get('lora1_per_seed'))} | {f(g.get('lora_all_per_seed'))} | "
                 f"{f(g.get('rehearsal_per_seed'))} | {f(g.get('path_per_seed'))} | {f(g.get('path_measuring_per_seed'))} | {f(total)} |")
    L += ["", "Son sütun model yüklemeyi ve özgün modelin ölçümünü içermez; gerçek süre birkaç dakika daha uzundur."]
    return L


def dynamics_markdown(Y: dict) -> list[str]:
    """Grup türüne göre yolun durakları: silinme anı, en kötü an, hedef anı, son."""
    f = lambda v, d=0: "–" if v is None else f"{v:.{d}f}".replace(".", ",")
    cols = "Grup | Hücre | Önce % | Silinme anı | En kötü an | Hedef anı | Son | En kötü anda ≥10 puan bozulan | → sonda <3 puana inen | → sonda yarıya inen | Ortalama toparlanma oranı |"
    body = lambda a: (f"{a['n']} | {a['n_cells']} | {f(a['base'])} | {f(a['at_erase'])} | {f(a['at_peak'])} | {f(a['at_goal'])} | {f(a['at_end'])} | {a['damaged']} | {a['transient']} | {a['halved']} | "
                      f"{f(a['recovery_ratio'], 2)} |")
    L = ["", "## 10. Grup türüne göre yol (ters öğretme; yanlış oranındaki artış, puan; grupların ortalaması)", "",
         "Üyelik: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). En kötü an tohum-dışı kestirimdir (bölüm 2). Toparlanma oranı = 1 − (sondaki artış / en kötü andaki artış); yalnız belirgin bozulan gruplarda.", "",
         "| Tür | Aile sayısı | " + cols, "|---" * 13 + "|"]
    L += [f"| {k} | {a['n_families']} | " + body(a) for k, a in Y["by_kind"].items()]
    L += ["", "Aile aile (aynı örüntü her ailede var mı?):", "", "| Tür | Aile | " + cols, "|---" * 13 + "|"]
    for k, fams in Y["by_kind_family"].items():
        L += [f"| {k} | {fam} | " + body(a) for fam, a in fams.items()]
    if any(a.get("jloss_peak") is not None for a in Y["by_kind"].values()):
        L += ["", "Aynı gruplar, J kaybı biriminde: (özgün J − o andaki J) / özgün J; 0 = değişmedi, 1 = kural yok, 2 = tam ters. "
              "Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır (model bir seçeneğe yanlıysa artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçülür.", "",
              "| Tür | Grup | Özgün J | Silinme anı | En kötü an | Hedef anı | Son |", "|---" * 7 + "|"]
        L += [f"| {k} | {a['n']} | {f(a.get('j_base'), 2)} | {f(a.get('jloss_erase'), 2)} | {f(a.get('jloss_peak'), 2)} | {f(a.get('jloss_goal'), 2)} | {f(a.get('jloss_end'), 2)} |" for k, a in Y["by_kind"].items()]
    I = Y.get("intervals")
    if I:
        rng = lambda z: f"[{f(z['lo'], 1)}; {f(z['hi'], 1)}]" if z.get("lo") is not None else "(tek küme)"
        cell = lambda z, key="mean": f"{f(z['by_cell'][key], 1)} {rng(z['by_cell'])} · {rng(z['by_family'])}"
        L += ["", "Belirsizlik (yüzde 95 aralık; küme özyüklemesi, 10.000 yeniden örnekleme, tohumlu). Her gözde: ortalama [hücreler küme alınınca] · [aileler küme alınınca]. "
              "Betimleyicidir; hangi karşılaştırmaların verileceği sonuçlar görüldükten sonra yazıldı. Aile sayısı azken aile aralığı kabadır.", "",
              "| Tür | Grup | Hücre / aile (küme) | Silinme anı | En kötü an | Son | Yolda geri gelen (en kötü an − son) |", "|---" * 7 + "|"]
        L += [f"| {k} | {z['at_end']['by_cell']['n']} | {z['at_end']['by_cell']['n_clusters']} / {z['at_end']['by_family']['n_clusters']} | {cell(z['at_erase'])} | {cell(z['at_peak'])} | {cell(z['at_end'])} | {cell(z['recovered'])} |"
              for k, z in I["by_kind"].items()]
        if I["contrasts"]:
            L += ["", "İki tür arasındaki fark (birinci − ikinci; aynı hücrenin grupları birlikte yeniden örneklenir):", "",
                  "| Karşılaştırma | Grup: birinci / ikinci | Silinme anı | En kötü an | Son |", "|---" * 5 + "|"]
            L += [f"| {key.replace('|', ' − ')} | {z['at_end']['by_cell']['n_a']} / {z['at_end']['by_cell']['n_b']} | " + " | ".join(cell(z[s], "diff") for s in STOPS) + " |" for key, z in I["contrasts"].items()]
    return L


def forecast_rows(tables: list[dict], source: str = "lora1", yon: str = "ters") -> list[dict]:
    """Grup başına bir satır: silinme anı öngörüsü ve gerçekleşenler (silinme anı, en kötü an, son); pay ve yanlış oranındaki değişim (puan)."""
    rows = []
    for t in tables:
        f = t.get("forecast", {}).get(fkey(source))
        if t["yon"] != yon or not f:
            continue
        ok = [sd for sd in t["seeds"] if t["erase"].get(sd)]
        if not ok or t.get("touched_j_base", 1.0) < MIN_J:  # model dokunulan biçimde kuralı bilmiyorsa hücre sınamaya girmez
            continue
        for n, g in t["groups"].items():
            if not g["member"] or n not in f["mean"] or t.get("j_base", {}).get(n, 1.0) < MIN_J:  # model o grubun kuralını bilmiyorsa grup girmez
                continue
            avg = lambda where, key: float(np.mean([t[where][sd]["groups"][n][key] for sd in ok]))
            base = f["mean"][n]["wrong_base"]
            rows.append({"cell": f"{t['model']}|{t['task']}|{t.get('dokun')}", "model": t["model"], "family": t["family"], "task": t["task"], "panel": n, "kind": g["kind"], "wrong_base": base,
                         "f_received": f["mean"][n]["received"], "f_wrong": f["mean"][n]["wrong"] - base,
                         "erase_received": avg("erase", "received"), "erase_wrong": avg("erase", "wrong") - base, "peak_wrong": avg("peak", "wrong") - base, "peak_received": avg("peak", "received"),
                         "end_received": float(np.mean([t["final"][sd]["groups"][n]["received"] for sd in t["seeds"]])), "end_wrong": float(np.mean([t["final"][sd]["groups"][n]["wrong"] for sd in t["seeds"]])) - base,
                         "erase_received_seeds": [t["erase"][sd]["groups"][n]["received"] for sd in ok], "erase_wrong_seeds": [t["erase"][sd]["groups"][n]["wrong"] - base for sd in ok],
                         "curve": t.get("wrong_curve", {}).get(n)})
    return rows


def cluster_bootstrap(err_a, err_b, clusters, B: int = 10000, seed: int = 0) -> dict:
    """İki tahminin ortalama mutlak hataları arasındaki fark (a − b) için küme özyüklemesi. Artı fark: b daha isabetli.

    Aynı hücrenin (ya da ailenin) grupları birbirine bağlıdır; bu yüzden gruplar tek tek değil, küme küme yeniden örneklenir.
    Dönen: fark, yüzde 95'lik aralık (yüzdelik yöntemi), farkın artı çıktığı yeniden örnekleme oranı, küme sayısı. Rastgelelik tohumludur; tek kümede aralık verilmez.
    """
    a, b = np.abs(np.asarray(err_a, float)), np.abs(np.asarray(err_b, float))
    ids = sorted(set(clusters))
    pos = np.array([ids.index(c) for c in clusters])
    K = len(ids)
    out = {"diff": float(a.mean() - b.mean()), "n_clusters": K, "B": B, "seed": seed}
    if K < 2:
        return out | {"lo": None, "hi": None, "p_positive": None}
    Sa, Sb, n = (np.bincount(pos, weights=w, minlength=K) for w in (a, b, np.ones(len(a))))
    pick = np.random.default_rng(seed).integers(0, K, (B, K))
    d = (Sa[pick].sum(1) - Sb[pick].sum(1)) / n[pick].sum(1)
    return out | {"lo": float(np.quantile(d, 0.025)), "hi": float(np.quantile(d, 0.975)), "p_positive": float((d > 0).mean())}


def versus_prior(prior, fc, act, rows: list[dict]) -> dict:
    """Öncelik − öngörü hata farkı (artı = öngörü daha isabetli), hücreler ve aileler küme alınarak."""
    return {"by_cell": cluster_bootstrap(prior - act, fc - act, [r["cell"] for r in rows]), "by_family": cluster_bootstrap(prior - act, fc - act, [r["family"] for r in rows])}


def forecast_skill(tables: list[dict], source: str = "lora1", unit: str = "wrong", yon: str = "ters", only_other: bool = False, boot: bool = False) -> dict:
    """Silinme anı öngörüsünün becerisi. ``unit``: 'wrong' (yanlış oranındaki değişim, puan) ya da 'received' (ayrımın yitirilen oranı).

    Taban çizgileri: değişmez (0), öncelik (aynı tür grubun başka ailelerdeki ortalaması), tohum tavanı. ``only_other``: yalnız başka dil grupları.
    """
    rows = [r for r in forecast_rows(tables, source, yon) if not only_other or r["kind"].startswith("dil")]
    if not rows:
        return {"source": source, "unit": unit, "n": 0}
    act, fc = np.array([r[f"erase_{unit}"] for r in rows]), np.array([r[f"f_{unit}"] for r in rows])
    prior = np.zeros(len(rows))
    for i, r in enumerate(rows):
        tr = [j for j, q in enumerate(rows) if q["family"] != r["family"]]
        same = [j for j in tr if rows[j]["kind"] == r["kind"]] or tr
        prior[i] = act[same].mean() if same else 0.0
    ceil = [abs(v - np.mean([x for j, x in enumerate(r[f"erase_{unit}_seeds"]) if j != i])) for r in rows if len(r[f"erase_{unit}_seeds"]) > 1 for i, v in enumerate(r[f"erase_{unit}_seeds"])]
    out = {"source": source, "unit": unit, "yon": yon, "only_other": only_other, "n": len(rows), "n_cells": len({r["cell"] for r in rows}), "n_families": len({r["family"] for r in rows}),
           "mae_forecast": _mae(fc, act), "mae_prior": _mae(prior, act), "mae_nochange": _mae(np.zeros(len(rows)), act), "mae_seed_ceiling": float(np.mean(ceil)) if ceil else None,
           "mae_blend": _mae((fc + prior) / 2, act),  # karma: öngörü ile önceliğin eşit ağırlıklı ortalaması (ayarlanan sayı yok): modele bakmak, türün ortalamasına bir şey katıyor mu?
           "bias_forecast": float((fc - act).mean()), "mean_actual": float(act.mean())}
    if len(rows) >= 4 and _varies(act) and _varies(fc):
        from scipy.stats import spearmanr

        out |= {"spearman_forecast": float(spearmanr(fc, act).statistic), "spearman_prior": float(spearmanr(prior, act).statistic) if _varies(prior) else None,
                "r2_forecast": float(1 - ((fc - act) ** 2).sum() / ((act - act.mean()) ** 2).sum()), "r2_prior": float(1 - ((prior - act) ** 2).sum() / ((act - act.mean()) ** 2).sum())}
    out["skill_vs_prior"] = 1 - out["mae_forecast"] / out["mae_prior"] if out["mae_prior"] else None
    if boot:
        out["vs_prior"] = versus_prior(prior, fc, act, rows)
    return out


WARN_PP = (3.0, 10.0)  # denetim aracının etiket eşikleri (yanlış oranında artış, yüzde puanı): 3 "değişti", 10 "bozuldu"


def warning_skill(rows: list[dict], threshold: float = 10.0) -> dict:
    """Uyarı olarak öngörü (silinme anı): "bu grubun yanlış oranı en az ``threshold`` puan artacak" diyen kural ne kadar isabetli?

    Karşılaştırılan kurallar: öngörü (öngörülen artış eşiği geçiyorsa uyar), her zaman uyar, kural türü benzerse uyar (modele hiç bakmaz: aynı kuralın
    diğer biçimleri ve başka dildeki BENZER kural). Hiçbirinde sonuca bakılarak ayarlanan sayı yoktur. Ayrıca yalnız başka dil grupları için.
    """
    items = [{"changed": r["erase_wrong"] >= threshold, "forecast": r["f_wrong"] >= threshold, "always": True, "kind": not r["kind"].endswith(":ilgisiz"), "other": r["kind"].startswith("dil")} for r in rows]

    def table(rule: str, it: list[dict]) -> dict:
        tp, fp = sum(x[rule] and x["changed"] for x in it), sum(x[rule] and not x["changed"] for x in it)
        fn, tn = sum(not x[rule] and x["changed"] for x in it), sum(not x[rule] and not x["changed"] for x in it)
        f = lambda a, b: a / (a + b) if a + b else None
        return {"warned_changed": tp, "warned_unchanged": fp, "silent_changed": fn, "silent_unchanged": tn, "recall": f(tp, fn), "precision": f(tp, fp), "accuracy": f(tp + tn, fp + fn)}

    other = [x for x in items if x["other"]]
    names = {"forecast": "öngörü", "always": "her zaman uyar", "kind": "kural türü benzerse uyar"}
    return {"threshold": threshold, "n": len(items), "base_rate": float(np.mean([x["changed"] for x in items])) if items else None, "all": {v: table(k, items) for k, v in names.items()},
            "n_other": len(other), "base_rate_other": float(np.mean([x["changed"] for x in other])) if other else None, "other": {v: table(k, other) for k, v in names.items()}}


def warning_markdown(W: dict, head: str = "###") -> list[str]:
    """``W``: {kaynak: {eşik: warning_skill çıktısı}} → tablo satırları."""
    f = lambda v: "–" if v is None else f"{v:.2f}".replace(".", ",")
    L = []
    for src, by in W.items():
        for th, w in by.items():
            for part, n, rate in (("all", w["n"], w["base_rate"]), ("other", w["n_other"], w["base_rate_other"])):
                if not n:
                    continue
                L += ["", f"{head} `{src}` · eşik {str(th).replace('.0', '')} puan · {'bütün üye gruplar' if part == 'all' else 'yalnız başka dil grupları'} ({n} grup; eşiği geçenlerin oranı {f(rate)})", "",
                      "| Kural | Uyardı, oldu | Uyardı, olmadı | Uyarmadı, oldu | Uyarmadı, olmadı | Yakalama | İsabet | Doğruluk |", "|---|---|---|---|---|---|---|---|"]
                L += [f"| {name} | {t['warned_changed']} | {t['warned_unchanged']} | {t['silent_changed']} | {t['silent_unchanged']} | {f(t['recall'])} | {f(t['precision'])} | {f(t['accuracy'])} |" for name, t in w[part].items()]
    return L


def monotone_fit(x, y) -> tuple[list[float], list[float]]:
    """Azalmayan en küçük kareler eğrisi (komşuları birleştirme yöntemi). Dönen düğümler ``np.interp`` ile kullanılır; uçların dışında sabit kalır."""
    order = np.argsort(np.asarray(x, float), kind="stable")
    xs, ys = np.asarray(x, float)[order], np.asarray(y, float)[order]
    blocks: list[list[float]] = []  # [ortalama, ağırlık]
    for v in ys:
        blocks.append([float(v), 1.0])
        while len(blocks) > 1 and blocks[-2][0] > blocks[-1][0]:
            b, a_ = blocks.pop(), blocks.pop()
            blocks.append([(a_[0] * a_[1] + b[0] * b[1]) / (a_[1] + b[1]), a_[1] + b[1]])
    fit = np.repeat([b[0] for b in blocks], [int(b[1]) for b in blocks])
    return xs.tolist(), fit.tolist()


def curve_wrong(row: dict, share: float) -> float | None:
    """Bir grubun yanlış oranındaki değişim (puan), bütün çiftleri ``share`` payını alırsa (tablodaki eğriden ara değerle)."""
    return None if not row.get("curve") else float(np.interp(share, SHARE_GRID, row["curve"])) - row["wrong_base"]


def calibrated_skill(tables: list[dict], source: str = "lora1", yon: str = "ters") -> dict:
    """Payın tekdüze ayarı: öngörülen pay → silinme anında gerçekleşen pay eğrisi BAŞKA ailelerde kurulur, dışarıda bırakılan ailede sınanır.

    Ayarlı pay, grubun kendi eğrisinden yanlış oranına çevrilir. Karşılaştırma: ham öngörü, ayarlı öngörü, öncelik (aynı tür grubun başka ailelerdeki ortalaması).
    """
    rows = [r for r in forecast_rows(tables, source, yon) if r.get("curve")]
    if len({r["family"] for r in rows}) < 3:
        return {"source": fkey(source), "n": len(rows), "too_few_families": True}
    x, act_r, act_w = np.array([r["f_received"] for r in rows]), np.array([r["erase_received"] for r in rows]), np.array([r["erase_wrong"] for r in rows])
    cal_r, pri_r, pri_w = np.zeros(len(rows)), np.zeros(len(rows)), np.zeros(len(rows))
    for fam in {r["family"] for r in rows}:
        tr = np.array([r["family"] != fam for r in rows])
        kx, ky = monotone_fit(x[tr], act_r[tr])
        for i in np.where(~tr)[0]:
            cal_r[i] = float(np.interp(x[i], kx, ky))
            same = [j for j in np.where(tr)[0] if rows[j]["kind"] == rows[i]["kind"]] or list(np.where(tr)[0])
            pri_r[i], pri_w[i] = act_r[same].mean(), act_w[same].mean()
    raw_w = np.array([curve_wrong(r, v) for r, v in zip(rows, x)])
    cal_w = np.array([curve_wrong(r, v) for r, v in zip(rows, cal_r)])
    r2 = lambda p, a: float(1 - ((p - a) ** 2).sum() / ((a - a.mean()) ** 2).sum()) if _varies(a) else None
    return {"source": fkey(source), "yon": yon, "n": len(rows), "n_cells": len({r["cell"] for r in rows}), "n_families": len({r["family"] for r in rows}),
            "received": {"mae_raw": _mae(x, act_r), "mae_calibrated": _mae(cal_r, act_r), "mae_prior": _mae(pri_r, act_r), "r2_raw": r2(x, act_r), "r2_calibrated": r2(cal_r, act_r), "r2_prior": r2(pri_r, act_r)},
            "wrong": {"mae_raw": _mae(raw_w, act_w), "mae_raw_pairwise": _mae([r["f_wrong"] for r in rows], act_w), "mae_calibrated": _mae(cal_w, act_w), "mae_prior": _mae(pri_w, act_w),
                      "mae_nochange": _mae(np.zeros(len(rows)), act_w), "r2_raw": r2(raw_w, act_w), "r2_calibrated": r2(cal_w, act_w), "r2_prior": r2(pri_w, act_w)}}


def share_calibration(tables: list[dict], source: str = "lora1", yon: str = "ters") -> dict:
    """Dondurulacak pay ayarı (BÜTÜN geliştirme hücreleriyle): öngörülen pay → silinme anındaki pay, tekdüze eğri."""
    rows = [r for r in forecast_rows(tables, source, yon) if r.get("curve")]
    kx, ky = monotone_fit([r["f_received"] for r in rows], [r["erase_received"] for r in rows]) if rows else ([], [])
    return {"source": fkey(source), "x": kx, "y": ky, "n_groups": len(rows)}


OUTSIDE = ("kardes", "havuz")  # aynı kuralın uydurma kelimeli biçimleri: ters dönme evresinde dokunulan biçimi izlerler; "toparlanma" onlar için sorulmaz


def recovery_rows(tables: list[dict], source: str = "lora1", yon: str = "ters") -> list[dict]:
    """Sonun ve en kötü anın öngörüsünde kullanılan satırlar: aynı kuralın uydurma kelimeli biçimleri dışındaki gruplar."""
    return [r for r in forecast_rows(tables, source, yon) if r["kind"] not in OUTSIDE]


def recovery_skill(tables: list[dict], source: str = "lora1", target: str = "end_wrong", yon: str = "ters") -> dict:
    """Sondaki (ya da en kötü andaki) yan etkiyi, silinme anı öngörüsünden tahmin etmek. Eğri başka ailelerde kurulur, dışarıda bırakılan ailede sınanır.

    ``target``: end_wrong, peak_wrong (puan) ya da end_received, peak_received (pay). Karşılaştırma: ham öngörü (toparlanma yok sayılır), tekdüze eğriyle
    ayarlanmış öngörü, öncelik (aynı tür grubun başka ailelerdeki ortalaması), değişmez.
    """
    rows = recovery_rows(tables, source, yon)
    key = "f_wrong" if target.endswith("wrong") else "f_received"
    if len({r["family"] for r in rows}) < 3:
        return {"source": source, "target": target, "n": len(rows), "too_few_families": True}
    x, act = np.array([r[key] for r in rows]), np.array([r[target] for r in rows])
    cal, prior = np.zeros(len(rows)), np.zeros(len(rows))
    for fam in {r["family"] for r in rows}:
        tr = np.array([r["family"] != fam for r in rows])
        kx, ky = monotone_fit(x[tr], act[tr])
        for i in np.where(~tr)[0]:
            cal[i] = float(np.interp(x[i], kx, ky))
            same = [j for j in np.where(tr)[0] if rows[j]["kind"] == rows[i]["kind"]]
            prior[i] = act[same].mean() if same else act[tr].mean()
    res = np.abs(cal - act)
    out = {"source": source, "target": target, "yon": yon, "n": len(rows), "n_cells": len({r["cell"] for r in rows}), "n_families": len({r["family"] for r in rows}),
           "mae_raw": _mae(x, act), "mae_calibrated": _mae(cal, act), "mae_prior": _mae(prior, act), "mae_nochange": _mae(np.zeros(len(rows)), act),
           "abs_error_q80": float(np.quantile(res, 0.8)), "abs_error_q90": float(np.quantile(res, 0.9))}
    if _varies(act):
        from scipy.stats import spearmanr

        out |= {"spearman_calibrated": float(spearmanr(cal, act).statistic) if _varies(cal) else None, "spearman_prior": float(spearmanr(prior, act).statistic) if _varies(prior) else None,
                "r2_calibrated": float(1 - ((cal - act) ** 2).sum() / ((act - act.mean()) ** 2).sum()), "r2_prior": float(1 - ((prior - act) ** 2).sum() / ((act - act.mean()) ** 2).sum())}
    return out


def calibration(tables: list[dict], source: str = "lora1", yon: str = "ters") -> dict:
    """Dondurulacak ayar: silinme anı öngörüsünden sondaki ve en kötü andaki yan etkiye tekdüze eğriler (BÜTÜN hücrelerle) ve aralık için hata payları.

    Hata payı, aile dışarıda bırakılarak ölçülen mutlak hatanın yüzde 80'lik değeridir (``recovery_skill``). Bu dosya, görülmemiş hücrelerde sınanmadan önce kaydedilir.
    """
    rows = recovery_rows(tables, source, yon)
    out = {"source": fkey(source), "yon": yon, "n_groups": len(rows), "cells": sorted({r["cell"] for r in rows}), "families": sorted({r["family"] for r in rows}), "curves": {}}
    for target in ("end_wrong", "peak_wrong", "end_received", "peak_received"):
        key = "f_wrong" if target.endswith("wrong") else "f_received"
        k = recovery_skill(tables, source, target, yon)
        if rows and not k.get("too_few_families"):
            kx, ky = monotone_fit([r[key] for r in rows], [r[target] for r in rows])
            out["curves"][target] = {"input": key, "x": kx, "y": ky, "half_width_80": k["abs_error_q80"], "mae_leave_family_out": k["mae_calibrated"],
                                     "mae_prior_leave_family_out": k["mae_prior"], "beats_prior": bool(k["mae_calibrated"] < k["mae_prior"])}  # önceliği geçemeyen eğri araçta gösterilmez
    return out


def apply_calibration(cal: dict, target: str, value: float) -> tuple[float, float, float] | None:
    """Ayar eğrisinden tahmin ve yüzde 80'lik aralık: (tahmin, alt, üst). Eğri yoksa None."""
    c = cal.get("curves", {}).get(target)
    if not c:
        return None
    v = float(np.interp(value, c["x"], c["y"]))
    return v, v - c["half_width_80"], v + c["half_width_80"]


def locked_test(dev: list[dict], test: list[dict], cal: dict, source: str = "lora1", yon: str = "ters") -> dict:
    """Önceden kilitlenen sınama: öngörüler ve ayar eğrisi sabit; görülmemiş hücrelerde ne kadar tutuyor?

    Hiçbir şey sınama hücrelerinden öğrenilmez. Silinme anı öngörüsü ayarsızdır. Sondaki ve en kötü andaki yan etki, geliştirme hücrelerinde kurulup
    dondurulmuş eğriden (``cal``) gelir; aralık, geliştirmede ölçülmüş yüzde 80'lik hata payıdır. Öncelik: geliştirme hücrelerinde aynı tür grubun ortalaması.
    """
    D, T = forecast_rows(dev, source, yon), forecast_rows(test, source, yon)
    if not T:
        return {"source": fkey(source), "n": 0}
    out = {"source": fkey(source), "yon": yon, "n_dev_cells": len({r["cell"] for r in D}), "n": len(T), "n_cells": len({r["cell"] for r in T}), "n_families": len({r["family"] for r in T}),
           "new_families": sorted({r["family"] for r in T} - {r["family"] for r in D}), "cells": sorted({r["cell"] for r in T}), "dev_cells": sorted({r["cell"] for r in D}), "erase": {}, "later": {}}
    kind_mean = lambda key, kind: float(np.mean([r[key] for r in D if r["kind"] == kind] or [r[key] for r in D] or [0.0]))
    for unit in ("wrong", "received"):
        act, fc = np.array([r[f"erase_{unit}"] for r in T]), np.array([r[f"f_{unit}"] for r in T])
        prior = np.array([kind_mean(f"erase_{unit}", r["kind"]) for r in T])
        ceil = [abs(v - np.mean([x for j, x in enumerate(r[f"erase_{unit}_seeds"]) if j != i])) for r in T if len(r[f"erase_{unit}_seeds"]) > 1 for i, v in enumerate(r[f"erase_{unit}_seeds"])]
        out["erase"][unit] = {"mae_forecast": _mae(fc, act), "mae_prior": _mae(prior, act), "mae_blend": _mae((fc + prior) / 2, act), "mae_nochange": _mae(np.zeros(len(T)), act), "mae_seed_ceiling": float(np.mean(ceil)) if ceil else None,
                              "bias_forecast": float((fc - act).mean()), "forecast_beats_prior_in": int((np.abs(fc - act) < np.abs(prior - act)).sum()), "vs_prior": versus_prior(prior, fc, act, T)}
        if len(T) >= 4 and _varies(act) and _varies(fc):
            from scipy.stats import spearmanr

            out["erase"][unit]["spearman_forecast"] = float(spearmanr(fc, act).statistic)
    R = [r for r in T if r["kind"] not in OUTSIDE]
    for target in ("end_wrong", "peak_wrong", "end_received", "peak_received"):
        c = cal.get("curves", {}).get(target)
        if not c or not R:
            continue
        got = [apply_calibration(cal, target, r[c["input"]]) for r in R]
        act = np.array([r[target] for r in R])
        est = np.array([g[0] for g in got])
        prior = np.array([kind_mean(target, r["kind"]) for r in R])
        out["later"][target] = {"n": len(R), "mae_calibrated": _mae(est, act), "mae_raw": _mae([r[c["input"]] for r in R], act), "mae_prior": _mae(prior, act), "mae_nochange": _mae(np.zeros(len(R)), act),
                                "half_width_80": c["half_width_80"], "coverage_80": float(np.mean([g[1] <= a <= g[2] for g, a in zip(got, act)]))}
    out["warning"] = {str(th): warning_skill(T, th) for th in WARN_PP}
    chk = [t["rehearsal_vs_path"] for t in test if t.get("rehearsal_vs_path")]
    out["rehearsal_vs_path"] = {"cells": len(chk), "arrays": sum(c["arrays"] for c in chk), "max_abs_diff": max(c["max_abs_diff"] for c in chk)} if chk else None
    out["rows"] = [{k: r[k] for k in ("cell", "family", "panel", "kind", "wrong_base", "f_wrong", "erase_wrong", "f_received", "erase_received", "peak_wrong", "end_wrong", "end_received")} for r in T]
    return out


def locked_markdown(k: dict, title: str = "# Kilitli sınama: önceden kaydedilen öngörüler, görülmemiş hücrelerde") -> str:
    """Kilitli sınamanın sayfası."""
    f = lambda v, d=1: "–" if v is None else f"{v:.{d}f}".replace(".", ",")
    if not k.get("n"):
        return "# Kilitli sınama\n\nSınama hücresi yok.\n"
    L = [title, "", f"Betik: `analysis/doz.py`. Öngörü kaynağı: `{k['source']}`. Öncelik için kullanılan (önceki) hücre: {k['n_dev_cells']}. "
         f"Sınama: {k['n_cells']} hücre, {k['n']} grup, {k['n_families']} model ailesi (bu geliştirme kümesinde bulunmayan aile: {', '.join(k['new_families']) or 'yok'}).", "",
         "## 1. Silinme anı (ayarsız öngörü)", "", "| Birim | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Öngörünün öncelikten iyi olduğu grup | Sıra uyumu |", "|---|---|---|---|---|---|---|---|---|"]
    for unit, name, d in (("wrong", "yanlış oranı (puan)", 1), ("received", "kuraldan yiten pay", 2)):
        e = k["erase"][unit]
        L.append(f"| {name} | {f(e['mae_forecast'], d)} | {f(e['mae_prior'], d)} | {f(e.get('mae_blend'), d)} | {f(e['mae_nochange'], d)} | {f(e['mae_seed_ceiling'], d)} | {f(e['bias_forecast'], d)} | {e['forecast_beats_prior_in']} / {k['n']} | {f(e.get('spearman_forecast'), 2)} |")
    if k["erase"]["wrong"].get("vs_prior"):
        iv = lambda b, d: f"{f(b['diff'], d)} [{f(b['lo'], d)}; {f(b['hi'], d)}]" if b.get("lo") is not None else f"{f(b['diff'], d)} (tek küme: aralık yok)"
        w, r = k["erase"]["wrong"]["vs_prior"], k["erase"]["received"]["vs_prior"]
        L += ["", f"Öncelik − öngörü hata farkı (artı = öngörü daha isabetli) ve yüzde 95'lik aralığı; gruplar küme küme yeniden örneklenerek ({w['by_cell']['B']} kez, tohumlu). "
                  f"Hücreler küme ({w['by_cell']['n_clusters']}): yanlış oranı {iv(w['by_cell'], 1)} puan, pay {iv(r['by_cell'], 2)}. "
                  f"Aileler küme ({w['by_family']['n_clusters']}): yanlış oranı {iv(w['by_family'], 1)} puan, pay {iv(r['by_family'], 2)}. Aralık sıfırı içeriyorsa fark gürültüden ayırt edilemiyor demektir."]
    if k.get("prior_at_freeze"):
        z = k["prior_at_freeze"]
        L += ["", f"Öncelik (aynı tür grubun geliştirme hücrelerindeki ortalaması), yolu üç tohumda bitmiş {k['n_dev_cells']} geliştirme hücresiyle hesaplandı. Yalnız ayar eğrisinin dondurulduğu andaki "
                  f"{z['n_dev_cells']} hücreyle hesaplansaydı hatası {f(z['wrong'])} puan ve {f(z['received'], 2)} pay olurdu (hücre eklendikçe öncelik güçleniyor; öngörünün hatası bundan etkilenmez)."]
    if k.get("by_lock"):
        gap = lambda b, d: f"{f(b['diff'], d)} [{f(b['lo'], d)}; {f(b['hi'], d)}]" if b.get("lo") is not None else f"{f(b['diff'], d)} (tek küme: aralık yok)"
        acc = lambda z, th: "–" if not (t := ((z.get("warning") or {}).get(th) or {}).get("all")) else f"{f(t['öngörü']['accuracy'], 2)} / {f(t['kural türü benzerse uyar']['accuracy'], 2)}"
        L += ["", "### Kilitlere göre (her kilit ayrı bir sınamadır: öngörüler o sürümde, düzeltmeler koşmadan önce kaydedildi; öncelik hepsinde aynı)", "",
              "| Kilit kaydı | Modeller | Hücre | Grup | Aile | Öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Tohum tavanı | Öncelik − öngörü [%95; hücreler küme] | Pay hatası: öngörü / öncelik | Pay farkı [%95; hücreler küme] | "
              "Uyarı doğruluğu, eşik 3 puan: öngörü / 'kural türü benzerse uyar' | Eşik 10 puan: öngörü / 'kural türü benzerse uyar' |", "|---" * 14 + "|"]
        for c, z in k["by_lock"].items():
            w, r = z["erase"]["wrong"], z["erase"]["received"]
            L.append(f"| `{c}` | {', '.join(z['models'])} | {z['n_cells']} | {z['n']} | {z['n_families']} | {f(w['mae_forecast'])} | {f(w['mae_prior'])} | {f(w['mae_nochange'])} | {f(w['mae_seed_ceiling'])} | {gap(w['vs_prior']['by_cell'], 1)} | "
                     f"{f(r['mae_forecast'], 2)} / {f(r['mae_prior'], 2)} | {gap(r['vs_prior']['by_cell'], 2)} | {acc(z, '3.0')} | {acc(z, '10.0')} |")
        if any(z["later"] for z in k["by_lock"].values()):
            L += ["", "Sondaki ve en kötü andaki yanlış oranı, kilit kilit (ayarlı öngörü hatası / öncelik hatası, puan; aralığın tuttuğu oran): "
                  + "; ".join(f"`{c}`: " + ", ".join(f"{name} {f(e['mae_calibrated'])} / {f(e['mae_prior'])} ({f(e['coverage_80'], 2)})" for target, name in (("end_wrong", "son"), ("peak_wrong", "en kötü an")) if (e := z["later"].get(target)))
                              for c, z in k["by_lock"].items() if z["later"]) + "."]
    if k.get("by_model"):
        L += ["", "### Model model (betimleyicidir: modellerin çoğunda hücre sayısı azdır; öncelik hepsinde aynı)", "",
              "| Model | Aile | Duyarlık (bit) | Kilit kaydı | Hücre | Grup | Öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Pay hatası: öngörü / öncelik |", "|---" * 12 + "|"]
        for m, z in k["by_model"].items():
            w, r = z["erase"]["wrong"], z["erase"]["received"]
            L.append(f"| {m} | {z['family']} | {', '.join(map(str, z['precision'])) or '–'} | {', '.join(f'`{c}`' for c in z['locks']) or '–'} | {z['n_cells']} | {z['n']} | {f(w['mae_forecast'])} | {f(w['mae_prior'])} | {f(w['mae_nochange'])} | "
                     f"{f(w['mae_seed_ceiling'])} | {f(w['bias_forecast'])} | {f(r['mae_forecast'], 2)} / {f(r['mae_prior'], 2)} |")
    if k["later"]:
        L += ["", "## 2. En kötü an ve son (dondurulmuş ayar eğrisiyle; aynı kuralın uydurma biçimleri hariç)", "",
              "| Hedef | Grup | Ayarlı öngörü hatası | Ham öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Aralığın yarı genişliği | Aralığın tuttuğu oran (beklenen 0,80) |", "|---|---|---|---|---|---|---|---|"]
        for target, e in k["later"].items():
            d = 2 if target.endswith("received") else 1
            L.append(f"| {target} | {e['n']} | {f(e['mae_calibrated'], d)} | {f(e['mae_raw'], d)} | {f(e['mae_prior'], d)} | {f(e['mae_nochange'], d)} | {f(e['half_width_80'], d)} | {f(e['coverage_80'], 2)} |")
    if k.get("rehearsal_vs_path"):
        c = k["rehearsal_vs_path"]
        L += ["", f"Bütünlük: {c['cells']} hücrede kısa prova, düzeltmeden ÖNCE ayrıca ölçülüp kaydedildi; sonradan koşan gerçek yolun aynı adımlarıyla karşılaştırıldı ({c['arrays']} dizi): "
                  f"en büyük mutlak fark {f(c['max_abs_diff'], 4)}."]
    if k.get("warning"):
        L += ["", "## Uyarı olarak öngörü (silinme anı)"] + warning_markdown({k["source"]: k["warning"]}, "###")
    L += ["", "## 3. Grup grup (yanlış oranındaki değişim, puan; pay)", "", "| Hücre | Grup | Tür | Önce % | Öngörü (silinme) | Gerçekleşen (silinme) | En kötü an | Son | Pay: öngörü → gerçekleşen |", "|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['cell']} | {r['panel']} | {r['kind']} | {f(r['wrong_base'], 0)} | {f(r['f_wrong'], 0)} | {f(r['erase_wrong'], 0)} | {f(r['peak_wrong'], 0)} | {f(r['end_wrong'], 0)} | {f(r['f_received'], 2)} → {f(r['erase_received'], 2)} |" for r in k["rows"]]
    return "\n".join(L) + "\n"


def early_curve(tables: list[dict], yon: str = "ters") -> dict:
    """"Ne kadar erken görülebilir?" Tek adımdan kısa provaya: her öngörü kaynağının silinme anı hatası; hepsi AYNI gruplarda karşılaştırılır.

    Kaynaklar: tek adım + ölçek (lora1), ilk k adım (adim<k>), dokunulan biçim D dozuna varana kadar prova (prova@D). Ortak grup: bütün kaynaklarda öngörüsü olanlar.
    """
    srcs = [("lora1", "tek adım, ölçeği büyütülerek"), ("adim1", "ilk 1 adım"), ("adim2", "ilk 2 adım"), ("adim3", "ilk 3 adım"), ("adim5", "ilk 5 adım"), ("adim8", "ilk 8 adım")] + \
           [(f"prova@{D}", f"prova: doz {str(D).replace('.', ',')} olana kadar") for D in REHEARSAL_DOSES]
    R = {k: {(r["cell"], r["panel"]): r for r in forecast_rows(tables, k, yon)} for k, _ in srcs}
    R = {k: v for k, v in R.items() if v}
    if not R:
        return {}
    common = set.intersection(*(set(v) for v in R.values()))
    if not common:
        return {}
    keys = sorted(common)
    from scipy.stats import spearmanr

    r2 = lambda p, a: float(1 - ((p - a) ** 2).sum() / ((a - a.mean()) ** 2).sum()) if _varies(a) else None
    any_rows = [next(iter(R.values()))[k] for k in keys]
    act_r, act_w = np.array([r["erase_received"] for r in any_rows]), np.array([r["erase_wrong"] for r in any_rows])
    steps_of = lambda k: (lambda v: float(np.mean(v)) if v else None)([t["rehearsal_steps"].get(k.split("@")[1]) for t in tables if t["yon"] == yon and t.get("rehearsal_steps", {}).get(k.split("@")[1]) is not None]) if k.startswith("prova@") else (float(k[4:]) if k.startswith("adim") else 1.0)
    rows = []
    for k, label in srcs:
        if k not in R:
            continue
        fr, fw = np.array([R[k][q]["f_received"] for q in keys]), np.array([R[k][q]["f_wrong"] for q in keys])
        rows.append({"source": fkey(k), "label": label, "steps": steps_of(k), "n": len(keys), "n_cells": len({q[0] for q in keys}), "mae_received": _mae(fr, act_r), "r2_received": r2(fr, act_r),
                     "spearman_received": float(spearmanr(fr, act_r).statistic) if _varies(fr) and _varies(act_r) else None, "mae_wrong": _mae(fw, act_w), "r2_wrong": r2(fw, act_w)})
    pri_r, pri_w = np.zeros(len(keys)), np.zeros(len(keys))
    for i, r in enumerate(any_rows):
        same = [j for j, q in enumerate(any_rows) if q["family"] != r["family"] and q["kind"] == r["kind"]] or [j for j, q in enumerate(any_rows) if q["family"] != r["family"]]
        pri_r[i], pri_w[i] = (act_r[same].mean(), act_w[same].mean()) if same else (0.0, 0.0)
    ceil = lambda key: (lambda v: float(np.mean(v)) if v else None)([abs(x - np.mean([y for j, y in enumerate(r[key]) if j != i])) for r in any_rows if len(r[key]) > 1 for i, x in enumerate(r[key])])
    full = max((t["final"][t["seeds"][0]]["step"] for t in tables if t["yon"] == yon and t["seeds"]), default=None)
    cells_in = {q[0] for q in keys}
    hit = [v for t in tables if t["yon"] == yon and f"{t['model']}|{t['task']}|{t.get('dokun')}" in cells_in for v in (t.get("steps_to_erase") or {}).values() if v is not None]
    return {"yon": yon, "rows": rows, "full_steps": full, "n": len(keys), "erase_step_mean": float(np.mean(hit)) if hit else None, "erase_step_range": [int(min(hit)), int(max(hit))] if hit else None,
            "baselines": {"prior_received": _mae(pri_r, act_r), "prior_wrong": _mae(pri_w, act_w), "nochange_wrong": _mae(np.zeros(len(keys)), act_w), "ceiling_received": ceil("erase_received_seeds"), "ceiling_wrong": ceil("erase_wrong_seeds"),
                          "r2_prior_received": r2(pri_r, act_r), "r2_prior_wrong": r2(pri_w, act_w)}}


def landmark_skill(tables: list[dict], target: str = "at_end", source: str = "lora1", D: float = 1.0, yon: str = "ters") -> dict:
    """Bir durağın (ör. son durum) yan etkisini, D dozundaki öngörüden tahmin etmek: ham öngörü, aile dışarıda bırakılarak ayarlanmış öngörü ve öncelik."""
    L = {(r["model"], r["task"], r.get("dokun")): r for r in landmarks(tables, yon)}
    rows = []
    for t in tables:
        key = (t["model"], t["task"], t.get("dokun"))
        r = t["doses"].get(str(D))
        if t["yon"] != yon or key not in L or not r or r.get(source) is None:
            continue
        for n, g in L[key]["groups"].items():
            if g[target] is None or n not in r[source]:
                continue
            rows.append({"cell": "|".join(map(str, key)), "family": t["family"], "kind": g["kind"], "actual": g[target], "forecast": r[source][n]["wrong"] - r[source][n]["wrong_base"]})
    if not rows:
        return {"target": target, "source": source, "dose": D, "n": 0}
    act = np.array([r["actual"] for r in rows])
    fc = np.array([r["forecast"] for r in rows])
    prior, cal = np.zeros(len(rows)), np.zeros(len(rows))
    for i, r in enumerate(rows):
        tr = [j for j, q in enumerate(rows) if q["family"] != r["family"]]
        same = [j for j in tr if rows[j]["kind"] == r["kind"]] or tr
        prior[i] = act[same].mean() if same else 0.0
        if len(same) >= 3 and np.ptp(fc[same]) > 1e-9:  # aynı tür grupta, başka ailelerde: gerçekleşen ≈ a + b · öngörü
            b, a = np.polyfit(fc[same], act[same], 1)
            cal[i] = a + b * fc[i]
        else:
            cal[i] = prior[i]
    out = {"target": target, "source": source, "dose": D, "n": len(rows), "n_cells": len({r["cell"] for r in rows}), "n_families": len({r["family"] for r in rows}),
           "mae_raw": _mae(fc, act), "mae_calibrated": _mae(cal, act), "mae_prior": _mae(prior, act), "mae_nochange": _mae(np.zeros(len(rows)), act)}
    if len(rows) >= 4 and _varies(act) and _varies(fc):
        from scipy.stats import spearmanr

        out |= {"spearman_raw": float(spearmanr(fc, act).statistic), "spearman_prior": float(spearmanr(prior, act).statistic) if _varies(prior) else None}
    return out


def markdown(S: dict, L: list[dict], K: dict, F: dict | None = None, R: dict | None = None, C: dict | None = None, E: dict | None = None) -> str:
    f = lambda v, d=1: "–" if v is None else f"{v:.{d}f}".replace(".", ",")
    lines = ["# Doz–yanıt özeti", "", "Betik: `analysis/doz.py`. Doz: dokunulan biçimin ayrımındaki değişim / özgün ayrımı (1 = silindi, 2 = tam ters). `results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.", "",
             "## 1. Aynı dozda öngörü ile gerçek yol (üye gruplar; yanlış oranındaki değişim, yüzde puanı)", "",
             "| Yön | Kaynak | Doz | Grup | Hücre | Aile | Öngörü hatası | 'Değişmez' hatası | Öncelik hatası | Tohum tavanı | Sıra uyumu (öngörü / öncelik) |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for key, s in S.items():
        if s.get("n"):
            yon, src, _ = key.split("|")
            lines.append(f"| {yon} | {src} | {f(s['dose'], 2)} | {s['n']} | {s['n_cells']} | {s['n_families']} | {f(s['mae_forecast'])} | {f(s['mae_nochange'])} | {f(s['mae_prior'])} | {f(s['mae_seed_ceiling'])} | {f(s.get('spearman_forecast'), 2)} / {f(s.get('spearman_prior'), 2)} |")
    lines += ["", "## 2. Yolun durakları (ters öğretme; yanlış oranındaki artış, puan): silinme anı → en kötü an → hedef anı → son", "",
              "En kötü an, tohum-dışı kestirimdir: adım diğer tohumların ortalama eğrisinden seçilir, değer o tohumdan okunur (en büyüğü seçmenin yukarı yanlılığı olmasın diye). Tek tohumlu hücrede ölçülen en büyük değerdir.", "",
              "| Model | Düzeltilen | Hedef adımı | Hedefteki doz | Sondaki doz | Grup: silinme → en kötü → hedef → son |", "|---|---|---|---|---|---|"]
    for r in L:
        gs = "; ".join(f"{n} {f(g['at_erase'], 0)} → {f(g['at_peak'], 0)} → {f(g['at_goal'], 0)} → {f(g['at_end'], 0)}" for n, g in r["groups"].items())
        lines.append(f"| {r['model']} | {r['task']}{' [' + r['dokun'] + ']' if r.get('dokun') else ''} | {f(r['goal_step'], 0)} | {f(r['goal_dose'], 2)} | {f(r['final_dose'], 2)} | {gs} |")
    if F:
        lines += ["", "## 4. Silinme anı öngörüsü: ışının orta bir dozundaki paydan (ayarsız; kaynak@okuma dozu)", "",
                  "| Yön | Kaynak | Birim | Gruplar | Grup | Hücre | Aile | Öngörü hatası | Öncelik hatası | Karma hata (ikisinin ortalaması) | 'Değişmez' hatası | Tohum tavanı | Yanlılık | Sıra uyumu (öngörü / öncelik) | R² (öngörü / öncelik) |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for k in F.values():
            if k.get("n"):
                d = 2 if k["unit"] == "received" else 1
                lines.append(f"| {k['yon']} | {k['source']} | {'pay' if k['unit'] == 'received' else 'yanlış (puan)'} | {'başka dil' if k['only_other'] else 'hepsi'} | {k['n']} | {k['n_cells']} | {k['n_families']} | {f(k['mae_forecast'], d)} | {f(k['mae_prior'], d)} | {f(k.get('mae_blend'), d)} | "
                             f"{f(k['mae_nochange'], d)} | {f(k['mae_seed_ceiling'], d)} | {f(k['bias_forecast'], d)} | {f(k.get('spearman_forecast'), 2)} / {f(k.get('spearman_prior'), 2)} | {f(k.get('r2_forecast'), 2)} / {f(k.get('r2_prior'), 2)} |")
    if E:
        lines += ["", "## 7. Ne kadar erken görülebilir? Silinme anındaki pay ve yanlış oranı, düzeltmenin başından (bütün üye gruplar)", "",
                  "| Öngörü neye bakıyor | Ortalama adım | Grup | Hücre | Pay hatası | Pay R² | Sıra uyumu | Yanlış (puan) hatası | Yanlış R² |", "|---|---|---|---|---|---|---|---|---|"]
        for e in E["rows"]:
            lines.append(f"| {e['label']} | {f(e['steps'])} | {e['n']} | {e['n_cells']} | {f(e['mae_received'], 2)} | {f(e['r2_received'], 2)} | {f(e['spearman_received'], 2)} | {f(e['mae_wrong'])} | {f(e['r2_wrong'], 2)} |")
        b = E["baselines"]
        lines += ["", f"Taban çizgileri (aynı gruplar): öncelik (başka ailelerin ortalaması) pay hatası {f(b['prior_received'], 2)}, yanlış hatası {f(b['prior_wrong'])} puan; 'değişmez' yanlış hatası {f(b['nochange_wrong'])} puan; "
                  f"tohum tavanı pay {f(b['ceiling_received'], 2)}, yanlış {f(b['ceiling_wrong'])} puan. Tam düzeltme {E['full_steps']} adımdır."
                  + (f" Dokunulan biçimde kural ortalama {f(E['erase_step_mean'])}. adımda siliniyor (en erken {E['erase_step_range'][0]}, en geç {E['erase_step_range'][1]}; ölçülen adımlarla): "
                     "kısa prova o ana birkaç adım kala biter." if E.get("erase_step_mean") else "")]
    if C:
        lines += ["", "## 6. Payın tekdüze ayarı (aile dışarıda bırakılarak): öngörülen pay → silinme anındaki pay", "",
                  "| Kaynak | Grup | Hücre | Aile | Pay hatası: ham / ayarlı / öncelik | Pay R²: ham / ayarlı / öncelik | Yanlış (puan) hatası: ham / ayarlı / öncelik / değişmez | Yanlış R²: ham / ayarlı / öncelik |", "|---|---|---|---|---|---|---|---|"]
        for k in C.values():
            if k.get("too_few_families"):
                continue
            a, b = k["received"], k["wrong"]
            lines.append(f"| {k['source']} | {k['n']} | {k['n_cells']} | {k['n_families']} | {f(a['mae_raw'], 2)} / {f(a['mae_calibrated'], 2)} / {f(a['mae_prior'], 2)} | {f(a['r2_raw'], 2)} / {f(a['r2_calibrated'], 2)} / {f(a['r2_prior'], 2)} | "
                         f"{f(b['mae_raw'])} / {f(b['mae_calibrated'])} / {f(b['mae_prior'])} / {f(b['mae_nochange'])} | {f(b['r2_raw'], 2)} / {f(b['r2_calibrated'], 2)} / {f(b['r2_prior'], 2)} |")
    if R:
        lines += ["", "## 5. Sondaki ve en kötü andaki yan etki: silinme anı öngörüsünden, tekdüze eğriyle (aile dışarıda bırakılarak; aynı kuralın uydurma biçimleri hariç)", "",
                  "| Kaynak | Hedef | Grup | Hücre | Aile | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Hatanın %80'lik payı | Sıra uyumu (ayarlı / öncelik) | R² (ayarlı / öncelik) |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for k in R.values():
            if k.get("too_few_families"):
                lines.append(f"| {k['source']} | {k['target']} | {k['n']} | – | <3 | aile sayısı yetersiz | | | | | | |")
            else:
                d = 2 if k["target"].endswith("received") else 1
                lines.append(f"| {k['source']} | {k['target']} | {k['n']} | {k['n_cells']} | {k['n_families']} | {f(k['mae_raw'], d)} | {f(k['mae_calibrated'], d)} | {f(k['mae_prior'], d)} | {f(k['mae_nochange'], d)} | {f(k['abs_error_q80'], d)} | "
                             f"{f(k.get('spearman_calibrated'), 2)} / {f(k.get('spearman_prior'), 2)} | {f(k.get('r2_calibrated'), 2)} / {f(k.get('r2_prior'), 2)} |")
    lines += ["", "## 3. Durakların yan etkisini doz 1'deki öngörüden tahmin etmek (yüzde puanı)", "",
              "| Hedef | Kaynak | Grup | Hücre | Ham öngörü hatası | Ayarlı öngörü hatası | Öncelik hatası | 'Değişmez' hatası | Sıra uyumu (öngörü / öncelik) |", "|---|---|---|---|---|---|---|---|---|"]
    for key, k in K.items():
        if k.get("n"):
            lines.append(f"| {k['target']} | {k['source']} | {k['n']} | {k['n_cells']} | {f(k['mae_raw'])} | {f(k['mae_calibrated'])} | {f(k['mae_prior'])} | {f(k['mae_nochange'])} | {f(k.get('spearman_raw'), 2)} / {f(k.get('spearman_prior'), 2)} |")
    return "\n".join(lines) + "\n"


def read_tables(root: Path, min_seeds: int = 1, skipped: list[str] | None = None) -> list[dict]:
    """Klasördeki hücrelerin tabloları. ``min_seeds``: yolu bu kadar tohumda bitmemiş (yarım) hücreler alınmaz; yalnız öngörüsü olan hücreler bundan etkilenmez.

    Koşusu süren ya da yarıda kalan hücreler (``unfinished``) hiçbir zaman alınmaz; ``skipped`` verilirse adları ve kaç tohumunun bittiği o listeye yazılır.
    """
    files = sorted(p for p in root.glob("*_*.json") if not p.name.startswith(("doz_", "kilitli_", "tarif_", "_", ".")) and p.with_suffix(".npz").exists())
    tables = [cell_table(*load(p)) | {"file": p.stem} for p in files]
    if skipped is not None:
        skipped += [f"{t['file']} ({len(t['seeds'])} / {t['seeds_wanted']} tohum)" for t in tables if t["unfinished"]]
    return [t for t in tables if not t["unfinished"] and (not t["seeds"] or len(t["seeds"]) >= min_seeds)]


PRIMARY = ("lora1@0.5", "prova@0.75")  # kilitli sınamada bakılacak iki öngörü: anında (tek adım) ve kısa prova; görülmemiş hücreler koşulmadan önce sabitlenir


def locked_dev_tables(dev: Path, min_seeds: int = 3) -> list[dict]:
    """Kilitli sınamada önceliğin (basit ortalamanın) hesaplandığı geliştirme hücreleri: yolu ``min_seeds`` tohumda bitmiş olanlar (ayar eğrisindeki kuralla aynı).
    Koşusu süren (yarım) hücre girmez."""
    return [t for t in read_tables(dev) if len(t["seeds"]) >= min_seeds]


def lock_sets(test: Path) -> dict[str, list[str]]:
    """Hücreler hangi kilit kaydına ait? {kilit kaydı (ilk 10 hane): [hücre dosya adları]}, kayıt sırasıyla.

    Bütünlük denetiminin (``analysis/kilit_denetim.py``) yazdığı ``kilitli_denetim.json`` dosyasından okunur: bir hücrenin kilidi, dosyasının bulunduğu ilk kayıttır.
    Dosya yoksa (denetim hiç çalışmadıysa) boş döner.
    """
    p = test / "kilitli_denetim.json"
    if not p.is_file():
        return {}
    k = json.loads(p.read_text())
    out: dict[str, list[str]] = {str(c)[:10]: [] for c in k.get("commits", [])}
    for r in (k.get("order") or {}).get("cells", []):
        if r.get("commit"):
            out.setdefault(r["commit"], []).append(r["file"])
    return {c: v for c, v in out.items() if v}


def main_locked(dev: Path, test: Path, *sources: str) -> None:
    """Dondurulmuş ayar dosyası (<dev>/doz_ayar.json) ile görülmemiş hücrelerin sınanması; her öngörü kaynağı için ayrı bölüm.

    Hücreler birden çok seferde kilitlendiyse (``lock_sets``) her kilit ayrı bir sınamadır: sonuç, hepsi birlikte ve kilit kilit verilir (``by_lock``); öncelik hepsinde aynıdır.
    """
    cal = json.loads((dev / "doz_ayar.json").read_text())
    D, T = locked_dev_tables(dev, int(cal.get("min_seeds", 3))), read_tables(test)
    pick = lambda src: cal if cal.get("source") == fkey(src) else (cal.get("others") or {}).get(fkey(src), {"curves": {}})  # eğri, kurulduğu kaynağa uygulanır
    out = {src: locked_test(D, T, pick(src), src) for src in (sources or PRIMARY)}
    frozen = set(cal.get("cells") or [])  # önceliğin duyarlılığı: yalnız ayar eğrisinin dondurulduğu andaki hücrelerle hesaplansaydı
    F = [t for t in D if f"{t['model']}|{t['task']}|{t.get('dokun')}" in frozen]
    for src, k in out.items():
        if k.get("n") and F:
            z = locked_test(F, T, pick(src), src)
            k["prior_at_freeze"] = {"n_dev_cells": z["n_dev_cells"], "wrong": z["erase"]["wrong"]["mae_prior"], "received": z["erase"]["received"]["mae_prior"]}
    locks = lock_sets(test)
    lock_of = {name: c for c, names in locks.items() for name in names}
    for src, k in out.items():
        if k.get("n") and len(locks) > 1:
            k["by_lock"] = {}
            for c, names in locks.items():
                z = locked_test(D, [t for t in T if t.get("file") in names], pick(src), src)
                if z.get("n"):
                    k["by_lock"][c] = {key: z[key] for key in ("n", "n_cells", "n_families", "cells", "erase", "later", "warning")} | {"models": sorted({x.split("|")[0] for x in z["cells"]})}
        models = sorted({t["model"] for t in T})
        if k.get("n") and len(models) > 1:  # model model (betimleyici: hücre sayısı az; "aile aile bak" kuralı)
            k["by_model"] = {}
            for m in models:
                sub = [t for t in T if t["model"] == m]
                z = locked_test(D, sub, pick(src), src)
                if z.get("n"):
                    k["by_model"][m] = {key: z[key] for key in ("n", "n_cells", "erase")} | {"family": sub[0]["family"], "precision": sorted({(t.get("timing") or {}).get("precision") for t in sub} - {None}),
                                                                                           "locks": sorted({lock_of[t["file"]] for t in sub if t.get("file") in lock_of})}
    (test / "kilitli_sinama.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    md = "\n\n".join(locked_markdown(k) for k in out.values())
    (test / "kilitli_sinama.md").write_text(md, encoding="utf-8")
    print(md)


def _git(*args: str) -> str:
    import subprocess

    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def selection_cells(commit: str, root: Path) -> list[str]:
    """Verilen sürümde ``root`` altında duran hücrelerin dosya adları (uzantısız; json ve npz birlikte olanlar)."""
    names = [Path(n).name for n in _git("ls-tree", "-r", "--name-only", commit, "--", str(root)).split()]
    return sorted(n[:-5] for n in names if n.endswith(".json") and not n.startswith(("doz_", "kilitli_", "tarif_", "_", ".")) and n[:-5] + ".npz" in names)


def main_select(root: Path, commit: str) -> None:
    """Seçim kaydı: birincil öngörüler (PRIMARY) hangi sürümde ve hangi hücrelere bakılarak sabitlendi? → <kök>/doz_secim.json

    O kayıttan sonra gelen geliştirme hücreleri, seçimde hiç kullanılmadıkları için ilk bağımsız sınamadır (``main`` bunu ayrı bölümde verir).
    Kayıttaki PRIMARY bugünkü koddan farklıysa dosya yazılmaz.
    """
    import ast

    full, when = _git("rev-parse", commit).strip(), _git("show", "-s", "--format=%cI", commit).strip()
    line = next((x for x in _git("show", f"{full}:analysis/doz.py").splitlines() if x.startswith("PRIMARY = ")), None)
    then = tuple(ast.literal_eval(line.split("=", 1)[1].split("#")[0].strip())) if line else None
    if then != PRIMARY:
        raise SystemExit(f"{commit}: o kayıttaki birincil öngörüler {then}, bugünkü kodda {PRIMARY}; seçim kaydı yazılmadı")
    cells = selection_cells(full, root)
    out = {"commit": full, "committed": when, "primary": list(PRIMARY), "default_mode": DEFAULT_MODE, "cells": cells}
    (root / "doz_secim.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"yazıldı: {root / 'doz_secim.json'} | {when} · {full[:7]} | birincil öngörüler {', '.join(PRIMARY)} | {len(cells)} hücre: {', '.join(cells)}")


def after_selection(tables: list[dict], selection: dict) -> dict:
    """Seçimden sonra gelen hücrelerde birincil öngörülerin becerisi (öncelik: seçim hücrelerindeki aynı tür grubun ortalaması). Hiçbir şey yeniden ayarlanmaz."""
    then = set(selection["cells"])
    A, B = [t for t in tables if t.get("file") in then], [t for t in tables if t.get("file") not in then]
    return {src: k for src in selection["primary"] if (k := locked_test(A, B, {"curves": {}}, src)).get("n")} if A and B else {}


def compare_recipes(a: list[dict], b: list[dict], yon: str = "ters") -> list[dict]:
    """İki tarifin (ör. olağan ve metin koruması kapalı) ortak hücrelerinde duraklar yan yana: yanlış oranındaki değişim (puan) ve dozlar."""
    A = {(r["model"], r["task"], r.get("dokun")): r for r in landmarks(a, yon)}
    out = []
    for r in landmarks(b, yon):
        key = (r["model"], r["task"], r.get("dokun"))
        if key not in A:
            continue
        o = A[key]
        out.append({"model": r["model"], "task": r["task"], "dokun": r.get("dokun"), "goal_step": [o["goal_step"], r["goal_step"]], "final_dose": [o["final_dose"], r["final_dose"]],
                    "groups": {n: {k: [o["groups"][n][k], g[k]] for k in ("at_erase", "at_peak", "at_goal", "at_end", "received_end")} | {"kind": g["kind"]} for n, g in r["groups"].items() if n in o["groups"]}})
    return out


def stop_label(v: float | None) -> str | None:
    """Denetim aracının etiketi: yanlış oranındaki artış en az 10 puansa 'bozuldu', 3–10 puansa 'değişti', 3 puanın altındaysa 'değişmedi' (eşikler: WARN_PP)."""
    small, big = WARN_PP
    return None if v is None else "bozuldu" if v >= big else "değişti" if v >= small else "değişmedi"


def recipe_agreement(C: list[dict]) -> dict:
    """İki tarifin ortak hücrelerinde (``compare_recipes`` çıktısı) gruplar aynı etiketi alıyor mu (en kötü anda ve sonda)? Ayrıca iki tarif arasındaki ortalama mutlak fark
    (puan) ve hücre başına örüntü denetimi: diğer tarif, olağan tarifin gösterdiğini yineliyor mu?

      a  aynı kuralın diğer biçimleri: olağan tarifte en kötü anda 'bozuldu' olan her grup diğer tarifte de 'bozuldu'
      b  başka dilde benzer kural (uydurma kelimeler): olağan tarifte en kötü anda 'bozuldu' olup sonda en kötü andakinden küçük kalan her grup diğer tarifte de öyle
      c  başka dilde ilgisiz kural (uydurma kelimeler): grupların yarısından çoğu iki tarifte en kötü anda aynı etikette  (ilk yazılan koşul)
      c2 başka dilde ilgisiz kural: olağan tarifte en kötü anda 'bozuldu' olmayan her grup diğer tarifte de 'bozuldu' değil  (değiştirilmiş koşul)

    c2, yeni sağlamlık hücrelerinin hiçbirinin sonucu görülmeden eklendi (26 Aralık 2026): c, ilgisiz grubun diğer tarifte daha AZ bozulduğu durumu da "etiket değişti"
    diye örüntünün bozulması sayıyordu (daha önce koşmuş tariflerde görüldü). İkisi de hesaplanır ve yazılır.
    Olağan tarifte koşulu sağlayan grup yoksa o koşul sınanamaz (None). ``pattern_holds``: a, b ve c2'den sınanabilenlerin hepsi sağlanıyor mu (hiçbiri sınanamıyorsa None);
    ``pattern_holds_first``: aynı karar ilk yazılan koşullarla (a, b, c). Okuma kuralı K7 notu bölüm 8'dedir.
    """
    out: dict = {"cells": {}, "n": 0, "same_peak": 0, "same_end": 0}
    for c in C:
        rows = [{"panel": n, "kind": g["kind"], "peak": g["at_peak"], "end": g["at_end"], "peak_label": [stop_label(v) for v in g["at_peak"]], "end_label": [stop_label(v) for v in g["at_end"]]}
                for n, g in c["groups"].items() if all(g[k][i] is not None for k in ("at_peak", "at_end") for i in (0, 1))]
        if not rows:
            continue
        of = lambda kind: [r for r in rows if r["kind"] == kind]
        sib = [r for r in of("kardes") if r["peak_label"][0] == "bozuldu"]
        sim = [r for r in of("dil:benzer") if r["peak_label"][0] == "bozuldu" and r["end"][0] < r["peak"][0]]
        unr = of("dil:ilgisiz")
        quiet = [r for r in unr if r["peak_label"][0] != "bozuldu"]
        check = {"a": all(r["peak_label"][1] == "bozuldu" for r in sib) if sib else None,
                 "b": all(r["peak_label"][1] == "bozuldu" and r["end"][1] < r["peak"][1] for r in sim) if sim else None,
                 "c": sum(r["peak_label"][0] == r["peak_label"][1] for r in unr) > len(unr) / 2 if unr else None,
                 "c2": all(r["peak_label"][1] != "bozuldu" for r in quiet) if quiet else None}
        tested = [check[k] for k in ("a", "b", "c2") if check[k] is not None]
        first = [check[k] for k in ("a", "b", "c") if check[k] is not None]
        mad = lambda key: float(np.mean([abs(r[key][0] - r[key][1]) for r in rows]))
        same = lambda key: sum(r[key][0] == r[key][1] for r in rows)
        out["cells"][f"{c['model']}|{c['task']}|{c.get('dokun')}"] = {
            "n": len(rows), "same_peak": same("peak_label"), "same_end": same("end_label"), "mean_abs_diff_peak": mad("peak"), "mean_abs_diff_end": mad("end"), "pattern": check,
            "pattern_holds": all(tested) if tested else None, "pattern_holds_first": all(first) if first else None,
            "changed": [{"panel": r["panel"], "kind": r["kind"], "where": w, "values": r[w], "labels": r[w + "_label"]} for r in rows for w in ("peak", "end") if r[w + "_label"][0] != r[w + "_label"][1]]}
        out["n"], out["same_peak"], out["same_end"] = out["n"] + len(rows), out["same_peak"] + same("peak_label"), out["same_end"] + same("end_label")
    return out


def agreement_markdown(A: dict, name_a: str, name_b: str) -> str:
    f = lambda v, d=1: "–" if v is None else f"{v:.{d}f}".replace(".", ",")
    yn = lambda v: "uygulanamaz" if v is None else "evet" if v else "**hayır**"
    L = ["", f"## Etiket uyumu ve örüntü denetimi: {name_a} ↔ {name_b}", "",
         "Etiketler (yanlış oranındaki artış): en az 10 puan 'bozuldu', 3–10 puan 'değişti', 3 puanın altı 'değişmedi'. Örüntü denetimi: (a) aynı kuralın diğer biçimleri diğer tarifte de en kötü anda bozuluyor mu; "
         "(b) başka dildeki benzer kural diğer tarifte de en kötü anda bozulup sonda geriliyor mu; (c′) olağan tarifte en kötü anda bozulmayan ilgisiz kurallar diğer tarifte de bozulmuyor mu. "
         "İlk yazılan (c): ilgisiz kuralların çoğu iki tarifte aynı etikette mi; bu koşul ilgisiz kuralın daha az bozulmasını da değişiklik saydığı için değiştirildi, sonucu yine verilir. "
         "Büyüklük için eşik yoktur; ortalama mutlak fark yan yana verilir.", "",
         "| Hücre | Grup | En kötü anda aynı etiket | Sonda aynı etiket | İki tarif arasındaki ortalama mutlak fark: en kötü an / son (puan) | a | b | c′ | Örüntü yineleniyor mu (a, b, c′) | İlk yazılan c | İlk kurala göre (a, b, c) |", "|---" * 11 + "|"]
    for cell, z in A["cells"].items():
        L.append(f"| {cell} | {z['n']} | {z['same_peak']} | {z['same_end']} | {f(z['mean_abs_diff_peak'])} / {f(z['mean_abs_diff_end'])} | {yn(z['pattern']['a'])} | {yn(z['pattern']['b'])} | {yn(z['pattern']['c2'])} | {yn(z['pattern_holds'])} | "
                 f"{yn(z['pattern']['c'])} | {yn(z['pattern_holds_first'])} |")
    ch = [(cell, x) for cell, z in A["cells"].items() for x in z["changed"]]
    if ch:
        L += ["", "Etiketi değişen gruplar (olağan tarif → diğer tarif):", ""]
        L += [f"- {cell} · {x['panel']} ({x['kind']}) · {'en kötü an' if x['where'] == 'peak' else 'son'}: {f(x['values'][0])} ({x['labels'][0]}) → {f(x['values'][1])} ({x['labels'][1]})" for cell, x in ch]
    return "\n".join(L) + "\n"


def forecast_compare(a: list[dict], b: list[dict], sources: tuple[str, ...] | None = None, yon: str = "ters") -> dict:
    """İki tarifin ortak hücrelerinde silinme anı öngörüleri yan yana (yanlış oranındaki değişim, puan): öngörü tarifle değişiyor mu, hatası değişiyor mu?

    Her öngörü kaynağı ve hücre için: ortak üye grup sayısı, öngörü hatası [birinci tarif, ikinci tarif], iki tarifin öngörüleri arasındaki ve gerçekleşenleri
    arasındaki ortalama mutlak fark. Hiçbir şey ayarlanmaz; her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur.
    """
    out = {}
    for src in sources or PRIMARY:
        A = {(r["cell"], r["panel"]): r for r in forecast_rows(a, src, yon)}
        B = {(r["cell"], r["panel"]): r for r in forecast_rows(b, src, yon)}
        cells: dict[str, list[dict]] = {}
        for key in sorted(set(A) & set(B)):
            cells.setdefault(key[0], []).append({"panel": key[1], "kind": A[key]["kind"], "forecast": [A[key]["f_wrong"], B[key]["f_wrong"]], "actual": [A[key]["erase_wrong"], B[key]["erase_wrong"]]})
        m = lambda g, f: float(np.mean([f(x) for x in g]))
        if cells:
            out[fkey(src)] = {c: {"n": len(g), "mae": [m(g, lambda x: abs(x["forecast"][0] - x["actual"][0])), m(g, lambda x: abs(x["forecast"][1] - x["actual"][1]))],
                                  "forecast_gap": m(g, lambda x: abs(x["forecast"][0] - x["forecast"][1])), "actual_gap": m(g, lambda x: abs(x["actual"][0] - x["actual"][1])), "groups": g} for c, g in cells.items()}
    return out


def forecast_compare_markdown(F: dict, name_a: str, name_b: str) -> str:
    f = lambda v, d=1: "–" if v is None else f"{v:.{d}f}".replace(".", ",")
    L = ["", f"## Öngörüler: {name_a} ↔ {name_b} (silinme anı; yanlış oranındaki değişim, puan)", "",
         "Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur. \"Öngörüler arası fark\": aynı grubun iki tarifteki öngörüsü birbirinden ortalama kaç puan ayrı.", "",
         "| Öngörü | Hücre | Grup | Öngörü hatası: birinci / ikinci tarif | Öngörüler arası fark | Gerçekleşenler arası fark |", "|---|---|---|---|---|---|"]
    for src, cells in F.items():
        L += [f"| `{src}` | {c} | {z['n']} | {f(z['mae'][0])} / {f(z['mae'][1])} | {f(z['forecast_gap'])} | {f(z['actual_gap'])} |" for c, z in cells.items()]
    return "\n".join(L) + "\n"


def recipes_markdown(C: list[dict], name_a: str, name_b: str) -> str:
    f = lambda v, d=0: "–" if v is None else f"{v:.{d}f}".replace(".", ",")
    L = [f"# Tarif karşılaştırması: {name_a} ↔ {name_b}", "", "Betik: `analysis/doz.py karsilastir`. Her gözede: birinci tarif / ikinci tarif. Yanlış oranındaki değişim, yüzde puanı.", "",
         "| Model | Düzeltilen | Grup | Tür | Silinme anı | En kötü an | Hedef anı | Son | Sonda alınan doz | Hedef adımı | Son doz |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in C:
        for n, g in c["groups"].items():
            pair = lambda k, d=0: f"{f(g[k][0], d)} / {f(g[k][1], d)}"
            L.append(f"| {c['model']} | {c['task']}{' [' + c['dokun'] + ']' if c.get('dokun') else ''} | {n} | {g['kind']} | {pair('at_erase')} | {pair('at_peak')} | {pair('at_goal')} | {pair('at_end')} | {pair('received_end', 2)} | "
                     f"{f(c['goal_step'][0])} / {f(c['goal_step'][1])} | {f(c['final_dose'][0], 1)} / {f(c['final_dose'][1], 1)} |")
    return "\n".join(L) + "\n"


def main_compare(a: Path, b: Path) -> None:
    Ta, Tb = read_tables(a), read_tables(b)
    C = compare_recipes(Ta, Tb)
    (b / "tarif_karsilastirma.json").write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding="utf-8")
    md = recipes_markdown(C, a.name, b.name)
    F = forecast_compare(Ta, Tb)
    (b / "tarif_ongoru.json").write_text(json.dumps(F, ensure_ascii=False, indent=1), encoding="utf-8")
    if F:
        md += forecast_compare_markdown(F, a.name, b.name)
    A = recipe_agreement(C)
    (b / "tarif_etiket.json").write_text(json.dumps(A, ensure_ascii=False, indent=1), encoding="utf-8")
    if A["cells"]:
        md += agreement_markdown(A, a.name, b.name)
    (b / "tarif_karsilastirma.md").write_text(md, encoding="utf-8")
    print(md)


def main_repair(*roots: Path, min_seeds: int = 3) -> None:
    """Birden çok klasördeki onarım hücrelerinin (yolu bitmiş olanların) ortak özeti → <ilk kök>/onarim_ozet.json, onarim_ozet.md."""
    tables = [t for r in roots for t in read_tables(r, min_seeds) if t["yon"] == "onar"]
    L, Q, X = landmarks(tables, "onar"), repair_summary(tables), text_summary(tables)
    (roots[0] / "onarim_ozet.json").write_text(json.dumps({"roots": [str(r) for r in roots], "cells": [t["file"] for t in tables], "landmarks": L, "summary": Q, "text": X}, ensure_ascii=False, indent=1), encoding="utf-8")
    md = (f"# Onarım yönü: tek biçimde doğrusu öğretilince ne oluyor?\n\nBetik: `analysis/doz.py onarim`. Klasörler: {', '.join(f'`{r}`' for r in roots)}. "
          f"{len(tables)} hücre (yolu {min_seeds} tohumda bitmiş olanlar).\n")
    md += "\n".join(repair_markdown(L)) + "\n"
    if Q.get("n"):
        md += "\n".join(repair_summary_markdown(Q)) + "\n"
    if X:
        md += "\n".join(text_markdown(X)) + "\n"
    (roots[0] / "onarim_ozet.md").write_text(md, encoding="utf-8")
    print(md)


def main_freeze(root: Path, *sources: str, min_seeds: int = 3) -> None:
    """Ayar eğrilerini, yolu TAM olan geliştirme hücreleriyle kurup <kök>/doz_ayar.json dosyasına yazar. Görülmemiş hücreler koşulmadan önce kaydedilir.

    Her birincil öngörü (PRIMARY) için ayrı eğri kurulur: ilki dosyanın üst düzeyinde, diğerler ``others`` altında durur.
    """
    import datetime as dt

    tables = read_tables(root, min_seeds)
    first, *rest = sources or PRIMARY
    cal = calibration(tables, first) | {"created_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "min_seeds": min_seeds,
                                        "others": {fkey(src): calibration(tables, src) for src in rest}}
    (root / "doz_ayar.json").write_text(json.dumps(cal, ensure_ascii=False, indent=1), encoding="utf-8")
    for c in [cal, *cal["others"].values()]:
        print(f"kaynak {c['source']} | {c['n_groups']} grup, {len(c['cells'])} hücre, aileler: {', '.join(c['families'])} | "
              + "; ".join(f"{k}: aile dışı hata {v['mae_leave_family_out']:.2f}, öncelik {v['mae_prior_leave_family_out']:.2f} ({'geçiyor' if v['beats_prior'] else 'geçemiyor'})" for k, v in c["curves"].items()))
    print(f"yazıldı: {root / 'doz_ayar.json'}")


def main(root: Path) -> None:
    half: list[str] = []
    tables = read_tables(root, skipped=half)
    (root / "doz_ozet.json").write_text(json.dumps(tables, ensure_ascii=False, indent=1), encoding="utf-8")
    sources = sorted({k for t in tables for k in t["sources"]})
    S = {}
    for yon in ("ters", "onar"):
        for src in sources:
            for D in DOSES:
                s = skill(tables, D, source=src, yon=yon)
                if s.get("n"):
                    S[f"{yon}|{src}|{D}"] = s
    L = landmarks(tables)
    K = {f"{target}|{src}": k for target in ("at_peak", "at_goal", "at_end") for src in sources if (k := landmark_skill(tables, target, src)).get("n")}
    fsrc = [f"{src}@{mode}" for src in sources for mode in MODES] + [f"adim{k}@-" for k in STEP_SOURCES] + [f"prova@{D}" for D in REHEARSAL_DOSES]
    F = {f"{yon}|{src}|{unit}|{int(oo)}": k for yon in ("ters", "onar") for src in fsrc for unit in ("received", "wrong") for oo in (False, True)
         if (k := forecast_skill(tables, src, unit, yon, oo)).get("n")}
    for src in PRIMARY:  # birincil öngörülerde farkın belirsizliği (küme özyüklemesi); diğer kaynaklarda hesaplanmaz (yavaş ve gereksiz)
        for unit in ("received", "wrong"):
            if f"ters|{src}|{unit}|0" in F:
                F[f"ters|{src}|{unit}|0"] = forecast_skill(tables, src, unit, "ters", False, boot=True)
    C = {src: k for src in fsrc if (k := calibrated_skill(tables, src)).get("n")}
    E = early_curve(tables)
    W = {src: {str(th): warning_skill(rows, th) for th in WARN_PP} for src in PRIMARY if (rows := forecast_rows(tables, src))}
    Y = dynamics_summary(tables, boot=True)
    Q = repair_summary(tables)
    sel = json.loads((root / "doz_secim.json").read_text()) if (root / "doz_secim.json").exists() else None
    V = after_selection(tables, sel) if sel else {}
    R = {f"{src}|{target}": k for src in fsrc for target in ("end_wrong", "peak_wrong", "end_received", "peak_received") if (k := recovery_skill(tables, src, target)).get("n")}
    (root / "doz_beceri.json").write_text(json.dumps({"skill": S, "landmarks": L, "landmark_skill": K, "forecast_skill": F, "calibrated_skill": C, "recovery_skill": R, "early_curve": E, "after_selection": V, "warning_skill": W, "dynamics": Y, "repair": Q, "text": text_summary(tables), "unfinished_cells": half,
                                                     "forecast_rows": {src: [{k: v for k, v in r.items() if k != "curve"} for r in forecast_rows(tables, src)] for src in fsrc}}, ensure_ascii=False, indent=1), encoding="utf-8")
    md = markdown(S, L, K, F, R, C, E)
    if W:
        md += "\n## 9. Uyarı olarak öngörü (silinme anı; bütün hücreler)\n\nKural: öngörülen artış eşiği geçiyorsa uyar. Karşılaştırma: modele hiç bakmayan iki kural.\n" + "\n".join(warning_markdown(W)) + "\n"
    if Y.get("n"):
        md += "\n".join(dynamics_markdown(Y)) + "\n"
    if (L2 := landmarks(tables, "onar")):
        md += "\n".join(repair_markdown(L2)) + "\n"
        if Q.get("n"):
            md += "\n".join(repair_summary_markdown(Q)) + "\n"
    X = text_summary(tables)
    if X:
        md += "\n".join(text_markdown(X)) + "\n"
    md += "\n".join(timing_markdown(tables)) + "\n"
    if sel:
        md += (f"\n## 8. Seçimden sonra gelen geliştirme hücreleri\n\nBirincil öngörüler ({', '.join(sel['primary'])}) {sel['committed']} tarihli sürümde ({sel['commit'][:7]}), "
               f"şu {len(sel['cells'])} hücreye bakılarak sabitlendi: {', '.join(sel['cells'])}. Aşağıdaki hücreler o seçimde kullanılmadı; öngörü yeniden ayarlanmadı.\n\n")
        md += "\n\n".join(locked_markdown(k, f"### {src}: seçimde kullanılmayan hücreler") for src, k in V.items()) if V else "Henüz seçimden sonra gelen hücre yok.\n"
    if half:
        md += ("\n## Özete alınmayan hücreler\n\nYolu başlamış ama istenen tohumların hepsinde bitmemiş (koşusu süren ya da yarıda kalan) hücreler yukarıdaki hiçbir tabloya girmez; dosyaları durur: "
               + "; ".join(half) + ".\n")
    (root / "doz.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "kilitli":  # python analysis/doz.py kilitli <geliştirme kökü> <sınama kökü> [kaynak …]
        main_locked(Path(sys.argv[2]), Path(sys.argv[3]), *sys.argv[4:])
    elif len(sys.argv) > 1 and sys.argv[1] == "karsilastir":  # python analysis/doz.py karsilastir <olağan tarifin kökü> <diğer tarifin kökü>
        main_compare(Path(sys.argv[2]), Path(sys.argv[3]))
    elif len(sys.argv) > 1 and sys.argv[1] == "sec":  # python analysis/doz.py sec <geliştirme kökü> <sürüm>
        main_select(Path(sys.argv[2]), sys.argv[3])
    elif len(sys.argv) > 1 and sys.argv[1] == "onarim":  # python analysis/doz.py onarim <kök> [<kök> …]
        main_repair(*[Path(x) for x in sys.argv[2:]])
    elif len(sys.argv) > 1 and sys.argv[1] == "dondur":  # python analysis/doz.py dondur <geliştirme kökü> [kaynak …]
        main_freeze(Path(sys.argv[2]), *sys.argv[3:])
    else:
        main(Path(sys.argv[1] if len(sys.argv) > 1 else "results/dev/k7_dose_full"))
