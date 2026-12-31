"""Gerçek kelimeler: düzenliler, istisnalar ve eşleştirilmiş denetimler.

Her giriş (kelime, sınıf 1 mi) biçimindedir; sınıf, kelimenin GERÇEK davranışıdır, yüzeydeki ünlüsü değil.

Kaynaklar (23.12.2026'da açıldı; ayrıntı docs/07_references.md)
* Macarca: Hayes & Londe 2006 veri dosyaları (-nak/-nek sayımları), UniMorph Hungarian, Wiktionary eki.
* Fince: Iso suomen kielioppi §15–17, UniMorph Finnish. Bu eklerde gerçek istisna yoktur; yalnız yansız ünlülü kökler verilir.
  Çoğul hâl biçimleri (kelime + issa/issä …) en.wiktionary.org çekim tablolarından 24.12.2026'da tek tek okundu (Kotus tipleri 1, 2, 3, 32, 48);
  "talo" yalnız sayfa özetinden okundu. İki çoğul gövdesi olanlar (askel, sammal, kyynel: askelissa / askeleissa) dışarıda bırakıldı.
* İngilizce ve İspanyolca: Cambridge ve Wiktionary. İspanyolca liste RAE sözlüğünden elle denetlenmelidir (site açılamadı).
  İspanyolca sayı kuralının kelimeleri, cinsiyet listesindeki düzenli adlardır (yarısı -s ile çoğul yapılmış); kaynak eklenmedi.
* Türkçe: adaylar; derlem sayımıyla doğrulanmalıdır (yapılmadı).
Değişken davranan kelimeler (férfi, hotel, analyysi, radio, series …) bilerek dışarıda bırakıldı.
"""
from __future__ import annotations

from .data import EXCEPTION_CANDIDATES, REGULAR_BACK_CANDIDATES, REGULAR_FRONT_CANDIDATES


def _w(text: str, label: bool) -> list[tuple[str, bool]]:
    return [(w, label) for w in text.split()]


LEXICON: dict[str, dict[str, list[tuple[str, bool]]]] = {
    "tr_harmony": {
        "regular": _w(" ".join(REGULAR_BACK_CANDIDATES), True) + _w(" ".join(REGULAR_FRONT_CANDIDATES), False),
        "exceptions": _w(" ".join(EXCEPTION_CANDIDATES), False),  # son ünlü kalın, ek ince: saat-ler
        "matched": _w(" ".join(REGULAR_BACK_CANDIDATES), True),  # son ünlü kalın, ek kalın
    },
    "hu_harmony": {
        "regular": _w("ablak asztal ház város hajó vonat ország újság bolt templom udvar torony láb kabát folyosó autó orvos diák tanár patak zsák kapu sajtó", True)
        + _w("kert szék kéz könyv kenyér tenger üzlet füzet épület erdő mező felhő tükör mérnök sziget betű szekrény sör föld völgy fül ünnep fény gép", False),
        "exceptions": _w("híd cél díj sík síp kín zsír gyík szíj héj csík nyíl sír íj", True),  # yalnız í/é içerir ama kalın ek alır: hídban
        "matched": _w("tél cím hír víz rím film férj bér szék kéz fény gép", False),  # aynı ünlüler, düzenli: hírben
    },
    "fi_harmony": {  # hepsinde çoğul hâl biçimi = sözlük biçimi + ek (taloissa, ahvenissa, jäsenissä); ünsüz derecelenmesi olan kelime yok
        "regular": _w("talo koulu kello taulu puro savu valo pallo varjo aamu sumu arvo ahven joutsen paimen taimen sisar", True)
        + _w("hylly pöllö hymy pöly mylly löyly höyry sävy kysely pyry lähiö yhtiö jäsen sävel höyhen kämmen", False),
        "neutral_only": _w("nivel siemen piste vene perhe kirje", False),  # ä ö y yok, yine de ince: nivelissä, pisteissä
    },
    "en_number": {
        "regular": _w("dogs chairs houses bottles letters engines flowers pencils farmers cups boats shirts", True)
        + _w("book table garden river window doctor hammer basket candle teacher tree bridge", False),
        "exceptions": _w("children people men women mice teeth feet geese oxen police cattle", True)  # -s yok ama çoğul
        + _w("news physics mathematics bus boss lens virus octopus census campus circus princess", False),  # -s var ama tekil
    },
    "es_gender": {
        "regular": _w("libro barco zapato cuaderno sombrero camino castillo pueblo vaso techo cuchillo barrio", True)
        + _w("mesa casa silla camisa puerta ventana cocina botella chaqueta escuela guitarra manzana", False),
        "exceptions": _w("problema sistema programa tema clima idioma poema drama dilema diploma esquema lema síntoma aroma telegrama teorema mapa día planeta", True)
        + _w("mano foto moto libido polio", False),
        "opaque": _w("puente tren reloj papel árbol coche", True) + _w("clase leche noche llave nube sangre flor calle nariz", False),
    },
    "es_number": {  # cinsiyet listesindeki düzenli adlar; çoğul, kural gereği -s ile kurulur (ünlüyle biten adlarda başka çoğul yoktur). Yeni kelime yazılmadı.
        "regular": _w("libros barcos zapatos cuadernos sombreros caminos mesas casas sillas camisas puertas ventanas", True)
        + _w("castillo pueblo vaso techo cuchillo barrio cocina botella chaqueta escuela guitarra manzana", False),
    },
}
