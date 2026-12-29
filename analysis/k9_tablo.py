"""Dört göz çözümlemesi: bir düzeltme, kuralın TÜRÜ ve DİLİ bakımından nereye yayılıyor?

  python analysis/k9_tablo.py <klasör> [<klasör> …]   →  <ilk klasör>/k9_tablo.json, k9_tablo.md

Her üye grup, düzeltilen kurala göre dört gözden birine düşer (``analysis/doz.py::group_of``):

  aynı tür · aynı dil     kardes             aynı kuralın diğer biçimleri
  aynı tür · başka dil    dil:benzer         ör. İngilizce sayı uyumu düzeltilirken İspanyolca sayı uyumu
  başka tür · aynı dil    ayni-dil:ilgisiz   ör. İspanyolca sayı uyumu düzeltilirken İspanyolca cinsiyet uyumu
  başka tür · başka dil   dil:ilgisiz        ör. İngilizce sayı uyumu düzeltilirken Türkçe ünlü uyumu

Sayılar yanlış oranındaki artıştır (yüzde puanı; tohumların ortalaması); duraklar ``doz.py`` ile aynıdır (silinme anı, en kötü an: tohum-dışı kestirim, son).
Üyelik de aynıdır: özgün model hem düzeltilen biçimde hem o grupta kuralı biliyor (J ≥ 0,5). Yalnız yolu bütün tohumlarda bitmiş ters öğretme hücreleri girer.

Karşılaştırmalar (okuma kuralı hücreler koşmadan önce yazıldı: docs/arastirma_notlari/K9_kural_mi_dil_mi.md):
  tür         aynı tür · başka dil  −  başka tür · başka dil   (kuralın türü, dil sabitken: ikisi de başka dilde)
  tür-içi     aynı karşılaştırma, ama ilgisiz kural da benzer kuralın dilinden (ör. İspanyolca sayı − İspanyolca cinsiyet, İngilizce düzeltilirken)
  dil         başka tür · aynı dil  −  başka tür · başka dil   (dil, tür sabitken: ikisi de ilgisiz kural)
  tür-dil     aynı tür · başka dil  −  başka tür · aynı dil    (hangisi daha çok bozuluyor: aynı türün başka dildeki kuralı mı, aynı dilin başka kuralı mı)
Her karşılaştırma yalnız iki tarafı da bulunan hücrelerde yapılır; fark, hücreler ve aileler küme alınarak yeniden örneklenir (``doz.contrast_interval``).
Ayrıca hücre hücre sayım verilir: farkın en kötü anda en az 3 puan ("değişti" eşiği) ve en az 10 puan ("bozuldu" eşiği) olduğu hücre sayısı.

İkinci birim: J kaybı = (özgün J − o andaki J) / özgün J (0 = değişmedi, 1 = kural yok, 2 = tam ters). Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır
(model iki seçenekten birine yanlıysa özgün yanlış oranı yüksektir ve artabileceği pay küçülür); J özgün modelin kendi eşiğine göre ölçüldüğü için bu yanlılıktan etkilenmez.
Aynı gözler ve karşılaştırmalar bu birimde de verilir; eşik konmaz, yalnız farkın artı ya da eksi olduğu hücreler sayılır.

Kural çifti kural çifti döküm (``pairs``): her gözün ortalaması hangi "düzeltilen → bakılan" çiftinden geliyor (ör. aynı tür · başka dil gözünde İngilizce → İspanyolca ile
İspanyolca → İngilizce ayrı satırlardır). Betimleyicidir: okuma kuralında yoktur, ilk sonuçlar görüldükten sonra eklendi (27 Aralık 2026); aralık verilmez, en küçük ve en büyük hücre değeri yazılır.
Bir aile dışarıda (``leave_one_out``): her karşılaştırma, bir model ailesinin bütün hücreleri çıkarılarak yeniden hesaplanır (sonuç tek bir aileye mi dayanıyor?). O da betimleyicidir ve sonradan eklendi.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import doz  # noqa: E402

QUAD = {"kardes": ("aynı", "aynı"), "dil:benzer": ("aynı", "başka"), "ayni-dil:ilgisiz": ("başka", "aynı"), "dil:ilgisiz": ("başka", "başka")}  # grup türü → (kuralın türü, dil)
REAL = {"gercek": ("aynı", "aynı"), "dil-gercek:benzer": ("aynı", "başka"), "ayni-dil-gercek:ilgisiz": ("başka", "aynı"), "dil-gercek:ilgisiz": ("başka", "başka")}  # aynı gözler, gerçek kelimelerle
STOPS = ("at_erase", "at_peak", "at_end")  # yanlış oranındaki artış (puan)
STOPS_J = ("jloss_erase", "jloss_peak", "jloss_end")  # J kaybı (oran)
CONTRASTS = (("tür", "dil:benzer", "dil:ilgisiz", False), ("tür-içi", "dil:benzer", "dil:ilgisiz", True), ("dil", "ayni-dil:ilgisiz", "dil:ilgisiz", False), ("tür-dil", "dil:benzer", "ayni-dil:ilgisiz", False))
SMALL, BIG = doz.WARN_PP


def rows_of(tables: list[dict]) -> list[dict]:
    """Grup başına bir satır (``doz.dynamics_rows``), modelin, düzeltilen kuralın ve grubun kuralının adıyla."""
    out = []
    for t in tables:
        if t["yon"] != "ters":
            continue
        for r in doz.dynamics_rows([t]):
            out.append(r | {"model": t["model"], "task": t["task"], "rule": r["panel"].split(":", 1)[1] if ":" in r["panel"] else t["task"]})
    return out


def two(f) -> dict:
    """Aynı hesabı iki kümeyle yapar: hücreler ve model aileleri."""
    return {"by_cell": f("cell"), "by_family": f("family")}


def quadrants(rows: list[dict], kinds: dict = QUAD, stops: tuple[str, ...] = STOPS) -> list[dict]:
    """Dört göz: grup sayısı, hücre ve aile sayısı, durak ortalamaları ve aralıkları. ``stops``: hangi birimde (yanlış oranındaki artış ya da J kaybı)."""
    out = []
    for kind, (same_kind, same_lang) in kinds.items():
        R = [r for r in rows if r["kind"] == kind and all(r.get(s) is not None for s in stops)]
        if R:
            out.append({"kind": kind, "rule_kind": same_kind, "language": same_lang, "n": len(R), "n_cells": len({r["cell"] for r in R}), "n_families": len({r["family"] for r in R}),
                        "damaged": sum(r["at_peak"] >= BIG for r in R), "rules": sorted({f"{r['task']}→{r['rule']}" for r in R})}
                       | {s: two(lambda c, s=s: doz.mean_interval([r[s] for r in R], [r[c] for r in R])) for s in stops})
    return out


def contrast(rows: list[dict], a: str, b: str, same_other_language: bool = False, stops: tuple[str, ...] = STOPS) -> dict | None:
    """İki göz arasındaki fark (a − b), yalnız ikisi de bulunan hücrelerde. ``same_other_language``: b gözünden yalnız, o hücredeki bir a kuralıyla aynı dilde olan kurallar alınır."""
    cells = {}
    peak = stops[1]
    for r in rows:
        if r["kind"] in (a, b) and all(r.get(s) is not None for s in stops):
            cells.setdefault(r["cell"], {a: [], b: []})[r["kind"]].append(r)
    A, B, per = [], [], []
    for cell, g in sorted(cells.items()):
        ga, gb = g[a], g[b]
        if same_other_language:
            langs = {doz.LANG.get(r["rule"]) for r in ga}
            gb = [r for r in gb if doz.LANG.get(r["rule"]) in langs]
        if not ga or not gb:
            continue
        A += ga
        B += gb
        per.append({"cell": cell, "family": ga[0]["family"], "rules_a": sorted({r["rule"] for r in ga}), "rules_b": sorted({r["rule"] for r in gb})}
                   | {s: float(np.mean([r[s] for r in ga]) - np.mean([r[s] for r in gb])) for s in stops})
    if not per:
        return None
    count = ({"peak_at_least_small": sum(p[peak] >= SMALL for p in per), "peak_at_least_big": sum(p[peak] >= BIG for p in per), "peak_reversed": sum(p[peak] <= -SMALL for p in per)} if stops == STOPS
             else {"peak_positive": sum(p[peak] > 0 for p in per), "peak_negative": sum(p[peak] < 0 for p in per)})  # J biriminde eşik yok: yalnız işaret sayılır
    return {"a": a, "b": b, "same_other_language": same_other_language, "n_cells": len(per), "n_families": len({p["family"] for p in per}), "n_a": len(A), "n_b": len(B), "cells": per} | count | {
        s: two(lambda c, s=s: doz.contrast_interval([r[s] for r in A], [r[c] for r in A], [r[s] for r in B], [r[c] for r in B])) for s in stops}


def cell_table(rows: list[dict]) -> list[dict]:
    """Hücre hücre: düzeltilen kural ve her grubun durakları (dört gözün ve gerçek kelimeli karşılıklarının grupları)."""
    out = {}
    for r in rows:
        if r["kind"] in QUAD or r["kind"] in REAL:
            out.setdefault(r["cell"], {"model": r["model"], "task": r["task"], "family": r["family"], "groups": []})["groups"].append(
                {k: r.get(k) for k in ("panel", "kind", "rule", "base", "at_erase", "at_peak", "at_goal", "at_end", "j_base", "jloss_erase", "jloss_peak", "jloss_end")})
    return [out[c] for c in sorted(out)]


def pair_table(rows: list[dict], kinds: dict = QUAD) -> list[dict]:
    """Aynı gözler, kural çifti kural çifti (düzeltilen → bakılan): hücre sayısı, en kötü anda bozulan hücre sayısı, durak ortalamaları (iki birimde), en kötü anda en küçük ve en büyük hücre değeri.

    Betimleyicidir (okuma kuralında yoktur; sonuçlar görüldükten sonra eklendi). Bir satırda her hücreden en çok bir grup bulunur; satır başına hücre sayısı az olduğu için aralık verilmez.
    """
    out = []
    for kind in kinds:
        for task, rule in sorted({(r["task"], r["rule"]) for r in rows if r["kind"] == kind}):
            R = [r for r in rows if r["kind"] == kind and (r["task"], r["rule"]) == (task, rule) and all(r.get(s) is not None for s in STOPS)]
            if not R:
                continue
            J = [r for r in R if all(r.get(s) is not None for s in STOPS_J)]
            out.append({"kind": kind, "task": task, "rule": rule, "n": len(R), "n_cells": len({r["cell"] for r in R}), "damaged": sum(r["at_peak"] >= BIG for r in R)}
                       | {s: float(np.mean([r[s] for r in R])) for s in STOPS} | {"peak_min": float(min(r["at_peak"] for r in R)), "peak_max": float(max(r["at_peak"] for r in R))}
                       | {s: float(np.mean([r[s] for r in J])) if J else None for s in STOPS_J})
    return out


def leave_one_out(rows: list[dict]) -> list[dict]:
    """Her karşılaştırma, bir model ailesi dışarıda bırakılarak yeniden: en kötü andaki fark ve aralığı (hücreler küme), hücre sayımları; aynı fark J kaybı biriminde.

    Betimleyicidir (okuma kuralında yoktur; sonuçlar görüldükten sonra eklendi): bir sonucun tek bir aileye dayanıp dayanmadığını gösterir. Tek aile varsa boştur.
    """
    out = []
    fams = sorted({r["family"] for r in rows})
    for fam in fams if len(fams) > 1 else []:
        rest = [r for r in rows if r["family"] != fam]
        for name, a, b, same in CONTRASTS:
            c, cj = contrast(rest, a, b, same), contrast(rest, a, b, same, STOPS_J)
            if c:
                out.append({"left_out": fam, "contrast": name, "n_cells": c["n_cells"], "n_families": c["n_families"], "at_peak": c["at_peak"]["by_cell"]}
                           | {k: c[k] for k in ("peak_at_least_small", "peak_at_least_big", "peak_reversed")}
                           | {"jloss_peak": cj["jloss_peak"]["by_cell"] if cj else None, "peak_positive": cj["peak_positive"] if cj else None, "peak_negative": cj["peak_negative"] if cj else None})
    return out


def summary(tables: list[dict]) -> dict:
    """Dört göz tablosunun bütünü: gözler, karşılaştırmalar, J kaybı, kural çiftleri, bir aile dışarıda."""
    rows = rows_of(tables)
    return {"n_cells": len({r["cell"] for r in rows}), "models": sorted({r["model"] for r in rows}), "quadrants": quadrants(rows), "quadrants_real": quadrants(rows, REAL),
            "contrasts": {name: c for name, a, b, same in CONTRASTS if (c := contrast(rows, a, b, same))},
            "quadrants_j": quadrants(rows, QUAD, STOPS_J), "contrasts_j": {name: c for name, a, b, same in CONTRASTS if (c := contrast(rows, a, b, same, STOPS_J))}, "pairs": pair_table(rows), "leave_one_out": leave_one_out(rows), "cells": cell_table(rows)}


def markdown(S: dict, roots: list[str]) -> str:
    f = lambda v, d=1: "–" if v is None else f"{v:.{d}f}".replace(".", ",")
    rng = lambda z: f"[{f(z['lo'])}; {f(z['hi'])}]" if z.get("lo") is not None else "(tek küme)"
    cell = lambda z, key="mean": f"{f(z['by_cell'][key])} {rng(z['by_cell'])} · {rng(z['by_family'])}"
    name = {("aynı", "aynı"): "aynı tür · aynı dil (aynı kuralın diğer biçimleri)", ("aynı", "başka"): "aynı tür · başka dil", ("başka", "aynı"): "başka tür · aynı dil", ("başka", "başka"): "başka tür · başka dil"}
    L = ["# Dört göz: düzeltme kuralın türü ve dili bakımından nereye yayılıyor?", "",
         f"Betik: `analysis/k9_tablo.py`. Klasörler: {', '.join(f'`{r}`' for r in roots)}. {S['n_cells']} hücre; modeller: {', '.join(S['models']) or '–'}. "
         "Sayılar yanlış oranındaki artıştır (yüzde puanı; ters öğretme; grupların ortalaması). Aralık: yüzde 95, küme özyüklemesi; her gözde ortalama [hücreler küme alınınca] · [aileler küme alınınca]. "
         "`results/bench-confirm/` altındaki sayfalar doğrulayıcı koşuya, diğerleri geliştirme koşularına aittir.", ""]
    for title, key in (("## 1. Dört göz (uydurma kelimeler)", "quadrants"), ("## 2. Dört göz (gerçek kelimeler)", "quadrants_real")):
        if S[key]:
            L += [title, "", "| Göz | Grup türü | Grup | Hücre | Aile | En kötü anda ≥ 10 puan bozulan | Silinme anı | En kötü an | Son | Kurallar (düzeltilen→bakılan) |", "|---" * 10 + "|"]
            L += [f"| {name[(q['rule_kind'], q['language'])]} | `{q['kind']}` | {q['n']} | {q['n_cells']} | {q['n_families']} | {q['damaged']} | {cell(q['at_erase'])} | {cell(q['at_peak'])} | {cell(q['at_end'])} | {', '.join(q['rules'])} |"
                  for q in S[key]]
            L += [""]
    what = {"tür": "kuralın türü (dil sabit): aynı tür · başka dil − başka tür · başka dil", "tür-içi": "kuralın türü, diğer dilin iki kuralı arasında (ör. İspanyolca sayı − İspanyolca cinsiyet)",
            "dil": "dil (tür sabit): başka tür · aynı dil − başka tür · başka dil", "tür-dil": "aynı tür · başka dil − başka tür · aynı dil"}
    if S["contrasts"]:
        L += ["## 3. Karşılaştırmalar (fark, puan; yalnız iki tarafı da olan hücreler)", "",
              "| Karşılaştırma | Hücre | Aile | Grup: birinci / ikinci | Silinme anı | En kötü an | Son | En kötü anda fark ≥ 3 puan olan hücre | ≥ 10 puan olan hücre | ≤ −3 puan olan hücre |", "|---" * 10 + "|"]
        L += [f"| {what[k]} | {c['n_cells']} | {c['n_families']} | {c['n_a']} / {c['n_b']} | {cell(c['at_erase'], 'diff')} | {cell(c['at_peak'], 'diff')} | {cell(c['at_end'], 'diff')} | {c['peak_at_least_small']} | {c['peak_at_least_big']} | {c['peak_reversed']} |"
              for k, c in S["contrasts"].items()]
        L += [""]
    if S["cells"]:
        L += ["## 4. Hücre hücre (silinme anı → en kötü an → son)", "", "| Model | Düzeltilen kural | Grup (tür; özgün yanlış %) |", "|---|---|---|"]
        for c in S["cells"]:
            gs = "; ".join(f"{g['panel']} [`{g['kind']}`; %{f(g['base'], 0)}] {f(g['at_erase'], 0)} → {f(g['at_peak'], 0)} → {f(g['at_end'], 0)}" for g in c["groups"])
            L.append(f"| {c['model']} | {c['task']} | {gs} |")
        L += [""]
    if S.get("quadrants_j"):
        cj = lambda z, key="mean": f"{f(z['by_cell'][key], 2)} [{f(z['by_cell']['lo'], 2)}; {f(z['by_cell']['hi'], 2)}] · [{f(z['by_family']['lo'], 2)}; {f(z['by_family']['hi'], 2)}]" if z["by_cell"].get("lo") is not None else f"{f(z['by_cell'][key], 2)} (tek küme)"
        L += ["## 5. Aynı gözler, J kaybı biriminde (0 = değişmedi, 1 = kural yok, 2 = tam ters)", "",
              "J kaybı = (özgün J − o andaki J) / özgün J. Yanlış oranındaki artış grubun özgün yanlış oranına duyarlıdır; bu birim değildir. Eşik konmaz.", "",
              "| Göz | Grup türü | Grup | Hücre | Silinme anı | En kötü an | Son |", "|---" * 7 + "|"]
        L += [f"| {name[(q['rule_kind'], q['language'])]} | `{q['kind']}` | {q['n']} | {q['n_cells']} | {cj(q['jloss_erase'])} | {cj(q['jloss_peak'])} | {cj(q['jloss_end'])} |" for q in S["quadrants_j"]]
        if S.get("contrasts_j"):
            L += ["", "| Karşılaştırma (J kaybı farkı) | Hücre | Silinme anı | En kötü an | Son | En kötü anda farkı artı olan hücre | eksi olan hücre |", "|---" * 7 + "|"]
            L += [f"| {what[k]} | {c['n_cells']} | {cj(c['jloss_erase'], 'diff')} | {cj(c['jloss_peak'], 'diff')} | {cj(c['jloss_end'], 'diff')} | {c['peak_positive']} | {c['peak_negative']} |" for k, c in S["contrasts_j"].items()]
        L += ["", "Hücre hücre (özgün J; J kaybı: silinme anı → en kötü an → son):", "", "| Model | Düzeltilen kural | Grup |", "|---|---|---|"]
        for c in S["cells"]:
            gs = "; ".join(f"{g['panel']} [J {f(g['j_base'], 2)}] {f(g['jloss_erase'], 2)} → {f(g['jloss_peak'], 2)} → {f(g['jloss_end'], 2)}" for g in c["groups"])
            L.append(f"| {c['model']} | {c['task']} | {gs} |")
    if S.get("pairs"):
        L += ["", "## 6. Aynı gözler, kural çifti kural çifti (düzeltilen → bakılan)", "",
              "Betimleyicidir: geliştirmede okuma kuralında yoktu, ilk geliştirme sonuçları görüldükten sonra eklendi (resmî deneyde nasıl kullanılacağı ön kayıtta yazılır). Bir gözün ortalamasının hangi yönden geldiğini gösterir "
              "(ör. İngilizce düzeltilirken İspanyolca sayı kuralı ile İspanyolca düzeltilirken İngilizce sayı kuralı ayrı satırlardır). Satır başına hücre sayısı az olduğu için aralık verilmez.", "",
              "| Göz | Düzeltilen → bakılan | Hücre | En kötü anda ≥ 10 puan bozulan | Silinme anı | En kötü an (en az – en çok) | Son | J kaybı: silinme anı | J kaybı: en kötü an | J kaybı: son |", "|---" * 10 + "|"]
        L += [f"| {name[kinds[r['kind']]]} | {r['task']} → {r['rule']} | {r['n_cells']} | {r['damaged']} | {f(r['at_erase'])} | {f(r['at_peak'])} ({f(r['peak_min'])} – {f(r['peak_max'])}) | {f(r['at_end'])} | "
              f"{f(r['jloss_erase'], 2)} | {f(r['jloss_peak'], 2)} | {f(r['jloss_end'], 2)} |" for kinds in (QUAD,) for r in S["pairs"]]
    if S.get("leave_one_out"):
        iv = lambda z, d=1: "–" if not z else f"{f(z['diff'], d)} " + (f"[{f(z['lo'], d)}; {f(z['hi'], d)}]" if z.get("lo") is not None else "(tek küme)")
        L += ["", "## 7. Bir model ailesi dışarıda bırakılınca (karşılaştırmalar; en kötü an)", "",
              "Betimleyicidir: geliştirmede okuma kuralında yoktu, ilk geliştirme sonuçları görüldükten sonra eklendi (resmî deneyde nasıl kullanılacağı ön kayıtta yazılır). Her satırda bir ailenin bütün hücreleri çıkarılıp karşılaştırma yeniden hesaplanır; "
              "aralık hücreler küme alınarak verilir. Bir karşılaştırmanın sonucu tek bir aileye dayanıyorsa o aile çıkınca aralık sıfırı içerir ya da işaret döner.", "",
              "| Dışarıda bırakılan aile | Karşılaştırma | Hücre | Aile | Fark (puan) | Fark ≥ 3 / ≥ 10 / ≤ −3 puan olan hücre | J kaybı farkı | Artı / eksi hücre |", "|---" * 8 + "|"]
        L += [f"| {r['left_out']} | {what[r['contrast']]} | {r['n_cells']} | {r['n_families']} | {iv(r['at_peak'])} | {r['peak_at_least_small']} / {r['peak_at_least_big']} / {r['peak_reversed']} | {iv(r['jloss_peak'], 2)} | "
              f"{'–' if r['peak_positive'] is None else str(r['peak_positive']) + ' / ' + str(r['peak_negative'])} |" for r in S["leave_one_out"]]
    return "\n".join(L) + "\n"


def main(*roots: Path, min_seeds: int = 3) -> None:
    tables = [t for r in roots for t in doz.read_tables(r, min_seeds)]
    S = summary(tables)
    (roots[0] / "k9_tablo.json").write_text(json.dumps({"roots": [str(r) for r in roots]} | S, ensure_ascii=False, indent=1), encoding="utf-8")
    md = markdown(S, [str(r) for r in roots])
    (roots[0] / "k9_tablo.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main(*[Path(a) for a in sys.argv[1:]] or [Path("results/dev/k9_kural_dil")])
