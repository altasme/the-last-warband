"""Code-generated concept sample for the paper-doll rig (handoff §3).

Writes one SVG per layer on the exact rig canvas (192x256, pivot 96,232,
neck 98,94, main grip 128,152, off grip 66,146), facing right, lit from the
upper left, no ground shadow. render_svgs.js turns them into PNGs and
composite.py stacks them. Concept only: not delivered art ids.
"""
import json, os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
INK = "#1b1510"
W, H = 192, 256

# ---------- helpers ----------------------------------------------------------

def svg(body, w=W, h=H, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}"><defs>{defs}</defs>{body}</svg>')

def grad(gid, light, dark):
    # light from upper left
    return (f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{light}"/><stop offset="1" stop-color="{dark}"/>'
            f'</linearGradient>')

def limb(pts, w, fill, ink=INK):
    p = " ".join(f"{x},{y}" for x, y in pts)
    return (f'<polyline points="{p}" fill="none" stroke="{ink}" stroke-width="{w+4}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<polyline points="{p}" fill="none" stroke="{fill}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')

def shape(d, fill, sw=2.5):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'

def line(x1, y1, x2, y2, c, w=2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'

# Rig geometry (shared body envelope, handoff §3.1 / §3.4)
BACK_ARM = [(80, 104), (74, 126), (66, 144)]
FRONT_ARM = [(118, 104), (126, 128), (128, 150)]
BACK_LEG = [(90, 158), (88, 194), (86, 226)]
FRONT_LEG = [(106, 158), (110, 194), (112, 226)]
TORSO = "M76,101 Q98,96 122,101 Q128,122 118,160 L82,160 Q72,130 76,101 Z"
HIPS = "M80,150 L120,150 L120,170 Q100,176 80,170 Z"

LAYERS = {}   # art_id -> (svg_fn(palette) , mask palette or None)

def add(art_id, fn, mask=None):
    LAYERS[art_id] = (fn, mask)

# ---------- body (skin only + plain under-loincloth) -------------------------

def body(skin, skin_dk):
    def f(P):
        s, d = P.get("skin", skin), P.get("skin_dk", skin_dk)
        g = grad("sk", s, d)
        b = ""
        b += limb(BACK_ARM, 12, d)
        b += limb(BACK_LEG, 15, d)
        b += f'<ellipse cx="84" cy="229" rx="9" ry="4.5" fill="{d}" stroke="{INK}" stroke-width="2.5"/>'
        b += shape("M92,84 L104,84 L105,101 L91,101 Z", "url(#sk)")          # neck
        b += shape(TORSO, "url(#sk)")
        b += shape(HIPS, P.get("under", "#6b5a48"))                           # plain underlayer
        b += limb(FRONT_LEG, 16, s)
        b += f'<ellipse cx="114" cy="229" rx="10" ry="5" fill="{s}" stroke="{INK}" stroke-width="2.5"/>'
        b += limb(FRONT_ARM, 13, s)
        b += f'<circle cx="66" cy="146" r="6" fill="{d}" stroke="{INK}" stroke-width="2.5"/>'
        b += f'<circle cx="128" cy="152" r="6.5" fill="{s}" stroke="{INK}" stroke-width="2.5"/>'
        return svg(b, defs=g)
    return f

add("body_male_01", body("#c68a5e", "#8f5a38"))   # warm brown
add("body_male_02", body("#e0b08c", "#a8775a"))   # lighter
add("body_male_03", body("#a46a44", "#6d4126"))   # deeper

# ---------- heads, hair, beards ---------------------------------------------

def head(skin, skin_dk, brow=0):
    def f(P):
        b = (shape("M86,62 Q86,52 100,53 Q114,53 115,64 L117,74 L114,76 Q114,86 106,90 "
                   "Q96,93 89,86 Q84,78 86,62 Z", "url(#hd)"))
        b += f'<ellipse cx="90" cy="73" rx="4" ry="6" fill="{skin_dk}" stroke="{INK}" stroke-width="2"/>'
        b += f'<ellipse cx="108" cy="69" rx="2" ry="2.4" fill="{INK}"/>'
        b += line(103, 64 + brow, 112, 63, INK, 2.2)
        b += line(106, 83, 112, 82, "#5a2e22", 1.8)
        return svg(b, defs=grad("hd", skin, skin_dk))
    return f

add("head_01", head("#c68a5e", "#8f5a38"))
add("head_02", head("#e0b08c", "#a8775a", brow=-1))
add("head_03", head("#a46a44", "#6d4126", brow=1))

def hair(col, long=False):
    def f(P):
        back = "L84,86 Q80,80 82,70" if long else "L86,74 Q83,68 85,62"
        d = f"M85,64 Q86,48 102,49 Q116,50 116,62 Q108,57 98,60 Q92,62 91,70 {back} Z"
        return svg(shape(d, col))
    return f

add("hair_short_01", hair("#1e1612"))
add("hair_long_01", hair("#15100c", long=True))

def beard(col, full=True):
    def f(P):
        d = ("M90,80 Q96,90 104,92 Q112,91 116,82 Q114,96 104,100 Q92,99 90,80 Z" if full
             else "M100,84 Q108,82 114,80 Q114,88 106,90 Q100,90 100,84 Z")
        return svg(shape(d, col, 2))
    return f

add("beard_full_01", beard("#2a1d15"))
add("beard_goatee_01", beard("#3a2a1e", full=False))

# ---------- body armor / clothing (with tint masks: G primary, B trim) -------

def sleeves(c):
    return limb(BACK_ARM[:2] + [(72, 132)], 15, c) + limb(FRONT_ARM[:2] + [(127, 134)], 16, c)

def castilian_rodelero(P):
    cloth, trim, steel = P["cloth"], P["trim"], P["steel"]
    b = sleeves(cloth)
    # trunk hose (puffed, slashed) + dark hose
    b += limb(BACK_LEG[1:], 12, P["hose"]) + limb(FRONT_LEG[1:], 13, P["hose"])
    b += shape("M78,150 Q74,176 86,186 L98,180 L110,188 Q126,178 122,150 Z", trim)
    for x in (86, 96, 106, 116):
        b += line(x, 156, x - 2, 182, cloth, 3)
    # peascod breastplate
    b += shape("M78,100 Q98,94 122,100 Q130,128 116,158 L84,158 Q74,128 78,100 Z", steel)
    b += line(100, 100, 104, 156, P["steel_dk"], 2)
    b += shape("M80,155 L120,155 L119,163 L81,163 Z", trim, 2)          # belt
    return svg(b, defs=grad("st", "#e6e8ea", "#7d858c"))

add("armor_body_castilian_breastplate_01", castilian_rodelero,
    mask=True)

def castilian_arquebusier(P):
    b = sleeves(P["cloth"])
    b += limb(BACK_LEG[1:], 13, P["hose"]) + limb(FRONT_LEG[1:], 14, P["hose"])
    b += shape("M80,154 Q76,180 88,188 L100,182 L112,190 Q126,180 120,154 Z", P["cloth"])
    # buff coat
    b += shape("M77,100 Q98,94 123,100 Q130,130 120,170 L80,170 Q72,130 77,100 Z", P["leather"])
    b += line(100, 102, 100, 168, P["leather_dk"], 2)
    # bandolier with powder charges
    b += shape("M80,104 L86,100 L124,158 L118,164 Z", P["trim"], 2)
    for i in range(5):
        x, y = 88 + i * 7, 114 + i * 10
        b += f'<rect x="{x-3}" y="{y}" width="7" height="11" rx="2" fill="#5b3b22" stroke="{INK}" stroke-width="1.8"/>'
    # boots
    b += limb([(86, 206), (86, 224)], 16, "#3b2a1c") + limb([(112, 206), (112, 224)], 17, "#4a3423")
    return svg(b)

add("armor_body_castilian_buffcoat_01", castilian_arquebusier, mask=True)

def tagalog_kangan_bahag(P):
    b = limb(BACK_ARM[:2] + [(76, 118)], 15, P["cloth"]) + limb(FRONT_ARM[:2] + [(123, 118)], 16, P["cloth"])
    # kangan: collarless short-sleeved jacket, open front  (colour PH)
    b += shape("M77,100 Q98,95 122,100 Q127,126 120,152 L80,152 Q72,126 77,100 Z", P["cloth"])
    b += shape("M96,99 L104,99 L102,152 L98,152 Z", P["skin_show"], 1.5)
    # bahag: loincloth, front flap hanging (colour PH)
    b += shape("M80,148 L120,148 L120,162 Q100,168 80,162 Z", P["trim"])
    b += shape("M100,160 L112,160 L110,200 L102,198 Z", P["trim"])
    return svg(b)

add("armor_body_tagalog_kangan_01", tagalog_kangan_bahag, mask=True)

def bandit_rags(P):
    b = limb(BACK_ARM[:2] + [(72, 130)], 14, P["cloth"]) + limb(FRONT_ARM[:2] + [(126, 130)], 15, P["cloth"])
    b += limb(BACK_LEG[:2] + [(88, 206)], 15, P["hose"]) + limb(FRONT_LEG[:2] + [(110, 206)], 16, P["hose"])
    b += shape("M77,101 Q98,96 122,101 Q127,128 121,166 L108,160 L100,170 L90,162 L80,168 Q72,130 77,101 Z", P["cloth"])
    b += shape("M108,118 L118,116 L119,128 L108,130 Z", P["trim"], 1.8)   # patch
    b += shape("M80,150 L121,150 L120,157 L81,157 Z", "#7a6040", 2)        # rope belt
    return svg(b)

add("armor_body_bandit_rags_01", bandit_rags, mask=True)

# Colour tokens for armor (normal) vs mask render (G primary cloth, B trim).
ARMOR_PAL = {
    "armor_body_castilian_breastplate_01": dict(cloth="#9c2a24", trim="#c8952e", hose="#3a2a22",
                                                 steel="url(#st)", steel_dk="#5f666c"),
    "armor_body_castilian_buffcoat_01": dict(cloth="#9c2a24", trim="#c8952e", hose="#3a2a22",
                                              leather="#b8915c", leather_dk="#7d5f38"),
    "armor_body_tagalog_kangan_01": dict(cloth="#1f2a44", trim="#b02a2a", skin_show="#c68a5e"),
    "armor_body_bandit_rags_01": dict(cloth="#b9ae94", trim="#6e6650", hose="#5a4a38"),
}
MASK_PAL = dict(cloth="#00ff00", trim="#0000ff", hose="#000000", steel="#000000", steel_dk="#000000",
                leather="#000000", leather_dk="#000000", skin_show="#000000")

# ---------- helmets / headwear -----------------------------------------------

def morion(P):
    d = ("M70,58 Q76,70 100,68 Q124,70 132,58 Q128,72 116,74 L86,74 Q72,72 70,58 Z")
    b = shape("M84,70 Q84,46 100,44 Q118,46 118,70 Z", "url(#mo)")
    b += shape("M88,50 Q100,22 114,50 Z", "url(#mo)", 2)                  # comb
    b += shape(d, "url(#mo)")
    b += line(88, 66, 114, 66, "#c8952e", 2)
    return svg(b, defs=grad("mo", "#f1f3f5", "#727a82"))

def cabasset(P):
    b = shape("M86,66 Q84,44 100,40 Q116,44 116,66 Z", "url(#ca)")
    b += shape("M98,40 L101,32 L104,40 Z", "url(#ca)", 2)
    b += shape("M78,64 L124,64 Q122,72 100,71 Q80,72 78,64 Z", "url(#ca)")
    return svg(b, defs=grad("ca", "#e8eaec", "#6e767e"))

def putong(P):   # Tagalog head cloth (colour PH)
    b = shape("M84,64 Q84,48 100,48 Q116,48 117,62 Q104,58 92,62 Q86,66 84,64 Z", "#b02a2a")
    b += shape("M84,58 Q76,62 74,76 Q80,72 86,66 Z", "#8c1f1f", 2)          # tail at back
    b += line(88, 55, 114, 54, "#d9b25a", 1.6)
    return svg(b)

def headband(P):
    return svg(shape("M86,58 Q100,54 116,58 L116,64 Q100,60 86,64 Z", "#5d5240", 2)
               + shape("M86,60 L78,68 L82,70 L88,63 Z", "#5d5240", 1.8))

add("helmet_castilian_morion_01", morion)
add("helmet_castilian_cabasset_01", cabasset)
add("helmet_tagalog_putong_01", putong)
add("helmet_bandit_headband_01", headband)
HELMET_FLAGS = {
    "helmet_castilian_morion_01": {"hides_hair": True, "hides_beard": False},
    "helmet_castilian_cabasset_01": {"hides_hair": True, "hides_beard": False},
    "helmet_tagalog_putong_01": {"hides_hair": True, "hides_beard": False},
    "helmet_bandit_headband_01": {"hides_hair": False, "hides_beard": False},
}

# ---------- weapons (grip at 128,152) ----------------------------------------

def espada(P):
    b = shape("M126,148 L150,88 L154,90 L131,150 Z", "url(#bl)", 2)        # blade
    b += line(118, 144, 140, 154, INK, 6) + line(118, 144, 140, 154, "#c8952e", 3.5)  # guard
    b += line(130, 154, 124, 166, INK, 7) + line(130, 154, 124, 166, "#4a2e1c", 4)   # grip
    b += f'<circle cx="123" cy="168" r="3.5" fill="#c8952e" stroke="{INK}" stroke-width="2"/>'
    return svg(b, defs=grad("bl", "#ffffff", "#8a939b"))

def arquebus(P):
    b = shape("M100,170 L108,160 L134,146 L136,152 L116,168 L104,178 Z", "#6b4226")   # stock
    b += shape("M130,146 L184,114 L186,118 L134,152 Z", "#4d5359", 2)              # barrel
    b += f'<rect x="126" y="142" width="8" height="5" fill="#8c6a3a" stroke="{INK}" stroke-width="1.5" transform="rotate(-30 130 144)"/>'
    b += '<path d="M120,154 Q114,166 124,170 Q132,172 128,180" fill="none" stroke="#c9a77a" stroke-width="1.6"/>'  # match cord
    b += f'<circle cx="128" cy="180" r="2" fill="#ff7a2a"/>'
    return svg(b)

def sibat(P):   # Tagalog spear (blade form PH)
    b = line(118, 228, 146, 30, INK, 6) + line(118, 228, 146, 30, "#8a6a42", 3.5)
    b += shape("M145,36 Q150,18 152,6 Q156,20 151,38 Z", "url(#sp)", 2)
    b += line(144, 40, 149, 37, "#c8952e", 3)
    return svg(b, defs=grad("sp", "#ffffff", "#8a939b"))

def club(P):
    b = shape("M126,156 L146,108 Q152,96 158,104 L134,160 Z", "#7b5634")
    for x, y in ((148, 108), (152, 118), (144, 120)):
        b += f'<circle cx="{x}" cy="{y}" r="2.2" fill="#4d3420" stroke="{INK}" stroke-width="1.2"/>'
    return svg(b)

add("weapon_espada_01", espada)
add("weapon_arquebus_01", arquebus)
add("weapon_sibat_01", sibat)
add("weapon_club_01", club)

# ---------- shields (centred on 66,146) --------------------------------------

def rodela(P):
    b = f'<ellipse cx="66" cy="146" rx="22" ry="29" fill="url(#ro)" stroke="{INK}" stroke-width="3"/>'
    b += f'<ellipse cx="66" cy="146" rx="18" ry="25" fill="none" stroke="#c8952e" stroke-width="2"/>'
    b += f'<ellipse cx="68" cy="144" rx="6" ry="8" fill="url(#ro)" stroke="{INK}" stroke-width="2"/>'
    return svg(b, defs=grad("ro", "#f4f5f6", "#6c747c"))

def kalasag(P):   # tall wooden shield (shape and paint PH, pending design brief)
    b = f'<rect x="51" y="102" width="30" height="88" rx="12" fill="url(#ka)" stroke="{INK}" stroke-width="3"/>'
    b += f'<rect x="56" y="118" width="20" height="56" rx="6" fill="none" stroke="#b02a2a" stroke-width="3"/>'
    b += line(66, 106, 66, 186, "#5b3b22", 1.5)
    return svg(b, defs=grad("ka", "#a77b4b", "#5e4128"))

add("shield_castilian_rodela_01", rodela)
add("shield_tagalog_kalasag_01", kalasag)

# ---------- write ------------------------------------------------------------

for art_id, (fn, mask) in LAYERS.items():
    pal = ARMOR_PAL.get(art_id, {})
    open(f"{OUT}/{art_id}.svg", "w").write(fn(pal))
    if mask:
        mpal = dict(MASK_PAL)
        open(f"{OUT}/{art_id}_mask.svg", "w").write(fn(mpal))

for hid, flags in HELMET_FLAGS.items():
    json.dump(flags, open(f"{OUT}/{hid}.json", "w"))
print(len(LAYERS), "layers")
