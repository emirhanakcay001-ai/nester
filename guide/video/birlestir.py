"""Karelerden ve sesten filmi kurar: MP4, altyazı dosyası ve kapak resmi.

  python guide/video/birlestir.py                    →  nester_film.mp4, nester_film.srt, nester_kapak.jpg
  python guide/video/birlestir.py --altyazi          →  yalnız altyazı
  python guide/video/birlestir.py --dil en           →  İngilizce sürüm: nester_film_en.mp4, .srt, nester_kapak_en.jpg

ffmpeg gerekir: PATH'te yoksa ``pip install imageio-ffmpeg`` yeter.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

B = Path(__file__).resolve().parent
DIL = sys.argv[sys.argv.index("--dil") + 1] if "--dil" in sys.argv else ""
EK = f"_{DIL}" if DIL else ""
AD = f"nester_film{EK}"
BASLIK = {"": "NEŞTER: Kesmeden önce gör.", "en": "NEŞTER: See it before you cut."}[DIL]
ISO = {"": "tur", "en": "eng"}[DIL]


def ffmpeg() -> str:
    if shutil.which("ffmpeg"):
        return "ffmpeg"
    import imageio_ffmpeg

    return imageio_ffmpeg.get_ffmpeg_exe()


def parcala(kelime: list[list], en: int = 84) -> list[list[list]]:
    """Uzun satırı, okunabilir altyazı parçalarına böler: önce noktalama, sonra uzunluk."""
    out, k = [], []
    for i, w in enumerate(kelime):
        k.append(w)
        boy = len(" ".join(x[0] for x in k))
        kalan = len(" ".join(x[0] for x in kelime[i + 1 :]))
        if kalan and ((boy >= 30 and w[0][-1] in ".?!:;…" and kalan > 10) or (boy >= 48 and w[0][-1] == "," and kalan > 14) or boy + len(kelime[i + 1][0]) + 1 > en):
            out.append(k)
            k = []
    return [*out, k] if k else out


def iki_satir(s: str, en: int = 42) -> str:
    if len(s) <= en:
        return s
    ks, iyi = s.split(), None
    for i in range(1, len(ks)):
        a, b = " ".join(ks[:i]), " ".join(ks[i:])
        puan = abs(len(a) - len(b)) + 40 * (max(len(a), len(b)) > en) - 14 * (a[-1] in ",.;:?!…")
        if iyi is None or puan < iyi[0]:
            iyi = (puan, f"{a}\n{b}")
    return iyi[1]


def altyazi(Z: dict) -> str:
    def an(t: float) -> str:
        ms = round(t * 1000)
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    P = [p for s in Z["satir"].values() for p in parcala(s["kelime"])]
    out = []
    for i, p in enumerate(P):
        bas, bit = p[0][1] - 0.05, p[-1][2] + 0.35
        if i + 1 < len(P):
            bit = min(bit, P[i + 1][0][1] - 0.07)
        out.append(f"{i + 1}\n{an(max(0, bas))} --> {an(bit)}\n{iki_satir(' '.join(w for w, _, _ in p))}\n")
    return "\n".join(out)


def main() -> None:
    Z = json.loads((B / f"zaman{EK}.json").read_text(encoding="utf-8"))
    srt = B / f"{AD}.srt"
    srt.write_text(altyazi(Z), encoding="utf-8")
    if "--altyazi" in sys.argv:
        print(f"yazıldı: {srt.name}")
        return
    n, K = round(Z["sure"] * Z["kare"]), B / f"renders/2d{EK}"
    eksik = [i for i in range(n) if not (K / f"{i:05d}.jpg").is_file()]
    if eksik:
        raise SystemExit(f"{len(eksik)} kare eksik (ilki {eksik[0]}): node film/cizim.mjs{' --dil ' + DIL if DIL else ''}")
    renk = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
    k = [ffmpeg(), "-y", "-hide_banner", "-loglevel", "error", "-framerate", str(Z["kare"]), "-i", str(K / "%05d.jpg"), "-i", str(B / f"renders/karisim{EK}.wav"), "-i", str(srt), "-map", "0:v", "-map", "1:a", "-map", "2:s",
         "-vf", "scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=lanczos,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-profile:v", "high", "-tune", "animation", *renk,
         "-c:a", "aac", "-b:a", "320k", "-c:s", "mov_text", "-metadata:s:s:0", f"language={ISO}", "-metadata:s:a:0", f"language={ISO}", "-metadata", f"title={BASLIK}", "-metadata", "artist=Emirhan Akçay", "-frames:v", str(n), "-movflags", "+faststart", str(B / f"{AD}.mp4")]
    subprocess.run(k, check=True)
    acilis = next(k for k in Z["kesit"] if k["ad"] == "acilis")
    shutil.copy(K / f"{round((acilis['bit'] - 0.5) * Z['kare']):05d}.jpg", B / f"nester_kapak{EK}.jpg")  # başlık ve üç etiket yerinde, geçiş henüz başlamadı
    print(f"yazıldı: {AD}.mp4 ({(B / f'{AD}.mp4').stat().st_size / 1e6:.0f} MB), {srt.name}, nester_kapak{EK}.jpg")


if __name__ == "__main__":
    main()
