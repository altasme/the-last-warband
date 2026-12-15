# A3 early test: painted hex tiles (2026-12-15)

Tests the approved "more detailed environmental artwork" on the battle map before A3.
Three top-down painted textures (Gamelabs API, text-to-image, 1 credit each) in `source/`,
turned into tiles and skirts in code by `tools/make_tiles.py`:

- **Seamless:** each texture is made to wrap (half-shift cross-fade), so any crop meets any other.
- **Hex view:** squashed to the hex's 104/160 foreshortening, at 3 source px per tile px so grass and leaves suit the 192 × 256 figures.
- **Variants:** `tile_<terrain>_01..04` (176 × 120, full bleed; the engine clips to the hex, handoff §6.1). Four crops of one texture, so they match.
- **Skirts:** `skirt_<terrain>_01` (176 × 32): darker soil side, darkening downward, with a lip of the terrain on top (§6.2).

Terrains: `grassland`, `mud`, `forest` (forest floor). Status `wip`. The final A3 kit needs the terrain list from design/spec (e.g. cogon grass, lowland forest) and the 32 × 32 no-seams test (§9).

**Check:** `check_tiles_map.png` (zoom 1.0) and `check_tiles_map_z075.png` (zoom 0.75), built by `tools/tile_map_check.py`: an 11 × 7 map with random variants, a mud road, forest patches, hills at heights 1–2, and four mixed-kit figures standing on hex centres. Figures read clearly against all three terrains; no visible seams between variants.

Known limits: skirts are one generic soil face per terrain (no rock/grass variants yet); no obstacles, decals or terrain transitions yet.

Prompts: shared texture text ("Hand-painted 2D game terrain texture, seen straight from above, painterly gouache and oil brushwork, rich material textures, muted earthy colours, soft even light from the upper left. Fills the whole square edge to edge, uniform with no single focal feature, seamless tileable pattern. No horizon, no sky, no objects, no people, no shadows of objects, no text.") plus:
- grassland: "Short wild tropical grass and low weeds over dark soil, varied green and olive tones with a few dry yellow blades."
- mud: "Trampled wet mud and bare brown dirt with small stones, shallow footprints and a few puddle sheens."
- forest: "Tropical forest floor: fallen brown and dark green leaves, twigs, moss patches and dark humus soil."
