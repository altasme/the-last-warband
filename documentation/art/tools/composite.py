"""Stack paper-doll layers with zero offsets (as the engine will) and build a
preview sheet: zoom 1.0 + 0.75, mirrored copies, engine-style shadow on hexes.
Labels on the sheet are for review only (game assets carry no text)."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
L, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
img = lambda n: Image.open(f"{L}/{n}.png").convert("RGBA")
F = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", s)
FB = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)

UNITS = [  # (label, faction, layers back->front per handoff §3.2)
 ("Castilian Rodelero", "Castilian Expedition", ["body_male_02","armor_body_castilian_breastplate_01","head_02","beard_full_01","hair_short_01","helmet_castilian_morion_01","weapon_espada_01","shield_castilian_rodela_01"]),
 ("Castilian Arquebusier", "Castilian Expedition", ["body_male_02","armor_body_castilian_buffcoat_01","head_02","beard_goatee_01","hair_short_01","helmet_castilian_cabasset_01","weapon_arquebus_01"]),
 ("Tagalog Spearman", "Tagalog polity", ["body_male_01","armor_body_tagalog_kangan_01","head_01","hair_long_01","helmet_tagalog_putong_01","weapon_sibat_01","shield_tagalog_kalasag_01"]),
 ("Bandit Thug", "Bandits", ["body_male_03","armor_body_bandit_rags_01","head_03","beard_full_01","hair_long_01","helmet_bandit_headband_01","weapon_club_01"]),
 ("Villager (NPC)", "Tagalog settlement", ["body_male_03","armor_body_tagalog_kangan_01","head_03","beard_goatee_01","hair_long_01"]),
]

def stack(layers):
    c = Image.new("RGBA", (192, 256))
    hides = {}
    for n in layers:
        if n.startswith("helmet_") and os.path.exists(f"{L}/{n}.json"):
            hides = json.load(open(f"{L}/{n}.json"))
    for n in layers:
        if n.startswith("hair_") and hides.get("hides_hair"): continue
        if n.startswith("beard_") and hides.get("hides_beard"): continue
        c.alpha_composite(img(n))
    return c

def sigbin():
    rig = json.load(open(f"{L}/creature_sigbin_rig.json"))
    c = Image.new("RGBA", (256, 256))
    for p in sorted(rig["parts"], key=lambda p: p["z"]):
        c.alpha_composite(img(p["file"]))
    return c

comps = [(lbl, fac, stack(ls)) for lbl, fac, ls in UNITS]
for lbl, _, c in comps:
    c.save(f"{OUT}/composite_{lbl.split(' (')[0].lower().replace(' ','_')}.png")
sb = sigbin(); sb.save(f"{OUT}/composite_sigbin.png")
comps.append(("Sigbin", "Creature (night)", sb))

# ---- sheet ------------------------------------------------------------------
SW, SH = 1920, 1080
sheet = Image.new("RGBA", (SW, SH), (34, 38, 30, 255))
d = ImageDraw.Draw(sheet)
d.text((40, 24), "The Last Warband: paper-doll concept sample 01 (code-built, not final art)", font=FB(30), fill="#e8e2d0")
d.text((40, 64), "Every layer 192x256, stacked with zero offsets. Shadows and hexes on this sheet are engine stand-ins. "
       "Culturally specific details are PH until design's DES-1b briefs.", font=F(19), fill="#b8b0a0")

def hexagon(cx, cy, s):  # flat-top hex 160x104 at zoom 1
    w, h = 80 * s, 52 * s
    return [(cx-w, cy), (cx-w/2, cy-h), (cx+w/2, cy-h), (cx+w, cy), (cx+w/2, cy+h), (cx-w/2, cy+h)]

def place(c, px, py, s, mirror=False, pivot=(96, 232)):
    im = c.transpose(Image.FLIP_LEFT_RIGHT) if mirror else c
    if s != 1: im = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
    pvx = (im.width - pivot[0]*s) if mirror else pivot[0]*s
    sh = Image.new("RGBA", (SW, SH)); sd = ImageDraw.Draw(sh)
    sd.polygon(hexagon(px, py, s), fill=(78, 92, 56, 255), outline=(52, 62, 38, 255))
    sd.ellipse([px-34*s, py-9*s, px+34*s, py+9*s], fill=(0, 0, 0, 90))
    sheet.alpha_composite(sh)
    sheet.alpha_composite(im, (round(px - pvx), round(py - pivot[1]*s)))

colw = SW // len(comps)
for i, (lbl, fac, c) in enumerate(comps):
    cx = colw * i + colw // 2
    piv = (128, 232) if c.width == 256 else (96, 232)
    place(c, cx, 400, 1.0, pivot=piv)
    d.text((cx, 440), lbl, font=FB(22), fill="#f0e6cc", anchor="mm")
    d.text((cx, 468), fac, font=F(17), fill="#a8a090", anchor="mm")
    place(c, cx - 60, 760, 0.75, pivot=piv)
    place(c, cx + 60, 760, 0.75, mirror=True, pivot=piv)
d.text((40, 500), "Zoom 1.0 (default)", font=F(18), fill="#8a8478")
d.text((40, 800), "Zoom 0.75 (minimum), facing right and engine-mirrored", font=F(18), fill="#8a8478")

# exploded layers of the rodelero
x = 40
d.text((40, 840), "Layer stack, Castilian Rodelero (back to front):", font=F(18), fill="#8a8478")
for n in UNITS[0][2]:
    t = img(n).resize((96, 128), Image.LANCZOS)
    bg = Image.new("RGBA", (96, 128), (48, 52, 44, 255)); bg.alpha_composite(t)
    sheet.alpha_composite(bg, (x, 870))
    d.text((x + 48, 1010), n.split("_", 1)[0], font=F(14), fill="#a8a090", anchor="mm")
    x += 108
m = img("armor_body_castilian_breastplate_01_mask").resize((96, 128), Image.LANCZOS)
bg = Image.new("RGBA", (96, 128), (0, 0, 0, 255)); bg.alpha_composite(m)
sheet.alpha_composite(bg, (x + 20, 870)); d.text((x + 68, 1010), "tint mask", font=F(14), fill="#a8a090", anchor="mm")
sheet.convert("RGB").save(f"{OUT}/concept_sheet_01.png")
print("ok")
