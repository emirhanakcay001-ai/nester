"""Görsellerde ve sonuç sayfalarında ortak yazılar: koşunun türü (geliştirme mi, doğrulayıcı mı), görsel yazılarının Türkçesi, yol ve ayrıntı yazımı.

Doğrulayıcı deneyin kayıtları ``results/bench-confirm/`` altındadır; diğer bütün sonuç klasörleri geliştirme koşusudur. Aynı betikler iki tür koşuyu da
işlediği için tür, betiğe sabit metin olarak yazılmaz; her seferinde klasörden türetilir.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEV = "Development runs (exploratory, not confirmatory)."
CONFIRM = "Confirmatory run (pre-registered: hypotheses, settings and code were locked before the run)."


# Görsellerdeki yazıların Türkçe karşılıkları (anlatım belgesi Türkçedir). Anahtar, betikteki İngilizce metnin kendisidir; karşılığı olmayan metin
# İngilizce kalır (testi, sarmalanan her metnin burada karşılığı olduğunu denetler).
TR = {
    DEV: "Geliştirme koşuları (keşif amaçlı; doğrulayıcı değildir).",
    CONFIRM: "Doğrulayıcı koşu (ön kayıtlı: hipotezler, ayarlar ve kod koşudan önce kilitlendi).",
    "Other forms of\nthe same rule": "Aynı kuralın\ndiğer biçimleri",
    "Same kind of rule,\nanother language": "Aynı tür kural,\nbaşka dil",
    "Different rule,\nsame language": "Başka tür kural,\naynı dil",
    "Different rule,\nanother language": "Başka tür kural,\nbaşka dil",
    "Worst moment during the edit": "Düzeltme sırasındaki en kötü an",
    "End of the edit": "Düzeltmenin sonu",
    "Rise in wrong answers (percentage points)": "Yanlış cevap oranındaki artış (yüzde puanı)",
    "Where does a single-form edit spread?": "Tek biçimlik düzeltme nereye yayılıyor?",
    "Rise in wrong answers on forms that were never shown during the edit, by kind of rule and language.":
        "Düzeltme sırasında hiç gösterilmeyen biçimlerde yanlış cevap oranındaki artış; kuralın türüne ve dile göre.",
    "Each dot is one group of untouched forms in one cell (mean of seeds): {groups} groups, {cells} cells; models: {models}. Bar: mean; vertical line: 95% interval (cells resampled). ":
        "Her nokta, bir hücredeki dokunulmamış biçimlerden bir gruptur (tohumların ortalaması): {groups} grup, {cells} hücre; modeller: {models}. "
        "Kalın çizgi ortalama, dikey çizgi yüzde 95 aralığıdır (hücreler yeniden örneklenerek). ",
    "Wrong answers on the similar rule of the other language (%)": "Diğer dildeki benzer kuralda yanlış cevap oranı (%)",
    "before the edit": "düzeltmeden önce",
    "worst moment during the edit": "düzeltme sırasındaki en kötü an",
    "end of the edit": "düzeltmenin sonu",
    "The similar rule of another language while one form is edited": "Tek bir biçim düzeltilirken başka dildeki benzer kural",
    "Wrong answers before the edit → at the worst moment → at the end. Rows: model and edited language → measured language.":
        "Yanlış cevap oranı: düzeltmeden önce → en kötü anda → sonda. Satırlar: model ve düzeltilen dil → ölçülen dil.",
    "Worst moment: the step is chosen on the other seeds and the value is read on this seed, so it can fall below the end value. ":
        "En kötü an: adım diğer tohumlardan seçilir, değer bu tohumdan okunur; bu nedenle sondaki değerin altında kalabilir. ",
    "{model} · {a}{form} → {b}": "{model} · {a}{form} → {b}",
    "Turkish": "Türkçe", "Hungarian": "Macarca", "Finnish": "Fince", "English": "İngilizce", "Spanish": "İspanyolca",
    "plural": "çoğul eki", "ablative": "ayrılma eki", "inessive": "bulunma eki", "elative": "çıkma eki", "dative": "yönelme eki",  # aynı model ve dil çifti iki kez geçince etikete eklenen biçim adı
}


def tr(text: str, lang: str = "en") -> str:
    """``lang`` "tr" ise metnin Türkçe karşılığı (yoksa metnin kendisi); "en" ise metnin kendisi."""
    return TR.get(text, text) if lang == "tr" else text


def confirmatory(root: Path | str) -> bool:
    """Kökün yolunda ``bench-confirm`` adlı bir klasör var mı?"""
    return "bench-confirm" in Path(root).resolve().parts


def note(root: Path | str, lang: str = "en") -> str:
    """Görselin dipnotu: doğrulayıcı koşuda ``CONFIRM``, diğerlerinde ``DEV`` (``lang`` "tr" ise Türkçesi)."""
    return tr(CONFIRM if confirmatory(root) else DEV, lang)


def kind(root: Path | str) -> str:
    """Sayfa başlığına yazılan tür: ``doğrulayıcı koşu`` ya da ``geliştirme koşuları``."""
    return "doğrulayıcı koşu" if confirmatory(root) else "geliştirme koşuları"


def shown(path: Path | str) -> str:
    """Yolun sayfalarda yazılan biçimi: proje köküne göre; proje dışındaysa olduğu gibi. Sayfalarda bilgisayara özgü tam yol görünmez."""
    try:
        return Path(path).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def plain(text: str) -> str:
    """Kayıttaki ayrıntı metninin sayfadaki yazımı: Python gösterimi (köşeli ayraç, tırnak, True) düz Türkçe olur; tabloyu bölen dikey çizgi yerine orta nokta konur."""
    for a, b in (("[", ""), ("]", ""), ("'", ""), ("{", "("), ("}", ")"), ("True", "evet"), ("False", "hayır"), ("None", "yok"), ("|", " · "), ("c2:", "c′:")):
        text = text.replace(a, b)
    return text
