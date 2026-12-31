"""Ön kayıt sayfasının dokusu: metin ``preregistration/on_kayit.md`` dosyasından okunur → kagit.png"""
import re
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

B = Path(__file__).resolve().parent
KOK = B.parents[2]


def main() -> None:
    W, H = 2160, 3024
    rs = np.random.default_rng(1)
    dok = np.clip(238 + rs.normal(size=(H // 4, W // 4)) * 3.2, 0, 255).astype(np.uint8)
    d = np.array(Image.fromarray(dok).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.5)), np.float32)
    im = Image.fromarray(np.stack([d * 1.0, d * 0.975, d * 0.91], -1).clip(0, 255).astype(np.uint8))
    c = ImageDraw.Draw(im)
    f = lambda ad, b: ImageFont.truetype(str(B.parent / f"film/fonts/{ad}.ttf"), b)  # noqa: E731
    k, x, y = (34, 38, 58), 190, 200
    c.text((x, y), "ÖN KAYIT", font=f("Manrope-ExtraBold", 118), fill=k)
    c.text((x, y + 160), "Bir dil modelinde tek biçimlik düzeltme nereye yayılır?", font=f("Manrope-SemiBold", 50), fill=(90, 94, 118))
    c.line((x, y + 268, W - x, y + 268), fill=k, width=5)
    s = (KOK / "preregistration/on_kayit.md").read_text(encoding="utf-8")
    y += 330
    for i, ad in re.findall(r"^- \*\*(D\d+)\. (.+?)\*\*", s, re.M)[:9]:
        ad = re.sub(r"\s*\((?:birincil|ikincil)[^)]*\)", "", ad).rstrip(".")
        c.text((x, y), i, font=f("Manrope-ExtraBold", 50), fill=(150, 40, 30))
        satir, kel = "", ad.split()
        for w in kel:
            if c.textlength(satir + w, font=f("Manrope-Regular", 48)) > W - 2 * x - 130:
                c.text((x + 130, y), satir, font=f("Manrope-Regular", 48), fill=k)
                y, satir = y + 64, ""
            satir += w + " "
        c.text((x + 130, y), satir, font=f("Manrope-Regular", 48), fill=k)
        y += 104
    y += 24
    c.line((x, y, W - x, y), fill=(170, 170, 180), width=3)
    m = f("JetBrainsMono-Medium", 34)
    kk = (KOK / "preregistration/kilit_kaydi.md").read_text(encoding="utf-8")
    oz = re.findall(r"^\| `([^`]+)` \| [^|]+ \| `(\w{16})` \|", kk, re.M)
    for j, (ad, h) in enumerate(oz[:14]):
        c.text((x, y + 34 + j * 50), f"{h}  {ad}", font=m, fill=(96, 100, 124))
    im.save(B / "kagit.png")
    print("yazıldı:", B / "kagit.png", len(oz))


if __name__ == "__main__":
    main()
