"""UI kit (handoff §8, §10) from painted material textures: 9-slice panels and buttons with
sidecar margins. No text, no icons baked in.
usage: python make_ui_kit.py <out_dir> <wood.png> <parchment.png>
- ui_panel_dark_01 (256x256, margins 24): wood, dark frame, bevel, iron corner rivets
- ui_panel_parchment_01 (256x256, margins 24): parchment inset in a thin wood frame
- ui_button_01_{normal,pressed,disabled,selected} (192x128, margins 28)
- ui_slot_01 (128x128, margins 20): dark recessed slot for item icons"""
import os, sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
OUT, WOOD, PARCH = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
wood = Image.open(WOOD).convert("RGB"); parch = Image.open(PARCH).convert("RGB")
def tex(src, w, h, x=0, y=0, scale=0.5):
    s = src.resize((int(src.width * scale), int(src.height * scale)), Image.LANCZOS)
    return s.crop((x, y, x + w, y + h)).convert("RGBA")
def shade(im, k):
    a = np.asarray(im).astype(np.float32); a[..., :3] *= k[..., None] if np.ndim(k) else k
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
def bevel(w, h, m, up=True, strength=0.35):
    """per-pixel brightness: light on top/left edges, dark on bottom/right, flat inside."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    k = np.ones((h, w), np.float32)
    top = np.clip(1 - yy / m, 0, 1); left = np.clip(1 - xx / m, 0, 1)
    bot = np.clip(1 - (h - 1 - yy) / m, 0, 1); right = np.clip(1 - (w - 1 - xx) / m, 0, 1)
    hi, lo = np.maximum(top, left) ** 2, np.maximum(bot, right) ** 2
    s = 1 if up else -1
    return k + s * strength * hi - s * strength * lo
def outline(im, col=(18, 12, 8, 255), width=3, radius=10):
    w, h = im.size; m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius, fill=255)
    out = Image.new("RGBA", (w, h)); out.paste(im, (0, 0), m)
    ImageDraw.Draw(out).rounded_rectangle([0, 0, w - 1, h - 1], radius, outline=col, width=width); return out
def rivets(im, m):
    d = ImageDraw.Draw(im); w, h = im.size
    for cx, cy in [(m // 2 + 2, m // 2 + 2), (w - m // 2 - 3, m // 2 + 2), (m // 2 + 2, h - m // 2 - 3), (w - m // 2 - 3, h - m // 2 - 3)]:
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(58, 56, 54, 255), outline=(14, 12, 10, 255), width=2)
        d.ellipse([cx - 3, cy - 3, cx, cy], fill=(150, 146, 136, 255))
    return im
def save(im, name, margins):
    im.save(f"{OUT}/{name}.png"); json.dump({"margins": margins}, open(f"{OUT}/{name}.json", "w"))
# dark wood panel
W = H = 256; M = 24
p = tex(wood, W, H); p = shade(p, 0.78)
frame = np.ones((H, W), np.float32); yy, xx = np.mgrid[0:H, 0:W]
inner = (xx >= M) & (xx < W - M) & (yy >= M) & (yy < H - M)
frame[inner] = 0.72                                             # inner field sits darker than the frame
p = shade(p, frame * bevel(W, H, 12))
d = ImageDraw.Draw(p); d.rectangle([M - 2, M - 2, W - M + 1, H - M + 1], outline=(16, 10, 6, 200), width=2)
d.line([(M - 1, H - M + 2), (W - M + 2, H - M + 2)], fill=(120, 92, 60, 120)); d.line([(W - M + 2, M - 1), (W - M + 2, H - M + 2)], fill=(120, 92, 60, 120))
save(rivets(outline(p), M), "ui_panel_dark_01", [M, M, M, M])
# parchment panel
q = tex(wood, W, H, 100, 140); q = shade(q, bevel(W, H, 10) * 0.85)
pa = tex(parch, W - 2 * M + 8, H - 2 * M + 8, 40, 60)
pk = np.ones((pa.height, pa.width), np.float32); py, px = np.mgrid[0:pa.height, 0:pa.width]
edge = np.minimum(np.minimum(px, pa.width - 1 - px), np.minimum(py, pa.height - 1 - py)).astype(np.float32)
pk = 0.72 + 0.28 * np.clip(edge / 14, 0, 1)                      # burnished edge
q.alpha_composite(shade(pa, pk), (M - 4, M - 4))
ImageDraw.Draw(q).rectangle([M - 5, M - 5, W - M + 4, H - M + 4], outline=(30, 20, 12, 255), width=2)
save(outline(q), "ui_panel_parchment_01", [M, M, M, M])
# buttons
BW, BH, BM = 192, 128, 28
base = tex(wood, BW, BH, 200, 300)
def button(state):
    b = base.copy()
    if state == "pressed": b = shade(b, bevel(BW, BH, 14, up=False, strength=0.5) * 0.62)
    else: b = shade(b, bevel(BW, BH, 14, strength=0.45) * (1.1 if state != "disabled" else 0.8))
    if state == "disabled": b = ImageEnhance.Color(b).enhance(0.25)
    b = outline(b, radius=12)
    if state == "selected":
        ImageDraw.Draw(b).rounded_rectangle([3, 3, BW - 4, BH - 4], 10, outline=(196, 150, 70, 255), width=4)
        ImageDraw.Draw(b).rounded_rectangle([7, 7, BW - 8, BH - 8], 8, outline=(110, 80, 34, 255), width=1)
    return b
for st in ["normal", "pressed", "disabled", "selected"]:
    save(button(st), f"ui_button_01_{st}", [BM, BM, BM, BM])
# item slot
S = 128; s = tex(wood, S, S, 300, 50); s = shade(s, bevel(S, S, 12, up=False) * 0.45)
save(outline(s, radius=8, width=2), "ui_slot_01", [20, 20, 20, 20])
print("ok")
