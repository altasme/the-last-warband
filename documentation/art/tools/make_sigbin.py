"""Sigbin concept rig (handoff §5): 256x256, pivot (128,232), facing right.
Look is PH until design's DES-1b brief: dark, hunched, long-eared,
whip-tailed night creature with its head carried low."""
import json, sys
OUT = sys.argv[1]; INK = "#120f12"
def svg(b, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">'
            f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6a6470"/>'
            f'<stop offset="1" stop-color="#1f1c22"/></linearGradient>{defs}</defs>{b}</svg>')
def p(d, fill="url(#g)", sw=3): return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def leg(pts, w, c):
    s = " ".join(f"{x},{y}" for x, y in pts)
    return (f'<polyline points="{s}" fill="none" stroke="{INK}" stroke-width="{w+5}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<polyline points="{s}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
parts = {
 "legs_back":  leg([(100,168),(80,196),(96,228),(106,228)], 11, "#2a262d") + leg([(92,166),(70,198),(84,228),(94,228)], 12, "#3a3540"),
 "tail":       f'<path d="M82,156 Q48,150 40,118 Q36,96 56,84" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
               f'<path d="M82,156 Q48,150 40,118 Q36,96 56,84" fill="none" stroke="#4a4550" stroke-width="3.5" stroke-linecap="round"/>',
 "body":       p("M80,170 Q78,132 112,124 Q148,118 166,148 Q172,176 156,190 Q120,198 92,190 Q80,184 80,170 Z")
               + "".join(f'<path d="M{x},{132+i%2*4} l-4,-10" stroke="{INK}" stroke-width="2"/>' for i, x in enumerate(range(100,156,8))),
 "legs_front": leg([(150,182),(146,208),(150,228),(160,228)], 11, "#2a262d") + leg([(160,180),(164,206),(166,228),(176,228)], 12, "#45404b"),
 "head":       p("M162,152 Q176,140 196,146 L226,166 Q228,174 220,176 L188,178 Q166,176 162,152 Z")
               + p("M172,148 Q160,112 146,96 Q168,104 184,142 Z", "#3a3540", 2.5)
               + p("M182,146 Q178,108 170,90 Q190,106 192,144 Z", "url(#g)", 2.5)
               + f'<ellipse cx="196" cy="156" rx="4" ry="3" fill="#e2d86a" stroke="{INK}" stroke-width="1.5"/>',
 "jaw":        p("M186,176 L222,176 Q218,188 196,188 Q186,186 186,176 Z", "#2a262d", 2.5)
               + "".join(f'<path d="M{x},176 l2,5 l2,-5" fill="#e8e2d0" stroke="{INK}" stroke-width="1"/>' for x in range(194,218,6)),
}
rig = {"canvas": [256, 256], "pivot": [128, 232], "parts": []}
z = {"legs_back": 0, "tail": 0, "body": 1, "legs_front": 2, "head": 3, "jaw": 4}
piv = {"legs_back": [96,170], "tail": [82,156], "body": [124,160], "legs_front": [154,180], "head": [170,156], "jaw": [188,178]}
for k, b in parts.items():
    fid = f"creature_sigbin_{k}_01"
    open(f"{OUT}/{fid}.svg", "w").write(svg(b))
    rig["parts"].append({"id": k, "file": fid, "z": z[k], "rot_pivot": piv[k]})
json.dump(rig, open(f"{OUT}/creature_sigbin_rig.json", "w"), indent=1)
