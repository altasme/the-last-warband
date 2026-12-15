"""UI kit review sheet: a 1920x1080 mock stash screen built only by 9-slicing the kit
(dark panel, parchment panel, slots with the item icons, buttons in all 4 states at 120 px high).
Review labels are drawn by this script, not baked into the assets.
usage: python ui_check.py <ui_dir> <icons_dir> <out.png>"""
import sys, json, glob, os
from PIL import Image, ImageDraw, ImageFont
UI, ICONS, OUT = sys.argv[1:4]
def nine(name, w, h):
    im = Image.open(f"{UI}/{name}.png").convert("RGBA"); l, t, r, b = json.load(open(f"{UI}/{name}.json"))["margins"]
    W, H = im.size; out = Image.new("RGBA", (w, h))
    xs = [(0, l, 0, l), (l, W - r, l, w - r), (W - r, W, w - r, w)]
    ys = [(0, t, 0, t), (t, H - b, t, h - b), (H - b, H, h - b, h)]
    for sx0, sx1, dx0, dx1 in xs:
        for sy0, sy1, dy0, dy1 in ys:
            if dx1 > dx0 and dy1 > dy0:
                out.paste(im.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), Image.LANCZOS), (dx0, dy0))
    return out
c = Image.new("RGBA", (1920, 1080), (40, 44, 36, 255))
try: f = ImageFont.truetype("DejaVuSans.ttf", 24)
except Exception: f = None
d = ImageDraw.Draw(c)
c.alpha_composite(nine("ui_panel_dark_01", 1400, 900), (260, 90))
c.alpha_composite(nine("ui_panel_parchment_01", 620, 760), (300, 140))
icons = sorted(glob.glob(f"{ICONS}/icon_item_*.png"))
for i in range(12):
    x, y = 990 + (i % 4) * 150, 150 + (i // 4) * 150
    c.alpha_composite(nine("ui_slot_01", 136, 136), (x, y))
    if i < len(icons): c.alpha_composite(Image.open(icons[i]).convert("RGBA"), (x + 4, y + 4))
for i, st in enumerate(["normal", "pressed", "disabled", "selected"]):
    x = 990 + (i % 2) * 300; y = 640 + (i // 2) * 170
    c.alpha_composite(nine(f"ui_button_01_{st}", 260, 120), (x, y))
    d.text((x + 8, y + 126), st, fill=(230, 220, 200), font=f)
d.text((20, 20), "UI kit check: 9-sliced panels, slots (with item icons) and buttons (120 px high) on a 1920x1080 mock. Labels are review text only.", fill=(230, 220, 200), font=f)
c.save(OUT); print("ok")
