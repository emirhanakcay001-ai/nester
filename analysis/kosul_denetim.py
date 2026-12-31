"""Doğrulayıcı koşunun kayıtları ön kayıtta yazılı koşullarla mı üretildi? Sonuçlara bakmaz; yalnız kayıtların bildirimlerini okur.

Ön kayıt koşunun koşullarını yazar: modellerin yayımlanmış sürümü, ekran kartı, duyarlık, belirli kip, kilitli kod, kilitten sonraki bir sürüm ve
kuradan türetilen kelime tohumu. Bu betik ``<kök>`` altındaki her kaydın bildirimini o koşullarla karşılaştırır ve sonucu ``<kök>/kosul_denetim.json`` ile
``<kök>/kosul_denetim.md`` dosyalarına yazar. Fark varsa çıkış kodu 1'dir: fark silinmez ve düzeltilmez, ``preregistration/sapmalar.md`` dosyasına yazılır.
Planlanıp da henüz kaydı olmayan model fark sayılmaz; adıyla yazılır. Kilitli kodun özeti ve kilitten sonraki sürümler kilit kaydından okunur
(``preregistration/kilit_kaydi.json``); kayıt yoksa sürüm geçmişine ve bugünkü koda bakılır.

Ekran kartı koşudan ÖNCE sapma olarak bildirildiyse (``preregistration/sapmalar.md`` içinde ``**Donanım (sapma N):** Colab H100 (80 GB)`` satırı), kayıtlar
bildirilen karta göre denetlenir ve sayfa bunun ön kayıttan bir sapma olduğunu başta söyler; bildirilen karttan da ayrılan kayıt yine farktır
(ör. koşunun bir kısmı başka kartta).

  python analysis/kosul_denetim.py results/bench-confirm
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "analysis"), str(ROOT / "tools")]
import kilit_kaydi  # noqa: E402
from gorsel_notu import shown  # noqa: E402

NAMES = ("model sürümü", "ekran kartı", "duyarlık", "belirli kip", "kelime tohumu", "kod özeti", "sürüm", "durum")


def revisions(text: str) -> dict[str, str]:
    """Ön kayıttaki model tablosundan {model: sürümün başı}. Satırın ilk ters tırnaklı sözcüğü model, sonuncusu sürümdür."""
    out = {}
    for line in text.splitlines():
        ticks = re.findall(r"`([^`]+)`", line)
        if line.startswith("|") and len(ticks) >= 2 and "/" in ticks[0] and re.fullmatch(r"[0-9a-f]{7,40}", ticks[-1]):
            out[ticks[0]] = ticks[-1]
    return out


def card(text: str) -> str:
    """Ön kayıtta yazılı ekran kartı (``**Donanım:** Colab A100 …`` cümlesinden)."""
    m = re.search(r"\*\*Donanım:\*\*\s*Colab\s+([A-Za-z0-9]+)", text)
    if not m:
        raise SystemExit("ön kayıtta donanım cümlesi bulunamadı (**Donanım:** Colab …)")
    return m.group(1)


def card_memory(text: str) -> str:
    """Ön kayıtta kartın yanında yazılı bellek (``Colab A100 (40 GB)`` → ``40GB``); yazmıyorsa boş dizgi (o zaman belleğe bakılmaz)."""
    m = re.search(r"\*\*Donanım:\*\*\s*Colab\s+[A-Za-z0-9]+\s*\((\d+)\s*GB\)", text)
    return f"{m.group(1)}GB" if m else ""


def declared_card(text: str) -> dict | None:
    """Sapma kaydında koşudan önce bildirilen kart: ``**Donanım (sapma 1):** Colab H100 (80 GB)`` → {sapma, kart, bellek}; yoksa None. Birden çoksa sonuncusu."""
    hits = re.findall(r"\*\*Donanım \(sapma (\d+)\):\*\*\s*Colab\s+([A-Za-z0-9]+)(?:\s*\((\d+)\s*GB\))?", text)
    if not hits:
        return None
    n, name, mem = hits[-1]
    return {"sapma": n, "kart": name, "bellek": f"{mem}GB" if mem else ""}


def fits(dev: object, name: str, mem: str = "") -> bool:
    """Kaydın yazdığı kart adı istenen kartı (ve yazılıysa belleğini) taşıyor mu? ``NVIDIA A100-SXM4-40GB`` ↔ (``A100``, ``40GB``)."""
    d = re.sub(r"[\s-]", "", str(dev or "")).upper()
    return bool(d) and d != "NONE" and name.upper() in d and (not mem or mem.upper() in d)


def records(root: Path) -> list[dict]:
    """Bildirimi olan bütün kayıtlar: doz hücreleri (``<hücre>.json``) ve sınama takımının oturum kayıtları (``_session.json``)."""
    out = []
    for p in sorted(root.rglob("*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            continue
        m = d.get("manifest") if isinstance(d, dict) else None
        if isinstance(m, dict) and m.get("model"):
            out.append({"dosya": str(p.relative_to(root)), "tur": "takim" if p.name == "_session.json" else "doz", "manifest": m,
                        "stages": d.get("stages") or [], "key": d.get("key") or {}, "args": d.get("args") or {}})
    return out


def same(a: object, b: object) -> bool:
    """Kayıtlar değerleri kimi yerde dizgi, kimi yerde sayı ya da mantıksal yazar: dizgi olarak karşılaştır."""
    return str(a) == str(b)


def check(rec: dict, exp: dict, ancestor) -> list[dict]:
    """Bir kaydın ölçüt satırları: {olcut, beklenen, kayittaki, tamam}. ``ancestor(commit)``: koşunun bildirdiği sürüm kilitten sonra mı?"""
    m, st = rec["manifest"], rec["stages"]
    model, rows = m["model"], []

    def row(name: str, want: object, found: list, ok: bool) -> None:
        rows.append({"olcut": name, "beklenen": str(want), "kayittaki": ", ".join(dict.fromkeys(str(x) for x in found)), "tamam": bool(ok)})

    rev, got = exp["surum"].get(model), m.get("model_revision")
    row("model sürümü", rev or "ön kayıtta bu model yok", [got], bool(rev) and bool(got) and str(got).startswith(rev))
    devs = [m.get("device")] + [s.get("device") for s in st]
    reg, dec = f"{exp['kart']} {exp.get('bellek', '')}".strip(), exp.get("sapma_kart")
    if dec:  # koşudan önce bildirilmiş kart sapması: kayıtlar bildirilen kartta olmalı (bir kısmı başka kartta koştuysa o da farktır)
        row("ekran kartı", f"{reg} (ön kayıt); sapma {dec['sapma']} ile bildirilen: {dec['kart']} {dec['bellek']}".strip(), devs, all(fits(d, dec["kart"], dec["bellek"]) for d in devs))
        rows[-1]["sapma"] = dec["sapma"] if rows[-1]["tamam"] else None
    else:
        row("ekran kartı", reg, devs, all(fits(d, exp["kart"], exp.get("bellek", "")) for d in devs))
    want = "16" if rec["tur"] == "doz" and model in exp["yarim"] else str(exp["duyarlik"])
    row("duyarlık", want, [m.get("precision")], same(m.get("precision"), want))
    dets = [m.get("deterministic")] + [s.get("deterministic") for s in st] + ([rec["key"].get("deterministic", False)] if rec["tur"] == "takim" else [])
    row("belirli kip", exp["belirli"], dets, all(same(d, exp["belirli"]) for d in dets))
    seed = m.get("data_seed") if rec["tur"] == "doz" else rec["args"].get("data_seed")
    row("kelime tohumu", exp["tohum"], [seed], same(seed, exp["tohum"]))
    codes = [m.get("code_sha256")] + [s.get("code_sha256") for s in st]
    row("kod özeti", exp["kod"], codes, all(same(c, exp["kod"]) for c in codes))
    gits = [m.get("git")] + [s.get("git") for s in st]
    row("sürüm", f"{exp['etiket']} kilidinden sonraki bir sürüm", [str(g)[:10] for g in gits], all(g and str(g) != "None" and ancestor(str(g)) for g in gits))
    if rec["tur"] == "takim":
        row("durum", "confirmatory", [rec["key"].get("status")], same(rec["key"].get("status"), "confirmatory"))
    return rows


def audit(root: Path, exp: dict, planned: list[str], ancestor) -> dict:
    """Bütün kayıtların denetimi ve özeti. ``planned``: ön kayıtta koşması planlanan modeller."""
    recs = records(root)
    rows = [{"dosya": r["dosya"], "tur": r["tur"], "model": r["manifest"]["model"], "satirlar": check(r, exp, ancestor)} for r in recs]
    per = {n: [sum(x["tamam"] for r in rows for x in r["satirlar"] if x["olcut"] == n), sum(1 for r in rows for x in r["satirlar"] if x["olcut"] == n)] for n in NAMES}
    diffs = [{"dosya": r["dosya"], **x} for r in rows for x in r["satirlar"] if not x["tamam"]]
    seen = {m: sorted({str(r["manifest"].get("model_revision")) for r in recs if r["manifest"]["model"] == m}) for m in dict.fromkeys(planned)}
    declared = sum(1 for r in rows for x in r["satirlar"] if x.get("sapma"))  # ön kayıttaki kartta değil, önceden bildirilen kartta koşmuş kayıt sayısı
    return {"kok": str(root), "beklenen": exp, "kayit_sayisi": len(rows), "olcutler": per, "farklar": diffs, "bildirilen_sapmayla": declared,
            "modeller": {m: {"beklenen_surum": exp["surum"].get(m), "kayittaki_surumler": v, "kayit": sum(r["model"] == m for r in rows)} for m, v in seen.items()},
            "kaydi_olmayan": [m for m, v in seen.items() if not v], "kayitlar": rows}


def markdown(a: dict) -> str:
    e = a["beklenen"]
    out = ["# Koşul denetimi: kayıtlar ön kayıttaki koşullarla mı üretildi?", "",
           "Betik: `analysis/kosul_denetim.py`. Denetim sonuçlara bakmaz; her kaydın bildirimini ön kayıtta yazılı koşullarla karşılaştırır.", "",
           f"Klasör: `{shown(a['kok'])}` · bildirimi olan kayıt: {a['kayit_sayisi']} · fark: {len(a['farklar'])}", "",
           "| Ölçüt | Ön kayıttaki koşul | Uyan / bakılan kayıt |", "|---|---|---|"]
    size = lambda m: re.sub(r"(\d)GB$", r"\1 GB", m or "")  # noqa: E731
    reg, dec = f"{e['kart']} {size(e.get('bellek'))}".strip(), e.get("sapma_kart")
    want = {"model sürümü": "aşağıdaki tablo", "ekran kartı": reg if not dec else f"{reg}; koşudan önce bildirilen sapma {dec['sapma']}: {dec['kart']} {size(dec['bellek'])}".strip(), "duyarlık": f"{e['duyarlik']} bit" + (f" ({', '.join(e['yarim'])}: 16 bit)" if e["yarim"] else ""),
            "belirli kip": "açık" if e["belirli"] else "kapalı", "kelime tohumu": f"`{e['tohum'][:16]}…` (kura değerinden türetilir)", "kod özeti": f"`{e['kod']}`",
            "sürüm": f"`{e['etiket']}` kilidinden sonraki bir sürüm", "durum": "confirmatory (yalnız sınama takımı)"}
    for n in NAMES:
        ok, n_all = a["olcutler"][n]
        out.append(f"| {n} | {want[n]} | {ok} / {n_all} |")
    if dec:
        out += ["", f"**Sapma {dec['sapma']} (ekran kartı).** Ön kayıtta yazılı kart {reg}. Sapma, koşudan önce `preregistration/sapmalar.md` dosyasına yazıldı ve deney "
                f"{dec['kart']} {size(dec['bellek'])}".strip() + f" kartında koştu. Yukarıdaki \"ekran kartı\" satırı bildirilen karta göre sayılmıştır ({a.get('bildirilen_sapmayla', 0)} kayıt bildirilen kartta); "
                "gerekçesi o dosyadadır."]
    out += ["", "## Model sürümleri", "", "| Model | Ön kayıttaki sürüm | Kayıtlardaki sürüm | Kayıt |", "|---|---|---|---|"]
    for m, v in a["modeller"].items():
        out.append(f"| `{m}` | `{v['beklenen_surum']}` | {', '.join(f'`{x}`' for x in v['kayittaki_surumler']) or 'kayıt yok'} | {v['kayit']} |")
    if a["kaydi_olmayan"]:
        out += ["", "Planlanıp da bu klasörde henüz kaydı olmayan modeller: " + ", ".join(f"`{m}`" for m in a["kaydi_olmayan"]) + ". Bu bir fark değildir; koşmadıysa nedeni `_kosamadi.json` ya da `preregistration/sapmalar.md` içindedir."]
    out += ["", "## Farklar", ""]
    if a["farklar"]:
        out += ["Aşağıdaki kayıtlar ön kayıttaki koşuldan ayrılıyor. Silinmez ve düzeltilmez; `preregistration/sapmalar.md` dosyasına yazılır.", "",
                "| Kayıt | Ölçüt | Beklenen | Kayıttaki |", "|---|---|---|---|"]
        out += [f"| `{d['dosya']}` | {d['olcut']} | {d['beklenen']} | {d['kayittaki']} |" for d in a["farklar"]]
    else:
        out.append("Fark yok: denetlenen bütün kayıtlar ön kayıttaki koşullarla üretilmiştir." if a["kayit_sayisi"] else "Denetlenecek kayıt yok.")
    return "\n".join(out) + "\n"


def expected() -> tuple[dict, list[str]]:
    """Beklenen koşullar: ön kayıt metni, ayar dosyası ve kilit kaydı (kelime tohumu ve kilitli kodun özeti; kayıt yoksa resmî araç ve bugünkü kod)."""
    spec = importlib.util.spec_from_file_location("resmi_deney", ROOT / "tools" / "resmi_deney.py")
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    sys.path.insert(0, str(ROOT))
    from nester.manifest import code_hash

    cfg, rec = tomllib.loads(tool.CFG.read_text(encoding="utf-8")), kilit_kaydi.read()
    text = (ROOT / cfg["karar"]["hipotez_dosyasi"]).read_text(encoding="utf-8")
    planned = [x["model"] for x in tool.cells(cfg, "doz")] + list(cfg["deney"]["modeller"])
    dev = ROOT / "preregistration" / "sapmalar.md"
    exp = {"surum": revisions(text), "kart": card(text), "bellek": card_memory(text), "sapma_kart": declared_card(dev.read_text(encoding="utf-8")) if dev.is_file() else None, "duyarlik": int(cfg["deney"].get("duyarlik", 32)), "yarim": list(cfg.get("doz", {}).get("yarim", [])),
           "belirli": bool(cfg["deney"].get("belirli")), "tohum": rec["kura"]["kelime_tohumu"] if rec else tool.seed_of(cfg)[1], "kod": rec["kod_ozeti"] if rec else code_hash(), "etiket": tool.TAG}
    return exp, planned


def after_lock(tag: str):
    """``commit`` kilitten sonraki bir sürüm mü (ya da kilidin kendisi mi)? Kilit kaydındaki listeye, kayıt yoksa sürüm geçmişine bakar; bilinmeyen sürüm için hayır."""
    rec = kilit_kaydi.read()
    if rec:
        return kilit_kaydi.later(rec)
    return lambda commit: subprocess.run(["git", "merge-base", "--is-ancestor", tag, commit], cwd=ROOT, capture_output=True).returncode == 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("root", type=Path)
    a = ap.parse_args(argv)
    exp, planned = expected()
    out = audit(a.root, exp, planned, after_lock(exp["etiket"]))
    out["an_utc"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    (a.root / "kosul_denetim.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (a.root / "kosul_denetim.md").write_text(markdown(out), encoding="utf-8")
    print(f"{out['kayit_sayisi']} kayıt; fark: {len(out['farklar'])}" + ("" if not out["kaydi_olmayan"] else f"; kaydı olmayan model: {', '.join(out['kaydi_olmayan'])}")
          + ("" if not exp.get("sapma_kart") else f"; önceden bildirilen kart sapmasıyla ({exp['sapma_kart']['kart']}) uyumlu kayıt: {out['bildirilen_sapmayla']}"))
    for d in out["farklar"][:20]:
        print(f"  FARK {d['dosya']}: {d['olcut']}: beklenen {d['beklenen']}, kayıttaki {d['kayittaki']}")
    return 1 if out["farklar"] or not out["kayit_sayisi"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
