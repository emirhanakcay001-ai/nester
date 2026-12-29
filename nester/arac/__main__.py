"""Komut satırı: ``python -m nester.arac <komut>``.

  teshis   özgün model hangi kuralı biliyor, hangi biçimde yanlış yapıyor?
  ongor    düzeltmeden önce sonucu söyle (--sifir: hiç eğitim adımı atmadan)
  duzelt   öngör, karar ver, düzelt, hiç bakılmamış kelimelerde doğrula; uyarlayıcıyı ve raporu yaz
  rapor    var olan bir kayıttan raporu yeniden üret (model gerekmez)

Örnek:
  python -m nester.arac teshis --model Qwen/Qwen3-0.6B-Base
  python -m nester.arac ongor  --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
  python -m nester.arac duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from . import SURUM, olcum as o, rapor as rp


def _ortak(p: argparse.ArgumentParser, kural: bool = True) -> None:
    p.add_argument("--model", required=True, help="Hugging Face adı ya da klasör")
    p.add_argument("--duyarlik", default="oto", choices=["oto", "32", "16", "b16"])
    p.add_argument("--kelime", default="arac-v1", help="kelime tohumu: başka tohum, başka uydurma kelimeler")
    p.add_argument("--cikti", default="results/arac", help="çıktı klasörü")
    if kural:
        p.add_argument("--kural", required=True, choices=o.KURALLAR)
        p.add_argument("--bicim", default="", help="düzeltilecek tek biçim (boşsa: onarımda en çok yanlış yapılan, ters yönde kuralın olağan biçimi)")
        p.add_argument("--yon", default="onar", choices=["onar", "ters"], help="onar: doğrusunu öğret; ters: tersini öğret (dayanıklılık denemesi)")
        p.add_argument("--kapsam", default="kural", choices=["kural", "bicim"], help="kural: öteki biçimler de düzelebilir; bicim: yalnız bu biçim değişsin")
        p.add_argument("--koru", default="oto", help="oto (öngörünün riskli bulduğu kurallar), hepsi, yok ya da + ile kural adları")
        p.add_argument("--istisna", action="store_true", help="kuralların bilinen istisna kelimeleri de korunsun (listede olmayanlara etkisi kurala göre değişir)")
        p.add_argument("--tohum", type=int, default=0)


def ayristir(argv: list[str] | None = None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(prog="python -m nester.arac", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--surum", action="version", version=SURUM)
    alt = ap.add_subparsers(dest="komut", required=True)
    t = alt.add_parser("teshis", help="hangi kuralda, hangi biçimde yanlış?")
    _ortak(t, kural=False)
    g = alt.add_parser("ongor", help="düzeltmeden önce sonucu söyle")
    _ortak(g)
    g.add_argument("--sifir", action="store_true", help="hiç eğitim adımı atma: yalnız özgün modelin puanları")
    d = alt.add_parser("duzelt", help="öngör, düzelt, doğrula")
    _ortak(d)
    d.add_argument("--birlesik", default="", help="düzeltilmiş modelin tamamını da bu klasöre yaz")
    r = alt.add_parser("rapor", help="kayıttan rapor")
    r.add_argument("kayit", type=Path)
    return ap.parse_args(argv)


def dosya_adi(a: argparse.Namespace, bicim: str) -> str:
    return re.sub(r"[^\w.-]+", "-", f"{a.model.rstrip('/').split('/')[-1]}_{a.kural}_{bicim}_{a.yon}" + ("_bicim" if a.kapsam == "bicim" else "") + (f"_t{a.tohum}" if a.tohum else ""))


def teshis_yaz(t: dict) -> str:
    """Teşhisin ekrana yazılan hâli."""
    from .teshis import hatalar

    L = []
    for k, r in t.items():
        if "bicimler" not in r:
            L.append(f"{rp.KURAL[k]}: {r['durum']} ({r['neden']})")
            continue
        L.append(f"{rp.KURAL[k]}: {r['durum']} · " + " · ".join(f"{rp.bicim_adi(k, b)} %{rp.sayi(v['yanlis'])}" for b, v in r["bicimler"].items()))
    h = hatalar(t)
    L += ["", "Düzeltmeye aday biçimler (yanlışı en çok olandan):" if h else "Yüzde 5'ten çok yanlış yapılan biçim yok."]
    L += [f"  {rp.KURAL[x['kural']]} · {rp.bicim_adi(x['kural'], x['bicim'])}: %{rp.sayi(x['yanlis'])}   (--kural {x['kural']} --bicim {x['bicim']})" for x in h[:12]]
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    a = ayristir(argv)
    if a.komut == "rapor":
        k = json.loads(a.kayit.read_text(encoding="utf-8"))
        h, m = rp.yaz(k, a.kayit.parent, a.kayit.stem)
        print(rp.md(k) + f"\nyazıldı: {h}, {m}")
        return 0
    from .yukle import UST, bellegi_bosalt, yukle

    lm = yukle(a.model, a.duyarlik)
    while True:
        try:
            return _calis(a, lm)
        except o.Tasma as e:  # model bu duyarlıkta taştı: bir üst duyarlıkta baştan
            if lm.duyarlik not in UST:
                raise
            neden, yeni = str(e), UST[lm.duyarlik]
        print(f"{neden}. {'32 bit' if yeni == '32' else 'bfloat16'} ile baştan başlıyor.", flush=True)
        lm = None  # eski model, yenisi açılmadan bellekten düşsün
        bellegi_bosalt()
        lm = yukle(a.model, yeni)


def _calis(a: argparse.Namespace, lm) -> int:
    """Açılmış modelle istenen işi yapar."""
    from ..manifest import manifest
    from .akis import Istek, Oturum, kos
    from .enerji import Sayac

    bilgi = manifest(a.model, precision=lm.duyarlik, data_seed=a.kelime, n_params=lm.n_parametre)
    klasor = Path(a.cikti)
    if a.komut == "teshis":
        from .teshis import teshis

        t = teshis(lm, kelime=a.kelime)
        klasor.mkdir(parents=True, exist_ok=True)
        p = klasor / f"{re.sub(r'[^\w.-]+', '-', a.model.rstrip('/').split('/')[-1])}_teshis.json"
        p.write_text(json.dumps({"arac": SURUM, "model": a.model, "teshis": t, "bildirim": bilgi}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(teshis_yaz(t) + f"\n\nyazıldı: {p}")
        return 0
    bicim = a.bicim
    istek = lambda b, **kw: Istek(a.kural, b, a.yon, a.kapsam, a.koru, a.istisna, a.kelime, a.tohum, **kw)  # noqa: E731
    if not bicim and a.yon == "onar":
        aday = Oturum(lm, istek("")).hatali_bicimler()
        if not aday:
            print(f"{rp.KURAL[a.kural]}: yüzde 5'ten çok yanlış yapılan biçim yok; düzeltilecek bir şey görünmüyor.")
            return 0
        print("Yanlış yapılan biçimler: " + ", ".join(f"{rp.bicim_adi(a.kural, b)} %{rp.sayi(w)}" for b, w in aday))
        bicim = aday[0][0]
        print(f"Düzeltilecek: {rp.bicim_adi(a.kural, bicim)}\n")
    sayac = Sayac(lm, bosta_olc=5.0 if lm.device.startswith("cuda") else 0.0)
    duzelt = a.komut == "duzelt"
    sonek = "" if duzelt else "_ongoru"
    ist = istek(bicim, prova=not getattr(a, "sifir", False))
    ad = dosya_adi(a, bicim or "olagan") + sonek
    k = kos(lm, ist, klasor, ad, a.model, bilgi, sayac, duzelt=duzelt)
    h, _ = rp.yaz(k, klasor, ad)
    print(rp.md(k) + f"\nRapor: {h}")
    if duzelt and a.birlesik:
        birlesik_yaz(lm, klasor / k["uyarlayici"], Path(a.birlesik))
        print(f"Düzeltilmiş model: {a.birlesik}")
    return 0


def birlesik_yaz(lm, uyarlayici: Path, hedef: Path) -> None:
    """Kaydedilmiş uyarlayıcıyı ağırlıklara işler ve modelin tamamını yazar."""
    import torch
    from safetensors.torch import load_file

    from ..baselines import target_modules

    w, ayar = load_file(uyarlayici / "adapter_model.safetensors"), json.loads((uyarlayici / "adapter_config.json").read_text(encoding="utf-8"))
    kat, govde = ayar["lora_alpha"] / ayar["r"], getattr(lm, "katman_yolu", "transformer.h" if lm.gpt2 else "model.layers")
    with torch.no_grad():
        for ad, mod in target_modules(lm, json.loads((uyarlayici / "nester.json").read_text(encoding="utf-8"))["tarif"]["yer"]):
            A, B = (w[f"base_model.model.{govde}.{ad}.lora_{x}.weight"].to(mod.weight.device).float() for x in "AB")
            d = (B @ A) * kat
            mod.weight.add_((d.T if mod.__class__.__name__ == "Conv1D" else d).to(mod.weight.dtype))
    hedef.mkdir(parents=True, exist_ok=True)
    tam = getattr(lm, "tam_model", lm.model)
    tam.lm_head = getattr(tam, "ozgun_kafa", tam.lm_head)  # ölçüm için değiştirilen çıkış katmanı dosyaya geçmesin
    tam.save_pretrained(hedef)
    lm.tok.save_pretrained(hedef)


if __name__ == "__main__":
    sys.exit(main())
