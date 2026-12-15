"""Battle-map review sheet for painted hex tiles: an 11x7 flat-top hex map with mixed terrain,
random tile variants, raised hexes with skirts, and paper-doll figures on hex centres.
usage: [OBST="obstacle.png@col,row;..."] python tile_map_check.py <tiles_dir> "<layer.png,layer.png,...>" (up to 4 figures) <out.png>"""
import os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
T, F, OUT = sys.argv[1], sys.argv[2:-1], sys.argv[-1]
hexpoly = [(8,60),(48,8),(128,8),(168,60),(128,112),(48,112)]
mask = Image.new("L",(176,120),0); ImageDraw.Draw(mask).polygon(hexpoly, fill=255)
def bottom_y(x):
    if x < 48: return 60 + (x-8)*52/40
    if x <= 128: return 112
    return 112 - (x-128)*52/40
COLS, ROWS = 11, 7
rnd = random.Random(3)
def terrain(c, r):
    if abs(r - 3 - (c-5)*0.25) < 0.8: return "mud"
    if (c-8)**2 + (r-1.5)**2 < 5: return "forest"
    if (c-1.5)**2 + (r-5)**2 < 3: return "forest"
    return "grassland"
if os.environ.get("BIOME") == "v2":      # cogon field, rocky hill with rock skirts, forest edge
    def terrain(c, r):
        if (c-8)**2 + (r-1.5)**2 < 6: return "rocky"
        if c <= 1 or (c == 2 and r > 3): return "forest"
        if abs(r - 3 - (c-5)*0.25) < 0.8: return "mud"
        if (c-4)**2 + (r-5)**2 < 5 or (c-10)**2 + (r-5)**2 < 4: return "cogon"
        return "grassland"
SKIRT = {"rocky": "rock"}
def height(c, r):
    if (c-8)**2 + (r-1.5)**2 < 2.5: return 2
    if (c-8)**2 + (r-1.5)**2 < 6: return 1
    if (c-2)**2 + (r-1)**2 < 2: return 1
    return 0
W, H = 120*COLS + 80, 104*ROWS + 220
canvas = Image.new("RGBA",(W,H),(28,30,26,255))
cells = []
for c in range(COLS):
    for r in range(ROWS):
        x = 20 + c*120; y = 140 + r*104 + (52 if c % 2 else 0)
        cells.append((y, c, r, x))
centres = {}
for y, c, r, x in sorted(cells):
    t = terrain(c, r); h = height(c, r); y0 = y - 24*h
    tile = Image.open(f"{T}/tile_{t}_{rnd.randint(1,4):02d}.png").convert("RGBA")
    sk = np.asarray(Image.open(f"{T}/skirt_{SKIRT.get(t, t) if os.environ.get('BIOME') == 'v2' else t}_01.png").convert("RGBA"))
    if h:
        side = np.zeros((120+24*h, 176, 4), np.uint8)
        for xx in range(8, 169):
            by = int(bottom_y(xx))
            for k in range(24*h):
                lvl = k // 24; row = sk[min(k % 24 + (2 if lvl else 0), 31), xx].copy()
                row[:3] = (row[:3] * (0.85 ** lvl) * (0.92 if xx > 88 else 1.0)).astype(np.uint8)
                side[by+k, xx] = row
        canvas.alpha_composite(Image.fromarray(side), (x, y0))
    top = Image.new("RGBA",(176,120)); top.paste(tile,(0,0),mask)
    canvas.alpha_composite(top,(x,y0))
    ImageDraw.Draw(canvas).polygon([(x+px,y0+py) for px,py in hexpoly], outline=(0,0,0,40))
    centres[(c,r)] = (x+88, y0+60)
# ground decals (env DECALS="png@c,r;..."): flat, centred on the hex, under all sprites
for item in filter(None, os.environ.get("DECALS", "").split(";")):
    p, cr = item.split("@"); c, r = map(int, cr.split(","))
    dimg = Image.open(p).convert("RGBA"); cx, cy = centres[(c, r)]
    canvas.alpha_composite(dimg, (cx - dimg.width // 2, cy - dimg.height // 2))
# figures (pivot (96,232)) and obstacles (pivot (w/2, h-24), env OBST="png@c,r;...") on hex centres,
# drawn back to front
import os
sprites = []
for (c, r), layers in zip([(3,2),(5,3),(8,1),(6,5)], F):
    fig = Image.new("RGBA",(192,256))
    for p in layers.split(","): fig.alpha_composite(Image.open(p).convert("RGBA"))
    sprites.append((c, r, fig, (96, 232), True))
for item in filter(None, os.environ.get("OBST", "").split(";")):
    p, cr = item.split("@"); c, r = map(int, cr.split(","))
    o = Image.open(p).convert("RGBA"); sprites.append((c, r, o, (o.width // 2, o.height - 24), False))
for c, r, im, (px, py), shadow in sorted(sprites, key=lambda t: centres[(t[0], t[1])][1]):
    cx, cy = centres[(c, r)]
    if shadow:
        sh = Image.new("RGBA",(192,256)); ImageDraw.Draw(sh).ellipse([60,222,132,242], fill=(0,0,0,70))
        canvas.alpha_composite(sh,(cx-96,cy-232))
    else:   # obstacle stand-in shadow, from the sprite's base width
        al = np.asarray(im)[..., 3]; xs = np.where(al[max(0, py - 14):py].any(0))[0]
        if len(xs):
            w = (xs.max() - xs.min()) * 0.6; sh = Image.new("RGBA", canvas.size)
            ImageDraw.Draw(sh).ellipse([cx - w, cy - 9, cx + w + 10, cy + 9], fill=(0, 0, 0, 70))
            canvas.alpha_composite(sh)
    canvas.alpha_composite(im, (cx - px, cy - py))
d = ImageDraw.Draw(canvas)
try: fnt = ImageFont.truetype("DejaVuSans-Bold.ttf", 26); f2 = ImageFont.truetype("DejaVuSans.ttf", 16)
except Exception: fnt = f2 = None
d.text((24,16),os.environ.get("TITLE","Painted hex tiles: grassland, mud, forest floor (4 variants each), skirts at heights 1-2"), fill=(235,225,200), font=fnt)
d.text((24,52),"Random variants per hex, zoom 1.0. Figures use pivot (96,232) on the hex centre. Shadow ellipses and hex outlines are engine stand-ins.", fill=(170,165,150), font=f2)
canvas.save(OUT)
small = canvas.resize((int(W*0.75), int(H*0.75)), Image.LANCZOS); small.save(OUT.replace(".png","_z075.png"))
