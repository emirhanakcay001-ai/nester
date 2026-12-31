"""Resmî deneyin sonuç zinciri: koşu bitip sonuçlar indikten sonra bütün tabloları, denetimleri ve görselleri tek komutla üretir.

  python tools/resmi_sonuc.py [--kok results/bench-confirm] [--gelistirme results/dev/k7_dose_full] [--gorselsiz]

Deney koşmaz ve hiçbir sayıyı yorumlamaz: aşağıdaki çözümleme betiklerini sırayla çalıştırır, hangisinin çalıştığını ``<kök>/_zincir.json`` ve
``<kök>/_zincir.md`` dosyalarına yazar. Bir adım hata verirse zincir orada durur (sonraki adımlar onun çıktısına dayanır); nedeni ekrana ve kayda yazılır.

  0. sonlu olmayan sayı taraması     kökün altındaki bütün .npz dosyaları (NaN, sonsuz); bulunan dosyalar adıyla yazılır
     koşul denetimi                  analysis/kosul_denetim.py <kök>: kayıtlar ön kayıttaki koşullarla mı üretildi (model sürümü, kart, duyarlık, belirli kip,
                                     kod, kelime tohumu); fark zinciri durdurmaz, bu sayfaya ve preregistration/sapmalar.md dosyasına yazılır
  1. ana sınama takımı               analysis/eksik.py <kök> (eksik iş var mı) ve python -m nester.bench.report <kök>   (takım koştuysa)
  2. harita özeti                    analysis/harita.py <kök>/map                            (harita hücresi varsa)
  3. doz–yanıt hücre özetleri        analysis/doz.py <kök>/dose  (ve varsa <kök>/dose_<tarif>)
  4. kilitli sınama                  analysis/doz.py kilitli <geliştirme> <kök>/dose
  5. bütünlük denetimi               analysis/kilit_denetim.py <geliştirme> <kök>/dose <öngörülerin kaydedildiği sürüm(ler)>
  6. tarif karşılaştırması           analysis/doz.py karsilastir <kök>/dose <kök>/dose_<tarif>    (denetim hücresi varsa)
  7. dört göz tablosu                analysis/k9_tablo.py <kök>/dose                             (bir hücrede aynı dilden iki kural birlikte varsa)
  8. bağımsız yeniden hesap          analysis/capraz_denetim.py kilitli <geliştirme> <kök>/dose
  9. ön kayıt kararları              analysis/on_kayit_karar.py <kök>                           (hükümler: <kök>/karar.md)
 10. görseller                       analysis/fig_doz.py, analysis/fig_k9.py                    (--gorselsiz verilmediyse)
 11. sayfa düzeni                    analysis/sayfa_duzeni.py <kök>                             (tablo sütunları ve yollar; sayılara dokunmaz)

Öngörülerin kaydedildiği sürüm kendiliğinden bulunur: hücre dosyalarını sürüm geçmişine ilk ekleyen kayıt(lar), yani 1. evreden sonraki ``git commit``.
Yayın kopyasında veya sürüm geçmişi olmayan klasörde 5. adım, öngörü dizilerini kilit kaydıyla karşılaştırır (``tools/kilit_kaydi.py denetle``).
Bu betik ön kayıtla kilitli değildir: yalnız sıraya koyar; sayıyı üreten betikler kilitlidir.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analysis"))
import sayfa_duzeni  # noqa: E402

CFG = ROOT / "preregistration" / "resmi_deney.toml"  # ana sınama takımının takım adı ve tohum sayısı buradan okunur (eksik iş denetimi için)
DERIVED = ("doz_", "kilitli_", "kilit_", "tarif_", "onarim_", "k9_", "capraz_", "_", ".")  # hücre olmayan (türetilmiş) dosyalar


def cell_files(d: Path) -> list[Path]:
    """Bir doz klasöründeki hücre kayıtları: yanında ``.npz`` dosyası duran ve adı türetilmiş dosya öneklerinden biriyle başlamayan ``.json`` dosyaları."""
    return sorted(f for f in d.glob("*.json") if not f.name.startswith(DERIVED) and f.with_suffix(".npz").is_file()) if d.is_dir() else []


def tasks_of(cell: dict) -> list[str]:
    """Bir hücrede düzeltilen kural ve bakılan diğer kurallar (panel adlarındaki ``dil:<kural>``)."""
    return [str(cell.get("task", ""))] + [k.split(":", 1)[1] for k in cell.get("panels", {}) if k.startswith("dil:")]


def is_quad(cell: dict) -> bool:
    """Dört göz hücresi mi: aynı dilden iki ayrı kural (düzeltilen ya da bakılan) birlikte bulunuyor mu? Dil, kural adının ``_`` öncesidir (ör. ``es_number`` → ``es``)."""
    langs = [t.split("_")[0] for t in tasks_of(cell) if t]
    return len(set(langs)) < len(langs)


def nonfinite(root: Path) -> dict[str, int]:
    """Kökün altındaki bütün ``.npz`` dosyalarında sonlu olmayan sayı (NaN, sonsuz) taraması: dosya → kaç tane. Temiz dosyalar listeye girmez; okunamayan dosya -1 ile girer."""
    import numpy as np

    out: dict[str, int] = {}
    for f in sorted(root.rglob("*.npz")):
        try:
            with np.load(f) as z:
                n = int(sum(int((~np.isfinite(z[k])).sum()) for k in z.files if np.issubdtype(z[k].dtype, np.floating)))
        except Exception:
            n = -1
        if n:
            out[str(f.relative_to(root))] = n
    return out


def conditions(root: Path, run=subprocess.run) -> dict:
    """Kayıtlar ön kayıttaki koşullarla mı üretildi (``analysis/kosul_denetim.py``: model sürümü, kart, duyarlık, belirli kip, kod, kelime tohumu)?

    Fark zinciri durdurmaz: çözümleme yine yapılır, fark bu sayfada ve ``preregistration/sapmalar.md`` dosyasında yazılır. Dönen: çıkış kodu ve betiğin ilk satırı.
    """
    r = run([sys.executable, str(ROOT / "analysis" / "kosul_denetim.py"), short(str(root))], cwd=ROOT, capture_output=True, text=True)
    lines = [x for x in (r.stdout or "").splitlines() if x.strip()]
    ran = bool(lines) and re.match(r"\d+ kayıt; fark: \d+", lines[0]) is not None  # betik sonuna kadar çalıştı mı (yoksa hata iletisiyle mi çıktı)?
    return {"exit": r.returncode, "ran": ran, "summary": (lines[0] if ran else ((r.stderr or "").strip() or "\n".join(lines))[-300:])[:300]}


def short(arg: str, cwd: Path = ROOT) -> str:
    """Klasörün içindeki bir yolu, komutun çalıştığı klasöre göre yazar: sonuç dosyalarına bilgisayara özgü yol girmesin."""
    return arg.removeprefix(f"{cwd}/")


def published_results(root: Path, cwd: Path) -> bool:
    """A publication commit records the entire study, not the earlier forecast date."""
    record = cwd / "preregistration/kilit_kaydi.json"
    return root.resolve() == (cwd / "results/bench-confirm").resolve() and record.is_file()


def lock_commits(files: list[Path], cwd: Path) -> list[str]:
    """Hücre dosyalarını sürüm geçmişine ilk ekleyen kayıtlar, eskiden yeniye ve yinelemesiz: öngörüler o sürümlerde kaydedildi. Geçmiş yoksa boş."""
    if not files or not (cwd / ".git").exists() or published_results(files[0].parent.parent, cwd):
        return []
    r = subprocess.run(["git", "log", "--reverse", "--diff-filter=A", "--format=%H", "--", *[str(f) for f in files]], cwd=cwd, capture_output=True, text=True)
    return list(dict.fromkeys(r.stdout.split()))


def plan(root: Path, dev: Path, figures: bool = True, cwd: Path = ROOT, cfg: dict | None = None) -> tuple[list[tuple[str, list[str]]], list[str]]:
    """Çalışacak adımlar (ad, komut) ve atlananların nedeni. Yalnız dosyalara ve sürüm geçmişine bakar; hiçbir şey çalıştırmaz.

    ``cfg``: ayar dosyasının içeriği; verilirse ana sınama takımında eksik iş denetimi de yapılır (takım adı ve tohumlar oradan gelir; tohumlar 100'den başlar).
    """
    py, an = sys.executable, str(ROOT / "analysis")
    steps: list[tuple[str, list[str]]] = []
    skipped: list[str] = []
    if any(root.glob("*/*/_session.json")):
        d = (cfg or {}).get("deney", {})
        if d.get("takim") and d.get("tohum_sayisi"):
            steps.append(("ana sınama takımında eksik iş denetimi", [py, f"{an}/eksik.py", str(root), "--seeds", f"100-{99 + int(d['tohum_sayisi'])}", "--suite", str(d["takim"])]))
        steps.append(("ana sınama takımının raporu", [py, "-m", "nester.bench.report", str(root)]))
    else:
        skipped.append("ana sınama takımının raporu: takımın kaydı yok")
    if (root / "map").is_dir() and any((root / "map").glob("*.json")):
        steps.append(("harita özeti", [py, f"{an}/harita.py", str(root / "map")]))
    else:
        skipped.append("harita özeti: harita hücresi yok")
    main, others = root / "dose", sorted(d for d in root.glob("dose_*") if cell_files(d))
    cells = cell_files(main)
    if not cells:
        skipped.append("doz–yanıt adımları: doz hücresi yok")
        return steps, skipped
    steps += [(f"doz–yanıt hücre özetleri ({d.name})", [py, f"{an}/doz.py", str(d)]) for d in [main, *others]]
    steps.append(("kilitli sınama", [py, f"{an}/doz.py", "kilitli", str(dev), str(main)]))
    commits = lock_commits(cells, cwd)
    if commits:
        steps.append(("bütünlük denetimi", [py, f"{an}/kilit_denetim.py", str(dev), str(main), *commits]))
    elif published_results(root, cwd) or not (cwd / ".git").exists():
        steps.append(("bütünlük denetimi (kilit kaydıyla)", [py, str(ROOT / "tools" / "kilit_kaydi.py"), "denetle"]))
    else:
        skipped.append("bütünlük denetimi: hücre dosyaları sürüm geçmişinde yok (öngörüler 1. evreden sonra git ile kaydedilmeliydi)")
    steps += [(f"tarif karşılaştırması ({d.name})", [py, f"{an}/doz.py", "karsilastir", str(main), str(d)]) for d in others]
    quad = any(is_quad(json.loads(f.read_text(encoding="utf-8"))) for f in cells)
    if quad:
        steps.append(("dört göz tablosu", [py, f"{an}/k9_tablo.py", str(main)]))
    else:
        skipped.append("dört göz tablosu: aynı dilden iki kuralı birlikte taşıyan hücre yok")
    steps.append(("bağımsız yeniden hesap", [py, f"{an}/capraz_denetim.py", "kilitli", str(dev), str(main)]))
    steps.append(("ön kayıt kararları", [py, f"{an}/on_kayit_karar.py", str(root)]))
    if figures:
        steps += [(f"görseller ({d.name})", [py, f"{an}/fig_doz.py", str(d)]) for d in [main, *others]]
        if quad:
            steps.append(("dört göz görseli", [py, f"{an}/fig_k9.py", str(main)]))
    return steps, skipped


def execute(steps: list[tuple[str, list[str]]], cwd: Path = ROOT, run=subprocess.run) -> list[dict]:
    """Adımları sırayla çalıştırır; ilk hatada durur. Dönen: her adımın kaydı (ad, komut, çıkış kodu, süre, çıktının son satırları)."""
    log: list[dict] = []
    for name, cmd in steps:
        t0 = dt.datetime.now()
        cmd = [cmd[0], *(short(x, cwd) for x in cmd[1:])]
        r = run(cmd, cwd=cwd, capture_output=True, text=True)
        tail = [x[:300] for x in ((r.stdout or "") + "\n" + (r.stderr or "")).splitlines() if x.strip()][-3:]
        log.append({"step": name, "command": " ".join(cmd[1:]), "exit": r.returncode, "seconds": round((dt.datetime.now() - t0).total_seconds(), 1), "tail": tail if r.returncode else []})
        print(f"{'✓' if r.returncode == 0 else '✗'} {name} ({log[-1]['seconds']} sn)", flush=True)
        if r.returncode:
            print("\n".join(tail))
            break
    return log


def markdown(rec: dict) -> str:
    done, total = sum(s["exit"] == 0 for s in rec["steps"]), rec["planned"]
    L = ["# Resmî deneyin sonuç zinciri", "",
         f"Betik: `tools/resmi_sonuc.py`. Klasör: `{rec['root']}`; karşılaştırma tabanı: `{rec['dev']}`. Çalıştığı an (UTC): {rec['finished_utc']}"
         + (f"; sürüm: `{rec['git'][:10]}`" if rec["git"] else "") + ".", "",
         f"Sonuç: **{'bütün adımlar çalıştı' if rec['ok'] else 'ZİNCİR DURDU'}** ({done} / {total} adım). Bu sayfa hangi betiğin çalıştığını gösterir; sayılar adımların kendi sayfalarında, hükümler `karar.md` içindedir.", "",
         "| # | Adım | Komut | Çıkış | Süre (sn) |", "|---|---|---|---|---|"]
    L += [f"| {i} | {s['step']} | `{s['command']}` | {s['exit']} | {s['seconds']:.0f} |" for i, s in enumerate(rec["steps"], 1)]
    if rec["skipped"]:
        L += ["", "Atlanan adımlar:", ""] + [f"- {x}" for x in rec["skipped"]]
    bad_files = rec.get("nonfinite") or {}
    L += ["", "Sonlu olmayan sayı taraması (bütün `.npz` dosyaları): " + ("yok." if not bad_files else "**VAR**: " + "; ".join(f"`{k}`: {v}" for k, v in bad_files.items()) + ". Bu dosyalara dayanan sayılara güvenilmez.")]
    cond = rec.get("conditions")
    if cond:
        L += ["", "Koşul denetimi (kayıtlar ön kayıttaki koşullarla mı üretildi; ayrıntı `kosul_denetim.md`): "
              + ("fark yok" if cond["exit"] == 0 else "**FARK VAR**; silinmez ve düzeltilmez, `preregistration/sapmalar.md` dosyasına yazılır" if cond.get("ran", True)
                 else "**DENETİM ÇALIŞMADI**; koşullar denetlenmiş sayılmaz, nedeni giderilip yeniden çalıştırılır") + f" ({cond['summary']})."]
    if rec["lock_commits"]:
        L += ["", "Öngörülerin, düzeltmelerden önce kaydedildiği sürüm: " + ", ".join(f"`{c[:10]}`" for c in rec["lock_commits"]) + " (`preregistration/kilit_kaydi.md`)."]
    bad = [s for s in rec["steps"] if s["exit"]]
    if bad:
        L += ["", f"Duran adım: **{bad[0]['step']}**. Çıktısının sonu:", "", "```", *bad[0]["tail"], "```"]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kok", default="results/bench-confirm", help="resmî deneyin sonuç klasörü")
    ap.add_argument("--gelistirme", default="results/dev/k7_dose_full", help="kilitli sınamanın karşılaştırma tabanı (geliştirme hücreleri)")
    ap.add_argument("--gorselsiz", action="store_true", help="görselleri üretme")
    a = ap.parse_args(argv)
    root, dev = (ROOT / a.kok).resolve(), (ROOT / a.gelistirme).resolve()
    if not root.is_dir():
        raise SystemExit(f"{a.kok} yok: önce koşuyu bitir ve sonuçları indir (python tools/colab.py al)")
    cfg = tomllib.loads(CFG.read_text(encoding="utf-8")) if CFG.is_file() else None
    steps, skipped = plan(root, dev, figures=not a.gorselsiz, cfg=cfg)
    if not steps:
        raise SystemExit(f"{a.kok} içinde çözümlenecek kayıt yok: " + "; ".join(skipped))
    dirty = nonfinite(root)
    print(f"{'✓' if not dirty else '✗'} sonlu olmayan sayı taraması ({len(dirty)} dosyada bulundu)", flush=True)
    cond = conditions(root)
    print(f"{'✓' if cond['exit'] == 0 else '✗'} koşul denetimi ({'' if cond['ran'] else 'ÇALIŞMADI: '}{cond['summary']})", flush=True)
    log = execute(steps)
    cells = cell_files(root / "dose")
    rec = {"what": "resmî deneyin sonuç zinciri: çözümleme betiklerinin sırayla çalıştırılması", "root": a.kok, "dev": a.gelistirme, "planned": len(steps), "steps": log, "skipped": skipped, "nonfinite": dirty, "conditions": cond,
           "lock_commits": lock_commits(cells, ROOT), "ok": len(log) == len(steps) and all(s["exit"] == 0 for s in log),
           "git": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(), "finished_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    (root / "_zincir.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    (root / "_zincir.md").write_text(markdown(rec), encoding="utf-8")
    print("\n" + markdown(rec))
    sayfa_duzeni.main([str(root)])
    if not rec["ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
