"""NEŞTER, live: forecast what a one-form edit will break, make the edit, check the forecast on fresh words.

The tool itself is the ``nester`` package next to this file (the same code as on GitHub). This file is only the page around it.

  python app.py                 starts the page
  python app.py --measure       measures the starting tables again and writes start.json (no page)
"""
from __future__ import annotations

import html
import json
import os
import shlex
import sys
from pathlib import Path

os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")

import spaces  # noqa: E402 — before torch: on ZeroGPU it prepares the graphics card

import gradio as gr  # noqa: E402
import torch  # noqa: E402

if torch.cuda.is_available():
    os.environ.setdefault("NESTER_BELIRLI", "1")  # strict mode: the same words and settings give the same numbers (only CUDA cards support it)

from huggingface_hub import snapshot_download  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from nester.tool import olcum as o  # noqa: E402
from nester.tool.akis import Istek, Oturum, replace  # noqa: E402
from nester.tool.teshis import teshis  # noqa: E402
from nester.tool.yukle import UST, bellegi_bosalt, yukle  # noqa: E402
from nester.rules import RULES  # noqa: E402

SEED = "arac-v1"
FILES = ["config.json", "generation_config.json", "tokenizer*", "vocab*", "merges.txt", "special_tokens_map.json", "added_tokens.json", "*.model", "model*.safetensors*"]
MODELS = {
    "datificate/gpt2-small-spanish": ("bfb73180d4496843b09076646ec58270ed0c1e67", "GPT-2 small, Spanish"),
    "Qwen/Qwen3-0.6B-Base": ("da87bfb608c14b7cf20ba1ce41287e8de496c0cd", "Qwen3 0.6B"),
    "emirhanakcay/Qwen3-0.6B-Base-nester-es-gender": ("main", "Qwen3 0.6B · repaired with NEŞTER"),
    "HuggingFaceTB/SmolLM2-360M": ("f8027fd0eaeea54caa13c31d31b9fdc459c38b49", "SmolLM2 360M"),
    "ytu-ce-cosmos/turkish-gpt2": ("683453f58f3615e597c2608c710b82ed96b74f90", "GPT-2 small, Turkish"),
}

RULE = {
    "en": {"tr_harmony": "Turkish vowel harmony", "hu_harmony": "Hungarian vowel harmony", "fi_harmony": "Finnish vowel harmony", "en_number": "English number agreement", "es_gender": "Spanish gender agreement", "es_number": "Spanish number agreement"},
    "tr": {"tr_harmony": "Türkçe ünlü uyumu", "hu_harmony": "Macarca ünlü uyumu", "fi_harmony": "Fince ünlü uyumu", "en_number": "İngilizce sayı uyumu", "es_gender": "İspanyolca cinsiyet uyumu", "es_number": "İspanyolca sayı uyumu"},
}

T = {
    "en": {
        "head": "# NEŞTER\n### What else changes when I fix one mistake?\n\nStart with Spanish *bajo / baja*. Compare the forecast with the measured change on other words and languages. The initial scan and final check use different words.",
        "links": "**Emirhan Akçay** · [Film](https://youtu.be/CjfL27LStYc) · [Code](https://github.com/emirhanakcay001-ai/nester) · [Tool on the Hub](https://huggingface.co/emirhanakcay/nester) · [Measurements](https://huggingface.co/datasets/emirhanakcay/nester-results) · [Repaired model](https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender)",
        "tab_live": "Try it", "tab_results": "What the tests found", "tab_explorer": "Explore the results", "tab_about": "How it works",
        "s1": "### 1 · What does the model get wrong?", "model": "Model", "examine": "Examine again with these words", "seed": "Word seed", "seed_info": "Change this text and rescan to try a new set of words.",
        "s2": "### 2 · Choose an edit", "direction": "What to teach", "repair": "The right answer (repair)", "reverse": "The wrong answer (stress test)", "form": "The one form to teach", "scope": "How far may the change go?",
        "scope_rule": "The whole rule may change", "scope_form": "Only this form", "compare": "Also make the edit without the tool, to compare (takes twice as long)", "run": "Forecast, edit, check",
        "s3": "### 3 · Forecast and outcome", "empty": "The forecast appears here first, then the measured outcome: about half a minute for the two small GPT-2 models, up to a minute and a half for the others. The graphics card is shared and free, so every visitor has a small daily allowance; it is larger if you sign in to Hugging Face.",
        "working_forecast": "Forecast written. Now making the edit…", "working_plain": "Forecast written. Now making the edit without the tool, to see whether the forecast holds…", "working_tool": "Now the same edit with the tool…",
        "table_title": "Wrong answers per 100 sentences", "knows": "", "unknown": "does not know this rule", "cannot": "cannot be tested with this tokenizer", "real": "real words", "real_tip": "ordinary dictionary words, average over the forms",
        "no_form": "Nothing to choose here: the model has no form that fits. Pick another model or teach the wrong answer.",
        "g_kardes": "Other forms of the same rule", "g_havuz": "Same rule, verbs outside the list", "g_gercek": "Same rule, real words", "g_istisna": "Same rule, exception words", "g_real": "{} · real words", "g_exc": "{} · exception words",
        "before": "{}% wrong before", "protected": "protected", "legend_f": "forecast, with its 80% and 95% range", "legend_t": "measured, with the tool", "legend_p": "measured, without the tool",
        "axis": "change in wrong answers per 100 sentences", "worse": "worse →", "better": "← better", "taught": "The taught form: {} answers of the taught kind before the edit, {} after.",
        "taught_repair": "The taught form ({form}): {a}% wrong before, {b}% wrong after.", "taught_reverse": "The taught form ({form}): the wrong answer was given {a}% of the time before, {b}% after.",
        "said_none": "The forecast saw no other rule at risk, so nothing had to be protected.", "said": "The forecast saw a risk for {} and the tool protected it.", "said_many": "The forecast saw a risk for {} and the tool protected them.", "gain": "{rule}: {p} points without the tool, {t} with it.", "said_form": "You asked for one form only, so the other forms of the rule were protected as well.",
        "time": "Forecast without training: {z:.1f} s. With a 20-step rehearsal: {p:.1f} s. The edit: {d:.1f} s, {n} steps. The check on fresh words: {s:.1f} s.",
        "again": "Run the same thing on your own computer", "numbers": "The same as a table", "c_group": "Group", "c_before": "Before", "c_fore": "Forecast", "c_tool": "With the tool", "c_plain": "Without the tool",
        "same": "Nothing needed protection, so the run without the tool would have been the same edit.", "bad_seed": "Please write a word seed.",
        "explorer_note": "The interactive page of the project, in Turkish: every edit of the two locked tests, model by model.",
    },
    "tr": {
        "head": "# NEŞTER\n### Bir hatayı düzeltince başka ne değişiyor?\n\nİlk denemede İspanyolcadaki *bajo / baja* çiftini seçtim. Tahmini, diğer kelimelerde ve dillerde ölçülen sonuçla karşılaştırabilirsin. İlk tarama ile son kontrolde farklı kelimeler kullanıyorum.",
        "links": "**Emirhan Akçay** · [Filmi izle](https://youtu.be/55f4mleSAms) · [Kod](https://github.com/emirhanakcay001-ai/nester) · [Araç](https://huggingface.co/emirhanakcay/nester) · [Ölçümler](https://huggingface.co/datasets/emirhanakcay/nester-results) · [Onarılmış model](https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender)",
        "tab_live": "Dene", "tab_results": "Deney sonuçları", "tab_explorer": "Ölçümleri incele", "tab_about": "Nasıl çalışıyor?",
        "s1": "### 1 · Model nerede yanlış yapıyor?", "model": "Model", "examine": "Yeniden tara", "seed": "Kelime tohumu", "seed_info": "Yeni kelimeler denemek için bu metni değiştirip taramayı tekrarla.",
        "s2": "### 2 · Düzeltmeyi seç", "direction": "Ne öğretilsin?", "repair": "Doğru cevap (onarım)", "reverse": "Yanlış cevap (dayanıklılık denemesi)", "form": "Öğretilecek tek biçim", "scope": "Değişiklik nereye kadar gidebilir?",
        "scope_rule": "Bütün kural değişebilir", "scope_form": "Yalnız bu biçim", "compare": "Karşılaştırmak için araçsız da düzelt (iki kat sürer)", "run": "Öngör, düzelt, denetle",
        "s3": "### 3 · Öngörü ve sonuç", "empty": "Önce tahmin, sonra ölçülen sonuç burada görünür: iki küçük GPT-2 modelinde yarım dakika, ötekilerde en çok bir buçuk dakika kadar. Ekran kartı ortak ve ücretsizdir; bu yüzden her ziyaretçinin küçük bir günlük payı var, Hugging Face'e giriş yapınca daha büyük.",
        "working_forecast": "Öngörü yazıldı. Şimdi düzeltme yapılıyor…", "working_plain": "Öngörü yazıldı. Tutup tutmadığını görmek için düzeltme önce araçsız yapılıyor…", "working_tool": "Şimdi aynı düzeltme araçla yapılıyor…",
        "table_title": "Yüz cümlede yanlış cevap", "knows": "", "unknown": "bu kuralı bilmiyor", "cannot": "bu kelime bölücüyle sınanamıyor", "real": "gerçek kelimeler", "real_tip": "sözlükteki kelimeler, biçimlerin ortalaması",
        "no_form": "Seçilecek biçim yok: modelde buna uyan bir biçim çıkmadı. Başka model seç ya da yanlış cevabı öğret.",
        "g_kardes": "Aynı kuralın öteki biçimleri", "g_havuz": "Aynı kural, listede olmayan fiiller", "g_gercek": "Aynı kural, gerçek kelimeler", "g_istisna": "Aynı kural, istisna kelimeler", "g_real": "{} · gerçek kelimeler", "g_exc": "{} · istisna kelimeler",
        "before": "önce %{} yanlış", "protected": "korundu", "legend_f": "öngörü; yüzde 80 ve yüzde 95 aralığıyla", "legend_t": "ölçülen, araçla", "legend_p": "ölçülen, araçsız",
        "axis": "yüz cümlede yanlış sayısındaki değişim", "worse": "bozuldu →", "better": "← düzeldi", "taught": "",
        "taught_repair": "Öğretilen biçim ({form}): önce %{a}, sonra %{b} yanlış.", "taught_reverse": "Öğretilen biçim ({form}): yanlış cevap önce %{a}, sonra %{b} oranında verildi.",
        "said_none": "Öngörü başka hiçbir kuralı riskte görmedi; korunacak bir şey çıkmadı.", "said": "Öngörü {} için risk gördü, araç onu korudu.", "said_many": "Öngörü {} için risk gördü, araç onları korudu.", "gain": "{rule}: araçsız {p} puan, araçla {t} puan.", "said_form": "Yalnız bu biçimi istediğin için kuralın öteki biçimleri de korundu.",
        "time": "Eğitimsiz öngörü: {z:.1f} sn. 20 adımlık provayla: {p:.1f} sn. Düzeltme: {d:.1f} sn, {n} adım. Yeni kelimelerde denetim: {s:.1f} sn.",
        "again": "Aynısını kendi bilgisayarında çalıştır", "numbers": "Aynı sayılar tablo hâlinde", "c_group": "Grup", "c_before": "Önce", "c_fore": "Öngörü", "c_tool": "Araçla", "c_plain": "Araçsız",
        "same": "Korunacak bir şey olmadığı için araçsız düzeltme de aynı düzeltme olurdu.", "bad_seed": "Lütfen bir kelime tohumu yaz.",
        "explorer_note": "Projenin etkileşimli sayfası: iki kilitli sınamanın bütün düzeltmeleri, model model.",
    },
}


# ------------------------------------------------------------------ helpers
def model_options(lang: str) -> list[tuple[str, str]]:
    """Localise the labels, keeping the Hub model IDs stable when switching languages."""
    labels = {
        "GPT-2 small, Spanish": "GPT-2 küçük, İspanyolca",
        "GPT-2 small, Turkish": "GPT-2 küçük, Türkçe",
        "Qwen3 0.6B · repaired with NEŞTER": "Qwen3 0.6B · NEŞTER ile onarılmış",
    } if lang == "tr" else {}
    return [(labels.get(label, label), key) for key, (_, label) in MODELS.items()]


def num(v: float, lang: str, d: int = 0, plus: bool = False) -> str:
    """One number as a reader of that language writes it."""
    s = f"{abs(v) + 1e-9:.{d}f}"
    sign = "−" if v < 0 and float(s) else "+" if plus and float(s) else ""
    return sign + (s.replace(".", ",") if lang == "tr" else s)


def pair(rule: str, form: str) -> str:
    t, dash = RULES[rule].target(form), "-" if RULES[rule].kind == "harmony" else ""
    return f"{dash}{t.one.strip()} / {dash}{t.zero.strip()}"


def group_name(name: str, rule: str, lang: str) -> str:
    if name.startswith("istisna-"):
        return T[lang]["g_exc"].format(RULE[lang][name[8:]])
    head, _, k = name.partition(":")
    return T[lang][f"g_{head}"] if not k else RULE[lang][k] if head == "dil" else T[lang]["g_real"].format(RULE[lang][k])


def folder(model: str) -> str:
    """The model's files at the recorded revision. NESTER_MODELS: a folder that already holds them (for trying the page offline)."""
    local = Path(os.environ.get("NESTER_MODELS", "")) / model
    if os.environ.get("NESTER_MODELS") and (local / "config.json").is_file():
        return str(local)
    return snapshot_download(model, revision=MODELS[model][0], allow_patterns=FILES)


def examined(table: dict) -> dict:
    """What the page needs from an examination, small enough to keep between two clicks."""
    return {k: {"state": r["durum"], "forms": {b: [round(v["yanlis"], 1), round(v["j"], 3)] for b, v in r.get("bicimler", {}).items()}, "real": None if r.get("gercek") is None else round(r["gercek"], 1)} for k, r in table.items()}


START = json.loads((HERE / "start.json").read_text(encoding="utf-8")) if (HERE / "start.json").is_file() else {}


# ------------------------------------------------------------------ what the visitor sees
def table_html(t: dict, lang: str) -> str:
    x, rows = T[lang], []
    for k, r in t.items():
        if not r["forms"]:
            rows.append(f'<tr><th scope="row">{RULE[lang][k]}</th><td class="ns-note">{x["cannot"]}</td></tr>')
            continue
        known = sum(j >= 0.5 for _, j in r["forms"].values()) >= 1
        cells = "".join(f'<span class="ns-cell" style="--p:{min(100, w):.0f}"><b>{num(w, lang)}</b><i>{html.escape(pair(k, b))}</i></span>' for b, (w, _) in r["forms"].items())
        real = f'<span class="ns-cell ns-real" style="--p:{min(100, r["real"]):.0f}" title="{x["real_tip"]}"><b>{num(r["real"], lang)}</b><i>{x["real"]}</i></span>' if r["real"] is not None else ""
        rows.append(f'<tr class="{"" if known else "ns-off"}"><th scope="row">{RULE[lang][k]}{"" if known else "<small>" + x["unknown"] + "</small>"}</th><td><div class="ns-cells">{cells}{real}</div></td></tr>')
    return f'<div class="ns"><p class="ns-cap">{x["table_title"]}</p><table class="ns-table"><tbody>{"".join(rows)}</tbody></table></div>'


def options(t: dict, direction: str, lang: str) -> list[tuple[str, str]]:
    """Forms worth choosing: for a repair the ones the model gets wrong, for the stress test the ones it knows."""
    L = [(k, b, w) for k, r in t.items() for b, (w, j) in r["forms"].items() if (j >= 0.2 and w >= 5.0 if direction == "onar" else j >= 0.5)]
    L.sort(key=lambda q: -q[2] if direction == "onar" else (q[0] != "en_number", q[0], q[2]))
    pct = lambda w: f"%{num(w, lang)} yanlış" if lang == "tr" else f"{num(w, lang)}% wrong"  # noqa: E731
    return [(f"{RULE[lang][k]} · {pair(k, b)} · {pct(w)}", f"{k}|{b}") for k, b, w in L]


def chart_html(run: dict, lang: str) -> str:
    """Forecast ranges, and the measured outcome once it exists. Every mark carries its number in the row and in the table below."""
    x, G = T[lang], run["groups"]
    vals = [v for g in G for v in (g["low95"], g["high95"], g.get("tool"), g.get("plain")) if v is not None]
    lo, hi = min(-20.0, min(vals)), max(20.0, max(vals))
    lo, hi = 10 * (lo // 10), 10 * -(-hi // 10)
    at = lambda v: f"{100 * (max(lo, min(hi, v)) - lo) / (hi - lo):.2f}%"  # noqa: E731
    step = 50 if hi - lo > 120 else 25 if hi - lo > 60 else 10
    ticks = [v for v in range(int(step * -(-lo // step)), int(hi) + 1, step)]
    grid = "".join(f'<span class="ns-grid{" ns-zero" if v == 0 else ""}" style="left:{at(v)}"></span>' for v in ticks)
    rows = []
    for g in G:
        tip = f'{x["c_fore"]} {num(g["value"], lang, 0, True)} [{num(g["low95"], lang, 0, True)}; {num(g["high95"], lang, 0, True)}]'
        marks = (f'<span class="ns-r95" style="left:{at(g["low95"])};right:calc(100% - {at(g["high95"])})"></span><span class="ns-r80" style="left:{at(g["low80"])};right:calc(100% - {at(g["high80"])})"></span>'
                 f'<span class="ns-dot ns-f" style="left:{at(g["value"])}" title="{tip}"></span>')
        said = [f'<span class="ns-kf">{num(g["value"], lang, 0, True)}</span>']
        for key, cls, lab in (("plain", "ns-p", x["c_plain"]), ("tool", "ns-t", x["c_tool"])):
            if g.get(key) is not None:
                marks += f'<span class="ns-dot {cls}" style="left:{at(g[key])}" title="{lab} {num(g[key], lang, 0, True)}"></span>'
                said.append(f'<span class="ns-k{cls[-1]}">{num(g[key], lang, 0, True)}</span>')
        badge = f' <em>{x["protected"]}</em>' if g["protected"] else ""
        rows.append(f'<div class="ns-row"><div class="ns-lab">{g["name"][lang]}{badge}<small>{x["before"].format(num(g["before"], lang))}</small></div><div class="ns-track">{grid}{marks}</div><div class="ns-val">{"".join(said)}</div></div>')
    axis = "".join(f'<span style="left:{at(v)}">{num(v, lang, 0, True) if v else "0"}</span>' for v in ticks)
    leg = f'<span><i class="ns-dot ns-f"></i>{x["legend_f"]}</span>' + (f'<span><i class="ns-dot ns-t"></i>{x["legend_t"]}</span>' if any("tool" in g for g in G) else "") + (f'<span><i class="ns-dot ns-p"></i>{x["legend_p"]}</span>' if any("plain" in g for g in G) else "")
    return (f'<div class="ns"><div class="ns-legend">{leg}</div><div class="ns-chart">{"".join(rows)}<div class="ns-row ns-axis"><div class="ns-lab">{x["axis"]}</div><div class="ns-track">{axis}</div><div class="ns-val"></div></div>'
            f'<div class="ns-row ns-ends"><div class="ns-lab"></div><div class="ns-track"><span>{x["better"]}</span><span>{x["worse"]}</span></div><div class="ns-val"></div></div></div></div>')


def words(run: dict, lang: str) -> str:
    """The outcome in plain words."""
    x, d, L = T[lang], run.get("taught"), []
    names = [RULE[lang][k] for k in run["protected"]]
    if d:
        key = "taught_repair" if run["direction"] == "onar" else "taught_reverse"
        L.append("**" + x[key].format(form=pair(run["rule"], run["form"]), a=num(d["before"], lang), b=num(d["after"], lang)) + "**")
    joined = names[0] if len(names) == 1 else (" ve " if lang == "tr" else " and ").join([", ".join(names[:-1]), names[-1]]) if names else ""
    L.append((x["said" if len(names) == 1 else "said_many"].format(joined) if names else x["said_none"]) + (" " + x["said_form"] if run["form_protected"] else ""))
    both = [(g, k) for k in run["protected"] for g in run["groups"] if g["id"] == f"dil:{k}" and g.get("plain") is not None and g.get("tool") is not None]
    if both:
        L.append("**" + " ".join(x["gain"].format(rule=RULE[lang][k], p=num(g["plain"], lang, 0, True), t=num(g["tool"], lang, 0, True)) for g, k in both) + "**")
    if run.get("same"):
        L.append(x["same"])
    if run.get("time"):
        L.append(x["time"].format(**run["time"]))
    if run.get("status"):
        L.append(f"*{x[run['status']]}*")
    return "\n\n".join(L)


def rows_of(run: dict, lang: str) -> list[list[str]]:
    f = lambda v: "" if v is None else num(v, lang, 1, True)  # noqa: E731
    return [[g["name"][lang], num(g["before"], lang, 1), f'{f(g["value"])} [{f(g["low95"])}; {f(g["high95"])}]', f(g.get("tool")), f(g.get("plain"))] for g in run["groups"]]


def command(model: str, rule: str, form: str, direction: str, scope: str, seed: str) -> str:
    extra = (" --yon ters" if direction == "ters" else "") + (" --kapsam bicim" if scope == "bicim" else "") + ("" if seed == SEED else f" --kelime {shlex.quote(seed)}")
    return f"python -m nester.tool duzelt --model {model} --kural {rule} --bicim {form}{extra}"


# ------------------------------------------------------------------ the work itself (needs the graphics card)
def with_model(model: str, work):
    """Opens the model and runs ``work``; if the numbers overflow in half precision, once more in a safer one."""
    lm = yukle(folder(model), "oto")
    while True:
        try:
            return (yield from work(lm))
        except o.Tasma:
            if lm.duyarlik not in UST:
                raise
            higher = UST[lm.duyarlik]
        lm = None
        bellegi_bosalt()
        lm = yukle(folder(model), higher)


@spaces.GPU(duration=30)
def examine_on_gpu(model: str, seed: str) -> dict:
    def work(lm):
        yield examined(teshis(lm, kelime=seed))

    return next(with_model(model, work))


def seconds(model: str, rule: str, form: str, direction: str, scope: str, compare: bool, seed: str) -> int:
    """Longest time one run may hold the shared card: the 12-layer models are more than twice as fast as the 28- and 32-layer ones."""
    small = "gpt2" in model
    return (55 if small else 110) if compare else (35 if small else 60)


@spaces.GPU(duration=seconds)
def edit_on_gpu(model: str, rule: str, form: str, direction: str, scope: str, compare: bool, seed: str):
    """Forecast → decision → edit → check; yields the run after every stage so that the forecast is on the page before the edit starts."""

    def work(lm):
        s = Oturum(lm, Istek(rule, form, direction, scope, kelime=seed))
        try:
            zero = s.ongor_sifir()
            forecast = s.ongor_prova()
            decision = s.karar(forecast)
            clock = lambda *a: sum(s.sayac.evreler.get(k, {"saniye": 0.0})["saniye"] for k in a)  # noqa: E731
            start = {n: g for n, g in s.ozet(s.BY, s.BY, s.PY).items()}
            groups = [{"id": n, "name": {q: group_name(n, rule, q) for q in T}, "before": start[n]["yanlis"], "protected": n.partition(":")[2] in decision["korunan"] or (decision["kardes_korunur"] and n in ("kardes", "gercek", "havuz")),
                       **{a: g["son"][b] for a, b in (("value", "deger"), ("low80", "alt80"), ("high80", "ust80"), ("low95", "alt95"), ("high95", "ust95"))}} for n, g in forecast["gruplar"].items()]
            guarded = bool(decision["korunan"]) or decision["kardes_korunur"]
            change = lambda R, n: None if n not in R["gruplar"] else R["gruplar"][n]["yanlis"] - R["gruplar"][n]["yanlis_once"]  # noqa: E731
            run = {"rule": rule, "form": s.gorev.fit.name, "direction": direction, "protected": decision["korunan"], "form_protected": decision["kardes_korunur"], "groups": groups, "same": compare and not guarded,
                   "status": "working_plain" if compare and guarded else "working_forecast", "zero": {n: g["son"]["deger"] for n, g in zero["gruplar"].items()}}
            yield run
            if compare and guarded:  # the edit without the tool goes on from the rehearsal, unprotected and to the last step: exactly what was forecast
                asked, s.istek = s.istek, replace(s.istek, koru="yok", durma=False)
                s.duzelt(decision | {"korunan": [], "kardes_korunur": False, "istisna_korunur": False})
                plain, _ = s.dogrula()
                s.istek = asked
                for g in groups:
                    g["plain"] = change(plain, g["id"])
                run["status"] = "working_tool"
                yield run
            spent = {k: clock(*v) for k, v in (("d", ("koruma_hazirlik", "egitim", "durma_olcum")), ("s", ("sinama_ozgun", "sinama_sonra")))}
            edit = s.duzelt(decision)
            result, _ = s.dogrula()
            for g in groups:
                g["tool"] = change(result, g["id"])
            d = result["gruplar"]["dokunulan"]
            run |= {"taught": {"before": d["yanlis_once"], "after": d["yanlis"]}, "status": None,
                    "time": {"z": clock("yoklama_ozgun", "hesap_sifir"), "p": clock("yoklama_ozgun", "hesap_sifir", "metin_hazirlik", "prova_egitim", "prova_olcum", "hesap_prova"),
                             "d": clock("koruma_hazirlik", "egitim", "durma_olcum") - spent["d"], "s": clock("sinama_ozgun", "sinama_sonra") - spent["s"], "n": edit["son_adim"]}}
            yield run
        finally:
            s.birak()

    yield from with_model(model, work)


# ------------------------------------------------------------------ page
def on_model(model: str, direction: str, lang: str):
    t = START.get(model, {})
    c = options(t, direction, lang)
    return t, table_html(t, lang) if t else "", gr.update(choices=c, value=c[0][1] if c else None, info=None if c else T[lang]["no_form"])


def on_examine(model: str, seed: str, direction: str, lang: str):
    if not seed.strip():
        raise gr.Error(T[lang]["bad_seed"])
    t = examine_on_gpu(model, seed.strip())
    c = options(t, direction, lang)
    return t, table_html(t, lang), gr.update(choices=c, value=c[0][1] if c else None, info=None if c else T[lang]["no_form"])


def on_direction(t: dict, direction: str, lang: str):
    c = options(t, direction, lang)
    return gr.update(choices=c, value=c[0][1] if c else None, info=None if c else T[lang]["no_form"])


def on_run(model: str, target: str, direction: str, scope: str, compare: bool, seed: str, lang: str):
    if not target:
        raise gr.Error(T[lang]["no_form"])
    rule, form = target.split("|")
    seed = seed.strip() or SEED
    for run in edit_on_gpu(model, rule, form, direction, scope, compare, seed):
        yield words(run, lang), chart_html(run, lang), rows_of(run, lang), command(model, rule, form, direction, scope, seed), run


def text(name: str, lang: str) -> str:
    p = HERE / f"{name}.{lang}.md"
    return p.read_text(encoding="utf-8") if p.is_file() else ""


def explorer() -> str:
    p = HERE / "explorer.html"
    return f'<iframe class="ns-frame" title="NEŞTER" srcdoc="{html.escape(p.read_text(encoding="utf-8"), quote=True)}"></iframe>' if p.is_file() else ""


CSS = (HERE / "style.css").read_text(encoding="utf-8")
FIRST, FIRST_FORM = next(iter(MODELS)), "es_gender|low"  # what the page opens with: a real mistake whose repair would harm another rule
FIGURES = [("ongoru", {"en": "Forecast and outcome in 18 models the tool had never seen", "tr": "Aracın hiç görmediği 18 modelde öngörü ve sonuç"}), ("koruma", {"en": "The same edit without and with the tool", "tr": "Aynı düzeltme, araçsız ve araçla"}),
           ("onarim", {"en": "Repairing real mistakes, taught and never-shown forms", "tr": "Gerçek hataların onarımı: öğretilen ve hiç gösterilmeyen biçimler"}), ("enerji", {"en": "Energy: forecasting against trying", "tr": "Enerji: öngörmek ve denemek"})]


def build() -> gr.Blocks:
    x = T["en"]
    with gr.Blocks(title="NEŞTER") as demo:
        kept, last = gr.State(START.get(FIRST, {})), gr.State(None)
        with gr.Row(elem_classes="ns-top"):
            head = gr.Markdown(x["head"], elem_classes="ns-intro")
            lang = gr.Radio([("English", "en"), ("Türkçe", "tr")], value="en", show_label=False, container=False, elem_classes="ns-lang", scale=0, min_width=230)
        links = gr.Markdown(x["links"], elem_classes="ns-links")
        with gr.Tab(x["tab_live"]) as tab1:
            s1 = gr.Markdown(x["s1"])
            with gr.Row(equal_height=True):
                model = gr.Dropdown(model_options("en"), value=FIRST, label=x["model"], scale=2)
                seed = gr.Textbox(SEED, label=x["seed"], info=x["seed_info"], max_length=60, scale=2)
                examine = gr.Button(x["examine"], scale=1, size="md", elem_classes="ns-small")
            table = gr.HTML(table_html(START.get(FIRST, {}), "en"))
            s2 = gr.Markdown(x["s2"])
            with gr.Row():
                direction = gr.Radio([(x["repair"], "onar"), (x["reverse"], "ters")], value="onar", label=x["direction"])
                scope = gr.Radio([(x["scope_rule"], "kural"), (x["scope_form"], "bicim")], value="kural", label=x["scope"])
            c = options(START.get(FIRST, {}), "onar", "en")
            target = gr.Dropdown(c, value=FIRST_FORM if FIRST_FORM in [v for _, v in c] else None, label=x["form"])
            compare = gr.Checkbox(True, label=x["compare"])
            go = gr.Button(x["run"], variant="primary", size="lg")
            s3 = gr.Markdown(x["s3"])
            said = gr.Markdown(x["empty"])
            chart = gr.HTML(min_height=90)
            with gr.Accordion(x["numbers"], open=False) as acc1:
                numbers = gr.Dataframe(headers=[x[k] for k in ("c_group", "c_before", "c_fore", "c_tool", "c_plain")], interactive=False, wrap=True)
            with gr.Accordion(x["again"], open=False) as acc2:
                cmd = gr.Code(language="shell", interactive=False)
        with gr.Tab(x["tab_results"]) as tab2:
            results = gr.Markdown(text("results", "en"))
            pics = [gr.Image(str(HERE / "figures" / f"{n}_en.png"), label=cap["en"], show_label=True, interactive=False, buttons=["fullscreen"]) for n, cap in FIGURES if (HERE / "figures" / f"{n}_en.png").is_file()]
        with gr.Tab(x["tab_explorer"]) as tab3:
            note = gr.Markdown(x["explorer_note"])
            gr.HTML(explorer())
        with gr.Tab(x["tab_about"]) as tab4:
            about = gr.Markdown(text("about", "en"))

        def speak(lang: str, t: dict, d: str, run: dict | None):
            y = T[lang]
            return [y["head"], y["links"], gr.update(label=y["tab_live"]), gr.update(label=y["tab_results"]), gr.update(label=y["tab_explorer"]), gr.update(label=y["tab_about"]), y["s1"], gr.update(label=y["model"], choices=model_options(lang)), gr.update(label=y["seed"], info=y["seed_info"]),
                    gr.update(value=y["examine"]), table_html(t, lang) if t else "", y["s2"], gr.update(label=y["direction"], choices=[(y["repair"], "onar"), (y["reverse"], "ters")]), gr.update(label=y["scope"], choices=[(y["scope_rule"], "kural"), (y["scope_form"], "bicim")]),
                    gr.update(label=y["form"], choices=options(t, d, lang)), gr.update(label=y["compare"]), gr.update(value=y["run"]), y["s3"], words(run, lang) if run else y["empty"], chart_html(run, lang) if run else "",
                    gr.update(label=y["numbers"]), gr.update(headers=[y[k] for k in ("c_group", "c_before", "c_fore", "c_tool", "c_plain")], value=rows_of(run, lang) if run else None), gr.update(label=y["again"]), text("results", lang), y["explorer_note"], text("about", lang)] + \
                   [gr.update(value=str(HERE / "figures" / f"{n}_{lang}.png"), label=cap[lang]) for n, cap in FIGURES if (HERE / "figures" / f"{n}_{lang}.png").is_file()]

        spoken = [head, links, tab1, tab2, tab3, tab4, s1, model, seed, examine, table, s2, direction, scope, target, compare, go, s3, said, chart, acc1, numbers, acc2, results, note, about, *pics]

        def welcome(request: gr.Request, t: dict, d: str):
            q = "tr" if (request.headers.get("accept-language") or "").lower().startswith("tr") else "en"
            return [q, *speak(q, t, d, None)]

        demo.load(welcome, [kept, direction], [lang, *spoken], api_visibility="private", show_progress="hidden")
        lang.input(speak, [lang, kept, direction, last], spoken, api_visibility="private", show_progress="hidden")
        model.input(on_model, [model, direction, lang], [kept, table, target], api_visibility="private", show_progress="hidden")
        direction.input(on_direction, [kept, direction, lang], target, api_visibility="private", show_progress="hidden")
        examine.click(on_examine, [model, seed, direction, lang], [kept, table, target], api_name="examine", show_progress_on=table)
        go.click(on_run, [model, target, direction, scope, compare, seed, lang], [said, chart, numbers, cmd, last], api_name="run", show_progress_on=chart)

        def reset_output(language: str):
            return T[language]["empty"], "", None, "", None

        # Keep a previous model's numbers from appearing under a new experiment.
        for field in (model, target, direction, scope, compare, seed):
            field.input(reset_output, lang, [said, chart, numbers, cmd, last], api_visibility="private", queue=False, show_progress="hidden")
    return demo


def measure() -> None:
    """Starting tables for every model on the list, measured with this same code."""
    out = {m: examine_on_gpu(m, SEED) for m in MODELS}
    (HERE / "start.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("start.json:", {m: len(t) for m, t in out.items()})


if __name__ == "__main__":
    if "--measure" in sys.argv:
        measure()
    else:
        for m in MODELS:
            folder(m)
        build().queue(max_size=24).launch(css=CSS, theme=gr.themes.Base(primary_hue="blue", neutral_hue="gray", font=["system-ui", "sans-serif"], font_mono=["ui-monospace", "monospace"]))
