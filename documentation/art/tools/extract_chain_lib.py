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
    # fine pass: 1 px steps around the coarse result, at full resolution on the alpha + luminance
    sa = np.asarray(_scaled(to_img(a), arg[2])).astype(np.float32)
    lum = lambda x: x[..., :3].mean(-1) * (x[..., 3] / 255)
    la, lr = lum(sa), lum(ref); best = 1e18; fine = (arg[0], arg[1])
    Q = 4; core = (slice(16, -16), slice(16, -16))
    for dy in range(arg[1] - Q, arg[1] + Q + 1):
        for dx in range(arg[0] - Q, arg[0] + Q + 1):
            e = np.abs(np.roll(np.roll(la, dy, 0), dx, 1)[core] - lr[core]).mean()
            if e < best: best, fine = e, (dx, dy)
    arg = (fine[0], fine[1], arg[2])
    out = Image.new("RGBA", (a.shape[1], a.shape[0])); out.alpha_composite(to_img(sa), (arg[0], arg[1]))
    return np.asarray(out).astype(np.float32), arg
def solid(m, min_area=600):
    """Drop speckle: keep connected parts of at least min_area px (at 4x)."""
    lab, n = ndi.label(m)
    if n == 0: return m
    areas = ndi.sum(m, lab, range(1, n + 1))
    keep = np.isin(lab, [i + 1 for i, a in enumerate(areas) if a >= min_area])
    return keep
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
HIRES_DIR = None   # set to a folder to also write 4x (768x1024) copies, e.g. for icons
def save(arr, mask, path):
    a = arr.copy(); a[..., 3] = np.where(mask, a[..., 3], 0)
    a[..., 1] = np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2]) + 6)   # despill green-screen fringe
    to_img(a).resize((192, 256), Image.LANCZOS).save(path)
    if HIRES_DIR:
        import os; os.makedirs(HIRES_DIR, exist_ok=True)
        to_img(a).save(os.path.join(HIRES_DIR, os.path.basename(path)))

def tint_mask(layer_path, out_path):
    """G = red cloth, B = ochre/yellow trim, from the painted colours (ENG-13)."""
    arm = np.asarray(Image.open(layer_path).convert("RGBA")).astype(np.float32)
    hsv = np.asarray(Image.fromarray(arm[..., :3].astype(np.uint8)).convert("HSV")).astype(np.float32)
    hue, sat, val = hsv[..., 0] * 360 / 255, hsv[..., 1], hsv[..., 2]
    on = (arm[..., 3] > 40) & (sat > 70) & (val > 90)
    mk = np.zeros_like(arm); mk[..., 3] = arm[..., 3]
    mk[..., 1] = np.where(on & ((hue < 12) | (hue > 340)) & (sat > 120), 255, 0)
    mk[..., 2] = np.where(on & (hue >= 36) & (hue < 60), 255, 0)
    Image.fromarray(mk.astype(np.uint8), "RGBA").save(out_path)
