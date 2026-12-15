"""A0 last test: split a painted removal chain into rig layers.
Chain (each image is an edit of the previous one, so all share one design):
  t1_master    full kit          t2_no_kit     sword + shield removed
  t3_no_helmet helmet removed    t4_no_armor   armor/clothes removed
  t5_bald      hair + beard removed           [t6_head_02 face swapped, optional]
Each step's removed layer = the pixels that changed. Layers are found from the
image itself (connected parts, head/neck geometry), not from the guide shapes,
so a painted pose that differs from the guide still splits correctly.
The bare figure (t5) is fitted to the rig: head-top to feet = guide height,
feet centred on the pivot (96, 232). Grip points are measured and reported.
usage: python extract_chain.py <chain_dir> <last_test_dir> <out_dir>"""
import glob, json, os, sys
import numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session
from scipy import ndimage as ndi

C, T, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
W, H, K = 768, 1024, 4                     # work at 4x the rig canvas
sess = new_session("isnet-general-use")
GUIDE_TOP, GUIDE_FEET, PIVOT_X = 42, 234, 96   # head-top line (CR-ART-02 draft), sole line, pivot x

def load(name):
    f = sorted(glob.glob(f"{C}/{name}.*"))
    if not f: return None
    return np.asarray(remove(Image.open(f[0]).convert("RGBA"), session=sess)).astype(np.float32)

def to_img(a): return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")

def align(a, ref):  # translation +-12 px and small scale, searched on quarter-size copies
    def small(x, sc=1.0):
        im = to_img(x)
        if sc != 1.0:
            im2 = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
            base = Image.new("RGBA", im.size); base.alpha_composite(im2, (round((im.width - im2.width) / 2), round((im.height - im2.height) / 2))); im = base
        return np.asarray(im.resize((im.width // 4, im.height // 4), Image.BILINEAR), np.float32)
    r = small(ref); P = 3; rp = r[P:-P, P:-P]; best, arg = 1e18, (0, 0, 1.0)
    for sc in (0.98, 0.99, 1.0, 1.01, 1.02):
        b0 = np.pad(small(a, sc), ((P, P), (P, P), (0, 0)))
        for dy in range(-P, P + 1):
            for dx in range(-P, P + 1):
                bb = b0[2 * P - dy:2 * P - dy + rp.shape[0], 2 * P - dx:2 * P - dx + rp.shape[1]]
                e = np.abs(bb - rp).sum()
                if e < best: best, arg = e, (dx * 4, dy * 4, sc)
    im = to_img(a); dx, dy, sc = arg
    if sc != 1.0:
        im2 = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
        base = Image.new("RGBA", im.size); base.alpha_composite(im2, (round((im.width - im2.width) / 2), round((im.height - im2.height) / 2))); im = base
    out = Image.new("RGBA", im.size); out.alpha_composite(im, (dx, dy))
    return np.asarray(out).astype(np.float32), arg

def changed(a, b, thr=40):
    d = np.sqrt(((a[..., :3] - b[..., :3]) ** 2).sum(-1))
    d = np.where((a[..., 3] > 40) != (b[..., 3] > 40), 255, d)
    d = np.where((a[..., 3] < 40) & (b[..., 3] < 40), 0, d)
    m = Image.fromarray(((d > thr) * 255).astype(np.uint8))
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(5))
    return ndi.binary_fill_holes(np.asarray(m) > 0)

def save(arr, mask, aid):
    a = arr.copy(); a[..., 3] = np.where(mask, a[..., 3], 0)
    a[..., 1] = np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2]) + 6)   # despill green-screen fringe
    to_img(a).resize((192, 256), Image.LANCZOS).save(f"{OUT}/{aid}.png")
    if os.environ.get("HIRES_DIR"):   # optional 4x copies (icons)
        os.makedirs(os.environ["HIRES_DIR"], exist_ok=True); to_img(a).save(f"{os.environ['HIRES_DIR']}/{aid}.png")

names = ["t1_master", "t2_no_kit", "t3_no_helmet", "t4_no_armor", "t5_bald", "t6_head_02"]
raw = {n: load(n) for n in names}
missing = [n for n in names[:5] if raw[n] is None]
if missing: sys.exit(f"missing: {missing}")
report = []
ims = {"t1_master": raw["t1_master"]}; ref = raw["t1_master"]
for n in names[1:]:
    if raw[n] is None: continue
    ims[n], arg = align(raw[n], ref); ref = ims[n]
    report.append(f"{n} aligned to previous step: offset {arg[0]},{arg[1]} px (source res), scale {arg[2]}")

# fit: bare figure t5 -> rig (uniform scale by height, feet centred on pivot)
a5 = ims["t5_bald"][..., 3] > 40
ys, xs = np.where(a5); top, bot = ys.min(), ys.max()
s = (GUIDE_FEET - GUIDE_TOP) * K / (bot - top)
low = a5[bot - int((bot - top) * 0.06):bot + 1]; lx = np.where(low.any(0))[0]
feet_cx = (lx.min() + lx.max()) / 2
def fit(a):
    im = to_img(a); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    out = Image.new("RGBA", (W, H)); out.alpha_composite(im, (round(PIVOT_X * K - feet_cx * s), round(GUIDE_FEET * K - bot * s)))
    return np.asarray(out).astype(np.float32)
ims = {n: fit(a) for n, a in ims.items()}
t1, t2, t3, t4, t5 = (ims[n] for n in names[:5]); t6 = ims.get("t6_head_02")
report.append(f"fitted to rig: scale {s:.3f}")
for n, a in ims.items():
    ys, xs = np.where(a[..., 3] > 40)
    report.append(f"  {n}: canvas bbox x {xs.min()/K:.0f}-{xs.max()/K:.0f}, y {ys.min()/K:.0f}-{ys.max()/K:.0f}" +
                  ("  ** touches canvas edge **" if xs.min() < 2*K or xs.max() > W-2*K or ys.min() < 2*K else ""))

# head / neck geometry from the bare figure
a5 = t5[..., 3] > 40; rows = a5.sum(1); ys = np.where(rows > 0)[0]; top = ys[0]
fig_h = ys[-1] - top
head_rows = range(top, top + int(fig_h * 0.45))
widest = max(head_rows[:int(len(head_rows) * 0.5)], key=lambda y: rows[y])
shoulder_y = next(y for y in range(widest, head_rows[-1]) if rows[y] > rows[widest] * 1.35)
neck_y = min(range(widest, shoulder_y), key=lambda y: rows[y])   # chin/neck: narrowest row above the shoulders
hx = np.where(a5[top:widest + 1].any(0))[0]; head_x0, head_x1 = hx.min(), hx.max()
report.append(f"head: top y{top/K:.0f}, neck y{neck_y/K:.0f}, x {head_x0/K:.0f}-{head_x1/K:.0f}")
yy, xx = np.mgrid[0:H, 0:W]
hcx, hrx = (head_x0 + head_x1) / 2, (head_x1 - head_x0) / 2 * 1.06
hry = (neck_y - top) / 2 * 1.04; hcy = top + hry
head_zone = (((xx - hcx) / hrx) ** 2 + ((yy - hcy) / hry) ** 2 <= 1) | ((yy < hcy) & (abs(xx - hcx) <= hrx))   # oval: no shoulder slivers

# 1. sword + shield: connected parts of the t1->t2 change
kit = changed(t1, t2); lab, n = ndi.label(kit)
parts = sorted([(int((lab == i).sum()), i) for i in range(1, n + 1)], reverse=True)
def roundness(i):
    m = lab == i; ys, xs = np.where(m); return m.sum() / ((np.ptp(ys) + 1) * (np.ptp(xs) + 1))
big = [i for area, i in parts[:2] if area > 400]
shield_i = max(big, key=roundness); sword_i = min(big, key=roundness) if len(big) > 1 else None
save(t1, lab == shield_i, "shield_castilian_rodela_01")
if sword_i: save(t1, lab == sword_i, "weapon_espada_01")
dropped = [area for area, i in parts if i not in big and area > 400]
if dropped: report.append(f"kit: {len(dropped)} extra changed part(s) not used (e.g. scabbard), areas {dropped}")
def centroid(m): ys, xs = np.where(m); return xs.mean() / K, ys.mean() / K
sy, sx = None, None
shield_c = centroid(lab == shield_i)
if sword_i:
    near = ndi.binary_dilation(lab == sword_i, iterations=6 * K) & (t2[..., 3] > 40) & ~(lab == sword_i)
    near &= ~head_zone
    sword_grip = centroid(near & ndi.binary_dilation(lab == sword_i, iterations=3 * K))
    report.append(f"measured grips: sword fist ~({sword_grip[0]:.0f}, {sword_grip[1]:.0f}), shield centre ~({shield_c[0]:.0f}, {shield_c[1]:.0f})")

# 2. helmet: t2->t3 change that is not skin/hair revealed later, in the head area
helm = changed(t2, t3) & changed(t2, t5) & (yy < neck_y + 6 * K)
save(t2, helm, "helmet_castilian_morion_01")
# 3. armor/clothes: t3->t4 change below the chin
arm_m = changed(t3, t4) & (yy > neck_y - 6 * K)
save(t3, arm_m, "armor_body_castilian_breastplate_01")
# 4. hair / beard: t4->t5 change, split at mid-face (beard = lower face, facing right)
hb = changed(t4, t5) & (yy < neck_y + 30 * K)
split_y = top + (neck_y - top) * 0.58; face_x = head_x0 + (head_x1 - head_x0) * 0.30
beard = hb & (yy > split_y) & (xx > face_x)
save(t4, hb & ~beard, "hair_short_01"); save(t4, beard, "beard_full_01")
# 5. head / body from the bald figure
head_m = head_zone & (t5[..., 3] > 0)
save(t5, head_m, "head_01"); save(t5, (t5[..., 3] > 0) & ~head_m, "body_male_01")
# optional t6 variant: T6_HEAD names its head layer (default head_02); T6_BODY also cuts a body
# from it (a second body painted on t5 in the same pose; its head is cut the same way)
if t6 is not None:
    save(t6, head_zone & (t6[..., 3] > 0), os.environ.get("T6_HEAD", "head_02"))
    if os.environ.get("T6_BODY"): save(t6, (t6[..., 3] > 0) & ~head_zone, os.environ["T6_BODY"])

# tint mask from the painted armor: G = red cloth, B = ochre trim
arm = np.asarray(Image.open(f"{OUT}/armor_body_castilian_breastplate_01.png").convert("RGBA")).astype(np.float32)
hsv = np.asarray(Image.fromarray(arm[..., :3].astype(np.uint8)).convert("HSV")).astype(np.float32)
hue, sat, val = hsv[..., 0] * 360 / 255, hsv[..., 1], hsv[..., 2]
on = (arm[..., 3] > 40) & (sat > 70) & (val > 90)
mk = np.zeros_like(arm); mk[..., 3] = arm[..., 3]
mk[..., 1] = np.where(on & ((hue < 20) | (hue > 340)), 255, 0)
mk[..., 2] = np.where(on & (hue >= 28) & (hue < 60), 255, 0)
Image.fromarray(mk.astype(np.uint8), "RGBA").save(f"{OUT}/armor_body_castilian_breastplate_01_mask.png")
json.dump({"hides_hair": True, "hides_beard": False}, open(f"{OUT}/helmet_castilian_morion_01.json", "w"))
to_img(t1).resize((192, 256), Image.LANCZOS).save(f"{OUT}/_master_reference.png")
print("\n".join(report))
