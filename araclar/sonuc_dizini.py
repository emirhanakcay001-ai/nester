"""Sonuç klasörlerinin dizini: ``results/`` altında ne var, hangi çalışmanın çıktısı, hangi betik yazdı, ne zaman ve hangi kodla koştu?

Açıklamalar bu dosyadaki ``ENTRIES`` listesindedir ve çalışmanın sırasını izler (ön denemelerden doğrulayıcı deneye). Sayılar (dosya sayısı,
bildirimli kayıt, zaman aralığı, kart, kod özeti) kayıtların bildirimlerinden okunur; elle yazılmaz. ``results/`` ya da ``results/dev/`` altında
listede karşılığı olmayan bir şey varsa betik adını yazar ve çıkış kodu 1 olur: dizin eksik kalmasın.

  python araclar/sonuc_dizini.py            →  results/DIZIN.md
"""
from __future__ import annotations

import fnmatch
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = "results/DIZIN.md"
PARENTS = ("results", "results/dev")  # doğrudan çocuklarının hepsi dizinde bulunmalı
OWN = ("results/DIZIN.md", "results/dev", "results/.gitkeep", "results/.DS_Store", "results/dev/.DS_Store")  # dizinin kendisi ve ayrıca dökülen klasör

# (bölüm, yol ya da desen, ne, yazan betik, okunacak belge). Sıra: çalışmanın sırası.
ENTRIES: list[tuple[str, str, str, str, str]] = [
    ("1. Sınama takımından önceki denemeler", "results/dev/g2_*", "G2: koruma metni neyi içeriyorsa düzeltme oraya yayılmıyor mu?", "experiments/g2_what_you_preserve.py", "docs/01_FIKIR.md"),
    ("1. Sınama takımından önceki denemeler", "results/dev/g3_*", "G3 (kalkan): koruma tek bir kardeş biçime verilince yayılma nasıl değişiyor?", "experiments/g3_shield.py", "docs/01_FIKIR.md"),
    ("1. Sınama takımından önceki denemeler", "results/dev/fig_g3_*", "G3'ün görselleri ve görselin sayıları", "analysis/fig_shield.py", "docs/01_FIKIR.md"),
    ("2. Ana sınama takımı: SpreadBench (geliştirme)", "results/bench-dev", "14 modelde görev hücreleri, 5 tohum: yöntemler, plasebo, eşleştirilmiş karşıtlıklar", "python -m nester.bench.run · python -m nester.bench.report", "docs/09_SPREADBENCH.md"),
    ("2. Ana sınama takımı: SpreadBench (geliştirme)", "results/bench-dev2", "Aynı takımın, kod özeti değiştikten sonra ayrı klasörde koşan hücreleri (mGPT · Fince; ürün yorumunun eksik tohumları); iki klasörün birleşik sonuç tablosu: `karsitlik_birlesik_tablo.md`", "python -m nester.bench.run · analysis/bench_tablo.py", "docs/09_SPREADBENCH.md"),
    ("3. Keşif: öngörü, harita, kapsam, tekrarlanabilirlik", "results/dev/k2_radar", "K2: düzeltmeden önce öngörü (gradyan benzerliği) ön denemesi", "analysis/radar.py", "docs/arastirma_notlari/K2_radar_on_denemesi.md"),
    ("3. Keşif: öngörü, harita, kapsam, tekrarlanabilirlik", "results/dev/k3_harita", "K3: harita deneyinin ilk hücreleri (düzeltme başka nereleri oynatıyor; yalnız eğitimin sonu)", "experiments/k3_harita.py", "docs/arastirma_notlari/K3_harita_ilk_sonuclar.md"),
    ("3. Keşif: öngörü, harita, kapsam, tekrarlanabilirlik", "results/dev/denetim", "Yan etki denetim aracının örnek çıktısı (tek hücre)", "araclar/denetim.py", "docs/10_DENETIM_ARACI.md"),
    ("3. Keşif: öngörü, harita, kapsam, tekrarlanabilirlik", "results/dev/k4_kod_esdegerligi", "Kod özeti değişince aynı işler aynı sayıyı veriyor mu?", "analysis/esdeger.py", "docs/09_SPREADBENCH.md"),
    ("3. Keşif: öngörü, harita, kapsam, tekrarlanabilirlik", "results/dev/k5_kapsam", "Hangi model hangi kuralı biliyor (ölçümle)?", "analysis/kapsam.py", "docs/arastirma_notlari/K5_uc_dilli_matris.md"),
    ("3. Keşif: öngörü, harita, kapsam, tekrarlanabilirlik", "results/dev/k5_harita", "K5: üç dilli harita matrisi (fiil havuzu, ilgisiz çiftler, başka dilin kuralı, gerçek kelimeler, onarım)", "experiments/k3_harita.py · analysis/harita.py · analysis/beceri.py", "docs/arastirma_notlari/K5_uc_dilli_matris.md"),
    ("3. Keşif: öngörü, harita, kapsam, tekrarlanabilirlik", "results/dev/k6_tekrar", "Aynı kod ve tohumla iki koşu birebir aynı mı (katı belirli kip)?", "experiments/k6_belirli.py", "docs/09_SPREADBENCH.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz", "Betiğin ilk denemesi (tek hücre)", "experiments/k7_doz.py", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_ilk", "İlk küme (ana kümeden önce koşan hücreler)", "experiments/k7_doz.py", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_tam", "Ana küme (geliştirme): duraklar, grup türüne göre yol, silinme anı öngörüsü", "experiments/k7_doz.py · analysis/doz.py", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_kilitli", "Kilitli sınama: geliştirme kümesinde bulunmayan modeller; öngörüler düzeltmelerden önce kaydedildi", "experiments/k7_doz.py · analysis/doz.py kilitli · analysis/kilit_denetim.py", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_onar", "Onarım yönü (bozuk kuralı geri getirme), küçük modeller", "experiments/k7_doz.py --yon onar", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_korumasiz", "Sağlamlık: metin koruması kapalı", "experiments/k7_doz.py · analysis/doz.py karsilastir", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_yavas", "Sağlamlık: düşük öğrenme hızı", "experiments/k7_doz.py · analysis/doz.py karsilastir", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_uzun", "Sağlamlık: uzun eğitim (160 adımın ötesi)", "experiments/k7_doz.py --adimlar", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_rutbe16", "Sağlamlık: uyarlayıcının rütbesi 16", "experiments/k7_doz.py · analysis/doz.py karsilastir", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_tumkatman", "Sağlamlık: uyarlayıcı bütün doğrusal katmanlarda", "experiments/k7_doz.py · analysis/doz.py karsilastir", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_tekkatman", "Sağlamlık: uyarlayıcı tek katmanda", "experiments/k7_doz.py · analysis/doz.py karsilastir", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_veri2", "Sağlamlık: başka uydurma kelimeler", "experiments/k7_doz.py · analysis/doz.py karsilastir", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_tohum10", "Sağlamlık: on tohum", "experiments/k7_doz.py · analysis/doz.py karsilastir", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_yarim", "Denetim: 32 bitte koşmuş üç hücre 16 bitte", "experiments/k7_doz.py --half · analysis/doz.py karsilastir", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_phi32", "Denetim: Phi-4-mini'nin iki hücresi A100'de 32 bitte", "experiments/k7_doz.py · analysis/doz.py karsilastir", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_doz_donanim", "Denetim: T4'te koşmuş iki hücre A100'de (kart türü sayıyı oynatıyor mu?)", "experiments/k7_doz.py · analysis/doz.py karsilastir · analysis/esdeger.py", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("4. Doz–yanıt: düzeltmenin yolu boyunca ölçüm ve ön izleme", "results/dev/k7_ozet.*", "Geliştirme koşularının başlık sayıları tek sayfada, kaynak dosyalarıyla", "analysis/k7_ozet.py", "docs/arastirma_notlari/K7_doz_yanit.md"),
    ("5. Dört göz: yayılmayı kuralın türü mü belirliyor, dil mi?", "results/dev/k9_kapsam", "Altıncı kuralı (İspanyolca sayı uyumu) hangi model biliyor?", "analysis/kapsam.py", "docs/arastirma_notlari/K9_kural_mi_dil_mi.md"),
    ("5. Dört göz: yayılmayı kuralın türü mü belirliyor, dil mi?", "results/dev/k9_esdeger", "Yeni kodla eski sayılar aynı mı; yan yana koşu ile tek başına koşu aynı mı?", "analysis/esdeger.py · analysis/gorev_esdeger.py", "docs/arastirma_notlari/K9_kural_mi_dil_mi.md"),
    ("5. Dört göz: yayılmayı kuralın türü mü belirliyor, dil mi?", "results/dev/k9_kural_dil", "Dört göz (geliştirme): kuralın türü × dil; beş model, üçer hücre", "experiments/k7_doz.py · analysis/k9_tablo.py · analysis/capraz_denetim.py", "docs/arastirma_notlari/K9_kural_mi_dil_mi.md"),
    ("6. Doğrulayıcı deneyin hazırlığı: provalar ve denetimler", "results/dev/k8_hat_provasi*", "Resmî deney hattının mekanik provaları (atılacak kopyada, geliştirme modelleriyle; deney değildir, sayıları kullanılmaz)", "araclar/hat_provasi.py", "resmi/README.md"),
    ("6. Doğrulayıcı deneyin hazırlığı: provalar ve denetimler", "results/dev/k10_ekran_karti_provasi", "Asıl deneyden önce ekran kartında kısa prova: resmî komutlar, geliştirme modelleriyle ve başka kelime tohumuyla (deney değildir; sayılara bakılmaz)", "araclar/ekran_karti_provasi.py", "resmi/README.md"),
    ("6. Doğrulayıcı deneyin hazırlığı: provalar ve denetimler", "results/dev/k11_kural_sinamasi", "Karar kuralının sınaması (benzetim, ölçüm değil): ön kayıttaki birincil hipotezlerin kuralı fark yokken ne sıklıkla doğrulandı der; geliştirme verisiyle, asıl sonuçlar görülmeden", "analysis/kural_sinamasi.py", "resmi/README.md"),
    ("6. Doğrulayıcı deneyin hazırlığı: provalar ve denetimler", "results/dev/k10_kart_denetimi*", "Kart denetimi: A100'de koşmuş iki geliştirme hücresi başka kartta (ön kayıttaki kart verilmezse; kuralı resmi/sapmalar.md içinde, koşudan önce yazıldı)", "araclar/kart_denetimi.py · experiments/k7_doz.py · analysis/doz.py karsilastir · analysis/esdeger.py", "resmi/sapmalar.md"),
    ("7. Doğrulayıcı (asıl) deney", "results/bench-confirm", "Ön kayıtlı deney: kilitli kod, kuradan üretilen kelimeler, geliştirmede kullanılmamış modeller; hükümler `karar.md` içinde", "araclar/resmi_deney.py · araclar/resmi_sonuc.py", "resmi/README.md"),
    ("8. Doğrulayıcı deneyden sonra: yan etkiyi önleme denemeleri (keşif)", "results/dev/k12_cok_dilli", "İki koruma denemesi: koruma metnine başka dillerin metnini katmak ve riskli kuralın örneklerini eklemek, başka dildeki kurala sızmayı azaltıyor mu? (olağan tarif aynı makinede yeniden koştu)", "experiments/k12_cok_dilli_koruma.py", "docs/arastirma_notlari/K12_cok_dilli_koruma.md"),
    ("9. Aracın ikinci sürümü: geliştirme (keşif)", "results/dev/k13_ozet.*", "Aracın geliştirme koşularının başlık sayıları: koruma, kapsam, onarım, istisnalar", "analysis/k13_ozet.py", "docs/arastirma_notlari/K13_arac.md"),
    ("9. Aracın ikinci sürümü: geliştirme (keşif)", "results/dev/k13_ongoru", "Öngörücünün sınaması (her model ailesi sırayla dışarıda), yayılmayı neyin belirlediği ve görseller", "analysis/k13_ongoru.py · analysis/fig_k13.py", "docs/arastirma_notlari/K13_arac.md"),
    ("9. Aracın ikinci sürümü: geliştirme (keşif)", "results/dev/k13_koruma*", "Koruma tariflerinin yan yana denemeleri: aynı düzeltme, aynı kelimeler, değişen yalnız koruma (`k13_koruma` ilk denemeler; `k13_koruma2` ekran kartında 16 bit; `k13_koruma16` yarıda kesilen ilk deneme; `k13_koruma_mac` küçük model)", "experiments/k13_arac_gelistirme.py · analysis/k13_koruma.py", "docs/arastirma_notlari/K13_arac.md"),
    ("9. Aracın ikinci sürümü: geliştirme (keşif)", "results/dev/k13_kapsam", "Dar kapsam: yalnız tek biçim değişsin, kuralın öteki biçimleri yerinde kalsın", "experiments/k13_arac_gelistirme.py · analysis/k13_koruma.py", "docs/arastirma_notlari/K13_arac.md"),
    ("9. Aracın ikinci sürümü: geliştirme (keşif)", "results/dev/k13_onarim*", "Modellerin gerçek hatalarının onarımı: tek biçim öğretildi, geri kalanı ölçüldü", "experiments/k13_arac_gelistirme.py · analysis/k13_ozet.py", "docs/arastirma_notlari/K13_arac.md"),
    ("9. Aracın ikinci sürümü: geliştirme (keşif)", "results/dev/k13_istisna*", "Kurala uymayan gerçek kelimeler: listeyi korumanın, listede olan ve olmayan istisnalara etkisi (`k13_istisnasiz`: aracın son hâli, listesiz)", "experiments/k13_arac_gelistirme.py · analysis/k13_ozet.py", "docs/arastirma_notlari/K13_arac.md"),
    ("9. Aracın ikinci sürümü: geliştirme (keşif)", "results/dev/k13_secim", "Hangi biçimi öğretmeli? Bir kuralın her hatalı biçimi ayrı ayrı onarıldı ve sıfır adım öngörüsüyle karşılaştırıldı", "experiments/k13_arac_gelistirme.py · analysis/k13_secim.py", "docs/arastirma_notlari/K13_arac.md"),
    ("9. Aracın ikinci sürümü: geliştirme (keşif)", "results/dev/k13_teshis", "Sınama için aday modellerin teşhisi: hangi kuralı biliyor, hangi biçimde yanlış yapıyor (eğitim yok; hücreler buradan mekanik kuralla seçildi)", "experiments/k13_teshis.py", "resmi/arac/on_kayit.md"),
    ("9. Aracın ikinci sürümü: geliştirme (keşif)", "results/dev/k14_prova*", "Sınama betiğinin kilitten önceki provaları (geliştirme modelleri, başka kelimeler; deney değildir): `k14_prova` Mac'te, `k14_prova_kart` ekran kartında, enerji ölçümüyle; `k14_prova_surum` sınamadan sonraki küçük kod düzeltmesinin hiçbir sayıyı değiştirmediğini gösteren eş koşular", "experiments/k14_arac_sinamasi.py", "resmi/arac/on_kayit.md"),
    ("10. Aracın doğrulayıcı sınaması", "results/arac-sinama", "Ön kayıtlı sınama: kilitli araç, kuradan üretilen kelimeler, hiç eğitilmemiş model aileleri; hükümler `karar.md`, bağımsız yeniden hesap `capraz_denetim.md`, model model döküm `ek.md`, daha güçlü basit tahminlerle karşılaştırma `taban.md` içinde (`yarim/`: 16 bitte taşıp yarıda kalan tek kayıt)", "experiments/k14_arac_sinamasi.py · analysis/arac_karar.py · analysis/arac_capraz.py · analysis/arac_ek.py · analysis/arac_taban.py", "docs/arastirma_notlari/K14_arac_sinamasi.md"),
    ("11. Aracın örnek raporları", "results/arac", "Aracın komut satırından üretilmiş örnek teşhis, öngörü ve düzeltme raporları", "python -m nester.arac", "docs/10_DENETIM_ARACI.md"),
    ("12. Koşu günlükleri", "results/kosu*.log", "Colab makinelerinin koşu günlükleri (her makinenin kendi numarasıyla; `kosu.log` en son indirilen)", "araclar/colab.py", "docs/08_TEKNIK_NOTLAR.md"),
    ("12. Koşu günlükleri", "results/colab_emniyet.log", "Boşta kalan makineyi kapatan bekçinin kaydı", "araclar/colab.py emniyet", "docs/08_TEKNIK_NOTLAR.md"),
]
OPTIONAL = ("results/bench-confirm", "results/colab_emniyet.log", "results/dev/k10_ekran_karti_provasi", "results/dev/k10_kart_denetimi*", "results/dev/k12_cok_dilli", "results/arac-sinama", "results/arac", "results/dev/k13_secim", "results/dev/k14_prova*")  # henüz oluşmamış olabilir


def matches(root: Path, pattern: str) -> list[Path]:
    """Desene uyan, ``PARENTS`` klasörlerinden birinin doğrudan çocuğu olan yollar (sıralı)."""
    parent, name = pattern.rsplit("/", 1)
    base = root / parent
    return sorted(p for p in base.iterdir() if fnmatch.fnmatchcase(p.name, name)) if base.is_dir() else []


def files_of(paths: list[Path]) -> list[Path]:
    """Yolların altındaki bütün dosyalar."""
    out: list[Path] = []
    for p in paths:
        out += [q for q in sorted(p.rglob("*")) if q.is_file()] if p.is_dir() else [p]
    return [f for f in out if f.name != ".DS_Store"]


def stats(files: list[Path]) -> dict:
    """Dosyalardan okunan döküm: dosya sayısı, boyut, bildirimli kayıt sayısı, zaman aralığı (UTC), kartlar, kod özetleri."""
    times, cards, codes, n = [], set(), set(), 0
    for f in files:
        if f.suffix != ".json":
            continue
        try:
            d = json.loads(f.read_bytes())
        except (ValueError, OSError):
            continue
        m = d.get("manifest") if isinstance(d, dict) else None
        if not isinstance(m, dict):
            continue
        n += 1
        times += [str(t)[:16] for t in (m.get("started_utc"), m.get("finished_utc"), d.get("finished_utc")) if t]
        cards |= {str(m["device"])} if m.get("device") else set()
        codes |= {str(m["code_sha256"])[:8]} if m.get("code_sha256") else set()
    return {"dosya": len(files), "bayt": sum(f.stat().st_size for f in files), "kayit": n, "ilk": min(times) if times else "", "son": max(times) if times else "",
            "kartlar": sorted(cards), "kodlar": sorted(codes)}


def uncovered(root: Path) -> list[str]:
    """``PARENTS`` klasörlerinin, hiçbir girdiyle eşleşmeyen doğrudan çocukları."""
    out = []
    for parent in PARENTS:
        base = root / parent
        for p in sorted(base.iterdir()) if base.is_dir() else []:
            rel = f"{parent}/{p.name}"
            if rel in OWN or any(e[1].rsplit("/", 1)[0] == parent and fnmatch.fnmatchcase(p.name, e[1].rsplit("/", 1)[1]) for e in ENTRIES):
                continue
            out.append(rel)
    return out


def cited(root: Path) -> list[str]:
    """Listede anılan betik ve belge yollarından projede bulunmayanlar (dizin var olmayan bir dosyayı göstermesin)."""
    out = []
    for _, _, _, script, doc in ENTRIES:
        for w in [doc] + [x for x in re.split(r"[\s·]+", script) if "/" in x]:
            if not (root / w).exists() and w not in out:
                out.append(w)
    return out


def size(n: int) -> str:
    """Boyutun okunur yazılışı."""
    return f"{n / 1e6:.1f} MB".replace(".", ",") if n >= 1e5 else f"{max(1, round(n / 1e3))} KB"


def markdown(root: Path) -> tuple[str, list[str]]:
    """Dizin sayfası ve dizinde karşılığı olmayan yollar."""
    L = ["# Sonuç klasörlerinin dizini", "",
         "Betik: `araclar/sonuc_dizini.py`; sayfa elle düzenlenmez. Açıklamalar betikteki listeden, sayılar kayıtların bildirimlerinden gelir. "
         "Sıra, çalışmanın sırasıdır: ön denemelerden doğrulayıcı deneye. Zamanlar UTC'dir (Türkiye saati = UTC + 3).", "",
         "`results/dev/` ve `results/bench-dev*/` geliştirme koşularıdır: keşif niteliğindedir, kurulurken sonuçlara bakıldı. Projenin iddiası yalnız `results/bench-confirm/` altındaki "
         "doğrulayıcı deneye dayanır. İlk pilotların (23 Aralık) çıktıları betiklerinin yanındadır: `experiments/pilot/`.", ""]
    last = None
    for part, pattern, what, script, doc in ENTRIES:
        hits = matches(root, pattern)
        if not hits and pattern in OPTIONAL:
            if pattern == "results/bench-confirm":
                L += ["", f"## {part}", "", "Henüz koşmadı: klasör, ilk kayıtla birlikte oluşur (`results/bench-confirm/`). Durum: `resmi/README.md`."]
                last = part
            continue
        if part != last:
            L += ["", f"## {part}", "", "| Yol | Ne | Yazan betik | Dosya | Bildirimli kayıt | Zaman aralığı (UTC) | Kart | Kod özeti | Belge |", "|---|---|---|---|---|---|---|---|---|"]
            last = part
        s = stats(files_of(hits))
        when = "" if not s["ilk"] else s["ilk"].replace("T", " ") if s["ilk"] == s["son"] else f"{s['ilk'].replace('T', ' ')} → {s['son'].replace('T', ' ')}"
        by = " · ".join(f"`{x}`" for x in script.split(" · "))
        L.append(f"| `{pattern}{'/' if len(hits) == 1 and hits[0].is_dir() else ''}` | {what} | {by} | {s['dosya']} ({size(s['bayt'])}) | {s['kayit'] or ''} | {when} | "
                 f"{', '.join(s['kartlar'])} | {', '.join(f'`{c}`' for c in s['kodlar'])} | `{doc}` |")
    miss = uncovered(root)
    if miss:
        L += ["", "## Dizinde açıklaması olmayanlar", "", "Aşağıdaki yollar için `araclar/sonuc_dizini.py` içindeki listeye satır eklenmeli:", ""] + [f"- `{m}`" for m in miss]
    return "\n".join(L) + "\n", miss


def main() -> int:
    md, miss = markdown(ROOT)
    gone = cited(ROOT)
    (ROOT / OUT).write_text(md, encoding="utf-8")
    print(f"yazıldı: {OUT} ({sum(1 for line in md.splitlines() if line.startswith('| `'))} satır)" + (f"; açıklaması olmayan: {', '.join(miss)}" if miss else "")
          + (f"; listede anılıp projede olmayan: {', '.join(gone)}" if gone else ""))
    return 1 if miss or gone else 0


if __name__ == "__main__":
    sys.exit(main())
