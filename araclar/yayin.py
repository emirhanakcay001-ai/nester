"""Yayın klasörlerini hazırlar: GitHub kopyası ve Hugging Face'teki dört depo. Hiçbir şey göndermez; yalnız klasör kurar ve denetler.

  python araclar/yayin.py <hedef klasör> [proje] [arac] [model] [veri] [sayfa]        →  <hedef>/proje, <hedef>/arac … (ad verilmezse hepsi)

  proje   GitHub: projenin tamamı; model ağırlıkları, sanal ortam ve çalışma notları dışında
  arac    Hugging Face: aracın kendisi (nester/ kitaplığı, sıradan metin cümleleri, donmuş öngörücü), birkaç megabayt
  model   Hugging Face: araçla onarılmış örnek model ve uyarlayıcısı
  veri    Hugging Face: ölçümler; düz tablolar (analysis/veri_kumesi.py) ve iki sınamanın ham kayıtları
  sayfa   Hugging Face: canlı deneme sayfası

Kartların ve sayfanın kaynağı ``yayin/`` klasöründedir. Hazırlanan her klasörde kişisel bilgi, anahtar, yer tutucu ve büyük dosya aranır; bulunursa betik durur.
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ATLA = {".venv", ".git", ".hypothesis", ".pytest_cache", "__pycache__", ".DS_Store", "nester.egg-info", "CLAUDE.md"}  # CLAUDE.md: çalışma notları, projenin parçası değil
ORNEK, UYARLAYICI = "modeller/duzeltilmis/Qwen3-0.6B-Base_es_gender_low", "results/arac/Qwen3-0.6B-Base_es_gender_low_onar_uyarlayici"
SEKIL = ("ongoru", "koruma", "onarim", "enerji")
YASAK = {"e-posta": r"[A-Za-z0-9._%+-]{3,}@(?!ornek\.org|users\.noreply\.)[A-Za-z0-9-]+\.(?:com|net|org|edu|io|tr)\b", "anahtar": r"\b(?:hf_[A-Za-z0-9]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{30,})", "yer tutucu": r"\{\{[A-ZÇĞİÖŞÜ_]+\}\}|\[SINAMA"}
METIN = {".md", ".py", ".json", ".txt", ".toml", ".html", ".css", ".log", ".csv", ".jinja", ""}
EN_BUYUK = 95e6  # GitHub tek dosyada 100 MB'a izin verir


def kopyala(kaynak: Path, hedef: Path, atla=lambda p: False) -> None:
    """Klasörü ya da dosyayı kopyalar; ``ATLA`` ve ``atla`` dışında kalanlar olduğu gibi gider."""
    if kaynak.is_file():
        hedef.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(kaynak, hedef)
        return
    for p in sorted(kaynak.iterdir()):
        if p.name not in ATLA and not atla(p):
            kopyala(p, hedef / p.name, atla)


def kitaplik(hedef: Path) -> None:
    """Aracın çalışması için gereken her şey: kitaplık, sıradan metin cümleleri, lisans."""
    for ad in ("nester", "data/neutral", "LICENSE"):
        kopyala(ROOT / ad, hedef / ad)


def proje(hedef: Path) -> None:
    kopyala(ROOT, hedef, lambda p: p.parent == ROOT / "modeller" and p.is_dir())


def arac(hedef: Path) -> None:
    kitaplik(hedef)
    kopyala(ROOT / "yayin/arac/pyproject.toml", hedef / "pyproject.toml")
    kopyala(ROOT / "yayin/arac/kart.en.md", hedef / "README.md")
    kopyala(ROOT / "results/arac-sinama/figures/ongoru.png", hedef / "figures/forecast.png")
    kopyala(ROOT / "results/arac-sinama/figures/koruma.png", hedef / "figures/protection.png")


def model(hedef: Path) -> None:
    kopyala(ROOT / ORNEK, hedef)
    kopyala(ROOT / UYARLAYICI, hedef / "adapter")
    kopyala(ROOT / "modeller/Qwen/Qwen3-0.6B-Base/LICENSE", hedef / "LICENSE")
    kopyala(ROOT / "yayin/model/kart.en.md", hedef / "README.md")


def veri(hedef: Path) -> None:
    sys.path.insert(0, str(ROOT / "analysis"))
    import veri_kumesi

    veri_kumesi.main([str(hedef / "tables")])
    kopyala(ROOT / "results/arac-sinama", hedef / "raw/tool_test", lambda p: p.name == "figures")
    kopyala(ROOT / "results/bench-confirm", hedef / "raw/first_experiment", lambda p: p.name == "figures")
    kopyala(ROOT / "yayin/veri/kart.en.md", hedef / "README.md")
    kopyala(ROOT / "LICENSE-CC-BY-4.0.md", hedef / "LICENSE.md")


def sayfa(hedef: Path) -> None:
    kitaplik(hedef)
    kopyala(ROOT / "yayin/space", hedef)
    (hedef / "kart.en.md").rename(hedef / "README.md")
    for ad in SEKIL:
        kopyala(ROOT / f"results/arac-sinama/figures/{ad}.png", hedef / f"figures/{ad}_en.png")
        kopyala(ROOT / f"results/arac-sinama/figures/{ad}_tr.png", hedef / f"figures/{ad}_tr.png")
    kopyala(ROOT / "anlatim/NESTER_gezgin.html", hedef / "explorer.html")


def denetle(klasor: Path, buyuk_olur: bool = False) -> list[str]:
    """Yayımlanmaması gereken bir şey var mı? Dönen: sorunlar."""
    bad = []
    for p in sorted(klasor.rglob("*")):
        ad = p.relative_to(klasor).as_posix()
        if ATLA & set(p.relative_to(klasor).parts):
            bad.append(f"{ad}: yayımlanmaz")
        if not p.is_file():
            continue
        if not buyuk_olur and p.stat().st_size > EN_BUYUK:
            bad.append(f"{ad}: {p.stat().st_size / 1e6:.0f} MB")
        if p.suffix in METIN:
            s = p.read_text(encoding="utf-8", errors="ignore")
            bad += [f"{ad}: {tur}: {m.group(0)[:40]}" for tur, d in YASAK.items() if (tur != "yer tutucu" or p.suffix in (".md", ".html")) and (m := re.search(d, s))]  # kod, yer tutucuyu arayan betikleri de içerir
    return bad


KUR = {f.__name__: f for f in (proje, arac, model, veri, sayfa)}


def main(argv: list[str] | None = None) -> int:
    a = sys.argv[1:] if argv is None else argv
    if not a or (yok := [x for x in a[1:] if x not in KUR]):
        raise SystemExit(__doc__ if not a else f"bilinmeyen: {', '.join(yok)}")
    toplam = 0
    for ad in a[1:] or KUR:
        h = Path(a[0]) / ad
        if h.exists():
            raise SystemExit(f"{h} zaten var; boş bir hedef ver")
        KUR[ad](h)
        bad = denetle(h, buyuk_olur=ad == "model")
        d = [p for p in h.rglob("*") if p.is_file()]
        print(f"{ad}: {len(d)} dosya, {sum(p.stat().st_size for p in d) / 1e6:.1f} MB, sorun: {len(bad)}" + "".join(f"\n  {b}" for b in bad), flush=True)
        toplam += len(bad)
    return 1 if toplam else 0


if __name__ == "__main__":
    sys.exit(main())
