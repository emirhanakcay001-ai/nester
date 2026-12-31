"""Anlatımın hüküm bölümü: karar sayfasındaki tablolar satır satır aynen mi aktarılıyor; denetimler kendi dosyalarından mı okunuyor?"""
import importlib.util
import json
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("anlatim_sonuc", Path(__file__).parents[1] / "tools" / "anlatim_sonuc.py")
an = importlib.util.module_from_spec(spec)
spec.loader.exec_module(an)

KARAR = """# Ön kayıttaki hipotezlerin kararları

Betik: `analysis/on_kayit_karar.py`. Kök: `x`. Kurallar önceden yazıldı.

Tablodaki modeller: m1, m2; hücre sayısı: 3.

| # | Hipotez | Hüküm | Kuralın baktığı sayılar |
|---|---|---|---|
| D1 | Düzeltme aynı kuralın öbür biçimlerine taşınıyor | **doğrulandı** | eşiği (10 puan) geçen hücre: 3 / 3 (gereken en az 3) |
| D3 | Kuralın türü, dil sabitken | **karışık** | fark 12,3 [−1,0; 25,1] |
| D8a | Kısa prova (ikincil) | **ayırt edilemedi** | fark 1,6 [−3,1; 7,1] (2 hücre, 11 grup) |

D1, hücre hücre (en kötü an): m1|en_number: 67,5; m2|es_number: 76,4.

## Ana sınama takımı

| Model | Görev | B1 yayılma | B2 koruma kendi biçimini tutuyor | B3 koruma yerel | Yayılma | Kendi etkisi | Taşma |
|---|---|---|---|---|---|---|---|
| gpt2-medium | en_number | **doğrulandı** | **doğrulandı** | **ölçülemedi** | 0,97 [0,91; 1,00] (5 tohum) | 0,80 [0,61; 0,93] (5 tohum) | – |

## Planlanan hücreler

Ayar dosyasında planlanan doz hücresi: 2; tabloya giren: 1.

| Hücre | Durum | Tabloda olmayan paneller (kurulamadı ya da üye değil) |
|---|---|---|
| m1|en_number | tabloda | tr_harmony |
| m2|es_number | koşamadı: bellek | – |
"""
DOC = "# Belge\n\n## 7. Deney\n\nönce\n\n<!-- DOĞRULAYICI-SONUÇ -->\n\n## 8. Sonra\n\n<!-- ANLAM -->\n"


def _root(tmp_path, with_checks=True) -> Path:
    r = tmp_path / "bench-confirm"
    (r / "dose").mkdir(parents=True)
    (r / "karar.md").write_text(KARAR, encoding="utf-8")
    if with_checks:
        (r / "_zincir.json").write_text(json.dumps({"planned": 11, "steps": [{"exit": 0}] * 11, "ok": True, "nonfinite": {}, "lock_commits": ["abcdef0123456789"]}))
        (r / "dose" / "capraz_denetim.json").write_text(json.dumps({"ok": True}))
        (r / "dose" / "kilitli_denetim.json").write_text(json.dumps({"ok": True}))
        (r / "kosul_denetim.json").write_text(json.dumps({"kayit_sayisi": 31, "farklar": [], "beklenen": {"sapma_kart": None}}))
    return r


def test_tables_are_copied_line_by_line(tmp_path):
    b = an.block(_root(tmp_path))
    for line in KARAR.splitlines():
        if line.startswith("| D") or line.startswith("| gpt2-medium") or line.startswith("Tablodaki") or line.startswith("D1, hücre") or line.startswith("Ayar dosyasında"):
            assert line in b.splitlines()  # sayı taşıyan her satır harfi harfine
    assert "| m1\\|en_number | tabloda | tr_harmony |" in b and "| m2\\|es_number | koşamadı: bellek | – |" in b  # hücre adındaki çizgi tabloyu bozmasın
    assert "## Ana sınama takımı" not in b and "**Ana sınama takımı**" in b and "**Planlanan hücreler**" in b  # belgenin başlık düzeni korunur
    assert b.startswith(an.BEGIN) and b.endswith(an.END) and "# Ön kayıttaki" not in b


def test_checks_come_from_their_own_files(tmp_path):
    good = "\n".join(an.checks(_root(tmp_path)))
    assert "11 / 11 adım çalıştı." in good and "`abcdef0123`" in good and "her sayıda aynı sonucu verdi" in good and "geçti." in good and "31 kayıt, fark 0." in good
    r = _root(tmp_path / "b", with_checks=False)
    bare = "\n".join(an.checks(r))
    assert bare.count("kaydı yok") == 4  # zincir, yeniden hesap, bütünlük, koşul: hiçbiri yapılmış sayılmaz
    (r / "_zincir.json").write_text(json.dumps({"planned": 11, "steps": [{"exit": 0}] * 6 + [{"exit": 1}], "ok": False, "nonfinite": {"a.npz": 3}}))
    (r / "dose" / "capraz_denetim.json").write_text(json.dumps({"ok": False}))
    (r / "kosul_denetim.json").write_text(json.dumps({"kayit_sayisi": 31, "farklar": [{}, {}], "beklenen": {"sapma_kart": {"sapma": "1", "kart": "H100", "bellek": "80GB"}}}))
    bad = "\n".join(an.checks(r))
    assert "6 / 11 adım çalıştı; **zincir durdu**." in bad and "Sonlu olmayan sayı bulunan dosya: 1." in bad and "**en az bir sayı farklı ya da eksik**" in bad
    assert "31 kayıt, fark 2; ekran kartı, koşudan önce bildirilen sapmayla H100 80 GB (sapma 1, `preregistration/sapmalar.md`)." in bad


def test_placeholder_is_filled_then_the_block_is_replaced_in_place(tmp_path):
    root, doc = _root(tmp_path), tmp_path / "belge.md"
    doc.write_text(DOC, encoding="utf-8")
    assert an.main(["--denetle"], doc, root) == 1 and doc.read_text(encoding="utf-8") == DOC  # denetim dosyaya dokunmaz
    assert an.main([], doc, root) == 0
    first = doc.read_text(encoding="utf-8")
    assert "<!-- DOĞRULAYICI-SONUÇ -->" not in first and first.count(an.BEGIN) == 1 and "önce\n\n" + an.BEGIN in first and "## 8. Sonra\n\n<!-- ANLAM -->" in first
    assert an.main(["--denetle"], doc, root) == 0 and an.main([], doc, root) == 0 and doc.read_text(encoding="utf-8") == first  # yinelenince aynı
    (root / "karar.md").write_text(KARAR.replace("**karışık**", "**doğrulandı**"), encoding="utf-8")  # karar sayfası değişirse bölüm eskir
    assert an.main(["--denetle"], doc, root) == 1 and an.main([], doc, root) == 0
    assert "| D3 | Kuralın türü, dil sabitken | **doğrulandı** |" in doc.read_text(encoding="utf-8") and doc.read_text(encoding="utf-8").count(an.BEGIN) == 1


def test_missing_source_or_target_is_said_plainly(tmp_path):
    doc = tmp_path / "belge.md"
    doc.write_text(DOC, encoding="utf-8")
    with pytest.raises(SystemExit, match="önce sonuç zincirini çalıştır"):
        an.main([], doc, tmp_path / "yok")
    with pytest.raises(SystemExit, match="hipotez tablosu bulunamadı"):
        an.parts("# başka bir sayfa\n\nmetin\n")
    with pytest.raises(SystemExit, match="nereye yazılacağı bilinmiyor"):
        an.apply("yer tutucusu olmayan belge", "x")
