"""Effect strips (handoff §4.2) from ONE painted effect image on black, animated in code.
usage: python make_fx.py <out_dir> <name>=<image>:<kind> ...   kind: muzzle | burst | spark | spray
Output: <name>.png, a horizontal strip of 8 frames of 256 x 256 (24 fps), frame centre = anchor.
- alpha comes from brightness over black (unpremultiplied), so soft smoke edges stay soft
- muzzle: the orange flash (split off by hue) shows on frames 1-2 only; the smoke grows, drifts
  right and up, and fades. The flash's left (muzzle) end sits on the frame centre, so the engine
  places the frame centre at the weapon muzzle.
- burst: the dust burst scales up from the centre and fades; clods fly a little further out.
- spark: a quick hit flash: full size by frame 2, then shrinks slightly and fades fast (metal hit).
- spray: blood flung from the frame centre (the left end of the painted spray) to the right;
  it stretches out, drops under gravity and fades. The engine mirrors it by attack direction."""
import os, sys
import numpy as np
from PIL import Image
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
N, F = 8, 256
def extract(path, gain=2.4):
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255
    mx = a.max(-1); al = np.clip((mx - 0.04) * gain, 0, 1)
    rgb = np.clip(a / np.maximum(al, 1e-3)[..., None], 0, 1)
    im = Image.fromarray(np.dstack([rgb * 255, al * 255]).astype(np.uint8), "RGBA")
    flash = (a[..., 0] > 0.6) & (a[..., 0] - a[..., 2] > 0.35)   # orange/yellow, judged on the original pixels
    return im, flash
def fade(im, k):
    a = np.asarray(im).copy(); a[..., 3] = (a[..., 3] * k).astype(np.uint8); return Image.fromarray(a, "RGBA")
for spec in sys.argv[2:]:
    name, rest = spec.split("=", 1); path, kind = rest.rsplit(":", 1)
    im, fmask = extract(path, 5.0 if kind == "spray" else 2.4); bb = im.getbbox(); im = im.crop(bb); fmask = fmask[bb[1]:bb[3], bb[0]:bb[2]]
    strip = Image.new("RGBA", (F * N, F))
    if kind == "muzzle":
        fm = fmask; a = np.asarray(im)
        flash = a.copy(); flash[~fm, 3] = 0; smoke = a.copy(); smoke[fm, 3] = 0
        if fm.any():   # the flash's white-hot core is not orange: everything left of the flash's right end is flash, not smoke
            col = fm.sum(0); fx1 = int(np.where(col > col.max() * 0.15)[0].max()); core = np.zeros_like(fm); core[:, :fx1] = True
            flash[core & (a[..., 3] > 0), 3] = a[core & (a[..., 3] > 0), 3]; smoke[core, 3] = 0
        flash, smoke = Image.fromarray(flash, "RGBA"), Image.fromarray(smoke, "RGBA")
        base = 112 / im.width   # smoke reaches ~125 px right of the muzzle at full size: stays in frame
        fx0 = np.where(fm.any(0))[0].min() if fm.any() else 0   # muzzle end (left of flash)
        for f in range(N):
            t = f / (N - 1); fr = Image.new("RGBA", (F, F))
            s = base * (0.55 + 0.55 * t); sm = smoke.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
            sm = fade(sm, min(1, 1.6 * (1 - t)) * (0.6 + 0.4 * min(1, t * 4)))
            fr.alpha_composite(sm, (int(F / 2 - fx0 * s + 14 * t), int(F / 2 - sm.height / 2 - 18 * t)))
            if f < 2:
                fl = flash.resize((max(1, int(im.width * base)), max(1, int(im.height * base))), Image.LANCZOS)
                fr.alpha_composite(fade(fl, 1.0 if f == 0 else 0.55), (int(F / 2 - fx0 * base), int(F / 2 - fl.height / 2)))
            strip.alpha_composite(fr, (f * F, 0))
    elif kind == "spark":
        base = 220 / max(im.size)
        for f in range(N):
            t = f / (N - 1); fr = Image.new("RGBA", (F, F))
            s = base * (0.55 + 0.45 * min(1, t * 3.5) + 0.1 * t)
            k = 1.0 if f < 2 else max(0.0, 1 - (f - 1) / (N - 2)) ** 1.4
            b = fade(im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS), k)
            fr.alpha_composite(b, ((F - b.width) // 2, (F - b.height) // 2))
            strip.alpha_composite(fr, (f * F, 0))
    elif kind == "spray":
        al = np.asarray(im)[..., 3]; cols = np.where((al > 160).sum(0) > 3)[0]
        x0, x1 = cols.min(), cols.max()                                          # spray origin = left end of the dense part
        base = 122 / (x1 - x0)
        for f in range(N):
            t = f / (N - 1); fr = Image.new("RGBA", (F, F))
            sx = base * (0.35 + 0.75 * (1 - (1 - t) ** 2)); sy = base * (0.5 + 0.5 * t)
            b = fade(im.resize((max(1, int(im.width * sx)), max(1, int(im.height * sy))), Image.LANCZOS), min(1, 1.7 * (1 - t) + 0.1))
            fr.alpha_composite(b, (int(F / 2 - x0 * sx), int(F / 2 - b.height / 2 + 30 * t * t)))
            strip.alpha_composite(fr, (f * F, 0))
    else:
        base = 230 / max(im.size)
        for f in range(N):
            t = f / (N - 1); fr = Image.new("RGBA", (F, F))
            s = base * (0.35 + 0.75 * (1 - (1 - t) ** 2))
            b = fade(im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS), min(1, 1.5 * (1 - t) + 0.05))
            fr.alpha_composite(b, ((F - b.width) // 2, (F - b.height) // 2 + int(6 * t)))
            strip.alpha_composite(fr, (f * F, 0))
    strip.save(f"{OUT}/{name}.png"); print(name, strip.size)
