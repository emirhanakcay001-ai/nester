"""Aracın öngörüsünü daha güçlü basit tahminlerle karşılaştıran betik: rakipler yalnız geliştirme tablosundan mı öğreniyor, sayılar hükümlerle ve belgelerle aynı mı?"""
import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
s = importlib.util.spec_from_file_location("arac_taban", ROOT / "analysis/arac_taban.py")
T = importlib.util.module_from_spec(s)
s.loader.exec_module(T)
KAYIT = ROOT / "results/arac-sinama/taban.json"


def tablo(n: int = 240) -> dict[str, np.ndarray]:
    """Bilinen bir kuralla üretilmiş tablo: sondaki değişim, 20. adımdaki değişimin iki katıdır; bir kural çifti ötekilerden 30 puan yukarıdadır."""
    r = np.random.default_rng(3)
    w, d = r.uniform(0, 20, n), r.uniform(0, 30, n)
    grup = np.where(np.arange(n) % 2 == 0, "dil:hu_harmony", "dil:en_number")
    ham = np.c_[w, r.uniform(0.5, 1, n), w + 3, w + 9, r.uniform(1, 5, n), r.uniform(1, 4, n), np.zeros(n), np.ones(n)]
    e = np.stack([np.c_[w + d * k, r.uniform(0, 1, n), r.uniform(0, 1, n), np.ones(n), np.zeros(n)] for k in (0.5, 1.0)], 1)
    return {"aile": np.array([f"a{i % 6}" for i in range(n)]), "kural": np.full(n, "tr_harmony"), "yon": np.where(np.arange(n) % 5 == 4, "onar", "ters"), "tarif": np.full(n, "yalin"), "grup": grup,
            "tur": np.where(grup == "dil:hu_harmony", "dil:benzer", "dil:ilgisiz"), "ham": ham, "erken": e, "son": np.where(np.arange(n) % 5 == 4, -50.0, 2 * d + 30.0 * (grup == "dil:hu_harmony"))}


def test_rakipler_yalniz_ters_yonden_ogrenir_ve_kurali_bulur():
    t = tablo()
    R = T.Rakipler(t)
    assert len(R.T["son"]) == (t["yon"] == "ters").sum() and R.T["son"].min() >= 0  # onarım satırları (−50) karışmadı
    s = {"kural": "tr_harmony", "grup": "dil:hu_harmony", "tur": "dil:benzer", "oncelik": 7.0, "ham": [5.0, 0.8, 8.0, 14.0, 3.0, 2.0, 0.0, 1.0], "erken": [[10.0, 0.5, 0.5, 1.0, 0.0], [15.0, 0.5, 0.5, 1.0, 0.0]]}
    p = R.tahmin(s)
    m = (t["yon"] == "ters") & (t["grup"] == "dil:hu_harmony")
    assert p["cift_var"] and p["cift"] == pytest.approx(t["son"][m].mean()) and p["uzat"] == pytest.approx(2 * 10 + 30, abs=1e-6)
    y = R.tahmin(s | {"grup": "dil:fi_harmony"})  # tabloda olmayan çift: tür ortalaması
    assert not y["cift_var"] and y["cift"] == 7.0
    assert all(-5.0 <= p[k] <= 95.0 for k in ("uzat", "dogrusal_sifir", "dogrusal_prova"))  # yanlış oranı 0–100 dışına çıkmaz


@pytest.mark.skipif(not KAYIT.is_file(), reason="karşılaştırma henüz yazılmamış")
def test_karsilastirma_hukumlerle_ve_belgelerle_ayni():
    d, k = json.loads(KAYIT.read_text(encoding="utf-8")), json.loads((KAYIT.parent / "karar.json").read_text(encoding="utf-8"))
    H = k.get("hukumler", k)
    assert d["hata"]["prova"] == pytest.approx(H["A1"]["hata"], abs=0.01) and d["hata"]["sifir"] == pytest.approx(H["A2"]["hata"], abs=0.01) and d["hata"]["oncelik"] == pytest.approx(H["A1"]["oncelik_hatasi"], abs=0.01)
    v = lambda x: f"{x:.1f}".replace(".", ",")  # noqa: E731
    f = d["prova"]["dogrusal_prova"]["fark"]
    assert f[1] < 0 < f[2] and d["sifir"]["cift"]["fark"][1] < 0 < d["sifir"]["cift"]["fark"][2]  # belgelerdeki "ayırt edilemiyor"
    for yol in ("docs/06_SORULAR.md", "docs/arastirma_notlari/K14_arac_sinamasi.md", "README.md", "yayin/arac/kart.tr.md"):
        s = (ROOT / yol).read_text(encoding="utf-8")
        assert all(v(d["hata"][a]) in s for a in ("dogrusal_prova", "prova", "sifir", "cift")), yol
    s = (ROOT / "docs/arastirma_notlari/K14_arac_sinamasi.md").read_text(encoding="utf-8")
    assert v(d["gelistirme"]["arac"]["prova"]) in s and v(d["gelistirme"]["dogrusal"]["prova"]) in s
