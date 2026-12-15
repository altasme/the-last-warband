# A3 early test: effect strips (2026-12-15)

Handoff §4.2: horizontal strips of 256 × 256 frames, 24 fps. Image models can't keep a
sequence of frames consistent, so each effect is **painted once** (Gamelabs API, 1 credit, on black)
and **animated in code** by `tools/make_fx.py` (8 frames): alpha from brightness over black,
then scale, drift and fade per frame.

| Strip | Frames | Anchor | Motion |
|---|---|---|---|
| `fx_muzzle_01` | 8 | frame centre = the weapon's muzzle (the flash's left end) | orange flash on frames 1–2, then smoke grows, drifts right and up, fades |
| `fx_blunt_01` | 8 | frame centre = target chest (§4.2) | dust and clods burst outward from the centre and fade |
| `fx_spark_01` | 8 | frame centre = target chest | hit on metal armour: white-hot point and spark streaks, full size by frame 2, fast fade |
| `fx_blood_01` | 8 | frame centre = target chest = spray origin | blood flung to the right, stretching out and dropping under gravity, fading. Mirror it by attack direction |

Note for engineering: the muzzle flash is anchored at the **muzzle**, not the target's chest.
Prompts (shared "Hand-painted 2D game visual effect … plain flat pure black background" text) plus:
- smoke: "A burst of thick white-grey gunpowder smoke billowing outward to the right, with a bright orange-yellow muzzle flash at its left edge, side view."
- dust: "A burst of brown dust and small dirt clods flying outward in all directions from the centre, like a heavy blow landing, side view."
- spark: "A burst of bright sparks from a blade striking steel armour: a small white-hot point at the centre with thin yellow-orange spark streaks flying outward in all directions, a few glowing fragments."
- blood spray: "A spray of dark red blood droplets flung outward to the right from a point at the left of centre, a dense fan of drops and thin streaks, dark brownish red, no glow." (extracted with higher opacity gain, since dark red is dim over black)

Still to make (MVP set): `fx_slash_01` (code placeholder exists in `a0/env_fx`), `fx_pierce_01`, `fx_shot_01`, `fx_miss_01` (optional); projectiles.
