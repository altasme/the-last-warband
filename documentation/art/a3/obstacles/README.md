# A3 early test: obstacles (2026-12-15)

Painted props for the battle map (handoff §6.3), Gamelabs API text-to-image, 1 credit each.
Cut out, despilled, scaled and placed on the upright pivot by `tools/make_obstacles.py`:
canvas width a multiple of 16, height ≤ 384, **pivot (width/2, height − 24)** on the hex centre.

| Sprite | Canvas | Pivot | Screen height | Source |
|---|---|---|---|---|
| `obstacle_boulder_01` | 112 × 132 | (56, 108) | 100 px (about waist high on a 180 px figure) | `source/boulder.png` |
| `obstacle_bush_01` | 128 × 142 | (64, 118) | 110 px (about chest high) | `source/bush.png` |
| `obstacle_rocks_01` | 96 × 100 | (48, 76) | 68 px (knee high) | `source/rocks.png` |
| `obstacle_tree_01` | 240 × 332 | (120, 308) | 300 px (small broadleaf tree) | `source/tree.png` |
| `obstacle_log_01` | 144 × 112 | (72, 88) | 80 px (fallen trunk with ferns) | `source/log.png` |
| `obstacle_bamboo_01` | 224 × 372 | (112, 348) | 340 px (bamboo clump) | `source/bamboo.png` |
| `obstacle_banana_01` | 224 × 302 | (112, 278) | 270 px (wild banana plant) | `source/banana.png` |
| `obstacle_stump_01` | 80 × 96 | (40, 72) | 64 px (cut stump) | `source/stump.png` |

**Check:** `../check_battlemap.png` (zoom 1.0) and `../check_battlemap_z075.png` (0.75): the tile
test map with both obstacles placed on hex centres, drawn back to front with the figures.
Shadows on the sheet are stand-ins; the engine draws them (no baked shadows).

Whether an obstacle blocks movement or line of sight is game data, not art.

Prompts: shared prop text ("Hand-painted 2D game prop for a tactical hex battle map, single object,
seen from the front and slightly above (about 30 degrees), painterly gouache and oil brushwork, rich
material textures, strong light from the upper left with pronounced contrast, muted earthy colours,
crisp dark outline. The whole object in frame, centred, standing on nothing. Plain flat green
background. No ground, no grass around it, no cast shadow, no text.") plus:
- boulder: "A single large weathered grey-brown boulder, about waist high, rounded with cracks, lichen and a little moss on top."
- bush: "A dense tropical shrub about chest high, broad dark green leaves with lighter edges, a few dry brown leaves, compact rounded shape."

Second check with all five obstacles, decals and the new terrains: `../check_battlemap_v2.png` (and `_z075`).
`make_obstacles.py` refuses an object wider than the 256 px canvas limit, so tall props are sized by height to fit.

Prompts (after the shared text):
- rocks: "A low cluster of three or four weathered grey-brown rocks of different sizes, about knee high, with lichen and small moss patches."
- tree: "A small tropical broadleaf tree about twice a man's height, gnarled dark trunk, dense rounded dark green canopy with lighter leaf highlights, a few exposed roots at the base."
- log: "A fallen tree trunk lying on its side, about knee high, broken jagged end on one side, rough dark bark, moss and a few small ferns growing on it, seen lengthwise."

The handoff asks for about 8 obstacles in A3: **8 done** (check: `../check_battlemap_v3.png`). Huts, palisades and ruins wait on the briefs.
