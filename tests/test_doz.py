"""Doz–yanıt çözümlemesi: doz tanımı, aynı dozda ara değer, grup özetleri, hedef adımı ve beceri ölçüleri (model gerekmez)."""
import importlib.util
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location("doz", Path(__file__).parents[1] / "analysis" / "doz.py")
doz = importlib.util.module_from_spec(spec)
spec.loader.exec_module(doz)

N = 200
Y = np.arange(N) % 2 == 0


def margins(dose: np.ndarray, spread: float = 1.0, seed: int = 0) -> np.ndarray:
    """Öğe × çift puanlar: sınıf ayrımı çift başına 4·(1 − doz); sınıf içi yayılım sabit (yanlış oranı dozla değişsin diye)."""
    noise = np.random.default_rng(seed).normal(0, spread, (N, len(dose)))
    noise[Y] -= noise[Y].mean(0)  # sınıf ortalamaları gürültüden etkilenmesin: ayrım tam 4·(1 − doz) olur
    noise[~Y] -= noise[~Y].mean(0)
    return np.where(Y[:, None], 2.0, -2.0) * (1 - np.asarray(dose)) + noise


def record(model: str = "org/Qwen3-0.6B-Base", sib: float = 0.5, hu: float = 0.25, ray_err: float = 0.0) -> tuple[dict, dict]:
    """Yol: 0,5 → 1 → 2 doz. Kardeş dozun ``sib`` katını, Macarca ``hu`` katını alır. Işın doz 1'e kadar yolla aynı (``ray_err`` kadar sapabilir)."""
    panels = {"kardes": {"pairs": ["f0", "f1"], "kind": ["uye", "uye"], "n": N, "y": Y.astype(int).tolist()},
              "dil:hu_harmony": {"pairs": ["g0"], "kind": ["uye"], "n": N, "y": Y.astype(int).tolist()},
              "denetim": {"pairs": ["a/b"], "kind": ["denetim"], "n": N, "y": Y.astype(int).tolist()}}
    at = lambda d, e=0.0: {"kardes": margins([d, sib * d + e]), "dil:hu_harmony": margins([hu * d + e], seed=1), "denetim": margins([1.0], seed=2) + 0.1 * d}
    Z = {f"base|{n}": v for n, v in at(0.0).items()}
    for t, d in zip((1, 2, 3), (0.5, 1.0, 2.0)):
        Z |= {f"s0|t{t}|{n}": v for n, v in at(d).items()}
        Z |= {f"s1|t{t}|{n}": v for n, v in at(d).items()}
    for i, d in enumerate((0.5, 1.0)):
        Z |= {f"ray|{i}|{n}": v for n, v in at(d, ray_err).items()}
    rec = {"model": model, "task": "tr_harmony", "yon": "ters", "dokun": "plural", "direction": -1.0, "steps": [1, 2, 3], "panels": panels, "seeds": {"0": {}, "1": {}},
           "ray": {"points": [{"target": 0.5, "reached": True}, {"target": 1.0, "reached": True}, {"target": 1.5, "reached": False}]}, "ray2": {"points": []}}
    return rec, Z


def test_family_and_group_names():
    assert doz.family("Qwen/Qwen3-1.7B-Base") == "Qwen3" and doz.family("ytu-ce-cosmos/turkish-gpt2-large") == "turkish-gpt2" and doz.family("ai-forever/mGPT") == "mGPT"
    assert doz.group_of("kardes", "tr_harmony") == "kardes" and doz.group_of("dil:hu_harmony", "tr_harmony") == "dil:benzer"
    assert doz.group_of("dil:en_number", "tr_harmony") == "dil:ilgisiz" and doz.group_of("gercek:fi_harmony", "hu_harmony") == "dil-gercek:benzer"
    # Aynı dilin başka kuralı ayrı bir gözdür (dört göz: tür aynı/başka × dil aynı/başka); iki dilde aynı tür kural 'benzer' sayılır.
    assert doz.group_of("dil:es_gender", "es_number") == "ayni-dil:ilgisiz" and doz.group_of("gercek:es_number", "es_gender") == "ayni-dil-gercek:ilgisiz"
    assert doz.group_of("denetim:es_gender", "es_number") == "ayni-dil-denetim:ilgisiz" and doz.group_of("dil:es_number", "en_number") == "dil:benzer" == doz.group_of("dil:en_number", "es_number")
    assert doz.group_of("dil:es_gender", "en_number") == "dil:ilgisiz" and doz.group_of("dil:bilinmeyen", "tr_harmony") == "dil:ilgisiz"


def test_dose_is_touched_form_movement_in_units_of_its_own_separation():
    c = doz.Cell(*record())
    path = c.curve("path", "0")
    assert len(path) == 4 and path[0] is c.base
    assert np.allclose([c.dose(p) for p in path], [0.0, 0.5, 1.0, 2.0], atol=1e-9)  # gürültü iki ölçümde aynı olduğu için tam çıkar
    assert len(c.curve("ray")) == 3  # ulaşılamayan hedef eğriye girmez
    assert c.sources() == ["ray"] and c.curve("lora1", "0") == [c.base]


def test_interpolation_at_matched_dose_and_unreached_dose():
    c = doz.Cell(*record())
    path = c.curve("path", "0")
    mid = c.at_dose(path, 0.75)
    assert np.allclose(mid["kardes"], (path[1]["kardes"] + path[2]["kardes"]) / 2)
    assert abs(c.dose(mid) - 0.75) < 1e-9
    assert c.at_dose(path, 3.0) is None and c.at_dose(c.curve("ray"), 1.5) is None
    assert np.allclose(c.at_dose(path, 2.0)["kardes"], path[3]["kardes"])  # tam ölçüm noktasında ara değer o noktanın kendisidir


def test_group_stats_exclude_touched_form_and_report_received_dose():
    c = doz.Cell(*record(sib=0.5, hu=0.25))
    g = c.group_stats(c.at_dose(c.curve("path", "0"), 1.0))
    assert abs(g["kardes"]["received"] - 0.5) < 1e-9 and abs(g["dil:hu_harmony"]["received"] - 0.25) < 1e-9  # kardeş, dozun yarısını aldı
    assert g["kardes"]["wrong"] > g["kardes"]["wrong_base"] and "wrong" not in g["denetim"] and abs(g["denetim"]["drift"]) < 1e-9
    assert c.keep("kardes").tolist() == [False, True] and c.keep("denetim").tolist() == [True]


def test_goal_is_first_step_where_touched_form_is_reversed():
    c = doz.Cell(*record())
    goal = c.goal("0")
    assert goal["step"] == 3 and abs(goal["dose"] - 2.0) < 1e-9  # doz 2: ayrım tam ters; J ≤ −0,9 ilk kez burada
    assert c.final("0")["step"] == 3


def test_cell_table_and_skill_against_baselines():
    good, other = doz.cell_table(*record()), doz.cell_table(*record(model="org/mGPT", sib=0.9, hu=0.5))
    assert good["family"] == "Qwen3" and good["groups"]["dil:hu_harmony"]["kind"] == "dil:benzer" and good["groups"]["denetim"]["member"] is False
    assert good["sources"] == ["ray"] and abs(good["max_dose"]["ray"] - 1.0) < 1e-9
    assert good["doses"]["1.0"]["ray"] is not None and good["doses"]["1.5"]["ray"] is None and good["doses"]["3.0"]["path"] is None
    s = doz.skill([good, other], 1.0)
    assert s["n"] == 4 and s["n_cells"] == 2 and s["n_families"] == 2
    assert s["mae_forecast"] < 1e-9 and s["mae_nochange"] > 1.0  # ışın yolla aynı: hata 0; "değişmez" tahmini yanılıyor
    assert s["mae_prior"] > 1.0 and s["mae_seed_ceiling"] < 1e-9  # öncelik diğer aileden gelir (farklı oranlar); iki tohum aynı: tavan 0
    assert s["skill_vs_prior"] > 0.99
    bad = doz.skill([doz.cell_table(*record(ray_err=0.4)), other], 1.0)
    assert bad["mae_forecast"] > 1.0  # ışın saparsa hata görünür
    assert doz.skill([good], 3.0) == {"dose": 3.0, "n": 0}  # kimsenin ulaşmadığı doz: boş


def test_per_seed_lora_ray_is_a_source():
    rec, Z = record()
    for sd in ("0", "1"):  # uyarlayıcı ışını: yolun doz 0,5 ve 1 noktalarıyla aynı
        rec["seeds"][sd] = {"lora_rays": {"1": {"points": [{"target": 0.5, "reached": True}, {"target": 1.0, "reached": True}]}}}
        for i, t in enumerate((1, 2)):
            Z |= {f"lora1|s{sd}|{i}|{n}": Z[f"s{sd}|t{t}|{n}"] for n in rec["panels"]}
    rec["lora_k"] = [1]
    t = doz.cell_table(rec, Z)
    assert t["sources"] == ["ray", "lora1"] and abs(t["max_dose"]["lora1"] - 1.0) < 1e-9
    assert t["doses"]["0.75"]["lora1"]["kardes"]["wrong"] == t["doses"]["0.75"]["path"]["kardes"]["wrong"]
    assert doz.skill([t], 1.0, source="lora1")["mae_forecast"] < 1e-9


def test_landmarks_peak_erase_goal_and_end():
    rec, Z = record()
    t = doz.cell_table(rec, Z)
    L = doz.landmarks([t])
    assert len(L) == 1 and L[0]["goal_step"] == 3 and L[0]["seeds_goal"] == 2 and abs(L[0]["final_dose"] - 2.0) < 1e-9
    g = L[0]["groups"]["kardes"]
    assert g["at_goal"] == g["at_end"] == g["at_peak"] and g["at_erase"] < g["at_end"]  # bu kayıtta bozulma dozla tekdüze artıyor: en kötü an sondur
    assert abs(g["received_erase"] - 0.5) < 1e-9 and abs(g["peak_dose"] - 2.0) < 1e-9
    Z2 = dict(Z)
    for sd in ("0", "1"):  # son adımda kardeş toparlansın: en kötü an artık ortadaki adım
        Z2[f"s{sd}|t3|kardes"] = np.column_stack([Z[f"s{sd}|t3|kardes"][:, 0], Z["base|kardes"][:, 1]])
    g2 = doz.landmarks([doz.cell_table(rec, Z2)])[0]["groups"]["kardes"]
    assert abs(g2["at_end"]) < 1e-9 and g2["at_peak"] > 0 and abs(g2["peak_dose"] - 1.0) < 1e-9


def test_landmark_skill_and_markdown():
    tabs = [doz.cell_table(*record(model=m, sib=a, hu=b)) for m, a, b in (("org/Qwen3-0.6B-Base", 0.5, 0.25), ("org/mGPT", 0.9, 0.5), ("org/gpt2", 0.7, 0.3), ("org/OLMo", 0.6, 0.4))]
    k = doz.landmark_skill(tabs, "at_end", "ray", 1.0)
    assert k["n"] == 8 and k["n_families"] == 4 and k["mae_calibrated"] < k["mae_nochange"]  # doz 1'deki öngörü son durumla ilişkili
    assert doz.landmark_skill(tabs, "at_end", "lora1")["n"] == 0  # bu kayıtlarda uyarlayıcı ışını yok
    md = doz.markdown({"ters|ray|1.0": doz.skill(tabs, 1.0)}, doz.landmarks(tabs), {"at_end|ray": k})
    assert "Doz–yanıt" in md and "| ters | ray | 1,00 |" in md and "| at_end | ray |" in md


def test_shifted_wrong_model():
    B = margins([0.0, 0.0])
    assert np.allclose(doz.shifted_wrong(B, Y, np.array([0.0, 0.0])), 100 * ((B > 0) != Y[:, None]).mean(0))  # kaydırma yok: özgün yanlış oranı
    w = doz.shifted_wrong(B, Y, np.array([1.0, 0.5]))
    assert 40 < w[0] < 60 and w[1] < w[0]  # sınıflar üst üste gelince yazı-tura; yarı yolda daha az
    assert doz.shifted_wrong(B, Y, np.array([-1.0, -1.0])).max() <= doz.shifted_wrong(B, Y, np.array([0.0, 0.0])).max()  # ayrım büyürse yanlış artmaz


def test_erase_forecast_from_mid_dose_share():
    rec, Z = record(sib=0.6, hu=0.3)  # ışın doz 0,5'te yolla aynı: paylar 0,6 ve 0,3
    c = doz.Cell(rec, Z)
    f = c.forecast("ray")
    assert abs(f["kardes"]["received"] - 0.6) < 1e-9 and abs(f["dil:hu_harmony"]["received"] - 0.3) < 1e-9 and "denetim" not in f
    er = c.erase("0")["groups"]
    assert abs(er["kardes"]["received"] - 0.6) < 1e-9  # bu kayıtta pay dozla doğrusal: silinme anında gerçekleşen de aynı
    assert abs(f["kardes"]["wrong"] - er["kardes"]["wrong"]) < 1e-9  # kayıt tam olarak ortalama kaydırmayla üretildi: model birebir tutar
    assert c.forecast("ray", D=1.4) is None
    assert np.array_equal(c.at_dose(c.curve("ray"), 1.02)["kardes"], c.curve("ray")[-1]["kardes"])  # en büyük dozun yüzde 3 üstüne kadar: en yakın nokta
    tabs = [doz.cell_table(*record(model=m, sib=a, hu=b)) for m, a, b in (("org/Qwen3-0.6B-Base", 0.6, 0.3), ("org/mGPT", 0.9, 0.5), ("org/gpt2", 0.7, 0.2))]
    assert set(tabs[0]["forecast"]) == {"ray@0.25", "ray@0.5", "ray@0.75", "ray@lin", "ray@quad", "adim1@-", "adim2@-", "adim3@-"} | {f"prova@{D}" for D in doz.REHEARSAL_DOSES} and tabs[0]["forecast"]["ray@0.5"]["seeds"] == {}
    assert doz.fkey("ray") == f"ray@{doz.DEFAULT_MODE}" and doz.fkey("lora1@0.75") == "lora1@0.75" and doz.fkey("lora1@lin") == "lora1@lin" and doz.fkey("adim3") == "adim3@-"
    assert doz.forecast_skill(tabs, "ray@lin", "received")["mae_forecast"] < 1e-9 and doz.forecast_skill(tabs, "ray@quad", "received")["mae_forecast"] < 1e-9  # pay dozla değişmiyorsa uzatma da aynı sonucu verir
    assert doz.forecast_skill(tabs, "ray@0.75", "received")["mae_forecast"] < 1e-9  # bu kayıtta pay her dozda aynı
    rows = doz.forecast_rows(tabs, "ray")
    assert len(rows) == 6 and {r["kind"] for r in rows} == {"kardes", "dil:benzer"}
    for unit in ("received", "wrong"):
        k = doz.forecast_skill(tabs, "ray", unit)
        assert k["n"] == 6 and k["mae_forecast"] < 1e-9 < k["mae_prior"] and k["skill_vs_prior"] > 0.99 and abs(k["bias_forecast"]) < 1e-9
    assert doz.forecast_skill(tabs, "ray", "wrong", only_other=True)["n"] == 3 and doz.forecast_skill(tabs, "lora1")["n"] == 0
    md = doz.markdown({}, doz.landmarks(tabs), {}, {"x": doz.forecast_skill(tabs, "ray", "received")})
    assert "Silinme anı öngörüsü" in md and "| ters | ray | pay | hepsi | 6 |" in md


def test_forecast_in_repair_direction_moves_classes_apart():
    rec, Z = record(sib=0.6, hu=0.3)
    c = doz.Cell(rec, Z)
    base = c.group_stats(c.base)["kardes"]["wrong"]
    assert c.forecast("ray")["kardes"]["wrong"] > base  # ters öğretme: yanlış artar
    rec2 = dict(rec) | {"direction": 1.0, "yon": "onar"}
    Z2 = {k: (2 * Z[f"base|{k.split('|')[-1]}"] - v if not k.startswith("base|") else v) for k, v in Z.items()}  # aynı büyüklükte, ters yönde hareket: ayrım büyür
    c2 = doz.Cell(rec2, Z2)
    f2 = c2.forecast("ray")
    assert abs(f2["kardes"]["received"] - 0.6) < 1e-9 and f2["kardes"]["wrong"] <= base  # onarım: pay yine 0,6; yanlış artmaz


def test_monotone_fit_pools_violations_and_interpolates():
    kx, ky = doz.monotone_fit([3, 1, 2, 4], [10.0, 0.0, 12.0, 20.0])
    assert kx == [1, 2, 3, 4] and ky == [0.0, 11.0, 11.0, 20.0]  # 12 ve 10 sıra bozuyor: ortalamaları alınır
    assert all(b >= a for a, b in zip(ky, ky[1:]))
    assert float(np.interp(0.0, kx, ky)) == 0.0 and float(np.interp(9.0, kx, ky)) == 20.0  # uçların dışında sabit


def test_recovery_curve_is_fitted_on_other_families_and_can_be_frozen():
    fams = [("org/Qwen3-0.6B-Base", 0.6, 0.30), ("org/mGPT", 0.9, 0.50), ("org/gpt2", 0.7, 0.20), ("org/OLMo", 0.8, 0.40)]
    tabs = [doz.cell_table(*record(model=m, sib=a, hu=b)) for m, a, b in fams]
    assert {r["kind"] for r in doz.recovery_rows(tabs, "ray")} == {"dil:benzer"}  # aynı kuralın uydurma biçimleri dışarıda
    k = doz.recovery_skill(tabs, "ray", "end_received")
    assert k["n"] == 4 and k["n_families"] == 4 and k["mae_calibrated"] < k["mae_nochange"]
    assert doz.recovery_skill(tabs[:2], "ray", "end_wrong").get("too_few_families")
    cal = doz.calibration(tabs, "ray")
    assert set(cal["curves"]) == {"end_wrong", "peak_wrong", "end_received", "peak_received"} and len(cal["families"]) == 4
    got = doz.apply_calibration(cal, "end_received", 0.4)
    assert got[1] <= got[0] <= got[2] and abs((got[2] - got[1]) - 2 * cal["curves"]["end_received"]["half_width_80"]) < 1e-12
    assert doz.apply_calibration({"curves": {}}, "end_wrong", 1.0) is None
    md = doz.markdown({}, [], {}, None, {"x": k, "y": doz.recovery_skill(tabs[:2], "ray", "end_wrong")})
    assert "tekdüze eğriyle" in md and "aile sayısı yetersiz" in md


def test_locked_test_uses_only_dev_information(tmp_path):
    dev = [doz.cell_table(*record(model=m, sib=a, hu=b)) for m, a, b in (("org/Qwen3-0.6B-Base", 0.6, 0.30), ("org/mGPT", 0.9, 0.50), ("org/gpt2", 0.7, 0.20), ("org/OLMo", 0.8, 0.40))]
    test = [doz.cell_table(*record(model="org/Phi-4-mini", sib=0.5, hu=0.45))]
    cal = doz.calibration(dev, "ray")
    k = doz.locked_test(dev, test, cal, "ray")
    assert k["n"] == 2 and k["n_dev_cells"] == 4 and k["new_families"] == ["Phi-4-mini"] and k["source"] == doz.fkey("ray")
    assert k["erase"]["wrong"]["mae_forecast"] < 1e-9 < k["erase"]["wrong"]["mae_prior"] and k["erase"]["wrong"]["forecast_beats_prior_in"] == 2
    assert set(k["later"]) == {"end_wrong", "peak_wrong", "end_received", "peak_received"} and k["later"]["end_wrong"]["n"] == 1 and 0.0 <= k["later"]["end_wrong"]["coverage_80"] <= 1.0
    again = doz.locked_test(dev, test + [doz.cell_table(*record(model="org/SmolLM2-360M", sib=0.1, hu=0.9))], cal, "ray")
    assert again["later"]["end_wrong"]["half_width_80"] == k["later"]["end_wrong"]["half_width_80"]  # aralık sınama verisinden etkilenmez
    md = doz.locked_markdown(k)
    assert "Kilitli sınama" in md and "Phi-4-mini" in md and "beklenen 0,80" in md
    assert doz.locked_test(dev, [], cal, "ray")["n"] == 0 and "Sınama hücresi yok" in doz.locked_markdown({"n": 0})


def test_linear_and_quadratic_extrapolation_of_the_share_curve():
    """Pay dozla artıyorsa (silinmeye yaklaşırken hızlanma) "lin" ve "quad" bunu doz 1'e taşır; tek dozdaki pay geride kalır."""
    rec, Z = record(sib=0.6, hu=0.3)
    c = doz.Cell(rec, Z)
    grow = {0.25: 0.40, 0.5: 0.50, 0.75: 0.70}  # Macarcanın payı dozla artıyor: 0,40 → 0,50 → 0,70 (ikinci fark 0,10)
    c.shares = lambda source, seed, D: {"kardes": np.array([1.0]), "dil:hu_harmony": np.array([grow[D]])} if D in grow else None
    f = {m: c.forecast("ray", mode=m)["dil:hu_harmony"]["received"] for m in doz.MODES}
    assert abs(f["0.5"] - 0.50) < 1e-9 and abs(f["0.75"] - 0.70) < 1e-9
    assert abs(f["lin"] - 0.90) < 1e-9  # 0,70 + (0,70 − 0,50) / 0,25 × 0,25
    assert abs(f["quad"] - 1.00) < 1e-9  # 3·0,70 − 3·0,50 + 0,40
    c.shares = lambda source, seed, D: {"kardes": np.array([1.0]), "dil:hu_harmony": np.array([grow[D]])} if D in (0.25, 0.5) else None
    assert abs(c.forecast("ray", mode="lin")["dil:hu_harmony"]["received"] - 0.70) < 1e-9  # yalnız iki doza ulaşıldı: 0,50 + (0,10 / 0,25) × 0,5
    assert abs(c.forecast("ray", mode="quad")["dil:hu_harmony"]["received"] - 0.70) < 1e-9  # üç doz yoksa doğruya düşer
    c.shares = lambda source, seed, D: {"kardes": np.array([1.0]), "dil:hu_harmony": np.array([0.4])} if D == 0.25 else None
    assert abs(c.forecast("ray", mode="lin")["dil:hu_harmony"]["received"] - 0.40) < 1e-9 and c.forecast("ray", mode="0.5") is None
    c.shares = lambda source, seed, D: None
    assert c.forecast("ray", mode="lin") is None


def test_groups_the_model_does_not_know_are_excluded_from_forecast_tests():
    rec, Z = record(sib=0.6, hu=0.3)
    t = doz.cell_table(rec, Z)
    assert t["touched_j_base"] > 0.9 and set(t["j_base"]) == {"kardes", "dil:hu_harmony"} and len(doz.forecast_rows([t], "ray")) == 2
    weak = dict(t) | {"j_base": {"kardes": 0.95, "dil:hu_harmony": 0.3}}  # model Macarca kuralı bilmiyor: o grup çıkar
    assert [r["panel"] for r in doz.forecast_rows([weak], "ray")] == ["kardes"]
    assert doz.forecast_rows([dict(t) | {"touched_j_base": 0.2}], "ray") == []  # dokunulan biçimde kural yoksa hücre çıkar


def test_step_forecast_reads_share_from_the_real_path_without_scaling():
    rec, Z = record(sib=0.6, hu=0.3)  # yolun 1., 2., 3. adımları doz 0,5 · 1 · 2
    c = doz.Cell(rec, Z)
    f1 = c.forecast("adim1", "0")
    assert abs(f1["kardes"]["received"] - 0.6) < 1e-9 and abs(f1["dil:hu_harmony"]["received"] - 0.3) < 1e-9  # pay = alınan doz / o andaki doz
    assert c.forecast("adim9", "0") is None  # o adım ölçülmemiş
    Z0 = dict(Z) | {f"s0|t1|{n}": Z[f"base|{n}"] for n in rec["panels"]}  # 1. adımda hiçbir şey oynamadı: pay tanımsız
    assert doz.Cell(rec, Z0).forecast("adim1", "0") is None
    t = doz.cell_table(rec, Z)
    assert t["steps_to_erase"] == {"0": 2, "1": 2} and len(t["wrong_curve"]["kardes"]) == len(doz.SHARE_GRID)
    assert doz.forecast_skill([t], "adim1", "received")["mae_forecast"] < 1e-9


def test_wrong_curve_and_share_calibration():
    fams = [("org/Qwen3-0.6B-Base", 0.6, 0.30), ("org/mGPT", 0.9, 0.50), ("org/gpt2", 0.7, 0.20), ("org/OLMo", 0.8, 0.40)]
    tabs = [doz.cell_table(*record(model=m, sib=a, hu=b)) for m, a, b in fams]
    rows = doz.forecast_rows(tabs, "ray")
    r = rows[0]
    assert abs(doz.curve_wrong(r, r["f_received"]) - r["f_wrong"]) < 2.0  # eğriden okunan değer, çift çift hesaba yakın (tek çiftli grupta aynı ızgara hatası)
    assert doz.curve_wrong(r, 0.0) == 0.0 and doz.curve_wrong({"curve": None, "wrong_base": 1.0}, 0.3) is None
    k = doz.calibrated_skill(tabs, "ray")
    assert k["n"] == 8 and k["n_families"] == 4 and k["received"]["mae_calibrated"] <= k["received"]["mae_prior"] + 1e-9  # bu kayıtlarda öngörü zaten tam: ayar bozmaz
    assert doz.calibrated_skill(tabs[:2], "ray").get("too_few_families")
    cal = doz.share_calibration(tabs, "ray")
    assert cal["n_groups"] == 8 and all(b >= a for a, b in zip(cal["y"], cal["y"][1:]))
    md = doz.markdown({}, [], {}, None, None, {"x": k})
    assert "Payın tekdüze ayarı" in md


def test_rehearsal_sources_and_early_curve():
    fams = [("org/Qwen3-0.6B-Base", 0.6, 0.30), ("org/mGPT", 0.9, 0.50), ("org/gpt2", 0.7, 0.20)]
    tabs = [doz.cell_table(*record(model=m, sib=a, hu=b)) for m, a, b in fams]
    t = tabs[0]
    assert t["rehearsal_steps"] == {"0.1": 1.0, "0.25": 1.0, "0.5": 1.0, "0.75": 2.0, "0.9": 2.0}  # doz 0,5'e 1. adımda, 0,75 ve 0,9'a 2. adımda varılıyor
    assert abs(t["forecast"]["prova@0.5"]["mean"]["kardes"]["received"] - 0.6) < 1e-9
    E = doz.early_curve(tabs)
    labels = [e["source"] for e in E["rows"]]
    assert "adim1@-" in labels and "prova@0.5" in labels and "lora1@0.5" not in labels  # bu kayıtlarda uyarlayıcı ışını yok
    assert all(e["n"] == 6 and e["mae_received"] < 1e-9 for e in E["rows"]) and E["full_steps"] == 3 and E["baselines"]["prior_received"] > 0.05
    md = doz.markdown({}, [], {}, None, None, None, E)
    assert "Ne kadar erken görülebilir" in md and "prova: doz 0,5 olana kadar" in md and "Tam düzeltme 3 adımdır" in md
    assert E["erase_step_mean"] == 2.0 and E["erase_step_range"] == [2, 2] and "ortalama 2,0. adımda siliniyor" in md
    assert doz.early_curve([]) == {}


def test_rehearsal_recorded_in_the_forecast_stage_is_used_when_there_is_no_path():
    rec, Z = record(sib=0.6, hu=0.3)
    only = {k: v for k, v in Z.items() if not k.startswith(("s0|", "s1|"))}  # yol yok
    for sd in ("0", "1"):  # öngörü evresinde kısa prova: yolun 1. ve 2. adımlarıyla aynı diziler, ayrı anahtarla
        for t in (1, 2):
            only |= {f"prova|s{sd}|t{t}|{n}": Z[f"s{sd}|t{t}|{n}"] for n in rec["panels"]}
    c = doz.Cell(rec, only)
    assert c.seeds == [] and c.rseeds == ["0", "1"] and len(c.curve("prova", "0")) == 3
    f = c.forecast("prova", "0", "0.5")
    assert abs(f["kardes"]["received"] - 0.6) < 1e-9
    t = doz.cell_table(rec, only)
    assert "prova@0.75" in t["forecast"] and t["rehearsal_steps"]["0.75"] == 2.0 and t["rehearsal_steps"]["0.5"] == 1.0
    full = doz.Cell(rec, Z)
    assert np.array_equal(full.curve("prova", "0")[1]["kardes"], full.curve("path", "0")[1]["kardes"])  # ayrı kayıt yoksa prova = yolun başı
    assert t["rehearsal_vs_path"] is None and doz.cell_table(rec, Z)["rehearsal_vs_path"] is None  # ortak adım yok: karşılaştırma yok
    both = dict(Z) | {f"prova|s0|t{k}|{n}": Z[f"s0|t{k}|{n}"] + (0.25 if (k, n) == (2, "kardes") else 0.0) for k in (1, 2) for n in rec["panels"]}
    chk = doz.cell_table(rec, both)["rehearsal_vs_path"]
    assert chk["arrays"] == 2 * len(rec["panels"]) and abs(chk["max_abs_diff"] - 0.25) < 1e-9  # prova ile yol ayrışırsa görülür
    empty = both | {"s0|t1|bos": np.zeros((0, 2)), "prova|s0|t1|bos": np.zeros((0, 2))}  # üyesi olmayan grup (ör. o dilde fiil havuzu yok): boş dizi çökertmemeli
    assert doz.cell_table(rec, empty)["rehearsal_vs_path"] == chk


def test_recipe_comparison_and_locked_cli(tmp_path):
    import json as js

    a = [doz.cell_table(*record(sib=0.6, hu=0.3))]
    b = [doz.cell_table(*record(sib=0.6, hu=0.6))]  # ikinci tarifte Macarca iki kat etkileniyor
    C = doz.compare_recipes(a, b)
    assert len(C) == 1 and C[0]["groups"]["dil:hu_harmony"]["at_erase"][1] > C[0]["groups"]["dil:hu_harmony"]["at_erase"][0]
    assert C[0]["groups"]["kardes"]["at_end"][0] == C[0]["groups"]["kardes"]["at_end"][1] and doz.compare_recipes(a, []) == []
    md = doz.recipes_markdown(C, "olağan", "korumasız")
    assert "olağan ↔ korumasız" in md and "| Qwen3-0.6B-Base | tr_harmony [plural] | dil:hu_harmony | dil:benzer |" in md
    dev, test = tmp_path / "dev", tmp_path / "test"
    dev.mkdir(), test.mkdir()
    for root, cells in ((dev, [("org/Qwen3-0.6B-Base", 0.6, 0.3), ("org/mGPT", 0.9, 0.5), ("org/gpt2", 0.7, 0.2)]), (test, [("org/Phi-4-mini", 0.5, 0.45)])):
        for m, sib, hu in cells:
            rec, Z = record(model=m, sib=sib, hu=hu)
            (root / f"{m.split('/')[-1]}_tr_harmony_ters.json").write_text(js.dumps(rec))
            np.savez(root / f"{m.split('/')[-1]}_tr_harmony_ters.npz", **Z)
    doz.main_freeze(dev, "ray", min_seeds=2)
    doz.main_locked(dev, test, "ray@0.5", "adim1")
    out = js.loads((test / "kilitli_sinama.json").read_text())
    assert set(out) == {"ray@0.5", "adim1"} and out["ray@0.5"]["n"] == 2 and out["ray@0.5"]["later"] and out["adim1"]["later"] == {}  # ayar eğrisi yalnız kurulduğu kaynağa uygulanır
    assert len(out["ray@0.5"]["dev_cells"]) == 3 and out["ray@0.5"]["prior_at_freeze"]["n_dev_cells"] == 3  # öncelik: yolu bitmiş geliştirme hücreleri; dondurma anındakilerle de verilir
    assert abs(out["ray@0.5"]["prior_at_freeze"]["wrong"] - out["ray@0.5"]["erase"]["wrong"]["mae_prior"]) < 1e-12 and "Yalnız ayar eğrisinin dondurulduğu andaki 3 hücreyle" in (test / "kilitli_sinama.md").read_text()
    rec, Z = record(model="org/OLMo-2", sib=0.1, hu=0.9)  # koşusu süren (tek tohumlu) geliştirme hücresi önceliğe girmez
    rec["seeds"] = {"0": {}}
    (dev / "OLMo-2_tr_harmony_ters.json").write_text(js.dumps(rec))
    np.savez(dev / "OLMo-2_tr_harmony_ters.npz", **{k: v for k, v in Z.items() if not k.startswith("s1|")})
    doz.main_locked(dev, test, "ray@0.5")
    again = js.loads((test / "kilitli_sinama.json").read_text())["ray@0.5"]
    assert again["dev_cells"] == out["ray@0.5"]["dev_cells"] and again["erase"] == out["ray@0.5"]["erase"] and len(doz.read_tables(dev)) == 4
    (dev / "OLMo-2_tr_harmony_ters.json").unlink(), (dev / "OLMo-2_tr_harmony_ters.npz").unlink()
    doz.main_freeze(dev, "ray", "adim1", min_seeds=2)  # iki kaynak: ikincisi 'others' altında; her biri kendi öngörüsüne uygulanır
    cal = js.loads((dev / "doz_ayar.json").read_text())
    assert cal["source"] == "ray@0.5" and list(cal["others"]) == ["adim1@-"] and "beats_prior" in cal["curves"]["end_wrong"] and cal["min_seeds"] == 2
    doz.main_locked(dev, test, "ray@0.5", "adim1")
    assert js.loads((test / "kilitli_sinama.json").read_text())["adim1"]["later"]
    doz.main_freeze(dev, "ray", min_seeds=3)  # hücrelerde iki tohum var: yarım sayılır, eğri kurulamaz
    assert js.loads((dev / "doz_ayar.json").read_text())["curves"] == {} and len(doz.read_tables(dev, 3)) == 0 and len(doz.read_tables(dev)) == 3
    assert (test / "kilitli_sinama.md").read_text().count("# Kilitli sınama") == 2


def test_family_groups_sizes_of_the_same_model():
    assert doz.family("openai-community/gpt2-large") == doz.family("openai-community/gpt2") == "gpt2"
    assert doz.family("Finnish-NLP/gpt2-finnish") == "gpt2-finnish" and doz.family("HuggingFaceTB/SmolLM2-360M") == doz.family("HuggingFaceTB/SmolLM2-1.7B") == "SmolLM2"
    assert doz.family("Qwen/Qwen3-1.7B-Base") == "Qwen3" and doz.family("ytu-ce-cosmos/turkish-gpt2-large") == "turkish-gpt2"


def test_selection_record_and_cells_that_came_after_it(tmp_path, monkeypatch):
    """Seçim kaydı depo kaydından çıkar; sonradan gelen hücreler ayrı bölümde, yeniden ayar yapılmadan değerlendirilir."""
    import json as js
    import subprocess

    import pytest

    monkeypatch.chdir(tmp_path)
    git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], check=True, capture_output=True, text=True).stdout
    git("init", "-q")
    root = Path("results/dev/x")
    root.mkdir(parents=True)
    Path("analysis").mkdir()
    Path("analysis/doz.py").write_text(f"PRIMARY = {doz.PRIMARY!r}  # açıklama\n")

    def put(model, sib, hu):
        rec, Z = record(model=model, sib=sib, hu=hu)
        stem = f"{model.split('/')[-1]}_tr_harmony_ters"
        (root / f"{stem}.json").write_text(js.dumps(rec))
        np.savez(root / f"{stem}.npz", **Z)
        return stem

    first = [put("org/Qwen3-0.6B-Base", 0.6, 0.3), put("org/mGPT", 0.9, 0.5)]
    (root / "doz_ozet.json").write_text("[]")  # türetilmiş dosya: hücre sayılmaz
    git("add", "-A")
    git("commit", "-q", "-m", "seçim")
    later = put("org/OLMo-2", 0.7, 0.4)  # depoya girmemiş, sonradan gelen hücre
    assert doz.selection_cells("HEAD", root) == sorted(first)
    doz.main_select(root, "HEAD")
    sel = js.loads((root / "doz_secim.json").read_text())
    assert sel["cells"] == sorted(first) and sel["primary"] == list(doz.PRIMARY) and len(sel["commit"]) == 40
    tables = doz.read_tables(root)
    assert sorted(t["file"] for t in tables) == sorted(first + [later])
    V = doz.after_selection(tables, sel | {"primary": ["adim1"]})
    assert V["adim1"]["n_cells"] == 1 and V["adim1"]["n_dev_cells"] == 2 and V["adim1"]["new_families"] == ["OLMo-2"] and V["adim1"]["erase"]["received"]["mae_forecast"] < 1e-9
    assert doz.after_selection([t for t in tables if t["file"] in first], sel) == {}  # sonradan gelen hücre yoksa boş
    doz.main(root)
    assert "## 8. Seçimden sonra gelen geliştirme hücreleri" in (root / "doz.md").read_text()
    Path("analysis/doz.py").write_text('PRIMARY = ("başka",)\n')
    git("commit", "-q", "-am", "değişti")
    with pytest.raises(SystemExit):
        doz.main_select(root, "HEAD")


def test_warning_skill_counts_and_baselines():
    rows = [{"erase_wrong": 20.0, "f_wrong": 15.0, "kind": "kardes"}, {"erase_wrong": 12.0, "f_wrong": 4.0, "kind": "dil:benzer"}, {"erase_wrong": 1.0, "f_wrong": 11.0, "kind": "dil:ilgisiz"},
            {"erase_wrong": 0.0, "f_wrong": 0.5, "kind": "dil-gercek:ilgisiz"}, {"erase_wrong": 4.0, "f_wrong": 3.5, "kind": "gercek"}]
    w = doz.warning_skill(rows, 10.0)
    assert w["n"] == 5 and w["base_rate"] == 0.4 and w["n_other"] == 3
    assert w["all"]["öngörü"] == {"warned_changed": 1, "warned_unchanged": 1, "silent_changed": 1, "silent_unchanged": 2, "recall": 0.5, "precision": 0.5, "accuracy": 0.6}
    assert w["all"]["kural türü benzerse uyar"]["warned_changed"] == 2 and w["all"]["kural türü benzerse uyar"]["warned_unchanged"] == 1 and w["all"]["her zaman uyar"]["precision"] == 0.4
    assert w["other"]["öngörü"]["accuracy"] == 1 / 3 and w["other"]["kural türü benzerse uyar"]["accuracy"] == 1.0
    low = doz.warning_skill(rows, 3.0)
    assert low["all"]["öngörü"]["warned_changed"] == 3 and low["all"]["öngörü"]["silent_changed"] == 0 and low["all"]["öngörü"]["warned_unchanged"] == 1
    md = "\n".join(doz.warning_markdown({"lora1@0.5": {"10.0": w, "3.0": low}}))
    assert "eşik 10 puan · bütün üye gruplar (5 grup; eşiği geçenlerin oranı 0,40)" in md and "yalnız başka dil grupları (3 grup" in md and "| kural türü benzerse uyar | 2 | 1 | 0 | 2 |" in md
    assert doz.warning_skill([], 10.0)["n"] == 0 and doz.warning_markdown({"x": {"10.0": doz.warning_skill([], 10.0)}}) == []


def test_blend_of_forecast_and_prior_is_reported():
    tabs = [doz.cell_table(*record(model=m, sib=a, hu=b)) for m, a, b in [("org/Qwen3-0.6B-Base", 0.6, 0.30), ("org/mGPT", 0.9, 0.50), ("org/gpt2", 0.7, 0.20)]]
    k = doz.forecast_skill(tabs, "adim1", "received")
    assert k["mae_forecast"] < 1e-9 and abs(k["mae_blend"] - k["mae_prior"] / 2) < 1e-9  # öngörü kusursuzsa karma, önceliğin hatasının yarısını taşır
    lt = doz.locked_test(tabs[:2], tabs[2:], {"curves": {}}, "adim1")
    assert abs(lt["erase"]["received"]["mae_blend"] - lt["erase"]["received"]["mae_prior"] / 2) < 1e-9 and "Karma hata" in doz.locked_markdown(lt) and lt["warning"]["10.0"]["n"] == lt["n"]


def test_dynamics_summary_by_group_kind_and_family():
    tabs = [doz.cell_table(*record(model=m, sib=a, hu=b)) for m, a, b in [("org/Qwen3-0.6B-Base", 0.6, 0.30), ("org/mGPT", 0.9, 0.50)]]
    Y = doz.dynamics_summary(tabs)
    k = Y["by_kind"]["dil:benzer"]
    assert Y["n"] == 4 and set(Y["by_kind"]) == {"kardes", "dil:benzer"} and k["n"] == 2 and k["n_families"] == 2 and k["at_peak"] >= k["at_erase"] > 0
    assert set(Y["by_kind_family"]["dil:benzer"]) == {"Qwen3", "mGPT"} and k["damaged"] >= k["transient"] and k["damaged"] >= k["halved"]
    assert (k["recovery_ratio"] is None) == (k["damaged"] == 0)
    assert all(a["at_peak_max"] >= a["at_peak"] - 1e-9 for a in Y["by_kind"].values())  # tohum içi en büyük değer, tohum-dışı kestirimden küçük olamaz
    assert 0.5 < k["j_base"] <= 1.0 and 0 < k["jloss_erase"] <= k["jloss_peak"] and Y["by_kind"]["kardes"]["jloss_end"] > k["jloss_end"]  # ikinci birim: J kaybı (kardeşler benzer kuraldan çok)
    md = "\n".join(doz.dynamics_markdown(Y))
    assert "## 10. Grup türüne göre yol" in md and "| dil:benzer | 2 | 2 | 2 |" in md and "| dil:benzer | mGPT | 1 | 1 |" in md
    assert "Aynı gruplar, J kaybı biriminde" in md
    assert doz.dynamics_summary([])["n"] == 0
    low = doz.cell_table(*record(model="org/x", sib=0.6, hu=0.3))
    low["touched_j_base"] = 0.2  # model dokunulan biçimde kuralı bilmiyor: hücre girmez
    assert doz.dynamics_summary([low])["n"] == 0


def test_timing_table_is_for_planning_only():
    rec, Z = record(sib=0.6, hu=0.3)
    rec["manifest"] = {"device": "T4", "precision": "32"}
    rec["ray"] = {**rec.get("ray", {}), "seconds": 12.0}
    for sd, v in rec["seeds"].items():
        v |= {"seconds_total": 100.0 + int(sd), "seconds_measuring": 40.0, "rehearsal": {"seconds": 7.0, "reached_at": 2, "doses": {}, "target": 0.75}}
    t = doz.cell_table(rec, Z)
    assert t["timing"]["device"] == "T4" and t["timing"]["ray"] == 12.0 and t["timing"]["path_per_seed"] == 100.5 and t["timing"]["rehearsal_per_seed"] == 7.0 and t["timing"]["lora1_per_seed"] is None
    md = "\n".join(doz.timing_markdown([t]))
    assert "kanıt değildir" in md and "| T4 · 32 | 12 | – | – | 7 | 100 | 40 | – |" in md  # uyarlayıcı ışınının süresi yoksa toplam verilmez
    for v in rec["seeds"].values():
        v["lora_rays"] = {"1": {"seconds": 10.0, "points": []}, "3": {"seconds": 20.0, "points": []}}
    t2 = doz.cell_table(rec, Z)
    assert "| 12 | 10 | 30 | 7 | 100 | 40 | 7 |" in "\n".join(doz.timing_markdown([t2]))  # (12 + 3 × (30 + 7 + 100,5)) / 60 ≈ 7 dakika


def test_repair_direction_table():
    L = [{"model": "m", "task": "tr_harmony", "dokun": "plural", "goal_step": 12.0, "final_dose": 1.4, "groups": {"kardes": {"base": 16.0, "at_erase": -9.0, "at_peak": 1.0, "at_goal": -12.0, "at_end": -15.0}}}]
    md = "\n".join(doz.repair_markdown(L))
    assert "## 12. Onarım yönü" in md and "| m | tr_harmony [plural] | 12 | 1,40 | kardes (%16) -9 → 1 → -12 → -15 |" in md


def test_text_change_along_the_path_shows_the_peak():
    rec, Z = record(sib=0.6, hu=0.3)
    for sd, v in rec["seeds"].items():
        v["text"] = {"1": {"own": {"free": 0.01, "rule": 0.02}, "other": 0.0}, "2": {"own": {"free": 0.40 + 0.1 * int(sd), "rule": 1.0}, "other": 0.2}, "3": {"own": {"free": 0.02, "rule": 0.1}, "other": 0.01}}
    X = doz.text_summary([doz.cell_table(rec, Z)])
    assert len(X) == 1 and X[0]["own_peak_step"] == 2 and abs(X[0]["own_peak"] - 0.45) < 1e-9 and X[0]["own_end"] == 0.02 and X[0]["other_peak"] == 0.2 and X[0]["erase_step"] == 2.0
    md = "\n".join(doz.text_markdown(X))
    assert "## 13. Sıradan metindeki değişim" in md and "| 0,450 (2) | 0,020 | 22 |" in md and "1: 0,01 · 2: 0,45 · 3: 0,02" in md
    rec2, Z2 = record(sib=0.6, hu=0.3)
    assert doz.text_summary([doz.cell_table(rec2, Z2)]) == [] or all("own" in x for x in doz.text_summary([doz.cell_table(rec2, Z2)]))


def test_peak_is_estimated_out_of_seed_so_that_one_noisy_step_is_not_selected():
    rec, Z = record(sib=0.6, hu=0.3)
    c0 = doz.Cell(rec, Z)
    last, mid = rec["steps"][-1], rec["steps"][0]
    spiked = dict(Z)
    y = np.array(rec["panels"]["dil:hu_harmony"]["y"], bool)
    S = spiked[f"s0|t{mid}|dil:hu_harmony"].copy()
    S[y] -= 50.0  # yalnız 0. tohumda, ilk adımda bir sıçrama: o tohumun "en büyük" değeri bu gürültü olur
    spiked[f"s0|t{mid}|dil:hu_harmony"] = S
    c = doz.Cell(rec, spiked)
    ins = c.peak("0")["groups"]["dil:hu_harmony"]
    cv = c.peak_cv("0")["groups"]["dil:hu_harmony"]
    assert ins["step"] == mid and cv["step"] != mid and cv["wrong"] < ins["wrong"]  # tohum içi en büyük değer sıçramayı seçer; tohum-dışı kestirim seçmez
    assert cv["step"] == c0.peak_cv("0")["groups"]["dil:hu_harmony"]["step"]  # adım, diğer tohumdan gelir: sıçramadan etkilenmez
    t = doz.cell_table(rec, spiked)
    g = doz.landmarks([t])[0]["groups"]["dil:hu_harmony"]
    assert g["peak_out_of_seed"] and g["at_peak"] < g["at_peak_max"]
    k = doz.dynamics_summary([t])["by_kind"]["dil:benzer"]
    assert k["at_peak"] == g["at_peak"] and k["at_peak_max"] == g["at_peak_max"]  # tür özeti iki ölçümü de taşır (tek grup: ortalama o grubun değeri)
    one = {k: v for k, v in Z.items() if not k.startswith("s1|")}
    solo = doz.Cell({**rec, "seeds": {"0": rec["seeds"]["0"]}}, one)
    assert solo.peak_cv("0") is None
    g1 = doz.landmarks([doz.cell_table({**rec, "seeds": {"0": rec["seeds"]["0"]}}, one)])[0]["groups"]["dil:hu_harmony"]
    assert not g1["peak_out_of_seed"] and g1["at_peak"] == g1["at_peak_max"]  # tek tohumda ölçülen en büyük değer
    tied = doz.Cell(rec, Z)  # diğer tohumun eğrisinde iki adım yuvarlama payı kadar ayrı: eşit sayılır, en erken adım alınır (seçimi yuvarlama belirlemez)
    tied._wp = {"0": {1: {"g": 10.0}, 2: {"g": 30.0}, 3: {"g": 40.0}}, "1": {1: {"g": 5.0}, 2: {"g": 20.0}, 3: {"g": 20.0 + 1e-12}}}
    assert tied.peak_cv("0")["groups"]["g"] == {"wrong": 30.0, "step": 2} and tied.peak_cv("1")["groups"]["g"] == {"wrong": 20.0 + 1e-12, "step": 3}


def test_repair_summary_counts_fixed_and_transiently_worse_groups():
    """Onarım yönü: doğrusu öğretilince kardeş biçim düzeliyor mu, başka grup yolda kötüleşiyor mu? Türüne göre özet (eksi = düzeldi)."""
    rec, _ = record(sib=0.6, hu=0.3)
    # Ayrım 4·(1 + pay·doz): kural güçlenir. Macarca grup 2. adımda geçici olarak bozulur (ayrımı küçülür), sonda başa döner.
    at = lambda d, bump=0.0: {"kardes": margins([-d, -0.6 * d], spread=2.0), "dil:hu_harmony": margins([bump], spread=2.0, seed=1), "denetim": margins([1.0], seed=2) + 0.1 * d}
    Z = {f"base|{n}": v for n, v in at(0.0).items()}
    for t, d, bump in zip((1, 2, 3), (0.5, 1.0, 2.0), (0.0, 0.5, 0.0)):
        for sd in ("0", "1"):
            Z |= {f"s{sd}|t{t}|{n}": v for n, v in at(d, bump).items()}
    rec |= {"yon": "onar", "direction": 1.0, "ray": {"points": []}}
    t = doz.cell_table(rec, Z)
    Q = doz.repair_summary([t])
    k, h = Q["by_kind"]["kardes"], Q["by_kind"]["dil:benzer"]
    assert Q["n"] == 2 and Q["n_cells"] == 1 and k["base"] > 10 and k["at_end"] < -8 and k["improved_end"] == 1 and k["worse_peak"] == 0 and k["worse_end"] == 0
    assert 0.5 < k["fixed_share"] <= 1.0 and k["n_room"] == 1
    assert h["worse_peak"] == 1 and h["worse_end"] == 0 and h["improved_end"] == 0 and abs(h["at_end"]) < 1e-9 and h["at_peak"] > 3  # yolda bozuldu, sonda başa döndü
    md = "\n".join(doz.repair_summary_markdown(Q))
    assert "| kardes | 1 | 1 | 1 |" in md and "Giderilen hata oranı" in md
    assert doz.repair_summary([doz.cell_table(*record())])["n"] == 0  # ters öğretme hücresi girmez


def test_repair_cli_joins_folders(tmp_path):
    import json as js

    a, b = tmp_path / "a", tmp_path / "b"
    a.mkdir(), b.mkdir()
    for root, model in ((a, "org/Qwen3-0.6B-Base"), (b, "org/mGPT")):
        rec, Z = record(model=model)
        rec |= {"yon": "onar", "direction": 1.0, "ray": {"points": []}}
        (root / f"{model.split('/')[-1]}_tr_harmony_onar.json").write_text(js.dumps(rec))
        np.savez(root / f"{model.split('/')[-1]}_tr_harmony_onar.npz", **Z)
    rec, Z = record(model="org/gpt2")  # ters öğretme hücresi: özete girmez
    (a / "gpt2_tr_harmony_ters.json").write_text(js.dumps(rec))
    np.savez(a / "gpt2_tr_harmony_ters.npz", **Z)
    doz.main_repair(a, b, min_seeds=2)
    out = js.loads((a / "onarim_ozet.json").read_text())
    assert sorted(out["cells"]) == ["Qwen3-0.6B-Base_tr_harmony_onar", "mGPT_tr_harmony_onar"] and out["summary"]["n_cells"] == 2 and out["summary"]["n_families"] == 2
    assert "2 hücre" in (a / "onarim_ozet.md").read_text() and len(doz.read_tables(a)) == 2  # özet dosyası hücre sayılmaz


def test_rehearsal_taken_from_the_path_obeys_the_same_step_limit(monkeypatch):
    """Kısa prova en çok REHEARSAL_MAX adım sürer; ayrı kaydı yoksa yolun başından türetilir ve aynı sınırı aşmaz."""
    spec2 = importlib.util.spec_from_file_location("k7_doz_sabit", Path(__file__).parents[1] / "experiments" / "k7_doz.py")
    src = (Path(__file__).parents[1] / "experiments" / "k7_doz.py").read_text()
    assert f"REHEARSAL_MAX = {doz.REHEARSAL_MAX} " in src and spec2 is not None  # iki dosyada aynı sayı
    rec, Z = record(sib=0.6, hu=0.3)  # yol: 1., 2., 3. adımlarda doz 0,5 · 1 · 2
    c = doz.Cell(rec, Z)
    assert len(c.curve("prova", "0")) == 4 and c.forecast("prova", "0", "0.75") is not None
    monkeypatch.setattr(doz, "REHEARSAL_MAX", 1)  # sınır 1 adım: doz 0,75'e varılamaz
    assert len(c.curve("prova", "0")) == 2 and c.forecast("prova", "0", "0.75") is None and c.forecast("prova", "0", "0.5") is not None
    t = doz.cell_table(rec, Z)
    assert "prova@0.75" not in t["forecast"] and t["rehearsal_steps"]["0.5"] == 1.0


def test_cluster_bootstrap_gives_an_interval_for_the_difference_of_two_errors():
    """Öncelik − öngörü farkının belirsizliği: gruplar küme küme yeniden örneklenir; tohumlu olduğu için aynı girdide aynı sonucu verir."""
    cl = ["a", "a", "b", "b", "c", "c"]
    better = doz.cluster_bootstrap([5, 6, 7, 5, 6, 8], [1, 1, 2, 1, 1, 2], cl, B=2000)
    assert better["diff"] > 4 and better["lo"] > 0 and better["p_positive"] == 1.0 and better["n_clusters"] == 3 and better == doz.cluster_bootstrap([5, 6, 7, 5, 6, 8], [1, 1, 2, 1, 1, 2], cl, B=2000)
    same = doz.cluster_bootstrap([1, 2, 3, 4], [1, 2, 3, 4], ["a", "a", "b", "b"])
    assert same["diff"] == 0 and same["lo"] == 0 and same["hi"] == 0 and same["p_positive"] == 0.0
    mixed = doz.cluster_bootstrap([9, 9, 1, 1], [1, 1, 9, 9], ["a", "a", "b", "b"], B=2000)  # bir kümede a kötü, diğerinde b kötü: aralık sıfırı içerir
    assert mixed["diff"] == 0 and mixed["lo"] < 0 < mixed["hi"] and 0.1 < mixed["p_positive"] < 0.4
    assert doz.cluster_bootstrap([-3], [1], ["a"])["lo"] is None and doz.cluster_bootstrap([-3, 3], [1, 1], ["a", "a"])["diff"] == 2.0  # tek küme: aralık yok; mutlak hata kullanılır
    t = [doz.cell_table(*record(model=m, sib=sb, hu=h)) for m, sb, h in (("org/Qwen3-0.6B-Base", 0.6, 0.3), ("org/mGPT", 0.9, 0.5), ("org/gpt2", 0.7, 0.2))]
    k = doz.forecast_skill(t, "adim1", "wrong", boot=True)
    assert set(k["vs_prior"]) == {"by_cell", "by_family"} and k["vs_prior"]["by_cell"]["n_clusters"] == 3 and "vs_prior" not in doz.forecast_skill(t, "adim1", "wrong")
    assert abs(k["vs_prior"]["by_cell"]["diff"] - (k["mae_prior"] - k["mae_forecast"])) < 1e-9


def test_a_cell_without_a_forecast_source_that_other_cells_have_does_not_break_the_summary(tmp_path):
    """16 bitte koşan hücrelerde gradyan ışını yoktur, aynı klasördeki diğer hücrelerde vardır (26 Aralık: özet bu yüzden çöktü). Öyle bir hücre o kaynağın tablosuna girmez."""
    import json as js

    def cell(model: str, drop_ray: bool) -> tuple[dict, dict]:
        rec, Z = record(model=model)
        for sd in ("0", "1"):  # uyarlayıcı ışını: yolun doz 0,5 ve 1 noktalarıyla aynı
            rec["seeds"][sd] = {"lora_rays": {"1": {"points": [{"target": 0.5, "reached": True}, {"target": 1.0, "reached": True}]}}}
            for i, t in enumerate((1, 2)):
                Z |= {f"lora1|s{sd}|{i}|{n}": Z[f"s{sd}|t{t}|{n}"] for n in rec["panels"]}
        rec["lora_k"] = [1]
        if drop_ray:
            del rec["ray"], rec["ray2"]
            Z = {k: v for k, v in Z.items() if not k.startswith("ray|")}
        return rec, Z

    a, b = doz.cell_table(*cell("org/Qwen3-0.6B-Base", False)), doz.cell_table(*cell("org/Phi-4-mini", True))
    assert a["sources"] == ["ray", "lora1"] and b["sources"] == ["lora1"] and "ray" not in b["doses"]["1.0"]
    assert doz.skill([a, b], 1.0, source="ray")["n_cells"] == 1 and doz.skill([a, b], 1.0, source="lora1")["n_cells"] == 2
    assert doz.landmark_skill([a, b], "at_end", "ray")["n_cells"] == 1
    for m, drop in (("org/Qwen3-0.6B-Base", False), ("org/Phi-4-mini", True)):
        rec, Z = cell(m, drop)
        (tmp_path / f"{m.split('/')[-1]}_tr_harmony_ters.json").write_text(js.dumps(rec))
        np.savez(tmp_path / f"{m.split('/')[-1]}_tr_harmony_ters.npz", **Z)
    doz.main(tmp_path)  # uçtan uca özet de çökmemeli
    out = js.loads((tmp_path / "doz_beceri.json").read_text())
    assert out["skill"]["ters|ray|1.0"]["n_cells"] == 1 and out["skill"]["ters|lora1|1.0"]["n_cells"] == 2 and (tmp_path / "doz.md").exists()


def test_locked_test_is_also_reported_lock_by_lock(tmp_path):
    """Hücreler iki seferde kilitlendiyse her kilit ayrı bir sınamadır: sonuç hepsi birlikte ve kilit kilit verilir; kilit kümeleri bütünlük denetiminin kaydından okunur."""
    import json as js

    dev, test = tmp_path / "dev", tmp_path / "test"
    dev.mkdir(), test.mkdir()
    for root, cells in ((dev, [("org/Qwen3-0.6B-Base", 0.6, 0.3), ("org/mGPT", 0.9, 0.5), ("org/gpt2", 0.7, 0.2)]), (test, [("org/SmolLM2-360M", 0.5, 0.45), ("org/Phi-4-mini", 0.8, 0.1), ("org/gpt2-large", 0.6, 0.3)])):
        for m, sib, hu in cells:
            rec, Z = record(model=m, sib=sib, hu=hu)
            (root / f"{m.split('/')[-1]}_tr_harmony_ters.json").write_text(js.dumps(rec))
            np.savez(root / f"{m.split('/')[-1]}_tr_harmony_ters.npz", **Z)
    doz.main_freeze(dev, "ray", min_seeds=2)
    doz.main_locked(dev, test, "ray@0.5")
    assert doz.lock_sets(test) == {} and "by_lock" not in js.loads((test / "kilitli_sinama.json").read_text())["ray@0.5"]  # denetim kaydı yok: döküm yok
    a, b = "a" * 40, "b" * 40
    rows = [{"file": "SmolLM2-360M_tr_harmony_ters", "commit": a[:10]}, {"file": "Phi-4-mini_tr_harmony_ters", "commit": b[:10]}, {"file": "gpt2-large_tr_harmony_ters", "commit": b[:10]}, {"file": "kayitsiz_tr_harmony_ters", "commit": None}]
    (test / "kilitli_denetim.json").write_text(js.dumps({"commits": [a, b], "order": {"cells": rows}}))
    assert doz.lock_sets(test) == {a[:10]: ["SmolLM2-360M_tr_harmony_ters"], b[:10]: ["Phi-4-mini_tr_harmony_ters", "gpt2-large_tr_harmony_ters"]}  # kaydı olmayan hücre hiçbir kilide girmez
    doz.main_locked(dev, test, "ray@0.5")
    k = js.loads((test / "kilitli_sinama.json").read_text())["ray@0.5"]
    A, B = k["by_lock"][a[:10]], k["by_lock"][b[:10]]
    assert list(k["by_lock"]) == [a[:10], b[:10]] and A["n_cells"] == 1 and B["n_cells"] == 2 and A["models"] == ["SmolLM2-360M"] and B["models"] == ["Phi-4-mini", "gpt2-large"]
    assert A["n"] + B["n"] == k["n"] and set(A["cells"]) | set(B["cells"]) == set(k["cells"])  # kilitler hücreleri böler
    for key in ("mae_forecast", "mae_prior", "mae_nochange"):  # birleşik hata, kilitlerin grup sayısıyla ağırlıklı ortalamasıdır (öncelik hepsinde aynı geliştirme hücrelerinden)
        assert abs((A["n"] * A["erase"]["wrong"][key] + B["n"] * B["erase"]["wrong"][key]) / k["n"] - k["erase"]["wrong"][key]) < 1e-9
    assert A["erase"]["wrong"]["vs_prior"]["by_cell"]["lo"] is None and B["erase"]["wrong"]["vs_prior"]["by_cell"]["n_clusters"] == 2 and set(B["warning"]) == {"3.0", "10.0"}
    md = (test / "kilitli_sinama.md").read_text()
    assert "### Kilitlere göre" in md and f"| `{b[:10]}` | Phi-4-mini, gpt2-large | 2 |" in md and "(tek küme: aralık yok)" in md and "Sondaki ve en kötü andaki yanlış oranı, kilit kilit" in md
    M = k["by_model"]  # model model döküm: her model kendi hücreleriyle; kilidi ve ailesi yanında
    assert list(M) == ["Phi-4-mini", "SmolLM2-360M", "gpt2-large"] and all(z["n_cells"] == 1 for z in M.values()) and sum(z["n"] for z in M.values()) == k["n"]
    assert M["gpt2-large"]["locks"] == [b[:10]] and M["SmolLM2-360M"]["locks"] == [a[:10]] and M["gpt2-large"]["family"] == "gpt2" and M["Phi-4-mini"]["precision"] == []
    assert abs(sum(z["n"] * z["erase"]["wrong"]["mae_forecast"] for z in M.values()) / k["n"] - k["erase"]["wrong"]["mae_forecast"]) < 1e-9
    assert "### Model model" in md and f"| gpt2-large | gpt2 | – | `{b[:10]}` | 1 |" in md
    (test / "kilitli_denetim.json").write_text(js.dumps({"commits": [a], "order": {"cells": [r | {"commit": a[:10]} for r in rows[:3]]}}))
    doz.main_locked(dev, test, "ray@0.5")
    one = js.loads((test / "kilitli_sinama.json").read_text())["ray@0.5"]
    assert "by_lock" not in one and "### Kilitlere göre" not in (test / "kilitli_sinama.md").read_text()  # tek kilit: döküm gereksiz
    assert list(one["by_model"]) == list(M) and one["by_model"]["gpt2-large"]["locks"] == [a[:10]]  # model model döküm kilit sayısına bağlı değildir


def test_a_cell_whose_path_is_still_running_is_left_out_and_named(tmp_path):
    """Yolu başlamış ama istenen tohumların hepsinde bitmemiş hücre (koşusu süren ya da yarıda kalan) özete girmez; adı çıktıya yazılır, dosyası durur."""
    import json as js

    rec, Z = record()
    rec["stages"] = [{"evre": "hepsi", "seeds": [0, 1, 2]}]  # üç tohum istendi; yol iki tohumda var
    assert doz.wanted_seeds(rec) == ["0", "1", "2"] and doz.unfinished(rec, Z) and doz.cell_table(rec, Z)["unfinished"] is True
    done, Zd = record(model="org/mGPT", sib=0.9, hu=0.5)
    done["stages"] = [{"evre": "ongoru", "seeds": [0, 1]}, {"evre": "yol", "seeds": [0, 1]}]  # iki tohum istendi, ikisi de bitti
    assert not doz.unfinished(done, Zd) and not doz.unfinished(*record())  # evre bildirimi olmayan (eski, yapay) kayıt yarım sayılmaz
    only = {k: v for k, v in Z.items() if not k.startswith(("s0|", "s1|"))}
    assert not doz.unfinished(rec, only)  # yalnız öngörüsü olan hücre yarım değildir
    for r, z, name in ((rec, Z, "Qwen3-0.6B-Base"), (done, Zd, "mGPT")):
        (tmp_path / f"{name}_tr_harmony_ters.json").write_text(js.dumps(r))
        np.savez(tmp_path / f"{name}_tr_harmony_ters.npz", **z)
    skipped: list[str] = []
    T = doz.read_tables(tmp_path, skipped=skipped)
    assert [t["model"] for t in T] == ["mGPT"] and skipped == ["Qwen3-0.6B-Base_tr_harmony_ters (2 / 3 tohum)"] and len(doz.read_tables(tmp_path)) == 1
    doz.main(tmp_path)
    assert js.loads((tmp_path / "doz_beceri.json").read_text())["unfinished_cells"] == skipped and len(js.loads((tmp_path / "doz_ozet.json").read_text())) == 1
    md = (tmp_path / "doz.md").read_text()
    assert "## Özete alınmayan hücreler" in md and "Qwen3-0.6B-Base_tr_harmony_ters (2 / 3 tohum)" in md and (tmp_path / "Qwen3-0.6B-Base_tr_harmony_ters.npz").exists()


def test_forecasts_of_two_recipes_are_compared_cell_by_cell(tmp_path):
    """Tarif (ör. duyarlık) değişince öngörü de değişiyor mu, hatası değişiyor mu? Her tarifin öngörüsü kendi kaydından, gerçekleşeni kendi yolundan okunur."""
    import json as js

    a = [doz.cell_table(*record(sib=0.6, hu=0.3))]
    b = [doz.cell_table(*record(sib=0.6, hu=0.6, ray_err=0.4))]  # ikinci tarifte Macarca iki kat etkileniyor ve gradyan ışını sapıyor
    F = doz.forecast_compare(a, b, ("ray", "prova@0.75"))
    cell = "Qwen3-0.6B-Base|tr_harmony|plural"
    assert set(F) == {"ray@0.5", "prova@0.75"} and list(F["ray@0.5"]) == [cell]
    r, q = F["ray@0.5"][cell], F["prova@0.75"][cell]
    assert r["n"] == 2 and {g["panel"] for g in r["groups"]} == {"kardes", "dil:hu_harmony"}
    assert r["mae"][1] > r["mae"][0] + 1.0 and r["forecast_gap"] > 1.0 and r["actual_gap"] > 1.0  # sapan ışın ikinci tarifte daha çok yanılıyor
    assert abs(q["actual_gap"] - r["actual_gap"]) < 1e-9 and abs(q["mae"][0] - q["mae"][1]) < 1.0  # gerçekleşenler kaynağa bağlı değil; kısa prova iki tarifte de yolun kendisinden okunur
    assert doz.forecast_compare(a, [], ("ray",)) == {} and doz.forecast_compare(a, [doz.cell_table(*record(model="org/mGPT"))], ("ray",)) == {}  # ortak hücre yoksa boş
    da, db = tmp_path / "standard", tmp_path / "obur"
    da.mkdir(), db.mkdir()
    for root, hu in ((da, 0.3), (db, 0.6)):
        rec, Z = record(sib=0.6, hu=hu)
        (root / "Qwen3-0.6B-Base_tr_harmony_ters.json").write_text(js.dumps(rec))
        np.savez(root / "Qwen3-0.6B-Base_tr_harmony_ters.npz", **Z)
    doz.main_compare(da, db)
    G = js.loads((db / "tarif_ongoru.json").read_text())
    assert list(G) == ["prova@0.75"] and G["prova@0.75"][cell]["n"] == 2  # birincil öngörülerden yalnız kaydı olan girer (yapay kayıtta tek adımlık ön izleme yok)
    md = (db / "tarif_karsilastirma.md").read_text()
    assert "## Öngörüler: standard ↔ obur" in md and f"| `prova@0.75` | {cell} | 2 |" in md


def test_cluster_intervals_for_a_mean_and_for_the_difference_of_two_group_kinds():
    """Yol bulgularının belirsizliği: bir ortalamanın ve iki grup türü arasındaki farkın küme özyükleme aralığı (tohumlu; tek kümede aralık yok)."""
    v, cl = [10, 12, 20, 22, 30, 32], ["a", "a", "b", "b", "c", "c"]
    m = doz.mean_interval(v, cl, B=2000)
    assert m["mean"] == 21.0 and m["n"] == 6 and m["n_clusters"] == 3 and 10 < m["lo"] < 21 < m["hi"] < 32 and m == doz.mean_interval(v, cl, B=2000)
    same = doz.mean_interval([5, 5, 5, 5], ["a", "a", "b", "b"])
    assert same["lo"] == same["hi"] == same["mean"] == 5.0
    assert doz.mean_interval([1, 3], ["a", "a"])["lo"] is None  # tek küme: aralık yok
    c = doz.contrast_interval([20, 22, 30], ["a", "b", "c"], [1, 2, 3], ["a", "b", "c"], B=2000)
    assert abs(c["diff"] - 22.0) < 1e-9 and c["lo"] > 0 and c["p_positive"] == 1.0 and c["dropped"] == 0 and (c["n_a"], c["n_b"], c["n_clusters"]) == (3, 3, 3)
    d = doz.contrast_interval([20, 22], ["a", "a"], [1, 2, 3], ["a", "b", "c"], B=2000)  # birinci taraf yalnız "a" kümesinde: "a" seçilmeyen örneklemeler atılır ve sayılır
    assert 0 < d["dropped"] < 2000 and d["lo"] is not None and d["n_clusters"] == 3
    z = doz.contrast_interval([1, 2], ["a", "b"], [1, 2], ["a", "b"])
    assert z["diff"] == 0 and z["lo"] == 0 and z["hi"] == 0  # iki taraf aynıysa fark her örneklemede sıfırdır
    assert doz.contrast_interval([3], ["a"], [1], ["a"])["lo"] is None


def test_path_summary_carries_intervals_when_asked():
    """Grup türüne göre yol özeti, istenirse ortalamaların ve tür farklarının aralığını da taşır; ortalamalar özetin kendisiyle aynıdır."""
    tabs = [doz.cell_table(*record(model=m, sib=a, hu=b)) for m, a, b in [("org/Qwen3-0.6B-Base", 0.6, 0.30), ("org/mGPT", 0.9, 0.50), ("org/gpt2", 0.7, 0.2)]]
    assert "intervals" not in doz.dynamics_summary(tabs)
    Y = doz.dynamics_summary(tabs, boot=True)
    k, a = Y["intervals"]["by_kind"]["dil:benzer"], Y["by_kind"]["dil:benzer"]
    assert set(k) == {"at_erase", "at_peak", "at_end", "recovered"} and set(k["at_peak"]) == {"by_cell", "by_family"}
    z = k["at_peak"]["by_cell"]
    assert abs(z["mean"] - a["at_peak"]) < 1e-9 and z["n"] == 3 and z["n_clusters"] == 3 and z["lo"] <= z["mean"] <= z["hi"]
    assert abs(k["recovered"]["by_family"]["mean"] - (a["at_peak"] - a["at_end"])) < 1e-9
    rows = doz.dynamics_rows(tabs)
    assert len(rows) == Y["n"] == 6 and {r["kind"] for r in rows} == {"kardes", "dil:benzer"}
    assert Y["intervals"]["contrasts"] == {}  # bu yapay kayıtta 'ilgisiz kural' grubu yok: karşılaştırma yazılmaz
    md = "\n".join(doz.dynamics_markdown(Y))
    assert "Belirsizlik (yüzde 95 aralık" in md and "| dil:benzer | 3 | 3 / 3 |" in md and "İki tür arasındaki fark" not in md
    assert "Belirsizlik" not in "\n".join(doz.dynamics_markdown(doz.dynamics_summary(tabs)))
    R = [{"cell": c, "family": fam, "kind": kind, "at_erase": e, "at_peak": p, "at_end": z_} for c, fam, kind, e, p, z_ in (
        ("m1|tr", "A", "dil:benzer", 20, 30, 12), ("m1|tr", "A", "dil:ilgisiz", 2, 5, 1), ("m2|tr", "B", "dil:benzer", 24, 36, 18), ("m2|tr", "B", "dil:ilgisiz", 4, 6, 0),
        ("m3|tr", "C", "dil:benzer", 16, 24, 9), ("m3|tr", "C", "dil:ilgisiz", 3, 4, 2))]
    J = doz.dynamics_intervals(R, B=2000)
    c = J["contrasts"]["dil:benzer|dil:ilgisiz"]["at_peak"]["by_family"]
    assert abs(c["diff"] - 25.0) < 1e-9 and c["lo"] > 0 and (c["n_a"], c["n_b"]) == (3, 3)  # benzer kural ilgisiz kuraldan 25 puan fazla bozuluyor; aralık sıfırı içermiyor
    rec = J["by_kind"]["dil:benzer"]["recovered"]["by_cell"]
    assert abs(rec["mean"] - 17.0) < 1e-9 and rec["lo"] > 0
    md2 = "\n".join(doz.dynamics_markdown({"by_kind": {}, "by_kind_family": {}, "intervals": J}))
    assert "| dil:benzer − dil:ilgisiz | 3 / 3 |" in md2


def test_label_agreement_and_pattern_check_between_two_recipes():
    """İki tarifte gruplar aynı etiketi alıyor mu; diğer tarif olağan tarifin örüntüsünü (kardeşler bozuluyor, benzer kural bozulup geriliyor, ilgisiz kural aynı etikette) yineliyor mu?"""
    assert [doz.stop_label(v) for v in (None, -1.0, 2.9, 3.0, 9.9, 10.0, 55.0)] == [None, "değişmedi", "değişmedi", "değişti", "değişti", "bozuldu", "bozuldu"]
    g = lambda kind, peak, end: {"kind": kind, "at_erase": [1, 1], "at_peak": list(peak), "at_goal": [None, None], "at_end": list(end), "received_end": [0, 0]}
    same = {"model": "m", "task": "tr_harmony", "dokun": "plural", "groups": {"kardes": g("kardes", (70, 64), (68, 60)), "dil:hu_harmony": g("dil:benzer", (30, 22), (12, 15)),
                                                                             "dil:en_number": g("dil:ilgisiz", (2, 1), (0, 0)), "dil:es_gender": g("dil:ilgisiz", (4, 11), (1, 2))}}
    A = doz.recipe_agreement([same])
    z = A["cells"]["m|tr_harmony|plural"]
    # ilgisiz iki grubun biri diğer tarifte bozuluyor (4 → 11): hem ilk yazılan koşul (c: çoğunluk aynı etikette değil) hem değiştirilmiş koşul (c2: bozulmayan grup bozulmamalı) sağlanmıyor
    assert (z["n"], z["same_peak"], z["same_end"]) == (4, 3, 4) and z["pattern"] == {"a": True, "b": True, "c": False, "c2": False} and z["pattern_holds"] is False and z["pattern_holds_first"] is False
    calmer = {"model": "s", "task": "tr_harmony", "dokun": None, "groups": {"kardes": g("kardes", (70, 64), (68, 60)), "dil:hu_harmony": g("dil:benzer", (30, 22), (12, 15)), "dil:en_number": g("dil:ilgisiz", (6.4, 1.2), (1, 0))}}
    s_ = doz.recipe_agreement([calmer])["cells"]["s|tr_harmony|None"]  # ilgisiz kural diğer tarifte DAHA AZ bozuluyor: ilk koşul bunu değişiklik sayar, değiştirilmiş koşul saymaz
    assert s_["pattern"] == {"a": True, "b": True, "c": False, "c2": True} and s_["pattern_holds"] is True and s_["pattern_holds_first"] is False
    assert abs(z["mean_abs_diff_peak"] - (6 + 8 + 1 + 7) / 4) < 1e-9 and [x["panel"] for x in z["changed"]] == ["dil:es_gender"] and z["changed"][0]["labels"] == ["değişti", "bozuldu"]
    lost = {"model": "q", "task": "tr_harmony", "dokun": None, "groups": {"kardes": g("kardes", (70, 64), (68, 60)), "dil:hu_harmony": g("dil:benzer", (30, 8), (12, 6)), "dil:fi_harmony": g("dil:benzer", (6, 30), (5, 2)),
                                                                           "gercek": g("gercek", (None, 20), (10, 9))}}
    B = doz.recipe_agreement([same, lost])
    q = B["cells"]["q|tr_harmony|None"]
    assert q["n"] == 3 and q["pattern"] == {"a": True, "b": False, "c": None, "c2": None} and q["pattern_holds"] is False  # olağan tarifte bozulup gerileyen Macarca grup diğer tarifte bozulmuyor; değeri eksik grup sayılmaz
    assert (B["n"], B["same_peak"], B["same_end"]) == (7, 4, 5) and (q["same_peak"], q["same_end"]) == (1, 1)  # Macarca ve Fince grupların etiketi iki durakta da değişiyor
    md = doz.agreement_markdown(B, "olağan", "diğer")
    assert "## Etiket uyumu ve örüntü denetimi: olağan ↔ diğer" in md and "| m|tr_harmony|plural | 4 | 3 | 4 | 5,5 / 3,0 | evet | evet | **hayır** | **hayır** | **hayır** | **hayır** |" in md and "| uygulanamaz |" in md
    assert "- q|tr_harmony|None · dil:fi_harmony (dil:benzer) · en kötü an: 6,0 (değişti) → 30,0 (bozuldu)" in md
    none = {"model": "x", "task": "en_number", "dokun": None, "groups": {"gercek": g("gercek", (20, 22), (10, 9))}}
    assert doz.recipe_agreement([none])["cells"]["x|en_number|None"]["pattern_holds"] is None and doz.recipe_agreement([])["cells"] == {}


def test_landmarks_also_carry_the_loss_of_j():
    """Duraklarda ikinci birim: J kaybı = (özgün J − o andaki J) / özgün J. Yanlış oranındaki artış taban yanlış oranına duyarlıdır; bu ölçü değildir."""
    t = doz.cell_table(*record(sib=0.6, hu=0.3))
    g = doz.landmarks([t])[0]["groups"]
    k, h = g["kardes"], g["dil:hu_harmony"]
    assert 0.5 < k["j_base"] <= 1.0 and 0 < h["jloss_erase"] < k["jloss_erase"] < k["jloss_end"]  # kardeş Macarcadan çok etkilenir; sonda silinme anındakinden çok
    assert k["jloss_end"] > 1.0 and abs(k["jloss_peak"] - k["jloss_end"]) < 1e-9 and k["jloss_goal"] is not None  # kardeşte kural sonda tersine dönmüş; en kötü an sondur
    r = next(x for x in doz.dynamics_rows([t]) if x["panel"] == "kardes")
    assert r["jloss_end"] == k["jloss_end"] and r["j_base"] == k["j_base"] and r["jloss_peak"] == k["jloss_peak"]
    c = doz.Cell(*record(sib=0.6, hu=0.3))
    cv = c.peak_cv("0")["groups"]["kardes"]
    assert set(cv) == {"wrong", "step", "j"} and cv["j"] == c.j_path("0")[cv["step"]]["kardes"] and set(c.j_path("0")) == {1, 2, 3}
    biased = doz.cell_table(*record(sib=0.6, hu=0.3))  # J kaybı, grubun özgün yanlış oranından bağımsız tanımlıdır: aynı J'ler aynı kaybı verir
    for sd in biased["final"]:
        biased["final"][sd]["groups"]["kardes"]["wrong_base"] += 20.0
    assert doz.landmarks([biased])[0]["groups"]["kardes"]["jloss_end"] == k["jloss_end"] and doz.landmarks([biased])[0]["groups"]["kardes"]["at_end"] < k["at_end"]


def test_recovery_does_not_rank_a_constant_decimal_prediction(monkeypatch):
    rows = [{"cell": i, "family": i % 3, "kind": "a", "f_wrong": 1.0, "end_wrong": i // 3} for i in range(12)]
    monkeypatch.setattr(doz, "recovery_rows", lambda *_: rows)
    monkeypatch.setattr(doz, "monotone_fit", lambda *_: ([0, 1], [0.1, 0.1]))
    result = doz.recovery_skill([])
    assert result["spearman_calibrated"] is None and result["spearman_prior"] is None
    assert np.isfinite(result["r2_calibrated"]) and result["n"] == 12
    for row in rows:
        row["end_wrong"] = 0.1
    flat = doz.recovery_skill([])
    assert flat["mae_calibrated"] == 0.0 and "r2_calibrated" not in flat
    assert doz._varies([0.1, np.nextafter(0.1, 1.0)])
