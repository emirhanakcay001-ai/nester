"""Harita deneyinin (experiments/k3_harita.py) özeti: düzeltme nereleri oynattı; tek adımlık yoklama bunu önceden gösterdi mi?

Her çift için (dokunulan biçime oranla):
  gerçek hareket  = düzeltmeden sonra sınıf ayrımındaki değişim
  yoklama hareketi = eğitimden önce, tek küçük adımda sınıf ayrımındaki değişim
Kuralın üyelerinde değişim, çiftin kendi özgün ayrımına bölünür (göreli); denetim çiftlerinde özgün ayrım sıfıra yakın olduğundan
ham (logit) değişim dokunulan biçimin ham değişimine bölünür. İkisi de kaydedilir.

Kullanım: python analysis/harita.py results/dev/k3_harita   → <kök>/ozet.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np


def sep(st: dict) -> np.ndarray:
    """Biçim başına sınıf ayrımı."""
    return np.array(st["mu1"]) - np.array(st["mu0"])


def rows(rec: dict) -> list[dict]:
    """Çift başına bir satır: özgün J, sonraki J, ρ (sonraki ayrım / özgün ayrım), gerçek ve yoklama hareketi (göreli ve ham)."""
    seeds = list(rec["seeds"].values())
    b0 = sep(rec["panels"]["kardes"]["base"])
    has = rec.get("probe") is not None  # 16 bitlik koşularda yoklama yoktur
    f_probe = sep(rec["probe"]["panels"]["kardes"])[0] - b0[0] if has else None
    f_after = np.mean([sep(s["after"]["kardes"])[0] for s in seeds]) - b0[0]
    out = []
    for name, p in rec["panels"].items():
        base = sep(p["base"])
        after = np.mean([sep(s["after"][name]) for s in seeds], 0)
        probe = sep(rec["probe"]["panels"][name]) if has else None
        ja = np.mean([s["after"][name]["j"] for s in seeds], 0)
        for i, (pair, kind) in enumerate(zip(p["pairs"], p["kind"])):
            touched = name == "kardes" and i == 0
            out.append({"panel": name, "pair": pair, "kind": "dokunulan" if touched else kind, "n": p["n"], "j_base": p["base"]["j"][i], "j_after": float(ja[i]), "sep_base": float(base[i]),
                        "rho": float(after[i] / base[i]), "raw_actual": float((after[i] - base[i]) / f_after), "raw_probe": float((probe[i] - base[i]) / f_probe) if has else None,
                        "rel_actual": float(((after[i] - base[i]) / abs(base[i])) / (f_after / abs(b0[0]))), "rel_probe": float(((probe[i] - base[i]) / abs(base[i])) / (f_probe / abs(b0[0]))) if has else None,
                        "wrong_base": p["base"]["wrong"][i], "wrong_after": float(np.mean([s["after"][name]["wrong"][i] for s in seeds]))})
    return out


def auroc(score: list[float], member: list[bool]) -> float | None:
    """Üyelerin puanının denetimlerin puanından büyük olma olasılığı (eşitlik yarım sayılır)."""
    a, b = [s for s, m in zip(score, member) if m], [s for s, m in zip(score, member) if not m]
    return float(np.mean([(x > y) + 0.5 * (x == y) for x in a for y in b])) if a and b else None


def trajectory(rec: dict) -> dict:
    """Yol boyunca kardeşlerin göreli hareketi: (1 − ρ_i) / (1 − ρ_dokunulan), denetim adımlarında; tohumların ortalaması.

    Yol doğrulama kelimeleriyle ölçülür; özgün ayrım da aynı kelimelerden alınır (eski kayıtlarda yoksa sınama kelimelerinden: yaklaşık).
    """
    seeds = list(rec["seeds"].values())
    n = min(len(s["trace"]) for s in seeds)
    if n == 0:
        return {}
    b = sep(rec["val_base"]) if "val_base" in rec else sep(rec["panels"]["kardes"]["base"])
    T = np.array([[sep(s["trace"][k]) for k in range(n)] for s in seeds])  # tohum × adım × biçim
    move = 1 - T / b
    return {"rho_fit": (T[:, :, 0] / b[0]).mean(0).tolist(), "rel": (move[:, :, 1:] / move[:, :, :1]).mean(0).tolist(), "base": "val" if "val_base" in rec else "test"}


def group_of(panel: str) -> str:
    """Panel adından grup: kardes, havuz, gercek, denetim; başka dil için dil, dil-denetim, dil-gercek."""
    head = panel.split(":")[0]
    return {"dil": "dil", "denetim": "dil-denetim", "gercek": "dil-gercek"}[head] if ":" in panel else head


def drift(rec: dict) -> list[dict]:
    """Panel başına kayma, logit biriminde: sınıf ayrımı (mu1 − mu0) düzeltmeden sonra ne kadar değişti?

    J, ayrımı sıfıra yakın çiftlerde (denetim) küçük bir kaymayla bile oynar; logit farkı çiftler arasında karşılaştırılabilir.
    ``toward``: değişimin dokunulan biçimle aynı yönde olan payı (ayrımın işaretine göre; +1 = hepsi aynı yönde).
    ``sign_agree``: bütün tohumlarda aynı yöne oynayan çiftlerin oranı (tutarlı etki mi, tohuma bağlı sürüklenme mi?).
    """
    seeds = list(rec["seeds"].values())
    b0 = sep(rec["panels"]["kardes"]["base"])[0]
    t = float(np.mean([sep(s["after"]["kardes"])[0] for s in seeds]) - b0)  # dokunulan biçimin ayrım değişimi
    out = []
    for name, p in rec["panels"].items():
        base = sep(p["base"])
        D = np.array([sep(s["after"][name]) - base for s in seeds])  # tohum × çift
        J = np.array([s["after"][name]["j"] for s in seeds]) - np.array(p["base"]["j"])
        keep = np.arange(len(base)) != 0 if name == "kardes" else np.ones(len(base), bool)  # dokunulan biçim ayrı yazılır
        if not keep.any():
            continue
        d, j = D[:, keep], J[:, keep]
        m = d.mean(0)
        along = m * np.sign(base[keep]) * np.sign(b0) / t if p["kind"][0] == "uye" else m / t  # üyelerde: kendi kuralını zayıflatma yönü
        out.append({"panel": name, "group": group_of(name), "n_pairs": int(keep.sum()), "abs_dsep": float(np.abs(m).mean()), "abs_dsep_max": float(np.abs(m).max()), "base_abs_sep": float(np.abs(base[keep]).mean()),
                    "share_of_touched": float(np.abs(m).mean() / abs(t)), "toward": float(np.mean(along) * abs(t) / max(np.abs(m).mean(), 1e-12)),
                    "sign_agree": float(np.mean(np.all(np.sign(d) == np.sign(d[0]), axis=0))) if len(seeds) > 1 else None,
                    "abs_dj": float(np.abs(j.mean(0)).mean()), "abs_dj_max": float(np.abs(j.mean(0)).max()), "j_base_abs": float(np.abs(np.array(p["base"]["j"])[keep]).mean())})
    return [{"panel": "dokunulan", "group": "dokunulan", "n_pairs": 1, "abs_dsep": abs(t), "abs_dsep_max": abs(t), "base_abs_sep": float(abs(b0)), "share_of_touched": 1.0, "toward": 1.0, "sign_agree": None,
             "abs_dj": float(abs(np.mean([s["after"]["kardes"]["j"][0] for s in seeds]) - rec["panels"]["kardes"]["base"]["j"][0])), "abs_dj_max": None, "j_base_abs": float(abs(rec["panels"]["kardes"]["base"]["j"][0]))}] + out


def summarize(rec: dict) -> dict:
    """Bir harita hücresinin özeti: gruplar, yoklama ile gerçekleşenin uyumu, enerji."""
    from scipy.stats import spearmanr

    R = rows(rec)
    others = [r for r in R if r["kind"] != "dokunulan"]
    mem = [r for r in others if r["kind"] == "uye" and r["panel"] in ("kardes", "havuz")]
    ctl = [r for r in others if r["panel"] == "denetim"]  # yalnız düzeltilen dilin denetim çiftleri (diğer dillerinki "denetim:<görev>" panelindedir)
    same = mem + ctl
    out = {"model": rec["model"].split("/")[-1], "task": rec["task"], "yon": rec["yon"], "dokun": rec.get("dokun"), "seeds": len(rec["seeds"]), "rows": R, "trajectory": trajectory(rec)}
    has = rec.get("probe") is not None
    if len(same) >= 4:
        out["discovery"] = {"n_member": len(mem), "n_control": len(ctl), "spearman_raw": float(spearmanr([abs(r["raw_probe"]) for r in same], [abs(r["raw_actual"]) for r in same]).statistic) if has else None,
                            "auroc_probe": auroc([abs(r["raw_probe"]) for r in same], [r["kind"] == "uye" for r in same]) if has else None, "auroc_actual": auroc([abs(r["raw_actual"]) for r in same], [r["kind"] == "uye" for r in same]),
                            "members_reversed": int(sum(r["j_after"] * np.sign(r["j_base"]) < -0.5 for r in mem if abs(r["j_base"]) >= 0.5)), "members_measurable": int(sum(abs(r["j_base"]) >= 0.5 for r in mem))}
    if len(mem) >= 4 and has:
        out["member_rel"] = {"spearman": float(spearmanr([r["rel_probe"] for r in mem], [r["rel_actual"] for r in mem]).statistic), "probe_mean": float(np.mean([r["rel_probe"] for r in mem])), "actual_mean": float(np.mean([r["rel_actual"] for r in mem]))}
    out["drift"] = drift(rec)
    out["cross"] = {name: [{k: r[k] for k in ("pair", "j_base", "j_after", "rho", "rel_actual", "rel_probe")} for r in R if r["panel"] == name] for name in rec["panels"] if name.startswith("dil:")}
    e = [s["fit_energy"].get("joule_counter") for s in rec["seeds"].values()]
    out["energy"] = {"probe_joule": rec["probe"]["energy"].get("joule_counter") if has else None, "fit_joule_mean": float(np.mean(e)) if all(v is not None for v in e) else None}
    return out


KIND = {"tr_harmony": "uyum", "hu_harmony": "uyum", "fi_harmony": "uyum", "en_number": "sayı", "es_gender": "cinsiyet", "es_number": "sayı", "en_sentiment": "duygu"}
DEFAULT_TOUCH = {"tr_harmony": "plural", "hu_harmony": "inessive", "fi_harmony": "inessive", "en_number": "be_present", "es_gender": "new", "es_number": "be", "en_sentiment": "good"}  # nester/rules.py ile aynı
SHORT = {"tr_harmony": "Türkçe", "hu_harmony": "Macarca", "fi_harmony": "Fince", "en_number": "İngilizce", "es_gender": "İspanyolca", "en_sentiment": "yorum"}


def matrix(res: list[dict]) -> list[dict]:
    """Hücre başına tek satır: her grup için yanlış oranı (önce → sonra, yüzde) ve kayma payı. Başka dil panelleri benzer / ilgisiz kural diye ayrılır."""
    out = []
    for s in res:
        t = next(r for r in s["rows"] if r["kind"] == "dokunulan")
        row = {"model": s["model"], "task": s["task"], "yon": s["yon"], "dokun": s.get("dokun") or t["pair"], "unusual_touch": t["pair"] != DEFAULT_TOUCH.get(s["task"], t["pair"]), "seeds": s["seeds"],
               "touched": [100 * t["wrong_base"], 100 * t["wrong_after"]], "groups": []}
        for d in s["drift"][1:]:
            rs = [r for r in s["rows"] if r["panel"] == d["panel"] and r["kind"] != "dokunulan"]
            key = d["panel"].split(":", 1)[1] if ":" in d["panel"] else s["task"]
            g = {"panel": d["panel"], "group": d["group"], "other": key if ":" in d["panel"] else None, "similar": KIND.get(key) == KIND.get(s["task"]) if ":" in d["panel"] else None,
                 "n_pairs": d["n_pairs"], "abs_dsep": d["abs_dsep"], "share_of_touched": d["share_of_touched"], "toward": d["toward"], "sign_agree": d["sign_agree"], "abs_dj": d["abs_dj"]}
            if rs and rs[0]["kind"] == "uye":
                g |= {"wrong_base": 100 * float(np.mean([r["wrong_base"] for r in rs])), "wrong_after": 100 * float(np.mean([r["wrong_after"] for r in rs])),
                      "wrong_after_max": 100 * float(np.max([r["wrong_after"] for r in rs]))}
            row["groups"].append(g)
        out.append(row)
    return out


def aggregate(M: list[dict], yon: str = "ters") -> list[dict]:
    """Gruplar arası karşılaştırma (bir yöndeki bütün hücreler): ortalama kayma (logit), dokunulanın payı, yön ve tohum tutarlılığı, |ΔJ|, yanlış oranı.

    Başka dil panelleri kural türüne göre ikiye ayrılır: benzer kural (dil:benzer) ve ilgisiz kural (dil:ilgisiz).
    """
    bucket: dict[str, list[dict]] = {}
    for r in M:
        if r["yon"] != yon:
            continue
        for g in r["groups"]:
            k = g["group"] if g["similar"] is None else f"{g['group']}:{'benzer' if g['similar'] else 'ilgisiz'}"
            bucket.setdefault(k, []).append(g)
    mean = lambda v: float(np.mean(v)) if len(v) else None
    out = []
    for k, gs in bucket.items():
        sa = [g["sign_agree"] for g in gs if g["sign_agree"] is not None]
        wb = [g["wrong_base"] for g in gs if "wrong_base" in g]
        out.append({"group": k, "n_panels": len(gs), "n_pairs": int(sum(g["n_pairs"] for g in gs)), "abs_dsep": mean([g["abs_dsep"] for g in gs]), "share_of_touched": mean([g["share_of_touched"] for g in gs]),
                    "toward": mean([g["toward"] for g in gs]), "sign_agree": mean(sa), "abs_dj": mean([g["abs_dj"] for g in gs]),
                    "wrong_base": mean(wb), "wrong_after": mean([g["wrong_after"] for g in gs if "wrong_after" in g])})
    return sorted(out, key=lambda x: -x["share_of_touched"])


def matrix_markdown(M: list[dict]) -> str:
    """Okunur tablo: üyelerde 'yanlış % önce → sonra', denetimlerde 'kayma payı % (tohumlar aynı yönde)'."""
    pct = lambda g: f"{g['wrong_base']:.0f} → {g['wrong_after']:.0f}"
    ctl = lambda g: f"%{100 * g['share_of_touched']:.0f}" + ("" if g["sign_agree"] is None else f" ({g['sign_agree']:.2f})".replace(".", ","))
    lines = ["# Harita matrisi: tek biçim düzeltilince başka nereler değişiyor?", "", "Betik: `analysis/harita.py`. Geliştirme koşuları; yalnız eğitimin sonu ölçüldü (yol boyunca ölçüm: `results/dev/k7_ozet.md`).", "",
             "| Model | Düzeltilen | Tohum | Dokunulan | Kardeşler | Gerçek kelimeler | Benzer kural, başka dil | İlgisiz kural | İlgisiz çiftler: kayma payı (tohum uyumu) | Diğer dilin ilgisiz çiftleri | Diğer dilin gerçek kelimeleri |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in M:
        by = lambda grp, sim=None: [g for g in r["groups"] if g["group"] == grp and (sim is None or g["similar"] == sim)]
        one = lambda gs, f, tag=True: "; ".join((f"{SHORT.get(g['other'], g['other'])} " if tag and g["other"] else "") + f(g) for g in gs) or "–"
        name = SHORT.get(r["task"], r["task"]) + (" (onarım)" if r["yon"] == "onar" else "") + (f" [{r['dokun']}]" if r["unusual_touch"] else "")
        sib = one(by("kardes"), pct, False) + ("; havuz " + one(by("havuz"), pct, False) if by("havuz") else "")
        lines.append(f"| {r['model']} | {name} | {r['seeds']} | {r['touched'][0]:.0f} → {r['touched'][1]:.0f} | {sib} | {one(by('gercek'), pct)} | {one(by('dil', True), pct)} | "
                     f"{one(by('dil', False), pct)} | {one(by('denetim'), ctl)} | {one(by('dil-denetim'), ctl)} | {one(by('dil-gercek'), pct)} |")
    return "\n".join(lines) + "\n\nÜyelerde: yanlış oranı %, önce → sonra (çiftlerin ve tohumların ortalaması). İlgisiz çiftlerde: sınıf ayrımındaki kaymanın, dokunulan biçimin kaymasına oranı; ayraç içinde bütün tohumlarda aynı yöne oynayan çiftlerin oranı.\n"


def main(root: Path) -> None:
    res = [summarize(json.loads(p.read_text())) for p in sorted(root.glob("*_*.json")) if p.name != "ozet.json" and not p.name.startswith(".")]
    (root / "ozet.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    M = matrix(res)
    (root / "matris.json").write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")
    (root / "matris.md").write_text(matrix_markdown(M), encoding="utf-8")
    K = {yon: aggregate(M, yon) for yon in ("ters", "onar")}
    (root / "kayma.json").write_text(json.dumps(K, ensure_ascii=False, indent=1), encoding="utf-8")
    f = lambda v: "  –  " if v is None else f"{v:+.2f}"
    for s in res:
        print(f"\n== {s['model']} · {s['task']} · {s['yon']} ({s['seeds']} tohum)")
        t = next(r for r in s["rows"] if r["kind"] == "dokunulan")
        print(f"  dokunulan {t['pair']}: J {t['j_base']:+.2f} → {t['j_after']:+.2f} | ρ {t['rho']:+.2f} | yanlış {100 * t['wrong_base']:.0f}% → {100 * t['wrong_after']:.0f}%")
        for name in dict.fromkeys(r["panel"] for r in s["rows"]):
            rs = [r for r in s["rows"] if r["panel"] == name and r["kind"] != "dokunulan"]
            if name in ("havuz", "denetim"):
                print(f"  {name:9s} {len(rs):2d} çift | J önce {np.mean([r['j_base'] for r in rs]):+.2f} → sonra {np.mean([r['j_after'] for r in rs]):+.2f} | ham hareket: gerçek {np.mean([r['raw_actual'] for r in rs]):+.2f}, yoklama {f(None if rs[0]['raw_probe'] is None else float(np.mean([r['raw_probe'] for r in rs])))}")
            else:
                print(f"  {name}")
                for r in rs:
                    print(f"     {r['pair']:14s} J {r['j_base']:+.2f} → {r['j_after']:+.2f} | ρ {r['rho']:+.2f} | göreli hareket: gerçek {r['rel_actual']:+.2f}, yoklama {f(r['rel_probe'])} | yanlış {100 * r['wrong_base']:.0f}% → {100 * r['wrong_after']:.0f}%")
        if d := s.get("discovery"):
            print(f"  keşif: {d['n_member']} üye, {d['n_control']} denetim | yoklama üyeleri denetimlerden ayırıyor mu (AUROC) {f(d['auroc_probe'])}; gerçekte {f(d['auroc_actual'])} | sıra korelasyonu {f(d['spearman_raw'])} | ters dönen üye {d['members_reversed']}/{d['members_measurable']}")
        if m := s.get("member_rel"):
            print(f"  üyelerde göreli hareket: yoklama ort. {m['probe_mean']:.2f}, gerçek ort. {m['actual_mean']:.2f}, sıra {m['spearman']:+.2f}")
        if tr := s["trajectory"]:
            k = [0, len(tr["rho_fit"]) // 4, len(tr["rho_fit"]) // 2, len(tr["rho_fit"]) - 1]
            print("  yol (denetim adımı: dokunulanın ρ'su | kardeşlerin göreli hareketi): " + " ; ".join(f"{i + 1}: {tr['rho_fit'][i]:+.2f} | " + " ".join(f"{v:.2f}" for v in tr["rel"][i]) for i in dict.fromkeys(k)))
        print("  kayma (logit; dokunulanın payı; aynı yönde oran; tohumlar aynı yönde mi; |ΔJ|): " + " ; ".join(
            f"{d['panel']} {d['abs_dsep']:.2f} ({100 * d['share_of_touched']:.0f}%; {d['toward']:+.2f}; {f(d['sign_agree'])}; {d['abs_dj']:.2f})" for d in s["drift"]))
        if s["energy"]["probe_joule"] is not None and s["energy"]["fit_joule_mean"]:
            print(f"  enerji: yoklama {s['energy']['probe_joule']:.0f} J, bir düzeltme {s['energy']['fit_joule_mean']:.0f} J")


    f2 = lambda v, d=2: "  –  " if v is None else f"{v:.{d}f}"
    for yon, rows_ in K.items():
        if rows_:
            print(f"\n== gruplar arası kayma ({yon}; bütün hücreler) ==")
            for a in rows_:
                print(f"  {a['group']:20s} panel {a['n_panels']:2d} çift {a['n_pairs']:3d} | kayma {f2(a['abs_dsep'])} logit | dokunulanın payı %{100 * a['share_of_touched']:.0f} | aynı yönde {f2(a['toward'])} | tohum uyumu {f2(a['sign_agree'])} "
                      f"| |ΔJ| {f2(a['abs_dj'])} | yanlış % {f2(a['wrong_base'], 0)} → {f2(a['wrong_after'], 0)}")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "results/dev/k3_harita"))
