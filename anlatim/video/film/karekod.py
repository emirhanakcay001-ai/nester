"""Kapanıştaki karekodu üretir: ``film/karekod.json``. Yalnız bağlantı değişirse çalıştırılır (qrcode paketi ister).

  python anlatim/video/film/karekod.py
"""
import json
from pathlib import Path

import qrcode

ADRES = "https://huggingface.co/spaces/emirhanakcay/nester"

if __name__ == "__main__":
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0)
    q.add_data(ADRES)
    q.make(fit=True)
    kare = ["".join("1" if v else "0" for v in r) for r in q.get_matrix()]
    Path(__file__).with_name("karekod.json").write_text(json.dumps({"adres": ADRES, "kare": kare}, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"{len(kare)}×{len(kare)} kare yazıldı")
