# A0 variants: second body, more heads, hair and beards (2026-12-15)

Proves A0 open issue #5: equipment made on one body fits a **different** body.
Both images are Gamelabs API edits of the bare base `../last_test/painted_chain/t5_bald.png`
(2 credits), cut with `tools/extract_chain.py` (t6 = the edit; `T6_HEAD`, `T6_BODY`) and
clean-cut with `tools/finalize_layers.py`.

| Layer | Source | Notes |
|---|---|---|
| `body_male_02` | `painted/v1_body_02.png` | Leaner, wiry build, darker brown skin, same pose and anchors |
| `head_04` | `painted/v1_body_02.png` | Body 02's own face: younger, narrow, high cheekbones, darker skin |
| `head_03` | `painted/v2_head_03.png` | Middle-aged, broad face, heavy brow, broken nose; body 01's skin tone |

**Result: PASS on fit.** `check_variants.png`: body 02 wears both Castilian kits, every helmet,
weapon, shield, hair and beard, and head 3 works bare, with hair and beard, and under the morion.
All at zoom 0.75, 1.0 and 1.5, facing right and mirrored. Nothing was refitted: same layers, zero offsets.

**Skin tone (evidence for Q-ART-01):** at zoom 1.5 the fists inside the weapon layers and
head 01/03 on body 02 are slightly lighter than body 02's skin. Small at normal zoom, but a
third, darker skin tone would show clearly. Engineering's answer on R (skin) masks decides
whether the engine recolours them or art paints skin-tone versions.

Prompts (shared LOCK text from the style guide, then):
- v1: "Repaint this same bald, clean-shaven man as a different man: a slightly leaner, wiry build and darker brown skin, with a different face (younger, narrow face, high cheekbones). Keep exactly the same pose, position, size, head position, arm and leg positions, closed fists, plain dark loincloth and bare feet. Same lighting and same painting style. Keep the plain flat green background. No shadow, no text."
- v2: "Replace his face with a different man: middle-aged, broad face, heavy brow, broken nose, deep-set eyes, still bald and clean-shaven, same skin tone. Change nothing else: same pose, same position, same size, same body, same lighting and same painting. Keep the plain flat green background. No shadow, no text."

## Hair and beards (2026-12-15, 3 credits)

Painted onto the bare base `t5_bald` one at a time, cut with `tools/extract_additive.py`
(hair as `helmet` kind = head area, largest piece; beards as `any`) and clean-cut
(`finalize_layers.py` also strips skin tones from `hair_`/`beard_` layers).

| Layer | Source | Notes |
|---|---|---|
| `hair_cropped_01` | `painted/v_hair_cropped.png` | Very short, receding. Hidden by every helmet with `hides_hair` |
| `beard_moustache_01` | `painted/v_beard_moustache.png` | Thick drooping moustache only |
| `beard_short_01` | `painted/v_beard_short.png` | Short trimmed beard with moustache |

Checked on head 1 and head 3, and on the figures in `../../a3/tiles/check_tiles_map.png`.
Culture-neutral on purpose: long or tied styles wait for the Tagalog brief.
