# The Last Warband: art style guide

**Status:** approved by the director, 2026-12-11; updated 2026-12-15 (production method, culture briefs). The technical contract is `documentation/handoff/art_handoff.md` and wins on any conflict.

## Direction

Hand-painted 2D character art in the established modular paper-doll tradition of hex-tactics games. Battle Brothers is our **visual and mechanical reference only**:

- Never copy, trace or recreate its artwork.
- Never use its artwork as generation input.
- Never name it in generation prompts.

All artwork is original (spec §1.3).

**Preserve**

- Hand-painted 2D illustration.
- Exaggerated, compact proportions.
- Large, expressive, detailed heads.
- Distinctive silhouettes.
- Individually illustrated helmets, armor, weapons and shields.
- Muted earthy colours.
- Painterly textures and shading.
- Equipment that visibly changes the character.

**Our refinements**

- Richer brushwork and material textures.
- More pronounced lighting and contrast, with light from the upper left.
- Researched 16th-century Philippine-inspired equipment.
- Distinct Castilian, Tagalog, Highland, Southern and Visayan identities.
- Darker, folklore-inspired creatures.
- More detailed environments.

**Priority:** equipment compatibility beats artistic experimentation.

## Production method (AI-assisted, pending CR-ART-01)

1. **One painted master** character on the rig (`a0/last_test/`), painted as a single figure so style, scale and lighting match by construction.
2. **Removal chain:** edits of that master remove one thing at a time (kit, helmet, armour, hair and beard). `tools/extract_chain.py` turns each difference into a layer. What's left is the bare base body (`t5_bald`).
3. **New items are painted onto the bare base** in the same pose ("same man, only add …"). `tools/extract_additive.py` turns the difference into the item layer. This is what makes every item fit every body.
4. **Clean cut:** `tools/finalize_layers.py` cuts every layer at 4×: one solid shape, opaque inside, a thin soft edge, no specks or fringe.
5. **Check:** `tools/a0_check.py` composites every listed combination, including cross-unit mixes, at zoom 0.75, 1.0 and 1.5, mirrored, before anything is accepted.
6. **Generation tools:** fal and the Gamelabs Studio API (`tool_tests/gamelabs/`). Edits always start from **our own paintings**: never from another game's art.

The early guide-repaint method (`a0/guides/`, `tools/register_a0.py`) was rejected in A0 (pieces didn't match) and is kept only as a record.

### Equippable items: two assets each (director, 2026-12-11)
Every equippable item gets **two separately generated assets**: the **worn layer** on the
paper-doll rig, and the **item icon** (`icon_item_<item>`, 128 × 128) for inventory, shop,
loot, tooltips and equipment slots. The icon is its own painting of the item alone, made
with the worn layer as the design reference; it is never cut out of the worn layer.

## Shared prompt text

Every generation uses the same style text and lock text, so all pieces look like the same game.

- **STYLE:** `hand-painted 2D game art, painterly gouache and oil brushwork, rich material textures, strong light from the upper left with pronounced contrast, muted earthy colours, crisp dark outline, compact heroic proportions`
- **LOCK (edits of the base):** `Change nothing else: the same man, same pose, same position, same size, same lighting and same painting. Keep the plain flat green background. No shadow, no text.`
- **Background:** always **flat green**. Grey merged with steel and the background remover ate armour.
- **Icons:** the STYLE text plus `Show the item alone, centred, large … No person, no body, no hands, no head. Plain flat green background. No shadow, no text, no frame.` (full prompts in `a2/icons/README.md`).

## Culture research: design's visual briefs (DES-1b)

**Art never invents culture or folklore details.** Every cultural element (garment cut, dye, shield shape, weapon type, tattoos, rank marks, creature anatomy) comes from design's visual brief for that group, with its sources. Until then it's painted as `PH` (placeholder), marked in `asset_manifest.md`, and repainted under the same art id once confirmed.

| Group | Brief template (`documentation/art/briefs/`) | Status |
|---|---|---|
| Tagalog polity | `DES-1b_tagalog_visual_brief_TEMPLATE.md` | Sent 2026-12-15; waiting on design |
| Bandits | `DES-1b_bandit_visual_brief_TEMPLATE.md` | Sent 2026-12-15; waiting on design |
| Sigbin | `DES-1b_sigbin_visual_brief_TEMPLATE.md` | Sent 2026-12-15; waiting on design |
| Castilian Expedition | `DES-1b_castilian_visual_brief_TEMPLATE.md` (check of the painted kit) | Sent 2026-12-15; waiting on design |

**How a returned brief feeds the style:**
- **Silhouette cues** (brief §2): the 2–3 things that must read at phone size become the first things art paints and checks at zoom 0.75.
- **Palette** (brief §3): replaces the working palette below and sets the group's tint preset.
- **Rank cues** (brief §4): become layer variants (more metal, ornaments, headwear), never separate bodies.
- **Avoid lists** (brief §5–§6): become a "do not paint" list in the generation prompts for that group.
- **Sources** stay with the brief; generation never uses a museum or third-party image as input, only our own paintings.

New groups (Highland, Southern, Visayan, other creatures) get a brief from the same templates before any art starts.

## Faction palettes (working; culture details PH until each brief returns)

| Faction | Read at a glance | Palette | Replaced by |
|---|---|---|---|
| Castilian Expedition | Polished steel, morions, round rodelas | Steel, crimson, ochre | Castilian brief §2–§3 |
| Tagalog polity | Cloth over skin, putong head cloths, tall shields | Indigo, red, warm wood | Tagalog brief §2–§3 |
| Bandits | Undyed rags, crude weapons | Bone, dun, mud brown | Bandit brief §2–§3 |
| Sigbin and night creatures | Ash-black, glinting eyes | Charcoal, desaturated violet | Sigbin brief §1–§2 |
