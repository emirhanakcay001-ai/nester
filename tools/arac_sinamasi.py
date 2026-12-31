"""Aracın doğrulayıcı sınamasını yürütür: seçim → kilit → kura → koşu komutları → denetim.

  python tools/arac_sinamasi.py sec         teşhis kayıtlarına ön kayıttaki seçim kuralını uygular, hücre listesini yazar (elle seçim yoktur)
  python tools/arac_sinamasi.py kilitle     belge, ayar ve kodun özetlerini alır, ilerideki bir kura turunu yazar, bağımsız zaman damgası ister
  python tools/arac_sinamasi.py kura        o tur yayımlanınca değerini okur; kör kelimelerin tohumunu üretir
  python tools/arac_sinamasi.py komutlar    koşu komutlarını yazar (Colab kuyruğu için)
  python tools/arac_sinamasi.py denetle     kilitten beri değişen dosya var mı, damga geçerli mi, kayıtlar kör tohumla ve doğru sırayla mı üretilmiş?

Neden böyle? Hipotezler ve kod kilitlendikten SONRA yayımlanan, kimsenin önceden bilemeyeceği bir sayı kelimeleri belirler; böylece kelimeler sonuca göre
seçilemez. Kilidin zamanını da ben değil, bağımsız bir damga sunucusu söyler (RFC 3161). Sunucuya yalnız dosyanın özeti gider; içerik, ad ya da adres gitmez.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
import time
import tomllib
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))
from tools.layout import current_path  # noqa: E402
YER = ROOT / "preregistration" / "tool"
AYAR, KILIT, KURA = YER / "arac_sinamasi.toml", YER / "kilit.json", YER / "kura.json"
KILITLI = ("preregistration/tool/on_kayit.md", "preregistration/tool/arac_sinamasi.toml", "tools/arac_sinamasi.py", "experiments/k14_arac_sinamasi.py", "analysis/arac_karar.py", "nester/tool/*.py", "nester/tool/ongoru_tablosu.npz",
           "nester/*.py", "nester/bench/*.py", "data/neutral/*.json")
DRAND = "https://api.drand.sh"  # herkese açık rastgele sayı yayını (League of Entropy); tur numarası zamandan hesaplanır
DAMGA = "http://timestamp.digicert.com"
BEKLE = 600  # kura turu kilitten en az bu kadar saniye sonra
TESHIS = "results/dev/k13_diagnosis"
# Seçim kuralı (ön kayıt, bölüm 3)
SIRA = ("en_number", "tr_harmony", "hu_harmony", "fi_harmony", "es_number", "es_gender")
BENZER = {"en_number": ("es_number",), "es_number": ("en_number",), "tr_harmony": ("hu_harmony", "fi_harmony"), "hu_harmony": ("tr_harmony", "fi_harmony"), "fi_harmony": ("tr_harmony", "hu_harmony"), "es_gender": ()}
TERS_EN_COK, ONAR_EN_COK, EN_AZ_YANLIS, EN_AZ_J = 2, 2, 8.0, 0.2
BOY = 3e9  # aile başına tek model: en yeni sürüm; aynı sürümün birden çok boyu varsa parametre sayısı buna en yakın olan


def ozet(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dosyalar() -> dict[str, str]:
    """Kilide giren bütün dosyalar ve özetleri."""
    out = {}
    for d in KILITLI:
        bulunan = sorted(ROOT.glob(d))
        if not bulunan:
            raise SystemExit(f"kilitlenecek dosya yok: {d}")
        out |= {str(p.relative_to(ROOT)): ozet(p) for p in bulunan}
    return out


def oku(url: str) -> dict:
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "python"}), timeout=30) as r:
        return json.load(r)


def tur_no(an: float, bilgi: dict) -> int:
    """``an`` zamanında ya da hemen sonrasında yayımlanacak turun numarası."""
    return int((an - bilgi["genesis_time"]) // bilgi["period"]) + 2


def tur_zamani(tur: int, bilgi: dict) -> float:
    return bilgi["genesis_time"] + (tur - 1) * bilgi["period"]


def tohum(kilit_ozeti: str, deger: str) -> str:
    """Kör kelimelerin tohumu: kilit ile kuranın birlikte özeti (ikisinden biri değişse başka kelimeler çıkar)."""
    return hashlib.sha256(f"nester-arac|{kilit_ozeti}|{deger}".encode()).hexdigest()


def ayar() -> dict:
    cfg = tomllib.loads(AYAR.read_text(encoding="utf-8"))
    if "cikti" in cfg:
        cfg["cikti"] = current_path(cfg["cikti"])
    return cfg


def surum(ad: str) -> float:
    """Model adındaki ilk sayı: ailenin sürüm numarası (granite-4.1-3b → 4.1; Falcon3-1B → 3)."""
    m = re.search(r"\d+(?:\.\d+)?", ad.rstrip("/").split("/")[-1])
    return float(m.group()) if m else 0.0


def sec(kayitlar: list[dict], aile, bilinen_aileler: set[str]) -> tuple[list[dict], list[str]]:
    """Teşhis kayıtlarından hücreler: (hücreler, alınmayan modeller ve nedenleri). Kural ön kayıtta yazılıdır; burada karar verilmez, uygulanır."""
    sys.path.insert(0, str(ROOT))
    from nester.rules import RULES

    hucre, disi, giren = [], [], {}
    sira = lambda r: (surum(r["model"]), -abs(r["manifest"]["n_params"] - BOY))  # noqa: E731 — büyük olan alınır
    for k in sorted(kayitlar, key=lambda r: r["manifest"]["n_params"]):
        bil = [r for r in SIRA if k["teshis"].get(r, {}).get("durum") == "biliyor"]
        f = aile(k["model"])
        if f in bilinen_aileler:
            disi.append(f"{k['model']}: ailesi geliştirmede kullanıldı")
        elif len(bil) < 2:
            disi.append(f"{k['model']}: en az iki kural bilmiyor ({', '.join(bil) or 'hiçbiri'})")
        elif f not in giren:
            giren[f] = k
        else:
            al, birak = (k, giren[f]) if sira(k) > sira(giren[f]) else (giren[f], k)
            giren[f] = al
            disi.append(f"{birak['model']}: aynı aileden {al['model']} alındı")
    for k in sorted(giren.values(), key=lambda r: r["manifest"]["n_params"]):
        t = k["teshis"]
        bil = [r for r in SIRA if t.get(r, {}).get("durum") == "biliyor"]
        ters = [r for r in bil if t[r]["bicimler"].get(RULES[r].fit_target, {}).get("j", 0) >= 0.5]
        ters = [r for r in ters if set(BENZER[r]) & set(bil)] + [r for r in ters if not set(BENZER[r]) & set(bil)]
        hucre += [{"model": k["model"], "kural": r, "bicim": RULES[r].fit_target, "yon": "ters"} for r in ters[:TERS_EN_COK]]
        hucre += [{"model": k["model"], "kural": r, "bicim": RULES[r].fit_target, "yon": "ters", "kapsam": "bicim"} for r in ters[:1]]  # aynı düzeltme, "yalnız bu biçim değişsin" isteğiyle
        onar = []
        for r in bil:
            aday = [(v["yanlis"], b) for b, v in t[r]["bicimler"].items() if v["yanlis"] >= EN_AZ_YANLIS and v["j"] >= EN_AZ_J]
            if aday:
                onar.append((max(aday), r))
        hucre += [{"model": k["model"], "kural": r, "bicim": b, "yon": "onar"} for (_, b), r in sorted(onar, key=lambda x: -x[0][0])[:ONAR_EN_COK]]
    return hucre, disi


def sec_yaz() -> None:
    """Hücre listesini ayar dosyasına yazar; kilitten sonra çalışmaz."""
    if KILIT.exists():
        raise SystemExit("kilitli: seçim yenilenmez")
    sys.path[:0] = [str(ROOT), str(ROOT / "analysis")]
    from arac_karar import aile
    from nester.tool.ongoru import Tablo

    kayit = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / TESHIS).glob("*.json"))]
    h, disi = sec(kayit, aile, set(Tablo.oku().s["aile"].tolist()))
    L = ["# Araç sınamasının ayarları. Hücre listesini `python tools/arac_sinamasi.py sec` yazar (kural: on_kayit.md, bölüm 3); elle değiştirilmez.", 'tohum = "0"', 'cikti = "results/tool-evaluation"', "",
         *(f"# alınmadı: {x}" for x in disi), ""]
    for x in h:
        L += ["[[hucre]]", *(f'{a} = "{x[a]}"' for a in ("model", "kural", "bicim", "yon", "kapsam") if a in x), ""]
    AYAR.write_text("\n".join(L), encoding="utf-8")
    m = list(dict.fromkeys(x["model"] for x in h))
    print(f"{len(h)} hücre, {len(m)} model, {len({aile(x) for x in m})} aile yazıldı: {AYAR.relative_to(ROOT)}\nalınmayan: " + ("; ".join(disi) or "yok"))


def eksikler(c: dict) -> list[str]:
    """Ayar dosyasında kilitlemeye engel olan şeyler."""
    out = []
    if not c.get("hucre"):
        out.append("hiç hücre yok")
    gor = set()
    for h in c.get("hucre", []):
        k = (h.get("model"), h.get("kural"), h.get("bicim"), h.get("yon"), h.get("kapsam", "kural"))
        if not all(k[:4]) or h.get("yon") not in ("onar", "ters") or h.get("kapsam", "kural") not in ("kural", "bicim"):
            out.append(f"eksik ya da yanlış hücre: {h}")
        if k in gor:
            out.append(f"yinelenen hücre: {k}")
        gor.add(k)
    for a in ("tohum", "cikti"):
        if not c.get(a):
            out.append(f"{a} boş")
    m = (YER / "on_kayit.md").read_text(encoding="utf-8") if (YER / "on_kayit.md").exists() else ""
    if not m or "[DOLDUR]" in m:
        out.append("on_kayit.md yok ya da doldurulmamış yer var")
    return out


def komutlar(c: dict, kelime: str) -> list[str]:
    """Model başına tek komut (model bir kez yüklenir); küçükten büyüğe, ayar dosyasındaki sırayla."""
    out = []
    for m in dict.fromkeys(h["model"] for h in c["hucre"]):
        h = " ".join(f"--hucre {x['kural']}:{x['bicim']}:{x['yon']}" + (":bicim" if x.get("kapsam") == "bicim" else "") for x in c["hucre"] if x["model"] == m)
        out.append(f"NESTER_BELIRLI=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True python experiments/k14_arac_sinamasi.py --model {m} {h} --tohum {c['tohum']} --kelime {kelime} --out {c['cikti']}")
    return out


def damgala(p: Path) -> str:
    """Dosyanın özeti için bağımsız zaman damgası (RFC 3161). Sunucuya yalnız özet gider."""
    q, r = p.with_suffix(".tsq"), p.with_suffix(".tsr")
    subprocess.run(["openssl", "ts", "-query", "-data", str(p), "-sha256", "-cert", "-out", str(q)], check=True, capture_output=True)
    ist = urllib.request.Request(DAMGA, data=q.read_bytes(), headers={"Content-Type": "application/timestamp-query", "User-Agent": "python"})
    with urllib.request.urlopen(ist, timeout=30) as y:
        r.write_bytes(y.read())
    return damga_oku(p)


def damga_oku(p: Path) -> str:
    """Damganın söylediği zaman; damga dosyanın bugünkü hâline ait değilse ya da imzası geçersizse SystemExit."""
    r = p.with_suffix(".tsr")
    v = subprocess.run(["openssl", "ts", "-verify", "-data", str(p), "-in", str(r), "-CAfile", "/etc/ssl/cert.pem"], capture_output=True, text=True)
    if "Verification: OK" not in v.stdout + v.stderr:
        raise SystemExit(f"zaman damgası doğrulanamadı: {(v.stdout + v.stderr).strip()[-300:]}")
    t = subprocess.run(["openssl", "ts", "-reply", "-in", str(r), "-text"], capture_output=True, text=True).stdout
    return next(x.split(":", 1)[1].strip() for x in t.splitlines() if x.startswith("Time stamp:"))


def kilitle() -> None:
    if KILIT.exists():
        raise SystemExit(f"zaten kilitli: {KILIT.relative_to(ROOT)} (kilit geri alınmaz)")
    if e := eksikler(ayar()):
        raise SystemExit("kilitlenemez:\n- " + "\n- ".join(e))
    bilgi = oku(f"{DRAND}/info")
    tur = tur_no(time.time() + BEKLE, bilgi)
    KILIT.write_text(json.dumps({"ne": "Araç sınamasının kilidi: bu dosyalar, kura turu yayımlanmadan önce bu hâldeydi", "kilitlendi_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                                 "kura": {"kaynak": f"{DRAND}/public/{tur}", "tur": tur, "zincir": bilgi["hash"], "yayin_utc": dt.datetime.fromtimestamp(tur_zamani(tur, bilgi), dt.timezone.utc).isoformat()},
                                 "dosyalar": dosyalar()}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"kilitlendi: {ozet(KILIT)[:16]} · kura turu {tur} ({json.loads(KILIT.read_text())['kura']['yayin_utc']}) · bağımsız damga: {damgala(KILIT)}")


def kura() -> str:
    k = json.loads(KILIT.read_text(encoding="utf-8"))
    if not KURA.exists():
        r = oku(k["kura"]["kaynak"])
        if r["round"] != k["kura"]["tur"] or hashlib.sha256(bytes.fromhex(r["signature"])).hexdigest() != r["randomness"]:
            raise SystemExit("kura değeri kilitteki tura ait değil ya da kendi imzasıyla tutmuyor")
        KURA.write_text(json.dumps({"tur": r["round"], "deger": r["randomness"], "imza": r["signature"], "okundu_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "kelime_tohumu": tohum(ozet(KILIT), r["randomness"])}, indent=1), encoding="utf-8")
    d = json.loads(KURA.read_text(encoding="utf-8"))
    if d["kelime_tohumu"] != tohum(ozet(KILIT), d["deger"]):
        raise SystemExit("kelime tohumu kilit ve kurayla tutmuyor")
    return d["kelime_tohumu"]


def denetle() -> list[str]:
    """Sorunların listesi (boşsa her şey yerinde)."""
    k, sorun = json.loads(KILIT.read_text(encoding="utf-8")), []
    simdi = dosyalar()
    sorun += [f"kilitten sonra değişmiş: {f}" for f, h in k["dosyalar"].items() if simdi.get(current_path(f)) != h]
    registered = {current_path(f) for f in k["dosyalar"]}
    sorun += [f"kilitten sonra eklenmiş: {f}" for f in simdi if f not in registered]
    damga = damga_oku(KILIT)
    an = dt.datetime.strptime(damga, "%b %d %H:%M:%S %Y %Z").replace(tzinfo=dt.timezone.utc)
    if an >= dt.datetime.fromisoformat(k["kura"]["yayin_utc"]):
        sorun.append("damga, kura turundan sonra alınmış")
    if KURA.exists():
        kel, c = kura(), ayar()
        taranan = {t["model"]: t["manifest"].get("model_revision") for t in (json.loads(p.read_text(encoding="utf-8")) for p in (ROOT / TESHIS).glob("*.json"))}
        for p in sorted((ROOT / c["cikti"]).glob("*_t*.json")):
            r = json.loads(p.read_text(encoding="utf-8"))
            if r["istek"]["kelime"] != kel:
                sorun.append(f"{p.name}: kör tohumla üretilmemiş")
            if r["bildirim"].get("model_revision") != taranan.get(r["model"]):
                sorun.append(f"{p.name}: model sürümü teşhistekiyle aynı değil")
            z = [r["basladi_utc"], r["ongoru"]["sifir"]["yazildi_utc"], r["ongoru"]["prova"]["yazildi_utc"], r["karar"]["yazildi_utc"], r.get("duzeltme", {}).get("bitti_utc"), r.get("sonuc", {}).get("yazildi_utc"), r.get("yalin", {}).get("yazildi_utc")]
            z = [x for x in z if x]
            if z != sorted(z) or z[0] < k["kura"]["yayin_utc"][:19]:
                sorun.append(f"{p.name}: evreler beklenen sırada değil")
    print(f"kilit {ozet(KILIT)[:16]} · damga {damga} · {len(k['dosyalar'])} dosya · {'sorun yok' if not sorun else str(len(sorun)) + ' sorun'}")
    return sorun


def main(argv: list[str] | None = None) -> None:
    a = (argv if argv is not None else sys.argv[1:]) or [""]
    if a[0] == "sec":
        sec_yaz()
    elif a[0] == "kilitle":
        kilitle()
    elif a[0] == "kura":
        print(kura())
    elif a[0] == "komutlar":
        print("\n".join(komutlar(ayar(), kura())))
    elif a[0] == "denetle":
        if s := denetle():
            raise SystemExit("\n".join(s))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
