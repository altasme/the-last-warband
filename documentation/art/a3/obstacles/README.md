# A3 early test: obstacles (2026-12-15)

Painted props for the battle map (handoff §6.3), Gamelabs API text-to-image, 1 credit each.
Cut out, despilled, scaled and placed on the upright pivot by `tools/make_obstacles.py`:
canvas width a multiple of 16, height ≤ 384, **pivot (width/2, height − 24)** on the hex centre.

| Sprite | Canvas | Pivot | Screen height | Source |
|---|---|---|---|---|
| `obstacle_boulder_01` | 112 × 132 | (56, 108) | 100 px (about waist high on a 180 px figure) | `source/boulder.png` |
| `obstacle_bush_01` | 128 × 142 | (64, 118) | 110 px (about chest high) | `source/bush.png` |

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

Still to make (next credits): rock cluster, tree, fallen log; cogon grass and rocky terrains; rocky skirt; ground decals.
