"""Resmî (doğrulayıcı) deneyin kapısı. Her adımı kimin çalıştırdığı kayda yazılır: ``--kim otomatik`` (otomatik yürütücü) ya da ``--kim sahip`` (proje sahibi).

  python tools/resmi_deney.py denetle            eksikleri listeler, hiçbir şey başlatmaz
  python tools/resmi_deney.py kilitle --kim …    hipotez ve ayarları kilitler (git etiketi: on-kayit-1); kura değeri henüz boş olmalı
  python tools/resmi_deney.py baslat --kim …     kura değerinden kör kelimelerin tohumunu üretir; 1. evrenin (eğitimden ÖNCEKİ öngörüler) komutlarını verir
  python tools/resmi_deney.py egit --kim …       öngörüler depoya kaydedilmişse 2. evrenin (düzeltmeler, harita, doz–yanıt yolu) komutlarını verir
  python tools/resmi_deney.py kosamadi --kim … --hucre "model | kural" --neden "…"
                                                   1. evrede hiç kayıt bırakmayan bir doz hücresini (model açılamadı, kural kurulamadı) nedeniyle bildirir;
                                                   bildirilen hücre 2. evrede koşmaz. Öngörü kaydı olan hücre bildirilemez.

``--kim`` zorunludur: etiketin iletisine ve ``results/bench-confirm/_baslatma.json`` dosyasına girer; sonradan değiştirilmez.

Sıranın nedeni: öngörüler, eğitim sonuçları ortada yokken hesaplanıp kaydedilir; sonradan sonuçlara uydurulamaz.
``--colab``: komutları yazmakla kalmaz, açık Colab makinesinin sırasına da koyar (önce ``python tools/colab.py baslat``).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG, TAG = ROOT / "preregistration" / "resmi_deney.toml", "on-kayit-1"
WHO = {"otomatik": "otomatik yürütücü, proje sahibinin isteğiyle", "sahip": "proje sahibi"}  # --kim: adımı çalıştıran; kayda bu sözlerle yazılır
OUT = "results/bench-confirm"
SKIP = f"{OUT}/_kosamadi.json"  # 1. evrede kayıt bırakmayan doz hücrelerinin bildirimi (kosamadi); 2. evre bunları atlar
LOCKED = ("nester", "tools/resmi_deney.py", "experiments/k3_harita.py", "experiments/k7_doz.py", "analysis/radar.py", "analysis/doz.py", "analysis/k9_tablo.py", "analysis/on_kayit_karar.py", "data", "pyproject.toml")  # etiketten sonra değişmemesi gerekenler
# (sonucu üreten ve okuyan betikler: deney kodu, doz–yanıt çözümlemesi, dört göz tablosu ve ön kayıt kararlarını veren betik; denetim betikleri (kilit_denetim, capraz_denetim) kilitli değildir: hataları düzeltilebilir)


def git(*a: str) -> str:
    """Bir git komutunun çıktısı."""
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()


SPEC = re.compile(r"lora:[a-z_]+=[a-z0-9_.]+(,[a-z_]+=[a-z0-9_.]+)*")  # başka düzeltme tarifi, ör. lora:beta=0 (metin koruması kapalı), lora:rank=16


def cells(cfg: dict, section: str = "harita") -> list[dict]:
    """[harita] ya da [doz] hucreler satırları: "model | görev | panel görevleri | ters ya da onar" (son iki alan boş bırakılabilir).

    Yalnız [doz] satırlarında isteğe bağlı beşinci alan: olağandan farklı bir düzeltme tarifi (ör. "lora:beta=0": metin koruması kapalı denetim hücresi).
    Tarifli hücre ayrı bir klasöre yazılır (``doz_dir``); olağan hücrelerle karışmaz.
    """
    out = []
    for row in cfg.get(section, {}).get("hucreler", []):
        parts = [x.strip() for x in row.split("|")]
        p = parts + ["", "", "", ""]
        spec = p[4] if section == "doz" else ""
        ok = (len(parts) in ((2, 3, 4, 5) if section == "doz" else (2, 3, 4)) and bool(p[0] and p[1]) and (p[3] or "ters") in ("ters", "onar") and (not spec or SPEC.fullmatch(spec) is not None))
        out.append({"model": p[0], "task": p[1], "panels": p[2], "yon": p[3] or "ters", "spec": spec, "ok": ok})
    return out


def doz_dir(x: dict) -> str:
    """Bir doz hücresinin klasörü: olağan tarifte ``<çıktı>/dose``; başka tarifte ``<çıktı>/dose_<tarifin harf ve rakamları>`` (ör. lora:beta=0 → dose_beta0)."""
    return f"{OUT}/dose" + ("_" + re.sub(r"[^a-z0-9]", "", x["spec"].split(":", 1)[1]) if x.get("spec") else "")


TEMPLATE, MIN_WORDS = "preregistration/templates/on_kayit.md", 150  # şablonun kendi satırları (başlıklar ve sorular) ön kaydın metni sayılmaz


def own_lines(text: str, template: str) -> list[str]:
    """Hipotez dosyasında şablondan gelmeyen, yani ön kaydı yazanın eklediği satırlar. Şablonla birebir aynı satır sayılmaz."""
    given = {x.strip() for x in template.splitlines() if x.strip()}
    return [x.strip() for x in text.splitlines() if x.strip() and x.strip() not in given]


def empty_sections(text: str, template: str) -> list[str]:
    """Şablonun zorunlu başlıklarından, dosyada duran ama altına tek satır yazılmamış başlıklar.

    "(kullanacaksan)" başlıkları isteğe bağlıdır ve sayılmaz. Bölüm, bir sonraki ``#`` ya da ``##`` başlığında biter; ``###`` alt başlığı bölümün içindedir.
    Bir başlık silinmiş ya da adı değiştirilmişse o başlık aranmaz: dosyanın düzeni yazanındır.
    """
    given = {x.strip() for x in template.splitlines() if x.strip()}
    heads = {x.strip() for x in template.splitlines() if x.startswith("## ") and "kullanacaksan" not in x}
    out, cur, filled = [], "", False
    for line in [*text.splitlines(), "# son"]:
        s = line.strip()
        if s.startswith(("# ", "## ")):
            if cur in heads and not filled:
                out.append(cur)
            cur, filled = s, False
        elif s and s not in given:
            filled = True
    return out


def problems(cfg: dict, stage: str) -> list[str]:
    """Aşamaya göre eksikler. Boş liste = devam edilebilir."""
    out = []
    k, d, c, o, h = cfg.get("karar", {}), cfg.get("deney", {}), cfg.get("kura", {}), cfg.get("ongoru", {}), cfg.get("harita", {})
    f = k.get("hipotez_dosyasi", "")
    if not f or not (ROOT / f).is_file():
        out.append("hipotez_dosyasi: dosya yok")
    else:
        text, shape = (ROOT / f).read_text(encoding="utf-8"), (ROOT / TEMPLATE).read_text(encoding="utf-8") if (ROOT / TEMPLATE).is_file() else ""
        n = sum(len(x.split()) for x in own_lines(text, shape))
        if n < MIN_WORDS:
            out.append(f"hipotez_dosyasi: neredeyse boş (şablonun kendi satırları sayılmaz; yazılmış {n} kelime var, en az {MIN_WORDS} gerekir): "
                       "hipotezleri, eşikleri ve dışlama kurallarını yaz")
        if bare := empty_sections(text, shape):
            out.append("hipotez_dosyasi: şu başlıkların altında yazılmış satır yok: " + "; ".join(x.lstrip("# ") for x in bare) + " (doldur; o bölümü kullanmayacaksan başlığını sil)")
    out += [f"karar.{n} boş" for n in ("birincil_olcut",) if not k.get(n)]
    out += [f"deney.{n} boş" for n in ("modeller", "gorevler", "takim", "tohum_sayisi") if not d.get(n)]
    if d.get("tohum_sayisi") and d["tohum_sayisi"] < 5:
        out.append("tohum_sayisi: beşten azı eğitim rastgeleliğini ölçmeye yetmez")
    if d.get("duyarlik", 32) not in (16, 32):
        out.append("deney.duyarlik: 16 ya da 32 olmalı")
    if not isinstance(d.get("belirli", False), bool):
        out.append("deney.belirli: true ya da false olmalı")
    if bool(o.get("modeller")) != bool(o.get("gorevler")):
        out.append("ongoru: modeller ve gorevler birlikte doldurulur ya da ikisi de boş bırakılır")
    out += [f"harita.hucreler: anlaşılmadı: {r}" for r, x in zip(h.get("hucreler", []), cells(cfg)) if not x["ok"]]
    if h.get("hucreler") and h.get("tohum_sayisi", 0) < 3:
        out.append("harita.tohum_sayisi: en az 3")
    z = cfg.get("doz", {})
    out += [f"doz.hucreler: anlaşılmadı: {r}" for r, x in zip(z.get("hucreler", []), cells(cfg, "doz")) if not x["ok"]]
    if z.get("hucreler") and z.get("tohum_sayisi", 0) < 3:
        out.append("doz.tohum_sayisi: en az 3")
    if not c.get("kaynak"):
        out.append("kura.kaynak boş")
    tagged = bool(git("tag", "--list", TAG))
    if stage == "kilitle":
        if c.get("deger"):
            out.append("kura.deger kilitlemeden ÖNCE yazılmış; boş olmalı")
        if tagged:
            out.append(f"{TAG} etiketi zaten var; kilit bir kez atılır")
        if dirty := git("status", "--porcelain", "--", *LOCKED):  # etiket, kaydedilmiş kodu kilitler: kaydedilmemiş değişiklik kilidin dışında kalırdı
            out.append(f"kilitli yollarda kaydedilmemiş değişiklik var ({len(dirty.splitlines())} dosya); önce kaydet (git commit), sonra kilitle")
    if stage in ("baslat", "egit"):
        if not tagged:
            out.append(f"önce kilitle: {TAG} etiketi yok")
        elif diff := git("diff", "--name-only", TAG, "--", *LOCKED, *([f] if f else [])):  # hipotez dosyası da kilitlidir
            out.append(f"kilitten sonra değişen dosyalar var: {diff.split()[:5]}; nedenini preregistration/sapmalar.md dosyasına yaz ve yeni etiket at")
        if tagged:
            old = tomllib.loads(git("show", f"{TAG}:{CFG.relative_to(ROOT)}") or "")
            if {x: old.get(x) for x in ("karar", "deney", "ongoru", "harita", "doz")} != {x: cfg.get(x) for x in ("karar", "deney", "ongoru", "harita", "doz")} or old.get("kura", {}).get("kaynak") != c.get("kaynak"):
                out.append("ayarlar kilitten sonra değişmiş; yalnız kura.deger eklenebilir")
        if not c.get("deger"):
            out.append("kura.deger boş: kaynaktaki değeri oku ve yaz")
    if stage == "egit" and o.get("modeller"):
        p = f"{OUT}/_forecast/ongoruler.json"
        if not (ROOT / p).is_file():
            out.append(f"öngörü dosyası yok ({p}): önce 1. evreyi çalıştır ve sonuçları indir")
        elif git("status", "--porcelain", "--", f"{OUT}/_forecast") or not git("ls-files", "--", p):
            out.append(f"öngörüler depoya kaydedilmemiş: git add {OUT}/_forecast && git commit -m 'Öngörüler (eğitimden önce)' && git push")
    if stage == "egit" and z.get("hucreler"):  # doz–yanıt: her hücrenin öngörü kaydı (ışınlar) düzeltmeden ÖNCE depoda olmalı
        gone = declared()  # 1. evrede kayıt bırakmadığı bildirilen hücreler: 2. evrede koşmaz, öngörü kaydı aranmaz
        if gone and (git("status", "--porcelain", "--", SKIP) or not git("ls-files", "--", SKIP)):
            out.append(f"koşamayan hücrelerin bildirimi depoya kaydedilmemiş: git add {SKIP} && git commit -m 'Koşamayan hücreler (1. evre)' && git push")
        both = [k for k in gone if (ROOT / k).is_file()]
        if both:
            out.append(f"hem 'koşamadı' diye bildirilmiş hem öngörü kaydı var: {both[0]}; bildirimi düzelt")
        missing = [f for x in cells(cfg, "doz") if doz_files(x)[0] not in gone for f in doz_files(x) if not (ROOT / f).is_file()]
        if missing:
            out.append(f"doz öngörüleri yok ({missing[0]} …): önce 1. evreyi çalıştır ve sonuçları indir; hücre 1. evrede koşamadıysa 'kosamadi' ile bildir")
        else:
            out += doz_forecast_problems(cfg, skip=set(gone))
    return out


def stages_of(text: str) -> list[str]:
    """Bir doz kaydının (json metni) evreleri, sırayla: 'ongoru', 'yol', 'hepsi'. Okunamazsa boş liste."""
    try:
        return [str(s.get("evre")) for s in json.loads(text).get("stages", [])]
    except (ValueError, AttributeError):
        return []


def declared() -> dict[str, dict]:
    """1. evrede kayıt bırakmadığı bildirilen doz hücreleri: kayıt dosyasının yolu → {hucre, neden, bildiren, an_utc}."""
    p = ROOT / SKIP
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}


def doz_forecast_problems(cfg: dict, skip: set[str] | frozenset[str] = frozenset()) -> list[str]:
    """Doz öngörüleri düzeltmeden ÖNCE depoya girmiş mi? Hücre hücre üç durum ayrılır:

    - dosya depoda yok, ya da depodaki sürümde öngörü evresi yok  → kaydedilmemiş (eğitim açılmaz);
    - depodaki sürüm yalnız öngörü, çalışma klasöründeki sürümde yol da var → yarıda kesilmiş bir 2. evre sürdürülüyor: izin verilir (yeniden sıraya koyabilirsin);
    - çalışma klasöründeki sürüm depodakinden farklı ama yol yok → öngörü kayıttan sonra değişmiş: eğitim açılmaz.
    """
    add = f"git add {' '.join(doz_dirs(cfg))} && git commit -m 'Doz öngörüleri (eğitimden önce)' && git push"
    for x in cells(cfg, "doz"):
        js, npz = doz_files(x)
        if js in skip:
            continue
        if not git("ls-files", "--", js) or not git("ls-files", "--", npz):
            return [f"doz öngörüleri depoya kaydedilmemiş: {add}"]
        committed, now = stages_of(git("show", f"HEAD:{js}")), stages_of((ROOT / js).read_text(encoding="utf-8"))
        if "ongoru" not in committed:
            return [f"doz öngörüleri depoya kaydedilmemiş ({js} depoda öngörü evresi olmadan duruyor): {add}"]
        if git("status", "--porcelain", "--", js, npz) and not any(e in ("yol", "hepsi") for e in now):
            return [f"doz öngörüsü kayıttan sonra değişmiş ({js}); düzeltme başlamadan yeniden kaydet: {add}"]
    return []


REHEARSAL = 0.75  # kısa provanın bittiği doz; analysis/doz.py::PRIMARY ve tools/denetim.py::REHEARSAL ile aynı olmalı (tests/test_resmi_deney.py)


def doz_files(x: dict) -> list[str]:
    """Bir doz hücresinin kayıt dosyaları (experiments/k7_doz.py ile aynı adlandırma)."""
    stem = f"{doz_dir(x)}/{x['model'].split('/')[-1]}_{x['task']}_{x['yon']}"
    return [stem + ".json", stem + ".npz"]


def doz_dirs(cfg: dict) -> list[str]:
    """Doz hücrelerinin yazıldığı klasörler (olağan tarif ve varsa başka tarifler), sırasıyla ve yinelemesiz."""
    return list(dict.fromkeys(doz_dir(x) for x in cells(cfg, "doz")))


def commands(cfg: dict, seed: str, skip: set[str] | frozenset[str] = frozenset()) -> dict[str, list[str]]:
    """İki evrenin komutları. 1. evre yalnız özgün modele bakar (eğitim yok); 2. evre düzeltmeleri yapar. ``skip``: 2. evrede koşmayacak doz hücreleri (kayıt yolu)."""
    d, o, h = cfg["deney"], cfg.get("ongoru", {}), cfg.get("harita", {})
    # --half: vektörler 16 bitte saklanır (büyük modellerde bellek); iç çarpımlar değişmez (tests/test_radar.py)
    first = [f"python analysis/radar.py gram --models {m} --tasks {','.join(o['gorevler'])} --out {OUT}/_forecast --data-seed {seed} --half" for m in o.get("modeller", [])]
    if first:
        first.append(f"python analysis/radar.py ongoru {OUT}/_forecast")
    n0 = 100
    second = [f"python -m nester.bench.run --models {','.join(d['modeller'])} --tasks {','.join(d['gorevler'])} --suite {d['takim']} --seeds {n0}-{n0 - 1 + d['tohum_sayisi']} "
              f"--data-seed {seed} --status confirmatory --out {OUT}" + (" --full-precision" if d.get("duyarlik", 32) == 32 else "")]
    for x in cells(cfg):
        second.append(f"python experiments/k3_harita.py --model {x['model']} --task {x['task']} --seeds {n0}-{n0 - 1 + h['tohum_sayisi']} --data-seed {seed} --out {OUT}/map"
                      + (f" --panel-tasks {x['panels']}" if x["panels"] else "") + (" --yon onar" if x["yon"] == "onar" else "") + (" --half" if x["model"] in h.get("yarim", []) else ""))
    z = cfg.get("doz", {})
    for x in cells(cfg, "doz"):  # doz–yanıt: önce yalnız öngörü (ışınlar), eğitim evresinde gerçek düzeltmenin yolu; kayıtlı öngörüye dokunulmaz
        base = (f"python experiments/k7_doz.py --model {x['model']} --task {x['task']} --seeds {n0}-{n0 - 1 + z['tohum_sayisi']} --data-seed {seed} --out {doz_dir(x)}"
                + (f" --panel-tasks {x['panels']}" if x["panels"] else "") + (" --yon onar" if x["yon"] == "onar" else "") + (" --half" if x["model"] in z.get("yarim", []) else "")
                + (f" --spec {x['spec']}" if x["spec"] else ""))
        first.append(base + f" --evre ongoru --prova {REHEARSAL}")  # öngörü evresi: tek adımlık ön izleme + kısa prova (ikisi de düzeltmeden ÖNCE kaydedilir)
        if doz_files(x)[0] not in skip:
            second.append(base + " --evre yol")
    # belirli = true: katı belirli kip (nester/model.py); aynı komut aynı sayıyı verir. Bildirime ve koşu anahtarına yazılır.
    pre = "NESTER_BELIRLI=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 " if d.get("belirli") else ""
    return {"ongoru": [pre + c for c in first], "egitim": [pre + c for c in second]}


def seed_of(cfg: dict) -> tuple[str, str]:
    """Kilidin kaydı ve kura değerinden türetilen kelime tohumu: (kilidin kaydı, tohum)."""
    sys.path.insert(0, str(ROOT))
    from nester.prng import derive_seed

    commit = git("rev-parse", TAG + "^{commit}")
    return commit, derive_seed(commit, cfg["kura"]["deger"].encode().hex(), "resmi").hex()


def emit(cmds: list[str], colab: bool, run=subprocess.run) -> None:
    """Komutları yazar; ``colab`` ise açık makinenin sırasına da koyar. Önce bu bilgisayardaki sürüm makineye bildirilir: koşuların bildirimi hangi sürümle
    koştuğunu yazar ve "öngörü önce kaydedildi, düzeltme sonra koştu" sırası sürüm zinciriyle gösterilebilir (analysis/kilit_denetim.py)."""
    if colab:
        run([sys.executable, str(ROOT / "tools" / "colab.py"), "kayit"], cwd=ROOT, check=True)
    for c in cmds:
        print(c)
        if colab:
            run([sys.executable, str(ROOT / "tools" / "colab.py"), "ekle", c], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    if colab:
        print(f"\n{len(cmds)} komut Colab sırasına kondu. İzlemek için: python tools/colab.py bak")


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("is_", choices=["denetle", "kilitle", "baslat", "egit", "kosamadi"], metavar="{denetle,kilitle,baslat,egit,kosamadi}")
    ap.add_argument("--hucre", help='kosamadi için: ayar dosyasındaki [doz] satırının ilk iki alanı, ör. "BSC-LT/salamandra-2b | en_number"')
    ap.add_argument("--neden", help="kosamadi için: makine günlüğündeki hata iletisi ya da kısa açıklama")
    ap.add_argument("--colab", action="store_true", help="komutları açık Colab makinesinin sırasına koyar")
    ap.add_argument("--kim", choices=sorted(WHO), help="bu adımı kim çalıştırıyor (kilitle, baslat, egit için zorunlu); kayda yazılır")
    a = ap.parse_args(argv)
    if a.is_ != "denetle" and not a.kim:
        sys.exit("--kim gerekli: bu adımı kim çalıştırıyor? (--kim otomatik: otomatik yürütücü; --kim sahip: proje sahibi). Kayda yazılır.")
    if not CFG.exists():
        sys.exit(f"{CFG.relative_to(ROOT)} yok. preregistration/templates/resmi_deney.toml dosyasını kopyalayıp doldur.")
    cfg = tomllib.loads(CFG.read_text(encoding="utf-8"))
    log = ROOT / OUT / "_baslatma.json"
    stage = "baslat" if a.is_ == "kosamadi" else a.is_ if a.is_ != "denetle" else "kilitle" if not git("tag", "--list", TAG) else "baslat" if not log.exists() else "egit"
    bad = problems(cfg, stage)
    if bad:
        print("Eksikler:\n- " + "\n- ".join(bad))
        sys.exit(1)
    if a.is_ == "denetle":
        print(f"Tamam. Sıradaki adım: python tools/resmi_deney.py {stage}")
        return
    if a.is_ == "kilitle":
        subprocess.run(["git", "add", str(CFG), str(ROOT / cfg["karar"]["hipotez_dosyasi"])], cwd=ROOT, check=True)
        subprocess.run(["git", "commit", "-m", f"Ön kayıt: hipotezler ve resmî deney ayarları (kilitleyen: {WHO[a.kim]})"], cwd=ROOT, check=False)
        subprocess.run(["git", "tag", "-a", TAG, "-m", f"Ön kayıt; kilitleyen: {WHO[a.kim]}"], cwd=ROOT, check=True)
        print(f"Kilitlendi: {TAG} = {git('rev-parse', TAG + '^{commit}')}\nŞimdi: git push origin main {TAG}\nSonra kura anını bekle, değeri kura.deger alanına yaz ve 'baslat' çalıştır.")
        return
    if a.is_ == "kosamadi":
        key = " | ".join(x.strip() for x in (a.hucre or "").split("|"))
        hit = [x for x in cells(cfg, "doz") if f"{x['model']} | {x['task']}" == key and x["yon"] == "ters" and not x["spec"]]
        if len(hit) != 1 or not (a.neden or "").strip():
            sys.exit(f'kosamadi: --hucre "model | kural" ayar dosyasındaki tek bir [doz] satırını göstermeli ({len(hit)} eşleşme) ve --neden boş olmamalı')
        if not log.exists():
            sys.exit("kosamadi: 1. evre henüz başlatılmamış (önce baslat)")
        js = doz_files(hit[0])[0]
        if (ROOT / js).is_file():
            sys.exit(f"kosamadi: bu hücrenin öngörü kaydı var ({js}); kayıt bırakan hücre bildirilemez")
        rec = declared() | {js: {"hucre": key, "neden": a.neden.strip(), "bildiren": WHO[a.kim], "an_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}}
        (ROOT / SKIP).write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"Bildirildi: {key} 2. evrede koşmayacak.\nŞimdi: git add {SKIP} && git commit -m 'Koşamayan hücreler (1. evre)' && git push")
        return
    commit, seed = seed_of(cfg)
    cmds = commands(cfg, seed, skip=set(declared()) if a.is_ == "egit" else frozenset())
    if a.is_ == "baslat":
        log.parent.mkdir(parents=True, exist_ok=True)
        earlier = json.loads(log.read_text(encoding="utf-8")) if log.exists() else None  # yeniden başlatma (ör. makine kapandı): ilk başlatmanın kaydı silinmez
        past = ((earlier.get("onceki") or []) + [{k: v for k, v in earlier.items() if k != "onceki"}]) if earlier else []
        log.write_text(json.dumps({"baslatan": WHO[a.kim], "an_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "etiket": TAG, "kayit": commit, "kura": cfg["kura"], "veri_tohumu": seed, "komutlar": cmds,
                                   "egitim": (earlier or {}).get("egitim", []), "onceki": [{k: v for k, v in x.items() if k != "egitim"} for x in past]}, ensure_ascii=False, indent=1), encoding="utf-8")
        if cmds["ongoru"]:
            print("1. evre: eğitimden ÖNCEKİ öngörüler (yalnız özgün modele bakılır)\n")
            emit(cmds["ongoru"], a.colab)
            keep = " ".join([f"{OUT}/_forecast"] * bool(cfg.get("ongoru", {}).get("modeller")) + doz_dirs(cfg) + [f"{OUT}/_baslatma.json"])
            print(f"\nBitince: python tools/colab.py al  →  git add {keep} && git commit -m 'Öngörüler (eğitimden önce)' && git push  →  python tools/resmi_deney.py egit")
            return
        print("Öngörü evresi ayarlanmamış; doğrudan 2. evre:\n")
    else:
        if log.exists():  # 2. evreyi kimin, ne zaman başlattığı da kayda girer (yeniden başlatmalar alt alta durur)
            rec = json.loads(log.read_text(encoding="utf-8"))
            rec.setdefault("egitim", []).append({"baslatan": WHO[a.kim], "an_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")})
            log.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
        p = ROOT / OUT / "_forecast" / "ongoruler.json"
        if p.is_file():
            print(f"Öngörüler kayıtlı: sha256 {hashlib.sha256(p.read_bytes()).hexdigest()[:16]} (kayıt {git('log', '-1', '--format=%h %cI', '--', str(p))})\n")
    print("2. evre: düzeltmeler ve harita\n")
    emit(cmds["egitim"], a.colab)


if __name__ == "__main__":
    main()
