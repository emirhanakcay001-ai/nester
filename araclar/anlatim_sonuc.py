"""Anlatım belgesinin "doğrulayıcı deneyin hükümleri" bölümünü, kilitli betiğin yazdığı sayfadan aynen aktarır.

Hüküm tablosundaki sayılar elle kopyalanırsa hata yapılabilir. Bu betik ``results/bench-confirm/karar.md`` içindeki tabloları
(hipotezler, ana sınama takımı, planlanan hücreler) satır satır alır ve ``anlatim/NESTER_nedir.md`` içindeki iki işaret arasına yazar; altına
denetimlerin sonucunu ekler (sonuç zinciri, bağımsız yeniden hesap, koşul denetimi; her biri kendi dosyasından okunur). Hiçbir sayı üretmez,
yuvarlamaz, yorumlamaz. Yorum, belgenin diğer bölümlerindedir.

  python araclar/anlatim_sonuc.py                  →  anlatim/NESTER_nedir.md içindeki bölüm yenilenir
  python araclar/anlatim_sonuc.py --denetle         bölüm güncel mi (değilse çıkış kodu 1; dosyaya dokunmaz)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "anlatim" / "NESTER_nedir.md"
CONFIRM = ROOT / "results" / "bench-confirm"
NAME = "DOĞRULAYICI-SONUÇ"
BEGIN, END = f"<!-- {NAME}:BAŞ (bu bölümü araclar/anlatim_sonuc.py yazar; elle düzenlenmez) -->", f"<!-- {NAME}:SON -->"
HOLDER = f"<!-- {NAME} -->"  # bölüm ilk kez yazılmadan önceki yer tutucu


def parts(text: str) -> dict[str, list[str]]:
    """Karar sayfasının üç parçası, satır satır ve değiştirilmeden: hipotezler (tablo ve hücre dökümleri), takım, planlanan hücreler."""
    lines = text.splitlines()
    heads = [i for i, x in enumerate(lines) if x.startswith("## ")]
    start = next((i for i, x in enumerate(lines) if x.startswith("Tablodaki modeller")), None)
    if start is None or not any(x.startswith("| # | Hipotez | Hüküm |") for x in lines):
        raise SystemExit("karar sayfası beklenen biçimde değil: hipotez tablosu bulunamadı")

    def section(title: str) -> list[str]:
        i = next((h for h in heads if lines[h].strip() == f"## {title}"), None)
        if i is None:
            return []
        j = next((h for h in heads if h > i), len(lines))
        return strip(lines[i + 1:j])

    def strip(block: list[str]) -> list[str]:
        while block and not block[0].strip():
            block = block[1:]
        while block and not block[-1].strip():
            block = block[:-1]
        return block

    return {"hipotezler": strip(lines[start:heads[0] if heads else len(lines)]), "takim": section("Ana sınama takımı"), "hucreler": section("Planlanan hücreler")}


def checks(root: Path) -> list[str]:
    """Denetimlerin sonucu, her biri kendi dosyasından; dosya yoksa öyle yazılır (denetim yapılmış sayılmaz)."""
    def read(name: str):
        p = root / name
        try:
            return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None
        except ValueError:
            return None

    out = []
    z = read("_zincir.json")
    if z is None:
        out.append("- Sonuç zinciri: kaydı yok (`_zincir.json`); çözümleme adımlarının hepsinin çalıştığı söylenemez.")
    else:
        done = sum(s.get("exit") == 0 for s in z.get("steps", []))
        out.append(f"- Sonuç zinciri (`_zincir.md`): {done} / {z.get('planned')} adım çalıştı" + ("." if z.get("ok") else "; **zincir durdu**.")
                   + (" Sonlu olmayan sayı taraması: yok." if not z.get("nonfinite") else f" Sonlu olmayan sayı bulunan dosya: {len(z['nonfinite'])}."))
        if z.get("lock_commits"):
            out.append("- Öngörülerin, düzeltmelerden önce kaydedildiği sürüm: " + ", ".join(f"`{c[:10]}`" for c in z["lock_commits"]) + " (`doz/kilitli_denetim.md`, `resmi/kilit_kaydi.md`).")
    c = read("doz/capraz_denetim.json")
    out.append("- Bağımsız yeniden hesap (`doz/capraz_denetim.md`): " + ("kaydı yok." if c is None else "iki ayrı kod her sayıda aynı sonucu verdi." if c.get("ok") else "**en az bir sayı farklı ya da eksik**."))
    k = read("doz/kilitli_denetim.json")
    out.append("- Bütünlük denetimi (`doz/kilitli_denetim.md`; öngörüler gerçekten düzeltmelerden önce mi kaydedildi): " + ("kaydı yok." if k is None else "geçti." if k.get("ok") else "**geçmedi**."))
    d = read("kosul_denetim.json")
    if d is None:
        out.append("- Koşul denetimi: kaydı yok (`kosul_denetim.json`).")
    else:
        dev = (d.get("beklenen") or {}).get("sapma_kart")
        out.append(f"- Koşul denetimi (`kosul_denetim.md`; kayıtlar ön kayıttaki koşullarla mı üretildi): {d.get('kayit_sayisi')} kayıt, fark {len(d.get('farklar') or [])}"
                   + (f"; ekran kartı, koşudan önce bildirilen sapmayla {dev['kart']} {re.sub('GB$', ' GB', dev['bellek'])}".rstrip() + f" (sapma {dev['sapma']}, `resmi/sapmalar.md`)" if dev else "") + ".")
    return out


def block(root: Path) -> str:
    """İki işaret arasına yazılacak bölüm."""
    src = root / "karar.md"
    if not src.is_file():
        raise SystemExit(f"{src} yok: önce sonuç zincirini çalıştır (python araclar/resmi_sonuc.py)")
    p = parts(src.read_text(encoding="utf-8"))
    rel = "results/bench-confirm"
    L = [BEGIN, "", "### 7.4. Hükümler", "",
         f"Aşağıdaki tabloları `{rel}/karar.md` dosyasından değiştirmeden aldım. O dosyayı, ön kayıtla birlikte kilitlediğim betik (`analysis/on_kayit_karar.py`) üretir: hangi sayıya "
         "bakılacağı ve hangi eşikte ne deneceği sonuçlardan önce belirlenmişti. Birim, en kötü andaki yanlış oranı artışıdır (yüzde puanı); köşeli parantez yüzde 95 aralığını gösterir.", ""]
    L += p["hipotezler"]
    L += ["", "**Ana sınama takımı**", ""] + (p["takim"] or ["(karar sayfasında bu bölüm yok)"])
    if p["hucreler"]:  # hücre adı "model|kural" biçimindedir; tablo sütunlarını bozmasın diye o çizgi kaçış işaretiyle yazılır (içerik aynı kalır)
        L += ["", "**Planlanan hücreler**", ""] + [re.sub(r"^\| ([^| ]+)\|([^| ]+) \|", r"| \1\\|\2 |", x) for x in p["hucreler"]]
    L += ["", "### 7.5. Denetimler", "", "Sonuçlara güvenmeden önce yaptığım denetimler; her satır kendi dosyasından okunur:", ""] + checks(root)
    return "\n".join(L + ["", END])


def apply(doc: str, new: str) -> str:
    """Belgedeki yer tutucuyu ya da daha önce yazılmış bölümü ``new`` ile değiştirir; ikisi de yoksa SystemExit."""
    if BEGIN in doc and END in doc:
        i, j = doc.index(BEGIN), doc.index(END) + len(END)
        return doc[:i] + new + doc[j:]
    if doc.count(HOLDER) == 1:
        return doc.replace(HOLDER, new)
    raise SystemExit(f"belgede ne '{HOLDER}' yer tutucusu ne de yazılmış bölüm var; nereye yazılacağı bilinmiyor")


def main(argv: list[str] | None = None, doc: Path = DOC, root: Path = CONFIRM) -> int:
    args = sys.argv[1:] if argv is None else argv
    old = doc.read_text(encoding="utf-8")
    new = apply(old, block(root))
    if "--denetle" in args:
        print("bölüm güncel" if new == old else "bölüm güncel DEĞİL: python araclar/anlatim_sonuc.py")
        return 0 if new == old else 1
    doc.write_text(new, encoding="utf-8")
    n = len(re.findall(r"^\| (?:D\d+[ab]?|B\d) \|", new, flags=re.M))
    print(f"yazıldı: {doc.relative_to(ROOT) if doc.is_relative_to(ROOT) else doc} ({'değişti' if new != old else 'aynı'}; hipotez satırı: {n})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
