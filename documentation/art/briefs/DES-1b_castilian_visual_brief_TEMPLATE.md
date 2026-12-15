# DES-1b Visual Brief: Castilian Expedition (check of the existing kit)

**For:** Design (fills this in) → **Art** (corrects and continues from it)
**Template by:** Lead Art · 2026-12-15 · follows design handoff §10.2
**Return as:** a copy of this file named `DES-1b_castilian_visual_brief.md` in this folder, or paste it into a design doc and link it here.
**Covers:** spec §4.4 (Auxiliary, Recruit, Rodelero, Pikeman, Arquebusier, Armored Veteran, Officer), era **c. 1565–1575**: the Legazpi expedition and after.

> **This brief is different from the others.** Art has **already painted** the Castilian Rodelero and Arquebusier kits as a working concept (all `wip`). So §6 is mainly a **check**: mark each delivered piece *correct*, *change* or *wrong*, with sources. The rest of the brief covers what's not painted yet.
> Lowest priority of the four briefs: do Tagalog, Bandits and Sigbin first.

---

## How to fill this in

- **Mark every fact** with one of:
  - `SOURCED`: give the source in §8 and cite it inline, e.g. `[S2 p.45]`.
  - `[VERIFY]`: believed true but not yet checked.
  - `PH`: placeholder.
- **Blank is fine.** Art never invents history: anything blank stays `PH`.
- **Pictures:** link them (armouries, museum pages, period prints) rather than pasting them in.
- **Check pieces on the review sheet:** `documentation/art/a0/fixes/check_clean_cut.png` (worn) and `documentation/art/a2/icons/icons_check.png` (icons).

### Fixed by the art system (design doesn't need to decide these)

- **One base body and pose** for every combat human. Any Castilian item fits any warrior, so local recruits can wear it too.
- **Long weapons (pike, arquebus) are shown at an angle.** Give the real length; art fits it.
- **No text, glow or shadows** in the art. **No female combat bodies** (D-21).
- **Every equippable item has two assets:** the worn layer and a separate icon (design handoff §10.5).

---

## 0. What this brief unlocks

| Art | Milestone | Waiting on |
|---|---|---|
| Confirm or correct the 7 delivered Castilian items (worn + icon) | A0/A2 sign-off | §6 |
| Castilian tint preset (cloth colours) | A2 | §3 |
| Pikeman: `weapon_pike_01` + icon | A1+ | §4, §7.1 |
| Officer, Armored Veteran: their distinguishing gear | A1+ | §4, §7 |
| Recruit, Auxiliary (local): what makes them read as Castilian-side | A1+ | §4 |
| Crossbow (rare, older gear; spec §4.4) | later | §7.3 |
| Castilian outpost (overworld), banner, party token | A4 | §9 |

---

## 1. Identity

**In one line, what a player must feel at a glance:**

> _e.g. "…" (one sentence)_

**Who served in the expedition** besides Castilian-born soldiers (men recruited in New Spain or elsewhere, sailors, other Europeans?), and should any of them look different?

> _…_

**How the expedition must differ at a glance** from the island factions, and how worn or under-supplied it should look (spec: "small, under-supplied"):

> _…_

---

## 2. Silhouette (what must read at phone size)

Name the **2–3 things** that must read at minimum zoom (about 60 px tall on a phone). Art's current answer is **steel helmets with a brim, a steel breastplate, and firearms**; confirm or change it:

1. _…_
2. _…_
3. _…_

---

## 3. Palette and materials

Current art uses **red cloth sleeves, ochre/striped hose, polished steel, tan leather**. Check it:

| Element | Current art | Correct? | Change to | Mark + source |
|---|---|---|---|---|
| Doublet / sleeves | red | | | |
| Hose / breeches | ochre with dark stripes (paned) | | | |
| Steel finish | bright, polished | | _bright, darkened, rusty?_ | |
| Leather | tan buff | | | |
| Boots / footwear | dark leather boots | | | |
| Field signs (sashes, crosses, colours worn to tell friend from foe?) | none | | | |

**Team colours:** the engine recolours cloth (G and B tint masks). Which colours should the Castilian preset use? _…_

---

## 4. Rank cues

| Unit (spec §4.4) | Helmet | Body | Weapon | Distinguishing mark | Current art |
|---|---|---|---|---|---|
| Auxiliary (local) | | | | | — |
| Recruit | | | | | — |
| Rodelero | | | | | morion, breastplate, espada, rodela |
| Pikeman | | | | | — |
| Arquebusier | | | | | cabasset, buff coat, arquebus |
| Armored Veteran | | | | | — |
| Officer | | | | | — |

**How do officers show rank** (plumes, sashes, finer armour, a specific weapon or staff)? _…_

---

## 5. Hair, faces and avoid

| Question | Answer | Mark + source |
|---|---|---|
| Hair and beard fashion for soldiers in 1565–1575 (current art: short hair, full beard) | | |
| Skin-tone range among expedition members (art plans 3 tones, Q-ART-01) | | |
| **Anything that must NOT be shown** | | |

| Avoid (examples to confirm or replace) | Why | Mark + source |
|---|---|---|
| _gear from after 1575 (later 17th-century styles)_ | | |
| _the "conquistador" cliché from 1520s Mexico/Peru if it doesn't fit 1565–1575_ | | |
| _glorifying or caricaturing the expedition; it's one faction among equals_ | | |
| | | |

---

## 6. Check of the delivered kit

Mark each: **✓ correct**, **~ change** (say what), or **✗ wrong** (say what it should be). Check the worn layer and the icon together; they show the same item.

| Art id / icon | What art painted | Verdict | What to change | Mark + source |
|---|---|---|---|---|
| `helmet_castilian_morion_01` / `icon_item_morion` | Steel morion: comb crest, upturned brim, brass rivets | | | |
| `helmet_castilian_cabasset_01` / `icon_item_cabasset` | Steel cabasset: rounded skull with a small stalk on top, narrow brim | | | |
| `armor_body_castilian_breastplate_01` / `icon_item_breastplate` | Steel peascod breastplate with a fauld, over red sleeves; paned ochre hose; leather boots | | | |
| `armor_body_castilian_buffcoat_01` / `icon_item_buffcoat` | Tan buff coat to mid-thigh, red sleeves, bandolier with powder flasks, belt; boots | | | |
| `weapon_espada_01` / `icon_item_espada` | Straight cut-and-thrust sword, brass cross-guard, leather grip, round pommel | | | |
| `shield_castilian_rodela_01` / `icon_item_rodela` | Round convex steel buckler, brass rim, central boss, rivets | | | |
| `weapon_arquebus_01` / `icon_item_arquebus` | Matchlock arquebus, walnut stock, iron barrel, match cord | | | |

**Missing pieces the Rodelero or Arquebusier should have** (e.g. a scabbard, a powder flask, a fork rest, a match cord detail): _…_

---

## 7. Item sheets for what's not painted yet

### 7.1 `weapon_pike_01`: pike (Pikeman)

| Field | Answer | Mark + source |
|---|---|---|
| Overall length | | |
| Head shape and size; any metal strips down the shaft | | |
| Shaft wood and colour | | |
| Sketch / reference link | | |

### 7.2 Officer and Armored Veteran gear

| Field | Answer | Mark + source |
|---|---|---|
| Officer's helmet (plume? finer morion?) | | |
| Officer's body armour or clothing | | |
| Officer's weapon or rank item (sword, staff, pistol?) | | |
| Armored Veteran: what extra armour (arm, leg, gorget)? | | |
| Sketch / reference link | | |

### 7.3 Later items (optional now)

| Item | Needed for | Notes | Mark + source |
|---|---|---|---|
| Crossbow (rare, older gear) | ? | | |
| Halberd or other polearm | Officer / sergeant? | | |
| Arquebus fork rest | Arquebusier | | |
| Musket (heavier than the arquebus): in use by 1575? | ? | | |

---

## 8. Sources

Cite by number inline. Suggested starting points, **not verified claims**:

| # | Source | Edition / page | What it supports |
|---|---|---|---|
| S1 | Antonio de Morga, *Sucesos de las Islas Filipinas* (1609) | | |
| S2 | Blair & Robertson, *The Philippine Islands, 1493–1898*: accounts of the Legazpi expedition | | |
| S3 | Museum collections of 16th-century arms and armour (Real Armería, Madrid; others): object pages | | |
| S4 | | | |

---

## 9. Outpost, banner and token (optional now; needed for A4)

| Question | Answer | Mark + source |
|---|---|---|
| What a Castilian outpost of 1565–1575 looks like (palisade, stone, church, warehouse?) | | |
| Banner or flag the expedition flies (needed for the map) | | |
| Party token idea | | |

---

## 10. Review

| Step | Who | Date | Notes |
|---|---|---|---|
| Brief drafted | Design | | |
| Checked against sources | Design | | |
| Reviewed (spec §1, item 6, as relevant) | | | |
| Accepted by art; corrections scheduled | Lead Art | | |

---

## Return checklist

- [ ] §6 verdict on all 7 delivered items (this is the main ask)
- [ ] §1 identity and who served in the expedition
- [ ] §3 palette check and team colours
- [ ] §4 at least the Pikeman and Officer rows
- [ ] §5 avoid list
- [ ] Every fact marked `SOURCED`, `[VERIFY]` or `PH`, and the sources in §8
