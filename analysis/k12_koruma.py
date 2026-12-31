"""K12 okuması: korumalı tarif yan etkiyi azalttı mı, düzeltmeyi bozdu mu? Önceden yazılmış kuralla (geliştirme; keşif).

İki klasörü karşılaştırır: olağan tarif (A) ve korumalı tarif (B): çok dilli metin koruması (``cd``) ya da riskli kuralın örnekleriyle koruma (``hk``).
İkisinde de ``python analysis/doz.py <klasör>`` çalışmış olmalıdır (``doz_beceri.json``). Kural ``docs/research/K12_multilingual_protection.md``
içinde, sonuçlar görülmeden yazıldı; bu betik onu uygular:

  K1 (birincil) başka dildeki aynı tür kural, en kötü an: A'da en az 10 puan bozulan hücrelerde, B'de bozulma en az 10 puan azalmış VE yarıya
     inmiş mi? Hücrelerin çoğunda (üçte iki) ise "azalttı", azında (üçte bir) ise "azaltmadı", arası "karışık"; ikiden az hücre "ölçülemedi".
  K3 düzeltme korunuyor mu: B'de bütün tohumlar hedefe ulaşmış VE hedef adımı A'dakinin en çok 1,5 katı mı (bütün hücrelerde)?
  K4 yan zarar yok mu: başka dilin ilgisiz kurallarında B − A, en kötü anda, hücre ortalaması en çok 2,3 puan mı (bütün hücrelerde)?
  Hüküm: K1 "azalttı", K3 ve K4 sağlanıyorsa "geliştirmede işe yaradı" (doğrulayıcı bir sınamaya değer); değilse tutmayan koşul yazılır.

    python analysis/k12_koruma.py results/dev/k12_multilingual/standard results/dev/k12_multilingual/cd     → <B'nin üst klasörü>/k12_koruma.{json,md} (B klasörünün adı cd değilse: k12_koruma_<ad>)
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gorsel_notu import kind  # noqa: E402

BIG, HALF, SLOW, CEIL = 10.0, 0.5, 1.5, 2.3  # bozulma eşiği (puan); "yarıya indi"; hedef adımı oranı; tohum tavanı (puan)
SIMILAR, UNRELATED, SIBLING = "dil:benzer", "dil:ilgisiz", "kardes"
YES, NO, MIXED, NONE = "azalttı", "azaltmadı", "karışık", "ölçülemedi"
RECIPE = {"cd": "çok dilli metin koruması", "hk": "riskli kuralın örnekleriyle koruma"}  # B klasörünün adı → tarifin adı


def cells(root: Path) -> dict[tuple, dict]:
    """Klasördeki hücrelerin durakları: (model, kural, dokunulan biçim) → satır."""
    rows = json.loads((root / "doz_beceri.json").read_text(encoding="utf-8")).get("landmarks") or []
    return {(r["model"], r["task"], r.get("dokun")): r for r in rows}


def mean(xs: list[float]) -> float | None:
    """Ortalama; liste boşsa boş."""
    return sum(xs) / len(xs) if xs else None


def pick(row: dict, group_kind: str, stop: str) -> float | None:
    """Hücrede o türdeki grupların o duraktaki ortalaması (grup yoksa None)."""
    return mean([g[stop] for g in row["groups"].values() if g["kind"] == group_kind and g.get(stop) is not None])


def compare(a: dict, b: dict) -> dict:
    """Bir hücrenin iki tarifteki özeti ve kuralın o hücredeki koşulları."""
    out = {"model": a["model"], "task": a["task"], "dokun": a.get("dokun")}
    for name, k in (("benzer", SIMILAR), ("ilgisiz", UNRELATED), ("kardes", SIBLING)):
        for stop in ("at_peak", "at_end"):
            out[f"{name}_{stop}"] = [pick(a, k, stop), pick(b, k, stop)]
    out["hedef_adimi"] = [a.get("goal_step"), b.get("goal_step")]
    out["hedefe_ulasan_tohum"] = [[a.get("seeds_goal"), a.get("n_seeds")], [b.get("seeds_goal"), b.get("n_seeds")]]
    pa, pb = out["benzer_at_peak"]
    out["k1_gecerli"] = pa is not None and pb is not None and pa >= BIG
    out["k1"] = bool(out["k1_gecerli"] and pa - pb >= BIG and pb <= HALF * pa)
    ga, gb = out["hedef_adimi"]
    out["k3"] = bool(b.get("seeds_goal") is not None and b.get("seeds_goal") == b.get("n_seeds") and ga and gb is not None and gb <= SLOW * ga)
    ua, ub = out["ilgisiz_at_peak"]
    out["k4"] = None if ua is None or ub is None else bool(ub - ua <= CEIL)
    return out


def decide(rows: list[dict]) -> dict:
    """Önceden yazılmış kuralın hükmü (K1, K3, K4)."""
    ok = [r for r in rows if r["k1_gecerli"]]
    n, hit = len(ok), sum(r["k1"] for r in ok)
    k1 = NONE if n < 2 else YES if hit >= math.ceil(2 * n / 3) else NO if hit <= n // 3 else MIXED
    k3 = bool(rows) and all(r["k3"] for r in rows)
    judged = [r["k4"] for r in rows if r["k4"] is not None]
    k4 = bool(judged) and all(judged)
    verdict = ("geliştirmede işe yaradı (doğrulayıcı bir sınamaya değer)" if k1 == YES and k3 and k4 else
               "geliştirmede işe yaramadı ya da bedeli var: " + "; ".join(x for x in (f"K1 {k1}" if k1 != YES else "", "" if k3 else "K3 sağlanmadı (düzeltme yavaşladı ya da hedefe ulaşmadı)",
                                                                                 "" if k4 else "K4 sağlanmadı (ilgisiz kurallarda kötüleşme ya da ölçülemedi)") if x))
    return {"k1": k1, "k1_gecerli_hucre": n, "k1_saglayan": hit, "k3": k3, "k4": k4, "hukum": verdict}


def run(a_root: Path, b_root: Path) -> dict:
    """İki tarifi hücre hücre karşılaştırır ve hükmü ekler."""
    A, B = cells(a_root), cells(b_root)
    rows = [compare(A[k], B[k]) for k in sorted(set(A) & set(B), key=str)]
    return {"a": str(a_root), "b": str(b_root), "yalniz_a": sorted(map(str, set(A) - set(B))), "yalniz_b": sorted(map(str, set(B) - set(A))), "hucreler": rows, "karar": decide(rows),
            "esikler": {"BIG": BIG, "HALF": HALF, "SLOW": SLOW, "CEIL": CEIL}}


def f(x, d: int = 1) -> str:
    return "–" if x is None else f"{x:.{d}f}".replace(".", ",").replace("-", "−")


def markdown(R: dict) -> str:
    K = R["karar"]
    yes = lambda b: "evet" if b else "hayır" if b is not None else "–"  # noqa: E731
    recipe = RECIPE.get(Path(R["b"]).name, Path(R["b"]).name)
    L = [f"# K12: {recipe}, olağan tarifle karşılaştırma ({kind(Path(R['b']))})", "",
         "Betik: `analysis/k12_koruma.py`. Okuma kuralı, sonuçlar görülmeden yazıldı (`docs/research/K12_multilingual_protection.md`). Keşif çalışmasıdır; doğrulayıcı deneyin parçası değildir. "
         f"Birim: yanlış cevap oranındaki artış (yüzde puanı). A = olağan tarif, B = {recipe}.", "",
         f"**Hüküm: {K['hukum']}.**", "",
         f"- K1 (başka dildeki aynı tür kural, en kötü an): **{K['k1']}** ({K['k1_saglayan']} / {K['k1_gecerli_hucre']} hücre; yalnız A'da en az {f(BIG, 0)} puan bozulan hücreler sayılır).",
         f"- K3 (düzeltme korunuyor: bütün tohumlar hedefe ulaştı, hedef adımı en çok {f(SLOW)} kat): **{yes(K['k3'])}**.",
         f"- K4 (başka dilin ilgisiz kurallarında kötüleşme en çok {f(CEIL)} puan): **{yes(K['k4'])}**.", "",
         "| Model | Düzeltilen kural | Benzer kural, en kötü an (A → B) | Benzer kural, son (A → B) | İlgisiz kurallar, en kötü an (A → B) | Aynı kuralın diğer biçimleri, son (A → B) | Hedef adımı (A → B) | Hedefe ulaşan tohum (B) | K1 | K3 | K4 |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in R["hucreler"]:
        two = lambda key: f"{f(r[key][0])} → {f(r[key][1])}"  # noqa: E731
        sb = r["hedefe_ulasan_tohum"][1]
        L.append(f"| {r['model']} | {r['task']} | {two('benzer_at_peak')} | {two('benzer_at_end')} | {two('ilgisiz_at_peak')} | {two('kardes_at_end')} | {f(r['hedef_adimi'][0], 0)} → {f(r['hedef_adimi'][1], 0)} | "
                 f"{sb[0]} / {sb[1]} | {yes(r['k1']) if r['k1_gecerli'] else 'sayılmaz'} | {yes(r['k3'])} | {yes(r['k4'])} |")
    for label, key in (("Yalnız A'da bulunup karşılaştırılamayan hücreler", "yalniz_a"), ("Yalnız B'de bulunup karşılaştırılamayan hücreler", "yalniz_b")):
        if R[key]:
            L += ["", f"{label}: " + "; ".join(R[key]) + "."]
    L += ["", "**Sınırlılık.** Birkaç geliştirme hücresi, daha önce kullanılmış modeller ve kelimeler; tarifin ayarı denenerek seçilmedi. Bu sayfa bir iddianın kanıtı değil, bir sınama önerisidir."]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2:
        raise SystemExit(__doc__)
    a_root, b_root = Path(args[0]), Path(args[1])
    R = run(a_root, b_root)
    out = b_root.parent
    name = "k12_koruma" if b_root.name == "cd" else f"k12_koruma_{b_root.name}"  # ilk tarifin sayfası k12_koruma adını taşır; diğer tarifler kendi adlarıyla
    (out / f"{name}.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / f"{name}.md").write_text(markdown(R), encoding="utf-8")
    print(R["karar"]["hukum"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
