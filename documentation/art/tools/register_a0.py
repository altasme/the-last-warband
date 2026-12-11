"""Register painted A0 guide results back onto the exact rig canvas.
For each guide gN_* it finds <painted_dir>/gN_*.(png|jpg|webp), removes the
background, matches the painted figure's bounding box to the guide's, scales it
down into the guide's crop box and writes the canvas-sized layer named by art id.
g4 (head + hair + beard) is split into hair and beard with the rig masks.
usage: python register_a0.py <painted_dir> <a0_dir> <out_dir>
"""
import glob, json, os, sys
from PIL import Image, ImageChops, ImageFilter
from rembg import remove, new_session

P, A0, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
meta = json.load(open(f"{A0}/guides.json"))
sess = new_session("isnet-general-use")
SRC = f"{A0}/src"
TARGET = {"g1_body": "body_male_01", "g2_head_01": "head_01", "g3_head_02": "head_02",
          "g5_armor": "armor_body_castilian_breastplate_01", "g6_helmet": "helmet_castilian_morion_01",
          "g7_weapon_1h": "weapon_espada_01", "g8_weapon_2h": "weapon_arquebus_01",
          "g9_shield": "shield_castilian_rodela_01"}

CHIN_Y = 97
UNIFORM_TOP = {"g2_head_01", "g3_head_02", "g4_hair_beard"}

def alpha_bbox(im, t=24):
    return im.getchannel("A").point(lambda v: 255 if v > t else 0).getbbox()

def guide_alpha(gid):
    g = Image.open(f"{A0}/guides/{gid}.png").convert("RGB")
    diff = ImageChops.difference(g, Image.new("RGB", g.size, (196, 196, 196))).convert("L")
    return diff.point(lambda v: 255 if v > 12 else 0)

import shutil
for f in glob.glob(f"{SRC}/*.png") + glob.glob(f"{SRC}/*.json"):   # guide layers fill any gap
    if "@" not in f: shutil.copy(f, OUT)
report = []
for gid, m in meta.items():
    found = sorted(glob.glob(f"{P}/{gid}.*"))
    if not found:
        report.append(f"{gid}: missing, guide layer used"); continue
    W, H = m["size"]; x0, y0, x1, y1 = m["box"]
    pim = remove(Image.open(found[0]).convert("RGBA"), session=sess)
    gb, pb = guide_alpha(gid).getbbox(), alpha_bbox(pim)
    sx, sy = (gb[2]-gb[0]) / (pb[2]-pb[0]), (gb[3]-gb[1]) / (pb[3]-pb[1])
    if gid in UNIFORM_TOP:   # heads: keep the face's proportions; match width, align the crown
        sx = sy = sx
    piece = pim.crop(pb).resize((round((pb[2]-pb[0])*sx), round((pb[3]-pb[1])*sy)), Image.LANCZOS)
    reg = Image.new("RGBA", (W, H)); reg.alpha_composite(piece, (gb[0], gb[1]))
    small = reg.resize((x1-x0, y1-y0), Image.LANCZOS)
    canvas = Image.new("RGBA", (192, 256)); canvas.alpha_composite(small, (x0, y0))
    report.append(f"{gid}: scale x{sx:.2f} y{sy:.2f}, aspect drift {abs(sx/sy-1)*100:.0f}%")
    if gid == "g4_hair_beard":
        for aid in ("hair_short_01", "beard_full_01"):
            mask = Image.open(f"{SRC}/{aid}.png").getchannel("A").filter(ImageFilter.MaxFilter(5))
            lay = canvas.copy()
            lay.putalpha(ImageChops.multiply(canvas.getchannel("A"), mask))
            lay.save(f"{OUT}/{aid}.png")
        continue
    aid = TARGET[gid]
    if aid.startswith("head_"):   # drop any painted neck below the chin; the body owns the neck
        a = canvas.getchannel("A"); a.paste(0, (0, CHIN_Y, 192, 256)); canvas.putalpha(a)
    canvas.save(f"{OUT}/{aid}.png")
    if aid.startswith("armor_"):
        mk = Image.open(f"{SRC}/{aid}_mask.png").convert("RGBA")
        mk.putalpha(ImageChops.multiply(mk.getchannel("A"), canvas.getchannel("A")))
        mk.save(f"{OUT}/{aid}_mask.png")
    if aid.startswith("helmet_"):
        open(f"{OUT}/{aid}.json", "w").write(open(f"{SRC}/{aid}.json").read())
print("\n".join(report))
