"""Projenin durumu, tek komutla ve sade dille: sürüm, kilit, doğrulayıcı deneyin ve aracın sınamasının aşaması, düzen denetimleri, model arşivi, sıradaki adım.

Hiçbir şeyi değiştirmez; yalnız okur. Yazdığı her şey bir dosyadan ya da bir komutun çıktısından gelir (kilit kaydı, ``results/bench-confirm`` altındaki
kayıtlar, döküm dosyaları; varsa sürüm geçmişi). Ağ istemez; ``--colab`` verilirse Colab hesabına da bakar (birim, açık makine).

  python tools/durum.py              durumu yazar
  python tools/durum.py --colab      Colab hesabını da sorar (ağ ister)
  python tools/durum.py --test       testleri de çalıştırır (bir iki dakika sürer)
  python tools/durum.py --json       aynı bilgiyi JSON olarak yazar
"""
from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(ROOT))
from tools.layout import current_path  # noqa: E402
CONFIRM = "results/bench-confirm"


def load(name: str, folder: str = "tools"):
    """Bir betiği modül olarak yükler."""
    spec = importlib.util.spec_from_file_location(name, ROOT / folder / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def git(*args: str, cwd: Path = ROOT) -> str:
    """Bir git komutunun çıktısı."""
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True).stdout.strip()


def repo(cwd: Path = ROOT) -> dict:
    """Sürüm geçmişinin durumu: dal, son sürüm, kaydedilmemiş dosya sayısı, uzak depoya gönderilmemiş sürüm sayısı. Geçmiş yoksa boş sözlük."""
    if not (cwd / ".git").exists():
        return {}
    ahead = git("rev-list", "--count", "origin/main..HEAD", cwd=cwd)
    return {"dal": git("rev-parse", "--abbrev-ref", "HEAD", cwd=cwd), "kayit": git("log", "-1", "--format=%h %s", cwd=cwd), "kaydedilmemis": len([x for x in git("status", "--porcelain", cwd=cwd).splitlines() if x.strip()]),
            "gonderilmemis": int(ahead) if ahead.isdigit() else None}


def lock(tool, cfg: dict) -> dict:
    """Kilit: atıldı mı, kilitli dosyaların içeriği o günden beri değişti mi, kaç dosyanın yalnız metni düzenlendi, kura değeri yazıldı mı.

    Kilit kaydı varsa ona (``tools/kilit_kaydi.py``), yoksa sürüm geçmişindeki etikete bakar."""
    kk = load("kilit_kaydi")
    rec, drawn = kk.read(), bool(cfg.get("kura", {}).get("deger"))
    if rec:
        files = kk.check(rec)
        return {"etiket": rec["kilit"]["etiket"], "etiket_kaydi": rec["kilit"]["kayit"][:7], "kod_ozeti": rec["kod_ozeti"], "degisen_kilitli_dosya": len(files["sorun"]),
                "metni_duzenlenen": sum(v in (kk.DOCS, kk.TEXT) for v in files["dosyalar"].values()),
                "sonradan_duzeltilen": sum(v == kk.REVISED for v in files["dosyalar"].values()), "kura_yazildi": drawn}
    tagged = bool(tool.git("tag", "--list", tool.TAG))
    paths = [*tool.LOCKED, str(cfg.get("karar", {}).get("hipotez_dosyasi", ""))]  # deney kodu, veri ve ön kayıt belgesi (ayar dosyasını resmî araç ayrıca denetler: yalnız kura satırı değişebilir)
    changed = len(git("diff", "--name-only", tool.TAG, "HEAD", "--", *[x for x in paths if x]).splitlines()) if tagged else None
    return {"etiket": tool.TAG if tagged else None, "etiket_kaydi": git("rev-parse", "--short", f"{tool.TAG}^{{commit}}") if tagged else None, "kod_ozeti": None, "degisen_kilitli_dosya": changed,
            "metni_duzenlenen": None, "kura_yazildi": drawn}


def experiment(tool, cfg: dict, root: Path = ROOT) -> dict:
    """Doğrulayıcı deneyin aşaması, yalnız dosyalardan: başlatma kaydı, öngörü ve yol kayıtlarının sayısı, sınama takımının oturumu, hükümler."""
    base = root / CONFIRM
    cells = tool.cells(cfg, "doz")
    stages = []
    for x in cells:
        f = root / tool.doz_files(x)[0]
        stages.append(tool.stages_of(f.read_text(encoding="utf-8")) if f.is_file() else [])
    start = base / "_baslatma.json"
    rec = json.loads(start.read_text(encoding="utf-8")) if start.is_file() else {}
    skipped = len(json.loads((root / tool.SKIP).read_text(encoding="utf-8"))) if (root / tool.SKIP).is_file() else 0
    out = {"planlanan_hucre": len(cells), "ongorusu_olan": sum("ongoru" in s for s in stages), "yolu_olan": sum("yol" in s for s in stages), "kosamadi_bildirilen": skipped,
           "takim_oturumu": len(list(base.glob("*/*/_session.json"))) if base.is_dir() else 0, "baslatma_ani_utc": rec.get("an_utc"),
           "egitim_baslatildi": bool(rec.get("egitim")), "hukumler": (base / "karar.md").is_file(), "zincir": (base / "_zincir.json").is_file()}
    n, done = out["planlanan_hucre"], out["yolu_olan"] + skipped
    out["asama"] = ("hükümler yazıldı" if out["hukumler"] else "koşu bitti; çözümleme bekliyor" if n and done >= n and out["takim_oturumu"] else
                    "2. evre sürüyor (düzeltmeler)" if out["egitim_baslatildi"] else "1. evre bitti; öngörüler kaydedilecek" if n and out["ongorusu_olan"] + skipped >= n else
                    "1. evre sürüyor (öngörüler)" if rec else "başlamadı")
    return out


def tool_test(root: Path = ROOT) -> dict:
    """Aracın ön kayıtlı sınaması: kilit, plandaki ve biten hücreler, kilitten sonra değişen dosyalar, hükümler."""
    t = load("arac_sinamasi")
    k = root / "preregistration" / "tool" / "kilit.json"
    if not k.is_file():
        return {"asama": "kilitlenmedi"}
    rec, cfg = json.loads(k.read_text(encoding="utf-8")), tomllib.loads((root / "preregistration" / "tool" / "arac_sinamasi.toml").read_text(encoding="utf-8"))
    de, yer = load("arac_denetim"), root / "preregistration" / "tool"
    fark = [de.DEGISMIS + f for f, h in rec["dosyalar"].items() if not (root / current_path(f)).is_file() or t.ozet(root / current_path(f)) != h]
    notlar = (yer / "sapmalar.md").read_text(encoding="utf-8") if (yer / "sapmalar.md").is_file() else ""
    aciklanan = de.released_changes(fark, de.arsiv(yer), rec["dosyalar"], notlar, yer, root)  # sınamadan sonra düzeltilip nedeniyle yazılmış, sınanan hâli arşivde duran dosyalar
    changed = [x.removeprefix(de.DEGISMIS) for x in fark if x not in aciklanan]
    base, n = root / current_path(cfg["cikti"]), len(cfg["hucre"]) * sum(int(p.split("-")[-1]) - int(p.split("-")[0]) + 1 for p in cfg["tohum"].split(","))
    done = sum('"yalin"' in p.read_text(encoding="utf-8") for p in base.glob("*_t*.json")) if base.is_dir() else 0
    v = json.loads((base / "karar.json").read_text(encoding="utf-8")) if (base / "karar.json").is_file() else {}
    return {"kilitlendi_utc": rec["kilitlendi_utc"], "degisen": changed, "sonradan_duzeltilen": len(aciklanan), "plan": n, "biten": done, "hukumler": {a: v[a]["hukum"] for a in sorted(v) if re.fullmatch(r"A\d", a)},
            "asama": "hükümler yazıldı" if v else "koşu bitti; hükümler bekleniyor" if done >= n else "koşuyor ya da yarım" if done else "kilitli, koşmadı"}


def checks(root: Path = ROOT) -> dict:
    """Düzen denetimleri: belgelerde bozuk gönderme ya da bölünmüş tablo, dizinde anlatılmamış sonuç klasörü."""
    bd, sd = load("belge_denetimi"), load("sonuc_dizini")
    a = bd.audit(bd.documents(root), root, bd.exceptions())
    return {"belge": a["belge_sayisi"], "bozuk_gonderme": len(a["eksik"]), "bolunmus_tablo": len(a["bolunmus_tablo"]), "dizinde_olmayan": sd.uncovered(root)}


def models(root: Path = ROOT) -> dict:
    """Model arşivi: dökümde kaç (model, sürüm) var, kaç GB, kaçının dosyaları bu bilgisayarda; kayıtlarda geçip dökümde olmayan ve bilerek bekletilen modeller."""
    ma = load("model_arsivi")
    inv = ma.load_inventory(root)["modeller"]
    have = {r["model"] for r in inv}
    want = ma.entries(root)
    return {"dokumde": len(inv), "burada": sum(ma.present(r, root) for r in inv), "gb": round(sum(f["boyut"] for r in inv for f in r["dosyalar"]) / 1e9, 2), "eksik": sorted({e["model"] for e in want if e["model"] not in have and not ma.held_back(e["model"], root)}),
            "bekletilen": sorted({e["model"] for e in want if e["model"] not in have and ma.held_back(e["model"], root)})}


def colab(run=subprocess.run) -> dict:
    """Colab hesabı: birim, açık makine sayısı; bu bilgisayarda kart nöbeti çalışıyor mu."""
    cb = load("colab")
    r = run([cb.COLAB, "usage"], capture_output=True, text=True, timeout=60)
    bal, act = re.search(r"Current balance:\s*([\d.,]+)", r.stdout or ""), re.search(r"Active assignments:\s*(\d+)", r.stdout or "")
    watch = run(["pgrep", "-f", "colab.py bekle"], capture_output=True, text=True).returncode == 0
    return {"birim": float(bal.group(1).replace(",", "")) if bal else None, "acik_makine": int(act.group(1)) if act else None, "nobet_calisiyor": watch}


def tests(run=subprocess.run) -> dict:
    """Bütün testleri koşar; geçen ve düşen sayısı."""
    r = run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    m = re.search(r"(\d+) passed", r.stdout or "")
    bad = re.search(r"(\d+) failed", r.stdout or "")
    return {"gecen": int(m.group(1)) if m else 0, "dusen": int(bad.group(1)) if bad else 0, "cikis": r.returncode}


MARK = re.compile(r"\{\{[A-Z0-9-]+\}\}|\[SINAMA-[A-Z]+\]")  # belgelerde, sınama bitince doldurulacak yerler
PLACEHOLDERS = ("<!-- BİR-BAKIŞTA -->", "<!-- DOĞRULAYICI-SONUÇ -->", "<!-- SONUÇ-ANLATIMI -->", "<!-- ANLAM -->")  # anlatımda sonuç gelince doldurulan yerler


def narrative_gaps(root: Path = ROOT) -> list[str]:
    """Anlatımda hâlâ boş duran yer tutucular (dosya yoksa boş liste)."""
    path = root / "guide" / "overview.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    return [m.strip("<!- >") for m in PLACEHOLDERS if m in text]


def open_marks(root: Path = ROOT) -> list[str]:
    """Doldurulmamış yer işareti taşıyan belgeler."""
    return [p.relative_to(root).as_posix() for p in load("belge_denetimi").documents(root) if MARK.search(p.read_text(encoding="utf-8"))]


def next_step(s: dict) -> str:
    """Sıradaki adım, durumdan: en öndeki engel hangisiyse o."""
    L, E, C = s["kilit"], s["deney"], s.get("colab")
    if not L["etiket"]:
        return "ön kaydı ve ayarları kilitle (python tools/resmi_deney.py kilitle --kim otomatik)"
    if L["degisen_kilitli_dosya"]:
        return "DUR: kilitli dosyaların içeriği değişmiş; nedeni preregistration/sapmalar.md dosyasına yazılmadan devam edilmez (python tools/kilit_kaydi.py denetle)"
    if not L["kura_yazildi"]:
        return "kura anını bekle ve değeri preregistration/resmi_deney.toml içine yaz"
    if E["asama"] == "başlamadı":
        return ("ekran kartı bekleniyor: nöbet çalışıyor; kart verilince 1. evre başlar" if C and C.get("nobet_calisiyor") else
                "ekran kartını bekleyen nöbeti başlat (python tools/colab.py bekle --secenekler \"A100:yuksek,A100,H100,G4\" --emniyet 25); kart verilince: python tools/resmi_kosu.py evre1 --kim otomatik")
    if E["asama"].startswith("1. evre sürüyor"):
        return "1. evrenin bitmesini bekle (python tools/colab.py bak)"
    if E["asama"].startswith("1. evre bitti"):
        return "öngörüleri git ile kaydet (resmî aracın yazdığı satır); sonra: python tools/resmi_kosu.py evre2 --kim otomatik"
    if E["asama"].startswith("2. evre"):
        return "2. evrenin bitmesini bekle; bitince makineyi kapat (python tools/colab.py kapat)"
    if E["asama"].startswith("koşu bitti"):
        return "sonuç zincirini çalıştır (python tools/resmi_sonuc.py); sonra hükümleri anlatıma aktar (python tools/anlatim_sonuc.py)"
    gaps = s.get("anlatim_bos") or []
    if gaps:
        return "hükümler yazıldı: anlatımın boş bölümlerini doldur (guide/overview.md: " + ", ".join(gaps) + "); hüküm tablosu için: python tools/anlatim_sonuc.py"
    A = s.get("arac") or {}
    if A.get("degisen"):
        return "DUR: aracın sınamasının kilitli dosyaları değişmiş; nedeni preregistration/tool/sapmalar.md dosyasına yazılmadan devam edilmez (python tools/arac_denetim.py)"
    if A.get("asama") in ("kilitli, koşmadı", "koşuyor ya da yarım"):
        return f"aracın sınamasının bitmesini bekle ({A['biten']}/{A['plan']} hücre); yarım kaldıysa komutları yeniden sıraya koy (python tools/arac_sinamasi.py komutlar)"
    if A.get("asama", "").startswith("koşu bitti"):
        return "aracın hükümlerini ve görsellerini üret (make arac-sonuc)"
    if s.get("bos_yerler"):
        return "belgelerde doldurulmamış yer var: " + ", ".join(s["bos_yerler"])
    M = s.get("modeller") or {}
    if M.get("eksik") or M.get("bekletilen"):
        return "model arşivini tamamla (python tools/model_arsivi.py indir; sonra dogrula): " + ", ".join(list(M.get("eksik") or []) + list(M.get("bekletilen") or []))
    return ("yapılacak iş kalmadı: iki sınama da koştu, hükümler yazıldı, anlatım ve model dökümü tamam. Sonuçlar değişmez; yeni bir soru yeni bir ön kayıt ister "
            "(düzen denetimleri: make denetim)")


def state(with_colab: bool = False, with_tests: bool = False) -> dict:
    """Projenin durumu: sürüm, kilit, deney, denetimler, model arşivi."""
    tool = load("resmi_deney")
    cfg = tomllib.loads(tool.CFG.read_text(encoding="utf-8"))
    sys.path.insert(0, str(ROOT))
    from nester.manifest import code_hash

    s = {"klasor": str(ROOT), "depo": repo(), "kilit": lock(tool, cfg), "kod_ozeti": code_hash(), "deney": experiment(tool, cfg), "arac": tool_test(), "bos_yerler": open_marks(), "denetimler": checks(), "modeller": models(), "anlatim_bos": narrative_gaps()}
    if with_colab:
        s["colab"] = colab()
    if with_tests:
        s["testler"] = tests()
    s["siradaki_adim"] = next_step(s)
    return s


def text(s: dict) -> str:
    """Durumun sade dille yazımı."""
    D, L, E, K, M = s["depo"], s["kilit"], s["deney"], s["denetimler"], s["modeller"]
    yes = lambda b: "evet" if b else "HAYIR"  # noqa: E731
    out = ["NEŞTER: projenin durumu", f"  klasör: {s['klasor']}", ""]
    if D:
        out += ["Sürüm geçmişi", f"  son sürüm: {D['kayit']}",
                f"  kaydedilmemiş dosya: {D['kaydedilmemis']} · uzak depoya gönderilmemiş sürüm: {'bilinmiyor' if D['gonderilmemis'] is None else D['gonderilmemis']}", ""]
    out += ["Kilit (ön kayıt, ayarlar, deney kodu)",
            f"  kilit: {L['etiket'] or 'yok'}" + (f" = {L['etiket_kaydi']}" if L["etiket"] else "") + f" · kura değeri yazıldı: {yes(L['kura_yazildi'])}",
            (f"  kayıtsız değişiklik yok: {yes(L['degisen_kilitli_dosya'] == 0)} · deney sonrası düzeltme: {L['sonradan_duzeltilen']} (kilitli sürüm arşivde)"
             if L.get("sonradan_duzeltilen") else f"  kilitli dosyaların içeriği değişmedi: {yes(L['degisen_kilitli_dosya'] == 0) if L['etiket'] else '-'}")
            + (f" · yalnız metni düzenlenen: {L['metni_duzenlenen']}" if L.get("metni_duzenlenen") else ""),
            f"  kod özeti: {s['kod_ozeti']}" + (f" (kilit anında {L['kod_ozeti']})" if L.get("kod_ozeti") and L["kod_ozeti"] != s["kod_ozeti"] else ""), "",
            "Doğrulayıcı (asıl) deney",
            f"  aşama: {E['asama']}",
            f"  plandaki hücre: {E['planlanan_hucre']} · öngörüsü kayıtlı: {E['ongorusu_olan']} · düzeltmesi koşmuş: {E['yolu_olan']} · koşamadı diye bildirilen: {E['kosamadi_bildirilen']} · "
            f"sınama takımı oturumu: {E['takim_oturumu']}",
            f"  hükümler yazıldı: {yes(E['hukumler'])}" + (f" · başlangıç: {E['baslatma_ani_utc']} (UTC)" if E["baslatma_ani_utc"] else ""), ""]
    if A := s.get("arac"):
        out += ["Aracın ön kayıtlı sınaması", f"  aşama: {A['asama']}" + (f" · hücre: {A['biten']} / {A['plan']} · kilit: {A['kilitlendi_utc']} (UTC) · kayıtsız değişiklik yok: {yes(not A['degisen'])}" + (f" ({A['sonradan_duzeltilen']} dosya sınamadan sonra değişti, özgün sürümleri arşivde)" if A.get("sonradan_duzeltilen") else "") if "plan" in A else "")]
        out += ([f"  hükümler: {', '.join(f'{k} {v}' for k, v in A['hukumler'].items())}"] if A.get("hukumler") else []) + [""]
    if "colab" in s:
        C = s["colab"]
        out += ["Colab", f"  birim: {C['birim'] if C['birim'] is not None else 'okunamadı'} · açık makine: {C['acik_makine'] if C['acik_makine'] is not None else 'okunamadı'} · "
                f"kart nöbeti bu bilgisayarda çalışıyor: {yes(C['nobet_calisiyor'])}", ""]
    out += ["Düzen denetimleri",
            f"  bakılan belge: {K['belge']} · bozuk gönderme: {K['bozuk_gonderme']} · bölünmüş tablo: {K['bolunmus_tablo']} · dizinde anlatılmamış sonuç klasörü: {len(K['dizinde_olmayan'])}", "",
            "Model arşivi (models/)",
            f"  dökümde: {M['dokumde']} model sürümü, {str(M['gb']).replace('.', ',')} GB · dosyaları bu bilgisayarda: {M['burada']} / {M['dokumde']} · kayıtlarda geçip dökümde olmayan: {len(M['eksik'])} · deney bitene dek bilerek bekletilen: {len(M['bekletilen'])}", ""]
    if "testler" in s:
        T = s["testler"]
        out += ["Testler", f"  geçen: {T['gecen']} · düşen: {T['dusen']}", ""]
    out += ["Sıradaki adım", f"  {s['siradaki_adim']}"]
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    s = state("--colab" in args, "--test" in args)
    print(json.dumps(s, ensure_ascii=False, indent=1) if "--json" in args else text(s), end="")
    bad = s["kilit"]["degisen_kilitli_dosya"] or s["arac"].get("degisen") or s["denetimler"]["bozuk_gonderme"] or s["denetimler"]["bolunmus_tablo"] or s["denetimler"]["dizinde_olmayan"] or s.get("testler", {}).get("dusen")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
