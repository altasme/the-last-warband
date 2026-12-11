"""A0 rig test (handoff §11): build the guide images that an image-edit model
repaints in the approved style. Guides are our own original rig layers, cropped
to a known box and upscaled, so each painted result can be registered back onto
the 192x256 canvas exactly. Nothing from any other game is used as input.

usage: python make_a0_guides.py <layers_dir> <out_dir>
"""
import json, os, shutil, subprocess, sys
from PIL import Image

L, OUT = sys.argv[1], sys.argv[2]
SRC = os.path.join(OUT, "src"); os.makedirs(SRC, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (196, 196, 196, 255)
HEAD_SCALE = 1.1   # approved direction: large heads (still inside the rig lines)

A0 = {  # art id -> rig layer svg
 "body_male_01": "body_male_01", "head_01": "head_01", "head_02": "head_02",
 "hair_short_01": "hair_short_01", "beard_full_01": "beard_full_01",
 "armor_body_castilian_breastplate_01": "armor_body_castilian_breastplate_01",
 "armor_body_castilian_breastplate_01_mask": "armor_body_castilian_breastplate_01_mask",
 "helmet_castilian_morion_01": "helmet_castilian_morion_01",
 "weapon_espada_01": "weapon_espada_01", "weapon_arquebus_01": "weapon_arquebus_01",
 "shield_castilian_rodela_01": "shield_castilian_rodela_01",
}
for aid, src in A0.items():
    s = open(f"{L}/{src}.svg").read()
    if aid.split("_")[0] in ("head", "hair", "beard", "helmet"):
        g = f'<g transform="translate(100 72) scale({HEAD_SCALE}) translate(-100 -72)">'
        s = s.replace("</defs>", "</defs>" + g, 1).replace("</svg>", "</g></svg>")
    open(f"{SRC}/{aid}.svg", "w").write(s)
shutil.copy(f"{L}/helmet_castilian_morion_01.json", f"{SRC}/helmet_castilian_morion_01.json")
subprocess.run(["node", f"{HERE}/render_svgs.js", SRC, "1"], check=True)
subprocess.run(["node", f"{HERE}/render_svgs.js", SRC, "8", "@8x"], check=True)

# guide id -> (layers drawn, crop box on the 192x256 canvas, output size)
GUIDES = {
 "g1_body":        (["body_male_01"], (0, 0, 192, 256), (768, 1024)),
 "g2_head_01":     (["head_01"], (56, 28, 144, 116), (1024, 1024)),
 "g3_head_02":     (["head_02"], (56, 28, 144, 116), (1024, 1024)),
 "g4_hair_beard":  (["head_01", "beard_full_01", "hair_short_01"], (56, 28, 144, 116), (1024, 1024)),
 "g5_armor":       (["armor_body_castilian_breastplate_01"], (36, 88, 156, 248), (768, 1024)),
 "g6_helmet":      (["helmet_castilian_morion_01"], (52, 4, 148, 100), (1024, 1024)),
 "g7_weapon_1h":   (["weapon_espada_01"], (100, 76, 172, 172), (768, 1024)),
 "g8_weapon_2h":   (["weapon_arquebus_01"], (80, 100, 192, 184), (1024, 768)),
 "g9_shield":      (["shield_castilian_rodela_01"], (36, 108, 96, 188), (768, 1024)),
}
gdir = os.path.join(OUT, "guides"); os.makedirs(gdir, exist_ok=True)
meta = {}
for gid, (layers, box, size) in GUIDES.items():
    big = Image.new("RGBA", (192 * 8, 256 * 8))
    for n in layers:
        big.alpha_composite(Image.open(f"{SRC}/{n}@8x.png").convert("RGBA"))
    crop = big.crop(tuple(v * 8 for v in box)).resize(size, Image.LANCZOS)
    bg = Image.new("RGBA", size, BG); bg.alpha_composite(crop)
    bg.convert("RGB").save(f"{gdir}/{gid}.png")
    meta[gid] = {"layers": layers, "box": box, "size": size}
json.dump(meta, open(os.path.join(OUT, "guides.json"), "w"), indent=1)
print("guides:", ", ".join(meta))
