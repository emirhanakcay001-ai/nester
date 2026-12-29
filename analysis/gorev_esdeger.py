"""Görev eşdeğerliği: kayıtlı doz–yanıt hücrelerinin görevleri, BUGÜNKÜ kodla yeniden kurulunca aynı mı?

  python analysis/gorev_esdeger.py <çıktı klasörü> <hücre klasörü> [<hücre klasörü> …]   →  <çıktı klasörü>/gorev_esdeger.json, gorev_esdeger.md

Neden: ``nester/`` altında bir şey değişince (ör. yeni bir kural eklenince) kod özeti değişir. Eski kayıtların yeni kodla karşılaştırılabilmesi için, eski kuralların
kelimelerinin, taşıyıcılarının ve biçimlerinin değişmediği gösterilmelidir. Her hücre kaydı, koştuğu görevin içerik özetini taşır (``digest``: kelimeler, sınıflar,
taşıyıcılar, biçimler, sıradan metin). Bu betik aynı görevi bugünkü kodla, aynı modelin belirteçleyicisiyle yeniden kurar ve özetleri karşılaştırır.
Model yüklenmez; yalnız belirteçleyici gerekir (bu bilgisayarda kayıtlı olmalı; ağa çıkılmaz). Farklı tek özet varsa çıkış kodu 1'dir.

Sınırı: görevin içeriğini karşılaştırır, puanları değil. Puanların da aynı kaldığı ayrıca bir hücre yeniden koşularak gösterilir (``analysis/esdeger.py``).
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
SKIP = ("doz_", "kilitli_", "kilit_", "tarif_", "capraz_", "onarim_", "gorev_", "k9_", "_", ".")


def hub_tokenizer(name: str):
    """Modelin belirteçleyicisi (yalnız bu bilgisayardaki kayıttan): metin → belirteç numaraları (özel belirteçsiz)."""
    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    from transformers import AutoTokenizer

    tok = AutoTokenizer.from_pretrained(name)
    return lambda text: tok(text, add_special_tokens=False).input_ids


def rebuilt_digest(rec: dict, enc, n_test: int = 400) -> str:
    """Kaydın görevi bugünkü kodla yeniden kurulur (deney betiğiyle aynı adımlar: görev, sonra dokunulan biçim başa) ve içerik özeti döner."""
    from nester.bench.tasks import load_task

    t = load_task(rec["task"], (rec.get("manifest") or {}).get("data_seed", "bench-v1"), n_test=n_test, enc=enc)
    names = [f.name for f in t.forms]
    i = names.index(rec["dokun"])
    t.forms = (t.forms[i], *t.forms[:i], *t.forms[i + 1 :])
    return t.digest()


def compare(roots: list[Path], tokenizer=hub_tokenizer) -> dict:
    """Kayıtlardaki görev özetlerini, bugünkü kodla kurulan görevlerin özetleriyle karşılaştırır."""
    from nester.manifest import code_hash

    encs: dict[str, object] = {}
    rows, failed = [], []
    for root in roots:
        for p in sorted(q for q in root.glob("*_*.json") if not q.name.startswith(SKIP) and q.with_suffix(".npz").exists()):
            rec = json.loads(p.read_text())
            name = rec["model"]
            if name not in encs:
                try:
                    encs[name] = tokenizer(name)
                except Exception as e:  # noqa: BLE001 — belirteçleyici bu bilgisayarda yoksa o modelin hücreleri karşılaştırılamaz; adı yazılır
                    encs[name] = None
                    failed.append(f"{name}: {str(e)[:120]}")
            if encs[name] is None:
                continue
            try:
                new = rebuilt_digest(rec, encs[name])
            except (ValueError, RuntimeError) as e:  # görev bugünkü kodla kurulamıyor: bu da bir farktır
                new = f"kurulamadı: {str(e)[:100]}"
            rows.append({"cell": f"{root.name}/{p.stem}", "recorded": rec.get("digest"), "rebuilt": new, "recorded_code": (rec.get("manifest") or {}).get("code_sha256")})
    same = sum(r["recorded"] == r["rebuilt"] for r in rows)
    return {"code_now": code_hash(), "recorded_codes": sorted({r["recorded_code"] for r in rows if r["recorded_code"]}), "n": len(rows), "same": same, "different": [r for r in rows if r["recorded"] != r["rebuilt"]],
            "no_tokenizer": failed, "rows": rows, "ok": bool(rows) and same == len(rows) and not failed}


def markdown(K: dict, roots: list[str]) -> str:
    L = ["# Görev eşdeğerliği: kayıtlı hücrelerin görevleri yeni kodla aynı mı? (geliştirme koşuları)", "",
         f"Betik: `analysis/gorev_esdeger.py`. Klasörler: {', '.join(f'`{r}`' for r in roots)}. Karşılaştırılan yeni kodun özeti `{K['code_now']}`; kayıtlardaki kod özetleri: {', '.join(f'`{c}`' for c in K['recorded_codes']) or '–'}.", "",
         f"**Sonuç: görev özeti aynı olan hücre {K['same']} / {K['n']}" + ("." if K["ok"] else "; EN AZ BİR GÖREV FARKLI YA DA KARŞILAŞTIRILAMADI.") + "**", "",
         "Görev özeti: kelimeler, sınıfları, taşıyıcı cümleler, biçimler ve sıradan metin. Karşılaştırılan içeriktir; puanlar değil."]
    L += [f"\nFarklı: `{r['cell']}`: kayıtta `{r['recorded']}`, yeni kodla `{r['rebuilt']}`" for r in K["different"]]
    L += [f"\nBelirteçleyici yüklenemedi: {x}" for x in K["no_tokenizer"]]
    return "\n".join(L) + "\n"


def main(out: Path, *roots: Path, tokenizer=hub_tokenizer) -> None:
    K = compare(list(roots), tokenizer)
    out.mkdir(parents=True, exist_ok=True)
    (out / "gorev_esdeger.json").write_text(json.dumps({"roots": [str(r) for r in roots]} | K, ensure_ascii=False, indent=1), encoding="utf-8")
    md = markdown(K, [str(r) for r in roots])
    (out / "gorev_esdeger.md").write_text(md, encoding="utf-8")
    print(md)
    if not K["ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main(Path(sys.argv[1]), *[Path(a) for a in sys.argv[2:]])
