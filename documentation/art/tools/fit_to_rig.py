"""Fit a generated full-figure image onto the rig canvas (handoff §3.1 / §5).
Removes the background, crops to the figure, scales a human to ~180 px tall
(creatures to fit 256x256), and puts the feet on the pivot.
usage: python fit_to_rig.py <in.png> <out.png> [human|creature]
Concept use only: a generated figure is one piece, not separate layers."""
import sys
from PIL import Image
from rembg import remove, new_session

src, dst, kind = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else "human")
im = remove(Image.open(src).convert("RGBA"), session=new_session("isnet-general-use"))
a = im.getchannel("A").point(lambda v: 255 if v > 24 else 0)
im = im.crop(a.getbbox())
if kind == "human":
    cw, ch, piv, maxw, maxh = 192, 256, (96, 232), 186, 228
    s = min(180 / im.height, maxw / im.width, maxh / im.height)
else:
    cw, ch, piv, maxw, maxh = 256, 256, (128, 232), 248, 226
    s = min(maxw / im.width, maxh / im.height)
im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
# feet: horizontal centre of the lowest 8% of opaque rows
al = im.getchannel("A"); h = im.height
rows = al.crop((0, int(h * 0.92), im.width, h)).getbbox() or (0, 0, im.width, 0)
feet_x = (rows[0] + rows[2]) / 2
x = round(piv[0] - feet_x); x = min(max(x, 2), cw - im.width - 2)
canvas = Image.new("RGBA", (cw, ch))
canvas.alpha_composite(im, (x, piv[1] - im.height))
canvas.save(dst)
print(dst, im.size, "at", (x, piv[1] - im.height))
