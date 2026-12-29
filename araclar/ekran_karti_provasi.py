"""Asıl deneyden önce ekran kartında kısa prova: resmî komutların aynısı, geliştirme modelleriyle ve başka bir kelime tohumuyla.

Doğrulayıcı deneyin komutları ilk kez asıl koşuda çalışırsa, yalnız ekran kartında ortaya çıkan bir hata kilitli deneyi yarıda keser (ör. katı
belirli kipin desteklemediği bir işlem). Bu betik resmî aracın ürettiği komutları alır (``araclar/resmi_deney.py::commands``) ve yalnız dört şeyi
değiştirir: model (geliştirmede kullanılmış bir model), tohum sayısı (1), kelime tohumu (kuradan türetilmeyen, sabit bir prova tohumu) ve çıktı
klasörü (makinede ``/content/prova``; bu bilgisayara indirilmez). Asıl deneyin modellerine ve kör sınama kelimelerine dokunmaz. Sayılara bakmaz;
komutların hangi koşullarla koştuğunu denetler. Deney değildir, geliştirme denetimidir.

  python araclar/ekran_karti_provasi.py komutlar             provanın üç komutunu yazar (öngörü; sınama takımı; düzeltmenin yolu)
  python araclar/ekran_karti_provasi.py kos [--once N]        açık makinede sıraya koyar (önce öngörü, sonra diğer ikisi yan yana), bitince denetler
  python araclar/ekran_karti_provasi.py denetle               yalnız denetim (komutlar bitmişse)
  → results/dev/k10_ekran_karti_provasi/prova_<an>_<kart>.json ve .md      (``--once N``: makinede bu provadan önce bitmiş komut sayısı)
"""
from __future__ import annotations

import datetime as dt
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analysis"))
from gorsel_notu import plain  # noqa: E402

OUT = "results/dev/k10_ekran_karti_provasi"
REMOTE = "/content/prova"  # makinedeki çıktı klasörü: results/ altında değildir, indirilmez
SEED = hashlib.sha256(b"nester-ekran-karti-provasi").hexdigest()  # prova kelimelerinin tohumu; kuradan türetilen tohumla ilgisi yoktur
DOSE_MODEL, BENCH_MODEL = "Qwen/Qwen3-0.6B-Base", "openai-community/gpt2"  # ikisi de geliştirmede kullanıldı; asıl deneyin modeli değiller
BLOCKS = "1:1,2:2"  # önce öngörü tek başına; sonra sınama takımı ile yol yan yana (asıl koşuda da yan yana koşarlar)

# Uzak makinede çalışan denetim: kosu.log içinden provanın komutlarını ve çıkış kodlarını, kayıtlardan koşulları okur; tek satır JSON yazar.
INSPECT = r'''
import glob, json, os, subprocess
R = %r
out = {"kart": subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"], capture_output=True, text=True).stdout.strip()}
log = open("/content/p/kosu.log", errors="ignore").read() if os.path.exists("/content/p/kosu.log") else ""
blocks, cur = [], None
for l in log.splitlines():
    if l.startswith(">>> "):
        cur = {"komut": l[4:], "cikis": None, "hata_satiri": 0, "son_hata": ""}
        blocks.append(cur)
    elif cur is not None and l.startswith("CIKIS "):
        cur["cikis"] = int(l.split()[1])
    elif cur is not None and ("Traceback" in l or "Error" in l):
        cur["hata_satiri"] += 1
        cur["son_hata"] = l[:300]
out["komutlar"] = [b for b in blocks if R in b["komut"]]
out["doz"] = []
for p in sorted(glob.glob(R + "/doz/*.json")):
    d = json.load(open(p))
    m = d.get("manifest") or {}
    out["doz"].append({"dosya": os.path.basename(p), "evreler": [[s.get("evre"), s.get("device"), s.get("deterministic"), s.get("code_sha256")] for s in d.get("stages") or []],
                       "duyarlik": str(m.get("precision")), "tohumlar": sorted(d["seeds"]) if isinstance(d.get("seeds"), dict) else []})
out["takim"] = []
for p in sorted(glob.glob(R + "/*/*/_session.json")):
    d = json.load(open(p))
    jobs = glob.glob(os.path.dirname(p) + "/*__s*.json")
    out["takim"].append({"klasor": os.path.relpath(os.path.dirname(p), R), "anahtar": {k: d["key"].get(k) for k in ("precision", "status", "deterministic", "code")},
                         "kart": (d.get("manifest") or {}).get("device"), "is": len([j for j in jobs if not j.endswith(".failed.json")]),
                         "basarisiz": len([j for j in jobs if j.endswith(".failed.json")])})
print("PROVA " + json.dumps(out, ensure_ascii=False))
''' % REMOTE


def load(name: str):
    """Bir betiği modül olarak yükler."""
    spec = importlib.util.spec_from_file_location(name, ROOT / "araclar" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def official() -> tuple[dict[str, list[str]], str]:
    """Resmî aracın iki evre için ürettiği komutlar ve kuradan türetilen kelime tohumu (yan etkisi yoktur: hiçbir dosya yazmaz)."""
    tool = load("resmi_deney")
    cfg = tomllib.loads(tool.CFG.read_text(encoding="utf-8"))
    seed = tool.seed_of(cfg)[1]
    return tool.commands(cfg, seed), seed


def adapt(cmd: str, model: str, seed: str, out_from: str, out_to: str) -> str:
    """Resmî bir komutu provaya çevirir: model, tohum sayısı (yalnız 100), kelime tohumu ve çıktı klasörü değişir; başka hiçbir şey değişmez."""
    c, n = re.subn(r"(--models?) \S+", rf"\1 {model}", cmd)
    c, k = re.subn(r"--seeds 100-\d+", "--seeds 100", c)
    c, j = re.subn(r"--data-seed \S+", f"--data-seed {seed}", c)
    c, o = re.subn(rf"--out {re.escape(out_from)}(?=\s|$)", f"--out {out_to}", c)
    if (n, k, j, o) != (1, 1, 1, 1):
        raise SystemExit(f"resmî komut beklenen biçimde değil (model {n}, tohum {k}, kelime tohumu {j}, çıktı {o}): {cmd[:160]}")
    return c


def smoke_commands(cmds: dict[str, list[str]] | None = None, real_seed: str | None = None) -> list[str]:
    """Provanın üç komutu: (1) ilk doz hücresinin öngörüsü, (2) ana sınama takımı, (3) aynı hücrenin yolu. Resmî komutlardan türetilir."""
    if cmds is None:
        cmds, real_seed = official()
    if real_seed == SEED:
        raise SystemExit("prova tohumu kura tohumuyla aynı olamaz")
    first = next(c for c in cmds["ongoru"] if "k7_doz.py" in c and "--panel-tasks" in c)
    bench = next(c for c in cmds["egitim"] if "nester.bench.run" in c)
    path = next(c for c in cmds["egitim"] if c == first.replace(re.search(r" --evre ongoru.*$", first).group(0), " --evre yol"))
    doz = re.search(r"--out (\S+)", first).group(1)
    root = re.search(r"--out (\S+)", bench).group(1)
    return [adapt(first, DOSE_MODEL, SEED, doz, f"{REMOTE}/doz"), adapt(bench, BENCH_MODEL, SEED, root, REMOTE), adapt(path, DOSE_MODEL, SEED, doz, f"{REMOTE}/doz")]


def verdict(insp: dict, code: str, n_cmds: int = 3) -> list[dict]:
    """Denetim satırları: {olcut, tamam, ayrinti}. ``insp``: uzak denetimin çıktısı; ``code``: bu bilgisayardaki (kilitli) kodun özeti."""
    rows = []

    def row(name: str, ok: bool, detail: str) -> None:
        rows.append({"olcut": name, "tamam": bool(ok), "ayrinti": detail})

    ran = insp.get("komutlar") or []
    row("komutların hepsi bitti ve çıkış kodu 0", len(ran) == n_cmds and all(c.get("cikis") == 0 for c in ran), f"{len(ran)} / {n_cmds} komut; çıkış kodları: {[c.get('cikis') for c in ran]}")
    doz = insp.get("doz") or []
    stages = [s for d in doz for s in d.get("evreler", [])]
    row("doz hücresi iki evreyi de kaydetti (önce öngörü, sonra yol)", len(doz) == 1 and [s[0] for s in stages] == ["ongoru", "yol"], f"{len(doz)} kayıt; evreler: {[s[0] for s in stages]}")
    row("doz hücresi belirli kipte ve kilitli kodla koştu", bool(stages) and all(s[2] is True and s[3] == code for s in stages), f"belirli kip: {[s[2] for s in stages]}; kod özeti: {sorted({str(s[3]) for s in stages})}")
    row("doz hücresi 32 bitte", bool(doz) and all(d.get("duyarlik") == "32" for d in doz), f"duyarlık: {[d.get('duyarlik') for d in doz]}")
    tk = insp.get("takim") or []
    keys = [t.get("anahtar") or {} for t in tk]
    row("sınama takımı belirli kipte, 32 bitte, 'confirmatory' anahtarıyla ve kilitli kodla koştu",
        len(tk) == 1 and all(k.get("deterministic") is True and str(k.get("precision")) == "32" and k.get("status") == "confirmatory" and k.get("code") == code for k in keys),
        f"{len(tk)} oturum; anahtarlar: {keys}")
    row("sınama takımında başarısız iş yok", len(tk) == 1 and all(t.get("is", 0) > 0 and t.get("basarisiz") == 0 for t in tk), f"iş: {[t.get('is') for t in tk]}; başarısız: {[t.get('basarisiz') for t in tk]}")
    cards = sorted({str(s[1]) for s in stages} | {str(t.get("kart")) for t in tk})
    row("bütün kayıtlar aynı ekran kartında", len(cards) == 1 and cards[0] not in ("None", ""), f"kayıtlardaki kart: {cards}; makinenin kartı: {insp.get('kart')}")
    return rows


def markdown(rec: dict) -> str:
    L = ["# Ekran kartında kısa prova", "",
         "Betik: `araclar/ekran_karti_provasi.py`. Bu bir deney değil, hazırlık denetimidir. Resmî deneyin komutları, geliştirmede kullanılmış modellerle, tek tohumla ve kuradan türetilmeyen "
         "bir kelime tohumuyla ekran kartında bir kez çalıştırıldı; amaç, yalnız ekran kartında ortaya çıkabilecek bir hatayı asıl deneyden önce görmekti. "
         "Asıl deneyin modellerine ve kör sınama kelimelerine dokunulmadı; çıktıların sayılarına bakılmadı ve çıktılar bu bilgisayara indirilmedi.", "",
         f"- An (UTC): {rec['an_utc']} · makinenin kartı: {rec['denetim'].get('kart')} · kilitli kodun özeti: `{rec['kod']}`" + (f" · sürüm: `{rec['git'][:10]}`" if rec["git"] else ""),
         f"- Sonuç: **{'geçti' if rec['gecti'] else 'GEÇMEDİ'}**", "", "## Komutlar", ""]
    L += [f"{i}. `{c}`" for i, c in enumerate(rec["komutlar"], 1)]
    L += ["", "## Denetlenenler", "", "| Ölçüt | Sonuç | Ayrıntı |", "|---|---|---|"]
    L += [f"| {r['olcut']} | {'evet' if r['tamam'] else '**HAYIR**'} | {plain(r['ayrinti'])} |" for r in rec["satirlar"]]
    bad = [c for c in rec["denetim"].get("komutlar") or [] if c.get("cikis") not in (0, None) or c.get("hata_satiri")]
    if bad:
        L += ["", "## Hata satırı görülen komutlar", ""] + [f"- çıkış {c.get('cikis')}, {c.get('hata_satiri')} satır; son: `{c.get('son_hata')}`" for c in bad]
    return "\n".join(L) + "\n"


def inspect(cb) -> dict:
    """Makinedeki prova kayıtlarının koşullarını okur (sayılara bakmaz)."""
    m = re.search(r"PROVA (\{.*\})", cb.remote(INSPECT, 90))
    if not m:
        raise SystemExit("uzak denetim yanıt vermedi")
    return json.loads(m.group(1))


def record(insp: dict, cmds: list[str]) -> dict:
    """Provanın kaydı: komutlar, koşullar, sonuç."""
    sys.path.insert(0, str(ROOT))
    from nester.manifest import code_hash

    code = code_hash()
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    rows = verdict(insp, code, len(cmds))
    return {"ne": "ekran kartında kısa prova (deney değil): resmî komutların geliştirme modelleriyle tek tohumluk çalıştırılması", "an_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "kod": code, "git": head, "prova_tohumu": SEED, "komutlar": cmds, "denetim": insp, "satirlar": rows, "gecti": all(r["tamam"] for r in rows)}


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args or args[0] not in ("komutlar", "kos", "denetle"):
        raise SystemExit(__doc__)
    cmds = smoke_commands()
    if args[0] == "komutlar":
        print("\n".join(cmds))
        return 0
    cb = load("colab")
    if args[0] == "kos":
        done = int(args[args.index("--once") + 1]) if "--once" in args else 0
        cb.run_blocks(cmds, BLOCKS, done, 120)
    rec = record(inspect(cb), cmds)
    out = ROOT / OUT
    out.mkdir(parents=True, exist_ok=True)
    card = re.sub(r"[^A-Za-z0-9]+", "-", str(rec["denetim"].get("kart", "")).split(",")[0]).strip("-") or "kart"
    stem = out / f"prova_{rec['an_utc'][:16].replace(':', '').replace('-', '')}_{card}"
    stem.with_suffix(".json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    stem.with_suffix(".md").write_text(markdown(rec), encoding="utf-8")
    print(f"{'GEÇTİ' if rec['gecti'] else 'GEÇMEDİ'}: {stem.with_suffix('.md').relative_to(ROOT)}")
    for r in rec["satirlar"]:
        print(f"  {'✓' if r['tamam'] else '✗'} {r['olcut']} ({r['ayrinti']})")
    return 0 if rec["gecti"] else 1


if __name__ == "__main__":
    sys.exit(main())
