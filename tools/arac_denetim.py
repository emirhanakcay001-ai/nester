"""Aracın sınamasının denetimi: kilitli denetim ve onun yanlış uyardığı kayıtların doğru sınanması.

  python tools/arac_denetim.py

Önce kilitli denetimi (``tools/arac_sinamasi.py denetle``) aynen çalıştırır: kilitten beri değişen dosya var mı, zaman damgası geçerli mi, kayıtlar kör tohumla,
teşhisteki model sürümüyle ve doğru sırayla mı üretilmiş? O betik kilitlidir ve bir eksiği vardır (preregistration/tool/sapmalar.md, Not 1): "yalnız bu biçim" kayıtlarında
yalın düzeltme yeniden koşmaz, aynı düzeltmenin geniş kapsamlı kaydından alınır; zaman damgası da onunla gelir ve kayıttaki öteki evrelerden eskidir. Kilitli
betik bunu "sıra bozuk" sayar. Burada o kayıtlara ayrıca bakılır: kendi evreleri sıralı mı, alınan yalın düzeltme kaynağındakiyle harfi harfine aynı mı,
kaynağın kendisi denetimden geçiyor mu? Üçü de tutuyorsa uyarı düşer, biri tutmuyorsa sorun olarak kalır.

Sınanan kodun kopyası ``preregistration/tool/kilitli_kod.zip`` içindedir. İki şeye daha bakılır: her kaydın kod özeti, arşivdeki kodun özetiyle aynı mı (sınama gerçekten
kilitli kodla mı koştu)? Kilitli bir dosya sınamadan SONRA düzeltildiyse, arşivdeki hâli kilitle aynı mı ve değişiklik ``sapmalar.md`` içinde adıyla yazılı mı?
"""
from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import json
import re
import ssl
import subprocess
import sys
import types
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))
from tools.layout import current_path  # noqa: E402
UYARI, DEGISMIS, EKLENMIS = "evreler beklenen sırada değil", "kilitten sonra değişmiş: ", "kilitten sonra eklenmiş: "


def sertifika(yollar: tuple[str, ...] = ("/etc/ssl/cert.pem", ssl.get_default_verify_paths().cafile or "", "/etc/ssl/certs/ca-certificates.crt", "/etc/pki/tls/certs/ca-bundle.crt")) -> str:
    """Bilgisayardaki kök sertifika dosyası: Mac'te ve Linux'ta yeri başkadır."""
    return next((y for y in yollar if y and Path(y).is_file()), yollar[0])


def _kos(komut: list[str], **k):
    """Kilitli betiğin çağırdığı komut; içinde yazılı Mac sertifika yolu yerine bu bilgisayardaki kullanılır."""
    return subprocess.run([sertifika() if x == "/etc/ssl/cert.pem" else x for x in komut], **k)


def kilitli():
    """Kilitli denetim betiği, modül olarak."""
    s = importlib.util.spec_from_file_location("arac_sinamasi", ROOT / "tools" / "arac_sinamasi.py")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    m.subprocess = types.SimpleNamespace(**{a: getattr(subprocess, a) for a in subprocess.__all__} | {"run": _kos})
    return m


def alinmis(p: Path, sorunlu: set[str], kura_utc: str) -> bool:
    """Kaydın yalın düzeltmesi başka kayıttan mı alınmış ve bu dışında her şey yerinde mi?"""
    r = json.loads(p.read_text(encoding="utf-8"))
    kaynak = r.get("yalin", {}).get("kaynak")
    if not kaynak or kaynak in sorunlu or not (p.parent / kaynak).is_file():
        return False
    k = json.loads((p.parent / kaynak).read_text(encoding="utf-8"))
    ayni_is = all(r["istek"][a] == k["istek"][a] for a in ("kural", "bicim", "yon", "tohum", "kelime")) and r["model"] == k["model"] and r["gorev_ozeti"] == k["gorev_ozeti"]
    z = [r["basladi_utc"], r["ongoru"]["sifir"]["yazildi_utc"], r["ongoru"]["prova"]["yazildi_utc"], r["karar"]["yazildi_utc"], r["duzeltme"]["bitti_utc"], r["sonuc"]["yazildi_utc"]]
    return ayni_is and z == sorted(z) and z[0] >= kura_utc and {a: v for a, v in r["yalin"].items() if a != "kaynak"} == k["yalin"]


def arsiv(yer: Path) -> dict[str, bytes]:
    """Sınanan kodun arşivindeki dosyalar; arşiv yoksa boş."""
    z = yer / "kilitli_kod.zip"
    if not z.is_file():
        return {}
    with zipfile.ZipFile(z) as f:
        return {i.filename: f.read(i) for i in f.infolist()}


def kod_ozeti(dosyalar: dict[str, bytes]) -> str:
    """Kayıtlardaki ``code_sha256`` ile aynı hesap (nester/manifest.py), arşivdeki dosyalardan."""
    h = hashlib.sha256()
    for f in sorted((Path(x) for x in dosyalar if x.startswith("nester/") and x.endswith(".py") and not x.endswith("/report.py"))):
        h.update(str(f).encode() + b"\0" + dosyalar[f.as_posix()] + b"\0")
    return h.hexdigest()[:16]


def sonradan(sorun: list[str], dosyalar: dict[str, bytes], kilit: dict[str, str], not_: str) -> list[str]:
    """Sınamadan sonra bilerek yapılmış ve yazılmış değişiklikler: arşivdeki hâli kilitle aynı, adı sapmalar.md içinde."""
    out = []
    for x in sorun:
        f = x.removeprefix(DEGISMIS).removeprefix(EKLENMIS)
        if f == x or f"`{f}`" not in not_:
            continue
        if x.startswith(EKLENMIS) or (f in dosyalar and hashlib.sha256(dosyalar[f]).hexdigest() == kilit.get(f)):
            out.append(x)
    return out


def released_changes(issues, archive, lock, notes, directory, root):
    """An archived original alone cannot excuse a new, undocumented code change."""
    release = directory / "release.json"
    if not release.exists():
        return []
    hashes = json.loads(release.read_text(encoding="utf-8"))
    accepted = []
    for warning in sonradan(issues, archive, lock, notes):
        name = current_path(warning.partition(": ")[2])
        path = root / name
        if path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == hashes.get(name):
            accepted.append(warning)
    return accepted


def baslik(satir: str) -> str:
    """Kilitli betiğin özet satırı. O betik her uyarıyı "sorun" diye sayar; hangisinin gerçek sorun olduğunu aşağıdaki satırlar söyler."""
    return re.sub(r"(\d+) sorun$", r"kilitli denetimin uyarısı: \1 (nedenleri aşağıda)", satir.rstrip())


def denetle() -> tuple[list[str], list[str]]:
    """(gerçek sorunlar, nedeni bilinen ve doğrulanan uyarılar)."""
    A = kilitli()
    with contextlib.redirect_stdout(io.StringIO()) as satir:
        sorun = A.denetle()
    print(baslik(satir.getvalue()))
    yer = A.KILIT.parent
    dosyalar, kilit = arsiv(yer), json.loads(A.KILIT.read_text(encoding="utf-8")).get("dosyalar", {})
    kok, kura = ROOT / A.ayar()["cikti"], json.loads(A.KILIT.read_text(encoding="utf-8"))["kura"]["yayin_utc"][:19]
    adlar = {x.split(":")[0] for x in sorun}
    dusen = [x for x in sorun if x.endswith(UYARI) and alinmis(kok / x.split(":")[0], adlar, kura)]
    if kilit and not dosyalar:
        sorun.append("kilitli kod arşivi bulunamadı")
    if dosyalar:
        if set(dosyalar) != set(kilit) or any(hashlib.sha256(v).hexdigest() != kilit.get(k) for k, v in dosyalar.items()):
            sorun.append("arşivdeki dosyalar kilitle eşleşmiyor")
        kod = kod_ozeti(dosyalar)
        sorun = sorun + [f"{p.name}: kilitli koddan başka bir kodla üretilmiş" for p in sorted(kok.glob("*_t*.json")) if json.loads(p.read_text(encoding="utf-8"))["bildirim"].get("code_sha256") != kod]
        s = yer / "sapmalar.md"
        notes = s.read_text(encoding="utf-8") if s.is_file() else ""
        dusen += released_changes(sorun, dosyalar, kilit, notes, yer, ROOT)
        if len(list(kok.glob("*_t*.json"))) != len(A.ayar()["hucre"]):
            sorun.append("kayıt sayısı ön kayıttaki hücre sayısından farklı")
    return [x for x in sorun if x not in dusen], dusen


def main() -> int:
    kalan, dusen = denetle()
    if n := sum(x.endswith(UYARI) for x in dusen):
        print(f"{n} kayıtta yalın düzeltme geniş kapsamlı kayıttan alındı; zamanı ve sayıları onunla aynı (preregistration/tool/sapmalar.md, Not 1)")
    if d := [x.partition(": ")[2] for x in dusen if not x.endswith(UYARI)]:
        print(f"sınamadan sonra değişen dosyalar: {', '.join(d)}; özgün arşiv ve güncel sürüm özetleri denetlendi (preregistration/tool/sapmalar.md)")
    print("\n".join(kalan) if kalan else "denetim geçti: sorun yok")
    return 1 if kalan else 0


if __name__ == "__main__":
    sys.exit(main())
