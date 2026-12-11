"""A0 non-character items, built in code with brush-stroke texture:
tile_grassland_01 (176x120, bleed to edge), skirt_grassland_01 (176x32),
fx_slash_01 (8 frames of 256x256, 24 fps, centre = target chest).
usage: python make_a0_env_fx.py <out_dir>"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)

def strokes(im, n, palette, length, width, angle, jitter, rnd, light=True):
    d = ImageDraw.Draw(im, "RGBA"); w, h = im.size
    for _ in range(n):
        x, y = rnd.uniform(-8, w + 8), rnd.uniform(-8, h + 8)
        c = rnd.choice(palette)
        if light:  # light from upper left: brighten toward top-left
            k = 1.12 - 0.24 * ((x / w) * 0.5 + (y / h) * 0.5)
            c = tuple(min(255, int(v * k)) for v in c[:3]) + (c[3],)
        a = angle + rnd.uniform(-jitter, jitter); L = rnd.uniform(*length)
        d.line([(x, y), (x + L * math.cos(a), y + L * math.sin(a))], fill=c, width=rnd.randint(*width))

rnd = random.Random(7)
tile = Image.new("RGBA", (176, 120), (92, 104, 58, 255))
strokes(tile, 900, [(78, 92, 48, 200), (104, 116, 62, 190), (120, 128, 70, 170), (66, 78, 42, 210)], (4, 10), (2, 3), -1.2, 0.5, rnd)
strokes(tile, 220, [(140, 138, 80, 150), (150, 128, 74, 120)], (3, 7), (1, 2), -1.3, 0.4, rnd)   # dry cogon tips
strokes(tile, 60, [(96, 82, 56, 120)], (2, 5), (2, 3), 0.2, 3.0, rnd)                          # bare earth flecks
tile = tile.filter(ImageFilter.SMOOTH)
tile.save(f"{OUT}/tile_grassland_01.png")

rnd = random.Random(11)
sk = Image.new("RGBA", (176, 32), (0, 0, 0, 0)); d = ImageDraw.Draw(sk)
d.rectangle([0, 0, 176, 32], fill=(104, 80, 56, 255))
strokes(sk, 260, [(86, 64, 44, 220), (120, 94, 66, 200), (72, 54, 38, 220)], (6, 16), (2, 3), 0.0, 0.15, rnd)
strokes(sk, 40, [(140, 132, 118, 200)], (2, 4), (2, 3), 0.0, 3.0, rnd)                       # pebbles
for x in range(0, 176, 3):  # grass overhang at the top lip
    L = rnd.randint(2, 6); d.line([(x, 0), (x + rnd.randint(-1, 1), L)], fill=(84, 98, 52, 255), width=2)
for y in range(24, 32):     # darker toward the base, fading into bleed
    d.line([(0, y), (176, y)], fill=(40, 30, 22, 40 + (y - 24) * 18))
sk.save(f"{OUT}/skirt_grassland_01.png")

# slash: a tapered bright crescent sweeping over 8 frames (no full ring on frame 0)
N = 8; strip = Image.new("RGBA", (256 * N, 256)); S = 2
def crescent(head, trail, R, wmax):
    outer, inner = [], []
    for i in range(41):
        u = i / 40; a = math.radians(head - trail * (1 - u))
        w = wmax * math.sin(math.pi * u) ** 0.8 * (0.35 + 0.65 * u)
        outer.append((256 + R * math.cos(a), 256 + R * math.sin(a)))
        inner.append((256 + (R - w) * math.cos(a), 256 + (R - w) * math.sin(a)))
    return outer + inner[::-1]
for f in range(N):
    t = (f + 1) / N
    head = -80 + 170 * min(1.0, t * 1.6)
    trail = 150 * min(1.0, t * 2.2) * (1.0 if t < 0.6 else max(0.15, 1 - (t - 0.6) * 2))
    fade = 1.0 if t < 0.6 else max(0.0, 1 - (t - 0.6) * 2.2)
    fr = Image.new("RGBA", (512, 512)); d = ImageDraw.Draw(fr)
    d.polygon(crescent(head, trail, 190, 64), fill=(255, 214, 150, int(150 * fade)))
    d.polygon(crescent(head, trail * 0.9, 182, 40), fill=(255, 244, 220, int(220 * fade)))
    d.polygon(crescent(head, trail * 0.7, 176, 16), fill=(255, 255, 255, int(255 * fade)))
    fr = fr.filter(ImageFilter.GaussianBlur(2)).resize((256, 256), Image.LANCZOS)
    strip.alpha_composite(fr, (256 * f, 0))
strip.save(f"{OUT}/fx_slash_01.png")
print("ok")
