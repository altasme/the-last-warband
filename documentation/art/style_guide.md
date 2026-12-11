# The Last Warband: art style guide

**Status:** approved by the director, 2026-12-11. The technical contract is `documentation/handoff/art_handoff.md` and wins on any conflict.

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

1. Our own rig layers, built on the exact anchors, are the **guides** (`documentation/art/a0/guides/`).
2. An image-edit model repaints each guide in this style while keeping its outline and position.
3. `tools/register_a0.py` removes the background and registers the painted piece back onto the 192 × 256 canvas by its guide's bounding box.
4. `tools/a0_check.py` composites every combination at zoom 0.75, 1.0 and 1.5, mirrored, before anything is accepted.

Img2img is used **only on our own guides**.

### Equippable items: two assets each (director, 2026-12-11)
Every equippable item gets **two separately generated assets**: the **worn layer** on the
paper-doll rig, and the **item icon** (`icon_item_<item>`, 128 × 128) for inventory, shop,
loot, tooltips and equipment slots. The icon is its own painting of the item alone, made
with the worn layer as the design reference; it is never cut out of the worn layer.

## Shared prompt text

Every generation uses the same style text and lock text, so all pieces look like the same game.

- **STYLE:** `hand-painted 2D game art, painterly gouache and oil brushwork, rich material textures, strong light from the upper left with pronounced contrast, muted earthy colours, crisp dark outline, compact heroic proportions`
- **LOCK:** `Keep exactly the same outline, size, position, angle and pose as the input image. Do not move, rotate, crop, zoom, or add anything. Keep the plain flat light grey background. No ground shadow, no text.`

## Faction palettes (working; culture details PH until design's DES-1b)

| Faction | Read at a glance | Palette |
|---|---|---|
| Castilian Expedition | Polished steel, morions, round rodelas | Steel, crimson, ochre |
| Tagalog polity | Cloth over skin, putong head cloths, tall shields | Indigo, red, warm wood |
| Bandits | Undyed rags, crude weapons | Bone, dun, mud brown |
| Sigbin and night creatures | Ash-black, glinting eyes | Charcoal, desaturated violet |
