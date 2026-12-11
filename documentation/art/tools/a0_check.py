"""A0 assembly check (handoff §11): composite layer combinations with zero
offsets at zoom 1.0 / 0.75 / 1.5, facing right and engine-mirrored, on the
A0 hex tile (+ skirt at height 1), plus a tint-mask demo and an effect frame
at the chest anchor. Shadows are engine stand-ins. Labels are review-only.
usage: python a0_check.py <layers_dir> <env_fx_dir> <out.png> [title]"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageChops
L, E, OUT = sys.argv[1:4]; TITLE = sys.argv[4] if len(sys.argv) > 4 else "A0 rig test"
COMBOS_FILE = sys.argv[5] if len(sys.argv) > 5 else None   # optional JSON: [[label, [layers...]], ...]
F = lambda s, b=False: ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", s)
lay = lambda n: Image.open(f"{L}/{n}.png").convert("RGBA")
ARM, HELM = "armor_body_castilian_breastplate_01", "helmet_castilian_morion_01"
COMBOS = [
 ("bare body, 1H + shield", ["body_male_01", "head_01", "weapon_espada_01", "shield_castilian_rodela_01"]),
 ("head 2 + hair", ["body_male_01", "head_02", "hair_short_01"]),
 ("armor, hair, beard", ["body_male_01", ARM, "head_01", "beard_full_01", "hair_short_01"]),
 ("full kit, helmet hides hair", ["body_male_01", ARM, "head_02", "beard_full_01", "hair_short_01", HELM, "weapon_espada_01", "shield_castilian_rodela_01"]),
 ("2H arquebus + helmet", ["body_male_01", ARM, "head_01", "beard_full_01", "hair_short_01", HELM, "weapon_arquebus_01"]),
 ("2H, no helmet", ["body_male_01", ARM, "head_02", "hair_short_01", "weapon_arquebus_01"]),
]
if COMBOS_FILE: COMBOS = [tuple(c) for c in json.load(open(COMBOS_FILE))]
if not os.path.exists(f"{L}/head_02.png"):   # only one head painted: reuse it
    COMBOS = [(l, [("head_01" if n == "head_02" else n) for n in ns]) for l, ns in COMBOS]
COMBOS = [c for c in COMBOS if all(os.path.exists(f"{L}/{n}.png") for n in c[1])]
FULL = COMBOS[0][1] if COMBOS_FILE else max(COMBOS, key=lambda c: len(c[1]))[1]
def stack(names, tint=None):
    flags = {}
    for n in names:
        if n.startswith("helmet_") and os.path.exists(f"{L}/{n}.json"): flags = json.load(open(f"{L}/{n}.json"))
    c = Image.new("RGBA", (192, 256))
    for n in names:
        if n.startswith("hair_") and flags.get("hides_hair"): continue
        if n.startswith("beard_") and flags.get("hides_beard"): continue
        im = lay(n)
        if tint and n.startswith("armor_body_") and os.path.exists(f"{L}/{n}_mask.png"):
            g = Image.open(f"{L}/{n}_mask.png").convert("RGBA").getchannel("G")
            lum = im.convert("L").convert("RGB")
            col = ImageChops.multiply(lum, Image.new("RGB", im.size, tint)).point(lambda v: min(255, int(v * 1.7)))
            rgb = Image.composite(col, im.convert("RGB"), g); rgb.putalpha(im.getchannel("A")); im = rgb
        c.alpha_composite(im)
    return c
tile, skirt = Image.open(f"{E}/tile_grassland_01.png").convert("RGBA"), Image.open(f"{E}/skirt_grassland_01.png").convert("RGBA")
def hexmask(s):
    m = Image.new("L", (176, 120)); ImageDraw.Draw(m).polygon([(8, 60), (48, 8), (128, 8), (168, 60), (128, 112), (48, 112)], fill=255)
    return m
HM = hexmask(1)
SW, SH = 1920, 1300
sheet = Image.new("RGBA", (SW, SH), (30, 32, 28, 255)); d = ImageDraw.Draw(sheet)
def edge_y(x):  # bottom edge of the flat-top hex on the 176x120 tile canvas
    if x < 48: return 60 + (x - 8) * 52 / 40
    if x <= 128: return 112
    return 112 - (x - 128) * 52 / 40
def ground(px, py, s, height=0):
    t = Image.new("RGBA", (176, 120)); t.paste(tile, (0, 0), HM)
    block = Image.new("RGBA", (176, 120 + 24 * height))
    for k in range(height):            # stack skirts below the bottom three edges
        for x in range(8, 169):
            col = skirt.crop((x, 0, x + 1, 24))
            block.alpha_composite(col, (x, round(edge_y(x)) + 24 * k))
    block.alpha_composite(t, (0, 0))
    if s != 1: block = block.resize((round(block.width * s), round(block.height * s)), Image.LANCZOS)
    top = py - 24 * height * s
    sheet.alpha_composite(block, (round(px - 88 * s), round(top - 60 * s)))
    sh = Image.new("RGBA", (SW, SH)); ImageDraw.Draw(sh).ellipse([px - 34 * s, top - 9 * s, px + 34 * s, top + 9 * s], fill=(0, 0, 0, 90))
    sheet.alpha_composite(sh)
def fig(c, px, py, s, mirror=False):
    im = c.transpose(Image.FLIP_LEFT_RIGHT) if mirror else c
    if s != 1: im = im.resize((round(192 * s), round(256 * s)), Image.LANCZOS)
    pvx = (192 - 96) * s if mirror else 96 * s
    sheet.alpha_composite(im, (round(px - pvx), round(py - 232 * s)))

d.text((30, 18), TITLE, font=F(30, True), fill="#ece4cf")
d.text((30, 58), "Zero-offset stacks on the 192x256 rig. Shadow ellipses are engine stand-ins. Review labels are not game assets.", font=F(18), fill="#a9a191")
comps = [(lbl, stack(n)) for lbl, n in COMBOS]
cw = SW // max(6, len(COMBOS))
for i, (lbl, c) in enumerate(comps):  # zoom 1.0
    x = cw * i + cw // 2; ground(x, 360, 1.0); fig(c, x, 360, 1.0)
    d.text((x, 410), lbl, font=F(16), fill="#d8cfb8", anchor="mm")
d.text((30, 440), "zoom 1.0", font=F(16), fill="#8a8478")
for i, (lbl, c) in enumerate(comps):  # zoom 0.75, mirrored pairs
    x = cw * i + cw // 2
    ground(x - 52, 650, 0.75); fig(c, x - 52, 650, 0.75)
    ground(x + 52, 650, 0.75); fig(c, x + 52, 650, 0.75, mirror=True)
d.text((30, 700), "zoom 0.75 (minimum): facing right and mirrored", font=F(16), fill="#8a8478")
for j, i in enumerate(range(min(3, len(comps)))):  # zoom 1.5
    x = 190 + j * 330; ground(x, 1080, 1.5); fig(comps[i][1], x, 1080, 1.5)
d.text((30, 1180), "zoom 1.5 (maximum)", font=F(16), fill="#8a8478")
# tint demo + height + fx
x = 1180
for k, col in enumerate([None, (70, 90, 160), (60, 120, 70)]):
    c = stack(FULL, tint=col); ground(x + k * 170, 1080, 1.0, height=1 if k == 1 else 0); fig(c, x + k * 170, 1080 - (24 if k == 1 else 0), 1.0)
d.text((x - 80, 1140), "tint mask (G = primary cloth): none / blue / green; middle on height 1", font=F(16), fill="#8a8478")
fx = Image.open(f"{E}/fx_slash_01.png").convert("RGBA").crop((256 * 3, 0, 256 * 4, 256))
cx, cy = 1180 + 2 * 170, 1080 - 232 + 130
sheet.alpha_composite(fx, (cx - 128 + 0, cy - 128))
d.text((cx, 1170), "fx_slash_01 frame 4 at chest anchor", font=F(14), fill="#8a8478", anchor="mm")
if os.path.exists(f"{L}/_master_reference.png"):   # reassembled layers vs the painted master
    ref = Image.open(f"{L}/_master_reference.png").convert("RGBA")
    d.text((1700, 820), "master  |  reassembled", font=F(14), fill="#8a8478", anchor="mm")
    sheet.alpha_composite(ref, (1600 - 0, 830)); sheet.alpha_composite(stack(FULL), (1600 + 96 - 0, 830))
sheet.convert("RGB").save(OUT); print(OUT)
