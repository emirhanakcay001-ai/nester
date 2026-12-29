"""Model boyu: tablolarda yayımlanan parametre sayısı mı yazıyor; bilinmeyen modelde kayıttaki sayı mı dönüyor?"""
import json
import struct
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
from model_boyu import PUBLISHED, published  # noqa: E402


def test_the_duplicated_output_matrix_is_not_counted():
    assert published("gpt2", 163_037_184) == 124_439_808 == published("gpt2", 124_439_808)  # 16 bitlik ve 32 bitlik oturum aynı boyu gösterir
    assert published("bilinmeyen", 42.0) == 42 and published("bilinmeyen") == 0


@pytest.mark.parametrize("name", sorted(PUBLISHED))
def test_sizes_match_the_weight_files_when_they_are_here(name):
    folders = [p.parent for p in (ROOT / "modeller").glob(f"*/{name}/*.safetensors")]
    if not folders:
        pytest.skip("model arşivi bu bilgisayarda yok")
    shapes = {}
    for f in folders[0].glob("*.safetensors"):
        with f.open("rb") as fh:
            shapes |= {k: v["shape"] for k, v in json.loads(fh.read(struct.unpack("<Q", fh.read(8))[0])).items() if k != "__metadata__"}
    tied = "lm_head.weight" in shapes and json.loads((folders[0] / "config.json").read_text()).get("tie_word_embeddings", "gpt2" in name.lower() or name == "mGPT")
    total = 0
    for k, s in shapes.items():
        if not k.endswith((".attn.bias", ".attn.masked_bias", "rotary_emb.inv_freq")) and not (tied and k == "lm_head.weight"):
            n = 1
            for x in s:
                n *= x
            total += n
    assert total == PUBLISHED[name]
