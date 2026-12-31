"""Kilit kaydı: ön kaydın ve kilitlenen dosyaların, sürüm geçmişi gerekmeden okunan ve denetlenen özeti.

Ön kayıt, ayarlar ve deney kodu 27 Aralık 2026'da, hiçbir sonuç görülmeden bir git etiketiyle (``on-kayit-1``) kilitlendi. Bu betik o geçmişten gerekenleri
``preregistration/kilit_kaydi.json`` ve ``preregistration/kilit_kaydi.md`` dosyalarına alır: adımların anları, kilitlenen her dosyanın özeti, kilitten sonraki sürümlerin sırası ve
düzeltmelerden önce kaydedilen öngörü dizilerinin özeti. Böylece klasör, sürüm geçmişi olmadan da kendini denetler.

  python tools/kilit_kaydi.py denetle    bugünkü dosyaları kayıtla karşılaştırır (geçmiş istemez); içerik değişmişse çıkış kodu 1
  python tools/kilit_kaydi.py yaz        kaydı sürüm geçmişinden çıkarır (geçmiş bu klasörde olmalı)

Python dosyaları üç düzeyde karşılaştırılır: bayt bayt aynı; yalnız yorumlar ve belge dizgileri değişmiş; yalnız metinler (sayfa yazıları, iletiler) değişmiş.
Bunu sözdizimi ağacı gösterir: her düzeyde işlemler, sayılar ve akış kilit anındakiyle aynı olmak zorundadır.
Deney sonrası düzeltilen iki betik bu üç düzeyden ayrı raporlanır. Kilitli sürüm ve yayımlanan düzeltme tek tek doğrulanır.
"""
from __future__ import annotations

import ast
import datetime as dt
import hashlib
import io
import json
import re
import subprocess
import sys
import tomllib
import zipfile
import zlib
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(ROOT))
from tools.layout import current_path  # noqa: E402
RECORD, PAGE = ROOT / "preregistration" / "kilit_kaydi.json", ROOT / "preregistration" / "kilit_kaydi.md"
TAG, PLAN, SETTINGS = "on-kayit-1", "preregistration/on_kayit.md", "preregistration/resmi_deney.toml"
EDITED_LINES = (3, 124)  # ön kaydın sonradan düzenlenen satırları: hazırlayanı anlatan satır ve sınırlılıklar maddesinin son cümlesi; diğer satırlar aynı kalmak zorundadır
PATH_KEY = re.compile(r"^s\d+\|t\d+\|")  # düzeltmenin yolunun dizileri: s<tohum>|t<adım>|<grup>; öngörü dizileri bunların dışındakilerdir
FORECASTS = {"results/bench-confirm/doz": ("25ff952903",), "results/dev/k7_doz_kilitli": ("8da1ba1abd", "dd010dcf92")}  # öngörülerin, düzeltmeler koşmadan önce kaydedildiği sürümler
STEPS = (  # (adım, sürüm, GitHub'ın kaydettiği gönderme anı); anlar 28 Aralık 2026'da GitHub'ın etkinlik kaydından okundu
    ("K2: öngörüler, sınama sonuçları gelmeden önce kaydedildi", "180fdfb225", "2026-12-23T21:25:23Z"),
    ("K7: iki birincil öngörü sabitlendi (seçim kaydı)", "454bcac", "2026-12-25T20:36:27Z"),
    ("K7, kilit 1: görülmemiş küçük modellerin öngörüleri kaydedildi", "8da1ba1abd", "2026-12-25T20:36:27Z"),
    ("K7, kilit 2: görülmemiş büyük modellerin öngörüleri kaydedildi", "dd010dcf92", "2026-12-26T06:40:13Z"),
    ("K7: 16 bit denetiminin okuma kuralı yazıldı", "0a26370", "2026-12-26T10:24:30Z"),
    ("K7: Phi-4-mini 32 bit denetiminin okuma kuralı yazıldı", "e4e998c", "2026-12-26T11:40:56Z"),
    ("K9: tasarım ve okuma kuralı yazıldı", "00731f2", "2026-12-26T17:19:29Z"),
    ("K9: ham hücreler, tablo üretilmeden önce kaydedildi", "df0086e", "2026-12-27T00:19:49Z"),
    ("Ön kayıt, ayarlar ve deney kodu kilitlendi", "96832a6e78", "2026-12-27T14:00:13Z"),
    ("Kura değeri ayar dosyasına yazıldı", "792f301bf0", "2026-12-27T14:26:01Z"),
    ("Başka bir kart gerekirse uygulanacak denetim kuralı yazıldı", "cf55aa8", "2026-12-27T19:49:38Z"),
    ("Karar kuralı benzetimle sınandı", "a2e332f", "2026-12-27T23:01:32Z"),
    ("Sapma 1 (ekran kartı) yazıldı", "9ab473ad03", "2026-12-27T23:43:50Z"),
    ("Asıl deneyin öngörüleri, düzeltmelerden önce kaydedildi", "25ff952903", "2026-12-28T00:49:17Z"),
    ("Asıl deneyin ham kayıtları, çözümlemeden önce kaydedildi", "d21cd83b68", "2026-12-28T03:01:09Z"),
    ("Çözümleme zinciri ve hükümler", "03c5478c0a", "2026-12-28T03:03:16Z"),
    ("K12, ilk tarif: tasarım ve okuma kuralı yazıldı", "8359bc6", "2026-12-28T05:07:34Z"),
    ("K12, ikinci tarif: hücreleri koşmadan önce yazıldı", "54f98fb", "2026-12-28T06:44:52Z"),
)
DRAW = {"kaynak": "drand açık rastgelelik ağı, ana zincir", "tur": 6765006, "yayin_utc": "2026-12-27T14:20:00Z"}
SAME, DOCS, TEXT, CHANGED, GONE = "aynı", "yalnız yorum ve belge dizgisi", "yalnız metin", "içerik değişmiş", "dosya yok"


# Kilidin özeti kayıt dosyasından gelir. Buradaki özetler yalnız deney sonrası sürümler içindir.
REVISED = "deney sonrası düzeltme (kilitli sürüm arşivde)"
ARCHIVE = "preregistration/locked-analysis.zip"
RELEASE_SHA256 = {
    "analysis/doz.py": "318d6637852ee3b198e10b0312accfc3b837011cb4d7506567cef5a167d8c817",
    "analysis/on_kayit_karar.py": "8bc00d59a2f2ee209559d21476c0ef3db8516226a9eed9af0c4ff2f0f80292d5"
}


def sha(data: bytes) -> str:
    """SHA-256 özeti."""
    return hashlib.sha256(data).hexdigest()


class _Bare(ast.NodeTransformer):
    """Metin sabitlerini boşaltır; f-dizgilerinde yalnız yerleştirilen değerler kalır."""

    def visit_Constant(self, node: ast.Constant) -> ast.Constant:
        return ast.Constant("") if isinstance(node.value, str) else node

    def visit_JoinedStr(self, node: ast.JoinedStr) -> ast.JoinedStr:
        return ast.JoinedStr([self.generic_visit(v) for v in node.values if isinstance(v, ast.FormattedValue)])


def tree_text(node) -> str:
    """Kod ağacının yazılı hâli, her Python sürümünde aynı: kayıt tutulurken kullanılan 3.12'nin ``ast.dump(..., annotate_fields=False)`` biçimi.

    ``ast.dump`` 3.13'te boş listeleri yazmayı bıraktı, 3.11'de ise ``type_params`` alanı yoktur; özet ona bağlı kalsaydı değişmemiş dosya "değişmiş" görünürdü."""
    if isinstance(node, list):
        return "[" + ", ".join(map(tree_text, node)) + "]"
    if not isinstance(node, ast.AST):
        return repr(node)
    out, named = [], False
    for name in node._fields:
        if not hasattr(node, name) or (getattr(node, name) is None and getattr(type(node), name, ...) is None):
            named = True
            continue
        value = tree_text(getattr(node, name))
        out.append(f"{name}={value}" if named else value)
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and "type_params" not in node._fields:
        out.append("type_params=[]" if named else "[]")
    return f"{type(node).__name__}({', '.join(out)})"


def code_digest(source: str, texts: bool = True) -> str:
    """Kodun özeti; yorumlar ve belge dizgileri hiç sayılmaz. ``texts=False``: bütün metin sabitleri de boş sayılır (geriye işlemler, sayılar ve akış kalır)."""
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and ast.get_docstring(node, clean=False) is not None:
            node.body = node.body[1:] or [ast.Pass()]
    return sha(tree_text(tree if texts else _Bare().visit(tree)).encode())


def settings_digest(source: str) -> str:
    """Ayar dosyasının (TOML) içeriği; açıklama satırları, paketin tek cümlelik tanımı ve kilitten sonra doldurulan kura değeri sayılmaz."""
    d = tomllib.loads(source)
    d.get("kura", {}).pop("deger", None)
    d.get("project", {}).pop("description", None)
    return sha(json.dumps(d, ensure_ascii=False, sort_keys=True).encode())


def other_lines(source: str) -> str:
    """Ön kaydın, sonradan düzenlenen satırlar dışındaki bütün satırları."""
    return sha("\n".join(x for i, x in enumerate(source.split("\n"), 1) if i not in EDITED_LINES).encode())


def digests(name: str, data: bytes) -> dict:
    """Bir dosyanın kayda yazılan özetleri: baytlar; Python dosyasında kod ve yapı; ayar dosyalarında içerik; ön kayıtta düzenlenmeyen satırlar."""
    out = {"sha256": sha(data)}
    if name.endswith(".py"):
        out |= {"kod": code_digest(data.decode()), "yapi": code_digest(data.decode(), texts=False)}
    elif name.endswith(".toml"):
        out["icerik"] = settings_digest(data.decode())
    elif current_path(name) == PLAN:
        out["diger_satirlar"] = other_lines(data.decode())
    return out


def compare(name: str, then: dict, root: Path = ROOT) -> str:
    """Bugünkü dosya kilitlenen dosyaya göre ne durumda? Dönen: ``SAME``, ``DOCS``, ``TEXT``, ``CHANGED`` ya da ``GONE``."""
    path = root / current_path(name)
    if not path.is_file():
        return GONE
    data = path.read_bytes()
    # This is the only live TOML field relocated since the registration.
    if name == "resmi/resmi_deney.toml":
        old = b'hipotez_dosyasi = "resmi/on_kayit.md"'
        new = b'hipotez_dosyasi = "preregistration/on_kayit.md"'
        if data.count(new) != 1:
            return CHANGED
        data = data.replace(new, old)
    now = digests(name, data)
    if now["sha256"] == then["sha256"]:
        return SAME
    if name.endswith(".py"):
        return DOCS if now["kod"] == then["kod"] else TEXT if now["yapi"] == then["yapi"] else CHANGED
    key = next((k for k in ("icerik", "diger_satirlar") if k in then), None)
    return TEXT if key and now[key] == then[key] else CHANGED


def forecast_digest(npz: Path | io.BytesIO) -> dict:
    """Bir hücrenin öngörü dizileri (düzeltmenin yolu dışındaki bütün diziler): sayıları ve özeti."""
    h, count, numbers = hashlib.sha256(), 0, 0
    with np.load(npz) as z:
        for k in sorted(k for k in z.files if not PATH_KEY.match(k)):
            a = z[k]
            h.update(f"{k}|{a.dtype.str}|{a.shape}|".encode() + a.tobytes())
            count, numbers = count + 1, numbers + int(a.size)
    return {"dizi": count, "sayi": numbers, "ozet": h.hexdigest()}


def read(path: Path = RECORD) -> dict:
    """Kilit kaydı; dosya yoksa boş sözlük."""
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def later(rec: dict):
    """``commit`` kilitten sonraki sürümlerden biri mi (ya da kilidin kendisi mi)? Kayıttaki listeye bakar."""
    known = [rec.get("kilit", {}).get("kayit", "")] + [x["kayit"] for x in rec.get("sonraki_kayitlar", [])]
    return lambda commit: len(commit) >= 7 and any(k.startswith(commit) for k in known if k)


def git(*args: str) -> bytes:
    """Bir git komutunun ham çıktısı."""
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True).stdout


def build() -> dict:
    """Kaydı sürüm geçmişinden çıkarır: kilitli dosyaların kilit anındaki hâli, sonraki sürümler ve öngörü dizileri."""
    sys.path[:0] = [str(ROOT / "tools")]
    from resmi_deney import LOCKED

    text = lambda *a: git(*a).decode().strip()  # noqa: E731
    lock = text("rev-parse", TAG + "^{commit}")
    names = text("ls-tree", "-r", "--name-only", lock, "--", *[p.replace("tools/", "araclar/") for p in LOCKED], "resmi/on_kayit.md", "resmi/resmi_deney.toml").splitlines()
    cfg = tomllib.loads((ROOT / SETTINGS).read_text(encoding="utf-8"))
    start = json.loads((ROOT / "results" / "bench-confirm" / "_baslatma.json").read_text(encoding="utf-8"))
    locks = {}
    for folder, commits in FORECASTS.items():
        for c in commits:
            for n in text("ls-tree", "--name-only", c, folder + "/").splitlines():
                if n.endswith(".npz") and n not in locks:
                    locks[n] = {"kayit": c} | forecast_digest(io.BytesIO(git("show", f"{c}:{n}")))
    return {"ne": "Ön kaydın kilidi ve öngörülerin önceden kaydedilişi: sürüm geçmişinden alınmış özet", "yazildi_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "python": ".".join(map(str, sys.version_info[:2])), "kilit": {"etiket": TAG, "kayit": lock, "an": text("log", "-1", "--format=%cI", lock)},
            "kura": DRAW | {"deger": cfg["kura"]["deger"], "kelime_tohumu": start["veri_tohumu"]},
            "kod_ozeti": json.loads(next((ROOT / "results" / "bench-confirm" / "dose").glob("*_ters.json")).read_text(encoding="utf-8"))["manifest"]["code_sha256"],
            "adimlar": [{"adim": a, "kayit": text("rev-parse", c), "an": text("log", "-1", "--format=%cI", c), "github_utc": g} for a, c, g in STEPS],
            "dosyalar": {n: digests(n, git("show", f"{lock}:{n}")) for n in names},
            "sonraki_kayitlar": [dict(zip(("kayit", "an"), x.split())) for x in text("log", "--reverse", "--format=%H %cI", f"{lock}..HEAD").splitlines()],
            "ongoruler": dict(sorted(locks.items()))}


def _audit_analysis(name: str, then: dict, root: Path) -> str:
    """Arşivdeki özgün dosya eksik, bozuk veya kilitten farklıysa düzeltmeye onay verme."""
    live = root / name
    if not live.is_file() or not (root / ARCHIVE).is_file():
        return GONE
    if sha(live.read_bytes()) != RELEASE_SHA256[name]:
        return CHANGED
    try:
        with zipfile.ZipFile(root / ARCHIVE) as archive:
            if sorted(archive.namelist()) != sorted(RELEASE_SHA256) or archive.getinfo(name).file_size > 1_000_000:
                return CHANGED
            original = archive.read(name)
    except (OSError, zipfile.BadZipFile, RuntimeError, EOFError, zlib.error):
        return CHANGED
    return REVISED if sha(original) == then["sha256"] and digests(name, original) == then else CHANGED


def check(rec: dict, root: Path = ROOT) -> dict:
    """Bugünkü klasörün kayıtla karşılaştırması: kilitli dosyaların durumu ve öngörü dizilerinin aynılığı."""
    files = {n: _audit_analysis(n, d, root) if n in RELEASE_SHA256 and rec.get("kilit", {}).get("etiket") == TAG else compare(n, d, root)
             for n, d in rec.get("dosyalar", {}).items()}
    forecasts = {}
    for n, d in rec.get("ongoruler", {}).items():
        path = root / current_path(n)
        forecasts[n] = GONE if not path.is_file() else SAME if {k: d[k] for k in ("dizi", "sayi", "ozet")} == forecast_digest(path) else CHANGED
    bad = [n for n, s in (files | forecasts).items() if s in (CHANGED, GONE)]
    return {"dosyalar": files, "ongoruler": forecasts, "sorun": bad, "tamam": bool(files) and bool(forecasts) and not bad}


def markdown(rec: dict, now: dict) -> str:
    day = lambda s: dt.datetime.fromisoformat(s).strftime("%d.%m.%Y %H:%M:%S")  # noqa: E731
    count = lambda s: sum(v == s for v in now["dosyalar"].values())  # noqa: E731
    num = lambda n: f"{n:,}".replace(",", ".")  # noqa: E731
    K, D = rec["kilit"], rec["kura"]
    L = ["# Kilit kaydı", "",
         "Betik: `tools/kilit_kaydi.py`; sayfa elle düzenlenmez. Ön kaydı, ayarları ve deney kodunu sonuçlardan önce bir git etiketiyle kilitledim. Bu kayıt, o geçmişten alınmış özettir: "
         "klasör, sürüm geçmişi olmadan da kendi içinde denetlenebilsin diye tutulur.", "",
         f"- **Kilit:** `{K['etiket']}` = `{K['kayit']}` ({day(K['an'])}, Türkiye saati)",
         f"- **Kura:** {D['kaynak']}, tur {D['tur']} (yayın anı {D['yayin_utc']}, kilitten sonra); değer `{D['deger']}`",
         f"- **Kör kelimelerin tohumu:** `{D['kelime_tohumu']}`",
         f"- **Deney kodunun kilit anındaki özeti:** `{rec['kod_ozeti']}` (her sonuç kaydının bildiriminde yazılıdır)", "",
         "## Adımların sırası", "", "| Adım | Sürüm | Kaydedildiği an (Türkiye saati) | GitHub'a gönderildiği an (UTC) |", "|---|---|---|---|"]
    L += [f"| {a['adim']} | `{a['kayit'][:10]}` | {day(a['an'])} | {a['github_utc']} |" for a in rec["adimlar"]]
    arrays, numbers = sum(d["dizi"] for d in rec["ongoruler"].values()), sum(d["sayi"] for d in rec["ongoruler"].values())
    L += ["", "Çalışma notlarında anılan sürümlerin hepsi bu tablodadır.", "", f"Öngörü dizileri: {len(rec['ongoruler'])} hücre, {num(arrays)} dizi, {num(numbers)} sayı. "
          + ("Bugünkü dosyalarda hepsi, düzeltmelerden önce kaydedildiği hâliyle bit bit aynıdır." if all(s == SAME for s in now["ongoruler"].values()) else "**En az biri değişmiş.**"), "",
          "## Kilitli dosyaların bugünkü durumu", "",
          f"Kilitlenen {len(rec['dosyalar'])} dosyanın {count(SAME)} tanesi bayt bayt aynıdır. Deney bittikten sonra belgeleri ve kodun açıklamalarını gözden geçirdim; {count(DOCS)} dosyada yalnız yorum ve "
          f"belge dizgisi, {count(TEXT)} dosyada yalnız metin değişti. Bu dosyaların işlemleri, sayıları ve akışı kilit anındakiyle aynıdır; betik bunu sözdizimi ağacını karşılaştırarak gösterir."
          + (f" **İçeriği değişen dosya: {', '.join(f'`{n}`' for n in now['sorun'])}.**" if now["sorun"] else ""), "",
          "| Dosya | Durum | Kilit anındaki SHA-256 özetinin başı |", "|---|---|---|"]
    L += [f"| `{current_path(n)}` | {s} | `{rec['dosyalar'][n]['sha256'][:16]}` |" for n, s in now["dosyalar"].items()]
    if count(REVISED):
        L += ["", "### Deney sonrası düzeltmeler", "",
              f"`{ARCHIVE}` içinde kilit anındaki iki betiği sakladım. Denetim, özgün dosyaları ön kayıttaki özetlerle, çalışan dosyaları da aşağıdaki özetlerle karşılaştırıyor.",
              "", "- `analysis/doz.py` sabit dizilerde tanımsız kalan sıra uyumunu ve belirleme katsayısını hesaplamıyor. Aynı ondalık sayının tekrarında bile standart sapma yuvarlama nedeniyle sıfırdan büyük çıkabiliyordu.",
              "- `analysis/on_kayit_karar.py` karşılaştırma tablosunu okuduktan sonra CSV dosyasını kapatıyor. Karar kuralları aynı.", "",
              "| Çalışan sürüm | SHA-256 |", "|---|---|"]
        L += [f"| `{name}` | `{digest}` |" for name, digest in RELEASE_SHA256.items()]
    L += ["", f"Ön kayıtta yalnız {EDITED_LINES[0]}. ve {EDITED_LINES[1]}. satır düzenlendi (belgenin nasıl hazırlandığını anlatan satır ve sınırlılıklar maddesinin son cümlesi); hipotezler, eşikler, "
          "kurallar ve ayarlar dahil diğer bütün satırlar aynıdır. Ayar dosyasında kura değeri dolduruldu. Klasörler taşındıktan sonra yalnız ön kayıt yolu eski konumuna eşlenerek karşılaştırılıyor. Diğer alanlarda açıklama satırları ve paketin tek cümlelik tanımı (`pyproject.toml`) bu karşılaştırmada sayılmaz.", "",
          "**Sınırlılık.** Bu kayıt, sürüm geçmişinin özetidir ve onun yerine geçen bağımsız bir kanıt değildir: sıranın kendisini yalnız bu klasördeki kayıtlar anlatır."]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args not in (["yaz"], ["denetle"]):
        raise SystemExit(__doc__)
    if args == ["yaz"]:
        if not (ROOT / ".git").exists():
            raise SystemExit("sürüm geçmişi (.git) bu klasörde yok; kayıt yalnız oradan çıkarılır")
        RECORD.write_text(json.dumps(build(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    rec = read()
    if not rec:
        raise SystemExit(f"{RECORD.relative_to(ROOT)} yok")
    now = check(rec)
    PAGE.write_text(markdown(rec, now), encoding="utf-8")
    kinds = {s: sum(v == s for v in now["dosyalar"].values()) for s in (SAME, DOCS, TEXT, REVISED, CHANGED, GONE)}
    print(f"kilitli dosya: {len(now['dosyalar'])} (" + "; ".join(f"{k}: {v}" for k, v in kinds.items() if v) + f") · öngörü dizileri aynı olan hücre: {sum(s == SAME for s in now['ongoruler'].values())} / {len(now['ongoruler'])}")
    for n in now["sorun"]:
        print(f"  SORUN {n}: {(now['dosyalar'] | now['ongoruler'])[n]}")
    return 0 if now["tamam"] else 1


if __name__ == "__main__":
    sys.exit(main())
