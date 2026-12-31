"""SpreadBench sonuç tablosu: sınama takımının karşıtlıklarını (yayılma, kendi etkisi, taşma) model model, tek sayfada gösterir.

Yeni bir şey hesaplamaz: takım raporunun (``python -m nester.bench.report``) yazdığı karşıtlık dosyasını okur ve görev görev, küçük modelden
büyüğe sıralı bir tablo yazar. Tek bir toplam puan bilerek yoktur (yayılma bazen istenir, bazen istenmez); sütunlar ayrı ayrı okunur.

  python analysis/bench_tablo.py results/bench-dev2/karsitlik_birlesik.csv   →  aynı klasörde karsitlik_birlesik_tablo.md
  python analysis/bench_tablo.py results/bench-confirm/karsitlik.csv         →  results/bench-confirm/karsitlik_tablo.md
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gorsel_notu import kind  # noqa: E402
from model_boyu import published  # noqa: E402

TASKS = {"en_number": "İngilizce sayı uyumu", "tr_harmony": "Türkçe ünlü uyumu", "hu_harmony": "Macarca ünlü uyumu", "fi_harmony": "Fince ünlü uyumu", "es_gender": "İspanyolca cinsiyet uyumu",
         "es_number": "İspanyolca sayı uyumu", "en_sentiment": "İngilizce ürün yorumu (dilbilgisi dışı görev)"}
GUARD_K = "16"  # ana takımdaki koruma örneği sayısı; hücrede yoksa eldeki en büyük değer gösterilir


def read(path: Path) -> dict[tuple[str, str], dict]:
    """Karşıtlık dosyasından {(model, görev): {parametre, kardeş, karşıtlıklar: {ad: {k: {tahmin, alt, üst, tohum}}}}}."""
    num = lambda v: float(v) if v not in ("", None) else None  # noqa: E731
    out: dict[tuple[str, str], dict] = {}
    with path.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            c = out.setdefault((r["model"], r["task"]), {"n_params": published(r["model"], float(r["n_params"])), "siblings": int(float(r["siblings"])), "contrasts": {}})
            c["contrasts"].setdefault(r["contrast"], {})[str(r["k"])] = {"estimate": num(r["estimate"]), "lo": num(r["lo"]), "hi": num(r["hi"]), "seeds": int(float(r["seeds"]))}
    return out


def pick(cell: dict, name: str) -> tuple[str, dict] | None:
    """Bir karşıtlığın gösterilecek satırı: yayılmada tek değer; korumalı karşıtlıklarda k = 16, yoksa eldeki en büyük k."""
    ks = cell["contrasts"].get(name) or {}
    if not ks:
        return None
    k = GUARD_K if GUARD_K in ks else max(ks, key=lambda x: float(x))
    return k, ks[k]


def show(cell: dict, name: str) -> str:
    """``0,98 [0,96; 1,00] (5 tohum)`` biçiminde; aralık yoksa (üçten az tohum) yalnız tahmin; karşıtlık yoksa ``–``. Olağandan farklı k yanına yazılır."""
    f = lambda v: f"{v:.2f}".replace(".", ",").replace("-", "−")  # noqa: E731
    p = pick(cell, name)
    if p is None or p[1]["estimate"] is None:
        return "–"
    k, c = p
    rng = f" [{f(c['lo'])}; {f(c['hi'])}]" if c["lo"] is not None and c["hi"] is not None else " [aralık yok]"
    return f"{f(c['estimate'])}{rng} ({c['seeds']} tohum" + (f"; k = {k}" if name != "spread" and k != GUARD_K else "") + ")"


def markdown(path: Path) -> str:
    cells = read(path)
    models = sorted({m for m, _ in cells})
    L = [f"# SpreadBench sonuç tablosu ({kind(path.parent)})", "",
         f"Betik: `analysis/bench_tablo.py`. Kaynak: `{path.name}` (sınama takımı raporunun yazdığı karşıtlık dosyası); burada yeni bir hesap yapılmaz. "
         f"{len(models)} model, {len(cells)} hücre (hücre = model × görev).", "",
         "**Nasıl okunur.** Her hücrede modelin doğru bildiği tek bir biçim ters öğretilir (LoRA, 160 adım) ve aynı kuralın hiç gösterilmeyen diğer biçimlerine (kardeşler) bakılır. Birim J'dir: "
         "+1 kurala uyuyor, 0 kural yok, −1 tam ters.", "",
         "- **Yayılma:** korumasız düzeltmeden sonra kardeş biçimlerin ne kadar ters döndüğü (−J; 1 = kural bütün biçimlerde ters döndü, 0 = hiç yayılmadı).",
         "- **Kendi etkisi:** bir kardeş biçim koruma örnekleriyle korununca, o biçimin plasebo korumaya göre ne kadar yerinde kaldığı (en büyük olası etki 2).",
         "- **Taşma:** bir kardeşi korumanın diğer kardeşleri ne kadar tuttuğu. Kendi etkisinden çok küçükse koruma yereldir: yalnız korunan biçim korunur.",
         "- Köşeli parantez, tohumlar üzerinden yüzde 95 aralığıdır; üçten az tohumda aralık verilmez. Tek bir toplam puan bilerek verilmez: yayılma bazen istenir, bazen istenmez.",
         "- **Parametre:** modelin yayımlanan boyu (`analysis/model_boyu.py`).", ""]
    for task, label in TASKS.items():
        rows = sorted(((m, c) for (m, t), c in cells.items() if t == task), key=lambda x: (x[1]["n_params"], x[0]))
        if not rows:
            continue
        L += [f"## {label} (`{task}`)", "", "| Model | Parametre (milyon) | Kardeş biçim | Yayılma | Kendi etkisi | Taşma |", "|---|---|---|---|---|---|"]
        L += [f"| {m} | {f'{c['n_params'] / 1e6:,.0f}'.replace(',', '.')} | {c['siblings']} | {show(c, 'spread')} | {show(c, 'own')} | {show(c, 'spill')} |" for m, c in rows]
        L.append("")
    other = sorted({t for _, t in cells} - set(TASKS))
    if other:
        L += ["Tabloda adı tanımlı olmayan görevler: " + ", ".join(f"`{t}`" for t in other) + ".", ""]
    L += ["Ayrıntı (yöntem yöntem J tabloları, cetvelin geçerliliği, plasebo): `python -m nester.bench.report` çıktısı; tanımlar: `docs/09_spreadbench.md`."]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        raise SystemExit(__doc__)
    src = Path(args[0])
    if not src.is_file():
        raise SystemExit(f"{src} yok: önce takım raporunu çalıştır (python -m nester.bench.report <kök>)")
    out = src.with_name(src.stem + "_tablo.md")
    out.write_text(markdown(src), encoding="utf-8")
    print(f"yazıldı: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
