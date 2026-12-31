"""Colab'da deney çalıştırma yardımcısı (resmî ``colab`` CLI'ını kullanır).

  python tools/colab.py baslat [--gpu T4] [--yuksek]   makine açar (--yuksek: çok bellek ve çekirdek), kodu yükler ve kurar
  python tools/colab.py hazirla                        açık makineyi hazırlar (yükle + kuyruk işçisi)
  python tools/colab.py ekle "python experiments/..."  komutu sıraya koyar (öncekiler bitince başlar)
  python tools/colab.py kosut N                        aynı anda N komut koşar (olağan 1; büyük ekran kartında birkaç hücre yan yana sığar)
  python tools/colab.py yukle                          kodun son hâlini yeniden yükler
  python tools/colab.py kayit                          bu bilgisayardaki sürümü (git HEAD) makineye bildirir: sonraki koşular bildirimlerine onu yazar
  python tools/colab.py sonuc results/dev/KLASOR ...   eldeki sonuçları makineye yükler (yeni makinede: bitmiş hücreler yeniden koşmasın)
  python tools/colab.py sira DOSYA                     kuyruğun başlamamış kısmını dosyadaki komutlarla değiştirir
  python tools/colab.py bak [SATIR]                    günlüğün sonunu ve GPU durumunu gösterir
  python tools/colab.py al                             results/ klasörünü bu bilgisayara indirir
  python tools/colab.py nobet [--komut N] [--kapat] [--aralik SN]   canlı tutar, ara ara indirir; N komut (ya da hepsi) bitince döner
  python tools/colab.py kapat                          makineyi kapatır; birim harcaması durur
  python tools/colab.py boluk DOSYA "9:3,3:2,3:1" [BİTEN]   dosyadaki komutları bölük bölük sıraya koyar (ilk 9 üçer üçer, sonraki 3 ikişer, son 3 tek tek);
                                                         her bölük bitmeden sonraki başlamaz (büyük modeller küçüklerle aynı anda belleğe girmesin)
  python tools/colab.py bekle --gpu A100 [--deneme N] [--aralik SN] [--emniyet DK] [--yuksek]
                                                         kart verilene dek aralıklarla yeniden dener (yoğun saatte A100 saatlerce verilmeyebilir; beklerken
                                                         birim harcanmaz), verilince hazırlar ve kartın istenen kart olduğunu denetler
  python tools/colab.py bekle --secenekler "A100:yuksek,A100" [...]
                                                         birden çok seçeneği sırayla dener (":yuksek" = yüksek bellekli biçim; ayrı bir kapasite havuzudur),
                                                         ilk verilende durur. H100'ün tek biçimi vardır: ":yuksek" ile istenirse Colab "quota or entitlement" der
  python tools/colab.py emniyet --dakika DK | --iptal  hazır makine DK dakika sonra hâlâ hiç komut almamışsa kapatır (başına geçen olmadıysa boşta birim
                                                         yanmasın); --iptal bu bekçiyi durdurur
"""
from __future__ import annotations

import base64
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLAB = os.environ.get("COLAB", str(Path.home() / ".local/bin/colab"))
NAME = os.environ.get("COLAB_AD", "nester")  # ikinci makine: COLAB_AD=nester2 python tools/colab.py baslat …
KEEP = ("nester", "experiments", "analysis", "data", "tests", "pyproject.toml")

# Uzak makinedeki kuyruk işçisi: sira.txt'deki komutları sırayla başlatır; kosut.txt'deki sayı kadarını AYNI ANDA çalıştırır (olağan 1).
# Her komutun çıktısı gunluk/<sıra>.log dosyasına akar; komut bitince tamamı kosu.log'a eklenir ve "CIKIS <kod>" satırı yazılır.
# baslayan.txt: şimdiye dek başlatılan komut sayısı (kuyruğun başlamamış kısmını güvenle değiştirebilmek için).
def worker_code(base: str = "/content/p") -> str:
    """Makinede çalışan işçinin kodu: sıradaki komutları birer birer (ya da yan yana) koşar."""
    return f"""
import subprocess, time, os
from pathlib import Path
B = {base!r}
done, running = 0, {{}}
os.makedirs(B + '/gunluk', exist_ok=True)
while True:
    q = Path(B + '/sira.txt').read_text().splitlines() if os.path.exists(B + '/sira.txt') else []
    try:
        k = max(1, int(Path(B + '/kosut.txt').read_text().strip()))
    except Exception:
        k = 1
    for i, (p, f) in list(running.items()):
        c = p.poll()
        if c is not None:
            f.close()
            with open(B + f'/gunluk/{{i}}.log', 'a') as h:
                h.write(f'CIKIS {{c}}\\n')
            with open(B + '/kosu.log', 'a') as g:
                g.write(Path(B + f'/gunluk/{{i}}.log').read_text())
            del running[i]
    while done < len(q) and len(running) < k:
        f = open(B + f'/gunluk/{{done}}.log', 'w')
        f.write(f'>>> {{q[done]}}\\n')
        f.flush()
        running[done] = (subprocess.Popen(q[done], shell=True, cwd=B, stdout=f, stderr=subprocess.STDOUT), f)
        done += 1
        Path(B + '/baslayan.txt').write_text(str(done))
    time.sleep(2)
"""


WORKER = worker_code()


def cli(*args: str, stdin: str | None = None, timeout: int = 300) -> str:
    """``colab`` komutunu çalıştırır; bağlantı takılırsa yeniden dener."""
    for left in (2, 1, 0):  # bağlantı takılırsa yeniden dene
        try:
            r = subprocess.run([COLAB, *args], input=stdin or "", capture_output=True, text=True, timeout=timeout)
            break
        except subprocess.TimeoutExpired:
            if not left or args[0] == "new":
                raise SystemExit(f"colab {args[0]}: {timeout} sn içinde yanıt yok")
    if r.returncode:
        raise SystemExit(f"colab {args[0]} başarısız: {(r.stdout + r.stderr).strip()[-600:]}")
    return r.stdout


def remote(code: str, timeout: int = 120) -> str:
    """Makinede kısa bir Python parçası çalıştırır."""
    return cli("exec", "-s", NAME, "--timeout", str(timeout), stdin=code, timeout=timeout + 15)


def upload_code() -> None:
    """Proje kodunu paketleyip makineye yükler."""
    with tempfile.TemporaryDirectory() as d:
        pack = Path(d) / "p.tgz"
        with tarfile.open(pack, "w:gz") as t:
            for k in KEEP:
                t.add(ROOT / k, k, filter=lambda i: None if "__pycache__" in i.name or i.name.endswith(".DS_Store") else i)
        cli("upload", "-s", NAME, str(pack), "/content/p.tgz")
    print(remote("import subprocess\nprint(subprocess.run('mkdir -p /content/p/results && tar -xzf /content/p.tgz -C /content/p && "
                 "cd /content/p && pip install -q --no-deps -e . 2>&1 | tail -1; echo yuklendi', shell=True, capture_output=True, text=True).stdout)", 180).strip())
    print("sürüm:", (tell_head() or "bildirilmedi")[:12])


def head_code(commit: str, base: str = "/content/p") -> str:
    """Uzakta çalışan kod: yüklenen kodun sürümünü makineye bildirir.

    Uzak makinede sürüm geçmişi yoktur. Koşuların bildirimi sürümü ``git rev-parse HEAD`` ile sorar (nester/manifest.py); cevap verebilsin diye yalnız sürümün
    özetini taşıyan en küçük ``.git`` klasörü kurulur (nesneler taşınmaz). Böylece her sonuç kaydı hangi sürümün koduyla koştuğunu yazar; "öngörü kaydedildi,
    düzeltme sonra koştu" sırası saatle değil sürüm zinciriyle gösterilebilir (analysis/kilit_denetim.py).
    """
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("sürüm 40 haneli özet olmalı")
    return (f"import os, subprocess\ng = {base!r} + '/.git'\nos.makedirs(g + '/objects', exist_ok=True)\nos.makedirs(g + '/refs', exist_ok=True)\n"
            f"with open(g + '/HEAD.tmp', 'w') as f: f.write('{commit}\\n')\nos.replace(g + '/HEAD.tmp', g + '/HEAD')\n"
            f"print('KAYIT', subprocess.run(['git', 'rev-parse', 'HEAD'], cwd={base!r}, capture_output=True, text=True).stdout.strip())")


def tell_head() -> str:
    """Bu bilgisayardaki sürümü (HEAD) uzak makineye bildirir; makinenin geri okuduğu özeti döndürür. Kaydedilmemiş kod değişikliği varsa uyarır.
    Klasörde sürüm geçmişi yoksa bir şey bildirmez ve boş dizgi döndürür: koşuların bildiriminde sürüm boş kalır, kod özeti yine yazılır."""
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    if not commit:
        print("sürüm geçmişi yok: koşuların bildirimine sürüm yazılmayacak (kod özeti yazılır)")
        return ""
    dirty = subprocess.run(["git", "status", "--porcelain", "--", *KEEP], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    if dirty:
        print(f"UYARI: kaydedilmemiş kod değişikliği var ({len(dirty.splitlines())} dosya); bildirime yazılacak sürüm yüklenen kodu tam anlatmaz. Önce kaydet (git commit).")
    m = re.search(r"KAYIT ([0-9a-f]{40})", remote(head_code(commit), 40))
    if not m or m.group(1) != commit:
        raise SystemExit("sürüm uzak makineye yazılamadı")
    return commit


SKIP = (".png", ".html", ".md", ".DS_Store", ".tmp", ".tmp.npz")  # sonuç yüklerken taşınmayanlar (görseller, raporlar, yarım dosyalar)
# Çözümlemenin türettiği dosyalar: makinede gerekmez (büyüktürler; yeniden üretilirler). DİKKAT: sınama takımının durum dosyaları (_session.json, _base.npz)
# türetilmiş DEĞİLDİR; onlar gitmezse yeni makinede biten işler baştan koşar. Bu yüzden "_" ile başlayan her dosya değil, yalnız adı sayılanlar atlanır.
DERIVED = ("doz_", "kilitli_", "tarif_", "onarim_", "k7_ozet", "_esdeger", "_baslatma")


def result_files(dirs: list[str]) -> list[Path]:
    """Makineye taşınacak sonuç dosyaları: yalnız ``results/`` altındaki hücre kayıtları (türetilmiş dosyalar, görseller ve raporlar hariç)."""
    out: list[Path] = []
    for x in dirs:
        p = (ROOT / x).resolve()
        if not p.is_dir() or (ROOT / "results").resolve() not in p.parents:
            raise SystemExit(f"{x}: results/ altında bir klasör değil")
        out += sorted(q for q in p.rglob("*") if q.is_file() and not q.name.endswith(SKIP) and not q.name.startswith(DERIVED))
    return out


def chunks(files: list[Path], limit: int = 8_000_000) -> list[list[Path]]:
    """Dosyaları, toplamı ``limit`` baytı aşmayan paketlere böler (tek büyük yükleme 25 Aralık'ta zaman aşımına uğradı)."""
    out: list[list[Path]] = [[]]
    size = 0
    for f in files:
        n = f.stat().st_size
        if out[-1] and size + n > limit:
            out.append([])
            size = 0
        out[-1].append(f)
        size += n
    return [c for c in out if c]


def pack_results(files: list[Path], pack: Path) -> list[str]:
    """Dosyaları proje köküne göreli adlarıyla tek pakete koyar; dönen: paketteki adlar."""
    names = [str(f.relative_to(ROOT.resolve())) for f in files]
    with tarfile.open(pack, "w:gz") as t:
        for f, n in zip(files, names):
            t.add(f, n)
    return names


def upload_results(dirs: list[str]) -> None:
    """Eldeki sonuçları makineye yükler: orada bitmiş hücreler yeniden koşmaz (yeni makinede kuyruğu başlatmadan ÖNCE). Küçük paketler hâlinde gider."""
    files = result_files(dirs)
    with tempfile.TemporaryDirectory() as d:
        for i, part in enumerate(chunks(files)):
            pack_results(part, Path(d) / "r.tgz")
            cli("upload", "-s", NAME, f"{d}/r.tgz", "/content/r.tgz")
            remote("import subprocess\nsubprocess.run('mkdir -p /content/p && tar -xzf /content/r.tgz -C /content/p', shell=True, check=True)", 120)
            print(f"paket {i + 1}: {len(part)} dosya")
    print(remote("import subprocess\nprint(subprocess.run('find /content/p/results -type f | wc -l', shell=True, capture_output=True, text=True).stdout)", 60).strip(), f"dosya makinede ({len(files)} dosya yüklendi)")


def queue_code(lines: list[str], base: str = "/content/p") -> str:
    """Uzakta çalışan kod: kuyruğun BAŞLAMAMIŞ kısmını ``lines`` ile değiştirir; başlamış komutların satırlarına dokunmaz (dosya tek hamlede yer değiştirir)."""
    c = base64.b64encode(("\n".join(lines) + "\n").encode()).decode() if lines else ""
    return (f"import base64, os\nfrom pathlib import Path\nq = {base!r} + '/'\n"
            "n = int(Path(q + 'baslayan.txt').read_text().strip() or 0) if os.path.exists(q + 'baslayan.txt') else 0\n"
            "old = Path(q + 'sira.txt').read_text().splitlines() if os.path.exists(q + 'sira.txt') else []\n"
            f"new = base64.b64decode('{c}').decode().splitlines()\n"
            "Path(q + 'sira.tmp').write_text(''.join(x + '\\n' for x in old[:n] + new))\n"
            "os.replace(q + 'sira.tmp', q + 'sira.txt')\n"
            "print('KUYRUK', n, len(new))")


def setup() -> None:
    """Kodu yükle, kur ve kuyruk işçisini başlat (işçi zaten varsa ikinci kez başlatmaz)."""
    remote("print('uyandi')", 45)  # çekirdeğin hazır olduğunu gör
    upload_code()
    w = base64.b64encode(WORKER.encode()).decode()
    print(remote("import subprocess, base64, os\n"
                 f"with open('/content/isci.py', 'wb') as f: f.write(base64.b64decode('{w}'))\n"
                 "run = subprocess.run(['pgrep', '-f', '/content/isci.py'], capture_output=True).returncode == 0\n"
                 "None if run else subprocess.Popen(['python', '/content/isci.py'], start_new_session=True, env={**os.environ, 'HF_HUB_DISABLE_PROGRESS_BARS': '1', "
                 "'PYTHONUNBUFFERED': '1', 'PYTHONPATH': '/content/p'})\nprint('makine hazır')", 60).strip())


def fetch() -> list[str]:
    """Makinedeki sonuçları indirip ``results/`` altına açar; dosya adlarını döndürür."""
    log = "kosu.log" if NAME == "nester" else f"kosu_{NAME}.log"  # ikinci bir oturumun günlüğü birincininkinin üstüne yazılmasın
    remote(f"import subprocess\nsubprocess.run('cd /content/p && (cp kosu.log results/{log} 2>/dev/null; true) && tar -czf /content/s.tgz results', shell=True)", 90)
    with tempfile.TemporaryDirectory() as d:
        cli("download", "-s", NAME, "/content/s.tgz", f"{d}/s.tgz")
        with tarfile.open(f"{d}/s.tgz") as t:
            t.extractall(ROOT, filter="data")
            names = [m.name for m in t.getmembers() if m.isfile()]
    # Uzakta yeniden denenmek üzere listeye alınmış (_altyapi_hatalari.jsonl) hata kayıtlarının eski kopyası burada kalmasın.
    log = ROOT / "results" / "bench-dev" / "_altyapi_hatalari.jsonl"
    retried = {json.loads(x)["dosya"] for x in log.read_text(encoding="utf-8").splitlines()} if log.exists() else set()
    for f in retried:
        if f"results/bench-dev/{f}" not in names:
            (log.parent / f).unlink(missing_ok=True)
    return names


def poll_code(base: str = "/content/p") -> str:
    """Uzakta çalışan sayaç: biten komut sayısı ve kuyruğun boyu. İlk komut bitene dek kosu.log yoktur; o zaman biten 0'dır."""
    return (f"import os\nq = {base!r} + '/'\n"
            "d = t = 0\n"
            "if os.path.exists(q + 'kosu.log'):\n"
            "    with open(q + 'kosu.log', errors='ignore') as f: d = sum(l.startswith('CIKIS') for l in f)\n"
            "if os.path.exists(q + 'sira.txt'):\n"
            "    with open(q + 'sira.txt') as f: t = sum(1 for l in f if l.strip())\n"
            "print('SAY', d, t)")


def parse_poll(r: str) -> tuple[int, int]:
    """Sayaç çıktısından (biten, toplam). Çıktı beklenen biçimde değilse ValueError."""
    m = re.search(r"SAY (\d+) (\d+)", r)
    if not m:
        raise ValueError(f"sayaç okunamadı: {r[-200:]!r}")
    return int(m.group(1)), int(m.group(2))


def watch(n: int | None, close: bool, every: int = 600) -> None:
    """Nöbet: makineyi canlı tutar (çekirdek boşta kalırsa Colab kapatır), ``every`` saniyede bir (olağan: 10 dakika) sonuçları indirir.

    ``n`` verilirse n komut bitince, verilmezse kuyruk boşalınca döner. ``close``: dönmeden makineyi kapatır.
    """
    t, miss = time.time(), 0
    while True:
        try:
            done, total = parse_poll(remote(poll_code(), 45))
            miss = 0
        except (SystemExit, ValueError) as e:
            miss += 1
            if miss > 10:
                raise SystemExit(f"makineden 10 kez yanıt alınamadı ({str(e)[:160]}); en son indirilen sonuçlar bu bilgisayarda")
            time.sleep(60)
            continue
        if done >= (n or total):
            break
        if time.time() - t > every:
            try:
                fetch()
                t = time.time()
            except SystemExit:
                pass
        time.sleep(60)
    print(f"{done}/{total} komut bitti; {len(fetch())} dosya indirildi")
    if close:
        print(cli("stop", "-s", NAME).strip().splitlines()[-1])


CARDS = {"T4": "T4", "L4": "L4", "A100": "A100", "H100": "H100"}  # istenen kart → nvidia-smi adında aranan parça (G4'ün adı burada bilinmiyor: denetlenmez, yazılır)
GUARD = "emniyet --dakika"  # boşta kapatan bekçinin komut satırındaki işareti (--iptal bununla bulur)


def assigned() -> bool:
    """Bu hesapta açık bir makine var mı? (``colab usage`` çıktısından; okunamazsa SystemExit)"""
    m = re.search(r"Active assignments:\s*(\d+)", cli("usage", timeout=40))
    if not m:
        raise SystemExit("colab usage: açık makine sayısı okunamadı")
    return int(m.group(1)) > 0


def mine() -> bool:
    """Açık makine bu aracın oturumu mu (``NAME``)? Araç "oturum bulunamadı" diyorsa hayır: hesapta başkasının açtığı bir oturum vardır
    (ör. tarayıcıda açık bir Colab defteri). Başka bir nedenle yanıt alınamazsa (çekirdek henüz hazır değil) oturum bu aracın sayılır."""
    try:
        remote("print('uyandi')", 45)
        return True
    except SystemExit as e:
        return "not found" not in str(e).lower()


def gpu_name() -> str:
    """Açık makinedeki ekran kartının adı ve belleği (nvidia-smi); okunamazsa boş dizgi."""
    m = re.search(r"KART (.*)", remote("import subprocess\nprint('KART', subprocess.run(['nvidia-smi', '--query-gpu=name,memory.total', '--format=csv,noheader'], "
                                       "capture_output=True, text=True).stdout.strip())", 45))
    return m.group(1).strip() if m else ""


def parse_options(spec: str) -> list[tuple[str, bool]]:
    """``"A100:yuksek,A100,H100"`` → [("A100", True), ("A100", False), ("H100", False)]. Boş ya da anlaşılmayan tanımda SystemExit."""
    out = []
    for part in spec.split(","):
        name, _, shape = part.strip().partition(":")
        if not name or shape not in ("", "yuksek"):
            raise SystemExit(f"seçenek anlaşılmadı: {part.strip()!r} (ör. A100:yuksek,A100,H100)")
        out.append((name, shape == "yuksek"))
    return out


def ready(gpu: str | list[str], sleep=time.sleep) -> str:
    """Açık makineyi hazırlar (üç deneme: çekirdek ilk dakikada yanıt vermeyebilir) ve kartın istenen kart olduğunu denetler; kartın adını döndürür.

    ``gpu`` bir liste ise kart onlardan biri olmalıdır (önceden açık bir makine birkaç seçenekle beklenirken).
    """
    for left in (2, 1, 0):
        try:
            setup()
            break
        except SystemExit as e:
            if not left:
                raise SystemExit(f"makine açık ama hazırlanamadı ({str(e)[-200:]}); boşta birim harcıyor: `hazirla` ya da `kapat`")
            sleep(60)
    asked = [gpu] if isinstance(gpu, str) else list(gpu)
    name, wants = gpu_name(), [CARDS.get(g.upper()) for g in asked]
    if all(wants) and not any(w in name.upper() for w in wants):  # adı bilinmeyen kart (G4) seçenekler arasındaysa denetlenemez
        raise SystemExit(f"açık makinedeki kart {name!r}; istenen {' ya da '.join(asked)}. Makine açık kaldı: `kapat` ya da bu kartla sürdür")
    return name


def wait_for(gpu: str, tries: int, every: int, high: bool = False, guard: float = 0.0, sleep=time.sleep, spawn=subprocess.Popen) -> tuple[int, str]:
    """Kart verilene dek ``every`` saniyede bir yeniden dener; verilince makineyi hazırlar. (kaçıncı denemede verildi, kartın adı) döndürür.

    Yoğun saatlerde A100 saatlerce verilmeyebilir ("HTTP 503 while allocating"); bu sırada birim harcanmaz. Makine zaten açıksa yenisini istemez
    (bir önceki istek zaman aşımına uğrayıp yine de makine açmış olabilir), yalnız hazırlar. ``guard`` > 0 ise makine açıldıktan sonra, hazırlık
    başarısız olsa bile, onu ``guard`` dakika sonra boştaysa kapatan ayrı bir süreç başlatılır (``idle_guard``).
    """
    i, name, _ = wait_any([(gpu, high)], tries, every, guard, sleep, spawn)
    return i, name


def wait_any(options: list[tuple[str, bool]], tries: int, every: int, guard: float = 0.0, sleep=time.sleep, spawn=subprocess.Popen) -> tuple[int, str, tuple[str, bool] | None]:
    """``wait_for``'un birden çok seçenekli hâli: her denemede sıradaki seçeneği (kart, yüksek bellek mi) ister; ilk verilende durur.

    Dönen: (kaçıncı denemede, kartın adı, verilen seçenek). Makine istekten önce açıksa seçenek ``None``'dır ve kartın seçeneklerden biri olması
    yeter. Kapasite havuzları ayrıdır: A100'ün olağan biçimi verilmezken yüksek bellekli biçimi verilebilir; ikisini sırayla denemek için.

    Hesapta bu araçla açılmamış bir oturum varsa (ör. tarayıcıda açılmış bir defter) nöbet durmaz: o oturuma dokunmaz, istek de yapmaz
    (hesap aynı anda tek oturum veriyor); dakikada bir yeniden bakar ve oturum kapanınca kaldığı yerden sürer. Bu bekleyiş deneme sayısından düşmez.
    """
    if tries < 1 or not options:
        raise SystemExit("deneme sayısı en az 1 olmalı ve en az bir seçenek verilmeli")
    label = lambda o: o[0] + (" yüksek bellek" if o[1] else "")  # noqa: E731
    asked = " / ".join(label(o) for o in options)
    got, i, foreign, blind = None, 0, 0, 0
    while i < tries:
        try:
            busy = assigned()
            blind = 0
        except SystemExit as e:  # hesap bir an okunamadı: istek yapmadan yeniden bak (art arda 20 kez okunamazsa dur)
            blind += 1
            if blind > 20:
                raise SystemExit(f"hesap 20 kez okunamadı ({str(e)[-120:]}); nöbet durdu")
            sleep(max(every, 30))
            continue
        if busy:
            if mine():  # bu aracın oturumu zaten açık (önceki istek zaman aşımına uğrayıp yine de açmış olabilir): yenisi istenmez
                break
            if foreign % 10 == 0:  # başkasının oturumu: kapatılmaz, yenisi de istenemez (hesap aynı anda tek oturum veriyor); kapanması beklenir
                print(f"{time.strftime('%H:%M:%S')}: hesapta bu araçla açılmamış bir oturum açık (ör. tarayıcıdaki bir Colab defteri); istek yapılmadı, kapanması bekleniyor", flush=True)
            foreign += 1
            sleep(max(every, 60))
            continue
        foreign, i = 0, i + 1
        o = options[(i - 1) % len(options)]
        try:
            cli("new", "-s", NAME, "--gpu", o[0], *(["--high-mem"] if o[1] else []))
            got = o
            break
        except SystemExit as e:
            why = re.sub(r"\s+", " ", str(e))
            which = f" [{label(o)}]" if len(options) > 1 else ""
            print(f"deneme {i}/{tries} {time.strftime('%H:%M:%S')}{which}: {(re.search(r'HTTP .*?[.]', why) or re.search(r'.{0,150}$', why)).group(0)}", flush=True)
            if i < tries:
                sleep(every)
    else:  # hiçbir deneme başarıyla dönmedi; yine de son isteğin makine açıp açmadığına bak ("verilmedi" demeden önce)
        try:
            state = assigned()
        except SystemExit:
            raise SystemExit(f"{tries} denemede {asked} verilmedi; açık makine olup olmadığı okunamadı: `colab usage` ile bak")
        if not state:
            raise SystemExit(f"{tries} denemede {asked} verilmedi; makine açılmadı, birim harcanmadı")
    try:
        return i, ready(got[0] if got else [o[0] for o in options], sleep), got
    finally:
        if guard > 0:
            spawn([sys.executable, str(Path(__file__).resolve()), *GUARD.split(), str(guard)], start_new_session=True, cwd=ROOT,
                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def idle_guard(minutes: float, sleep=time.sleep) -> str:
    """Hazır makine ``minutes`` dakika sonra hâlâ hiç komut almamışsa kapatır: başına geçen olmadıysa boşta birim yanmasın (A100 saatte 9,59 birim).

    Süre boyunca makineye dokunmaz (komut kanalı tektir); sonunda kuyruğa bakar. Kuyrukta komut varsa ya da makine üç yoklamada yanıt vermediyse
    (başka bir komutla meşgul olabilir) kapatmaz. Ne yaptığını döndürür.
    """
    sleep(minutes * 60)
    for left in (2, 1, 0):
        try:
            total = parse_poll(remote(poll_code(), 45))[1]
            break
        except (SystemExit, ValueError):
            if not left:
                return "makine yanıt vermedi; kapatılmadı"
            sleep(60)
    if total:
        return f"kuyrukta {total} komut var; kapatılmadı"
    return "makine boşta kaldı; " + cli("stop", "-s", NAME).strip().splitlines()[-1]


def run_blocks(cmds: list[str], spec: str, done: int = 0, every: int = 180) -> int:
    """Komutları sıraya bölük bölük koyar: ``spec`` "9:3,3:2,3:1" = ilk 9 komut üçer üçer, sonraki 3 ikişer, son 3 tek tek.

    Her bölükte yan yana koşu sayısı ayarlanır, komutlar sıraya eklenir ve o bölüğün hepsi bitene dek beklenir (``watch``; ara ara sonuç indirir):
    büyük modeller küçüklerle aynı anda belleğe girmesin. ``done``: makinede bu çağrıdan önce bitmiş komut sayısı (sayaç makine açıldığından beri
    birikir). Dönen: biten toplam komut sayısı. Makineyi kapatmaz.
    """
    parts = [tuple(int(v) for v in b.split(":")) for b in spec.split(",")]
    if any(len(b) != 2 or b[0] < 1 or b[1] < 1 for b in parts) or sum(b[0] for b in parts) != len(cmds):
        raise SystemExit(f"bölükler ({spec}) {len(cmds)} komutla uyuşmuyor")
    i = 0
    for n, k in parts:
        remote(f"with open('/content/p/kosut.txt', 'w') as f: f.write('{k}')\nwith open('/content/p/kosut.txt') as f: print('koşut:', f.read())", 40)
        for c in cmds[i:i + n]:
            b = base64.b64encode((c + "\n").encode()).decode()
            remote(f"import base64\nwith open('/content/p/sira.txt', 'ab') as f: f.write(base64.b64decode('{b}'))\nprint('eklendi')", 60)
        i, done = i + n, done + n
        print(f"bölük: {n} komut, yan yana {k}; {done}. komut bitene dek bekleniyor ({time.strftime('%H:%M:%S')})", flush=True)
        watch(done, False, every)
    return done


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == "baslat":
        cli("new", "-s", NAME, "--gpu", rest[rest.index("--gpu") + 1] if "--gpu" in rest else "T4", *(["--high-mem"] if "--yuksek" in rest else []))
        setup()
    elif cmd == "hazirla":
        setup()
    elif cmd == "ekle":
        c = base64.b64encode((rest[0] + "\n").encode()).decode()
        print(remote(f"import base64\nwith open('/content/p/sira.txt', 'ab') as f: f.write(base64.b64decode('{c}'))\nwith open('/content/p/sira.txt') as f: print(f.read())").strip())
    elif cmd == "yukle":
        upload_code()
    elif cmd == "kayit":
        print("uzak makineye bildirilen sürüm:", tell_head() or "yok")
    elif cmd == "sonuc":  # python tools/colab.py sonuc results/dev/k7_dose_full [...]
        upload_results(rest)
    elif cmd == "sira":  # python tools/colab.py sira komutlar.txt
        m = re.search(r"KUYRUK (\d+) (\d+)", remote(queue_code([x for x in Path(rest[0]).read_text().splitlines() if x.strip()]), 60))
        print(f"başlamış {m.group(1)} satır korundu; ardına {m.group(2)} satır yazıldı" if m else "kuyruk yazılamadı")
    elif cmd == "bak":
        n = int(rest[0]) if rest else 25
        print(remote("import subprocess\nprint(subprocess.run('grep -v -i -e warn -e clean_up -e \"Loading weights\" -e UNEXPECTED /content/p/kosu.log | tail -"
                     f"{n}; echo --- süren; for f in $(ls -t /content/p/gunluk/*.log 2>/dev/null | head -8); do grep -q ^CIKIS $f || (head -1 $f | cut -c1-150; grep -v -i -e warn -e Loading $f | tail -1 | cut -c1-150); done; "
                     "nvidia-smi --query-gpu=memory.used,utilization.gpu,power.draw --format=csv,noheader', shell=True, capture_output=True, text=True).stdout)", 60).rstrip())
    elif cmd == "kosut":  # aynı anda kaç komut koşsun (büyük ekran kartlarında birkaç hücre yan yana sığar)
        print(remote(f"with open('/content/p/kosut.txt', 'w') as f: f.write('{int(rest[0])}')\nwith open('/content/p/kosut.txt') as f: print('koşut:', f.read())", 40).strip())
    elif cmd == "al":
        print("\n".join(fetch()))
    elif cmd == "nobet":
        watch(int(rest[rest.index("--komut") + 1]) if "--komut" in rest else None, "--kapat" in rest, int(rest[rest.index("--aralik") + 1]) if "--aralik" in rest else 600)
    elif cmd == "kapat":
        print(cli("stop", "-s", NAME).strip().splitlines()[-1])
    elif cmd == "boluk":  # python tools/colab.py boluk komutlar.txt "9:3,3:2,3:1" [önce biten komut sayısı]
        lines = [x for x in Path(rest[0]).read_text(encoding="utf-8").splitlines() if x.strip()]
        print(f"bölüklerin hepsi bitti: makinede biten komut {run_blocks(lines, rest[1], int(rest[2]) if len(rest) > 2 else 0)}", flush=True)
    elif cmd == "bekle":
        opt = lambda k, d: rest[rest.index(k) + 1] if k in rest else d  # noqa: E731
        options = parse_options(opt("--secenekler", "")) if "--secenekler" in rest else [(opt("--gpu", "A100"), "--yuksek" in rest)]
        n, name, got = wait_any(options, int(opt("--deneme", 200)), int(opt("--aralik", 300)), float(opt("--emniyet", 0)))
        given = "önceden açık makine" if got is None else got[0] + (", yüksek bellekli biçim" if got[1] else ", olağan biçim")
        print(f"MAKİNE HAZIR: {name} ({given}; {n}. deneme, {time.strftime('%H:%M:%S')})", flush=True)
    elif cmd == "emniyet":
        if "--iptal" in rest:
            r = subprocess.run(["pkill", "-f", f"colab.py {GUARD}"]).returncode
            print("boşta kapatan bekçi durduruldu" if r == 0 else "çalışan bekçi yok")
        else:
            out = idle_guard(float(rest[rest.index("--dakika") + 1]))
            with open(ROOT / "results" / "colab_emniyet.log", "a", encoding="utf-8") as f:
                f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {out}\n")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
