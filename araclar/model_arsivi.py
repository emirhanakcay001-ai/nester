"""Model arşivi: deneylerde kullanılan modellerin dosyalarını, kullanıldıkları sürümle, proje klasörüne (``modeller/``) alır ve dökümünü yazar.

Sonuç kayıtları hangi modelin hangi sürümüyle koşulduğunu yazar; ancak dosyaların kendisi açık bir model deposunda durur, oradan kaldırılabilir ya da
değişebilir. Bu betik her modelin, kayıtlarda yazılı sürümündeki dosyalarını bu bilgisayara indirir; her dosyanın boyutunu ve SHA-256 özetini
``modeller/envanter.json`` ile ``modeller/ENVANTER.md`` dosyalarına yazar. Model dosyaları onlarca GB tuttuğu için sürüm denetimine alınmaz (``.gitignore``).

Hangi modeller: ``results/`` altındaki kayıtların bildirimlerinde adı geçen her (model, sürüm) çifti ve ön kayıttaki doğrulayıcı deney modelleri.
Hangi dosyalar: modeli yüklemek için gerekenler (ayar, kelime bölücü, ağırlıklar) ve model kartı. Ağırlıkların başka biçimdeki kopyaları
(ONNX, TensorFlow, Flax vb.) alınmaz; ``safetensors`` varsa yalnız o, yoksa ``pytorch_model*.bin`` alınır.

Doğrulayıcı deneyin modelleri deney bitmeden indirilmez: ön kayıt, o modellerin ağırlıklarına koşudan önce dokunulmadığını söyler. Betik,
``results/bench-confirm/karar.md`` oluşmadan onları indirmeyi reddeder.

  python araclar/model_arsivi.py liste              hangi model, hangi sürüm, nerede kullanıldı, bu bilgisayarda var mı (ağ istemez)
  python araclar/model_arsivi.py indir [--yalniz MODEL]   eksik dosyaları indirir (bu bilgisayarın önbelleğinde aynı dosya varsa oradan alır), özetleri yazar;
                                                    dökümde yazılı ama dosyaları burada olmayan modeller de iner (projenin ağırlıksız kopyası)
  python araclar/model_arsivi.py dogrula            modeller/ altındaki her dosyanın özetini dökümle karşılaştırır (değişen ya da eksik dosya varsa çıkış kodu 1)
  python araclar/model_arsivi.py dokum              dökümü bugünkü sonuç kayıtlarıyla yeniler ve sayfasını (ENVANTER.md) yeniden yazar (ağ istemez)

Çevrimdışı kullanım: ``--model modeller/Qwen/Qwen3-0.6B-Base`` gibi klasör yolu verilebilir (kitaplık yerel klasörden yükler).
"""
from __future__ import annotations

import datetime as dt
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = "modeller"
GATE = "results/bench-confirm/karar.md"  # doğrulayıcı deney bitti ve hükümleri yazıldı mı?
CACHE = Path.home() / ".cache" / "huggingface" / "hub"
OTHER_WEIGHTS = (".h5", ".msgpack", ".onnx", ".ot", ".tflite", ".gguf", ".mlmodel", ".pb", ".ckpt", ".tar.gz", ".zip")


def used(root: Path = ROOT) -> dict[str, dict]:
    """Sonuç kayıtlarında geçen modeller: {model: {"surumler": {sürüm: kayıt sayısı}, "klasorler": [...]}}. Sürümü yazılmamış kayıt sayılmaz."""
    out: dict[str, dict] = {}
    for p in sorted((root / "results").rglob("*.json")):
        try:
            d = json.loads(p.read_bytes())
        except (ValueError, OSError):
            continue
        m = (d.get("manifest") or d.get("bildirim")) if isinstance(d, dict) else None  # aracın kayıtlarında bildirimin adı Türkçedir
        if not isinstance(m, dict) or not m.get("model") or not re.fullmatch(r"[0-9a-f]{40}", str(m.get("model_revision") or "")):
            continue
        e = out.setdefault(str(m["model"]), {"surumler": {}, "klasorler": set()})
        e["surumler"][m["model_revision"]] = e["surumler"].get(m["model_revision"], 0) + 1
        rel = p.relative_to(root).parts
        e["klasorler"].add("/".join(rel[:3] if rel[1] == "dev" else rel[:2]))
    return {k: {"surumler": dict(sorted(v["surumler"].items(), key=lambda x: -x[1])), "klasorler": sorted(v["klasorler"])} for k, v in sorted(out.items())}


def planned(root: Path = ROOT) -> dict[str, str]:
    """Ön kayıttaki doğrulayıcı deney modelleri ve sürümlerinin başı ({model: sürüm başı}); ön kayıt yoksa boş."""
    p = root / "resmi" / "on_kayit.md"
    if not p.is_file():
        return {}
    spec = importlib.util.spec_from_file_location("kosul_denetim", ROOT / "analysis" / "kosul_denetim.py")
    kd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(kd)
    return kd.revisions(p.read_text(encoding="utf-8"))


def wanted(files: list[dict]) -> list[dict]:
    """Depodaki dosyalardan arşive alınacaklar. ``files``: {ad, boyut, sha256 (büyük dosyalarda), ...}. Kural modülün başında yazılıdır."""
    top = [f for f in files if "/" not in f["ad"] and not f["ad"].startswith(".") and not f["ad"].lower().endswith(OTHER_WEIGHTS)]
    safe = [f for f in top if f["ad"].endswith(".safetensors")]
    out = []
    for f in top:
        if f["ad"].endswith(".bin"):
            if safe or not f["ad"].startswith("pytorch_model"):  # safetensors varken .bin alınmaz; ağırlık olmayan .bin (eğitim ayarı vb.) hiç alınmaz
                continue
        out.append(f)
    return out


def folder(model: str, revision: str, primary: bool = True) -> str:
    """Modelin proje içindeki klasörü: ``modeller/<kuruluş>/<ad>``; aynı modelin ikinci bir sürümü ``…@<sürümün ilk 10 hanesi>``."""
    return f"{OUT}/{model}" + ("" if primary else f"@{revision[:10]}")


def entries(root: Path = ROOT) -> list[dict]:
    """Arşivlenecek (model, sürüm) çiftleri: kayıtlarda geçenler (her modelin en çok kullanılan sürümü asıl klasörde) ve ön kayıttaki modeller."""
    out = []
    for model, v in used(root).items():
        for i, (rev, n) in enumerate(v["surumler"].items()):
            out.append({"model": model, "surum": rev, "klasor": folder(model, rev, i == 0), "kayit": n, "kullanim": v["klasorler"], "tur": "kayıtlarda"})
    have = {(e["model"], e["surum"][:10]) for e in out}
    for model, rev in planned(root).items():
        if not any(m == model and r.startswith(rev[:10]) for m, r in have):
            out.append({"model": model, "surum": rev, "klasor": folder(model, rev), "kayit": 0, "kullanim": ["results/bench-confirm (planlanan)"], "tur": "doğrulayıcı deney"})
    return out


def held_back(model: str, root: Path = ROOT) -> bool:
    """Doğrulayıcı deneyin modeli mi ve deney henüz bitmedi mi? (bitmeden ağırlıklarına dokunulmaz)"""
    return model in planned(root) and not (root / GATE).is_file()


def sha256(path: Path) -> str:
    """Dosyanın SHA-256 özeti (parça parça okunur)."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()


def seed(dst: Path, digest: str, cache: Path | None = None, model: str = "") -> bool:
    """Aynı dosya bu bilgisayarın önbelleğinde varsa (özeti aynı) oradan alır; disk aynıysa yer tutmayan kopya (APFS) çıkarır. Dönen: alındı mı?"""
    cache = cache or CACHE
    for src in (cache / "blobs" / digest, cache / ("models--" + model.replace("/", "--")) / "blobs" / digest):
        if src.is_file():
            dst.parent.mkdir(parents=True, exist_ok=True)
            if subprocess.run(["cp", "-c", str(src), str(dst)], capture_output=True).returncode != 0:
                shutil.copyfile(src, dst)
            return True
    return False


def remote_files(api, model: str, revision: str) -> tuple[list[dict], dict]:
    """Açık depodaki dosyalar (ad, boyut, büyük dosyalarda SHA-256) ve kart bilgisi (lisans, kapılı mı). Ağ ister; kimlik gönderilmez."""
    info = api.model_info(model, revision=revision, files_metadata=True, token=False)
    files = [{"ad": s.rfilename, "boyut": int(s.size or 0), "sha256": (s.lfs or {}).get("sha256") if getattr(s, "lfs", None) else None} for s in info.siblings]
    card = getattr(info, "card_data", None)
    return files, {"lisans": (card.get("license") if card else None), "kapili": bool(info.gated), "tam_surum": info.sha}


def fetch(entry: dict, api, download, root: Path = ROOT, say=print, recorded: dict | None = None) -> dict:
    """Bir (model, sürüm) çiftinin dosyalarını klasörüne alır ve özetlerini hesaplar. Dönen: döküm kaydı. ``download``: snapshot_download benzeri işlev.

    ``recorded``: bu sürümün dökümdeki eski kaydı (varsa). Yeniden inen dosya, deneylerde kullanılanla aynı olmalıdır: özeti oradakiyle de karşılaştırılır."""
    files, card = remote_files(api, entry["model"], entry["surum"])
    want, dst = wanted(files), root / entry["klasor"]
    before = {f["ad"]: f["sha256"] for f in recorded["dosyalar"]} if recorded and recorded["surum"] == card["tam_surum"] else {}
    dst.mkdir(parents=True, exist_ok=True)
    seeded = 0
    for f in want:
        target = dst / f["ad"]
        if f["sha256"] and not target.is_file() and seed(target, f["sha256"], model=entry["model"]):
            seeded += 1
    say(f"{entry['model']} @ {entry['surum'][:10]}: {len(want)} dosya, {sum(f['boyut'] for f in want) / 1e9:.2f} GB; önbellekten alınan büyük dosya: {seeded}", flush=True)
    download(repo_id=entry["model"], revision=card["tam_surum"], local_dir=str(dst), allow_patterns=[f["ad"] for f in want], token=False)
    rec = {**{k: entry[k] for k in ("model", "klasor", "kayit", "kullanim", "tur")}, "surum": card["tam_surum"], "lisans": card["lisans"], "kapili": card["kapili"],
           "an_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "dosyalar": []}
    for f in want:
        p = dst / f["ad"]
        if not p.is_file():
            raise SystemExit(f"{entry['model']}: {f['ad']} inmedi")
        got = sha256(p)
        if f["sha256"] and got != f["sha256"]:
            raise SystemExit(f"{entry['model']}: {f['ad']} dosyasının özeti açık depodakiyle uyuşmuyor (beklenen {f['sha256'][:16]}…, inen {got[:16]}…); dosya silinmedi, döküme yazılmadı")
        if before.get(f["ad"], got) != got:
            raise SystemExit(f"{entry['model']}: {f['ad']} dosyasının özeti dökümde yazılı olanla uyuşmuyor (yazılı {before[f['ad']][:16]}…, inen {got[:16]}…); dosya silinmedi, döküm değişmedi")
        rec["dosyalar"].append({"ad": f["ad"], "boyut": p.stat().st_size, "sha256": got, "kaynakla_karsilastirildi": bool(f["sha256"])})
    return rec


def load_inventory(root: Path = ROOT) -> dict:
    """Kayıtlı döküm; yoksa boş."""
    p = root / OUT / "envanter.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {"modeller": []}


def write_inventory(inv: dict, root: Path = ROOT) -> None:
    """Dökümü JSON ve Markdown olarak yazar."""
    out = root / OUT
    out.mkdir(parents=True, exist_ok=True)
    inv["modeller"] = sorted(inv["modeller"], key=lambda r: (r["tur"] != "kayıtlarda", r["model"].lower(), r["klasor"]))
    (out / "envanter.json").write_text(json.dumps(inv, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "ENVANTER.md").write_text(markdown(inv, root), encoding="utf-8")


def markdown(inv: dict, root: Path = ROOT) -> str:
    recs = inv["modeller"]
    gb = lambda n: f"{n / 1e9:.2f}".replace(".", ",")  # noqa: E731
    total = sum(f["boyut"] for r in recs for f in r["dosyalar"])
    L = ["# Model arşivinin dökümü", "",
         "Betik: `araclar/model_arsivi.py`; sayfa elle düzenlenmez. Deneylerde kullandığım modellerin dosyaları, sonuç kayıtlarında yazılı sürümleriyle bu bilgisayarda, `modeller/` klasörünün "
         "altındadır. Her dosyanın SHA-256 özeti `envanter.json` içindedir; büyük dosyaların özeti, modelin yayımlandığı depodaki özetle karşılaştırılmıştır. "
         "Yeniden denetlemek için: `python araclar/model_arsivi.py dogrula`.", "",
         f"Arşivdeki model sürümü: {len(recs)} · toplam boyut: {gb(total)} GB.", "",
         "| Model | Sürüm | Lisans | Dosya | Boyut (GB) | Klasör | Nerede kullanıldı |", "|---|---|---|---|---|---|---|"]
    for r in recs:
        where = ", ".join(f"`{w}`" for w in r["kullanim"][:3]) + (f" ve {len(r['kullanim']) - 3} klasör daha" if len(r["kullanim"]) > 3 else "")
        L.append(f"| `{r['model']}` | `{r['surum'][:10]}` | {r['lisans'] or 'kartta yazmıyor'} | {len(r['dosyalar'])} | {gb(sum(f['boyut'] for f in r['dosyalar']))} | `{r['klasor']}/` | {where} |")
    held = [m for m in planned(root) if held_back(m, root) and not any(r["model"] == m for r in recs)]
    if held:
        L += ["", "**Henüz arşivde olmayanlar.** Doğrulayıcı deneyin modelleri deney bitmeden indirilmez; ön kayıt, o modellerin ağırlıklarına koşudan önce dokunulmadığını söyler: "
              + ", ".join(f"`{m}`" for m in held) + ". Deney bitince aynı komutla indirilirler."]
    missing = sorted({e["model"] for e in entries(root) if not held_back(e["model"], root)} - {r["model"] for r in recs})
    if missing:
        L += ["", "**Kayıtlarda geçip henüz arşive alınmayanlar:** " + ", ".join(f"`{m}`" for m in missing) + ". `python araclar/model_arsivi.py indir`."]
    L += ["", "Çevrimdışı kullanım: deney betiklerine model adı yerine tablodaki klasör yolu verilebilir (`--model modeller/<kuruluş>/<ad>`); kitaplık dosyaları yerel klasörden yükler. "
          "Lisanslar model kartlarından okunmuştur; `cc-by-nc` lisanslı modeller ticari amaçla kullanılamaz."]
    return "\n".join(L) + "\n"


def present(row: dict, root: Path = ROOT) -> bool:
    """Dökümdeki modelin bütün dosyaları, yazılı boyutlarıyla, bu bilgisayarda mı? Özet hesaplanmaz (``dogrula`` hesaplar)."""
    return bool(row["dosyalar"]) and all((p := root / row["klasor"] / f["ad"]).is_file() and p.stat().st_size == f["boyut"] for f in row["dosyalar"])


def verify(inv: dict, root: Path = ROOT) -> list[str]:
    """Dökümdeki her dosya yerinde mi ve özeti aynı mı? Dönen: sorunlar (boşsa hepsi yerinde)."""
    bad = []
    for r in inv["modeller"]:
        for f in r["dosyalar"]:
            p = root / r["klasor"] / f["ad"]
            if not p.is_file():
                bad.append(f"{r['klasor']}/{f['ad']}: dosya yok")
            elif p.stat().st_size != f["boyut"] or sha256(p) != f["sha256"]:
                bad.append(f"{r['klasor']}/{f['ad']}: özet ya da boyut dökümdekinden farklı")
    return bad


def listing(root: Path = ROOT) -> list[str]:
    """Kayıtlarda geçen her model sürümünün arşivdeki durumu."""
    inv = {(r["model"], r["surum"]): r for r in load_inventory(root)["modeller"]}
    out = []
    for e in entries(root):
        full = next((k for k in inv if k[0] == e["model"] and k[1].startswith(e["surum"][:10])), None)
        state = ("arşivde" if present(inv[full], root) else "dosyaları burada yok") if full else "deney bitince indirilecek" if held_back(e["model"], root) else "indirilmedi"
        out.append(f"{e['model']:50s} {e['surum'][:10]}  {state:26s} {e['tur']:18s} kayıt {e['kayit']:3d}  → {e['klasor']}/")
    return out


def refreshed(rows: list[dict], now: list[dict]) -> list[dict]:
    """Dökümdeki kullanım bilgisini bugünkü sonuç kayıtlarıyla yeniler (model indirildikten sonra yapılan koşular da yazılsın); dosya özetlerine dokunmaz."""
    use = {(e["model"], e["surum"][:10]): e for e in now}
    return [r | {k: use[(r["model"], r["surum"][:10])][k] for k in ("kayit", "kullanim", "tur")} if (r["model"], r["surum"][:10]) in use else r for r in rows]


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args or args[0] not in ("liste", "indir", "dogrula", "dokum"):
        raise SystemExit(__doc__)
    if args[0] == "liste":
        print("\n".join(listing(root)))
        return 0
    inv = load_inventory(root)
    if args[0] == "dokum":
        inv["modeller"] = refreshed(inv["modeller"], entries(root))
        write_inventory(inv, root)
        print(f"yazıldı: {OUT}/ENVANTER.md ({len(inv['modeller'])} model, sürüm)")
        return 0
    if args[0] == "dogrula":
        bad = verify(inv, root)
        print(f"{sum(len(r['dosyalar']) for r in inv['modeller'])} dosya denetlendi; sorun: {len(bad)}" + ("\n  " + "\n  ".join(bad) if bad else ""))
        return 1 if bad else 0
    from huggingface_hub import HfApi, snapshot_download

    api, only = HfApi(token=False), (args[args.index("--yalniz") + 1] if "--yalniz" in args else None)
    done = {(r["model"], r["surum"][:10]) for r in inv["modeller"] if present(r, root)}  # dökümde yazılı olmak yetmez: ağırlıksız kopyada döküm dolu, klasörler boştur
    failed = []
    for e in entries(root):
        if only and e["model"] != only or (e["model"], e["surum"][:10]) in done:
            continue
        if held_back(e["model"], root):
            print(f"{e['model']}: doğrulayıcı deneyin modeli; deney bitmeden indirilmez (atlandı)", flush=True)
            continue
        try:
            old = next((r for r in inv["modeller"] if r["model"] == e["model"] and r["klasor"] == e["klasor"]), None)
            new = fetch(e, api, snapshot_download, root, recorded=old)
            inv["modeller"] = [new if r is old else r for r in inv["modeller"]] + ([] if old else [new])
            write_inventory(inv, root)  # her modelden sonra yazılır: yarıda kesilirse biten modeller dökümde kalır
        except Exception as err:  # ağ kesintisi vb.: diğer modeller sürsün, sonunda adıyla bildirilsin
            failed.append(f"{e['model']}: {type(err).__name__}: {str(err)[:200]}")
            print("  İNMEDİ " + failed[-1], flush=True)
    write_inventory(inv, root)
    print(f"bitti: dosyaları burada olan {sum(present(r, root) for r in inv['modeller'])} / {len(inv['modeller'])} (model, sürüm); inmeyen: {len(failed)}" + ("\n  " + "\n  ".join(failed) if failed else ""), flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
