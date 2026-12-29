"""Pilot: is Turkish vowel harmony carried by one linear direction inside a language model,
and does flipping that direction flip the suffix the model chooses?

Usage: python uyum_pilot.py MODEL [--step K] [--no-control]
"""
import json, random, sys, time
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL = sys.argv[1] if len(sys.argv) > 1 else "ytu-ce-cosmos/turkish-gpt2"
STEP = int(sys.argv[sys.argv.index("--step") + 1]) if "--step" in sys.argv else 1
CONTROL = "--no-control" not in sys.argv
dev = "mps" if torch.backends.mps.is_available() else "cpu"
tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(MODEL).to(dev).eval()
blocks = model.transformer.h if hasattr(model, "transformer") else model.model.layers
nL = len(blocks)

BACK, FRONT = "aıou", "eiöü"


def is_back(stem):
    for ch in reversed(stem):
        if ch in BACK:
            return True
        if ch in FRONT:
            return False
    raise ValueError(stem)


def tid(t):
    i = tok.convert_tokens_to_ids(t)
    assert i is not None and i != tok.unk_token_id, f"token yok: {t}"
    assert tok.decode([i]) == t, (t, tok.decode([i]))
    return i


PAIRS = {"cogul": ("lar", "ler"), "ayrilma": ("dan", "den"), "bulunma": ("da", "de")}
CARR = {"cogul": "Bütün {}", "ayrilma": "Biz dün {}", "bulunma": "Çocuklar şimdi {}"}
TID = {k: (tid(a), tid(b)) for k, (a, b) in PAIRS.items()}

rng = random.Random(20261223)
ONS, FIN = list("bcçdfghklmnprsştvyz"), list("lrnmz")


def gen(n, v1, v2):
    out = set()
    while len(out) < n:
        out.add(rng.choice(ONS) + rng.choice(v1) + rng.choice(ONS) + rng.choice(v2) + rng.choice(FIN))
    out = sorted(out)
    rng.shuffle(out)
    return out


N = 120
nonce = {"KK": gen(N, "aıou", "aıu"), "İİ": gen(N, "eiöü", "eiü"),
         "Kİ": gen(N, "aıou", "eiü"), "İK": gen(N, "eiöü", "aıu")}
train = [s for c in nonce for s in nonce[c][: N // 2]]
test = {c: nonce[c][N // 2:] for c in nonce}
test_all = [s for c in test for s in test[c]]

REAL = ("kitap masa okul araba çocuk kapı yol ağaç kuş balık dağ taş yıl kadın adam hayvan bulut toprak duvar "
        "sokak bardak tabak kaşık çanta kutu oda soru oyun yıldız ev göz el gün şehir köy öğrenci öğretmen defter "
        "kalem çiçek köpek kedi deniz göl yüz söz iş dil resim bilgi ülke gece güneş pencere bahçe gözlük ekmek").split()
EXC = ("saat hal rol gol alkol kalp harf petrol festival sinyal ampul kontrol terminal hayal ihtimal mahsul usul "
       "sual final general seyahat dikkat hakikat kabahat").split()


@torch.no_grad()
def fwd(text, layer=None, fn=None, hidden=False):
    ids = tok(text, return_tensors="pt").input_ids.to(dev)
    handle = None
    if layer is not None:
        def hook(mod, inp, out):
            t = (out[0] if isinstance(out, tuple) else out).clone()
            t[:, -1, :] = fn(t[:, -1, :])
            return (t,) + tuple(out[1:]) if isinstance(out, tuple) else t
        handle = blocks[layer].register_forward_hook(hook)
    out = model(ids, output_hidden_states=hidden)
    if handle:
        handle.remove()
    return out


def ld(out, kind):
    a, b = TID[kind]
    lg = out.logits[0, -1].float()
    return (lg[a] - lg[b]).item()


def behaviour(stems, kind, expect=None):
    ok = []
    for s in stems:
        d = ld(fwd(CARR[kind].format(s)), kind)
        want_back = is_back(s) if expect is None else expect
        ok.append((d > 0) == want_back)
    return sum(ok) / len(ok)


t0 = time.time()
res = {"model": MODEL, "layers": nL, "device": dev}
print(f"MODEL {MODEL}  katman={nL}  cihaz={dev}")
print("== Davranış (ek seçimi doğru mu?) ==")
beh = {}
for kind in PAIRS:
    beh[kind] = {c: behaviour(test[c], kind) for c in test}
    print(f"  {kind:8s} uydurma kelimeler: " + "  ".join(f"{c}={v:.2f}" for c, v in beh[kind].items()))
beh["gercek_cogul"] = behaviour(REAL, "cogul")
beh["istisna_ler"] = behaviour(EXC, "cogul", expect=False)      # doğru biçim: -ler (kurala aykırı)
print(f"  gerçek kelimeler (çoğul): {beh['gercek_cogul']:.2f}   istisnalarda '-ler' seçme oranı: {beh['istisna_ler']:.2f}")
res["davranis"] = beh

# residual stream at the stem-final position, every layer, plural carrier
def resid(stems, kind="cogul"):
    H = []
    for s in stems:
        hs = fwd(CARR[kind].format(s), hidden=True).hidden_states
        H.append(torch.stack([hs[l + 1][0, -1].float() for l in range(nL)]))
    return torch.stack(H)                                           # [n, layer, d]


Htr, ytr = resid(train), torch.tensor([is_back(s) for s in train], device=dev)
Hte, yte = resid(test_all), torch.tensor([is_back(s) for s in test_all], device=dev)
base = {k: [ld(fwd(CARR[k].format(s)), k) for s in test_all] for k in PAIRS}

print("== Katman katman: yön okunabiliyor mu, çevirince ek değişiyor mu? ==")
print("  katman  okuma   çevirme  kontrol   ort.fark önce→sonra (kalın | ince)")
rows = []
for l in range(0, nL, STEP):
    mu_b, mu_f = Htr[ytr, l].mean(0), Htr[~ytr, l].mean(0)
    d = mu_b - mu_f
    d = d / d.norm()
    mu = (mu_b + mu_f) / 2
    acc = (((Hte[:, l] - mu) @ d > 0) == yte).float().mean().item()
    r = torch.randn_like(d)
    r = r - (r @ d) * d
    r = r / r.norm()
    reflect = lambda x, v=d: x - 2 * ((x - mu) @ v)[:, None] * v[None, :]
    flips, cflips, after = [], [], []
    for i, s in enumerate(test_all):
        b0 = base["cogul"][i]
        if (b0 > 0) != is_back(s):
            continue                                                # only items the model got right
        b1 = ld(fwd(CARR["cogul"].format(s), l, reflect), "cogul")
        flips.append((b1 > 0) != (b0 > 0))
        after.append((is_back(s), b0, b1))
        if CONTROL:
            b2 = ld(fwd(CARR["cogul"].format(s), l, lambda x: reflect(x, r)), "cogul")
            cflips.append((b2 > 0) != (b0 > 0))
    m = lambda sel, j: sum(a[j] for a in after if a[0] == sel) / max(1, sum(1 for a in after if a[0] == sel))
    row = dict(layer=l, probe=acc, flip=sum(flips) / len(flips), control=(sum(cflips) / len(cflips)) if cflips else None,
               back_before=m(True, 1), back_after=m(True, 2), front_before=m(False, 1), front_after=m(False, 2))
    rows.append(row)
    ctl = f"{row['control']:.2f}" if row["control"] is not None else "  - "
    print(f"  {l:>4}    {acc:.2f}    {row['flip']:.2f}     {ctl}     {row['back_before']:+.1f}→{row['back_after']:+.1f} | "
          f"{row['front_before']:+.1f}→{row['front_after']:+.1f}")
res["katmanlar"] = rows

best = max(rows, key=lambda r: r["flip"])
L = best["layer"]
mu_b, mu_f = Htr[ytr, L].mean(0), Htr[~ytr, L].mean(0)
d = (mu_b - mu_f) / (mu_b - mu_f).norm()
mu = (mu_b + mu_f) / 2
reflect = lambda x: x - 2 * ((x - mu) @ d)[:, None] * d[None, :]
print(f"== Aktarım: çoğul ekinden öğrenilen yön (katman {L}) başka ekleri de çeviriyor mu? ==")
tr = {}
for kind in ("ayrilma", "bulunma"):
    f = []
    for i, s in enumerate(test_all):
        b0 = base[kind][i]
        if (b0 > 0) != is_back(s):
            continue
        f.append((ld(fwd(CARR[kind].format(s), L, reflect), kind) > 0) != (b0 > 0))
    tr[kind] = sum(f) / len(f)
    print(f"  {kind:8s} ({'/'.join(PAIRS[kind])}): çevirme oranı {tr[kind]:.2f}  (n={len(f)})")
res["aktarim"] = tr
res["en_iyi_katman"] = L
res["sure_sn"] = round(time.time() - t0, 1)
out = __file__.replace(".py", "_" + MODEL.split("/")[-1] + ".json")
json.dump(res, open(out, "w"), ensure_ascii=False, indent=1)
print(f"süre {res['sure_sn']} sn  →  {out}")
