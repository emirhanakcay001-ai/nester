"""NEŞTER pilot 4 (keşif amaçlı; doğrulayıcı değil): ikiz tutarlılığı.

Soru 9: Düzenlenmiş model bir kelimeye, özgün modelin o kelimenin ikizine (son ünlüsünün kalınlığı
çevrilmiş hâline) davrandığı gibi mi davranıyor? Tam bir özellik değişiminde cevap "evet"tir.
Kullanım: python nester_pilot4.py MODEL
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


# ---------------- 9) ikiz tutarlılığı ----------------
_SW = str.maketrans("aıoueiöü", "eiöüaıou")


def last_twin(s):
    i = max(j for j, ch in enumerate(s) if ch in BACK + FRONT)
    return s[:i] + s[i].translate(_SW) + s[i + 1 :]


def corr(a, b):
    a, b = a - a.mean(), b - b.mean()
    return (a @ b / (a.norm() * b.norm())).item()


twins = [last_twin(s) for s in test]
YB_TW = yb(twins)
OUT = []
print("== İkiz tutarlılığı (çıkış aynası; yalnız çoğulla hesaplandı) ==", flush=True)
for kind in ("cogul", "ayrilma", "bulunma"):
    EDIT.pop("f", None)
    lg = choice_logits(twins, kind)
    d_twin = lg[:, 0] - lg[:, 1]
    lg = choice_logits(test, kind)
    d_orig = lg[:, 0] - lg[:, 1]
    row = {"ek": kind, "ozgun_kurala_uyum": ((d_orig > 0) == YB_TE).float().mean().item(),
           "ozgun_ikizde_kurala_uyum": ((d_twin > 0) == YB_TW).float().mean().item(),
           "duzenlemesiz_ikiz_tutarliligi": ((d_orig > 0) == (d_twin > 0)).float().mean().item(),
           "duzenlemesiz_korelasyon": corr(d_orig, d_twin)}
    for name, gamma in (("duz", 1.0), ("egik", 0.3)):
        EDIT["f"] = mirror(cls_stats(X0["f"], YC, gamma))
        lg = choice_logits(test, kind)
        d_edit = lg[:, 0] - lg[:, 1]
        EDIT.pop("f")
        row[name + "_ters_ek"] = ((d_edit > 0) != YB_TE).float().mean().item()
        row[name + "_ikiz_tutarliligi"] = ((d_edit > 0) == (d_twin > 0)).float().mean().item()
        row[name + "_korelasyon"] = corr(d_edit, d_twin)
    OUT.append(row)
    print("  ", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in row.items()}, flush=True)
out = __file__.replace(".py", "_" + MODEL.split("/")[-1] + ".json")
json.dump({"model": MODEL, "sonuclar": OUT}, open(out, "w"), ensure_ascii=False, indent=1)
print("→", out)
