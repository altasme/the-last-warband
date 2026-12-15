"""Ground decals (handoff §4.2): single frame, flat on the ground, pivot at centre.
usage: python make_decals.py <out_dir> <name>=<image>:<kind>:<W>x<H> ...   kind: blood | scorch
The generator paints a soil patch around the mark; this keeps only the mark itself, by colour:
blood = saturated red; scorch = dark charcoal/brown soot plus bright embers. Then it squashes the
top-down art to the ground's foreshortening (W x H, e.g. 128 x 64) with a margin."""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
def hsv(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]; mx = a.max(-1); mn = a.min(-1); d = mx - mn + 1e-6
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    return h, d / (mx + 1e-6), mx
for spec in sys.argv[2:]:
    name, rest = spec.split("=", 1); path, kind, size = rest.rsplit(":", 2)
    W, H = map(int, size.split("x"))
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255
    h, s, v = hsv(a)
    green = (h > 55) & (h < 170) & (s > 0.18)
    if kind == "blood":
        red = ((h < 15) | (h > 340)) & (s > 0.45)
        al = np.clip((s - 0.45) / 0.25, 0, 1) * red * np.clip((0.85 - v) / 0.2 + 0.5, 0, 1)
    else:
        soot = np.clip((0.58 - v) / 0.18, 0, 1) * (s > 0.12)
        ember = ((h > 5) & (h < 40) & (s > 0.7) & (v > 0.6)).astype(np.float32)
        al = np.maximum(soot, ember)
    al = al * ~green
    al = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32) / 255
    rgba = np.dstack([a * 255, al[..., None] * 255]).astype(np.uint8)
    im = Image.fromarray(rgba, "RGBA"); im = im.crop(im.getbbox())
    tw, th = W - 8, H - 4
    sc = min(tw / im.width, th / (im.height * 0.5))
    im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * 0.5 * sc))), Image.LANCZOS)
    can = Image.new("RGBA", (W, H)); can.alpha_composite(im, ((W - im.width) // 2, (H - im.height) // 2))
    can.save(f"{OUT}/{name}.png"); print(name, can.size)
