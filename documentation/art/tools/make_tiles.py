"""Painted hex tiles (handoff §6.1/6.2) from one square top-down painted texture per terrain.
usage: python make_tiles.py <out_dir> <terrain>=<texture.png> ...
- makes the texture wrap seamlessly (half-shift cross-fade), so any crop tiles with any other
- squashes it to the hex's view (104/160), at a scale where grass/leaf detail suits the 192x256 figures
- cuts 4 variants per terrain: tile_<terrain>_01..04 (176x120, full bleed; the engine clips the hex)
- builds skirt_<terrain>_01 (176x32): darker soil side with a lip of the terrain on top
A spec "skirt:<name>=<side texture>" builds only skirt_<name>_01 from a side-on cliff/rock texture."""
import os, sys
import numpy as np
from PIL import Image, ImageFilter

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SCALE = 3.0                      # source px per output px
SQUASH = 104 / 160               # hex top-face foreshortening
TW, TH = 176, 120

def seamless(a):
    h, w = a.shape[:2]
    sh = np.roll(np.roll(a, h // 2, 0), w // 2, 1)
    y = np.abs(np.linspace(-1, 1, h))[:, None]; x = np.abs(np.linspace(-1, 1, w))[None, :]
    wgt = np.clip(np.maximum(x, y) * 1.6 - 0.6, 0, 1)[..., None]   # 1 near the edges -> use shifted copy
    return a * (1 - wgt) + sh * wgt

def crop_wrap(a, x, y, w, h):
    return np.roll(np.roll(a, -y, 0), -x, 1)[:h, :w]

def to_im(a): return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

for spec in sys.argv[2:]:
    name, path = spec.split("=", 1)
    if name.startswith("skirt:"):          # side-on texture -> skirt only, no desaturation or lip
        name = name[6:]; src = seamless(np.asarray(Image.open(path).convert("RGB")).astype(np.float32))
        H_, W_ = src.shape[:2]; side = np.asarray(to_im(src[:int(W_ * 32 / TW)]).resize((TW, 32), Image.LANCZOS)).astype(np.float32)
        side *= np.linspace(0.95, 0.6, 32)[:, None, None]
        to_im(side).convert("RGBA").save(f"{OUT}/skirt_{name}_01.png"); print(name, "skirt ok"); continue
    src = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    src = seamless(src); H, W = src.shape[:2]
    cw = int(TW * SCALE)
    ch = int(TH * SCALE / SQUASH)
    for i, (fx, fy) in enumerate([(0.0, 0.0), (0.5, 0.1), (0.2, 0.55), (0.7, 0.6)], 1):
        c = crop_wrap(src, int(fx * W), int(fy * H), cw, ch)
        t = to_im(c).resize((TW, TH), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 40, 2))
        t.convert("RGBA").save(f"{OUT}/tile_{name}_{i:02d}.png")
    # skirt: side of the raised hex = darker, slightly redder soil, darkening downwards, with a lip
    soil = to_im(crop_wrap(src, W // 3, H // 3, int(TW * SCALE), int(32 * SCALE))).resize((TW, 32), Image.LANCZOS)
    s = np.asarray(soil).astype(np.float32)
    lum = s.mean(2, keepdims=True)
    side = (lum * 0.55 + s * 0.45) * np.array([0.62, 0.52, 0.42])         # desaturate toward earth brown
    side *= np.linspace(1.0, 0.55, 32)[:, None, None]                     # darker toward the bottom
    lip = np.asarray(to_im(crop_wrap(src, 0, 0, int(TW * SCALE), int(6 * SCALE))).resize((TW, 6), Image.LANCZOS)).astype(np.float32) * 0.8
    side[:6] = lip * np.linspace(1, 0.6, 6)[:, None, None] + side[:6] * np.linspace(0, 0.4, 6)[:, None, None]
    sk = to_im(side).convert("RGBA"); sk.save(f"{OUT}/skirt_{name}_01.png")
    print(name, "ok")
