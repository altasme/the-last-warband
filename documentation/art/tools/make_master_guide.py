"""A0 last test: master-character guide (handoff §3.1 anchors kept; head line
raised per CR-ART-02 draft). Writes the fully kitted Rodelero as one 4x guide,
plus per-layer region masks on the 192x256 canvas used to split the painted
removal chain back into layers.
usage: python make_master_guide.py <out_dir>"""
import os, subprocess, sys
from PIL import Image
OUT = sys.argv[1]; S = os.path.join(OUT, "src"); os.makedirs(S, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
INK = "#1b1510"
def svg(b): return f'<svg xmlns="http://www.w3.org/2000/svg" width="192" height="256" viewBox="0 0 192 256">{b}</svg>'
def limb(pts, w, c):
    p = " ".join(f"{x},{y}" for x, y in pts)
    return (f'<polyline points="{p}" fill="none" stroke="{INK}" stroke-width="{w+4}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
def sh(d, c, w=2.5): return f'<path d="{d}" fill="{c}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
def circ(x, y, r, c): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="2.5"/>'
SK, SKD = "#c08458", "#8a5534"
# compact, broad body: neck (98,94), grips (128,152) / (66,146), waist y160, pivot (96,232)
BODY = (limb([(76, 106), (66, 127), (65, 142)], 15, SKD)                       # back arm
        + limb([(90, 162), (86, 196), (84, 222)], 19, SKD)                      # back leg
        + f'<ellipse cx="90" cy="228" rx="13" ry="6" fill="{SKD}" stroke="{INK}" stroke-width="2.5"/>'
        + sh("M90,82 L106,82 L107,102 L89,102 Z", SK)                           # neck
        + sh("M70,104 Q96,94 126,104 Q132,128 120,162 L78,162 Q66,130 70,104 Z", SK)
        + sh("M78,152 L120,152 L121,172 Q100,178 77,172 Z", "#4a3f33")          # loincloth
        + limb([(108, 162), (112, 196), (112, 222)], 20, SK)                    # front leg
        + f'<ellipse cx="119" cy="228" rx="14" ry="6.5" fill="{SK}" stroke="{INK}" stroke-width="2.5"/>'
        + limb([(122, 106), (131, 129), (128, 146)], 16, SK)                    # front arm
        + circ(66, 146, 8, SKD) + circ(128, 152, 8.5, SK))                      # fists on the grips
HEAD = (sh("M77,64 Q77,42 100,42 Q121,42 123,60 L126,72 L122,75 Q122,88 111,93 Q98,97 88,90 Q77,82 77,64 Z", SK)
        + f'<ellipse cx="82" cy="70" rx="5" ry="8" fill="{SKD}" stroke="{INK}" stroke-width="2"/>'
        + f'<ellipse cx="111" cy="65" rx="2.6" ry="3" fill="{INK}"/>'
        + f'<line x1="104" y1="58" x2="117" y2="57" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
        + f'<line x1="108" y1="82" x2="117" y2="81" stroke="#5a2e22" stroke-width="2.2" stroke-linecap="round"/>')
HAIR = sh("M77,62 Q76,38 102,38 Q124,40 123,56 Q112,49 100,52 Q90,54 88,64 L86,74 Q78,72 77,62 Z", "#1e1612")
BEARD = sh("M84,80 Q94,94 106,96 Q118,95 123,82 Q122,100 106,104 Q88,102 84,80 Z", "#2a1d15", 2)
ARMOR = (limb([(76, 106), (68, 126)], 19, "#9c2a24") + limb([(122, 106), (130, 128)], 20, "#9c2a24")
         + sh("M74,152 Q68,182 84,190 L98,184 L112,192 Q130,182 124,152 Z", "#c8952e")
         + "".join(f'<line x1="{x}" y1="158" x2="{x-2}" y2="186" stroke="#9c2a24" stroke-width="4"/>' for x in (84, 95, 106, 117))
         + limb([(86, 192), (84, 220)], 18, "#3a2a22") + limb([(112, 194), (112, 220)], 19, "#3a2a22")
         + sh("M72,102 Q97,94 126,102 Q134,130 118,160 L80,160 Q66,130 72,102 Z", "#c9ced3")
         + '<line x1="100" y1="100" x2="103" y2="158" stroke="#7d858c" stroke-width="2.5"/>'
         + sh("M78,156 L120,156 L119,165 L79,165 Z", "#c8952e", 2))
HELMET = ('<g transform="translate(0 -12)">' + sh("M78,62 Q78,32 100,30 Q124,32 124,62 Z", "#c9ced3")
          + sh("M86,40 Q100,6 116,40 Z", "#c9ced3", 2.5)
          + sh("M60,50 Q70,66 100,64 Q130,66 142,50 Q138,70 120,72 L82,72 Q64,70 60,50 Z", "#c9ced3")
          + '<line x1="82" y1="60" x2="120" y2="60" stroke="#c8952e" stroke-width="3"/></g>')
WEAPON = (sh("M125,147 L152,84 L157,86 L131,150 Z", "#e6e8ea", 2)
          + f'<line x1="116" y1="143" x2="142" y2="155" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
          + '<line x1="116" y1="143" x2="142" y2="155" stroke="#c8952e" stroke-width="4" stroke-linecap="round"/>'
          + f'<line x1="130" y1="158" x2="125" y2="168" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
          + circ(124, 170, 3.5, "#c8952e"))
SHIELD = (f'<ellipse cx="66" cy="146" rx="25" ry="33" fill="#c9ced3" stroke="{INK}" stroke-width="3"/>'
          + '<ellipse cx="66" cy="146" rx="20" ry="28" fill="none" stroke="#c8952e" stroke-width="2.5"/>'
          + f'<ellipse cx="68" cy="144" rx="7" ry="9" fill="#e6e8ea" stroke="{INK}" stroke-width="2"/>')
LAYERS = {"body": BODY, "head": HEAD, "hair": HAIR, "beard": BEARD, "armor": ARMOR,
          "helmet": HELMET, "weapon": WEAPON, "shield": SHIELD}
for k, b in LAYERS.items(): open(f"{S}/{k}.svg", "w").write(svg(b))
order = ["body", "armor", "head", "beard", "hair", "helmet", "weapon", "shield"]
open(f"{S}/master.svg", "w").write(svg("".join(LAYERS[k] for k in order if k != "hair")))  # helmet hides hair
subprocess.run(["node", f"{HERE}/render_svgs.js", S, "1"], check=True)
subprocess.run(["node", f"{HERE}/render_svgs.js", S, "4", "@4x"], check=True)
g = Image.new("RGBA", (768, 1024), (64, 150, 72, 255))   # flat green: nothing in the kit is green; g.alpha_composite(Image.open(f"{S}/master@4x.png").convert("RGBA"))
g.convert("RGB").save(f"{OUT}/t0_master_guide.png")
for f in os.listdir(S):
    if "@4x" in f and not f.startswith("master"): os.remove(f"{S}/{f}")
print("ok")
