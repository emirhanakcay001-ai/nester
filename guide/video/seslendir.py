"""Filmin seslendirmesi. Her satır aynı sesle birkaç kez okunur; konuşma tanıma okunanı yazıya döker, metne en sadık ve en doğal okuyuş seçilir, kelimelerin anları çıkarılır.

Ekran kartı ister (ör. Colab). Gerekenler: ``pip install voxcpm faster-whisper soundfile librosa``.

  python seslendir.py oku --referans referans.wav --tekrar 2 [--parca 0/2]     →  raw_voice/<satır>__<tekrar>.wav
  python seslendir.py sec                                                      →  voice/<satır>.wav, voice/kelimeler.json, voice/rapor.json

Ses gerçek bir kişinin sesi değildir: ``referans.wav``, modelin tarifle kurduğu bir sestir.
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import time
from pathlib import Path

B = Path(__file__).resolve().parent
sys.path.insert(0, str(B))
METIN: list = []  # --metin ile seçilen dosyadan gelir

SR = 48000
BIR = "sıfır bir iki üç dört beş altı yedi sekiz dokuz".split()
ON = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]


def sayi(n: int) -> str:
    """0–9999 arası tam sayının okunuşu."""
    if n < 10:
        return BIR[n]
    out = []
    if n >= 1000:
        out += ([] if n < 2000 else [BIR[n // 1000]]) + ["bin"]
        n %= 1000
    if n >= 100:
        out += ([] if n < 200 else [BIR[n // 100]]) + ["yüz"]
        n %= 100
    if n >= 10:
        out.append(ON[n // 10])
        n %= 10
    if n:
        out.append(BIR[n])
    return " ".join(out)


def duz(s: str) -> list[str]:
    """Karşılaştırma için yalın yazı: sayılar okunuşlarıyla, noktalama yok."""
    s = s.replace("I", "ı").replace("İ", "i").lower().replace("%", " yüzde ")
    s = re.sub(r"(\d+),(\d+)", lambda m: f"{sayi(int(m[1]))} virgül {sayi(int(m[2]))}", s)
    s = re.sub(r"(\d{1,4})'?", lambda m: sayi(int(m[1])) + " ", s)
    s = re.sub(r"[^a-zçğıöşüâîû ]", " ", s).replace("â", "a")
    return re.sub(r" +", " ", s).replace("virgül beş", "buçuk").replace("cemma", "gemma").split()


TEN = ["", "ten", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
ONE = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()


def number(n: int) -> str:
    """0–999 arası sayının İngilizce okunuşu."""
    if n < 20:
        return ONE[n]
    if n < 100:
        return TEN[n // 10] + (" " + ONE[n % 10] if n % 10 else "")
    return (ONE[n // 100] + " hundred" + (" and " + number(n % 100) if n % 100 else "")) if n < 1000 else str(n)


def duz_en(s: str) -> list[str]:
    s = s.lower().replace("%", " percent ").replace("ş", "sh").replace("ç", "ch").replace("-", " ")
    s = re.sub(r"(\d+)\.5\b", lambda m: f"{number(int(m[1]))} and a half", s)
    s = re.sub(r"(\d+)\.(\d+)", lambda m: f"{number(int(m[1]))} point {number(int(m[2]))}", s)
    s = re.sub(r"1/40(th)?", "one fortieth", s)
    s = re.sub(r"\d+", lambda m: number(int(m[0])) + " ", s)
    s = re.sub(r"[^a-z ]", "", s.replace("’", "").replace("'", ""))
    return re.sub(r" +", " ", s).replace("one hundred", "a hundred").replace("memorized", "memorised").split()


def hata(a: list[str], b: list[str]) -> float:
    """Harf hata oranı: a metindeki, b duyulan (boşluklar sayılmaz)."""
    x, y = "".join(a), "".join(b)
    D = list(range(len(y) + 1))
    for i, p in enumerate(x, 1):
        onceki, D[0] = D[0], i
        for j, q in enumerate(y, 1):
            onceki, D[j] = D[j], min(D[j] + 1, D[j - 1] + 1, onceki + (p != q))
    return D[-1] / max(1, len(x))


def oku(a) -> None:
    import random

    import numpy as np
    import soundfile as sf
    import torch
    from voxcpm import VoxCPM

    m = VoxCPM.from_pretrained(a.model, load_denoiser=False)
    ham = B / a.ham
    ham.mkdir(exist_ok=True)
    i, k = map(int, a.parca.split("/"))
    isler = [(ad, soylenen or yazi, t) for t in range(a.ilk, a.ilk + a.tekrar) for ad, yazi, soylenen, _ in METIN if not a.satir or ad in a.satir.split(",")][i::k][:: -1 if a.ters else 1]
    for ad, metin, t in isler:
        p = ham / f"{ad}__{t}.wav"
        if p.exists():
            continue
        s = 1000 * t + sum(map(ord, ad))
        random.seed(s), np.random.seed(s), torch.manual_seed(s), torch.cuda.manual_seed_all(s)
        b = time.time()
        # yalnız referans: tınıyı verir; referansın yazısı da verilirse model o okumayı sürdürür, ses satırdan satıra kaymaz
        ek = {"prompt_wav_path": a.referans, "prompt_text": a.referans_yazi} if a.referans_yazi else {}
        w = m.generate(text=metin, reference_wav_path=a.referans, cfg_value=a.cfg, inference_timesteps=a.adim, **ek)
        sf.write(p, w, m.tts_model.sample_rate)
        print(f"OKUNDU {p.name} {len(w) / m.tts_model.sample_rate:.1f} sn ses, {time.time() - b:.0f} sn üretim", flush=True)
    print("OKUMABITTI", a.parca, flush=True)


DUZ = [duz]  # seçilen dilin yalınlaştırıcısı


def hizala(metin: str, soylenen: str, duyulan: list[tuple[str, float, float]], sure: float) -> list[list]:
    """Metindeki her kelimenin başladığı ve bittiği an: duyulan kelimelerle eşlenir, eşleşmeyenler aradan paylaştırılır."""
    yazi, okunan = metin.split(), soylenen.split()
    if len(yazi) != len(okunan):
        raise SystemExit(f"kelime sayısı tutmuyor: {metin!r}")
    parca = [(i, w) for i, k in enumerate(okunan) for w in DUZ[0](k)]  # metin kelimesi → yalın parçalar
    duy = [(w, a, b) for k, a, b in duyulan for w in DUZ[0](k)]
    an: dict[int, list[float]] = {}
    for blok in difflib.SequenceMatcher(None, [w for _, w in parca], [w for w, _, _ in duy], autojunk=False).get_matching_blocks():
        for j in range(blok.size):
            i, (_, a, b) = parca[blok.a + j][0], duy[blok.b + j]
            an[i] = [min(a, an.get(i, [a])[0]), max(b, an.get(i, [b, b])[1])]
    out, n = [], len(yazi)
    for i in range(n):
        if i in an:
            out.append(an[i])
            continue
        o = max((j for j in an if j < i), default=None)
        s = min((j for j in an if j > i), default=None)
        t0, t1 = (an[o][1] if o is not None else 0.0), (an[s][0] if s is not None else sure)
        o, s = (-1 if o is None else o), (n if s is None else s)
        boy = [len(yazi[j]) + 1 for j in range(o + 1, s)]
        x = t0 + (t1 - t0) * sum(boy[: i - o - 1]) / sum(boy)
        out.append([x, x + (t1 - t0) * boy[i - o - 1] / sum(boy)])
    return [[w, round(a, 3), round(max(b, a + 0.05), 3)] for w, (a, b) in zip(yazi, out)]


def hizlandir(y, k: float):
    """Perdeyi değiştirmeden k kat hızlandırır (ffmpeg atempo)."""
    import subprocess

    import numpy as np
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={k:.4f}", "-f", "f32le", "-"], input=np.asarray(y, "<f4").tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, "<f4").copy()


def yerler(p: str) -> dict[str, float]:
    """Başka dildeki okuyuşta her satırın sığması gereken süre: Türkçe satırın başından bir sonrakinin başına kadar (zaman.json)."""
    S = list(json.loads(Path(p).read_text(encoding="utf-8"))["satir"].items())
    return {k: round((S[i + 1][1]["bas"] if i + 1 < len(S) else v["bit"] + 3) - v["bas"] - 0.28, 3) for i, (k, v) in enumerate(S)}


def sik(a) -> None:
    """Seçilmiş bir satırı kısaltır: önce cümle içindeki duraklar yarıya iner, kalan fark hızla kapanır. Kelimelerin anları da birlikte kayar."""
    import numpy as np
    import soundfile as sf
    K, R = (json.loads((B / a.cikti / f"{f}.json").read_text(encoding="utf-8")) for f in ("kelimeler", "rapor"))
    if "sik" in R[a.satir]:
        raise SystemExit(f"{a.satir} zaten kısaltılmış; önce sec ile yeniden seçilmeli")
    y = sf.read(B / a.cikti / f"{a.satir}.wav", dtype="float32")[0]
    n = SR // 100
    sessiz = np.array([np.sqrt(np.mean(y[i : i + n] ** 2)) < 10 ** (-44 / 20) for i in range(0, len(y) - n, n)])
    sinir = np.flatnonzero(np.diff(np.r_[False, sessiz, False].astype(int))).reshape(-1, 2) / 100
    son = K[a.satir][-1][2]
    kes = [((b + c) / 2 - q / 2, (b + c) / 2 + q / 2) for b, c in sinir if b > 0 and c < son and (q := c - b - max(0.14, (c - b) / 2)) > 0.03]  # durağın ortasından atılan bölüm
    parca, t, m = [], 0.0, int(0.006 * SR)
    for b, c in [*kes, (len(y) / SR, 0)]:
        x = y[round(t * SR) : round(b * SR)].copy()
        if t:
            x[:m] *= np.linspace(0, 1, m)
        if c:
            x[-m:] *= np.linspace(1, 0, m)
        parca.append(x)
        t = c
    kay = lambda z: z - sum(min(z, c) - b for b, c in kes if z > b)  # noqa: E731
    hiz = max(1.0, kay(son) / a.sure)
    z = hizlandir(np.concatenate(parca), hiz) if hiz > 1 else np.concatenate(parca)
    sf.write(B / a.cikti / f"{a.satir}.wav", z, SR, subtype="PCM_16")
    K[a.satir] = [[w, round(kay(b) / hiz, 3), round(kay(c) / hiz, 3)] for w, b, c in K[a.satir]]
    R[a.satir] |= {"sure": round(len(z) / SR, 2), "hiz": round(R[a.satir]["hiz"] * hiz, 3), "sik": round(sum(c - b for b, c in kes), 2)}
    (B / a.cikti / "kelimeler.json").write_text(json.dumps(K, ensure_ascii=False), encoding="utf-8")
    (B / a.cikti / "rapor.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{a.satir}: {len(y) / SR:.2f} → {len(z) / SR:.2f} sn; duraklardan {R[a.satir]['sik']} sn, hız {hiz:.3f}; son kelime {K[a.satir][-1][2]:.2f} saniyede bitiyor")


def sec(a) -> None:
    import librosa
    import numpy as np
    import soundfile as sf
    import torch
    from faster_whisper import WhisperModel

    DUZ[0] = duz = duz_en if a.dil == "en" else globals()["duz"]
    ipucu = "Neshter, chabem, chabemler, chabemlar, Gemma four, Hungarian." if a.dil == "en" else "Neşter, çabem, çabemler, çabemlar, Gemma dört, Macarca, Fince."
    w = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
    mos = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True).cuda()
    (B / a.cikti).mkdir(exist_ok=True)
    eski = json.loads((B / a.cikti / "ham_rapor.json").read_text(encoding="utf-8")) if (B / a.cikti / "ham_rapor.json").is_file() else {}
    rapor, kelime, yer = {}, {}, yerler(a.yer) if a.yer else {}
    for ad, yazi, soylenen, _ in METIN:
        aday = []
        for p in sorted((B / a.ham).glob(f"{ad}__*.wav")):
            y, sr = sf.read(p, dtype="float32")
            y = y if y.ndim == 1 else y.mean(1)
            if p.name not in eski:
                y16 = librosa.resample(y, orig_sr=sr, target_sr=16000)
                S, _ = w.transcribe(y16, language=a.dil, beam_size=5, word_timestamps=True, condition_on_previous_text=False, initial_prompt=ipucu)
                D = [(k.word.strip(), k.start, k.end) for s in S for k in s.words]
                with torch.no_grad():
                    puan = float(mos(torch.from_numpy(y16)[None].cuda(), 16000))
                f0 = librosa.yin(y16, fmin=70, fmax=420, sr=16000)
                g = librosa.feature.rms(y=y16)[0]
                f0 = f0[: len(g)][g[: len(f0)] > 0.02]
                eski[p.name] = {"duyulan": " ".join(k for k, _, _ in D), "kelime": D, "hata": round(hata(duz(soylenen or yazi), duz(" ".join(k for k, _, _ in D))), 4), "mos": round(puan, 2), "f0": round(float(np.median(f0))) if len(f0) else 0, "sure": round(len(y) / sr, 2)}
                (B / a.cikti / "ham_rapor.json").write_text(json.dumps(eski, ensure_ascii=False, indent=1), encoding="utf-8")
            aday.append((p, y, sr, eski[p.name]))
        if not aday:
            print("YOK", ad)
            continue
        orta = float(np.median([x["f0"] for x in eski.values() if x["f0"]]))
        # sadakat önce gelir; sonra doğallık; sesin perdesi filmin genelinden uzaklaşmasın; çok hızlı ya da çok yavaş okuyuş elenir
        hece = sum(c in "aeıioöuüâ" for c in " ".join(duz(soylenen or yazi))) * (0.8 if a.dil == "en" else 1.0)
        not_ = lambda r: -22 * r["hata"] + r["mos"] - 1.6 * abs(np.log2(max(r["f0"], 60) / orta)) * 2 - 0.9 * abs(np.log(max(hece / r["sure"], 1) / 5.0)) - 9 * max(0, (r["sure"] - 0.25) / yer.get(ad, 1e9) - 1)  # noqa: E731
        p, y, sr, r = max(aday, key=lambda x: not_(x[3]))
        # baştaki ve sondaki sessizlik kısaltılır, düzey eşitlenir
        e = librosa.feature.rms(y=y, frame_length=2048, hop_length=480)[0]
        d = np.where(e > max(0.004, e.max() * 0.018))[0]
        i0, i1 = max(0, d[0] * 480 - int(0.05 * sr)), min(len(y), d[-1] * 480 + int(0.22 * sr))
        z = y[i0:i1].copy()
        n = int(0.012 * sr)
        z[:n] *= np.linspace(0, 1, n)
        z[-6 * n :] *= np.linspace(1, 0, 6 * n)
        if sr != SR:
            z = librosa.resample(z, orig_sr=sr, target_sr=SR)
        hiz = max(1.0, len(z) / SR / yer.get(ad, 1e9))
        if hiz > 1:
            z = hizlandir(z, hiz)
        guc = np.sqrt((z[np.abs(z) > 0.01] ** 2).mean())
        z = z * min(10 ** (-21 / 20) / guc, 0.95 / np.abs(z).max())
        sf.write(B / a.cikti / f"{ad}.wav", z, SR, subtype="PCM_16")
        kelime[ad] = hizala(yazi, soylenen or yazi, [(k, max(0, s - i0 / sr) / hiz, max(0, t - i0 / sr) / hiz) for k, s, t in r["kelime"]], len(z) / SR)
        rapor[ad] = {"secilen": p.name, "not": round(float(not_(r)), 2), "sure": round(len(z) / SR, 2), "hiz": round(hiz, 3)} | {k: r[k] for k in ("hata", "mos", "f0", "duyulan")}
        print(f"SECILDI {p.name:12s} hata {r['hata']:.3f} doğallık {r['mos']:.2f} perde {r['f0']}{f' HIZ {hiz:.3f}' if hiz > 1 else ''} | {r['duyulan'][:110]}", flush=True)
    (B / a.cikti / "kelimeler.json").write_text(json.dumps(kelime, ensure_ascii=False), encoding="utf-8")
    (B / a.cikti / "rapor.json").write_text(json.dumps(rapor, ensure_ascii=False, indent=1), encoding="utf-8")
    R = list(rapor.values())
    print(f"SECIMBITTI {len(R)} satır, toplam {sum(r['sure'] for r in R) / 60:.2f} dk, ortalama hata {np.mean([r['hata'] for r in R]):.4f}, en kötü {max(R, key=lambda r: r['hata'])['secilen']}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    alt = p.add_subparsers(dest="is_", required=True)
    o = alt.add_parser("oku")
    o.add_argument("--model", default="openbmb/VoxCPM2")
    o.add_argument("--referans", required=True)
    o.add_argument("--referans-yazi", default="", help="referans kaydında söylenen metin; verilirse ses daha sıkı sabitlenir")
    o.add_argument("--tekrar", type=int, default=2)
    o.add_argument("--ilk", type=int, default=1, help="ilk tekrarın numarası (yeniden okutmak için)")
    o.add_argument("--satir", default="", help="yalnız bu satırlar: e4,i7")
    o.add_argument("--parca", default="0/1")
    o.add_argument("--ters", action="store_true", help="sondan başa: ikinci süreç, ilkiyle ortada buluşur")
    o.add_argument("--cfg", type=float, default=2.0)
    o.add_argument("--adim", type=int, default=16)
    s = alt.add_parser("sec")
    q = alt.add_parser("sik")
    q.add_argument("--satir", required=True)
    q.add_argument("--sure", type=float, required=True, help="son kelimenin bitmesi gereken an (saniye, satırın başından)")
    for x in (o, s, q):
        x.add_argument("--metin", default="metin", help="metin dosyası: metin, metin_en")
        x.add_argument("--ham", default="raw_voice", help="ham okumaların klasörü")
        x.add_argument("--cikti", default="voice", help="seçilen satırların klasörü")
        x.add_argument("--dil", default="tr", choices=("tr", "en"))
    s.add_argument("--yer", default="", help="zaman.json: satırlar Türkçe filmdeki yerlerine sığdırılır")
    a = p.parse_args()
    METIN[:] = __import__(a.metin).METIN
    {"oku": oku, "sec": sec, "sik": sik}[a.is_](a)
