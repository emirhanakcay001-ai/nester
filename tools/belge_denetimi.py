"""Belgelerdeki göndermeler yerinde mi? Var olmayan bir dosyayı gösteren bağlantıları ve yolları bulur.

Projedeki Markdown belgelerinde üç şeye bakar:

0. Tablolar: boş bir satırla ikiye bölünmüş tablo (alttaki satırlar tablo olarak görünmez).
1. Bağlantılar: ``[metin](yol)``. Ağ adresi olmayan her bağlantının gösterdiği dosya ya da klasör var olmalı.
2. Ters tırnak içindeki dosya yolları: ``results/dev/k7_ozet.md`` gibi, projenin bir üst klasörüyle başlayan yollar var olmalı.
   Yer tutucu (``<kök>``), yıldız (``k7_dose_*``) ya da üç nokta taşıyanlar yol sayılmaz.

Taranmayanlar: betiklerin ``results/`` altına yazdığı raporlar, ``models/`` altındaki model dökümü (belge değil, çıktıdır) ve çalışma günlüğü (tarihçedir:
dosyaları o günkü adlarıyla anar). Bilerek var olmayan bir yolu gösteren göndermeler ``tools/belge_istisnalari.txt`` dosyasına nedenleriyle yazılır:
``belge | yol | neden``. Belge yerine ``*`` yazılırsa satır bütün belgelerde o yolla BAŞLAYAN göndermeleri kapsar (henüz
oluşmamış bir klasör için); klasör oluşunca ya da satır hiçbir eksikle eşleşmeyince betik o satırın silinmesini ister.

  python tools/belge_denetimi.py          eksik gönderme varsa çıkış kodu 1
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(ROOT))
from tools.layout import current_path  # noqa: E402
TOPS = ("nester", "experiments", "analysis", "tools", "docs", "preregistration", "results", "tests", "data", "guide", "models", "publishing")
SKIP = ("results/", "models/", "docs/lab_log.md")  # betiklerin yazdığı raporlar ve model dökümü belge sayılmaz; günlük tarihçedir
EXCEPTIONS = Path(__file__).with_name("belge_istisnalari.txt")
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\s]+)\)")
TICK = re.compile(r"`([^`\n]+)`")
PLACEHOLDER = re.compile(r"[*<>{}…$]|\.\.\.")


def documents(root: Path = ROOT) -> list[Path]:
    """Taranacak belgeler: projedeki Markdown dosyaları (``SKIP`` altındakiler, gizli klasörler ve paket bilgisi hariç)."""
    out = []
    for base, dirs, files in os.walk(root):
        rel = lambda name: (Path(base) / name).relative_to(root).as_posix()  # noqa: B023, E731
        dirs[:] = [d for d in dirs if not d.startswith(".") and not d.endswith(".egg-info") and rel(d) + "/" not in SKIP]
        out += [Path(base) / f for f in files if f.endswith(".md") and rel(f) not in SKIP]
    return sorted(out)


def link_targets(text: str) -> list[str]:
    """Belgedeki yerel bağlantıların hedefleri (ağ adresleri ve sayfa içi çapalar hariç; ``#bölüm`` ve ``:satır`` ekleri atılır)."""
    out = []
    for t in LINK.findall(text):
        if re.match(r"[a-z][a-z0-9+.-]*:", t) or t.startswith("#"):
            continue
        t = re.sub(r":\d+$", "", t.split("#")[0])
        if t:
            out.append(t)
    return out


def tick_paths(text: str) -> list[str]:
    """Ters tırnak içinde, projenin bir üst klasörüyle başlayan yollar. Komut satırıysa içindeki her yol ayrı alınır; yer tutuculu olanlar alınmaz."""
    out = []
    for t in TICK.findall(text):
        for w in t.split():
            w = w.strip("'\"()[],;:").rstrip(".")
            if "/" in w and w.split("/")[0] in TOPS and not PLACEHOLDER.search(w) and not w.startswith("-"):
                out.append(re.sub(r":\d+$", "", w.split("::")[0]))
    return out


def exceptions(path: Path = EXCEPTIONS) -> dict[str, str]:
    """Bilerek var olmayan yolu gösteren göndermeler: ``belge | yol | neden`` satırları → {"belge | yol": neden}. Belge ``*`` ise yol bir ön ektir."""
    out = {}
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            parts = [x.strip() for x in line.split("|")]
            if len(parts) == 3 and all(parts) and not line.lstrip().startswith("#"):
                out[f"{parts[0]} | {parts[1]}"] = parts[2]
    return out


def missing(docs: list[Path], root: Path = ROOT) -> list[dict]:
    """Karşılığı olmayan göndermeler: {belge, yol, tur}. Bağlantı belgenin klasörüne göre, ters tırnaklı yol proje köküne göre çözülür."""
    out = []
    for d in docs:
        text = d.read_text(encoding="utf-8")
        rel = str(d.relative_to(root))
        seen = set()
        for t in link_targets(text):
            if t not in seen and not (d.parent / t).exists() and not (root / t.lstrip("/")).exists():
                out.append({"belge": rel, "yol": t, "tur": "bağlantı"})
            seen.add(t)
        for t in tick_paths(text):
            if rel in {"preregistration/on_kayit.md", "preregistration/tool/on_kayit.md", "preregistration/tool/sapmalar.md"}:
                t = current_path(t)
            if t not in seen and not (root / t).exists():
                out.append({"belge": rel, "yol": t, "tur": "yol"})
            seen.add(t)
    return out


def split_tables(docs: list[Path], root: Path = ROOT) -> list[str]:
    """Boş bir satırla ikiye bölünmüş tablolar (``belge:satır``): boş satırdan sonraki tablo satırlarının başlığı olmaz ve düz yazı gibi görünür.

    Ölçüt: boş satırın üstü de altı da tablo satırı, ve alttaki satırı bir başlık ayracı (``|---|``) izlemiyor (izliyorsa o ayrı bir tablodur).
    """
    out = []
    for d in docs:
        L = d.read_text(encoding="utf-8").split("\n")
        for k in range(1, len(L) - 1):
            if L[k] == "" and L[k - 1].startswith("|") and L[k + 1].startswith("|") and not (k + 2 < len(L) and re.fullmatch(r"\|[-: |]+\|", L[k + 2].strip())):
                out.append(f"{d.relative_to(root)}:{k + 1}")
    return out


def audit(docs: list[Path], root: Path = ROOT, allowed: dict[str, str] | None = None) -> dict:
    """Eksik göndermeleri istisnalarla karşılaştırır: gerçek eksikler, istisna sayılanlar ve artık gerekmeyen istisna satırları."""
    allowed = allowed or {}
    wild = {k[4:]: v for k, v in allowed.items() if k.startswith("* | ")}  # ön ek → neden

    def why(m: dict) -> str | None:
        exact = allowed.get(f"{m['belge']} | {m['yol']}")
        return exact or next((v for pre, v in wild.items() if m["yol"].startswith(pre)), None)

    miss = [m | {"neden": why(m)} for m in missing(docs, root)]
    used = {f"{m['belge']} | {m['yol']}" for m in miss} | {f"* | {pre}" for pre in wild if any(m["yol"].startswith(pre) for m in miss) and not (root / pre).exists()}
    return {"belge_sayisi": len(docs), "eksik": [{k: v for k, v in m.items() if k != "neden"} for m in miss if not m["neden"]],
            "istisna": [m for m in miss if m["neden"]], "gereksiz_istisna": sorted(k for k in allowed if k not in used), "bolunmus_tablo": split_tables(docs, root)}


def main() -> int:
    a = audit(documents(), ROOT, exceptions())
    print(f"{a['belge_sayisi']} belge tarandı; karşılığı olmayan gönderme: {len(a['eksik'])}; bilerek bırakılan (istisna): {len(a['istisna'])}")
    for m in a["eksik"]:
        print(f"  EKSİK {m['belge']}: {m['yol']} ({m['tur']})")
    for k in a["gereksiz_istisna"]:
        print(f"  GEREKSİZ İSTİSNA {k} (artık eksik değil; satırı sil)")
    for k in a["bolunmus_tablo"]:
        print(f"  BÖLÜNMÜŞ TABLO {k} (boş satır tabloyu ikiye bölüyor; alttaki satırlar tablo olarak görünmez)")
    return 1 if a["eksik"] or a["gereksiz_istisna"] or a["bolunmus_tablo"] else 0


if __name__ == "__main__":
    sys.exit(main())
