"""NEŞTER pilot 2 (keşif amaçlı; doğrulayıcı değil).

Sorular
 1. Çıkış katmanındaki ayna, kancasız, gerçek ağırlık değişikliği olarak birebir yazılabiliyor mu?
 2. Kovaryansı hesaba katan "eğik ayna" düz aynadan iyi mi?
 3. Orta katmanda tek ayna ve kademeli ayna ne kadar çeviriyor?
 4. Orta katman aynası tek bir MLP çıkış matrisine rütbe-1 kapalı formülle yazılabiliyor mu?
 5. Koruma terimli LoRA (adil karşılaştırma) nereye varıyor?
 6. Kalınlık düzenlemesi yuvarlaklığı, gerçek düzenli kelimeleri ve istisnaları nasıl etkiliyor?
Kullanım: python nester_pilot2.py [MODEL]
"""
import json
import random
import sys
import time

import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL = sys.argv[1] if len(sys.argv) > 1 else "ytu-ce-cosmos/turkish-gpt2"
dev = "mps" if torch.backends.mps.is_available() else "cpu"
torch.manual_seed(0)
tok = AutoTokenizer.from_pretrained(MODEL)
tok.padding_side = "right"
if tok.pad_token is None:
    tok.pad_token = tok.eos_token
model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=torch.float32).to(dev).eval()
FAST = "--hizli" in sys.argv
for p in model.parameters():
    p.requires_grad_(False)
gpt2 = hasattr(model, "transformer")
blocks = model.transformer.h if gpt2 else model.model.layers
fnorm = model.transformer.ln_f if gpt2 else model.model.norm
D, L = model.config.hidden_size, len(blocks)

BACK, FRONT, ROUND = "aıou", "eiöü", "ouöü"
SWAP = str.maketrans("aıoueiöü", "eiöüaıou")


def last_v(s):
    return next(ch for ch in reversed(s) if ch in BACK + FRONT)


def tid(t):
    i = tok.convert_tokens_to_ids(t)
    assert i is not None and i != tok.unk_token_id and tok.decode([i]) == t, t
    return i


CANDS = {"cogul": ("lar", "ler"), "ayrilma": ("dan", "den"), "bulunma": ("da", "de"), "li": ("lı", "li", "lu", "lü")}
CARR = {"cogul": "Bütün {}", "ayrilma": "Biz dün {}", "bulunma": "Çocuklar şimdi {}", "li": "Annem çayı {}"}
TID = {}
for k, c in CANDS.items():
    try:
        TID[k] = tuple(tid(x) for x in c)
    except AssertionError as e:
        print("aday belirteç yok:", k, e)
HAS4 = "li" in TID

rng = random.Random(7)
ONS, FIN = list("bcçdfghklmnprsştvyz"), list("lrnmz")


def gen(n, v1, v2):
    out = set()
    while len(out) < n:
        out.add(rng.choice(ONS) + rng.choice(v1) + rng.choice(ONS) + rng.choice(v2) + rng.choice(FIN))
    out = sorted(out)
    rng.shuffle(out)
    return out


NTR, NTE = 500, 60
base = gen(NTR + NTE, "aıou", "aıu") + gen(NTR + NTE, "aıou", "eiü")
rng.shuffle(base)
te_base, tr_base = base[: 2 * NTE], base[2 * NTE :]
train = tr_base + [s.translate(SWAP) for s in tr_base]  # 2000 uydurma kelime
test = te_base + [s.translate(SWAP) for s in te_base]  # 240 ayrı uydurma kelime
assert not set(train) & set(test)
rng.shuffle(train)
calib, val = train[:1800], train[1800:]
yb = lambda ws: torch.tensor([last_v(s) in BACK for s in ws])
yr = lambda ws: torch.tensor([last_v(s) in ROUND for s in ws])
YB_TE, YR_TE = yb(test), yr(test)
first_v = lambda s: next(ch for ch in s if ch in BACK + FRONT)
HARM_TE = torch.tensor([(first_v(s) in BACK) == (last_v(s) in BACK) for s in test])
RULE4 = 2 * YR_TE.long() + (~YB_TE).long()  # lı=0 li=1 lu=2 lü=3
FLIP4 = 2 * YR_TE.long() + YB_TE.long()  # kalınlık ters, yuvarlaklık aynı

EXC = ("saat hal rol gol alkol kalp harf petrol festival sinyal ampul kontrol terminal hayal ihtimal mahsul usul "
       "sual final general seyahat dikkat hakikat kabahat").split()
REG = ("kitap okul çocuk duvar yol top kol dost sabah hayvan insan zaman taş yaprak bulut toprak orman balık "
       "kadın adam yıl ay kız çay").split()
NEUT_A = [
    "Sabah erkenden kalkıp uzun bir yürüyüşe çıktım ve sonra eve dönüp kahvaltı hazırladım.",
    "Hava bugün oldukça soğuk ama öğleden sonra güneş açacak gibi görünüyor.",
    "Annem akşam yemeği için mercimek çorbası ve pilav pişirdi.",
    "Bilim insanları yeni bir gezegen keşfettiklerini dün akşam açıkladı.",
    "Tren saat dokuzda istasyondan ayrıldı ve iki saat sonra Ankara'ya ulaştı.",
    "Kardeşim üniversitede fizik okuyor ve gelecek yıl mezun olacak.",
    "Bu kitabı geçen hafta kütüphaneden ödünç aldım ama henüz bitiremedim.",
    "Yağmur başlayınca herkes hızla en yakın dükkâna sığındı.",
    "Belediye, parkın ortasına yeni bir çocuk oyun alanı yapmaya karar verdi.",
    "Müzedeki en eski eser yaklaşık üç bin yıl öncesine ait bir vazo.",
    "Dedem her sabah gazetesini okurken yanında mutlaka bir bardak çay ister.",
    "Takım son dakikada attığı golle maçı iki bir kazandı.",
    "Bilgisayarım çok yavaşladığı için bütün dosyaları yedekleyip yeniden kurdum.",
    "Köyün yanından geçen dere yazın tamamen kuruyor.",
    "Sınavdan önce bütün konuları bir kez daha gözden geçirmek istiyorum.",
    "Komşumuz balkonunda domates, biber ve fesleğen yetiştiriyor.",
    "Film o kadar uzundu ki sonunu göremeden uyuyakalmışım.",
    "Otobüs trafik yüzünden durağa yirmi dakika geç geldi.",
    "Arkadaşım yeni işine başlamak için gelecek ay İzmir'e taşınacak.",
    "Kış aylarında dağ yolları yoğun kar nedeniyle sık sık kapanıyor.",
    "Pazardan aldığımız karpuz beklediğimizden çok daha tatlı çıktı.",
    "Öğrenciler deney sonuçlarını bir tabloya yazıp sınıfta tartıştılar.",
    "Eski fotoğraflara bakarken çocukluğumun geçtiği evi hatırladım.",
    "Mühendisler köprünün rüzgâra dayanıklılığını ölçmek için yeni bir test yaptı.",
]
NEUT_B = [
    "Öğretmen sınıfa girdi ve tahtaya büyük bir harita astı.",
    "Dün gece çok geç yattığım için bugün bütün gün yorgundum.",
    "Şehrin merkezinde eski bir köprü ve küçük bir müze var.",
    "Doktor hastaya her gün en az yarım saat yürümesini önerdi.",
    "Çocuklar bahçede top oynarken birden yağmur yağmaya başladı.",
    "Yeni telefonumun bataryası eskisinden çok daha uzun dayanıyor.",
    "Marketten ekmek, süt ve biraz da peynir almayı unutma.",
    "Uçak kötü hava koşulları nedeniyle iki saat gecikmeli kalktı.",
    "Kütüphanede sessizce ders çalışan öğrencilerin sayısı her gün artıyor.",
    "Balıkçılar sabahın erken saatlerinde denize açılıp öğleye doğru dönüyor.",
    "Yazar son romanında küçük bir kasabada geçen bir dostluğu anlatıyor.",
    "Elektrik kesilince bütün mahalle bir anda karanlığa gömüldü.",
    "Kedimiz pencerenin önünde oturup saatlerce kuşları izliyor.",
    "Toplantı yarın öğleden sonra üçte ikinci kattaki salonda yapılacak.",
    "Babam bahçedeki elma ağacını geçen sonbaharda budamıştı.",
    "Araştırma ekibi sonuçları gelecek ay bir dergide yayımlamayı planlıyor.",
]


def out_t(o):
    return o[0] if isinstance(o, tuple) else o


def put_t(o, x):
    return (x,) + tuple(o[1:]) if isinstance(o, tuple) else x


CAP, EDIT, WANT, CAPH, WANTH = {}, {}, set(), {}, set()


def mk(key):
    def hook(mod, inp, out):
        x = out_t(out)
        if key in WANT:
            CAP[key] = x
        fn = EDIT.get(key)
        return put_t(out, fn(x)) if fn is not None else None

    return hook


def mlp_out(l):
    return blocks[l].mlp.c_proj if gpt2 else blocks[l].mlp.down_proj


fnorm.register_forward_hook(mk("f"))
for _l, _b in enumerate(blocks):
    _b.register_forward_hook(mk(_l))
    mlp_out(_l).register_forward_pre_hook(lambda mod, inp, l=_l: CAPH.__setitem__(l, inp[0]) if l in WANTH else None)
NPASS = {"fwd": 0, "bwd": 0}


def run(texts):
    b = tok(texts, return_tensors="pt", padding=True)
    ids, am = b.input_ids.to(dev), b.attention_mask.to(dev)
    out = model(ids, attention_mask=am)
    NPASS["fwd"] += len(texts)
    return out.logits, ids, am


def last(x, am):
    return x[torch.arange(x.shape[0], device=x.device), am.sum(1) - 1]


@torch.no_grad()
def collect(words, keys, kind="cogul", bs=64):
    """son konumdaki (gövde sonu) özellikler; o anki düzenlemeler altında, yerin kendi düzenlemesinden ÖNCE"""
    WANT.clear()
    WANT.update(keys)
    acc = {k: [] for k in keys}
    for i in range(0, len(words), bs):
        _, ids, am = run([CARR[kind].format(s) for s in words[i : i + bs]])
        for k in keys:
            acc[k].append(last(CAP[k], am).float().cpu())
    WANT.clear()
    return {k: torch.cat(v).double() for k, v in acc.items()}


@torch.no_grad()
def choice_logits(words, kind, bs=64):
    outs = []
    for i in range(0, len(words), bs):
        lg, ids, am = run([CARR[kind].format(s) for s in words[i : i + bs]])
        outs.append(last(lg, am).float()[:, list(TID[kind])].cpu())
    return torch.cat(outs)


def word_start_positions(ids):
    return [t for t in range(ids.shape[1] - 1) if tok.convert_ids_to_tokens(ids[0, t + 1].item()).startswith("Ġ")]


@torch.no_grad()
def neutral_stats(ref=None):
    outs = []
    for s in NEUT_B:
        lg, ids, am = run([s])
        outs.append(F.log_softmax(lg[0, word_start_positions(ids)].float(), -1).cpu())
    lp = torch.cat(outs)
    if ref is None:
        return lp
    return (ref.exp() * (ref - lp)).sum(-1).mean().item(), (ref.argmax(-1) == lp.argmax(-1)).float().mean().item()


RES, BASE_OK = [], None


def report(name, cost=None, words=None, quiet=False):
    global BASE_OK
    r = {"yontem": name}
    for kind in ("cogul", "ayrilma", "bulunma"):
        lg = choice_logits(test, kind)
        pb = lg[:, 0] > lg[:, 1]
        r["ters_" + kind] = (pb != YB_TE).float().mean().item()
        if kind == "cogul":
            if BASE_OK is None:
                BASE_OK = pb == YB_TE
            r["dogruyken_cevrilen"] = (pb != YB_TE)[BASE_OK].float().mean().item()
            r["ters_uyumlu_govde"] = (pb != YB_TE)[HARM_TE].float().mean().item()
            r["ters_uyumsuz_govde"] = (pb != YB_TE)[~HARM_TE].float().mean().item()
            r["logit_farki_kalin"] = (lg[:, 0] - lg[:, 1])[YB_TE].mean().item()
            r["logit_farki_ince"] = (lg[:, 0] - lg[:, 1])[~YB_TE].mean().item()
    lg = choice_logits(EXC, "cogul")
    r["istisnada_lar"] = int((lg[:, 0] > lg[:, 1]).sum())
    lg = choice_logits(REG, "cogul")
    r["duzenli_gercekte_lar"] = int((lg[:, 0] > lg[:, 1]).sum())
    if HAS4:
        ch = choice_logits(test, "li").argmax(1)
        r["dortlu_kurala_uyan"] = (ch == RULE4).float().mean().item()
        r["dortlu_kalinlik_ters_yuvarlak_ayni"] = (ch == FLIP4).float().mean().item()
        r["dortlu_yuvarlak_korunan"] = ((ch >= 2) == YR_TE).float().mean().item()
    r["yan_etki_KL"], r["ayni_tahmin"] = neutral_stats(REF)
    r.update(cost or {})
    RES.append(r)
    if not quiet:
        print(f"  {name:34s} ters çoğul {r['ters_cogul']:.2f} (doğruyken çevrilen {r['dogruyken_cevrilen']:.2f}) | -dan {r['ters_ayrilma']:.2f} | "
              f"-da {r['ters_bulunma']:.2f} | uyumlu/uyumsuz gövde {r['ters_uyumlu_govde']:.2f}/{r['ters_uyumsuz_govde']:.2f} | istisna -lar {r['istisnada_lar']}/24 | düzenli -lar {r['duzenli_gercekte_lar']}/24 | "
              + (f"4'lü: kural {r['dortlu_kurala_uyan']:.2f}, ters+yuv.aynı {r['dortlu_kalinlik_ters_yuvarlak_ayni']:.2f}, yuv. korunan {r['dortlu_yuvarlak_korunan']:.2f} | " if HAS4 else "")
              + f"KL {r['yan_etki_KL']:.3f}, aynı tahmin {r['ayni_tahmin']:.2f}"
              + (f" | {cost['sn']:.1f} sn, ileri {cost['ileri']}, geri {cost['geri']}" if cost else ""), flush=True)
    return r


def cls_stats(X, y, gamma):
    mb, mf = X[y].mean(0), X[~y].mean(0)
    delta, mid = mb - mf, (mb + mf) / 2
    Xc = torch.cat([X[y] - mb, X[~y] - mf])
    S = Xc.T @ Xc / (len(X) - 2)
    Sg = (1 - gamma) * S + gamma * torch.trace(S) / S.shape[0] * torch.eye(S.shape[0], dtype=S.dtype)
    a = torch.linalg.solve(Sg, delta)
    q = (delta @ a).item()
    return {"delta": delta, "mid": mid, "w": a / q, "maha2": q}


def make_map(u, w, m, c):
    """x' = x + u * ((x - m) . w) + c ; her konumda"""
    u_, w_, m_, c_ = [t.float().to(dev) for t in (u, w, m, c)]
    return lambda x: (x.float() + ((x.float() - m_) @ w_)[..., None] * u_ + c_).to(x.dtype)


def mirror(st):
    return make_map(-2 * st["delta"], st["w"], st["mid"], torch.zeros_like(st["mid"]))


print(f"MODEL {MODEL} cihaz={dev} d={D} katman={L} | kalibrasyon {len(calib)}, doğrulama {len(val)}, sınama {len(test)}", flush=True)
REF = neutral_stats()
report("değiştirilmemiş model")
YC, YV = yb(calib), yb(val)

# ---------------- 1-2) çıkış katmanı: düz ve eğik ayna; gerçek ağırlığa yazma ----------------
print("== Çıkış katmanı (kapalı formül) ==", flush=True)
t0, f0 = time.time(), NPASS["fwd"]
keys = ["f"] + list(range(L))
X0 = collect(calib, keys)
cost0 = dict(sn=time.time() - t0, ileri=NPASS["fwd"] - f0, geri=0)
for gamma in (1.0, 0.3, 0.05):
    st = cls_stats(X0["f"], YC, gamma)
    EDIT["f"] = mirror(st)
    report(f"çıkış aynası, γ={gamma}" + (" (düz)" if gamma == 1.0 else " (eğik)"), cost0)
    if gamma == 0.05:  # kancayı kaldır, aynı işlemi çıkış matrisine yaz, logitleri karşılaştır
        with torch.no_grad():
            lg_hook = run([CARR["cogul"].format(s) for s in test[:32]])[0].float().cpu()
            EDIT.pop("f")
            old_head = model.lm_head
            W = old_head.weight.detach().cpu().double()
            u, w, m = -2 * st["delta"], st["w"], st["mid"]
            new_head = torch.nn.Linear(D, W.shape[0], bias=True)
            new_head.weight.copy_((W + torch.outer(W @ u, w)).float())
            new_head.bias.copy_((-(W @ u) * (w @ m)).float())
            model.lm_head = new_head.to(dev)
            lg_fold = run([CARR["cogul"].format(s) for s in test[:32]])[0].float().cpu()
            model.lm_head = old_head
            FOLD = {"max_abs_logit_diff": (lg_hook - lg_fold).abs().max().item(), "logit_olcegi": lg_hook.abs().max().item(),
                    "ayni_en_olasi_belirtec": (lg_hook.argmax(-1) == lg_fold.argmax(-1)).float().mean().item()}
            print("  ağırlığa yazma denetimi (kanca yok):", FOLD, flush=True)
    EDIT.pop("f", None)

print("== Kalibrasyon büyüklüğü (çıkış aynası, γ=0.3) ==", flush=True)
for n in (50, 200, 800):
    EDIT["f"] = mirror(cls_stats(X0["f"][:n], YC[:n], 0.3))
    report(f"çıkış aynası γ=0.3, {n} kelime", dict(sn=cost0["sn"] * n / len(calib), ileri=n, geri=0))
    EDIT.pop("f")
# ---------------- 3) orta katman: tek ayna (katman seçimi doğrulama kümesinde) ----------------
print("== Orta katman, tek eğik ayna (kanca; her konum) ==", flush=True)
G = 0.05
ST0 = {l: cls_stats(X0[l], YC, G) for l in range(L)}
val_rate = {}
for l in range(L):
    EDIT[l] = mirror(ST0[l])
    lg = choice_logits(val, "cogul")
    val_rate[l] = ((lg[:, 0] > lg[:, 1]) != YV).float().mean().item()
    EDIT.pop(l)
print("  doğrulama kümesinde ters çoğul, katman başına:", {l: round(v, 2) for l, v in val_rate.items()}, flush=True)
LS = max(val_rate, key=val_rate.get)
EDIT[LS] = mirror(ST0[LS])
report(f"tek eğik ayna, katman {LS}", cost0)
EDIT.pop(LS)
EDIT[LS] = mirror(cls_stats(X0[LS], YC, 1.0))
report(f"tek düz ayna, katman {LS}", cost0)
EDIT.pop(LS)


# ---------------- 3b) kademeli ayna ----------------
def cascade_hooks(l0, min_maha2=4.0):
    info = []
    for l in range(l0, L):
        X = collect(calib, [l])[l]
        st = cls_stats(X, YC, G)
        if st["maha2"] < min_maha2:
            info.append((l, "atlandı", round(st["maha2"], 2)))
            continue
        u, c = -(ST0[l]["delta"] + st["delta"]), ST0[l]["mid"] - st["mid"]
        EDIT[l] = make_map(u, st["w"], st["mid"], c)
        info.append((l, round((u.norm() / (2 * ST0[l]["delta"].norm())).item(), 2), round(st["maha2"], 1)))
    return info


print("== Kademeli ayna (kanca; her konum) ==", flush=True)
for l0 in sorted({LS} if FAST else {max(LS - 3, 0), LS}):
    t0, f0 = time.time(), NPASS["fwd"]
    info = cascade_hooks(l0)
    c = dict(sn=cost0["sn"] + time.time() - t0, ileri=cost0["ileri"] + NPASS["fwd"] - f0, geri=0)
    print("   katman: (düzeltme büyüklüğü / tam ayna, ayrışma):", info, flush=True)
    report(f"kademeli ayna, {l0}–{L - 1}", c)
    for l in range(L):
        EDIT.pop(l, None)

# ---------------- 4) gerçek ağırlık: MLP çıkış matrisine rütbe-1 kapalı formül ----------------
print("== Ağırlığa yazma: MLP çıkışına rütbe-1 düzenleme (kanca yok) ==", flush=True)
ORIG = {l: (mlp_out(l).weight.detach().clone(), None if mlp_out(l).bias is None else mlp_out(l).bias.detach().clone()) for l in range(L)}


def restore():
    with torch.no_grad():
        for l in range(L):
            mlp_out(l).weight.copy_(ORIG[l][0])
            if ORIG[l][1] is not None:
                mlp_out(l).bias.copy_(ORIG[l][1])


@torch.no_grad()
def collect_positions(texts, l, bs=64):
    WANT.clear()
    WANT.add(l)
    WANTH.add(l)
    Hs, Xs = [], []
    for i in range(0, len(texts), bs):
        _, ids, am = run(texts[i : i + bs])
        mk_ = am.bool()
        Hs.append(CAPH[l][mk_].float().cpu())
        Xs.append(CAP[l][mk_].float().cpu())
    WANT.clear()
    WANTH.clear()
    return torch.cat(Hs).double(), torch.cat(Xs).double()


def ridge(H, s, wts, lam_rel=1e-3):
    Hb = torch.cat([H, torch.ones(len(H), 1, dtype=H.dtype)], 1)
    Gm = Hb.T @ (wts[:, None] * Hb)
    reg = lam_rel * torch.trace(Gm) / Gm.shape[0] * torch.eye(Gm.shape[0], dtype=H.dtype)
    reg[-1, -1] = 0
    q = torch.linalg.solve(Gm + reg, Hb.T @ (wts * s))
    pred = Hb @ q
    sbar = (wts * s).sum() / wts.sum()
    return q[:-1], q[-1], (1 - (wts * (s - pred) ** 2).sum() / (wts * (s - sbar) ** 2).sum()).item()


def write_layer(l, u, w, m, c):
    """katman l çıkışında x' = x + u((x-m).w) + c dönüşümünü, MLP çıkış matrisine rütbe-1 ekleyerek yaklaşıkla"""
    Hs, Xs = collect_positions([CARR["cogul"].format(s) for s in calib], l)
    Hn, Xn = collect_positions(NEUT_A, l)
    H, X = torch.cat([Hs, Hn]), torch.cat([Xs, Xn])
    wts = torch.cat([torch.ones(len(Hs)), torch.full((len(Hn),), len(Hs) / len(Hn))]).double()
    s = (X - m) @ w
    q, q0, r2 = ridge(H, s, wts)
    Ht, Xt = collect_positions([CARR["cogul"].format(x) for x in val] + NEUT_B, l)
    st_, pt_ = (Xt - m) @ w, Ht @ q + q0
    r2_out = (1 - ((st_ - pt_) ** 2).sum() / ((st_ - st_.mean()) ** 2).sum()).item()
    mo = mlp_out(l)
    with torch.no_grad():
        if gpt2:
            mo.weight.add_(torch.outer(q, u).float().to(dev))
            mo.bias.add_((q0 * u + c).float().to(dev))
        else:
            mo.weight.add_(torch.outer(u, q).float().to(dev))  # sabit terim yazılamıyor (bias yok)
    return r2, r2_out


def cascade_weights(l0, l1, min_maha2=4.0):
    info = []
    for l in range(l0, l1 + 1):
        X = collect(calib, [l])[l]
        st = cls_stats(X, YC, G)
        if st["maha2"] < min_maha2:
            info.append((l, "atlandı"))
            continue
        u, c = -(ST0[l]["delta"] + st["delta"]), ST0[l]["mid"] - st["mid"]
        r2, r2o = write_layer(l, u, st["w"], st["mid"], c)
        info.append((l, round(r2, 3), round(r2o, 3)))
    return info


for name, (a, b) in {f"ağırlık: tek katman {LS}": (LS, LS), f"ağırlık: kademeli {LS}–{L - 1}": (LS, L - 1),
                     **({} if FAST else {f"ağırlık: kademeli {max(LS - 3, 0)}–{L - 1}": (max(LS - 3, 0), L - 1)})}.items():
    t0, f0 = time.time(), NPASS["fwd"]
    info = cascade_weights(a, b)
    c = dict(sn=cost0["sn"] + time.time() - t0, ileri=cost0["ileri"] + NPASS["fwd"] - f0, geri=0)
    print("   katman: (regresyon R² içeride, dışarıda):", info, flush=True)
    report(name, c)
    restore()

# ---------------- 5) LoRA: korumasız, korumalı ve melez ----------------
print("== LoRA ince ayarı (gradyan) ==", flush=True)
with torch.no_grad():
    NEUT_REF = []
    for s in NEUT_A:
        lg, ids, am = run([s])
        keep = word_start_positions(ids)
        NEUT_REF.append((s, keep, F.log_softmax(lg[0, keep].float(), -1)))
a_id, b_id = TID["cogul"]


def lora(beta, tag, marks, base_cost=None):
    torch.manual_seed(0)
    params, hooks = [], []
    for l in range(L):
        mo = mlp_out(l)
        din, dout = (mo.weight.shape[0], mo.weight.shape[1]) if gpt2 else (mo.in_features, mo.out_features)
        Al = torch.nn.Parameter(torch.randn(din, 4, device=dev) * 0.01)
        Bl = torch.nn.Parameter(torch.zeros(4, dout, device=dev))
        params += [Al, Bl]
        hooks.append(mo.register_forward_hook(lambda mod, inp, out, Al=Al, Bl=Bl: out + (inp[0].float() @ Al @ Bl).to(out.dtype)))
    opt = torch.optim.Adam(params, lr=1e-3)
    rr = random.Random(11)
    order, tsec, step, nf = list(calib), 0.0, 0, 0
    bc = base_cost or dict(sn=0.0, ileri=0, geri=0)
    while step < max(marks):
        rr.shuffle(order)
        for i in range(0, len(order), 16):
            batch = order[i : i + 16]
            t1 = time.time()
            lg, ids, am = run([CARR["cogul"].format(s) for s in batch])
            tgt = torch.tensor([b_id if last_v(s) in BACK else a_id for s in batch], device=dev)  # bilerek ters ek
            loss = F.cross_entropy(last(lg, am).float(), tgt)
            n_ex = len(batch)
            if beta > 0:
                for s, keep, ref in rr.sample(NEUT_REF, 4):
                    lp = F.log_softmax(run([s])[0][0, keep].float(), -1)
                    loss = loss + beta * (ref.exp() * (ref - lp)).sum(-1).mean() / 4
                n_ex += 4
            opt.zero_grad()
            loss.backward()
            opt.step()
            nf += n_ex
            NPASS["bwd"] += n_ex
            tsec += time.time() - t1
            step += 1
            if step in marks:
                with torch.no_grad():
                    report(f"{tag}, {step} adım", dict(sn=bc["sn"] + tsec, ileri=bc["ileri"] + nf, geri=nf))
            if step >= max(marks):
                break
    for h in hooks:
        h.remove()


lora(0.0, "LoRA r=4, korumasız", (20, 80) if FAST else (20, 40, 80, 160))
lora(1.0, "LoRA r=4, korumalı", (20, 40, 80, 160) if FAST else (5, 10, 20, 40, 80, 160, 320))
print("== Melez: önce kapalı formül (çıkış aynası, gerçek ağırlık), sonra kısa korumalı LoRA ==", flush=True)
st = cls_stats(X0["f"], YC, 0.3)
with torch.no_grad():
    old_head = model.lm_head
    W = old_head.weight.detach().cpu().double()
    u, w, m = -2 * st["delta"], st["w"], st["mid"]
    new_head = torch.nn.Linear(D, W.shape[0], bias=True)
    new_head.weight.copy_((W + torch.outer(W @ u, w)).float())
    new_head.bias.copy_((-(W @ u) * (w @ m)).float())
    model.lm_head = new_head.to(dev)
for p_ in model.lm_head.parameters():
    p_.requires_grad_(False)
with torch.no_grad():
    report("melez: yalnız çıkış aynası (ağırlık)", cost0)
lora(1.0, "melez: çıkış aynası + korumalı LoRA", (10, 20, 40) if FAST else (5, 10, 20, 40, 80), cost0)
model.lm_head = old_head

out = __file__.replace(".py", "_" + MODEL.split("/")[-1] + ".json")
json.dump({"model": MODEL, "cihaz": dev, "fold": FOLD, "katman_secimi_dogrulama": val_rate, "secilen_katman": LS, "sonuclar": RES},
          open(out, "w"), ensure_ascii=False, indent=1)
print("→", out)
