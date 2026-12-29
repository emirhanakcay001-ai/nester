"""Pilot: write a NEW rule (reverse vowel harmony) into a language model
(a) by closed-form 'surgery' on the output map (no gradient), (b) by LoRA fine-tuning.
Both see the same 240 made-up words with the plural suffix only.
Usage: python ameliyat_pilot.py MODEL
"""
import json, random, sys, time
import torch, torch.nn.functional as F
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL = sys.argv[1] if len(sys.argv) > 1 else "ytu-ce-cosmos/turkish-gpt2"
dev = "mps" if torch.backends.mps.is_available() else "cpu"
tok = AutoTokenizer.from_pretrained(MODEL)
tok.padding_side = "right"
if tok.pad_token is None:
    tok.pad_token = tok.eos_token
model = AutoModelForCausalLM.from_pretrained(MODEL).to(dev).eval()
for p in model.parameters():
    p.requires_grad_(False)
gpt2 = hasattr(model, "transformer")
blocks = model.transformer.h if gpt2 else model.model.layers
fnorm = model.transformer.ln_f if gpt2 else model.model.norm
D = model.config.hidden_size

BACK, FRONT = "aıou", "eiöü"
SWAP = str.maketrans("aıoueiöü", "eiöüaıou")
is_back = lambda s: next(ch in BACK for ch in reversed(s) if ch in BACK + FRONT)


def tid(t):
    i = tok.convert_tokens_to_ids(t)
    assert i is not None and i != tok.unk_token_id and tok.decode([i]) == t, t
    return i


PAIRS = {"cogul": ("lar", "ler"), "ayrilma": ("dan", "den"), "bulunma": ("da", "de")}
CARR = {"cogul": "Bütün {}", "ayrilma": "Biz dün {}", "bulunma": "Çocuklar şimdi {}"}
TID = {k: (tid(a), tid(b)) for k, (a, b) in PAIRS.items()}
rng = random.Random(7)
ONS, FIN = list("bcçdfghklmnprsştvyz"), list("lrnmz")


def gen(n, v1, v2):
    out = set()
    while len(out) < n:
        out.add(rng.choice(ONS) + rng.choice(v1) + rng.choice(ONS) + rng.choice(v2) + rng.choice(FIN))
    out = sorted(out)
    rng.shuffle(out)
    return out


base = gen(120, "aıou", "aıu") + gen(120, "aıou", "eiü")          # each has a twin with all vowels swapped
rng.shuffle(base)
tr_base, te_base = base[:120], base[120:]
train = tr_base + [s.translate(SWAP) for s in tr_base]             # 240 words, twins aligned by index
twin_of = {s: s.translate(SWAP) for s in train}
test = te_base + [s.translate(SWAP) for s in te_base]              # 240 held-out words
EXC = ("saat hal rol gol alkol kalp harf petrol festival sinyal ampul kontrol terminal hayal ihtimal mahsul usul "
       "sual final general seyahat dikkat hakikat kabahat").split()
NEUT_A = ["Sabah erkenden kalkıp uzun bir yürüyüşe çıktım ve sonra eve dönüp kahvaltı hazırladım.",
          "Hava bugün oldukça soğuk ama öğleden sonra güneş açacak gibi görünüyor.",
          "Annem akşam yemeği için mercimek çorbası ve pilav pişirdi.",
          "Bilim insanları yeni bir gezegen keşfettiklerini dün akşam açıkladı.",
          "Tren saat dokuzda istasyondan ayrıldı ve iki saat sonra Ankara'ya ulaştı.",
          "Kardeşim üniversitede fizik okuyor ve gelecek yıl mezun olacak.",
          "Bu kitabı geçen hafta kütüphaneden ödünç aldım ama henüz bitiremedim.",
          "Yağmur başlayınca herkes hızla en yakın dükkâna sığındı."]
NEUT_B = ["Öğretmen sınıfa girdi ve tahtaya büyük bir harita astı.",
          "Dün gece çok geç yattığım için bugün bütün gün yorgundum.",
          "Şehrin merkezinde eski bir köprü ve küçük bir müze var.",
          "Doktor hastaya her gün en az yarım saat yürümesini önerdi.",
          "Çocuklar bahçede top oynarken birden yağmur yağmaya başladı.",
          "Yeni telefonumun bataryası eskisinden çok daha uzun dayanıyor.",
          "Marketten ekmek, süt ve biraz da peynir almayı unutma.",
          "Uçak kötü hava koşulları nedeniyle iki saat gecikmeli kalktı."]

EDIT = {"fn": None}                 # edit applied to the final-norm output at every position
CAP = {}


def fhook(mod, inp, out):
    CAP["x"] = out
    return EDIT["fn"](out) if EDIT["fn"] is not None else out


fnorm.register_forward_hook(fhook)
NPASS = {"fwd": 0, "bwd": 0}


def run(texts):
    b = tok(texts, return_tensors="pt", padding=True)
    ids, am = b.input_ids.to(dev), b.attention_mask.to(dev)
    out = model(ids, attention_mask=am)
    NPASS["fwd"] += len(texts)
    idx = am.sum(1) - 1
    ar = torch.arange(len(texts), device=dev)
    return out.logits[ar, idx].float(), CAP["x"][ar, idx].float(), out.logits, ids, am


@torch.no_grad()
def feats(texts, bs=32):
    return torch.cat([run(texts[i:i + bs])[1] for i in range(0, len(texts), bs)])


@torch.no_grad()
def rate(stems, kind, want_reverse=True, expect=None, bs=32):
    """share of words for which the model prefers the suffix OPPOSITE to vowel harmony"""
    a, b = TID[kind]
    hit = []
    for i in range(0, len(stems), bs):
        lg = run([CARR[kind].format(s) for s in stems[i:i + bs]])[0]
        for s, d in zip(stems[i:i + bs], (lg[:, a] - lg[:, b]).tolist()):
            back = is_back(s) if expect is None else expect
            hit.append(((d > 0) != back) if want_reverse else ((d > 0) == back))
    return sum(hit) / len(hit)


@torch.no_grad()
def neutral_stats(ref=None):
    """next-word predictions on ordinary text, only where the next token starts a new word"""
    outs = []
    for s in NEUT_B:
        _, _, logits, ids, am = run([s])
        keep = [t for t in range(ids.shape[1] - 1) if tok.convert_ids_to_tokens(ids[0, t + 1].item()).startswith("Ġ")]
        outs.append(F.log_softmax(logits[0, keep].float(), -1))
    lp = torch.cat(outs)
    if ref is None:
        return lp
    kl = (ref.exp() * (ref - lp)).sum(-1).mean().item()
    agree = (ref.argmax(-1) == lp.argmax(-1)).float().mean().item()
    return kl, agree


def report(name, cost):
    r = dict(yontem=name, ters_cogul=rate(test, "cogul"), ters_ayrilma=rate(test, "ayrilma"),
             ters_bulunma=rate(test, "bulunma"), istisna_lar=rate(EXC, "cogul", want_reverse=False, expect=True))
    r["yan_etki_KL"], r["ayni_tahmin"] = neutral_stats(REF)
    r.update(cost)
    print(f"  {name:26s} ters çoğul {r['ters_cogul']:.2f} | ters -dan {r['ters_ayrilma']:.2f} | ters -da {r['ters_bulunma']:.2f} | "
          f"istisnada -lar {r['istisna_lar']:.2f} | yan etki KL {r['yan_etki_KL']:.3f}, aynı tahmin {r['ayni_tahmin']:.2f} | "
          f"{cost.get('sn', 0):.1f} sn, ileri {cost.get('ileri', 0)}, geri {cost.get('geri', 0)}")
    return r


print(f"MODEL {MODEL}  cihaz={dev}  d={D}")
REF = neutral_stats()
res = [report("değiştirilmemiş model", {})]

# ---------- (a) surgery: closed form, forward passes only ----------
t0 = time.time(); f0 = NPASS["fwd"]
X = feats([CARR["cogul"].format(s) for s in train]).cpu().double()
Y = feats([CARR["cogul"].format(twin_of[s]) for s in train]).cpu().double()      # twin targets (already computed words)
Xn = []
with torch.no_grad():
    for s in NEUT_A:
        _, _, _, ids, am = run([s])
        keep = [t for t in range(ids.shape[1] - 1) if tok.convert_ids_to_tokens(ids[0, t + 1].item()).startswith("Ġ")]
        Xn.append(CAP["x"][0, keep].cpu().double())
Xn = torch.cat(Xn)
yb = torch.tensor([is_back(s) for s in train])
mu_b, mu_f = X[yb].mean(0), X[~yb].mean(0)
dvec = (mu_b - mu_f) / (mu_b - mu_f).norm()
mid = (mu_b + mu_f) / 2


def affine_fit(lam, eps_rel):
    Z, T = torch.cat([X, Xn]), torch.cat([Y, Xn])
    w = torch.cat([torch.ones(len(X)), lam * torch.ones(len(Xn))]).double()
    Zt = torch.cat([Z, torch.ones(len(Z), 1).double()], 1)
    G = Zt.T @ (w[:, None] * Zt)
    eps = eps_rel * torch.trace(G) / G.shape[0]
    B0 = torch.cat([torch.eye(D), torch.zeros(1, D)]).double()
    Bm = torch.linalg.solve(G + eps * torch.eye(D + 1).double(), Zt.T @ (w[:, None] * T) + eps * B0)
    return Bm[:D].T, Bm[D]


def as_fn(A, b):
    A32, b32 = A.float().to(dev), b.float().to(dev)
    return lambda x: (x.float() @ A32.T + b32).to(x.dtype)


A, b = affine_fit(lam=1.0, eps_rel=1e-2)
base_cost = dict(sn=time.time() - t0, ileri=NPASS["fwd"] - f0, geri=0)
print("== (a) Ameliyat: kapalı formül, yalnızca ileri geçiş ==")
d32, m32 = dvec.float().to(dev), mid.float().to(dev)
EDIT["fn"] = lambda x: (x.float() - 2 * ((x.float() - m32) @ d32)[..., None] * d32).to(x.dtype)
res.append(report("ayna (tek yön, rütbe 1)", base_cost))
U, S, Vh = torch.linalg.svd(A - torch.eye(D).double())
for k in (1, 2, 4, 8):
    Ak = torch.eye(D).double() + (U[:, :k] * S[:k]) @ Vh[:k]
    EDIT["fn"] = as_fn(Ak, b)
    res.append(report(f"ikiz eşleme, rütbe {k}", base_cost))
EDIT["fn"] = as_fn(A, b)
res.append(report("ikiz eşleme, tam", base_cost))
print("  ikiz eşlemenin tekil değerleri (ilk 8):", [round(v, 2) for v in S[:8].tolist()])
EDIT["fn"] = None

# ---------- (b) LoRA fine-tuning (rank 4, every MLP output projection) ----------
print("== (b) LoRA ince ayarı: gradyanla eğitim ==")
torch.manual_seed(0)
params, hooks = [], []
for blk in blocks:
    m = blk.mlp.c_proj if gpt2 else blk.mlp.down_proj
    din, dout = (m.weight.shape[0], m.weight.shape[1]) if gpt2 else (m.in_features, m.out_features)
    Al = torch.nn.Parameter(torch.randn(din, 4, device=dev) * 0.01)
    Bl = torch.nn.Parameter(torch.zeros(4, dout, device=dev))
    params += [Al, Bl]
    hooks.append(m.register_forward_hook(lambda mod, inp, out, Al=Al, Bl=Bl: out + (inp[0].float() @ Al @ Bl).to(out.dtype)))
opt = torch.optim.Adam(params, lr=1e-3)
a_id, b_id = TID["cogul"]
tsec, step, order = 0.0, 0, list(train)
marks = {}
while step < 300:
    rng.shuffle(order)
    for i in range(0, len(order), 16):
        batch = order[i:i + 16]
        t1 = time.time()
        lg = run([CARR["cogul"].format(s) for s in batch])[0]
        tgt = torch.tensor([b_id if is_back(s) else a_id for s in batch], device=dev)       # the WRONG suffix on purpose
        loss = F.cross_entropy(lg, tgt)
        opt.zero_grad(); loss.backward(); opt.step()
        NPASS["bwd"] += len(batch)
        tsec += time.time() - t1; step += 1
        if step in (5, 10, 20, 40, 80, 150, 300):
            res.append(report(f"LoRA r=4, {step} adım", dict(sn=tsec, ileri=step * 16, geri=step * 16)))
        if step >= 300:
            break
for h in hooks:
    h.remove()
out = __file__.replace(".py", "_" + MODEL.split("/")[-1] + ".json")
json.dump(res, open(out, "w"), ensure_ascii=False, indent=1)
print("→", out)
