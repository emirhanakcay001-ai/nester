"""Kart denetimi: ön kayıttaki ekran kartı (A100, 40 GB) verilmezse, verilen kart sonuçları değiştiriyor mu? Asıl deneyden önce, geliştirme hücreleriyle.

Kural, ``preregistration/sapmalar.md`` içindeki "Koşullu plan" bölümünde, hiçbir sonuç görülmeden yazıldı (27 Aralık 2026, 22:50 ve 23:22) ve buraya aynen
aktarıldı. A100'de koşmuş iki geliştirme hücresi (dört göz deneyinden ``Qwen/Qwen3-0.6B-Base · en_number`` ve ``ai-forever/mGPT · en_number``)
aynı komutla yeni kartta yeniden koşulur ve A100'deki kayıtlarıyla karşılaştırılır:

  1. ham puanların en büyük farkı yazılır; eşik yoktur (ayrı kartlar kayan nokta işlemlerini ayrı sırayla yapar);
  2. örüntü denetimi (a, b, c′) iki hücrede de "yineleniyor" çıkmalıdır;
  3. üye grupların iki kart arasındaki ortalama mutlak farkı, en kötü anda ve sonda, 2,3 puanı (geliştirme kümesinin tohum tavanı) aşmamalıdır;
  4. öngörü hatası (anında ön izleme ve kısa prova) iki kart arasında 2,3 puandan az ayrışmalıdır.
2., 3. ve 4. koşulların üçü de iki hücrede sağlanırsa denetim geçer ve asıl deney o kartta koşulabilir (sapma koşudan önce yazılarak); biri
sağlanmazsa o kartta koşulmaz. Betik ayrıca karşılaştırmanın geçerli olduğuna bakar: iki hücre de var, üçer tohum, aynı kod özeti, 32 bit, belirli kip.

  python tools/kart_denetimi.py komutlar h100      iki komutu yazar (makine günlüğündeki özgün komutlar; yalnız çıktı klasörü değişir)
  python tools/kart_denetimi.py kos h100           açık makinede iki hücreyi yan yana koşturur, indirir, karşılaştırır, kararı yazar
  python tools/kart_denetimi.py karar h100         yalnız karşılaştırma ve karar (kayıtlar bu bilgisayardaysa)
  → results/dev/k10_gpu_check_<kart>/karar.json ve karar.md      (çıkış kodu: geçtiyse 0, geçmediyse 1)
"""
from __future__ import annotations

import datetime as dt
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analysis"))
from gorsel_notu import plain  # noqa: E402

BASE = "results/dev/k9_rule_language"  # A100'deki kayıtlar
SOURCE_LOG = "results/kosu_makine13_2026-12-27.log"  # o kayıtları üreten komutların yazılı olduğu makine günlüğü
CELLS = (("Qwen/Qwen3-0.6B-Base", "en_number"), ("ai-forever/mGPT", "en_number"))
LIMIT = 2.3  # puan: geliştirme kümesinin tohum tavanı (docs/research/K7_dose_response.md bölüm 8, "Donanım denetimi")
SEEDS = ["0", "1", "2"]
RAW = {"base": "özgün model", "lora": "tek adımlık ön izleme", "path": "düzeltmenin yolu (kısa prova dahil)", "ray": "gradyan ışını"}  # ham puan dizilerinin adları


def out_dir(card: str) -> str:
    """Kartın denetim klasörü."""
    if not re.fullmatch(r"[a-z0-9_]+", card):
        raise SystemExit("kart adı küçük harf, rakam ve alt çizgiden oluşmalı (ör. h100, g4, a100_80gb)")
    return f"results/dev/k10_gpu_check_{card}"


def commands(card: str, log_text: str | None = None) -> list[str]:
    """İki hücrenin özgün komutları (makine günlüğünden, harfi harfine); yalnız çıktı klasörü yeni kartın klasörü olur."""
    text = (ROOT / SOURCE_LOG).read_text(encoding="utf-8", errors="ignore") if log_text is None else log_text
    # Existing machine logs keep the output paths used during the original runs.
    text = text.replace("--out results/dev/k9_kural_dil ", f"--out {BASE} ")
    out = []
    for model, task in CELLS:
        hits = [x[4:].strip() for x in text.splitlines() if x.startswith(">>> ") and f"--out {BASE} " in x and f"--model {model} " in x and f"--task {task} " in x]
        if len(set(hits)) != 1:
            raise SystemExit(f"özgün komut makine günlüğünde tek değil ({len(set(hits))} eşleşme): {model} · {task}")
        out.append(hits[0].replace(f"--out {BASE} ", f"--out {out_dir(card)} "))
    return out


def stem(model: str, task: str) -> str:
    """Bir hücrenin dosya adı."""
    return f"{model.split('/')[-1]}_{task}_ters"


def validity(base: Path, new: Path) -> list[dict]:
    """Karşılaştırma geçerli mi: iki hücre de var, üçer tohum, aynı kod özeti, 32 bit, belirli kip? Satırlar: {olcut, tamam, ayrinti}."""
    rows = []
    for model, task in CELLS:
        name = stem(model, task)
        a, b = base / f"{name}.json", new / f"{name}.json"
        if not a.is_file() or not b.is_file() or not b.with_suffix(".npz").is_file():
            rows.append({"olcut": f"{name}: iki kartta da kayıt var", "tamam": False, "ayrinti": f"A100: {a.is_file()}; yeni kart: {b.is_file()}"})
            continue
        ra, rb = json.loads(a.read_text(encoding="utf-8")), json.loads(b.read_text(encoding="utf-8"))
        ma, mb = ra.get("manifest") or {}, rb.get("manifest") or {}
        seeds = sorted(rb["seeds"]) if isinstance(rb.get("seeds"), dict) else []
        ok = (seeds == SEEDS and mb.get("code_sha256") == ma.get("code_sha256") and str(mb.get("precision")) == str(ma.get("precision")) == "32"
              and mb.get("deterministic") is True and str(mb.get("data_seed")) == str(ma.get("data_seed")) and bool(rb.get("finished_utc")))
        rows.append({"olcut": f"{name}: aynı koşullarla ve eksiksiz koştu", "tamam": ok,
                     "ayrinti": f"tohumlar {seeds}; kod özeti {mb.get('code_sha256')} (A100: {ma.get('code_sha256')}); duyarlık {mb.get('precision')}; belirli kip {mb.get('deterministic')}; "
                                f"kelime tohumu {mb.get('data_seed')}; kart {mb.get('device')} (A100 kaydında: {ma.get('device')})"})
    return rows


def decide(labels: dict, forecasts: dict, limit: float = LIMIT) -> list[dict]:
    """Önceden yazılmış kuralın 2., 3. ve 4. koşulları; her biri iki hücrede birden. ``labels``: tarif_etiket.json; ``forecasts``: tarif_ongoru.json."""
    f = lambda v: f"{v:.2f}".replace(".", ",")  # noqa: E731
    cells = labels.get("cells") or {}
    want = len(CELLS)
    rows = [{"olcut": "2. örüntü (a, b, c′) iki hücrede de yineleniyor", "tamam": len(cells) == want and all(c.get("pattern_holds") is True for c in cells.values()),
             "ayrinti": "; ".join(f"{k}: {'evet' if c.get('pattern_holds') else 'HAYIR'} {c.get('pattern')}" for k, c in cells.items()) or "hücre yok"}]
    gaps = {k: (c.get("mean_abs_diff_peak"), c.get("mean_abs_diff_end")) for k, c in cells.items()}
    rows.append({"olcut": f"3. üye grupların iki kart arasındaki ortalama mutlak farkı en kötü anda ve sonda en çok {f(limit)} puan",
                 "tamam": len(cells) == want and all(p is not None and e is not None and p <= limit and e <= limit for p, e in gaps.values()),
                 "ayrinti": "; ".join(f"{k}: en kötü an {f(p)}, son {f(e)}" if p is not None and e is not None else f"{k}: hesaplanamadı" for k, (p, e) in gaps.items()) or "hücre yok"})
    diffs = {f"{src} · {k}": v.get("mae") for src, per in forecasts.items() for k, v in per.items()}
    rows.append({"olcut": f"4. öngörü hatası iki kart arasında {f(limit)} puandan az ayrışıyor",
                 "tamam": bool(diffs) and all(m and len(m) == 2 and None not in m and abs(m[0] - m[1]) < limit for m in diffs.values())
                          and all(len(per) == want for per in forecasts.values()),
                 "ayrinti": "; ".join(f"{k}: {f(m[0])} / {f(m[1])}" if m and len(m) == 2 and None not in m else f"{k}: hesaplanamadı" for k, m in diffs.items()) or "öngörü yok"})
    return rows


def markdown(rec: dict) -> str:
    L = [f"# Kart denetimi: ön kayıttaki A100 (40 GB) ile {', '.join(rec['kartlar']) or rec['kart']}", "",
         "Betik: `tools/kart_denetimi.py`. Denetim asıl deneyden önce, geliştirme hücreleriyle yapıldı. Uygulanan kural, `preregistration/sapmalar.md` içindeki \"Koşullu plan\" bölümünde, "
         "sonuç görülmeden yazılmıştı. Asıl deneyin modellerine ve kör sınama kelimelerine dokunulmadı.", "",
         f"- An (UTC): {rec['an_utc']} · yeni kartın kayıtlardaki adı: {', '.join(rec['kartlar']) or '–'} · A100 kayıtları: `{rec['taban']}` · yeni kayıtlar: `{rec['klasor']}`",
         f"- **Karar: {'GEÇTİ: bu iki hücrede kartın türü sonucu tohum farkından fazla oynatmadı; asıl deney bu kartta koşulabilir (sapma koşudan önce yazılarak).' if rec['gecti'] else 'GEÇMEDİ: asıl deney bu kartta koşulmaz.'}**", "",
         "## Karşılaştırma geçerli mi?", "", "| Ölçüt | Sonuç | Ayrıntı |", "|---|---|---|"]
    L += [f"| {r['olcut']} | {'evet' if r['tamam'] else '**HAYIR**'} | {plain(r['ayrinti'])} |" for r in rec["gecerlilik"]]
    L += ["", "## Önceden yazılmış kuralın koşulları", "", "| Koşul | Sağlandı mı | Sayılar (A100 / yeni kart ya da fark) |", "|---|---|---|"]
    L += [f"| {r['olcut']} | {'evet' if r['tamam'] else '**HAYIR**'} | {plain(r['ayrinti'])} |" for r in rec["kosullar"]]
    L += ["", "## 1. Ham puanların en büyük farkı (eşik yok; bilgi içindir)", ""]
    num = lambda v: f"{v:g}".replace(".", ",") if isinstance(v, (int, float)) else "–"  # noqa: E731
    L += [f"- {RAW.get(k, k)}: {f'{v.get('numbers') or 0:,}'.replace(',', '.')} sayı, en büyük mutlak fark {num(v.get('max_abs_diff'))}" for k, v in (rec.get("ham") or {}).items()] or ["- hesaplanmadı"]
    L += ["", "**Sınırlılık.** Denetim iki hücre, iki model ailesi ve geliştirme kelimeleriyle yapıldı; yeni kartın asıl deneyin modellerindeki etkisini doğrudan ölçmez. Ayrıntılı tablolar aynı "
          "klasördeki `tarif_karsilastirma.md` dosyasındadır."]
    return "\n".join(L) + "\n"


def judge(card: str, root: Path = ROOT, run=subprocess.run) -> dict:
    """Karşılaştırma betiklerini çalıştırır (kilitli ``analysis/doz.py karsilastir`` ve ``analysis/esdeger.py npz``), kuralı uygular, kaydı yazar."""
    base, new = root / BASE, root / out_dir(card)
    valid = validity(base, new)
    labels, forecasts, raw = {}, {}, {}
    if all(r["tamam"] for r in valid):
        py = sys.executable
        for cmd in ([py, str(ROOT / "analysis" / "doz.py"), "karsilastir", str(base), str(new)],
                    [py, str(ROOT / "analysis" / "esdeger.py"), "npz", str(base), str(new), str(new / "_esdeger_a100_yeni_kart.json")]):
            r = run(cmd, cwd=ROOT, capture_output=True, text=True)
            if r.returncode:
                raise SystemExit(f"karşılaştırma betiği durdu: {' '.join(cmd[1:3])}\n{(r.stdout + r.stderr).strip()[-600:]}")
        labels = json.loads((new / "tarif_etiket.json").read_text(encoding="utf-8"))
        forecasts = json.loads((new / "tarif_ongoru.json").read_text(encoding="utf-8"))
        raw = json.loads((new / "_esdeger_a100_yeni_kart.json").read_text(encoding="utf-8")).get("summary") or {}
    rules = decide(labels, forecasts) if labels else [{"olcut": "2.–4. koşullar", "tamam": False, "ayrinti": "karşılaştırma geçerli değil; hesaplanmadı"}]
    cards = sorted({str((json.loads(p.read_text(encoding="utf-8")).get("manifest") or {}).get("device")) for p in new.glob("*_ters.json")}) if new.is_dir() else []
    rec = {"ne": "kart denetimi (geliştirme hücreleri; deney değil)", "kart": card, "an_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "taban": BASE, "klasor": out_dir(card),
           "kartlar": cards, "esik_puan": LIMIT, "gecerlilik": valid, "kosullar": rules, "ham": raw, "gecti": all(r["tamam"] for r in valid) and all(r["tamam"] for r in rules)}
    new.mkdir(parents=True, exist_ok=True)
    (new / "karar.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    (new / "karar.md").write_text(markdown(rec), encoding="utf-8")
    return rec


def load(name: str):
    """Bir betiği modül olarak yükler."""
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2 or args[0] not in ("komutlar", "kos", "karar"):
        raise SystemExit(__doc__)
    card = args[1]
    cmds = commands(card)
    if args[0] == "komutlar":
        print("\n".join(cmds))
        return 0
    if args[0] == "kos":
        cb, rk = load("colab"), load("resmi_kosu")
        done = rk.idle_count(cb)
        print(f"makinenin kartı: {cb.gpu_name()}; önceden biten komut: {done}", flush=True)
        cb.run_blocks(cmds, f"{len(cmds)}:{len(cmds)}", done, 120)
    rec = judge(card)
    print(f"{'GEÇTİ' if rec['gecti'] else 'GEÇMEDİ'}: {out_dir(card)}/karar.md")
    for r in rec["gecerlilik"] + rec["kosullar"]:
        print(f"  {'✓' if r['tamam'] else '✗'} {r['olcut']} ({r['ayrinti'][:300]})")
    return 0 if rec["gecti"] else 1


if __name__ == "__main__":
    sys.exit(main())
