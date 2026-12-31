"""Anlatım belgesinin görselleri: sonuç klasörlerindeki tablolardan, yazıları Türkçe olarak çizilir ve ``guide/figures/`` altına yazılır.

  python tools/anlatim_gorselleri.py   →  guide/figures/*.png ve guide/figures/KAYNAK.md

Anlatım klasörü kendi başına okunabilsin diye görseller oradadır. Hiçbiri elle çizilmez ya da değiştirilmez: çizen, çözümleme klasöründeki aynı
işlevlerdir (``analysis/fig_k9.py``, ``analysis/fig_doz.py``, ``analysis/fig_arac.py``); yalnız yazıların dili Türkçedir (belge Türkçe olduğu için). Sayılar, betiklerin
sonuç klasörüne yazdığı tablo dosyalarından okunur; hangi dosyadan okunduğu ``KAYNAK.md`` içinde yazılır. Dipnot, koşunun geliştirme mi
doğrulayıcı mı olduğunu kaynak klasörden okur. Kaynağı henüz olmayan görsel atlanır ve adı yazılır (ör. doğrulayıcı deney bitmeden onun görseli).
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "guide" / "figures"
# hedef ad → (çizim türü, kaynak tablo, açıklama)
FIGURES = {
    "k9_dort_goz_gelistirme.png": ("dort_goz", "results/dev/k9_rule_language/k9_tablo.json", "Dört göz, geliştirme aşaması (beş model, 15 hücre)"),
    "k9_dort_goz_dogrulayici.png": ("dort_goz", "results/bench-confirm/dose/k9_tablo.json", "Dört göz, doğrulayıcı deney"),
    "yol_duraklar_gelistirme.png": ("duraklar", "results/dev/k7_dose_full/doz_beceri.json", "Yol boyunca duraklar, geliştirme aşaması"),
    "yol_duraklar_dogrulayici.png": ("duraklar", "results/bench-confirm/dose/doz_beceri.json", "Yol boyunca duraklar, doğrulayıcı deney"),
    "arac_ongoru.png": ("arac:ongoru", "results/tool-evaluation/karar.json", "Aracın sınaması: öngörü ve gerçekleşen"),
    "arac_koruma.png": ("arac:koruma", "results/tool-evaluation/karar.json", "Aracın sınaması: aynı düzeltme, araçla ve araçsız"),
    "arac_onarim.png": ("arac:onarim", "results/tool-evaluation/karar.json", "Aracın sınaması: gerçek hataların onarımı"),
    "arac_enerji.png": ("arac:enerji", "results/tool-evaluation/karar.json", "Aracın sınaması: öngörmenin ve denemenin enerjisi"),
}
DRAWN_BY = {"dort_goz": "analysis/fig_k9.py::quad_figure", "duraklar": "analysis/fig_doz.py::landmark_chart"} | {f"arac:{a}": f"analysis/fig_arac.py::{a}" for a in ("ongoru", "koruma", "onarim", "enerji")}


def _module(name: str):
    """Çözümleme klasöründeki bir görsel betiğini yükler (o betikler kardeşlerini kendi klasöründen içe aktarır)."""
    sys.path.insert(0, str(ROOT / "analysis"))
    spec = importlib.util.spec_from_file_location(name, ROOT / "analysis" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def draw(figures: dict[str, tuple[str, str, str]] = FIGURES, root: Path = ROOT, out: Path = OUT, lang: str = "tr") -> tuple[list[str], list[str]]:
    """Görselleri çizer; dönen: (çizilenler, kaynağı olmadığı ya da çizilecek verisi bulunmadığı için atlananlar). ``KAYNAK.md`` her çağrıda yeniden yazılır."""
    out.mkdir(parents=True, exist_ok=True)
    fk, fd, gn = _module("fig_k9"), _module("fig_doz"), _module("gorsel_notu")
    done, missing = [], []
    for name, (kind, src, _) in figures.items():
        p = root / src
        if not p.is_file():
            missing.append(name)
            continue
        if kind.startswith("arac:"):  # sayılar hükümlerin dayandığı koşu kayıtlarından; hükümler yazılmadan çizilmez
            fa = _module("fig_arac")
            R = [r for r in fa.K.oku(p.parent) if fa.K.gecerli(r)]
            (missing if getattr(fa, kind[5:])(R, out / name, lang) is False else done).append(name)
            continue
        data = json.loads(p.read_text(encoding="utf-8"))
        mod = fk if kind == "dort_goz" else fd
        mod.NOTE = gn.note(p.parent)  # koşunun türü kaynak klasörden okunur; çizim işlevi dile göre çevirir
        ok = fk.quad_figure(data, out / name, lang=lang) if kind == "dort_goz" else fd.landmark_chart(data.get("landmarks") or [], out / name, lang=lang)
        (done if ok else missing).append(name)
    lines = ["# Görsellerin kaynağı", "",
             "Bu klasördeki görselleri `tools/anlatim_gorselleri.py` çizdi: sonuç klasörlerindeki tablo dosyalarından, çözümleme klasöründeki çizim işlevleriyle, yazıları Türkçe olarak. "
             "Elle çizilmiş ya da değiştirilmiş görsel yoktur. Aynı görsellerin İngilizce yazılı hâlleri sonuç klasörlerinin `figures/` klasörlerindedir.", "",
             "| Görsel | Ne | Sayıların okunduğu dosya | Çizen işlev |", "|---|---|---|---|"]
    lines += [f"| `{name}` | {what} | `{src}`{'' if name in done else ' (henüz yok)'} | `{DRAWN_BY[kind]}` |" for name, (kind, src, what) in figures.items()]
    (out / "KAYNAK.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return done, missing


if __name__ == "__main__":
    done, missing = draw()
    print(f"çizildi: {', '.join(done) or '–'}\nkaynağı henüz yok: {', '.join(missing) or '–'}")
