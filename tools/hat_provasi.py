"""Resmî deney hattının mekanik provası: komutlar sırayla çalışıyor mu, kapılar doğru yerde duruyor mu?

  python tools/hat_provasi.py [--kopya KLASÖR] [--sakla] [--dortgoz MODEL] [--takim] [--ad AD] [--islemci]
      →  results/dev/k8_pipeline_rehearsal[_AD]/hat_provasi.json, hat_provasi.md

``--dortgoz MODEL``: çok dilli bir geliştirme modeliyle bir dört göz hücresi de koşar (İspanyolca sayı uyumu düzeltilir; İngilizce sayı, İspanyolca cinsiyet, Türkçe ünlü uyumuna bakılır).
``--takim``: ana sınama takımının komutunu yalnız yazdırmaz, gerçekten koşar. ``--ad``: kaydın yazılacağı klasörün eki (kod değişince eski kayıt ezilmesin).
``--islemci``: ekran kartını kullanmadan, işlemcide koşar (dizüstünün ekran kartı belleği başka bir programla doluyken; kilitli koda dokunmadan).
Sonda, koşudan sonraki bütün çözümlemeyi tek komutla yapan zincir de denenir (``tools/resmi_sonuc.py``).

Bu betik resmî deneyi koşmaz. Projenin atılacak bir kopyasını çıkarır ve orada, küçük bir geliştirme modeliyle ve uydurma bir kura değeriyle şu sırayı dener:
  denetle → kilitle (etiket yalnız kopyada) → baslat → 1. evrenin doz komutları (öngörü) → öngörüleri kopyada kaydet → egit → 2. evrenin doz komutları (yol)
  → çözümleme (doz.py, kilitli sınama) → bütünlük denetimi (kilit_denetim.py) → kilitten sonra kod değişince kapı kapanıyor mu?
Projenin kendisine, sürüm etiketlerine ve ``results/bench-confirm`` klasörüne dokunmaz; ``preregistration/`` altına bir şey yazmaz. Kopyadaki "ön kayıt" dosyası yer
tutucudur (gerçek ön kayıt değildir) ve kopyayla birlikte silinir. Kilit etiketi git ister; projede sürüm geçmişi yoksa kopyada boş bir depo kurulur. Ana sınama
takımının komutu (nester.bench.run; uzun sürer) ``--takim`` verilmedikçe yalnız yazdırılır. Üretilen sayılar hiçbir yerde kullanılmaz; kayda yalnız adımların
çalışıp çalışmadığı geçer.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "dev" / "k8_pipeline_rehearsal"
MODEL, TASK, PANELS = "ytu-ce-cosmos/turkish-gpt2", "tr_harmony", "hu_harmony,en_number"
QUAD = ("es_number", "en_number,es_gender,tr_harmony")  # dört göz hücresi: tek hücrede dört gözün hepsi dolar
CPU_ONLY = """import functools

import torch

_orig = torch.backends.mps.is_available


@functools.wraps(_orig)  # kitaplıklar özgün işlevin özniteliklerini (__wrapped__, cache_clear) arar
def _no() -> bool:
    return False  # prova: aygıt seçimi işlemciye düşsün (nester/model.py::pick_device)


for _name in ("cache_clear", "cache_info"):
    if hasattr(_orig, _name):
        setattr(_no, _name, getattr(_orig, _name))
torch.backends.mps.is_available = _no
"""
PLACEHOLDER = ("PROVA: bu dosya resmî deney hattının mekanik provası için yer tutucudur; gerçek ön kayıt DEĞİLDİR ve kopyayla birlikte silinir. " * 12).strip() + "\n"


def config(model: str = MODEL, task: str = TASK, panels: str = PANELS, lottery: str = "", quad_model: str = "") -> str:
    """Kopyaya yazılan ayar dosyası: tek küçük model, bir olağan doz hücresi ve bir denetim hücresi (metin koruması kapalı); ``quad_model`` verilirse bir de
    dört göz hücresi. ``lottery`` boşsa kilitlemeye hazırdır. ``belirli = false``: katı belirli kip grafik işlemci (Colab) içindir; prova dizüstünde koşar."""
    cells = [f"{model} | {task} | {panels} | ters", f"{model} | {task} | {panels} | ters | lora:beta=0"] + ([f"{quad_model} | {QUAD[0]} | {QUAD[1]} | ters"] if quad_model else [])
    return (f'[karar]\nhipotez_dosyasi = "preregistration/on_kayit.md"\nbirincil_olcut = "PROVA: ölçüt yok; yalnız hattın mekaniği deneniyor"\n\n'
            f'[deney]\nmodeller = ["{model}"]\ngorevler = ["{task}"]\ntakim = "core"\ntohum_sayisi = 5\nduyarlik = 32\nbelirli = false\n\n'
            f'[doz]\nhucreler = [{", ".join(chr(34) + c + chr(34) for c in cells)}]\ntohum_sayisi = 3\n\n'
            f'[kura]\nkaynak = "PROVA: uydurma değer"\ndeger = "{lottery}"\n')


GIT_ID = {"GIT_AUTHOR_NAME": "prova", "GIT_AUTHOR_EMAIL": "prova@example.invalid", "GIT_COMMITTER_NAME": "prova", "GIT_COMMITTER_EMAIL": "prova@example.invalid"}
LEFT_OUT = (".git", ".venv", "models", "__pycache__", ".pytest_cache", ".hypothesis", ".DS_Store")  # sürüm geçmişi olmayan klasörden kopyaya alınmayanlar


def make_copy(copy: Path, root: Path = ROOT) -> str:
    """Projenin atılacak kopyası: sürüm geçmişi varsa kaydedilmiş hâlinden, yoksa klasörün kendisinden (kopyada yeni bir depo kurulur). Kopyada asıl deneyin
    sonuçları ve kilit kaydı bulunmaz: prova kendi kilidini atar. Dönen: projenin son sürümü (geçmiş yoksa boş)."""
    git = lambda *a, cwd=copy: subprocess.run(["git", *a], cwd=cwd, env={**os.environ, **GIT_ID}, capture_output=True, text=True, check=True).stdout.strip()  # noqa: E731
    head = git("rev-parse", "HEAD", cwd=root) if (root / ".git").exists() else ""
    if head:
        git("clone", "-q", "--no-tags", str(root), str(copy), cwd=root)
        assert not git("tag", "--list")
    else:
        shutil.copytree(root, copy, ignore=shutil.ignore_patterns(*LEFT_OUT))
        git("init", "-q")
    shutil.rmtree(copy / "results" / "bench-confirm", ignore_errors=True)
    for name in ("kilit_kaydi.json", "kilit_kaydi.md"):
        (copy / "preregistration" / name).unlink(missing_ok=True)
    git("add", "-A")
    git("commit", "-q", "--allow-empty", "-m", "prova kopyası")
    return head


def step(log: list[dict], name: str, cmd: str, cwd: Path, env: dict, expect: int = 0, timeout: int = 14400) -> subprocess.CompletedProcess:
    """Bir adımı çalıştır ve kayda yaz: komut, çıkış kodu, beklenen kod, süre, çıktının son satırları. Beklenmeyen çıkış kodunda durur."""
    t0 = dt.datetime.now()
    r = subprocess.run(cmd, shell=True, cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout)
    tail = [x for x in (r.stdout + "\n" + r.stderr).splitlines() if x.strip() and "Loading weights" not in x and "clean_up_tokenization" not in x][-4:]
    log.append({"step": name, "command": cmd, "exit": r.returncode, "expected": expect, "ok": r.returncode == expect, "seconds": round((dt.datetime.now() - t0).total_seconds(), 1), "tail": [x[:300] for x in tail]})
    print(f"{'✓' if r.returncode == expect else '✗'} {name} ({log[-1]['seconds']} sn)", flush=True)
    if r.returncode != expect:
        raise SystemExit(f"prova durdu: {name}\n" + "\n".join(tail))
    return r


def rehearse(copy: Path, python: str = sys.executable, quad_model: str = "", bench: bool = False, cpu: bool = False, log: list[dict] | None = None) -> list[dict]:
    """Kopyada bütün sırayı dener; adımların kaydını döndürür. ``quad_model``: dört göz hücresi de koşar; ``bench``: ana sınama takımını gerçekten koşar;
    ``cpu``: bütün komutlar işlemcide koşar (kopyanın yanına konan bir ``sitecustomize.py`` ekran kartını gizler; deney koduna dokunulmaz)."""
    n = 2 + bool(quad_model)  # doz hücresi sayısı: olağan hücre, denetim hücresi ve varsa dört göz hücresi
    log = [] if log is None else log  # dışarıdan verilen liste: prova bir adımda dursa da o ana kadarki adımlar kayda geçer
    env = {**os.environ, **GIT_ID, "PATH": f"{Path(python).parent}:{os.environ.get('PATH', '')}", "PYTHONPATH": str(copy), "HF_HUB_DISABLE_PROGRESS_BARS": "1"}
    if cpu:
        hide = copy.parent / "cpu_only"
        hide.mkdir(exist_ok=True)
        (hide / "sitecustomize.py").write_text(CPU_ONLY, encoding="utf-8")
        env["PYTHONPATH"] = f"{hide}:{copy}"
    run = lambda name, cmd, expect=0: step(log, name, cmd, copy, env, expect)
    gate = "python tools/resmi_deney.py"
    who = "--kim otomatik"  # adımı çalıştıran kayda yazılır (tools/resmi_deney.py::WHO)
    (copy / "preregistration" / "on_kayit.md").write_text(PLACEHOLDER, encoding="utf-8")
    (copy / "preregistration" / "resmi_deney.toml").write_text(config(quad_model=quad_model), encoding="utf-8")
    run("denetle: kilide hazır", f"{gate} denetle")
    run("kilitle, kimin çalıştırdığı söylenmeden: reddedilmeli", f"{gate} kilitle", expect=1)
    run("baslat, kilitten önce: reddedilmeli", f"{gate} baslat {who}", expect=1)
    run("kilitle (etiket yalnız kopyada)", f"{gate} kilitle {who}")
    run("baslat, kura değeri boşken: reddedilmeli", f"{gate} baslat {who}", expect=1)
    (copy / "preregistration" / "resmi_deney.toml").write_text(config(lottery="prova-kura-20261227", quad_model=quad_model), encoding="utf-8")
    first = run("baslat: 1. evrenin komutları", f"{gate} baslat {who}").stdout
    cmds1 = [x for x in first.splitlines() if "experiments/k7_doz.py" in x]
    assert len(cmds1) == n and all("--evre ongoru --prova" in x for x in cmds1), cmds1
    run("egit, öngörüler yokken: reddedilmeli", f"{gate} egit {who}", expect=1)
    for i, c in enumerate(cmds1):
        run(f"1. evre, doz öngörüsü {i + 1}/{len(cmds1)}", c)
    run("egit, öngörüler depoya girmeden: reddedilmeli", f"{gate} egit {who}", expect=1)
    run("öngörüleri kopyada kaydet", "git add results/bench-confirm && git commit -q -m 'Öngörüler (eğitimden önce) [prova]' && git rev-parse HEAD")
    lock = log[-1]["tail"][-1].strip()
    second = run("egit: 2. evrenin komutları", f"{gate} egit {who}").stdout
    cmds2 = [x for x in second.splitlines() if "experiments/k7_doz.py" in x]
    suite = [x for x in second.splitlines() if "nester.bench.run" in x]
    assert len(cmds2) == n and all(x.endswith("--evre yol") for x in cmds2) and len(suite) == 1 and "--status confirmatory" in suite[0], second
    if bench:
        run("2. evre, ana sınama takımı (gerçek koşu)", suite[0])
        run("çözümleme: ana sınama takımının raporu", "python -m nester.bench.report results/bench-confirm > /dev/null && test -s results/bench-confirm/karsitlik.csv && echo 'karşıtlık tablosu yazıldı'")
    else:
        log.append({"step": "ana sınama takımının komutu (yalnız yazdırıldı, koşulmadı)", "command": suite[0], "exit": None, "expected": None, "ok": True, "seconds": 0.0, "tail": []})
    for i, c in enumerate(cmds2):
        run(f"2. evre, doz yolu {i + 1}/{len(cmds2)}", c)
    run("çözümleme: doz.py", "python analysis/doz.py results/bench-confirm/dose > /dev/null")
    # Boru (|) kullanılmaz: kabuk borunun son komutunun çıkış kodunu verir ve asıl komutun hatasını gizler.
    run("çözümleme: kilitli sınama", "python analysis/doz.py kilitli results/dev/k7_dose_full results/bench-confirm/dose > /dev/null && sed -n 9,10p results/bench-confirm/dose/kilitli_sinama.md")
    run("çözümleme: denetim hücresiyle karşılaştırma", "python analysis/doz.py karsilastir results/bench-confirm/dose results/bench-confirm/doz_beta0 > /dev/null && sed -n 6,7p results/bench-confirm/doz_beta0/tarif_karsilastirma.md")
    run("bütünlük denetimi", f"python analysis/kilit_denetim.py results/dev/k7_dose_full results/bench-confirm/dose {lock} > /dev/null && "
        "python -c \"import json; k = json.load(open('results/bench-confirm/dose/kilitli_denetim.json')); assert k['ok'] and k['order']['n_chain_known'] == k['order']['n_cells'] == " + str(n - 1) + ", k['order']; print('bütünlük: tamam')\"")
    run("araç raporu", "python tools/denetim.py rapor results/bench-confirm/dose/turkish-gpt2_tr_harmony_ters.json")
    want = ["kilitli sınama", "bütünlük denetimi", "bağımsız yeniden hesap"] + (["dört göz tablosu", "dört göz görseli"] if quad_model else []) + (["ana sınama takımının raporu"] if bench else [])
    run("sonuç zinciri: koşudan sonraki bütün çözümleme tek komutla", "python tools/resmi_sonuc.py > /dev/null && python -c \"import json; k = json.load(open('results/bench-confirm/_zincir.json')); "
        f"names = [s['step'] for s in k['steps']]; assert k['ok'] and all(w in names for w in {want!r}), names; print('zincir:', len(names), 'adım')\"")
    run("egit, 2. evre koşmuşken yeniden: kabul edilmeli (yarıda kesilen koşu sürdürülebilsin)", f"{gate} egit {who} > /dev/null && echo 'kabul edildi'")
    run("baslat, yeniden: ilk başlatmanın kaydı silinmemeli", f"{gate} baslat {who} > /dev/null && python -c \"import json; k = json.load(open('results/bench-confirm/_baslatma.json')); "
        "assert len(k['onceki']) == 1 and k['onceki'][0]['veri_tohumu'] == k['veri_tohumu'] and k['baslatan'] and len(k['egitim']) == 2, k; print('önceki başlatma kaydı duruyor; başlatan yazılı')\"")
    (copy / "experiments" / "k7_doz.py").write_text((copy / "experiments" / "k7_doz.py").read_text() + "\n# kilitten sonra değişiklik (prova)\n", encoding="utf-8")
    run("kilitten sonra kod değişince egit: reddedilmeli", f"{gate} egit {who}", expect=1)
    return log


def markdown(rec: dict) -> str:
    L = ["# Resmî deney hattının mekanik provası (geliştirme)", "",
         "Betik: `tools/hat_provasi.py`. **Bu, resmî deney değildir.** Projenin atılacak bir kopyasında, küçük bir geliştirme modeliyle "
         f"(`{rec['model']}`) ve uydurma bir kura değeriyle, komutların sırayla çalışıp çalışmadığı ve kapıların doğru yerde durup durmadığı denendi. "
         + (f"Ayrıca çok dilli bir geliştirme modeliyle (`{rec['quad_model']}`) bir dört göz hücresi koştu. " if rec.get("quad_model") else "")
         + "Projenin kendisine, sürüm etiketlerine ve `results/bench-confirm` klasörüne dokunulmadı; kopyadaki yer tutucu \"ön kayıt\" dosyası gerçek ön kayıt değildir. Üretilen sayılar hiçbir yerde kullanılmaz.", "",
         f"Sonuç: **{'bütün adımlar beklendiği gibi' if rec['ok'] else 'EN AZ BİR ADIM BEKLENDİĞİ GİBİ DEĞİL'}** ({sum(s['ok'] for s in rec['steps'])} / {len(rec['steps'])}). "
         + (f"Sürüm: `{rec['git'][:10]}`. " if rec["git"] else "") + f"Toplam süre: {rec['seconds'] / 60:.0f} dakika ({rec['device']}{'; işlemcide' if rec.get('cpu') else ''}).", "",
         "| # | Adım | Beklenen çıkış | Çıkış | Süre (sn) | Durum |", "|---|---|---|---|---|---|"]
    L += [f"| {i} | {s['step']} | {'–' if s['expected'] is None else s['expected']} | {'–' if s['exit'] is None else s['exit']} | {s['seconds']:.0f} | {'tamam' if s['ok'] else '**BEKLENMEDİK**'} |" for i, s in enumerate(rec["steps"], 1)]
    L += ["", "\"Reddedilmeli\" adımlarında beklenen çıkış 1'dir: araç o aşamada devam etmeyi reddetmelidir (kilitten önce başlatma, kura değeri yokken başlatma, öngörüler kaydedilmeden eğitim, kilitten sonra değişen kod).",
          "", "Denenmeyen: Colab üzerinden sıraya koyma (`--colab`), " + ("" if rec.get("bench") else "ana sınama takımının koşusu (komutu yazdırıldı), ") + ("" if rec.get("quad_model") else "dört göz hücreleri, ")
          + "harita ve eğitimden önceki öngörü (`[ongoru]`) bölümleri, katı belirli kip (grafik işlemci içindir; prova dizüstünde koşar)."]
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kopya", help="kopyanın kurulacağı boş klasör (verilmezse geçici klasör)")
    ap.add_argument("--sakla", action="store_true", help="kopyayı silme (hata ayıklamak için)")
    ap.add_argument("--dortgoz", default="", metavar="MODEL", help="çok dilli bir geliştirme modeliyle bir dört göz hücresi de koş")
    ap.add_argument("--takim", action="store_true", help="ana sınama takımını gerçekten koş (uzun sürer)")
    ap.add_argument("--ad", default="", help="kayıt klasörünün eki: results/dev/k8_pipeline_rehearsal_<ad>")
    ap.add_argument("--islemci", action="store_true", help="ekran kartını kullanma, işlemcide koş")
    a = ap.parse_args()
    out = OUT.with_name(OUT.name + (f"_{a.ad}" if a.ad else ""))
    base = Path(a.kopya) if a.kopya else Path(tempfile.mkdtemp(prefix="pipeline_rehearsal_"))
    copy = base / "copy"
    if copy.exists():
        raise SystemExit(f"{copy} zaten var; boş bir klasör ver")
    t0 = dt.datetime.now(dt.timezone.utc)
    head = make_copy(copy)
    steps: list[dict] = []
    try:
        rehearse(copy, quad_model=a.dortgoz, bench=a.takim, cpu=a.islemci, log=steps)
    finally:
        import platform

        rec = {"what": "resmî deney hattının mekanik provası; resmî deney değildir", "git": head, "model": MODEL, "task": TASK, "started_utc": t0.isoformat(timespec="seconds"),
               "seconds": round((dt.datetime.now(dt.timezone.utc) - t0).total_seconds(), 1), "device": platform.machine(), "steps": steps, "quad_model": a.dortgoz, "bench": a.takim, "cpu": a.islemci,
               "ok": bool(steps) and all(s["ok"] for s in steps) and steps[-1]["step"].startswith("kilitten sonra kod değişince"),
               "real_repo_tags_after": subprocess.run(["git", "tag", "--list"], cwd=ROOT, capture_output=True, text=True).stdout.split(), "real_bench_confirm_exists": (ROOT / "results" / "bench-confirm").exists()}
        out.mkdir(parents=True, exist_ok=True)
        (out / "hat_provasi.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
        (out / "hat_provasi.md").write_text(markdown(rec), encoding="utf-8")
        if not a.sakla:
            shutil.rmtree(base, ignore_errors=True)
    print(markdown(rec))


if __name__ == "__main__":
    main()
