"""Final clean cut for rig layers, from the 4x (768x1024) extractions (HIRES_DIR).
For each layer:
  1. one solid shape: alpha > 40, small gaps closed, pinholes (< HOLE px) filled, specks
     (< SPECK px) dropped, outline smoothed;
  2. alpha: fully opaque inside, a thin soft edge only at the outline;
  3. edge colour extended outward from solid pixels, so no green or dark fringe can bleed in;
     green despill on what is left;
  4. premultiplied downscale to 192x256; faint (< 12) alpha dropped.
Helmets listed with --helmet are first trimmed below the brim (clean_helmet rules, at 4x).
Hair and beard layers lose bright skin-tone pixels first.
usage: python finalize_layers.py <hires_dir> <out_dir> [--helmet name ...] [name ...]
(no names: every layer in hires_dir)"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

K = 4; HOLE = 400; SPECK = 500
def helmet_trim(a):
    alpha = a[..., 3] > 40
    brim = int(np.argmax(alpha.sum(1)))
    hsv = np.asarray(Image.fromarray(a[..., :3].astype(np.uint8)).convert("HSV")).astype(np.float32) / 255
    steel = alpha & (hsv[..., 1] < 0.22) & (hsv[..., 2] > 0.30)
    ends = np.array([(np.nonzero(steel[: brim + 14 * K, x])[0].max() + 1) if steel[: brim + 14 * K, x].any() else brim + 1
                     for x in range(a.shape[1])])
    ends = ndi.median_filter(ends, size=9 * K, mode="nearest")
    hue = hsv[..., 0] * 360
    warm = alpha & ((hue <= 34) | (hue >= 345)) & (hsv[..., 1] >= 0.28)
    rows = np.arange(a.shape[0])[:, None]
    cut = (rows >= ends[None, :]) | (warm & (rows >= brim - K))
    a = a.copy(); a[cut, 3] = 0
    return a

def strip_skin(a):
    """Hair and beard layers: drop bright skin-tone pixels (forehead/cheek painted between strands)."""
    hsv = np.asarray(Image.fromarray(a[..., :3].astype(np.uint8)).convert("HSV")).astype(np.float32) / 255
    h, s, v = hsv[..., 0] * 360, hsv[..., 1], hsv[..., 2]
    skin = (a[..., 3] > 0) & (h >= 8) & (h <= 40) & (s >= 0.25) & (v >= 0.42)
    a = a.copy(); a[skin, 3] = 0
    return a

def clean(a):
    m = a[..., 3] > 40
    m = ndi.binary_closing(m, iterations=2)
    holes = ndi.binary_fill_holes(m) & ~m
    lab, n = ndi.label(holes)
    if n:
        sizes = ndi.sum(holes, lab, range(1, n + 1))
        m |= np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s < HOLE])
    lab, n = ndi.label(m)
    if n:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s >= SPECK])
    m = ndi.binary_opening(m, iterations=1)
    soft = ndi.gaussian_filter(m.astype(np.float32), 1.1)            # ~1/4 px soft edge at game size
    inside = ndi.binary_erosion(m, iterations=2)
    alpha = np.where(inside, 1.0, np.where(m, np.maximum(soft, 0.5), np.clip(soft * 2 - 1, 0, 1) * 0))
    # colour: take every pixel's colour from the nearest solid (alpha > 200, inside m) pixel near the edge
    solid = m & (a[..., 3] > 200)
    if solid.any():
        idx = ndi.distance_transform_edt(~solid, return_distances=False, return_indices=True)
        rgb = a[..., :3][idx[0], idx[1]]
    else:
        rgb = a[..., :3]
    rgb[..., 1] = np.minimum(rgb[..., 1], np.maximum(rgb[..., 0], rgb[..., 2]) + 6)
    return rgb, alpha

def downscale(rgb, alpha):
    pre = np.dstack([rgb * alpha[..., None], alpha * 255]).astype(np.float32)
    chans = [np.asarray(Image.fromarray(pre[..., c]).resize((192, 256), Image.LANCZOS)) for c in range(4)]
    A = np.clip(chans[3], 0, 255); safe = np.maximum(A / 255, 1e-6)
    RGB = np.dstack([np.clip(chans[c] / safe, 0, 255) for c in range(3)])
    A = np.where(A < 12, 0, A)
    RGB[..., 1] = np.minimum(RGB[..., 1], np.maximum(RGB[..., 0], RGB[..., 2]) + 6)   # despill again
    return np.dstack([RGB, A]).astype(np.uint8)

if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    args = sys.argv[3:]; helmets = set(); names = []
    i = 0
    while i < len(args):
        if args[i] == "--helmet": helmets.add(args[i + 1]); i += 2
        else: names.append(args[i]); i += 1
    names = names or sorted(f[:-4] for f in os.listdir(src) if f.endswith(".png") and not f.startswith("_"))
    for n in names:
        a = np.asarray(Image.open(os.path.join(src, n + ".png")).convert("RGBA")).astype(np.float32)
        if n in helmets: a = helmet_trim(a)
        if n.startswith(("hair_", "beard_")): a = strip_skin(a)
        rgb, alpha = clean(a)
        Image.fromarray(downscale(rgb, alpha), "RGBA").save(os.path.join(out, n + ".png"))
        print("finalized", n)
