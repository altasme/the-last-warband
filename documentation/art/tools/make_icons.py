"""Item icons (handoff §8): 128x128 RGBA, transparent, no text.
Input: separately painted item images on a flat green background (never cut from worn layers).
usage: python make_icons.py <out_dir> <icon_name>=<image> ...
Removes the background, despills green, trims, fits with a small margin, centres."""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session

SIZE, PAD = 128, 6
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
sess = new_session("isnet-general-use")
for spec in sys.argv[2:]:
    name, path = spec.split("=", 1)
    im = remove(Image.open(path).convert("RGBA"), session=sess)
    a = np.asarray(im).astype(np.float32)
    a[..., 1] = np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2]) + 6)   # green despill
    a[..., 3][a[..., 3] < 24] = 0
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
    im = im.crop(im.getbbox())
    s = (SIZE - 2 * PAD) / max(im.size)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1, percent=60, threshold=2))
    c = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    c.alpha_composite(im, ((SIZE - im.width) // 2, (SIZE - im.height) // 2))
    c.save(os.path.join(out, f"{name}.png"))
    print(name, im.size)
