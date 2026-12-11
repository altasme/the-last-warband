"""Additive item extraction: every new item is painted ONTO the bare A0 base body
(t5_bald) in the same pose, one item per image. The item layer = the pixels that
changed, so it lands on the same anchors as every other layer.
usage: python extract_additive.py <base_t5.png> <out_dir> <art_id>=<image>[:kind] ...
kind: armor (below the chin), helmet (head area), weapon (anywhere), any (default)
The base is fitted to the rig exactly as extract_chain.py fits t5."""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rembg import remove, new_session
import extract_chain_lib as X

base_p, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
X.HIRES_DIR = os.environ.get("HIRES_DIR")   # optional 4x copies
sess = new_session("isnet-general-use")
load = lambda p: np.asarray(remove(Image.open(p).convert("RGBA"), session=sess)).astype(np.float32)
base = load(base_p)
fit, info = X.make_fit(base)
fb = fit(base); geo = X.head_geometry(fb)
H, W = fb.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
FISTS = [(65, 137), (151, 113)]   # rig v1 grips (CR-ART-03)
for spec in sys.argv[3:]:
    aid, rest = spec.split("=", 1)
    path, kind = (rest.split(":") + ["any"])[:2]
    item, arg = X.align(load(path), base)
    fi = fit(item); m = X.changed(fi, fb)
    if kind == "armor": m &= yy > geo["neck_y"] - 6 * X.K
    if kind == "helmet": m &= (yy < geo["neck_y"] + 6 * X.K) & X.changed(fi, fb)
    m = X.solid(m)
    if kind in ("weapon", "helmet"):   # one solid piece: keep the largest part
        lab, n = X.ndi.label(m)
        if n: m = lab == (1 + int(np.argmax(X.ndi.sum(m, lab, range(1, n + 1)))))
    if kind == "armor":                # close gaps where cloth/leather matches the skin underneath
        m = X.ndi.binary_fill_holes(X.ndi.binary_closing(m, iterations=10)) & (fi[..., 3] > 40)
        # armor never carries the bare fists: drop the grip areas unless strongly changed (e.g. gloves)
        fists = np.zeros_like(m)
        for gx, gy in FISTS: fists |= (xx - gx * X.K) ** 2 + (yy - gy * X.K) ** 2 <= (9 * X.K) ** 2
        m = X.solid(m & (~fists | X.changed(fi, fb, thr=110)))
    X.save(fi, m, f"{OUT}/{aid}.png")
    if kind == "armor": X.tint_mask(f"{OUT}/{aid}.png", f"{OUT}/{aid}_mask.png")
    ys, xs = np.where(m)
    print(f"{aid}: offset {arg[0]},{arg[1]} scale {arg[2]}; layer bbox x {xs.min()/X.K:.0f}-{xs.max()/X.K:.0f}, y {ys.min()/X.K:.0f}-{ys.max()/X.K:.0f}")
