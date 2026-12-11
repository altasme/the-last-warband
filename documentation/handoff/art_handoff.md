# HANDOFF → Lead 2D Art & Animation

**From:** Lead Game Engineer · **Project:** The Last Warband (working title, D-01) · **Handoff v1 · 2026-12-11**

> **v1 changes (director decisions, authoritative):** the combat roster is **male only** (D-21): §3.4, §11 A1 and §12. Filenames carry **no version suffix** (D-22, now approved): §9. These supersede anything in v0.
**Spec of record:** `documentation/spec/THE_LAST_WAR_BAND_spec_v2.md` (§x below). Read **§XX Art and Audio**, **§3.1 Cultural Integrity**, **§19 UI**, **§24 Android** and **§25.1 MVP**.
**Templates:** `documentation/handoff/art_templates/` (exact-size PNGs; the numbers are also given below in case you can't open them).

---

## 0. TL;DR

1. Characters are **layered paper-dolls with engine tweens**, not frame animation (§20.1, D-14). You paint **static layers**; the engine moves them.
2. **Every character layer uses the same 192 × 256 canvas with the same pivot.** Layers stack with zero offsets. This is the one rule everything depends on.
3. Your first deliverable is the **A0 Rig Test** (§11): a small set of layers that proves the pipeline. Anchor points may still move during A0. After A0 they're **locked**.
4. Then the **5 MVP finished units** (§25.1): Castilian Rodelero, Castilian Arquebusier, Tagalog Spearman, Bandit Thug, Sigbin.
5. Engineering draws shadows, team rings, highlights, night tint, hit flash and all motion. **Don't paint them** (ENG-10).
6. Deliver individual PNGs named by **art id**. Engineering trims, atlases and compresses (ENG-11).

---

## 1. Your remit

**You own:** every visual asset, the faction visual style sheets, palettes, the UI visual kit, effect sprites, and fonts (selection and licensing).

**Engineering owns:** compositing, tweening, atlasing, compression, shaders (night, flash, tint), the hex grid drawing and highlights, and where things sit on screen.

**Design owns:** *what* exists (the unit, item and creature lists), names, and historical grounding. You'll get a **visual brief** per faction, unit and creature from design (DES-1b). Treat their sources as the authority on historical detail. If a brief is missing or doubtful, ask through the director rather than invent.

**Guardrails**
- **IP (§1.3):** all art is original. Don't trace, paint over or img2img any Battle Brothers asset (or any other game's), and don't reproduce its compositions or UI. Use BB only to understand readability.
- **Cultural integrity (§3.1):** cultures aren't interchangeable. Highland, Tagalog, southern and Visayan dress, weapons, shields and tattoos must each be specific. No real people should be coded as "savage". The supernatural is folkloric horror, not a judgment on any faith. Unverified details stay marked as placeholder (`PH`) in your notes.
- **Faction readability (§20.0):** every faction must be identifiable at a glance by silhouette, palette, shield shape and tattoos, **at the minimum zoom on a phone** (§2.4).

---

## 2. Global technical spec

### 2.1 Files
- **PNG, 32-bit RGBA, sRGB, straight (non-premultiplied) alpha.** No embedded gamma or ICC tricks.
- Leave ≥ 2 px of fully transparent padding inside the canvas edge (except hex tiles, which use bleed; §6).
- Don't trim canvases yourself. **Keep the full template canvas**, because the pivot depends on it. Engineering's importer trims and stores the offsets.
- One asset per file. No sprite sheets, except effect strips (§4.2).

### 2.2 Light and rendering
- **Light from the upper left** on every asset (characters, tiles, props, icons).
- Paint **day lighting only**. Night is an engine tint.
- **No ground shadows, no cast shadows outside the object, no team colours, no selection glow.** The engine adds them.
- Outlines are your call. Whatever you choose must stay readable at the minimum zoom and against every terrain.

### 2.3 Mirroring
- Characters, creatures and party tokens are painted **facing right (east)**. The engine flips them horizontally to face left.
- So asymmetric details (shield arm, sword side, a one-sided tattoo) will appear mirrored. That's accepted, as in BB. Avoid lettering or emblems that read wrongly when flipped.

### 2.4 Screen scale (ENG-05, ENG-06, ENG-12)
- UI base viewport: **1920 × 1080** (landscape). On the reference 6.1″ 1080p phone, 1 base px ≈ 1 screen px.
- Combat zoom range: **0.75 – 1.5, default 1.0**. Assets are painted at **zoom 1.0 size**. Above 1.0 they're upscaled slightly, and below it mipmaps take over.
- **Readability test:** at zoom 0.75 a character is shown ~145 px tall. At that size a viewer must be able to tell **faction, main weapon type, and whether the unit wears a helmet or a shield**. See `art_templates/phone_scale_check_1920x1080.png`.

---

## 3. Combat characters: the paper-doll contract (ENG-07, LOCKED after A0)

### 3.1 Canvas and anchor points (all coordinates in px from the top-left of the canvas)

| Point | Coordinates | Rule |
|---|---|---|
| Canvas | **192 × 256** | Every character layer, no exceptions |
| **Pivot** | **(96, 232)** | Between the feet. Sits on the hex centre |
| Head-top line | y = 52 | Top of an unhelmeted head. Helmets and plumes may go higher (min y = 4) |
| Head centre | (100, 72) | All heads are painted around this point |
| **Neck point** | **(98, 94)** | **Identical on every body**, so any head fits any body |
| **Main-hand grip** | **(128, 152)** | Every body's weapon hand is here. Every weapon's grip is drawn here |
| **Off-hand grip** | **(66, 146)** | Every body's off hand is here. Every shield's grip and centre is drawn here |

Template: `art_templates/rig_template_192x256.png` (exact size) and `rig_guide_annotated_3x.png` (labelled).

Figure height is about 180 px, head to feet. Characters overlap the hex behind them, as in BB.

### 3.2 Layer stack (back to front)

| # | Layer | Art id prefix | Notes |
|---|---|---|---|
| — | shadow and team ring | *(engine)* | Don't paint |
| 1 | body | `body_male_` | Male only (D-21). Skin, legs, arms and base clothing (loincloth, trousers). Hands at the grip points |
| 2 | body tattoo | `tattoo_body_` | Over the skin, under armor. Painted only on skin areas |
| 3 | body armor | `armor_body_` | Must fit the body envelope (3.4) |
| 4 | head | `head_` | Face and ears, centred on the head centre |
| 5 | face tattoo / paint | `tattoo_face_` | |
| 6 | beard | `beard_` | |
| 7 | hair | `hair_` | Hidden when the helmet has `hides_hair` |
| 8 | helmet | `helmet_` | Sidecar flags: `hides_hair`, `hides_beard` (§10) |
| 9 | main-hand weapon | `weapon_` | Grip at (128, 152). Two-handers are one layer that reaches both grips |
| 10 | off-hand / shield | `shield_` | Centred on (66, 146). Drawn in front of everything |
| — | hit flash, morale icon, status icons | *(engine)* | |

**Two-handed weapons** use the main-hand grip as their reference, and the off hand is assumed to be on the shaft. **Bows and arquebuses** are drawn in a held, ready pose. The engine doesn't change the pose to shoot; it tweens a recoil or draw.
**Throwing spears** are drawn as a single held spear. The engine adds a projectile sprite (`proj_` prefix, §4.2).

### 3.3 Variants and tinting (ENG-13)
- **Optional mask** `<art_id>_mask.png`, same canvas size. Each channel controls one thing:
  - **R** = skin (lets the engine apply a skin tone)
  - **G** = primary cloth (faction or band colour)
  - **B** = secondary cloth or trim

  Black means "don't tint". Paint the tintable regions in a neutral mid-light grey.
- Skin tone: either **paint 3 tone variants** of each body and head, **or** paint neutral and provide R-masks. Tell engineering which in A0; it's your choice.
- **Damaged armor** variants (`<id>_damaged.png`, shown below 50% durability) are a **post-MVP nice-to-have**. Don't spend MVP time on them.

### 3.4 Combat body sets: male only (D-21, director decision)
- **Make male body sets only** for the combat roster (`body_male_NN`). **Don't make female combat-warrior body sets.**
- **The shared body envelope still applies.** Every male body (any build or skin tone) keeps the same neck point (98, 94), shoulder line (y ≈ 100–104), waist (y ≈ 160) and grip points, so every armor, helmet, weapon and shield layer fits every body.
- Body builds are **visual variety only**. The game has no build- or gender-based stat modifiers, and every warrior uses the same slots and rules.
- Female figures may appear later in **non-combat** art (event illustrations, settlement characters). That's not scoped yet, so don't produce any until it's requested.
- Heads, hair and beards for the combat roster are male. Beards are expected to be common.

### 3.5 No portraits
The UI uses the composited paper-doll as the portrait (character sheet, turn bar, roster), as in BB. Don't paint separate portraits.

---

## 4. Motion and effects

### 4.1 Engine tweens (for your information; don't animate these)
Design your silhouettes so they read during these motions.

| Action | Engine motion (provisional timings) |
|---|---|
| Idle | Subtle breathing scale (±1%) on the whole composite, unsynchronised between units |
| Move | Hop per hex: 0.18 s, 6 px bob, slight forward lean |
| Melee attack | Lunge 24 px toward the target (0.10 s), return (0.18 s), effect sprite on the target |
| Ranged / firearm | Recoil 6 px back, muzzle-flash or release effect, projectile flies |
| Hit | 3× shake of 4 px + 0.08 s white flash + effect sprite + blood decal |
| Miss | Target dodges 8 px sideways |
| Death | Topple ~85° over 0.35 s, settle, blood pool decal; the composite stays as the corpse (ENG-08) |
| Flee | Mirrored, faster hops toward the map edge |

### 4.2 Effect sprites (you paint these)
- **Strips:** horizontal sprite strip with **256 × 256 frames**, 6–10 frames. Frame count = width / 256. Played at 24 fps.
- **Anchor:** frame centre (128, 128) is placed at the target's chest (rig point ≈ (96, 130)).
- **MVP set:** `fx_slash_01`, `fx_pierce_01`, `fx_blunt_01`, `fx_shot_01` (impact), `fx_muzzle_01`, `fx_blood_01`, `fx_spark_01` (hit on metal armor), `fx_miss_01` (optional).
- **Projectiles** (single frame, pointing right, centred on its canvas): `proj_arrow_01`, `proj_throwing_spear_01`, `proj_ball_01` (128 × 32 canvas).
- **Decals** (single frame, pivot at centre, flat on the ground): `decal_blood_01..03` (128 × 64), `decal_blood_pool_01` (160 × 80), `decal_scorch_01` (128 × 64).

---

## 5. Creatures (bespoke layered rigs)

- Canvas **256 × 256**, pivot **(128, 232)**, facing right. All parts share the canvas, as with characters.
- Split into the parts the engine will tween separately. Each part is a PNG; a **rig sidecar JSON** (§10) gives each part's rotation pivot and z-order.
- **MVP: Sigbin** (pack hunter, the Direwolf role; Visayan night creature that walks backwards and drinks from shadows, §5.2). Suggested parts: `body`, `head`, `jaw`, `tail`, `legs_front`, `legs_back`. Design's DES-1b brief is the authority on its look.
- **Post-MVP, no work yet:** Kapre may need a canvas bigger than 256 × 256 (ask first). Bakunawa spawn is **multi-hex** (head and tail segments each on their own hex), and engineering will send a separate rig spec.

---

## 6. Combat environment (ENG-05)

### 6.1 Hex tiles (top face)
- Flat-top hex, **160 × 104 px** (vertically squashed), on a **176 × 120 canvas** with the hex centred at **(88, 60)**. The 8 px around it is **bleed**: paint texture all the way to the canvas edge, and the engine clips to the hex shape. Template: `hex_tile_template_176x120.png`.
- **≥ 4 variants per terrain**, so the grid doesn't look repetitive. They must tile seamlessly in any arrangement.
- Name: `tile_<terrain>_<NN>` (e.g. `tile_grassland_01`).

### 6.2 Height side-skirts
- Height levels 0–3. Each level raises the tile **24 px**. The visible side is a **skirt**: canvas **176 × 32**, with 24 px of face plus bleed, matching the bottom three hex edges. Template: `hex_height_skirt_template_176x32.png`. The engine stacks and shades it per level.
- Name: `skirt_<terrain>_<NN>`.

### 6.3 Obstacles and props on hexes
- Upright sprites use the **universal upright pivot rule: pivot = (width / 2, height − 24)**, placed on the hex centre. Canvas ≤ **256 × 384**, width a multiple of 16.
- Name: `obstacle_<subject>_<NN>` (trees, rocks, bushes, ruins, huts, palisades). Whether an obstacle blocks movement or LOS is game data, not art.

---

## 7. Overworld

| Asset | Spec | Name |
|---|---|---|
| Biome ground textures | 512 × 512, **seamless**, no strong features (the engine splats and blends them) | `ow_ground_<biome>_<NN>` |
| Water, sea, coast foam | 512 × 512 seamless; foam as a 512 × 64 strip, tileable horizontally | `ow_water_<kind>_<NN>` |
| Road and river strips | 64 × 256, tileable **vertically** (the engine draws them along paths) | `ow_road_<kind>_<NN>`, `ow_river_<NN>` |
| Props (trees, mountains, hills, rice terraces) | Upright pivot rule; ≤ 256 × 256 | `ow_prop_<subject>_<NN>` |
| Settlements | Upright pivot rule. Village 192², town 256², capital or fort 320². **Per faction and type** | `ow_settlement_<faction>_<type>_<NN>` |
| Party tokens | 128 × 128, upright pivot rule, facing right. Readable at 96 px | `ow_party_<who>_<NN>` |
| Locations (camps, ruins, legendary) | 192 × 192, upright pivot rule | `ow_location_<subject>_<NN>` |
| Faction banners | 128 × 192 (no text) | `banner_<faction>_<NN>` |

---

## 8. UI

- Base viewport 1920 × 1080. Interactive controls are **≥ 120 px** in their smaller dimension (48 dp, ENG-12). Body text ≥ 28 px, labels ≥ 24 px.
- Density should be close to BB, with an original look. **No oversized "mobile game" buttons and no decorative filler screens** (§19.0).
- **Panels, frames and buttons:** 9-slice PNGs, each with a sidecar giving the slice margins (§10). States: `normal`, `pressed`, `disabled`, `selected`. There's no hover state on mobile (desktop may reuse `selected`).

| Icon set | Export size | Name |
|---|---|---|
| Item icons (inventory, shop, loot) | 128 × 128 | `icon_item_<item>` |
| Skill icons (skill bar) | 128 × 128 | `icon_skill_<skill>` |
| Perk icons | 128 × 128 | `icon_perk_<perk>` |
| Trait / injury icons | 96 × 96 | `icon_trait_<trait>`, `icon_injury_<injury>` |
| Status and morale icons (over heads, small) | 64 × 64 | `icon_status_<status>` |
| Attribute and resource icons (gold, food, tools, medicine, ammo, renown, AP, fatigue) | 64 × 64 | `icon_res_<name>` |

- **Fonts:** you pick them. They must be **licensed for commercial embedding (e.g. SIL OFL)**. They must cover **Latin Extended-A**, so that Filipino and Spanish names and the later Filipino localisation (D-18) render: ñ, á é í ó ú, and so on. Give engineering the font files plus the licence text in `assets/ui/fonts/`.
- No text baked into images (localisation, D-18). Icons only.

---

## 9. Naming and folders (ENG-09 / D-22, approved)

**The filename is the art id** (lowercase snake_case, no spaces, no version suffix). Revisions overwrite the same filename, and git keeps the history. **Never rename a delivered id.** If you need to retire one, tell engineering.

Pattern: `<category>_<subject>[_<faction-or-set>]_<NN>.png`. Examples: `armor_castilian_morion_01.png`, `body_male_01.png`, `weapon_kampilan_01.png`, `tile_lowland_forest_03.png`.

**Approved by the director (D-22):** stable lowercase snake_case filenames with no `_vNN` suffix. Game data references these names. A repaint or revision keeps the same filename and needs no data change; git keeps the history.

```
assets/
├── characters/  bodies/ (male only) heads/ hair/ beards/ tattoos/ armor_body/ helmets/ weapons/ shields/
├── creatures/   sigbin/ …
├── effects/     fx/ projectiles/ decals/
├── combat_env/  tiles/ skirts/ obstacles/
├── overworld/   ground/ water/ roads/ props/ settlements/ parties/ locations/ banners/
└── ui/          kit/ icons/{items,skills,perks,traits,injuries,status,resources}/ fonts/
documentation/art/   style_guide.md, faction style sheets, asset_manifest.md (your status column)
```

Layered source files (`.kra`, `.psd`, `.aseprite`, …) are **not committed for now**: there's no Git LFS yet. Keep them backed up on your side. If you want them in the repo, file a CR.

---

## 10. Sidecar JSON formats

Sidecar = same name as the PNG, with a `.json` extension. Only needed where listed.

```json
// helmet_castilian_morion_01.json
{ "hides_hair": true, "hides_beard": false }
```
```json
// creature_sigbin_rig.json
{ "canvas": [256, 256], "pivot": [128, 232],
  "parts": [
    { "id": "legs_back",  "file": "creature_sigbin_legs_back_01",  "z": 0, "rot_pivot": [96, 200] },
    { "id": "body",       "file": "creature_sigbin_body_01",       "z": 1, "rot_pivot": [128, 170] },
    { "id": "legs_front", "file": "creature_sigbin_legs_front_01", "z": 2, "rot_pivot": [160, 200] },
    { "id": "tail",       "file": "creature_sigbin_tail_01",       "z": 0, "rot_pivot": [70, 150] },
    { "id": "head",       "file": "creature_sigbin_head_01",       "z": 3, "rot_pivot": [180, 140] },
    { "id": "jaw",        "file": "creature_sigbin_jaw_01",        "z": 4, "rot_pivot": [190, 150] }
  ] }
```
```json
// ui_panel_dark_01.json   (9-slice margins: left, top, right, bottom)
{ "margins": [24, 24, 24, 24] }
```
An obstacle or prop only needs a sidecar if it **breaks** the upright pivot rule: `{ "pivot": [x, y] }`.

---

## 11. Milestones and acceptance

Spec §25.3: the art pipeline proof runs **in parallel from Phase 1**.

| ID | Deliverable | Acceptance |
|---|---|---|
| **A0 Rig Test** | 1 male body, 2 heads, 1 hair, 1 beard, 1 body armor, 1 helmet (with `hides_hair`), one 1H weapon, one 2H weapon, 1 shield, 1 tint mask, 1 effect strip, 1 hex tile + skirt | Engineering composites every combination at zoom 0.75/1.0/1.5, mirrored and unmirrored, on the phone scale frame, and sends you screenshots. If anchors need to move, **this is the only time they can**. Then rig v1 is **LOCKED**. |
| A1 Base male set | Male bodies (3 tones, or 1 + R-masks), ~8 male heads, ~8 hair, ~6 beards, ~2 tattoos | Any combination composites without gaps or misalignment. No female combat bodies (D-21) |
| **A2 MVP units (×5)** | Castilian Rodelero, Castilian Arquebusier, Tagalog Spearman (with shield), Bandit Thug, **Sigbin** (creature rig): all layers plus item icons for their gear | Passes the §2.4 readability test. The three factions are told apart in a 5-second glance test with someone who hasn't seen the art before |
| A3 Combat biome kit | Grassland/cogon + lowland forest: tiles, skirts, ~8 obstacles; decals; full MVP effect set | A 32 × 32 battle map with no visible seams or obvious repetition at zoom 0.75 |
| A4 Overworld MVP kit | Ground textures for MVP biomes, water and coast, roads, river, ~10 props, settlements (Tagalog village/town/capital, Castilian outpost), bandit camp, 6 party tokens, banners for 2 factions + bandits | Readable at the default overworld zoom on the phone |
| A5 UI kit + icons | Panels, buttons, frames, fonts, resource icons; icons for MVP items (~25), skills (~16), perks (~20), traits, injuries, statuses | Every screen in §19 can be skinned. Touch-size rules met |

Order: **A0 → A2 → A1 → A3 → A5 → A4.** A2 comes before A1 because the MVP units prove the pipeline; A1 fills in variety around them. Engineering uses programmer placeholders until each milestone lands, so **you never need to make placeholders**.

---

## 12. Dependencies on other leads

| You need | From | Status |
|---|---|---|
| Visual briefs: Castilian Expedition, Tagalog polity, Bandits, Sigbin (DES-1b) | Design | Requested |
| Phase 1 item list with ids (DES-1). Art ids go into design's data | Design | Requested |
| Combat roster sex (D-21) | Director | **Decided: male only.** A1 is unblocked |
| Engineering composite screenshots for A0 | Engineering | Sent when A0 arrives |

---

## 13. Handing back

Per milestone, send (or commit on your branch):
1. The PNGs (and sidecars) in the folder layout in §9.
2. `documentation/art/asset_manifest.md` rows for everything you delivered:
   ```
   | art_id | category | used by (data id, if known) | milestone | status: wip/final | notes |
   ```
3. Any **CR-ART-nn** (format in `handoff/README.md`). Examples: "need a bigger canvas for Kapre", "anchor X must move", "want tint channel for metal".

**Checklist**
- [ ] Every character layer is exactly 192 × 256, facing right, anchored to the template points
- [ ] Combat bodies are male only and match the shared envelope (§3.4)
- [ ] No ground shadows, team colours or glow painted in; light from the upper left
- [ ] Filenames are lowercase art ids with no version suffix; masks and sidecars are named to match
- [ ] Checked at zoom 0.75 on the phone-scale frame
- [ ] No text in images; fonts are OFL (or equivalent) with the licence included
- [ ] Culturally specific details are backed by design's brief or marked `PH` in your notes

— Lead Engineering
