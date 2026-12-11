"""A0 last test: split a painted removal chain into rig layers.
Chain (each image is an edit of the previous one, so all share one design):
  t1_master    full kit          t2_no_kit     sword + shield removed
  t3_no_helmet helmet removed    t4_no_armor   armor/clothes removed
  t5_bald      hair + beard removed           [t6_head_02 face swapped, optional]
Each step's removed layer = pixels that changed, limited to that layer's guide
region. All images are aligned to t1, t1 is fitted to the guide, and layers
are written on the 192x256 canvas by art id.
usage: python extract_chain.py <chain_dir> <last_test_dir> <out_dir>"""
import glob, json, os, sys
import numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session
C, T, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
W, H, K = 768, 1024, 4                     # work at 4x the rig canvas
sess = new_session("isnet-general-use")

def load(name):
    f = sorted(glob.glob(f"{C}/{name}.*"))
    if not f: return None
    im = remove(Image.open(f[0]).convert("RGBA"), session=sess)
    return np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float32)

def shift(a, dx, dy, s=1.0):
    im = Image.fromarray(a.astype(np.uint8), "RGBA")
    if s != 1.0:
        im2 = im.resize((round(W * s), round(H * s)), Image.LANCZOS)
        base = Image.new("RGBA", (W, H)); base.alpha_composite(im2, (round((W - im2.width) / 2), round((H - im2.height) / 2))); im = base
    out = Image.new("RGBA", (W, H)); out.alpha_composite(im, (dx, dy))
    return np.asarray(out).astype(np.float32)

def align(a, ref):  # search on 192x256 copies: translation +-6 canvas px, small scale
    def small(x, sc=1.0):
        im = Image.fromarray(x.astype(np.uint8), "RGBA")
        if sc != 1.0:
            im2 = im.resize((round(W * sc), round(H * sc)), Image.LANCZOS)
            base = Image.new("RGBA", (W, H)); base.alpha_composite(im2, (round((W - im2.width) / 2), round((H - im2.height) / 2))); im = base
        return np.asarray(im.resize((192, 256), Image.BILINEAR), np.float32)
    r = small(ref); best, arg = 1e18, (0, 0, 1.0); P = 6
    rp = r[P:-P, P:-P]
    for sc in (0.97, 0.985, 1.0, 1.015, 1.03):
        b0 = np.pad(small(a, sc), ((P, P), (P, P), (0, 0)))
        for dy in range(-P, P + 1):
            for dx in range(-P, P + 1):
                bb = b0[P - dy + P:P - dy + 256 - P, P - dx + P:P - dx + 192 - P]
                e = np.abs(bb - rp).sum()
                if e < best: best, arg = e, (dx * K, dy * K, sc)
    return shift(a, *arg), arg

def region(name, grow):  # guide layer alpha, grown by `grow` canvas px, at 4x
    m = Image.open(f"{T}/src/{name}.png").getchannel("A").resize((W, H))
    return np.asarray(m.filter(ImageFilter.MaxFilter(grow * K * 2 + 1))) > 20

def changed(a, b, thr=38):
    d = np.sqrt(((a[..., :3] - b[..., :3]) ** 2).sum(-1))
    d = np.where((a[..., 3] > 40) != (b[..., 3] > 40), 255, d)
    m = Image.fromarray(((d > thr) * 255).astype(np.uint8))
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(5))  # denoise + close
    return np.asarray(m) > 0

def save(arr, mask, aid):
    a = arr.copy(); a[..., 3] = np.where(mask, a[..., 3], 0)
    Image.fromarray(a.astype(np.uint8), "RGBA").resize((192, 256), Image.LANCZOS).save(f"{OUT}/{aid}.png")

names = ["t1_master", "t2_no_kit", "t3_no_helmet", "t4_no_armor", "t5_bald", "t6_head_02"]
ims = {n: load(n) for n in names}
missing = [n for n in names[:5] if ims[n] is None]
if missing: sys.exit(f"missing: {missing}")
# fit t1 to the guide by bounding box (uniform scale by height, feet centre on the pivot)
g = np.asarray(Image.open(f"{T}/src/master@4x.png").convert("RGBA"))
def bbox(a): ys, xs = np.where(a[..., 3] > 40); return xs.min(), ys.min(), xs.max(), ys.max()
gx0, gy0, gx1, gy1 = bbox(g); px0, py0, px1, py1 = bbox(ims["t1_master"])
s = (gy1 - gy0) / (py1 - py0)
def fit(a):
    im = Image.fromarray(a.astype(np.uint8), "RGBA").crop((px0, py0, px1 + 1, py1 + 1))
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    out = Image.new("RGBA", (W, H)); out.alpha_composite(im, (round((gx0 + gx1) / 2 - im.width / 2), gy1 - im.height))
    return np.asarray(out).astype(np.float32)
report = [f"t1 fitted to guide: scale {s:.2f}, guide/painted width ratio {(gx1-gx0)/((px1-px0)*s):.2f}"]
ref = ims["t1_master"]
for n in names[1:]:
    if ims[n] is not None:
        ims[n], arg = align(ims[n], ref); report.append(f"{n} aligned to t1: offset {arg[0]//K},{arg[1]//K} px, scale {arg[2]}")
        ref = ims[n]
ims = {n: (fit(a) if a is not None else None) for n, a in ims.items()}
t1, t2, t3, t4, t5, t6 = (ims[n] for n in names)

save(t1, changed(t1, t2) & region("weapon", 4), "weapon_espada_01")
save(t1, changed(t1, t2) & region("shield", 4), "shield_castilian_rodela_01")
save(t2, changed(t2, t3) & changed(t2, t5) & region("helmet", 5), "helmet_castilian_morion_01")  # not skin revealed later
save(t3, changed(t3, t4) & region("armor", 5), "armor_body_castilian_breastplate_01")
save(t4, changed(t4, t5) & region("hair", 4), "hair_short_01")
save(t4, changed(t4, t5) & region("beard", 4), "beard_full_01")
CHIN = 97 * K
head_r = region("head", 4); head_r[CHIN:] = False
save(t5, head_r & (t5[..., 3] > 0), "head_01")
body_m = (t5[..., 3] > 0) & ~head_r
save(t5, body_m, "body_male_01")
if t6 is not None:
    save(t6, head_r & (t6[..., 3] > 0), "head_02")
# tint mask from the painted armor: G = red cloth (sleeves, slashes), B = ochre trim
arm = np.asarray(Image.open(f"{OUT}/armor_body_castilian_breastplate_01.png").convert("RGBA")).astype(np.float32)
hsv = np.asarray(Image.fromarray(arm[..., :3].astype(np.uint8)).convert("HSV")).astype(np.float32)
hue, sat = hsv[..., 0] * 360 / 255, hsv[..., 1]
on = (arm[..., 3] > 40) & (sat > 70) & (hsv[..., 2] > 90)   # skip dark hose
mk = np.zeros_like(arm); mk[..., 3] = arm[..., 3]
mk[..., 1] = np.where(on & ((hue < 20) | (hue > 340)), 255, 0)
mk[..., 2] = np.where(on & (hue >= 28) & (hue < 60), 255, 0)
Image.fromarray(mk.astype(np.uint8), "RGBA").save(f"{OUT}/armor_body_castilian_breastplate_01_mask.png")
json.dump({"hides_hair": True, "hides_beard": False}, open(f"{OUT}/helmet_castilian_morion_01.json", "w"))
Image.fromarray(t1.astype(np.uint8), "RGBA").resize((192, 256), Image.LANCZOS).save(f"{OUT}/_master_reference.png")
print("\n".join(report))
