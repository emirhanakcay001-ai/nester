"""Aracın akışı uçtan uca (minik model): öngörü düzeltmeden önce diske yazılıyor mu, sonuç ayrı kelimelerde mi ölçülüyor, model temiz kalıyor mu?"""
import json

import numpy as np
import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("transformers")

from nester.arac import __main__ as cli, akis, duzeltme as dz, enerji, olcum as o, rapor, teshis as th  # noqa: E402
from nester.bench.tasks import Task  # noqa: E402
from test_bench import toy  # noqa: E402, F401


@pytest.fixture
def kur(toy, monkeypatch):
    """Minik modelin dört biçimi iki "kurala" bölünür: düzeltilen (nuevo/nueva yerine p/q …) ve izlenen."""
    lm, t = toy
    parca = lambda ad, f: Task(ad, "es", f, t.cal, t.guard, t.val, t.test, {}, t.text_fit, t.text_eval, t.text_other)  # noqa: E731
    monkeypatch.setattr(o, "gorev_yukle", lambda *a, **k: parca("es_gender", t.forms[:2]))
    monkeypatch.setattr(o, "bakilan_yukle", lambda *a, **k: {"es_number": parca("es_number", t.forms[2:])})
    satir = lambda *a, **k: [{"ids": lm.encode(x), "free": torch.ones(len(lm.encode(x)), dtype=torch.bool)} for x in t.text_fit]  # noqa: E731 — kural belirteçleri minik modelde yok
    monkeypatch.setattr(akis, "metin_satirlari", satir)
    monkeypatch.setattr(akis, "MetinHavuzu", satir)
    monkeypatch.setattr(akis, "YALIN", dz.Tarif(adim=60, oran=5e-3))
    monkeypatch.setattr(akis, "KORUMALI", dz.Tarif(ad="korumali", adim=60, oran=5e-3, koru_kl=4.0))
    return lm, t


def test_forecast_is_on_disk_before_the_edit_and_the_model_is_left_clean(kur, tmp_path, monkeypatch):
    lm, t = kur
    once = lm.score_pairs(t.test.prompts(t.fit), [(f.one, f.zero) for f in t.forms])
    goruldu = {}
    asil = akis.Oturum.duzelt

    def casus(self, karar, tarif=None):
        goruldu.update(json.loads((tmp_path / "k.json").read_text()))
        return asil(self, karar, tarif)

    monkeypatch.setattr(akis.Oturum, "duzelt", casus)
    k = akis.kos(lm, akis.Istek("es_gender", yon="ters", kelime="x"), tmp_path, "k", "minik")
    assert "sonuc" not in goruldu and goruldu["ongoru"]["prova"]["gruplar"] == k["ongoru"]["prova"]["gruplar"] and goruldu["karar"] == k["karar"]
    assert np.array_equal(once, lm.score_pairs(t.test.prompts(t.fit), [(f.one, f.zero) for f in t.forms]))  # uyarlayıcı söküldü
    s = k["sonuc"]["gruplar"]
    assert s["dokunulan"]["yanlis_once"] < 5 and s["dokunulan"]["doz"] > 0.5  # ters öğretme biçimi itti
    z = np.load(tmp_path / "k.npz")
    assert z["yoklama|kardes"].shape[0] == min(o.YOKLAMA, len(t.val.items)) and z["base|kardes"].shape[0] == len(t.test.items)  # yoklama ile sınama ayrı kelimeler
    assert np.allclose(z["base|kardes"], once[:, :2], atol=1e-4)  # özgün puanlar uyarlayıcı kapalıyken okundu
    e = k["enerji"]
    assert {"yoklama_ozgun", "prova_egitim", "prova_olcum", "egitim", "sinama_sonra"} <= set(e["evreler"])
    if not torch.cuda.is_available():
        assert e["toplam"]["ongoru_prova"]["joule"] is None  # sayaç yoksa sayı uydurulmaz
    assert (tmp_path / "k_uyarlayici" / "adapter_model.safetensors").exists()


def test_zero_step_forecast_is_written_before_any_training_and_bad_requests_leave_no_adapter(kur, tmp_path, monkeypatch):
    lm, t = kur
    once = lm.score_pairs(t.test.prompts(t.fit)[:20], [(t.fit.one, t.fit.zero)])
    goruldu = {}
    asil = akis.Oturum.ongor_prova

    def casus(self):
        goruldu.update(json.loads((tmp_path / "k.json").read_text()))
        return asil(self)

    monkeypatch.setattr(akis.Oturum, "ongor_prova", casus)
    with pytest.raises(ValueError):  # izlenmeyen kural korunamaz: hata provadan sonra çıkar, uyarlayıcı yine de sökülür
        akis.kos(lm, akis.Istek("es_gender", yon="ters", kelime="x", koru="tr_harmony"), tmp_path, "k")
    assert set(goruldu["ongoru"]) == {"sifir"} and "karar" not in goruldu
    assert np.array_equal(once, lm.score_pairs(t.test.prompts(t.fit)[:20], [(t.fit.one, t.fit.zero)]))


def test_decisions_follow_the_request(kur):
    lm, _ = kur
    def karar(**kw):
        s = akis.Oturum(lm, akis.Istek("es_gender", yon="ters", kelime="x", **kw))
        return s.karar(s.ongor_sifir())
    assert karar(koru="hepsi")["korunan"] == ["es_number"] and karar(koru="hepsi")["tarif"] == "korumali"
    y = karar(koru="yok")
    assert y["korunan"] == [] and y["tarif"] == "yalin" and set(y["risk"]) == {"es_number"}
    assert karar(koru="yok", kapsam="bicim")["kardes_korunur"] is False and karar(kapsam="bicim", koru="oto")["kardes_korunur"] is True
    o1 = karar()
    assert (o1["korunan"] == ["es_number"]) == (o1["risk"]["es_number"]["olasilik"] >= akis.RISK)
    with pytest.raises(ValueError):
        karar(koru="tr_harmony")
    with pytest.raises(ValueError):
        akis.Istek("es_gender", yon="yan")


def test_exceptions_are_protected_only_on_request_in_repairs_and_if_known(kur, monkeypatch):
    lm, t = kur
    from nester.bench.tasks import Split

    kelime = t.val.items[:16]
    y = np.array(["a" in w for w in kelime])
    gorev = lambda dogru: Task("es_gender", "es", t.forms[:2], t.cal, t.guard, t.val, t.test, {"exceptions": Split(kelime, y if dogru else ~y, ("{}",))}, t.text_fit, t.text_eval, t.text_other)  # noqa: E731
    def karar(dogru, **kw):
        monkeypatch.setattr(o, "gorev_yukle", lambda *a, **k: gorev(dogru))
        s = akis.Oturum(lm, akis.Istek("es_gender", kelime="x", **({"istisna": True} | kw)))
        return s, s.karar(s.ongor_sifir())
    s, k = karar(True, yon="onar", koru="oto")
    assert k["istisna_korunur"] is True and k["tarif"] == "korumali"
    s.metin  # noqa: B018
    s.duzelt(k)
    assert [q.ad for q in s.duzeltme.havuz][-1] == "istisna-es_gender" and len(s.duzeltme.havuz[-1].dizi) == 8  # yalnız yoklama yarısı
    s.birak()
    assert karar(False, yon="onar")[1]["istisna_korunur"] is False  # model bu istisnaları bilmiyor
    assert karar(True, yon="onar", istisna=False)[1]["istisna_korunur"] is False  # istenmedikçe kapalı
    assert karar(True, yon="ters")[1]["istisna_korunur"] is False and karar(True, yon="onar", koru="yok")[1]["istisna_korunur"] is False


def test_unprotected_edit_continues_from_the_rehearsal(kur):
    lm, _ = kur
    s = akis.Oturum(lm, akis.Istek("es_gender", yon="ters", kelime="x", koru="yok", durma=False))
    p = s.ongor_prova()
    r = s.duzelt(s.karar(p))
    assert r["baslangic_adimi"] == 20 and r["son_adim"] == 60  # prova boşa gitmedi
    a = [x.detach().clone() for x in s.duzeltme.lora.params]
    s.birak()
    d = dz.Duzeltme(lm, s.gorev, s.metin, akis.YALIN, 0, False)  # kesintisiz eğitim aynı yere varır
    list(d.adimlar())
    assert all(torch.equal(x, y) for x, y in zip(a, d.lora.params))
    d.kaldir()


def test_stopping_rule_waits_for_a_clean_plateau(kur):
    lm, _ = kur
    s = akis.Oturum(lm, akis.Istek("es_gender", yon="onar", kelime="x"))
    B = s.BY
    dur, d = s._dursun_mu(B, None)
    assert dur is False and d["tasan"] == {}  # ilk yoklamada durulmaz (karşılaştıracak önceki yok)
    assert s._dursun_mu(B, d)[0] is True  # öğrenilmiş, taşan yok, öteki biçimler artık düzelmiyor
    assert s._dursun_mu(B, d | {"kardes": d["kardes"] + 9})[0] is False  # öteki biçimler hâlâ düzeliyor
    assert s._dursun_mu(B, d | {"isabet": 70.0})[0] is False  # bir önceki yoklamada henüz öğrenilmemişti
    bozuk = {n: (-v if n == "dil:es_number" else v) for n, v in B.items()}
    dur, d2 = s._dursun_mu(bozuk, d)
    assert dur is False and d2["tasan"]["dil:es_number"] > 50


def test_default_form_is_the_one_with_most_errors(kur):
    """Biçim verilmezse en çok yanlış yapılan biçim onarılır; yüzde 5'in altındakiler sayılmaz."""
    s = akis.Oturum(kur[0], akis.Istek("es_gender", kelime="x"))
    y = s.PY["kardes"]["y"]
    n, isaret = len(y), np.where(y, 1.0, -1.0)[:, None]
    B = np.repeat(isaret, 2, 1)
    B[: n // 5, 0] *= -1
    B[: n // 2, 1] *= -1
    s.BY["kardes"] = B
    ad = [f.name for f in s.gorev.forms]
    assert [b for b, _ in s.hatali_bicimler()] == [ad[1], ad[0]] and s.hatali_bicimler()[0][1] == pytest.approx(100 * (n // 2) / n)
    s.BY["kardes"] = np.repeat(isaret, 2, 1)
    assert s.hatali_bicimler() == []


def test_diagnosis_and_error_list(kur, monkeypatch):
    lm, t = kur
    monkeypatch.setattr(o, "load_task", lambda k, *a, **kw: Task(k, "es", t.forms, t.cal, t.guard, t.val, t.test, {}, [], [], []) if k == "es_gender" else (_ for _ in ()).throw(ValueError("yeterli gövde üretilemedi")))
    r = th.teshis(lm, ("es_gender", "fi_harmony"), "x", 60)
    assert r["es_gender"]["durum"] == "biliyor" and r["fi_harmony"] == {"durum": "kurulamaz", "neden": "yeterli gövde üretilemedi"}
    r["es_gender"]["bicimler"]["f1"].update(yanlis=30.0, j=0.6)
    r["es_gender"]["bicimler"]["f2"].update(yanlis=50.0, j=0.05)  # kural hiç yok: aday değil
    assert [h["bicim"] for h in th.hatalar(r)] == ["f1"]


def test_energy_stages_add_up():
    s = enerji.Sayac()
    for _ in range(2):
        with s("a"):
            pass
    with pytest.raises(RuntimeError):
        with s("b"):
            raise RuntimeError
    z = s.ozet()
    assert z["evreler"]["a"]["kez"] == 2 and z["evreler"]["b"]["kez"] == 1 and enerji.topla(z, ("a", "yok"))["saniye"] >= 0
    z["evreler"] = {"a": {"saniye": 2.0, "joule": 100.0, "belirtec": 5}, "b": {"saniye": 1.0, "joule": None, "belirtec": 1}}
    assert enerji.topla(z, ("a",))["joule"] == 100.0 and enerji.topla(z, ("a", "b"))["joule"] is None  # bir evre ölçülmediyse toplam da yazılmaz


def _kayit(sonuc=True):
    g = lambda d, w=0.2: {"deger": d, "alt80": d - 2, "ust80": d + 2, "alt95": d - 5, "ust95": d + 5, "kok": 1.0, "sapma": 1.0, "oncelik": 1.0, "p_zarar": w}  # noqa: E731
    grup = {"kardes": {"tur": "kardes", "once": 18.0, "son": g(-10), "enkotu": g(1)}, "dil:es_number": {"tur": "ayni-dil:ilgisiz", "once": 10.0, "son": g(6), "enkotu": g(9)}, "dil:tr_harmony": {"tur": "dil:ilgisiz", "once": 40.0, "son": g(0), "enkotu": g(0)}}
    k = {"arac": "2.0", "model": "a/minik", "istek": {"kural": "es_gender", "bicim": "low", "yon": "onar", "kapsam": "kural", "koru": "oto", "kelime": "x", "tohum": 0, "prova": True, "durma": True}, "gorev_ozeti": "abc", "bildirim": {}, "basladi_utc": "2026-12-28",
         "ongoru": {"sifir": {"duzey": "sifir", "gruplar": grup}, "prova": {"duzey": "prova", "gruplar": grup}}, "karar": {"risk": {"es_number": {}}, "bilinmeyen": ["tr_harmony"], "riskli": ["es_number"], "korunan": ["es_number"], "kardes_korunur": False, "tarif": "korumali", "zarar_puan": 5.0, "risk_esigi": 0.2}}
    if sonuc:
        r = lambda a, b: {"yanlis_once": a, "yanlis": b}  # noqa: E731
        k |= {"sonuc": {"gruplar": {"dokunulan": r(48.5, 1.0), "kardes": r(18.0, 7.0), "dil:es_number": r(10.0, 22.0), "dil:tr_harmony": r(40.0, 40.0)}, "metin_kl": {"free": 0.01}}, "duzeltme": {"tarif": {"ad": "korumali", "adim": 160}, "son_adim": 100},
              "enerji": {"evreler": {"egitim": {"saniye": 3.0, "joule": 900.0, "belirtec": 1}}, "toplam": {a: {"saniye": 1.0, "joule": 1500.0, "belirtec": 1} for a in ("ongoru_sifir", "ongoru_prova", "duzeltme", "dogrulama")}}}
    return k


def test_report_says_what_the_record_says(tmp_path):
    h, m = rapor.yaz(_kayit(), tmp_path, "r")
    s, t = h.read_text(), m.read_text()
    assert "bajo/baja" in s and "%49 iken %1" in t and "%18 → %7" in t and "En çok bozulan başka kural: İspanyolca özne–fiil uyumu (+12,0 puan)" in t
    assert "Türkçe ünlü uyumu" in t.split("bilmiyor")[1] and "| Türkçe" not in t  # bilinmeyen kural tabloya girmez, adı söylenir
    assert "1,5 kJ" in s and "100. adımda durdu" in s and "prefers-color-scheme:dark" in s and "yapay" not in s.lower()
    assert "Öngörü, korumasız düzeltme içindir" in s and "Korumanın tuttuğu en riskli grup" in s and "+6 → +12 puan" in s and "Öngörünün ortalama hatası" not in s
    y = _kayit()
    y["duzeltme"]["tarif"]["ad"], y["karar"]["korunan"] = "yalin", []
    assert "Öngörünün ortalama hatası" in rapor.html_sayfa(y) and "korumasız düzeltme içindir" not in rapor.html_sayfa(y)
    o_ = rapor.md(_kayit(False))
    assert "Düzeltme yapılmadı; bu bir öngörüdür" in o_ and "Gerçekleşen" in o_
    assert "(doğrusu öğretilirse)" in o_ and "en riskli başka kural İspanyolca özne–fiil uyumu (+6,0 puan beklenir)" in o_ and "<h2>Öngörü</h2>" in rapor.html_sayfa(_kayit(False)) and "(doğrusu öğretildi)" in t
    y = _kayit() | {"ongoru": {"sifir": _kayit()["ongoru"]["sifir"]}}
    assert "prova öngörüsü 1,5 kJ" in t and "prova öngörüsü" not in rapor.md(y) and "sıfır adım öngörüsü 1,5 kJ" in rapor.md(y)  # yapılmayan provanın enerjisi yazılmaz
    assert rapor.sayi(-0.04, 1, True) == "0,0" and rapor.sayi(48.5) == "49" and rapor.sayi(None) == "–" and rapor.sayi(-3.25, 1) == "−3,3"
    assert rapor.enerji_yaz(None) == "ölçülmedi" and rapor.enerji_yaz(12400.0) == "12,4 kJ"


def test_overflow_restarts_at_the_next_precision(kur, tmp_path, monkeypatch, capsys):
    """Model 16 bitte taşarsa araç kendiliğinden bir üst duyarlıkta baştan başlar; 32 bitte de taşıyorsa hata saklanmaz."""
    from nester.arac import yukle as yk

    lm, _ = kur
    lm.n_parametre, acilan, asil = 1000, [], o.puanla

    def ac(ad, duyarlik):
        lm.duyarlik = {"oto": "16"}.get(duyarlik, duyarlik)
        acilan.append(lm.duyarlik)
        return lm

    monkeypatch.setattr(yk, "yukle", ac)
    monkeypatch.setattr("nester.manifest.manifest", lambda ad, precision, **k: {"precision": precision})
    monkeypatch.setattr(o, "puanla", lambda m, P: (_ for _ in ()).throw(o.Tasma("taştı")) if m.duyarlik in ("16", "b16") else asil(m, P))
    monkeypatch.setattr(cli.rp, "md", lambda k: "rapor")  # minik görevin biçimlerinin okunur adı yok
    monkeypatch.setattr(cli.rp, "yaz", lambda k, klasor, ad: (klasor / f"{ad}.html", klasor / f"{ad}.md"))
    arg = ["ongor", "--sifir", "--model", "x/minik", "--kural", "es_gender", "--yon", "ters", "--cikti", str(tmp_path)]
    assert cli.main(arg) == 0 and acilan == ["16", "b16", "32"]
    assert json.loads((tmp_path / "minik_es_gender_olagan_ters_ongoru.json").read_text())["bildirim"]["precision"] == "32" and "32 bit ile baştan" in capsys.readouterr().out
    monkeypatch.setattr(o, "puanla", lambda m, P: (_ for _ in ()).throw(o.Tasma("hep")))
    with pytest.raises(o.Tasma):
        cli.main(arg)


def test_command_line_names_and_report_only(tmp_path, capsys):
    a = cli.ayristir(["duzelt", "--model", "Qwen/Qwen3-0.6B-Base", "--kural", "es_gender", "--bicim", "low", "--kapsam", "bicim", "--tohum", "2"])
    assert cli.dosya_adi(a, "low") == "Qwen3-0.6B-Base_es_gender_low_onar_bicim_t2" and a.yon == "onar" and a.koru == "oto"
    p = tmp_path / "k.json"
    p.write_text(json.dumps(_kayit()))
    assert cli.main(["rapor", str(p)]) == 0 and (tmp_path / "k.html").exists() and "bajo/baja" in capsys.readouterr().out
    with pytest.raises(SystemExit):
        cli.ayristir(["duzelt", "--model", "x", "--kural", "yok"])
