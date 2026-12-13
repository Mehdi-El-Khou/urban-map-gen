# -*- coding: utf-8 -*-
"""Prepare maps_prepared_256 + install pix2pix_edge model + smoke helpers."""
from __future__ import annotations

import hashlib
import json
import random
import shutil
from collections import Counter
from pathlib import Path

from PIL import Image

ROOT = Path(r"c:\Users\mehdi\OneDrive\Desktop\urban gen")
REPO = ROOT / "pytorch-CycleGAN-and-pix2pix"
RAW = REPO / "datasets" / "maps"
PREP = REPO / "datasets" / "maps_prepared_256"
DRIVE_MIRROR = ROOT / "runs_local"

IMG_SIZE = 256
VAL_RATIO = 0.1
SEED = 42


def split_pair(path: Path):
    img = Image.open(path).convert("RGB")
    w, h = img.size
    mid = w // 2
    return img.crop((0, 0, mid, h)), img.crop((mid, 0, w, h))


def side_score(img_pil: Image.Image) -> float:
    import numpy as np

    arr = np.asarray(img_pil.resize((128, 128))).astype("float32")
    gray = arr.mean(axis=2)
    return float(gray.var() + 0.5 * arr.std(axis=2).mean())


def make_ab(aerial, road_map, size=256):
    aerial = aerial.resize((size, size), Image.BICUBIC)
    road_map = road_map.resize((size, size), Image.BICUBIC)
    out = Image.new("RGB", (size * 2, size))
    out.paste(aerial, (0, 0))
    out.paste(road_map, (size, 0))
    return out


def prepare_dataset():
    train_files = sorted(list(RAW.joinpath("train").glob("*.jpg")) + list(RAW.joinpath("train").glob("*.png")))
    val_files = sorted(list(RAW.joinpath("val").glob("*.jpg")) + list(RAW.joinpath("val").glob("*.png")))
    assert train_files and val_files, f"Raw maps missing under {RAW}"

    random.seed(SEED)
    votes = []
    for f in random.sample(train_files, min(40, len(train_files))):
        L, R = split_pair(f)
        votes.append("left_is_aerial" if side_score(L) > side_score(R) else "right_is_aerial")
    c = Counter(votes)
    aerial_on_left = c.get("left_is_aerial", 0) >= c.get("right_is_aerial", 0)
    print("votes", dict(c), "aerial_on_left", aerial_on_left)

    train_shuffled = train_files.copy()
    random.shuffle(train_shuffled)
    n_val = max(1, int(len(train_shuffled) * VAL_RATIO))
    splits = {
        "train": train_shuffled[n_val:],
        "val": train_shuffled[:n_val],
        "test": val_files,
    }

    if PREP.exists():
        shutil.rmtree(PREP)
    for split_name, files in splits.items():
        out_dir = PREP / split_name
        out_dir.mkdir(parents=True, exist_ok=True)
        for f in files:
            left, right = split_pair(f)
            aerial, road = (left, right) if aerial_on_left else (right, left)
            make_ab(aerial, road, IMG_SIZE).save(out_dir / f"{f.stem}.jpg", quality=95)
        print(split_name, len(files), "->", out_dir)

    manifest = {
        "aerial_on_left_source": aerial_on_left,
        "img_size": IMG_SIZE,
        "val_ratio": VAL_RATIO,
        "seed": SEED,
        "counts": {k: len(v) for k, v in splits.items()},
    }
    (PREP / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print("Prepared", PREP)


EDGE_MODEL = r'''
import torch
import torch.nn.functional as F
from .pix2pix_model import Pix2PixModel


def sobel_edges(x):
    if x.shape[1] > 1:
        gray = x.mean(dim=1, keepdim=True)
    else:
        gray = x
    kx = torch.tensor([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=x.dtype, device=x.device).view(1, 1, 3, 3)
    ky = torch.tensor([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=x.dtype, device=x.device).view(1, 1, 3, 3)
    gx = F.conv2d(gray, kx, padding=1)
    gy = F.conv2d(gray, ky, padding=1)
    return torch.sqrt(gx * gx + gy * gy + 1e-6)


class Pix2PixEdgeModel(Pix2PixModel):
    @staticmethod
    def modify_commandline_options(parser, is_train=True):
        parser = Pix2PixModel.modify_commandline_options(parser, is_train)
        if is_train:
            parser.add_argument('--lambda_edge', type=float, default=10.0, help='weight for edge loss')
        return parser

    def __init__(self, opt):
        Pix2PixModel.__init__(self, opt)
        if self.isTrain:
            if 'G_edge' not in self.loss_names:
                self.loss_names.append('G_edge')
            self.lambda_edge = getattr(opt, 'lambda_edge', 10.0)

    def backward_G(self):
        fake_AB = torch.cat((self.real_A, self.fake_B), 1)
        pred_fake = self.netD(fake_AB)
        self.loss_G_GAN = self.criterionGAN(pred_fake, True)
        self.loss_G_L1 = self.criterionL1(self.fake_B, self.real_B) * self.opt.lambda_L1
        edge_fake = sobel_edges(self.fake_B)
        edge_real = sobel_edges(self.real_B)
        self.loss_G_edge = self.criterionL1(edge_fake, edge_real) * self.lambda_edge
        self.loss_G = self.loss_G_GAN + self.loss_G_L1 + self.loss_G_edge
        self.loss_G.backward()
'''


def install_edge_model():
    dst = REPO / "models" / "pix2pix_edge_model.py"
    dst.write_text(EDGE_MODEL, encoding="utf-8")
    print("Installed", dst)


if __name__ == "__main__":
    prepare_dataset()
    install_edge_model()
    DRIVE_MIRROR.mkdir(parents=True, exist_ok=True)
    print("OK")
