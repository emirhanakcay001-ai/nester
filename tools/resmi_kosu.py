"""Doğrulayıcı deneyin koşu yardımcısı: resmî aracın yazdığı komutları, ön kayıttaki yan yana koşu düzeniyle açık Colab makinesinin sırasına koyar.

Yeni bir şey hesaplamaz ve hiçbir ayarı değiştirmez; elle yapıldığında yanlış yapılabilecek dört işi tek yerde toplar:
  1. Komutlar resmî araçtan alınır (``tools/resmi_deney.py baslat`` ya da ``egit`` çıktısı); elle yazılmaz.
  2. Yan yana koşu sayısı ön kayıttaki cümleden gelir (``preregistration/on_kayit.md``, Donanım): küçük modeller üçer üçer, salamandra-2b ikişer, Qwen3-4B tek başına.
  3. Sıraya koymadan önce makinenin sayacı okunur: süren komut varsa durur (iki kuyruk aynı hücreye girmesin).
  4. Qwen3-4B'nin ikinci evresinden önce hesaptaki birim okunur; ön kayıttaki eşikten (8 birim) azsa o bölük sıraya konmaz ve ne yapılacağı yazılır.

  python tools/resmi_kosu.py bolukler DOSYA            dosyadaki komutlar için bölük tanımını yazar (ör. 9:3,3:2,3:1); makineye dokunmaz
  python tools/resmi_kosu.py evre1 --kim otomatik     baslat → sürümü makineye bildir → öngörü komutlarını bölük bölük koştur → kayıtları say
  python tools/resmi_kosu.py evre2 --kim otomatik     egit → sürümü makineye bildir → düzeltme komutlarını bölük bölük koştur (birim kuralıyla)
  python tools/resmi_kosu.py evre2 --kim otomatik --surdur N   kesilen evreyi sürdürür: ilk N komut bitmişti; kalanlar başlatma kaydından (resmî aracın yazdığı
                                                         liste) aynen alınır, resmî araç yeniden çağrılmaz. Yardımcı bir bağlantı hatasıyla durursa kullanılır.

İki evre arasında öngörüler git ile kaydedilir (resmî aracın yazdığı ``git`` satırı); bu betik onu yapmaz, kapı da ``egit`` adımındadır.
"""
from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Ön kayıt, Donanım: "Küçük modellerin hücreleri üçer üçer yan yana, salamandra-2b ikişer, Qwen3-4B tek başına koşar."
WIDTH = {"BSC-LT/salamandra-2b": 2, "Qwen/Qwen3-4B-Base": 1}
DEFAULT_WIDTH = 3
START = ROOT / "results" / "bench-confirm" / "_baslatma.json"  # resmî aracın başlatma kaydı: iki evrenin komutları burada yazılıdır
MIN_UNITS, GATED = 8.0, "Qwen/Qwen3-4B-Base"  # ön kayıt bölüm 9: bu modelin 2. evresi, başlayacağı anda hesapta en az 8 birim varsa koşar


def load(name: str):
    """Bir betiği modül olarak yükler."""
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def width(cmd: str) -> int:
    """Bir komutun yan yana koşu sayısı: komuttaki modelin ön kayıttaki düzeni (adı geçmeyen model: 3)."""
    m = re.search(r"--models? (\S+)", cmd)
    return WIDTH.get(m.group(1), DEFAULT_WIDTH) if m else DEFAULT_WIDTH


def blocks(cmds: list[str]) -> list[tuple[int, int]]:
    """Art arda aynı düzende koşacak komutlar tek bölüktür: [(komut sayısı, yan yana sayı), …]. Sıra değişmez."""
    out: list[list[int]] = []
    for c in cmds:
        w = width(c)
        if out and out[-1][1] == w:
            out[-1][0] += 1
        else:
            out.append([1, w])
    return [(n, w) for n, w in out]


def spec(parts: list[tuple[int, int]]) -> str:
    """Bölüklerin ``colab.py boluk`` biçimi: sayı:yan yana, …"""
    return ",".join(f"{n}:{w}" for n, w in parts)


def command_lines(text: str) -> list[str]:
    """Resmî aracın çıktısından komut satırları (``python …`` ya da ``NESTER_BELIRLI=1 … python …`` ile başlayanlar), sırasıyla."""
    return [x.strip() for x in text.splitlines() if re.match(r"^(?:[A-Z_]+=\S+ )*python ", x.strip())]


def balance(cb) -> float:
    """Hesaptaki birim (``colab usage``); okunamazsa SystemExit."""
    m = re.search(r"Current balance:\s*([\d.,]+)", cb.cli("usage", timeout=40))
    if not m:
        raise SystemExit("colab usage: bakiye okunamadı")
    return float(m.group(1).replace(",", ""))


def idle_count(cb) -> int:
    """Makinede biten komut sayısı; süren ya da bekleyen komut varsa SystemExit (aynı hücreye iki kuyruk girmesin)."""
    done, total = cb.parse_poll(cb.remote(cb.poll_code(), 45))
    if done != total:
        raise SystemExit(f"makinede süren ya da bekleyen komut var ({done} / {total} bitti); bitmesini bekle (python tools/colab.py nobet)")
    return done


def official(stage: str, who: str, run=subprocess.run) -> list[str]:
    """Resmî aracı çalıştırır (``baslat`` ya da ``egit``) ve yazdığı komutları döndürür. Araç reddederse onun iletisiyle durur."""
    r = run([sys.executable, str(ROOT / "tools" / "resmi_deney.py"), stage, "--kim", who], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"resmî araç '{stage}' adımını reddetti:\n{(r.stdout + r.stderr).strip()[-900:]}")
    cmds = command_lines(r.stdout)
    if not cmds:
        raise SystemExit(f"resmî aracın '{stage}' çıktısında komut bulunamadı:\n{r.stdout.strip()[-600:]}")
    return cmds


def resume_commands(stage: str, n: int, record: Path = START) -> list[str]:
    """Kesilen evrenin kalan komutları: başlatma kaydındaki listeden (resmî aracın yazdığı komutlar), ilk ``n`` tanesi atlanarak ve aynen."""
    cmds = json.loads(record.read_text(encoding="utf-8"))["komutlar"]["ongoru" if stage == "evre1" else "egitim"]
    if not 0 < n < len(cmds):
        raise SystemExit(f"--surdur {n}: 1 ile {len(cmds) - 1} arasında olmalı (evrede {len(cmds)} komut var)")
    return cmds[n:]


def queue(cb, cmds: list[str], gate=None, every: int = 180) -> tuple[int, list[str]]:
    """Komutları bölük bölük koşturur. ``gate(komutlar)``: bir bölük sıraya konmadan önce sorulur; False dönerse o bölük ve sonrası konmaz.

    Dönen: (makinede biten toplam komut, sıraya konmayan komutlar).
    """
    done, i = idle_count(cb), 0
    for n, w in blocks(cmds):
        part = cmds[i:i + n]
        if gate is not None and not gate(part):
            return done, cmds[i:]
        done = cb.run_blocks(part, f"{n}:{w}", done, every)
        i += n
    return done, []


def unit_gate(cb, say=print):
    """Birim kuralı: Qwen3-4B bölüğünden önce hesapta en az ``MIN_UNITS`` birim olmalı (ön kayıt bölüm 9). Diğer bölüklerde sorulmaz."""
    def gate(part: list[str]) -> bool:
        if not any(GATED in c for c in part):
            return True
        have = balance(cb)
        say(f"birim kuralı: hesapta {have:.2f} birim; eşik {MIN_UNITS:.0f}; " + ("koşuyor" if have >= MIN_UNITS else "KOŞMUYOR"), flush=True)
        return have >= MIN_UNITS
    return gate


def records_report(stage: str, root: Path = ROOT) -> tuple[list[str], list[str]]:
    """Planlanan doz hücrelerinin kayıtları yerinde mi? Dönen: (tamam olanlar, eksik ya da beklenen evreyi taşımayanlar; nedeniyle).

    ``evre1`` için kayıt en az öngörü evresini, ``evre2`` için öngörü ve yol evrelerini taşımalıdır. Bildirilmiş (koşamadı) hücre eksik sayılmaz, adıyla yazılır.
    """
    import tomllib

    tool = load("resmi_deney")
    cfg = tomllib.loads(tool.CFG.read_text(encoding="utf-8"))
    skipped = set(tool.declared())
    want = ["ongoru"] if stage == "evre1" else ["ongoru", "yol"]
    ok, bad = [], []
    for x in tool.cells(cfg, "doz"):
        js = tool.doz_files(x)[0]
        name = f"{x['model']} | {x['task']}"
        if js in skipped:
            bad.append(f"{name}: koşamadı diye bildirilmiş")
            continue
        f = root / js
        got = tool.stages_of(f.read_text(encoding="utf-8")) if f.is_file() else None
        if got is None:
            bad.append(f"{name}: kayıt yok ({js})")
        elif got[:len(want)] != want:
            bad.append(f"{name}: evreler {got}, beklenen {want}")
        else:
            ok.append(name)
    return ok, bad


def failed_commands(log: Path) -> list[str]:
    """Makine günlüğünde çıkış kodu 0 olmayan komutlar (ilk 160 harfi ve kodu)."""
    out, cur = [], ""
    for line in log.read_text(encoding="utf-8", errors="ignore").splitlines() if log.is_file() else []:
        if line.startswith(">>> "):
            cur = line[4:]
        elif line.startswith("CIKIS ") and line.split()[1] != "0":
            out.append(f"çıkış {line.split()[1]}: {cur[:160]}")
    return out


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args or args[0] not in ("bolukler", "evre1", "evre2"):
        raise SystemExit(__doc__)
    if args[0] == "bolukler":
        cmds = command_lines(Path(args[1]).read_text(encoding="utf-8"))
        print(f"{len(cmds)} komut; bölükler: {spec(blocks(cmds))}")
        return 0
    if "--kim" not in args:
        raise SystemExit("--kim gerekli (otomatik | sahip): bu adımı kim çalıştırıyor? Kayda yazılır.")
    who = args[args.index("--kim") + 1]
    stage = "baslat" if args[0] == "evre1" else "egit"
    cb = load("colab")
    card = cb.gpu_name()
    before = idle_count(cb)  # resmî araç kayda geçmeden önce: makine boşta mı?
    resume = int(args[args.index("--surdur") + 1]) if "--surdur" in args else 0
    cmds = resume_commands(args[0], resume) if resume else official(stage, who)
    if resume:
        print(f"sürdürme: ilk {resume} komut bitmişti; resmî araç yeniden çağrılmadı, kalan {len(cmds)} komut başlatma kaydından aynen alındı", flush=True)
    print(f"{stage}: {len(cmds)} komut; bölükler: {spec(blocks(cmds))}; makinenin kartı: {card}; makinede önceden biten komut: {before}", flush=True)
    print("uzak makineye bildirilen sürüm:", cb.tell_head()[:10] or "yok", flush=True)
    done, left = queue(cb, cmds, unit_gate(cb) if args[0] == "evre2" else None)
    print(f"bitti: makinede biten toplam komut {done}; bu evrede koşan {len(cmds) - len(left)} / {len(cmds)}", flush=True)
    if left:
        print("SIRAYA KONMAYAN KOMUTLAR (birim kuralı; ön kayıt bölüm 9: o andaki birim preregistration/sapmalar.md dosyasına yazılır, hükümler 'Qwen3-4B'siz' adıyla verilir, birim eklenince aynı komutlar koşulur):")
        print("\n".join(left))
    ok, bad = records_report(args[0])
    fails = failed_commands(ROOT / "results" / "kosu.log")
    print(f"kayıtlar: {len(ok)} hücre tamam" + (f"; {len(bad)} hücrede sorun:\n  " + "\n  ".join(bad) if bad else ""), flush=True)
    print("makine günlüğünde çıkış kodu 0 olmayan komut: " + (str(len(fails)) + "\n  " + "\n  ".join(fails) if fails else "yok"), flush=True)
    if args[0] == "evre1":
        print("Şimdi: kayıt bırakmayan hücre varsa `resmi_deney.py kosamadi` ile bildir  →  resmî aracın yazdığı git satırıyla öngörüleri depoya kaydet ve gönder  →  evre2")
    return 1 if left or bad or fails else 0


if __name__ == "__main__":
    sys.exit(main())
