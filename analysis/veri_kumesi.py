"""Yayımlanan veri kümesi: iki ön kayıtlı sınamanın ve öngörücünün kayıtları, düz tablolar hâlinde. Sütun adları ve değerler İngilizcedir.

  python analysis/veri_kumesi.py <klasör>        →  <klasör>/<tablo>.parquet ve <klasör>/summary.json

  tool_test           aracın sınaması, düzeltme × grup: önceki yanlış, öngörü ve aralığı, gerçekleşen (araçsız ve araçla)
  tool_test_cells     aracın sınaması, düzeltme başına bir satır: ayarlar, korunan kurallar, enerji, süre
  tool_test_items     aracın sınaması, cümle cümle: sorulan cümle, iki seçenek, doğrusu, ham puanlar
  first_experiment    ilk deney, düzeltme × grup: silinme anı, en kötü an, hedef anı, son
  development_edits   öngörücünün öğrendiği tablo (keşif kayıtları)
  verdicts            iki ön kaydın bütün beklentileri ve hükümleri

Burada yeni bir ölçüm yapılmaz. Cümleler kayıttaki tohumdan yeniden kurulur (kelime bölücü gerekir, model ağırlığı gerekmez); her düzeltmenin yanlış oranı ham
puanlardan yeniden hesaplanır ve kayıttakiyle aynı çıkmazsa betik durur.
"""
from __future__ import annotations

import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]

import arac_karar as K  # noqa: E402
import doz  # noqa: E402
from nester.tool import olcum as o  # noqa: E402
from nester.rules import RULES  # noqa: E402

SINAMA, DENEY, TABLO = ROOT / "results/tool-evaluation", ROOT / "results/bench-confirm", ROOT / "nester/tool/ongoru_tablosu.npz"
KURAL = {"tr_harmony": "Turkish vowel harmony", "hu_harmony": "Hungarian vowel harmony", "fi_harmony": "Finnish vowel harmony", "en_number": "English number agreement",
         "es_gender": "Spanish gender agreement", "es_number": "Spanish number agreement"}
YON, KAPSAM = {"onar": "repair", "ters": "reverse"}, {"kural": "rule", "bicim": "form only"}
HUKUM = {"doğrulandı": "confirmed", "doğrulanmadı": "not confirmed", "karışık": "mixed", "tuttu": "held", "ayırt edilemedi": "could not be told apart"}
BEKLENTI = {  # ön kayıtlardaki beklentilerin İngilizcesi; Türkçesi karar sayfalarından okunur
    "D1": "The edit spreads to the other forms of the same rule", "D2": "Editing number agreement in one language damages the number rule of the other language",
    "D3": "Kind of rule, language held fixed: of another language's two rules, the one of the same kind is hit harder",
    "D4": "Language, kind of rule held fixed: another rule of the same language is hit harder than an unrelated rule of another language",
    "D5": "Leakage has a direction: English to Spanish is stronger than Spanish to English", "D6": "The similar rule of the other language partly recovers by the end",
    "D7": "An unrelated rule of another language barely moves", "D8a": "A short rehearsal forecasts the moment of erasure better than a guess that ignores the model",
    "D8b": "The instant preview forecasts the moment of erasure better than a guess that ignores the model", "D9": "Editing vowel harmony in one language damages the vowel harmony of the other",
    "B1": "Benchmark: the edit spreads", "B2": "Benchmark: protection keeps the form it protects", "B3": "Benchmark: protection is local",
    "A1": "The forecast after a rehearsal beats the average of similar groups", "A2": "The forecast without any training step beats the average of similar groups", "A3": "The forecast's intervals are honest",
    "A4": "The tool repairs a real mistake and the repair spreads to forms that were never shown", "A5": "The protection chosen by the forecast reduces the damage while the edit is still made",
    "A6": "Repairs do not harm other rules", "A7": "Forecasting costs far less energy than trying and measuring", "A8": "On request only the one form changes and the rule stays in place"}


def grup(ad: str, kural: str) -> dict[str, str]:
    """Kayıttaki grup adı → hangi kural, düzeltilen kurala göre hangi tür, ne tür kelimeler."""
    bas, _, k = ad.partition(":") if not ad.startswith("istisna-") else ("istisna", "", ad[8:])
    kelime = {"gercek": "real words", "istisna": "exception words"}.get(bas, "made-up words")
    if not k:
        return {"group_rule": kural, "relation": "same rule, verbs outside the list" if bas == "havuz" else "same rule, other forms", "words": kelime}
    ayni_tur, ayni_dil = o.TUR[k] == o.TUR[kural], o.DIL[k] == o.DIL[kural]
    return {"group_rule": k, "relation": f"{'same' if ayni_tur else 'different'} kind of rule, {'same' if ayni_dil else 'other'} language", "words": kelime}


def bicim(kural: str, ad: str) -> str:
    t = RULES[kural].target(ad)
    return f"{t.one.strip()}/{t.zero.strip()}"


def hucre(r: dict) -> str:
    i = r["istek"]
    return "|".join((r["model"].split("/")[-1], i["kural"], i["bicim"], YON[i["yon"]], KAPSAM[i["kapsam"]]))


def ortak(r: dict) -> dict:
    i = r["istek"]
    return {"cell": hucre(r), "model": r["model"], "family": K.aile(r["model"]), "edited_rule": i["kural"], "edited_form": bicim(i["kural"], i["bicim"]), "direction": YON[i["yon"]], "scope": KAPSAM[i["kapsam"]], "valid": K.gecerli(r)}


def son_yol(r: dict) -> dict:
    """Araçsız (yalın) düzeltmenin son durağı."""
    y = r["yalin"]["yol"]
    return y[max(y, key=int)]


def sinama(R: list[dict]) -> pd.DataFrame:
    """Düzeltme × grup. ``counted``: hükümlerde sayılan grup (istisna kelimeler sayılmaz)."""
    out = []
    for r in R:
        y, a, sayilan = son_yol(r), r["sonuc"]["gruplar"], set(K.gruplar(r))
        for n, p in r["ongoru"]["prova"]["gruplar"].items():
            if n not in y or n not in a:
                continue
            p, s, g = p["son"], r["ongoru"]["sifir"]["gruplar"][n]["son"], grup(n, r["istek"]["kural"])
            out.append(ortak(r) | {"group": n} | g | {"counted": n in sayilan, "protected": g["group_rule"] in r["karar"]["korunan"], "error_before": y[n]["yanlis_once"], "error_plain": y[n]["yanlis"], "error_tool": a[n]["yanlis"],
                                   "change_plain": K.degisim(y, n), "change_tool": K.degisim(a, n), "forecast_zero_step": s["deger"], "forecast_rehearsal": p["deger"], "low80": p["alt80"], "high80": p["ust80"],
                                   "low95": p["alt95"], "high95": p["ust95"], "p_harm": p["p_zarar"], "guess_without_model": p["oncelik"]})
    return pd.DataFrame(out)


def hucreler(R: list[dict]) -> pd.DataFrame:
    """Düzeltme başına bir satır. Yalın düzeltmesi öteki kapsamdaki kayıttan alınan hücrelerde yalın enerjisi boştur."""
    out = []
    for r in R:
        b, e, k = r["bildirim"], r["enerji"]["evreler"], r["karar"]
        top = lambda *a, alan="joule": None if any(x not in e or e[x][alan] is None for x in a) else round(sum(e[x][alan] for x in a), 3)  # noqa: B023, E731
        evre = {"zero_step_forecast": ("yoklama_ozgun", "hesap_sifir"), "rehearsal_forecast": ("yoklama_ozgun", "hesap_sifir", "metin_hazirlik", "prova_egitim", "prova_olcum", "hesap_prova"),
                "plain_edit_and_test": ("yalin_metin_hazirlik", "yalin_egitim", "sinama_ozgun", "yalin_sinama")}
        d, y = r["sonuc"]["gruplar"]["dokunulan"], son_yol(r)["dokunulan"]
        out.append(ortak(r) | {"model_revision": b["model_revision"], "parameters": b["n_params"], "precision": {"16": "float16", "b16": "bfloat16", "32": "float32"}[str(b["precision"])], "gpu": b["device"], "transformers": b["transformers"], "torch": b["torch"],
                               "protected_rules": "+".join(k["korunan"]), "other_forms_protected": k["kardes_korunur"], "rules_the_model_does_not_know": "+".join(k["bilinmeyen"]), "steps_plain": int(max(r["yalin"]["yol"], key=int)),
                               "steps_tool": r["duzeltme"]["son_adim"], "taught_form_error_before": d["yanlis_once"], "taught_form_error_plain": y["yanlis"], "taught_form_error_tool": d["yanlis"],
                               "plain_text_kl_plain": r["yalin"]["metin_kl"]["free"], "plain_text_kl_tool": r["sonuc"]["metin_kl"]["free"], "idle_watt": r["enerji"]["bosta_watt"]}
                   | {f"joule_{a}": top(*v) for a, v in evre.items()} | {f"seconds_{a}": top(*v, alan="saniye") for a, v in evre.items()}
                   | {"forecast_written_utc": r["ongoru"]["prova"]["yazildi_utc"], "edit_finished_utc": r["duzeltme"]["bitti_utc"], "code_sha256": b["code_sha256"]})
    return pd.DataFrame(out)


def bolucu(model: str) -> SimpleNamespace:
    """Yalnız kelime bölücü: önce proje arşivinden, yoksa Hugging Face'ten."""
    from transformers import AutoTokenizer

    yer = ROOT / "models" / model
    t = AutoTokenizer.from_pretrained(str(yer) if (yer / "config.json").is_file() else model)
    return SimpleNamespace(encode_continuation=lambda s: t(s, add_special_tokens=False).input_ids)


def ogeler(r: dict, Z, lm, bakilan: dict) -> pd.DataFrame:
    """Bir düzeltmenin sınama cümleleri ve ham puanları. Puan: log p(option_a) − log p(option_b); sıfırdan büyükse model option_a'yı seçer."""
    i = r["istek"]
    g = o.gorev_yukle(lm, i["kural"], i["kelime"], i["bicim"], 200)
    if g.digest() != r["gorev_ozeti"]:
        raise SystemExit(f"{hucre(r)}: görev yeniden kurulamadı (özet kayıttakinden farklı)")
    P, out = o.paneller(lm, g, {k: bakilan[k] for k in o.KURALLAR if k in r["karar"]["risk"]}, "sinama", ilgisiz=False), []
    for n, p in P.items():
        S = {a: Z[f"{b}|{n}"] for a, b in (("before", "base"), ("plain", "yalin"), ("tool", "son"))}
        y, uye = np.asarray(p["y"], bool), o.uyeler(n, S["tool"].shape[1])
        for a, kayit in (("tool", r["sonuc"]["gruplar"].get(n)), ("plain", son_yol(r).get(n))):
            if kayit and uye.any() and abs(100 * float(((S[a] > 0) != y[:, None])[:, uye].mean()) - kayit["yanlis"]) > 1e-6:
                raise SystemExit(f"{hucre(r)} · {n}: ham puanlardan hesaplanan yanlış oranı kayıttakinden farklı ({a})")
        for j, (ad, a, b) in enumerate(p["pairs"]):
            out.append(pd.DataFrame({"cell": hucre(r), "group": n, "item": np.arange(len(y), dtype="int16"), "form": ad, "is_taught_form": n == "kardes" and j == 0, "prompt": p["prompts"], "option_a": a, "option_b": b,
                                     "correct": np.where(y, a, b), **{f"score_{k}": v[:, j].astype("float32") for k, v in S.items()}}))
    return pd.concat(out, ignore_index=True)


def modelin_ogeleri(yollar: list[Path]) -> pd.DataFrame:
    """Tek modelin bütün düzeltmeleri; izlenen kuralların görevleri bir kez kurulur."""
    kayit = [(json.loads(p.read_text(encoding="utf-8")), p) for p in yollar]
    lm = bolucu(kayit[0][0]["model"])
    bakilan = o.bakilan_yukle(lm, o.KURALLAR, kayit[0][0]["istek"]["kelime"], n_sinama=200)
    return pd.concat([ogeler(r, np.load(p.with_suffix(".npz")), lm, bakilan) for r, p in kayit], ignore_index=True)


def butun_ogeler(kok: Path = SINAMA) -> pd.DataFrame:
    yol: dict[str, list[Path]] = {}
    for p in sorted(kok.glob("*_t*.json")):
        yol.setdefault(json.loads(p.read_text(encoding="utf-8"))["model"], []).append(p)
    with ProcessPoolExecutor(6) as h:
        return pd.concat(list(h.map(modelin_ogeleri, yol.values())), ignore_index=True)


def ilk_deney(kok: Path = DENEY) -> pd.DataFrame:
    """İlk deneyin yolları: grubun yanlışı düzeltmenin dört anında ne kadar arttı? J: ayırt etme gücü (1 tam, 0 yok)."""
    out = []
    for p in sorted((kok / "dose").glob("*_ters.json")):
        r, Z = doz.load(p)
        for t in doz.landmarks([doz.cell_table(r, Z)]):
            bas = {"cell": f"{t['model']}|{t['task']}|{t['dokun']}", "model": t["model"], "family": t["family"], "edited_rule": t["task"], "edited_form": bicim(t["task"], t["dokun"]), "direction": "reverse", "seeds": t["n_seeds"]}
            for n, g in t["groups"].items():
                out.append(bas | {"group": n} | grup(n, t["task"]) | {"error_before": g["base"], "change_at_erasure": g["at_erase"], "change_at_worst": g["at_peak"], "change_at_goal": g["at_goal"], "change_at_end": g["at_end"],
                                                                      "j_before": g["j_base"], "j_loss_at_erasure": g["jloss_erase"], "j_loss_at_worst": g["jloss_peak"], "j_loss_at_goal": g["jloss_goal"], "j_loss_at_end": g["jloss_end"]})
    return pd.DataFrame(out)


def gelistirme(yol: Path = TABLO) -> pd.DataFrame:
    """Öngörücünün tablosu: sonuna kadar izlenmiş düzeltmeler. ``now_*`` hiç eğitim yapılmadan, ``step10_*`` ve ``step20_*`` provada okunur."""
    z = np.load(yol)
    ad = {"yanlis": "error", "j": "j", "kirilgan_yarim": "fragile_half", "kirilgan_tam": "fragile_full", "netlik": "clarity", "ayrim": "separation", "d_yanlis": "taught_error", "d_j": "taught_j", "pay": "share_received", "d_doz": "taught_dose"}
    b = json.loads(str(z["bilgi"]))
    t = pd.DataFrame({"model": z["model"], "family": z["aile"], "edited_rule": z["kural"], "edited_form": [bicim(k, f) for k, f in zip(z["kural"], z["bicim"])], "direction": [YON[x] for x in z["yon"]], "recipe": [{"yalin": "plain"}.get(x, x) for x in z["tarif"]],
                      "seed": z["tohum"], "group": z["grup"]} | {a: [grup(n, k)[a] for n, k in zip(z["grup"], z["kural"])] for a in ("group_rule", "relation", "words")} | {"error_before": z["once"], "change_at_end": z["son"], "change_at_worst": z["enkotu"]})
    for i, h in enumerate(b["ham"]):
        t[f"now_{ad[h]}"] = z["ham"][:, i]
    for j, adim in enumerate(b["prova"]):
        for i, h in enumerate(b["erken"]):
            t[f"step{adim}_{ad[h]}"] = z["erken"][:, j, i]
    return t


def hukumler() -> pd.DataFrame:
    """Hükümler, karar sayfalarındaki tablolardan; Türkçe beklenti ve sayılar sayfadaki metindir."""
    d, a = ((k / "karar.md").read_text(encoding="utf-8") for k in (DENEY, SINAMA))
    out = [("first experiment", *m) for m in re.findall(r"^\| (D\d+[ab]?) \| (.*?) \| \*\*(.+?)\*\* \| (.*?) \|$", d, re.M)]
    bas, satir = re.search(r"^\| Model \| Görev \| (B1.*) \|$", d, re.M).group(1).split(" | "), re.search(r"^\| gpt2-medium \| en_number \| (.*) \|$", d, re.M).group(1).split(" | ")
    out += [("first experiment", bas[i][:2], bas[i][3:], satir[i].strip("*"), f"{bas[i + 3]}: {satir[i + 3]}") for i in range(3)]
    out += [("tool test", *m) for m in re.findall(r"^\| (A\d)[^|]*\| (.*?) \| \*\*(.+?)\*\* \| (.*?) \|$", a, re.M)]
    return pd.DataFrame([{"study": s, "id": i, "expectation": BEKLENTI[i], "verdict": HUKUM[h], "expectation_tr": t, "verdict_tr": h, "numbers_tr": n} for s, i, t, h, n in out])


def yaz(klasor: Path, tablolar: dict[str, pd.DataFrame]) -> dict:
    klasor.mkdir(parents=True, exist_ok=True)
    oz = {}
    for ad, t in tablolar.items():
        p = klasor / f"{ad}.parquet"
        t.to_parquet(p, index=False, compression="zstd")
        oz[ad] = {"rows": len(t), "columns": list(t.columns), "bytes": p.stat().st_size}
    (klasor / "summary.json").write_text(json.dumps(oz, ensure_ascii=False, indent=1), encoding="utf-8")
    return oz


def main(argv: list[str] | None = None) -> None:
    a = sys.argv[1:] if argv is None else argv
    if len(a) != 1:
        raise SystemExit(__doc__)
    R = K.oku(SINAMA)
    oz = yaz(Path(a[0]), {"tool_test": sinama(R), "tool_test_cells": hucreler(R), "tool_test_items": butun_ogeler(), "first_experiment": ilk_deney(), "development_edits": gelistirme(), "verdicts": hukumler()})
    for ad, x in oz.items():
        print(f"{ad}: {x['rows']} satır, {len(x['columns'])} sütun, {x['bytes'] / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
