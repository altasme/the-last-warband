# A0 rig test

> **Superseded (2026-12-15).** This first attempt (repainting separate code guides) was rejected: the pieces didn't share one design. Kept as a record only. The A0 result of record is `last_test/` (PASS, director-approved 2026-12-11), cleaned in `fixes/` (sword, helmets, head_02, clean cut). The arquebus is in `../a2/castilian_arquebusier/`. Still valid from this folder: `env_fx/` (effect strip, hex tile, skirt). The "Waiting" items and Playground steps below are not going to be done.

Handoff §11 lists the A0 items: 1 male body, 2 heads, 1 hair, 1 beard, 1 body armor, 1 helmet (with `hides_hair`), a 1H weapon, a 2H weapon, 1 shield, 1 tint mask, 1 effect strip, and 1 hex tile with its skirt.

| Status | Item |
|---|---|
| Done (code) | `env_fx/fx_slash_01.png` (8 × 256 frames), `env_fx/tile_grassland_01.png`, `env_fx/skirt_grassland_01.png` |
| Done | Guide layers (`src/`) and assembly check of the guides (`a0_check_guides.png`) |
| Pass 1 | Painted: head_01, armor, helmet, sword, shield (`painted_pass1/`, check: `a0_check_painted_pass1.png`). Body painted but **rejected: no hands** |
| Waiting | g1 body redo (with hands), g3 head_02, g4 hair + beard, g8 arquebus |

## Steps (fal Playground, free generations)

For each guide:

1. Upload the guide image to the model named below.
2. Paste the prompt: **STYLE + subject + LOCK**. The STYLE and LOCK text is in `../style_guide.md`.
3. Download the result and name it after its guide, for example `g1_body.png`. Unnamed is fine too, if you send them in g1 → g9 order.

| Guide | Model | Subject text |
|---|---|---|
| g1_body | Nano Banana 3 Edit | `a headless paper-doll body of a strong 16th-century man, warm brown skin, plain dark loincloth, the neck ends cleanly, arms and legs exactly as shown` |
| g2_head_01 | Nano Banana 3 Edit | `a large expressive head of a weathered man in his thirties, warm brown skin, bald, three-quarter view facing right, strong brow; head only, no hair, no beard` |
| g3_head_02 | Nano Banana 3 Edit | `a large expressive head of a lean older man with light olive skin, bald, three-quarter view facing right, hollow cheeks, sharp nose; head only, no hair, no beard` |
| g4_hair_beard | Nano Banana 3 Edit | `the same weathered man's head, warm brown skin, with short black hair and a full dark beard` |
| g5_armor | Nano Banana 3 Edit | `a 16th-century Castilian polished steel peascod breastplate with red doublet sleeves, ochre-and-red slashed puffed trunk hose and dark hose; armour and clothing only, no body or head` |
| g6_helmet | FLUX.3 Klein Image Editing | `a 16th-century Spanish steel morion helmet with a tall comb crest, upturned brim and a brass rivet band; helmet only` |
| g7_weapon_1h | FLUX.3 Klein Image Editing | `a 16th-century cut-and-thrust sword with a brass cross-guard and dark leather grip; sword only` |
| g8_weapon_2h | FLUX.3 Klein Image Editing | `a 16th-century matchlock arquebus with a walnut stock, iron barrel and a smouldering match cord; weapon only` |
| g9_shield | FLUX.3 Klein Image Editing | `a round convex polished steel buckler with a brass rim and central boss; shield only` |

Spares: Krea 3 Edit (3) for any result that moves, crops or adds things.

Then: `register_a0.py` writes the painted layers named by art id, with tint mask and helmet sidecar, and `a0_check.py` produces `a0_check_painted.png` for review.
