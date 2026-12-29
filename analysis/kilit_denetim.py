"""Kilitli sınamanın bütünlük denetimi: öngörüler önceden mi kaydedildi; sonuç, sonradan değişen çözümleme koduna bağlı mı?

  python analysis/kilit_denetim.py <geliştirme kökü> <sınama kökü> <sürüm> [<sürüm> …]   →  <sınama kökü>/kilitli_denetim.json, kilitli_denetim.md

``<sürüm>``: öngörülerin kaydedildiği git kaydı (o sırada gerçek düzeltmelerin yolu koşulmamıştı). Hücreler iki ayrı seferde kilitlendiyse sürümler eskiden
yeniye sıralanır; her hücrenin kilidi, dosyasının bulunduğu ilk sürümdür. Denetim eski sürümlerdeki dosyaları okur; bu yüzden sürüm geçmişi ister. Geçmişin
bulunmadığı bir klasörde öngörü dizileri kilit kaydıyla denetlenir: ``python araclar/kilit_kaydi.py denetle``.

Dört denetim:

1. Diziler: o sürümdeki her ``.npz`` dizisi bugünkü dosyada birebir aynı mı? (yol eklenirken öngörüye dokunulmadı mı)
2. Dondurulmuş dosyalar: ayar eğrisi ve seçim kaydı (``doz_ayar.json``, ``doz_secim.json``) o sürümdekiyle aynı mı?
3. Sıra: (a) kilit sürümündeki dosyada hiç yol dizisi yok mu (yol o sırada koşmamıştı); (b) yol evresi, geçmişinde kilidi taşıyan bir sürümle mi koştu?
   Saate değil dosyanın içeriğine ve sürüm zincirine bakar; zamanlar yalnız bilgi içindir. Uzak makinede koşan işler sürümü ancak makineye bildirilmişse yazar
   (``python araclar/colab.py kayit``); yazmamışsa (b) "bilinmiyor" olur, (a) yine aranır.
4. Kod: kilitli sınama, o sürümdeki ``analysis/doz.py`` ile yeniden hesaplanır; bugünkü kodun verdiği sayılarla aynı mı?
   Eski kod, sonradan bulunan bir çökme yüzünden çalışmıyorsa bilinen tek satırlık düzeltme uygulanır; uygulanan düzeltme çıktıya yazılır.
"""
from __future__ import annotations

import importlib.util
import io
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SKIP = ("doz_", "kilitli_", "kilit_", "tarif_", "_", ".")  # hücre olmayan (türetilmiş) dosyalar
FROZEN = ("doz_ayar.json", "doz_secim.json")
PATH_STAGES = ("yol", "hepsi")
# Eski kodu çalıştırabilmek için bilinen düzeltmeler: (eski satır, yeni satır, neden). Yalnız eski satır kodda tam bir kez geçiyorsa uygulanır.
PATCHES = [(
    'both = [(Z[k], Z[k[6:]]) for k in Z if k.startswith("prova|") and k[6:] in Z]',
    'both = [(Z[k], Z[k[6:]]) for k in Z if k.startswith("prova|") and k[6:] in Z and Z[k].size and Z[k].shape == Z[k[6:]].shape]',
    "bütünlük satırı, üyesi olmayan (boş) grupta çöküyordu; öngörü ve hata hesabına dokunmaz",
)]


def git(*args: str, cwd: Path = ROOT, binary: bool = False, check: bool = True):
    """Bir git komutunun çıktısı."""
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, check=check)
    return r.stdout if binary else r.stdout.decode()


def is_ancestor(old: str, new: str, cwd: Path = ROOT) -> bool:
    """``old`` kaydı ``new`` kaydının geçmişinde mi (ya da aynısı mı)?"""
    if not old or not new:
        return False
    return subprocess.run(["git", "merge-base", "--is-ancestor", old, new], cwd=cwd, capture_output=True).returncode == 0


def lock_of(name: str, commits: list[str], cwd: Path = ROOT) -> str | None:
    """Dosyanın bulunduğu ilk sürüm (kilidi); hiçbirinde yoksa None. ``name``: proje köküne göre yol."""
    for c in commits:
        if subprocess.run(["git", "cat-file", "-e", f"{c}:{name}"], cwd=cwd, capture_output=True).returncode == 0:
            return c
    return None


def arrays_check(test: Path, commits: list[str], cwd: Path = ROOT) -> dict:
    """Her dosyanın kilit kaydındaki her dizi bugünkü dosyada birebir aynı mı?"""
    rel = test.resolve().relative_to(Path(cwd).resolve()).as_posix()
    names = sorted({n for c in commits for n in git("ls-tree", "--name-only", c, rel + "/", cwd=cwd).splitlines() if n.endswith(".npz")})
    rows = []
    for n in names:
        lock = lock_of(n, commits, cwd)
        old = np.load(io.BytesIO(git("show", f"{lock}:{n}", cwd=cwd, binary=True)))
        p = Path(cwd) / n
        if not p.exists():
            rows.append({"file": Path(n).name, "commit": lock[:10], "missing_file": True, "arrays_at_commit": len(old.files), "identical": 0, "different": 0, "missing": len(old.files), "numbers": 0, "arrays_added_later": 0})
            continue
        new = np.load(p)
        same = diff = missing = numbers = 0
        for k in old.files:
            if k not in new.files:
                missing += 1
                continue
            a, b = old[k], new[k]
            numbers += int(a.size)
            if a.shape == b.shape and a.dtype == b.dtype and a.tobytes() == b.tobytes():  # bit bit aynı (NaN'lar dâhil)
                same += 1
            else:
                diff += 1
        rows.append({"file": Path(n).name, "commit": lock[:10], "arrays_at_commit": len(old.files), "identical": same, "different": diff, "missing": missing, "numbers": numbers,
                     "arrays_added_later": len(set(new.files) - set(old.files))})
    return {"files": rows, "n_files": len(rows), "arrays": sum(r["arrays_at_commit"] for r in rows), "numbers": sum(r["numbers"] for r in rows),
            "ok": bool(rows) and all(not r.get("missing_file") and r["different"] == 0 and r["missing"] == 0 for r in rows)}


def frozen_check(dev: Path, commit: str, cwd: Path = ROOT) -> dict:
    """Dondurulmuş dosyalar (ayar eğrisi, seçim kaydı) o kayıttakiyle bayt bayt aynı mı? Kayıtta olmayan dosya 'yoktu' diye yazılır."""
    rel = dev.resolve().relative_to(Path(cwd).resolve()).as_posix()
    rows = []
    for name in FROZEN:
        r = subprocess.run(["git", "show", f"{commit}:{rel}/{name}"], cwd=cwd, capture_output=True)
        now = (dev / name).read_bytes() if (dev / name).exists() else None
        rows.append({"file": name, "at_commit": r.returncode == 0, "exists_now": now is not None, "identical": r.returncode == 0 and now is not None and r.stdout == now})
    return {"files": rows, "ok": all(r["identical"] for r in rows if r["at_commit"]) and any(r["at_commit"] for r in rows)}


PATH_KEY = re.compile(r"^s\d+\|t\d+\|")  # yol dizilerinin adı: s<tohum>|t<adım>|<grup>


def order_check(test: Path, commits: list[str], cwd: Path = ROOT) -> dict:
    """Her hücrede sıra doğru mu: öngörü önce kaydedildi, yol sonra koştu? İki ayrı kanıt aranır.

    (a) Kilit kaydındaki dosyada HİÇ yol dizisi yok: yol o sırada koşmamıştı. Her makinede geçerlidir ve zorunludur.
    (b) Sürüm zinciri: yol evresinin bildirimindeki sürüm kilidi geçmişinde taşıyor mu; öngörü evresininki kilidin geçmişinde mi (ya da kendisi mi)?
        Bildirimde sürüm yoksa (uzak makinede sürüm bildirilmeden koşmuş eski işler) "bilinmiyor" (None) yazılır ve sonucu bozmaz; yanlış çıkarsa bozar.
    """
    rel = test.resolve().relative_to(Path(cwd).resolve()).as_posix()
    when = {c: git("log", "-1", "--format=%cI", c, cwd=cwd).strip() for c in commits}
    fold = lambda v: False if any(x is False for x in v) else (None if not v or any(x is None for x in v) else True)
    rows = []
    for p in sorted(test.glob("*_*.json")):
        if p.name.startswith(SKIP) or not p.with_suffix(".npz").exists():
            continue
        rec = json.loads(p.read_text())
        name = f"{rel}/{p.with_suffix('.npz').name}"
        lock = lock_of(name, commits, cwd)
        n_path = sum(bool(PATH_KEY.match(k)) for k in np.load(io.BytesIO(git("show", f"{lock}:{name}", cwd=cwd, binary=True))).files) if lock else None
        runs = [s for s in rec.get("stages", []) if s.get("evre") in PATH_STAGES]
        before = [s for s in rec.get("stages", []) if s.get("evre") not in PATH_STAGES]
        known = lambda s: s.get("git") if s.get("git") and str(s.get("git")) != "None" else None
        row = {"file": p.stem, "commit": lock[:10] if lock else None, "commit_time": when.get(lock), "path_runs": len(runs), "path_git": [str(known(s))[:10] if known(s) else None for s in runs],
               "path_finished_utc": [s.get("finished_utc") for s in runs], "forecast_finished_utc": [s.get("finished_utc") for s in before], "path_arrays_at_commit": n_path,
               "path_after_commit": fold([is_ancestor(lock, known(s), cwd) if known(s) else None for s in runs]) if lock and runs else None,
               "forecast_before_commit": fold([is_ancestor(known(s), lock, cwd) if known(s) else None for s in before]) if lock and before else None}
        row["ok"] = bool(lock) and n_path == 0 and row["path_after_commit"] is not False and row["forecast_before_commit"] is not False
        rows.append(row)
    done = [r for r in rows if r["path_runs"]]
    return {"commits": {c[:10]: when[c] for c in commits}, "cells": rows, "n_cells": len(rows), "n_with_path": len(done), "n_chain_known": sum(r["path_after_commit"] is True for r in done),
            "ok": bool(done) and all(r["ok"] for r in done)}


def _load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def _leaves(x, prefix: str = "") -> dict[str, float]:
    """İç içe sözlükteki sayısal yapraklar: {'erase.wrong.mae_forecast': 4.9, …}. Satır listeleri (grup grup tablo) de girer."""
    out: dict[str, float] = {}
    if isinstance(x, dict):
        for k, v in x.items():
            out |= _leaves(v, f"{prefix}{k}.")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            out |= _leaves(v, f"{prefix}{i}.")
    elif isinstance(x, (int, float)) and not isinstance(x, bool):
        out[prefix[:-1]] = float(x)
    return out


def code_check(dev: Path, test: Path, commit: str, cwd: Path = ROOT, sources: tuple[str, ...] | None = None) -> dict:
    """Kilitli sınamayı o kayıttaki çözümleme koduyla yeniden hesapla ve bugünkü kodla karşılaştır."""
    src = git("show", f"{commit}:analysis/doz.py", cwd=cwd)
    applied = []
    for old, new, why in PATCHES:
        if src.count(old) == 1:
            src = src.replace(old, new)
            applied.append({"old": old, "new": new, "why": why})
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "doz_kayittaki.py"
        f.write_text(src, encoding="utf-8")
        then = _load(f, "doz_kayittaki")
    now = _load(Path(__file__).with_name("doz.py"), "doz_bugunku")
    cal = json.loads((dev / "doz_ayar.json").read_text())
    res = {}
    for name, m in (("at_commit", then), ("today", now)):
        D, T = [t for t in m.read_tables(dev) if len(t["seeds"]) >= int(cal.get("min_seeds", 3))], m.read_tables(test)  # öncelik: yolu bitmiş geliştirme hücreleri (iki kodda da aynı)
        pick = lambda s, m=m: cal if cal.get("source") == m.fkey(s) else (cal.get("others") or {}).get(m.fkey(s), {"curves": {}})
        res[name] = {s: m.locked_test(D, T, pick(s), s) for s in (sources or m.PRIMARY)}
    rows, ok = [], True
    for s in res["today"]:
        a, b = _leaves(res["at_commit"].get(s, {})), _leaves(res["today"][s])
        both = sorted(set(a) & set(b))
        diff = [k for k in both if not (a[k] == b[k] or (np.isnan(a[k]) and np.isnan(b[k])))]
        ok &= bool(both) and not diff
        rows.append({"source": s, "numbers_compared": len(both), "different": len(diff), "max_abs_diff": max((abs(a[k] - b[k]) for k in diff), default=0.0), "examples": diff[:5],
                     "only_at_commit": len(set(a) - set(b)), "only_today": len(set(b) - set(a)), "groups": res["today"][s].get("n"), "cells": res["today"][s].get("n_cells")})
    return {"sources": rows, "patches_applied": applied, "ok": ok}


def check(dev: Path, test: Path, commits: list[str], cwd: Path = ROOT, sources: tuple[str, ...] | None = None) -> dict:
    """Dört denetimin hepsi: öngörü dizileri, dondurulmuş dosyalar, sıra, eski kodla eşdeğerlik."""
    commits = [git("rev-parse", c, cwd=cwd).strip() for c in commits]
    out = {"commits": commits, "arrays": arrays_check(test, commits, cwd), "frozen": frozen_check(dev, commits[0], cwd), "order": order_check(test, commits, cwd),
           "code": [code_check(dev, test, c, cwd, sources) | {"commit": c[:10]} for c in commits]}
    out["ok"] = all(out[k]["ok"] for k in ("arrays", "frozen", "order")) and all(c["ok"] for c in out["code"])
    return out


def markdown(k: dict, kind: str = "geliştirme koşuları") -> str:
    yes = lambda b: "evet" if b else "**HAYIR**"
    a, z, o = k["arrays"], k["frozen"], k["order"]
    num = lambda v: f"{v:,}".replace(",", ".")
    L = [f"# Kilitli sınamanın bütünlük denetimi ({kind})", "", "Betik: `analysis/kilit_denetim.py`. Öngörülerin, düzeltmelerden önce kaydedildiği sürüm(ler): "
         + "; ".join(f"`{c}` ({t})" for c, t in o["commits"].items()) + ".",
         "", f"**Sonuç: {'bütün denetimler geçti' if k['ok'] else 'EN AZ BİR DENETİM GEÇMEDİ'}.**", "",
         "## 1. Öngörü dizileri kilit sürümündekiyle birebir aynı mı?", "", f"{a['n_files']} dosya, {num(a['arrays'])} dizi, {num(a['numbers'])} sayı: {yes(a['ok'])}.", "",
         "| Dosya | Kilit sürümü | O sürümdeki dizi | Birebir aynı | Farklı | Eksik | Sonradan eklenen dizi (yol) |", "|---|---|---|---|---|---|---|"]
    L += [f"| {r['file']} | `{r['commit']}` | {r['arrays_at_commit']} | {r['identical']} | {r['different']} | {r['missing']} | {r['arrays_added_later']} |" for r in a["files"]]
    L += ["", f"## 2. Dondurulmuş dosyalar ilk sürümdekiyle aynı mı? {yes(z['ok'])}", "", "| Dosya | O sürümde var mıydı | Bugün birebir aynı mı |", "|---|---|---|"]
    L += [f"| {r['file']} | {'evet' if r['at_commit'] else 'yoktu'} | {yes(r['identical']) if r['at_commit'] else '–'} |" for r in z["files"]]
    tri = lambda b: "bilinmiyor" if b is None else yes(b)
    L += ["", "## 3. Yollar kilitten sonra mı koştu?", "",
          f"{o['n_with_path']} / {o['n_cells']} hücrede yol var. Yolu olan her hücrede: kilit sürümündeki dosyada hiç yol dizisi yok ve sürüm zinciri sırayı bozmuyor: {yes(o['ok'])}. "
          f"Sürüm zinciri {o['n_chain_known']} hücrede biliniyor (yol, geçmişinde kilidi taşıyan bir sürümle koştu); 'bilinmiyor' yazan evrelerin bildiriminde sürüm yok. "
          "Sıra saatle değil, dosyaların içeriği ve sürüm zinciriyle sınanır.", "",
          "| Hücre | Kilit sürümü | Kilitteki dosyada yol dizisi | Öngörü evreleri bitti (UTC) | Yolun koştuğu sürüm | Yol bitti (UTC) | Zincir: yol kilitten sonra | Zincir: öngörü kilitten önce |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['file']} | {('`' + r['commit'] + '`') if r['commit'] else 'sürümde yok'} | {'–' if r['path_arrays_at_commit'] is None else r['path_arrays_at_commit']} | {', '.join(str(t)[:16] for t in r['forecast_finished_utc'])} | "
          f"{', '.join(g or 'yazılmamış' for g in r['path_git']) or '–'} | {', '.join(str(t)[:16] for t in r['path_finished_utc']) or '–'} | {tri(r['path_after_commit']) if r['path_runs'] else '–'} | {tri(r['forecast_before_commit']) if r['commit'] else '–'} |"
          for r in o["cells"]]
    L += ["", "## 4. Sonuç, sonradan değişen çözümleme koduna bağlı mı?", "",
          "Kilitli sınama, her kilit sürümündeki `analysis/doz.py` ile ve bugünkü kodla ayrı ayrı hesaplandı. Karşılaştırılan: bütün hata ölçüleri, uyarı tabloları ve grup grup satırlar.", "",
          "| Kilit sürümündeki kod | Öngörü | Hücre | Grup | Karşılaştırılan sayı | Farklı | En büyük fark |", "|---|---|---|---|---|---|---|"]
    for c in k["code"]:
        L += [f"| `{c['commit']}` | `{r['source']}` | {r['cells']} | {r['groups']} | {r['numbers_compared']} | {r['different']} | {r['max_abs_diff']:g} |" for r in c["sources"]]
    seen = []
    for c in k["code"]:
        for p in c["patches_applied"]:
            if p["old"] not in seen:
                seen.append(p["old"])
                L += ["", f"Eski koda uygulanan tek satırlık düzeltme ({p['why']}):", "", "```", "- " + p["old"], "+ " + p["new"], "```"]
    return "\n".join(L) + "\n"


def main(dev: Path, test: Path, *commits: str, cwd: Path = ROOT) -> None:
    if subprocess.run(["git", "rev-parse", "--git-dir"], cwd=cwd, capture_output=True).returncode:
        raise SystemExit("bu denetim eski sürümleri okur; klasörde sürüm geçmişi (.git) yok. Öngörü dizileri için: python araclar/kilit_kaydi.py denetle")
    k = check(dev, test, list(commits), cwd)
    (test / "kilitli_denetim.json").write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from gorsel_notu import kind  # koşunun türü klasörden okunur; yalnız başlığa yazılır

    md = markdown(k, kind(test))
    (test / "kilitli_denetim.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), *sys.argv[3:])
