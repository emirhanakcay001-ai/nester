"""Kapsam tablosu: hangi model hangi görevi ölçebiliyor, o kuralı biliyor mu ve deney o hücrede koştu mu?

Her model × görev çifti şu durumlardan birindedir:
  kurulamaz  – dokunulan biçim tek belirteç değil, kardeş biçim yok ya da dengeli ve temiz bölünen kelime kümesi çıkmıyor
               (yalnız belirteçleyiciye bakılır; ağırlık gerekmez)
  taranmadı  – görev kuruluyor ama özgün model henüz ölçülmedi
  ölçülemedi – puanlarda sayı olmayan değer (NaN) çıktı; 16 bitte taşma olur, 32 bitte yeniden taranmalı
  bilmiyor   – özgün modelin dokunulan biçimdeki J'si eşiğin altında: yayılacak bir kural yok
  tek biçim  – dokunulan biçimde J eşiğin üstünde ama hiçbir kardeşte değil: kural yok, tek bir alışkanlık var; yayılma ölçülemez
  biliyor    – dokunulan biçimde ve en az bir kardeşte J eşiğin üstünde: deneyin koşması gereken hücre
               ("tam", "yarım" ya da "koşmadı" diye işaretlenir)
J değerleri koşucunun yazdığı ``_session.json`` dosyalarından okunur; elle girilmez. Eşik bir geliştirme kabulüdür (olağan 0,5).

Kullanım:
  python analysis/kapsam.py kur --models A,B,… --out results/dev/k5_coverage           yalnız belirteçleyici; ağırlık indirmez
  python analysis/kapsam.py tablo results/dev/k5_coverage --roots KÖK1,KÖK2 [--tarama KÖK] [--esik 0.5]
  python analysis/kapsam.py komut results/dev/k5_coverage --roots KÖK1,KÖK2 [--tarama KÖK]   eksik tarama komutlarını yazar
  python analysis/kapsam.py harita-komut results/dev/k5_coverage --roots … --tarama … [--yarim MODEL]   harita deneyinin tam matrisinin komutları
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

TASKS = ("en_number", "tr_harmony", "hu_harmony", "fi_harmony", "es_gender", "es_number", "en_sentiment")
SHORT = {"en_number": "İngilizce", "tr_harmony": "Türkçe", "hu_harmony": "Macarca", "fi_harmony": "Fince", "es_gender": "İspanyolca", "es_number": "İspanyolca (sayı)", "en_sentiment": "Ürün yorumu"}


def buildable(key: str, enc) -> dict:
    """Görev bu belirteçleyicide kurulabiliyor mu? Koşucunun kullandığı ``load_task`` ile aynı yol; fazladan: en az bir kardeş biçim."""
    from nester.bench.tasks import load_task

    try:
        t = load_task(key, enc=enc)
    except ValueError as e:
        return {"ok": False, "reason": str(e)[:160]}
    names = [f.name for f in t.forms]
    if not names or (key == "en_sentiment" and names[0] != "good"):
        return {"ok": False, "reason": "dokunulan biçim bu belirteçleyicide tek belirteç değil"}
    if len(names) < 2:
        return {"ok": False, "reason": "kardeş biçim yok: yayılma ölçülemez", "forms": names}
    return {"ok": True, "forms": names}


def collect(roots: list[Path], suite: str = "core", seeds: int = 5) -> dict[str, dict]:
    """"model/görev" → ölçülen taban değerleri ve işlerin tamlığı. Aynı hücre birden çok kökte varsa işi en çok olan alınır."""
    from analysis.eksik import expected  # torch ister; yalnız burada gerekir

    out: dict[str, dict] = {}
    union: dict[str, set[str]] = {}  # aynı hücrenin işleri iki kökte olabilir (kod özeti değişince eksik tohumlar yeni kökte koşar)
    where: dict[str, list[str]] = {}
    for root in roots:
        for sess in sorted(root.glob("*/*/_session.json")):
            d = sess.parent
            s = json.loads(sess.read_text())
            names = [f["name"] for f in s["forms"]]
            exp = expected(names, suite, list(range(seeds)))
            have = [n for n in exp if (d / f"{n}.json").exists()]
            j = [s["base_j"][n] for n in names]
            bad = any(v is None or v != v for v in s.get("base_sep", {}).values())  # NaN: eşik hesaplanamaz, J yanlışlıkla 0 görünür
            rec = {"root": str(root), "forms": names, "j": j, "j_touched": j[0], "j_min": min(j), "accuracy_touched": s["accuracy"][names[0]], "jobs": len(have), "expected": len(exp),
                   "code": s["key"].get("code"), "precision": s["key"].get("precision"), "nan": bad}
            k = f"{d.parent.name}/{d.name}"
            if have and not bad:
                union.setdefault(k, set()).update(have)
                where.setdefault(k, []).append(str(root))
            if k not in out or (out[k]["nan"] and not bad) or (rec["jobs"] > out[k]["jobs"] and not bad):
                out[k] = rec
    for k, names in union.items():
        out[k] |= {"jobs": len(names), "roots": where[k]}
    return out


def status(build: dict | None, cell: dict | None, threshold: float) -> str:
    """Bir model–kural gözünün durumu: biliyor, tek biçim, bilmiyor, taranmadı ya da kurulamaz."""
    if cell is None:
        if build is None:
            return "bilinmiyor"
        return "taranmadı" if build["ok"] else "kurulamaz"
    if cell.get("nan"):
        return "ölçülemedi"
    if cell["j_touched"] < threshold:
        return "bilmiyor"
    return "biliyor" if any(v >= threshold for v in cell["j"][1:]) else "tek biçim"


def table(build: dict[str, dict[str, dict]], run: dict[str, dict], screen: dict[str, dict], threshold: float = 0.5) -> dict:
    """Model → görev → {durum, J, koşu}. ``run``: deney kökleri; ``screen``: yalnız özgün modelin ölçüldüğü tarama kökü."""
    out: dict[str, dict] = {}
    for model, tasks in build.items():
        name = model.split("/")[-1]
        row = {}
        for key in TASKS:
            b = tasks.get(key)
            cell = run.get(f"{name}/{key}") or screen.get(f"{name}/{key}")
            st = status(b, cell, threshold)
            rec: dict = {"status": st}
            if b is not None and not b["ok"]:
                rec["reason"] = b["reason"]
            if cell is not None:
                rec |= {"j_touched": round(cell["j_touched"], 3), "j_min": round(cell["j_min"], 3), "n_forms": len(cell["forms"]), "n_known": sum(v >= threshold for v in cell["j"])}
            r = run.get(f"{name}/{key}")
            if st == "biliyor":
                rec["run"] = "koşmadı" if r is None or r["jobs"] == 0 else ("tam" if r["jobs"] >= r["expected"] else f"yarım {r['jobs']}/{r['expected']}")
                if r is not None and r["jobs"]:
                    rec |= {"root": r["root"], "code": r["code"], "n_roots": len(r.get("roots", [r["root"]]))}
            row[key] = rec
        out[model] = row
    return out


def measured(tab: dict) -> list[str]:
    """Tabloda bulunan görevler, ``TASKS`` sırasıyla (eski bir tabloda sonradan eklenen kural yoktur)."""
    return [k for k in TASKS if all(k in row for row in tab.values())]


def markdown(tab: dict, threshold: float) -> str:
    def cell(r: dict) -> str:
        j = f" (J {r['j_touched']:+.2f})".replace(".", ",") if "j_touched" in r else ""
        if r["status"] == "biliyor":
            return f"**{r['run']}**{j}" + (" · iki kök" if r.get("n_roots", 1) > 1 else "")
        return f"{r['status']}{j}"

    tasks = measured(tab)
    lines = ["# Kapsam: hangi model hangi kuralı biliyor?", "", "Betik: `analysis/kapsam.py`. Gözelerde kuralın özgün modeldeki durumu ve dokunulacak biçimin J değeri yazılıdır; kalın yazı, sınama takımındaki koşunun durumudur.", "",
             f"| Model | {' | '.join(SHORT[k] for k in tasks)} |", "|---|" + "---|" * len(tasks)]
    lines += [f"| {m.split('/')[-1]} | " + " | ".join(cell(row[k]) for k in tasks) + " |" for m, row in tab.items()]
    n = {s: sum(r["status"] == s for row in tab.values() for r in row.values()) for s in ("biliyor", "tek biçim", "bilmiyor", "kurulamaz", "taranmadı", "ölçülemedi")}
    done = sum(r.get("run") == "tam" for row in tab.values() for r in row.values())
    lines += ["", f"- Eşik: dokunulan biçimde ve en az bir kardeşte J ≥ {f'{threshold:.2f}'.replace('.', ',')}.",
              "- \"iki kök\": hücrenin tohumları iki sonuç klasörüne dağılmıştır; birlikte raporlamak için `python -m nester.bench.report KÖK1 --ek KÖK2`.",
              f"- Biliyor: {n['biliyor']} hücre (tam koşan {done}) · tek biçim: {n['tek biçim']} · bilmiyor: {n['bilmiyor']} · kurulamaz: {n['kurulamaz']} · taranmadı: {n['taranmadı']} · ölçülemedi: {n['ölçülemedi']}."]
    return "\n".join(lines) + "\n"


def screening_commands(tab: dict, out: str) -> list[str]:
    """Kuruluyor ama hiç ölçülmemiş çiftler için: özgün modeli ölçen (eğitim yapmayan) koşucu komutları, model başına bir tane."""
    cmds = []
    for model, row in tab.items():
        keys = [k for k in TASKS if row[k]["status"] == "taranmadı"]
        if keys:
            cmds.append(f"python -m nester.bench.run --models {model} --tasks {','.join(keys)} --editors none --seeds 0 --out {out}")
        keys = [k for k in TASKS if row[k]["status"] == "ölçülemedi"]
        if keys:  # 16 bitte taşan hücreler 32 bitte, ayrı klasörde (koşu anahtarı farklıdır)
            cmds.append(f"python -m nester.bench.run --models {model} --tasks {','.join(keys)} --editors none --seeds 0 --full-precision --out {out}32")
    return cmds


def harita_commands(tab: dict, out: str, half: tuple[str, ...] = (), seeds: str = "0-2") -> list[str]:
    """Harita deneyinin tam matrisi: modelin bildiği her kural bir kez düzeltilir, bildiği diğer kurallar panel olur (ürün yorumu hariç)."""
    cmds = []
    for model, row in tab.items():
        known = [k for k in TASKS if k != "en_sentiment" and row[k]["status"] == "biliyor"]
        for k in known:
            others = ",".join(x for x in known if x != k)
            cmds.append(f"python experiments/k3_harita.py --model {model} --task {k} --seeds {seeds} --out {out}" + (f" --panel-tasks {others}" if others else "") + (" --half" if model in half else ""))
    return cmds


def harita_coverage(tab: dict, folder: Path) -> str:
    """Harita matrisinin durumu: modelin bildiği her kural için ters yöndeki hücrenin tohum sayısı ve bakılan başka kurallar."""
    tasks = [k for k in measured(tab) if k != "en_sentiment"]
    lines = ["## Harita matrisi (her bilinen kural bir kez düzeltilir; hücre: tohum sayısı · bakılan başka kural sayısı)", "",
             f"| Model | {' | '.join(SHORT[k] for k in tasks)} |", "|---|" + "---|" * len(tasks)]
    done = total = 0
    for model, row in tab.items():
        cells = []
        for k in tasks:
            if row[k]["status"] != "biliyor":
                cells.append("·")
                continue
            total += 1
            f = folder / f"{model.split('/')[-1]}_{k}_ters.json"
            if not f.exists():
                cells.append("**koşmadı**")
                continue
            rec = json.loads(f.read_text())
            done += 1
            cells.append(f"{len(rec['seeds'])} tohum · {sum(n.startswith('dil:') for n in rec['panels'])} kural")
        lines.append(f"| {model.split('/')[-1]} | " + " | ".join(cells) + " |")
    return "\n".join(lines + ["", f"Koşan hücre: {done} / {total}. '·': model o kuralı bilmiyor ya da görev kurulamıyor."]) + "\n"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    k = sub.add_parser("kur")
    k.add_argument("--models", required=True)
    k.add_argument("--out", type=Path, required=True)
    for name in ("tablo", "komut", "harita-komut"):
        t = sub.add_parser(name)
        t.add_argument("dir", type=Path)
        t.add_argument("--roots", default="results/bench-dev")
        t.add_argument("--tarama", default="")
        t.add_argument("--esik", type=float, default=0.5)
        t.add_argument("--out", default="results/dev/k5_map", help="harita-komut: sonuç klasörü")
        t.add_argument("--yarim", default="", help="harita-komut: 16 bitte koşacak modeller, virgülle")
        t.add_argument("--harita", default="", help="tablo: harita kayıtlarının klasörü; verilirse matrisin durumu da yazılır")
    a = ap.parse_args(argv)
    if a.cmd == "kur":
        from transformers import AutoTokenizer

        a.out.mkdir(parents=True, exist_ok=True)
        path = a.out / "kurulabilir.json"
        res = json.loads(path.read_text()) if path.exists() else {}
        for model in a.models.split(","):
            try:
                tok = AutoTokenizer.from_pretrained(model)
            except (OSError, ValueError) as e:
                print(f"{model}: belirteçleyici açılamadı: {str(e)[:120]}", flush=True)
                continue
            enc = lambda s, tok=tok: tok(s, add_special_tokens=False).input_ids
            res[model] = {key: buildable(key, enc) for key in TASKS}
            print(model, {key: (len(r["forms"]) if r["ok"] else "–") for key, r in res[model].items()}, flush=True)
            path.write_text(json.dumps(res, ensure_ascii=False, indent=1))
        return
    build = json.loads((a.dir / "kurulabilir.json").read_text())
    run = collect([Path(r) for r in a.roots.split(",") if r])
    screen = collect([Path(r) for r in a.tarama.split(",") if r]) if a.tarama else {}
    tab = table(build, run, screen, a.esik)
    if a.cmd == "harita-komut":
        print("\n".join(harita_commands(tab, a.out, tuple(x for x in a.yarim.split(",") if x))))
        return
    if a.cmd == "komut":
        print("\n".join(screening_commands(tab, a.tarama.split(",")[0] if a.tarama else str(a.dir / "scan"))))
        return
    (a.dir / "kapsam.json").write_text(json.dumps({"threshold": a.esik, "roots": a.roots.split(","), "screening": a.tarama, "table": tab}, ensure_ascii=False, indent=1))
    md = markdown(tab, a.esik) + ("\n" + harita_coverage(tab, Path(a.harita)) if a.harita else "")
    (a.dir / "kapsam.md").write_text(md)
    print(md)


if __name__ == "__main__":
    main()
