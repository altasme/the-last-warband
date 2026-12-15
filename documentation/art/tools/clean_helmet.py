"""Remove hair / skin / straps hanging below a worn helmet layer's brim.
Per column, the helmet ends at its lowest steel pixel (low saturation, smoothed across
neighbouring columns so single drips go); anything below is cleared, and so is warm
skin/hair colour from the brim line down. Columns with no steel are cleared below the brim line (the widest opaque row).
Rivets, brass and the dark lining above the brim edge are kept. Then only the main piece stays.
usage: python clean_helmet.py <in.png> <out.png>"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA"); a = np.asarray(im).copy()
alpha = a[..., 3] > 0
brim = int(np.argmax(alpha.sum(1)))
hsv = np.asarray(im.convert("RGB").convert("HSV")).astype(np.float32) / 255
steel = alpha & (hsv[..., 1] < 0.22) & (hsv[..., 2] > 0.30)
ends = np.empty(a.shape[1], int)
for x in range(a.shape[1]):
    col = np.nonzero(steel[: brim + 14, x])[0]
    ends[x] = (col.max() + 1) if col.size else brim + 1
ends = ndimage.median_filter(ends, size=9, mode="nearest")      # drop single-column drips
hue = hsv[..., 0] * 360
warm = alpha & ((hue <= 34) | (hue >= 345)) & (hsv[..., 1] >= 0.28)
cleared = 0
for x in range(a.shape[1]):
    cut = np.zeros(a.shape[0], bool); cut[ends[x]:] = True
    cut |= warm[:, x] & (np.arange(a.shape[0]) >= brim - 1)   # skin/hair at or below the brim line
    cleared += int((alpha[:, x] & cut).sum()); a[cut, x, 3] = 0
lab, n = ndimage.label(a[..., 3] > 0)
if n > 1:
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    a[(lab != 1 + int(np.argmax(sizes))) & (lab > 0), 3] = 0
Image.fromarray(a, "RGBA").save(dst)
print(f"{src}: brim row {brim}, cleared {cleared} px")
