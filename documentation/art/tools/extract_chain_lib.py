"""Shared pieces of the A0 extractors (same maths as extract_chain.py)."""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
W, H, K = 768, 1024, 4
GUIDE_TOP, GUIDE_FEET, PIVOT_X = 42, 234, 96
def to_img(a): return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
def _scaled(im, sc):
    if sc == 1.0: return im
    im2 = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    base = Image.new("RGBA", im.size); base.alpha_composite(im2, (round((im.width - im2.width) / 2), round((im.height - im2.height) / 2))); return base
def align(a, ref):
    small = lambda x, sc=1.0: np.asarray(_scaled(to_img(x), sc).resize((x.shape[1] // 4, x.shape[0] // 4), Image.BILINEAR), np.float32)
    if a.shape != ref.shape:
        a = np.asarray(to_img(a).resize((ref.shape[1], ref.shape[0]), Image.LANCZOS)).astype(np.float32)
    r = small(ref); P = 3; rp = r[P:-P, P:-P]; best, arg = 1e18, (0, 0, 1.0)
    for sc in (0.98, 0.99, 1.0, 1.01, 1.02):
        b0 = np.pad(small(a, sc), ((P, P), (P, P), (0, 0)))
        for dy in range(-P, P + 1):
            for dx in range(-P, P + 1):
                bb = b0[2 * P - dy:2 * P - dy + rp.shape[0], 2 * P - dx:2 * P - dx + rp.shape[1]]
                e = np.abs(bb - rp).sum()
                if e < best: best, arg = e, (dx * 4, dy * 4, sc)
    out = Image.new("RGBA", (a.shape[1], a.shape[0])); out.alpha_composite(_scaled(to_img(a), arg[2]), (arg[0], arg[1]))
    return np.asarray(out).astype(np.float32), arg
def make_fit(bare):
    a5 = bare[..., 3] > 40; ys, xs = np.where(a5); top, bot = ys.min(), ys.max()
    s = (GUIDE_FEET - GUIDE_TOP) * K / (bot - top)
    low = a5[bot - int((bot - top) * 0.06):bot + 1]; lx = np.where(low.any(0))[0]; fcx = (lx.min() + lx.max()) / 2
    def fit(a):
        im = to_img(a); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        out = Image.new("RGBA", (W, H)); out.alpha_composite(im, (round(PIVOT_X * K - fcx * s), round(GUIDE_FEET * K - bot * s)))
        return np.asarray(out).astype(np.float32)
    return fit, {"scale": s}
def head_geometry(fb):
    a5 = fb[..., 3] > 40; rows = a5.sum(1); ys = np.where(rows > 0)[0]; top = ys[0]; fig_h = ys[-1] - top
    hr = range(top, top + int(fig_h * 0.45))
    widest = max(hr[:int(len(hr) * 0.5)], key=lambda y: rows[y])
    sh = next(y for y in range(widest, hr[-1]) if rows[y] > rows[widest] * 1.35)
    return {"top": top, "neck_y": min(range(widest, sh), key=lambda y: rows[y])}
def changed(a, b, thr=40):
    d = np.sqrt(((a[..., :3] - b[..., :3]) ** 2).sum(-1))
    d = np.where((a[..., 3] > 40) != (b[..., 3] > 40), 255, d)
    d = np.where((a[..., 3] < 40) & (b[..., 3] < 40), 0, d)
    m = Image.fromarray(((d > thr) * 255).astype(np.uint8))
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(5))
    return ndi.binary_fill_holes(np.asarray(m) > 0)
def save(arr, mask, path):
    a = arr.copy(); a[..., 3] = np.where(mask, a[..., 3], 0)
    a[..., 1] = np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2]) + 6)   # despill green-screen fringe
    to_img(a).resize((192, 256), Image.LANCZOS).save(path)
