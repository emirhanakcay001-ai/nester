"""K12: çok dilli metin koruması (geliştirme; keşif). Aracın ikinci sürümünün denenen fikri: yan etkiyi yalnız görmek değil, önlemek.

Olağan tarifte (``lora``) metin koruması yalnız DÜZELTİLEN dilin sıradan metninde hesaplanır; asıl deneyde düzeltme başka dildeki aynı tür
kurala sızdı. Bu betik tarife tek bir şey ekler: koruma metninin havuzuna diğer dillerin sıradan metni de katılır (``lora_cd``). Başka hiçbir şey
değişmez: düzeltme döngüsü kilitli ``nester/bench/editors.py`` içindeki döngünün kendisidir (kopyası değil), adım başına okunan metin sayısı
aynıdır (yani ek hesap yoktur), ölçüm kilitli ``experiments/k7_doz.py`` ile yapılır. Kilitli koda dokunulmaz: yeni bir yöntem adı kaydedilir ve
doz betiği aynen çağrılır.

    python experiments/k12_cok_dilli_koruma.py --model Qwen/Qwen3-0.6B-Base --task en_number --panel-tasks es_number,es_gender,tr_harmony \
        --seeds 0-2 --prova 0.75 --out results/dev/k12_multilingual/cd --spec lora_cd:langs=es+tr

``langs``: havuza katılacak diller, ``+`` ile (verilmezse sıradan metni bulunan diğer dillerin hepsi). ``share``: havuzda diğer dillerin payı
(olağan 0,5: adım başına okunan dört cümlenin ortalama ikisi diğer dillerden). Tasarım ve önceden yazılmış okuma kuralı:
``docs/research/K12_multilingual_protection.md``.

İkinci tarif (``lora_hk``, hedefli koruma): metin havuzuna dokunmaz; her adımda, korunması istenen KURALIN birkaç örneğinde modelin özgün
tercihini tutan bir koruma kaybı ekler (``koru=es_number``; birden çok kural ``+`` ile). Örnekler o kuralın ölçülen kelimelerinden ayrıdır
(ölçüm panelinin yüklediği görevin eğitim parçaları). Bu da kilitli döngüye dokunmadan yapılır: döngünün her adımda çağırdığı metin kaybı
işlevi düzeltme süresince sarılır ve koruma kaybı ona eklenir.

    python experiments/k12_cok_dilli_koruma.py ... --out results/dev/k12_multilingual/hk --spec lora_hk:koru=es_number
"""
from __future__ import annotations

import random
import sys
from contextlib import contextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from nester import text as ntext  # noqa: E402
from nester.bench import editors as ed  # noqa: E402
from nester.bench.tasks import load_task  # noqa: E402

NAME = "lora_cd"


def default_langs(own: str) -> list[str]:
    """Sıradan metni bulunan dillerden, düzeltilen dil dışındakiler."""
    return sorted(p.stem for p in ntext.DATA.glob("*.json") if p.stem != own)


def split(n: int, k: int) -> list[int]:
    """``n`` satırı ``k`` dile olabildiğince eşit böler (artan ilk dillere gider)."""
    return [n // k + (1 if i < n % k else 0) for i in range(k)]


def other_rows(s, langs: list[str], n: int) -> list[dict]:
    """Diğer dillerin sıradan metninden ``n`` satır (eğitim parçasından; ölçümde kullanılan parçayla çakışmaz), oturumun maskesiyle.

    Maske oturumun kendi maskesidir: DÜZELTİLEN kuralın biçimlerinin beklendiği konumlar korumanın dışında kalır; diğer dilin kendi kuralının
    geçtiği konumlar korumanın içindedir (amaç onları tutmaktır). Satırlar oturumda saklanır: ön izleme, prova ve yol aynı satırları görür.
    """
    cache = s.__dict__.setdefault("_k12_rows", {})
    key = ("+".join(langs), n)
    if key not in cache:
        texts = [t for lang, m in zip(langs, split(n, len(langs))) for t in ntext.load(lang)["fit"][:m]]
        cache[key] = s._mask(texts)
    return cache[key]


@ed.editor(NAME)
@contextmanager
def lora_cd(s, seed: int, langs: str = "", share: float = 0.5, **kw):
    """``lora`` düzeltmesi, koruma metni havuzu çok dilli yapılarak. Havuz düzeltme bitince (ya da hata olursa) eski hâline döner."""
    if not 0 < share < 1:
        raise ValueError("share 0 ile 1 arasında olmalı (uçlar hariç)")
    names = [x for x in str(langs).split("+") if x] or default_langs(s.task.language)
    if s.task.language in names:
        raise ValueError(f"düzeltilen dil ({s.task.language}) diğer diller listesinde olamaz")
    own = s.text["fit"]
    s.text["fit"] = own + other_rows(s, names, round(len(own) * share / (1 - share)))
    try:
        with ed.EDITORS["lora"](s, seed, **kw) as extra:  # kilitli düzeltme: eğitim girişte yapılır, uyarlayıcı çıkışta sökülür
            yield extra
    finally:
        s.text["fit"] = own


def guard_pool(s, keys: list[str], k: int, words: str) -> list[tuple[list[str], object]]:
    """Korunacak kuralların koruma örnekleri: her kuralın her biçimi için (istemler, biçim).

    Görev, ölçüm panelinin yüklediği biçimde yüklenir (``experiments/k3_harita.py``: aynı kelime tohumu, aynı parça boyları); örnekler onun
    eğitim parçalarından (koruma ve ayar) alınır, yani ölçülen sınama kelimeleriyle çakışmaz. Oturumda saklanır.
    """
    cache = s.__dict__.setdefault("_k12_guard", {})
    key = ("+".join(keys), k, words)
    if key not in cache:
        pool = []
        for name in keys:
            t = load_task(name, words, n_cal=8, n_guard=8, n_val=8, n_test=200, enc=s.lm.encode_continuation)
            for form in t.forms:
                pool.append(((t.guard.prompts(form) + t.cal.prompts(form))[:k], form))
        cache[key] = pool
    return cache[key]


@ed.editor("lora_hk")
@contextmanager
def lora_hk(s, seed: int, koru: str = "", k: int = 16, gamma: float = 1.0, kelime: str = "bench-v1", **kw):
    """``lora`` düzeltmesi + başka kuralların koruma örnekleri. Her adımda korunan kurallardan birinin bir biçimi seçilir (tohumlu)."""
    keys = [x for x in str(koru).split("+") if x]
    beta = float(kw.get("beta", 1.0))
    if not keys or s.task.key in keys:
        raise ValueError("koru: korunacak en az bir kural gerekir ve düzeltilen kuralın kendisi olamaz")
    if beta <= 0 or not 0 < k <= 16:
        raise ValueError("hedefli koruma metin koruması açıkken (beta > 0) ve en çok 16 örnekle çalışır")
    pool, rnd, base = guard_pool(s, keys, int(k), str(kelime)), random.Random(f"{seed}|k12-hk"), ed.text_loss

    def text_and_guard(lm, lora, rows):  # kilitli döngü bunu beta ile çarpar; koruma kaybının ağırlığı gamma kalsın diye beta'ya bölünür
        prompts, form = rnd.choice(pool)
        return base(lm, lora, rows) + (gamma / beta) * ed.guard_loss(lm, lora, prompts, form)

    ed.text_loss = text_and_guard
    try:
        with ed.EDITORS["lora"](s, seed, **kw) as extra:
            yield extra
    finally:
        ed.text_loss = base


if __name__ == "__main__":
    import k7_doz  # kilitli doz betiği: ölçüm, kayıt ve komut satırı aynen onunkidir

    k7_doz.main()
