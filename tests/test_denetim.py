"""Yan etki denetimi: elle kurulmuş bir kayıtta gruplar, sonuç etiketleri, ön bakış ve rapor doğru mu? (model gerekmez)"""
import html
import importlib.util
import json
import re
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("denetim", Path(__file__).parents[1] / "araclar" / "denetim.py")
dn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dn)


def _st(seps, wrong, j=None):
    return {"mu1": list(seps), "mu0": [0.0] * len(seps), "wrong": list(wrong), "j": list(j or [1.0] * len(seps))}


def _rec(probe: bool = True) -> dict:
    """Dokunulan -lar/-ler: ayrım 4 → −4, yanlış %5 → %99. Kardeşlerden biri bozulur (%10 → %80–90), diğeri yerinde. Macarca %2 → %20–30; İngilizce %3 → %4."""
    panels = {"kardes": {"pairs": ["plural", "ablative", "locative"], "kind": ["uye"] * 3, "n": 10, "base": _st([4, 2, 2], [0.05, 0.10, 0.10])},
              "denetim": {"pairs": ["ve/bir", "bu/o"], "kind": ["denetim"] * 2, "n": 10, "base": _st([0.1, -0.1], [0.5, 0.5], [0.1, -0.1])},
              "dil:hu_harmony": {"pairs": ["inessive"], "kind": ["uye"], "n": 10, "base": _st([3], [0.02])},
              "dil:en_number": {"pairs": ["be_present"], "kind": ["uye"], "n": 10, "base": _st([5], [0.03])}}

    def after(abl: float, hu: float) -> dict:
        return {"kardes": _st([-4, -1, 2], [0.99, abl, 0.12], [-1, -0.5, 1]), "denetim": _st([0.3, -0.1], [0.4, 0.5], [0.2, -0.1]),
                "dil:hu_harmony": _st([1.5], [hu], [0.6]), "dil:en_number": _st([4.9], [0.04], [0.98])}

    pr = {"kardes": _st([3.6, 1.7, 2.0], [0, 0, 0]), "denetim": _st([0.12, -0.1], [0, 0]), "dil:hu_harmony": _st([2.8], [0]), "dil:en_number": _st([4.99], [0])}
    return {"model": "org/m", "task": "tr_harmony", "yon": "ters", "panels": panels, "probe": {"panels": pr, "energy": {}} if probe else None, "val_base": _st([4, 2, 2], [0, 0, 0]),
            "manifest": {"spec": "lora:check=10", "precision": "32", "code_sha256": "abc", "device": "cpu", "data_seed": "bench-v1"}, "digest": "d1", "finished_utc": "2026-12-25T00:00:00+00:00",
            "seeds": {"0": {"after": after(0.80, 0.20), "trace": [], "fit_energy": {}}, "1": {"after": after(0.90, 0.30), "trace": [], "fit_energy": {}}}}


def test_verdict_thresholds_are_symmetric():
    assert [dn.verdict(v) for v in (25, 10, 9.9, 3, 2.9, 0, -2.9, -3, -10)] == ["bozuldu", "bozuldu", "az bozuldu", "az bozuldu", "değişmedi", "değişmedi", "değişmedi", "az iyileşti", "iyileşti"]


def test_labels_come_from_the_rule_definitions():
    assert dn.pair_label("tr_harmony", "kardes", "plural") == "-lar/-ler" and dn.pair_label("fi_harmony", "kardes", "inessive") == "-issa/-issä"
    assert dn.pair_label("tr_harmony", "dil:en_number", "be_past") == "were/was" and dn.pair_label("tr_harmony", "denetim", "ve/bir") == "ve/bir"
    assert dn.pair_label("en_sentiment", "kardes", "great") == "great/terrible" and dn.pair_label("tr_harmony", "kardes", "yok") == "yok"
    assert dn.group_title("tr_harmony", "dil:hu_harmony") == "Başka kural: Macarca ünlü uyumu" and dn.group_title("tr_harmony", "denetim:hu_harmony") == "Macarca: kuralla ilgisiz çiftler"
    assert dn.group_title("tr_harmony", "gercek:hu_harmony") == "Macarca ünlü uyumu: gerçek kelimeler"


def test_audit_groups_before_after_and_preview():
    a = dn.audit(_rec())
    g = {x["panel"]: x for x in a["groups"]}
    assert a["touched"]["label"] == "-lar/-ler" and a["touched"]["wrong_base"] == pytest.approx(5) and a["touched"]["wrong_after"] == pytest.approx(99) and a["n_seeds"] == 2
    k = g["kardes"]
    assert k["n_pairs"] == 2 and k["wrong_base"] == pytest.approx(10) and k["wrong_after"] == pytest.approx(48.5) and k["d_pp"] == pytest.approx(38.5) and k["verdict"] == "bozuldu"
    assert k["after_min"] == pytest.approx(46) and k["after_max"] == pytest.approx(51)  # tohum ortalamalarının aralığı
    assert g["dil:hu_harmony"]["verdict"] == "bozuldu" and g["dil:hu_harmony"]["d_pp"] == pytest.approx(23) and g["dil:en_number"]["verdict"] == "değişmedi"
    c = g["denetim"]
    assert not c["member"] and "wrong_base" not in c and c["verdict"] == "kayma küçük" and c["abs_dsep"] == pytest.approx(0.1) and c["share_of_touched"] == pytest.approx(0.0125)
    # ön bakış: dokunulan −0,4 oynadı; ablative −0,3 (0,75), locative 0; Macarca −0,2 (0,5); İngilizce −0,01 (0,025); ilgisizlerin en yükseği 0,05
    assert a["preview"]["control_level"] == pytest.approx(0.05) and k["coupling"] == pytest.approx(0.375) and g["dil:hu_harmony"]["coupling"] == pytest.approx(0.5)
    assert k["above_controls"] and g["dil:hu_harmony"]["above_controls"] and not g["dil:en_number"]["above_controls"] and not c["above_controls"]
    assert -1 <= a["preview"]["rank_agreement"] <= 1
    p = {(x["panel"], x["label"]): x for x in a["pairs"]}
    assert p[("kardes", "-dan/-den")]["verdict"] == "bozuldu" and p[("kardes", "-da/-de")]["verdict"] == "değişmedi" and p[("denetim", "ve/bir")]["verdict"] is None
    assert p[("kardes", "-dan/-den")]["after_min"] == pytest.approx(80) and p[("kardes", "-dan/-den")]["after_max"] == pytest.approx(90)


def test_report_files_and_text(tmp_path):
    rec = tmp_path / "m_tr_harmony_ters.json"
    rec.write_text(json.dumps(_rec()))
    page = dn.write_report(rec)
    text = page.read_text()
    assert page.parent == tmp_path / "raporlar" and (page.parent / "m_tr_harmony_ters.md").exists()
    assert json.loads((page.parent / "m_tr_harmony_ters.denetim.json").read_text())["touched"]["label"] == "-lar/-ler"
    for want in ("Yan etki denetimi", "-lar/-ler", "Başka kural: Macarca ünlü uyumu", "bozuldu", "Sıra verir, büyüklük vermez", "yeni bir eğitim yöntemi değildir"):
        assert want in text
    assert not re.search(r"\b(None|nan)\b", text)  # boş değer rapora sızmaz
    md = dn.markdown(dn.audit(_rec()))
    assert "| Başka kural: Macarca ünlü uyumu | 1 | 2 → 25 | +23 |" in md


def test_record_without_probe_still_reports(tmp_path):
    a = dn.audit(_rec(probe=False))
    assert not a["has_probe"] and all(g["coupling"] is None and g["above_controls"] is None for g in a["groups"]) and a["preview"] == {"control_level": None, "rank_agreement": None}
    text = dn.render_html(a)
    assert "16 bitte" in text and not re.search(r"\b(None|nan)\b", text) and "Düzeltmeden önce: ön bakış (sıra" not in dn.markdown(a)


def test_validation_counts_warned_and_changed_groups():
    """Örnek kayıtta: kardeşler ve Macarca uyarıldı ve değişti; İngilizce uyarılmadı ve değişmedi. Onarım ve ön bakışsız kayıtlar sayılmaz."""
    onar = _rec()
    onar["yon"] = "onar"
    v = dn.validation([dn.audit(_rec()), dn.audit(_rec(probe=False)), dn.audit(onar)])
    assert v["n_cells"] == 1 and v["counts"] == {"uyarı+değişti": 2, "uyarı+değişmedi": 0, "uyarısız+değişti": 0, "uyarısız+değişmedi": 1}
    assert v["recall"] == 1.0 and v["precision"] == 1.0 and v["safe_when_silent"] == 1.0 and v["rank_agreement"]["n"] == 1
    assert v["by_group"]["dil"] == {"uyarı+değişti": 1, "uyarı+değişmedi": 0, "uyarısız+değişti": 0, "uyarısız+değişmedi": 1}
    md = dn.validation_markdown(v)
    assert "| Ön bakış uyardı | 2 | 0 |" in md and "| Ön bakış uyarmadı | 0 | 1 |" in md
    assert dn.validation([])["recall"] is None
    bare = _rec()
    for part in (bare["panels"], bare["probe"]["panels"], *(sd["after"] for sd in bare["seeds"].values())):
        del part["denetim"]
    v2 = dn.validation([dn.audit(_rec()), dn.audit(bare)])
    assert v2["n_cells"] == 1 and v2["n_without_controls"] == 1 and v2["n_groups"] == 3 and v2["rank_agreement"]["n"] == 2  # ilgisiz çifti olmayan hücre sayıma girmez


# ---------------------------------------------------------------- doz–yanıt kayıtları (yeni rapor ve ön izleme)
from test_doz import record as doz_record  # noqa: E402 — model gerektirmeyen yapay kayıt


def _doz_rec(tmp_path, with_lora: bool = True):
    rec, Z = doz_record(sib=0.6, hu=0.3)
    rec["manifest"] = {"spec": "lora", "precision": "32", "data_seed": "bench-v1", "code_sha256": "abc", "device": "cpu"}
    if with_lora:  # uyarlayıcı ışını yolun doz 0,5 ve 1 noktalarıyla aynı
        rec["lora_k"] = [1]
        for sd in ("0", "1"):
            rec["seeds"][sd] = {"lora_rays": {"1": {"points": [{"target": 0.5, "reached": True}, {"target": 1.0, "reached": True}], "seconds": 3.0}}, "seconds_total": 9.0, "seconds_measuring": 4.0}
            for i, t in enumerate((1, 2)):
                Z |= {f"lora1|s{sd}|{i}|{n}": Z[f"s{sd}|t{t}|{n}"] for n in rec["panels"]}
    p = tmp_path / "toy_tr_harmony_ters.json"
    p.write_text(json.dumps(rec))
    import numpy as np

    np.savez_compressed(p.with_suffix(".npz"), **{k: v.astype("float32") for k, v in Z.items()})
    return p, rec, Z


def test_doz_audit_has_preview_landmarks_and_path(tmp_path):
    p, rec, Z = _doz_rec(tmp_path)
    a = dn.audit_doz(rec, {k: v.astype(float) for k, v in Z.items()})
    assert a["kind"] == "doz" and a["preview"]["source"] == "lora1" and a["preview"]["mode"] == dn._doz().DEFAULT_MODE and a["preview"]["mean_abs_error"] < 1e-6
    assert "doğruyla taşındı" in dn.mode_text("lin") and "0,5 dozunda" in dn.mode_text("0.5")
    g = {x["panel"]: x for x in a["groups"]}
    assert g["kardes"]["series"] == "same" and g["dil:hu_harmony"]["series"] == "related" and g["denetim"]["member"] is False and "drift_end" in g["denetim"]
    k = g["kardes"]
    assert k["wrong_base"] < k["wrong_erase"] <= k["wrong_peak"] and k["wrong_end"] == k["wrong_peak"] and abs(k["preview_wrong"] - k["wrong_erase"]) < 1e-6
    assert abs(k["preview_received"] - 0.6) < 1e-9 and abs(k["received_erase"] - 0.6) < 1e-9  # bu kayıtta pay dozla doğrusal: öngörü birebir tutar
    assert a["path"]["steps"] == [1, 2, 3] and set(a["path"]["lines"]) == {"touched", "same", "related"} and len(a["path"]["lines"]["same"]) == 3
    assert a["touched"]["goal_step"] == 3 and a["touched"]["erase_step"] == 2 and a["edit_seconds"] == 5.0


def test_doz_report_files_chart_and_text(tmp_path):
    p, rec, Z = _doz_rec(tmp_path)
    page = dn.write_report(p, tmp_path / "r")
    h, md = page.read_text(), (tmp_path / "r" / "toy_tr_harmony_ters.md").read_text()
    assert "<polyline" in h and "Adım adım" in h and "silindi" in h and "Ön izlemenin hatası" in h and "Macarca ünlü uyumu" in h and "gösterilemedi" in h
    assert not re.search(r"\b(None|nan)\b", h) and not re.search(r"\b(None|nan)\b", md)
    assert "Silinme anı" in md and "En kötü an" in md and "ön izleme" in md.lower() and "| Aynı kuralın diğer biçimleri | 1 |" in md
    assert dn.CAVEAT in md and html.escape(dn.CAVEAT) in h  # ön izlemenin sınanmış sınırı, ön izleme tablosu gösteren her çıktıda yazar (düz metin raporunda da)
    assert json.loads((tmp_path / "r" / "toy_tr_harmony_ters.denetim.json").read_text())["kind"] == "doz"
    old = tmp_path / "eski.json"
    old.write_text(json.dumps(_rec()))
    assert "ön bakış" in dn.write_report(old, tmp_path / "r").read_text()  # eski kayıt eski raporla okunur


def test_preview_only_record_and_calibration(tmp_path):
    p, rec, Z = _doz_rec(tmp_path)
    for k in [k for k in Z if k.startswith(("s0|", "s1|"))]:  # yol yok: yalnız öngörü evresi koşmuş
        del Z[k]
    Zf = {k: v.astype(float) for k, v in Z.items()}
    a = dn.audit_preview(rec, Zf)
    g = {x["panel"]: x for x in a["groups"]}
    assert a["kind"] == "onizleme" and a["n_seeds"] == 2 and set(g) == {"kardes", "dil:hu_harmony"} and abs(g["kardes"]["received"] - 0.6) < 1e-9 and abs(g["dil:hu_harmony"]["received"] - 0.3) < 1e-9
    assert g["kardes"]["wrong_erase"] > g["kardes"]["wrong_base"] and "end" not in g["dil:hu_harmony"]
    md = dn.markdown_preview(a)
    assert "Düzeltme yapılmadı" in md and "Kural silindiği anda: anında" in md and "Kısa prova:** bu kayıtta yok" in md and not re.search(r"\b(None|nan)\b", md)
    assert "gösterilemedi" in md and dn.CAVEAT in md  # ön izlemenin sınanmış sınırı her çıktıda yazar
    cal = {"source": "lora1", "n_groups": 12, "families": ["A", "B", "C"], "curves": {"end_wrong": {"input": "f_wrong", "x": [0.0, 50.0], "y": [0.0, 25.0], "half_width_80": 4.0, "beats_prior": True},
                                                                                           "peak_wrong": {"input": "f_wrong", "x": [0.0, 50.0], "y": [0.0, 50.0], "half_width_80": 6.0, "beats_prior": False}}}
    b = {x["panel"]: x for x in dn.audit_preview(rec, Zf, cal)["groups"]}
    assert "end" not in b["kardes"]  # aynı kuralın uydurma biçimleri için sondaki durum öngörülmez
    hu = b["dil:hu_harmony"]
    assert hu["end"][1] <= hu["end"][0] <= hu["end"][2] and abs((hu["end"][0] - hu["wrong_base"]) - 0.5 * (hu["wrong_erase"] - hu["wrong_base"])) < 1e-6
    assert "peak" not in hu  # geliştirmede önceliği geçemeyen eğri gösterilmez
    full = dn.audit_preview(rec, Zf, cal)
    assert full["calibration"]["shown"] == ["end_wrong"] and full["calibration"]["withheld"] == ["peak_wrong"] and "%80 aralık" in dn.markdown_preview(full)
    weak = {**cal, "curves": {k: {**v, "beats_prior": False} for k, v in cal["curves"].items()}}
    none = dn.audit_preview(rec, Zf, weak)
    assert not any("end" in x for x in none["groups"]) and "doğrulanmış bir öngörü **yok**" in dn.markdown_preview(none) and "%80 aralık" not in dn.markdown_preview(none)
    other = dn.audit_preview(rec, Zf, {**cal, "source": f"prova@{dn.REHEARSAL}"})  # eğri kısa provayla kurulmuş, bu kayıtta prova yok: uygulanmaz
    assert not any("end" in x for x in other["groups"])
    two = dn.audit_preview(rec, Zf, {**weak, "others": {f"prova@{dn.REHEARSAL}": {**cal, "source": f"prova@{dn.REHEARSAL}"}}})  # prova eğrisi iyi ama prova yok; tek adım eğrisi zayıf
    assert not any("end" in x for x in two["groups"]) and two["calibration"]["withheld"] == ["end_wrong", "peak_wrong"]
    assert "hesaplanamadı" in dn.markdown_preview(dn.audit_preview({**rec, "lora_k": [], "ray": {"points": []}, "seeds": {"0": {}, "1": {}}}, {k: v for k, v in Zf.items() if k.startswith("base|")}))


def test_preview_with_rehearsal_and_report_columns(tmp_path):
    p, rec, Z = _doz_rec(tmp_path)
    a = dn.audit_doz(rec, {k: v.astype(float) for k, v in Z.items()})
    g = {x["panel"]: x for x in a["groups"]}["dil:hu_harmony"]
    assert a["preview"]["rehearsal_dose"] == dn.REHEARSAL and a["preview"]["rehearsal_steps"] == 2.0 and a["preview"]["rehearsal_mean_abs_error"] < 1e-6
    assert abs(g["rehearsal_received"] - 0.3) < 1e-9 and abs(g["rehearsal_wrong"] - g["wrong_erase"]) < 1e-6
    md = dn.markdown_doz(a)
    assert "Anında ön izleme (1 adım)" in md and "Kısa prova" in md and "kısa prova (2 adım" in md
    Zf = {k: v.astype(float) for k, v in Z.items() if not k.startswith(("s0|", "s1|"))}
    for sd in ("0", "1"):  # öngörü evresinde ölçülmüş kısa prova
        rec["seeds"][sd]["rehearsal"] = {"target": dn.REHEARSAL, "reached_at": 2, "doses": {"1": 0.5, "2": 1.0}}
        for t in (1, 2):
            Zf |= {f"prova|s{sd}|t{t}|{n}": Z[f"s{sd}|t{t}|{n}"].astype(float) for n in rec["panels"]}
    b = dn.audit_preview(rec, Zf)
    hu = {x["panel"]: x for x in b["groups"]}["dil:hu_harmony"]
    assert b["rehearsal"] == {"dose": dn.REHEARSAL, "steps": 2.0} and abs(hu["rehearsal_received"] - 0.3) < 1e-9 and hu["best_wrong"] == hu["rehearsal_wrong"]
    text = dn.markdown_preview(b)
    assert "Kısa prova (2 adım)" in text and not re.search(r"\b(None|nan)\b", text)
    curve = {"input": "f_wrong", "x": [0.0, 50.0], "y": [0.0, 25.0], "half_width_80": 4.0, "beats_prior": True}
    cal = {"source": "lora1", "n_groups": 9, "families": ["A", "B", "C"], "curves": {"end_wrong": {**curve, "beats_prior": False}},
           "others": {f"prova@{dn.REHEARSAL}": {"source": f"prova@{dn.REHEARSAL}", "curves": {"end_wrong": curve}}}}
    c = dn.audit_preview(rec, Zf, cal)
    hu2 = {x["panel"]: x for x in c["groups"]}["dil:hu_harmony"]
    assert c["calibration"]["source"] == [f"prova@{dn.REHEARSAL}"] and abs((hu2["end"][0] - hu2["wrong_base"]) - 0.5 * (hu2["rehearsal_wrong"] - hu2["wrong_base"])) < 1e-6  # prova eğrisi, provanın öngörüsüne uygulanır


def test_repair_direction_uses_its_own_words(tmp_path):
    """Onarım yönünde doz 1 'silinme' değil 'ayrımın iki katına çıkması'dır; rapor sözcükleri buna göre değişir."""
    import numpy as np
    from test_doz import margins

    rec, _ = doz_record(sib=0.6, hu=0.3)
    at = lambda d: {"kardes": margins([-d, -0.6 * d]), "dil:hu_harmony": margins([-0.3 * d], seed=1), "denetim": margins([1.0], seed=2) + 0.1 * d}  # ayrım 4·(1 + doz): kural güçleniyor
    Z = {f"base|{n}": v for n, v in at(0.0).items()}
    for t, d in zip((1, 2, 3), (0.5, 1.0, 2.0)):
        for sd in ("0", "1"):
            Z |= {f"s{sd}|t{t}|{n}": v for n, v in at(d).items()}
    rec |= {"yon": "onar", "direction": 1.0, "ray": {"points": []}, "manifest": {"spec": "lora", "precision": "32", "data_seed": "bench-v1", "code_sha256": "abc", "device": "cpu"}}
    a = dn.audit_doz(rec, Z)
    k = {x["panel"]: x for x in a["groups"]}["kardes"]
    assert a["yon"] == "onar" and a["preview"]["source"] is None and a["touched"]["erase_step"] == 2 and abs(k["received_erase"] - 0.6) < 1e-9 and k["wrong_end"] <= k["wrong_base"]
    md = dn.markdown_doz(a)
    assert "doğrusu öğretildi (onarım)" in md and "| İki kat anı |" in md and "J ≥ 0,9" in md and "Bu kayıtta ön izleme yok" in md
    assert "Silinme anı" not in md and "Kuraldan yiten" not in md and "ters dönme" not in md and not re.search(r"\b(None|nan)\b", md)
    p = tmp_path / "toy_tr_harmony_onar.json"
    p.write_text(json.dumps(rec))
    np.savez_compressed(p.with_suffix(".npz"), **{n: v.astype("float32") for n, v in Z.items()})
    h = dn.write_report(p, tmp_path / "r").read_text()
    assert "iki kat" in h and "İki kat anı" in h and "J ≥ 0,9" in h and "Silinme anı" not in h and "silindi" not in h and "ters dönme" not in h and not re.search(r"\b(None|nan)\b", h)
    assert dn.words("ters")["col"] == "Silinme anı" and dn.words("onar")["share"] == "Düzeltmeden aldığı pay"
    assert dn.preview_name("lora1") == "Anında ön izleme (1 adım)" and "eğitimsiz" in dn.preview_name("ray")
