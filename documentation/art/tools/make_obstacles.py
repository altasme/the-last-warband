"""Obstacle sprites (handoff §6.3) from separately painted props on green.
usage: python make_obstacles.py <out_dir> <name>=<image>:<height_px> ...
height_px = on-screen height at zoom 1.0 (a figure is ~180 px tall: waist ~85, chest ~120).
Removes the background, trims, scales to height_px, then places the object on a canvas whose
width is a multiple of 16, with its base centred on the upright pivot (width/2, height-24)."""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
sess = new_session("isnet-general-use")
for spec in sys.argv[2:]:
    name, rest = spec.split("=", 1); path, hpx = rest.rsplit(":", 1); hpx = int(hpx)
    im = remove(Image.open(path).convert("RGBA"), session=sess)
    a = np.asarray(im).astype(np.float32)
    a[..., 1] = np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2]) + 6)   # despill green
    al = a[..., 3]; al[al < 24] = 0
    im = Image.fromarray(a.astype(np.uint8), "RGBA"); im = im.crop(im.getbbox())
    s = hpx / im.height; im = im.resize((max(1, round(im.width * s)), hpx), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(1.0, 40, 2))
    W = min(256, (im.width + 16 + 15) // 16 * 16); H = min(384, hpx + 24 + 8)
    can = Image.new("RGBA", (W, H))
    can.alpha_composite(im, ((W - im.width) // 2, H - 24 - im.height + 4))   # base slightly below pivot
    if im.width > W - 8: sys.exit(f"{name}: {im.width} px wide does not fit the 256 px limit; lower its height")
    can.save(f"{OUT}/{name}.png"); print(name, can.size, "pivot", (W // 2, H - 24), "object", im.size)
