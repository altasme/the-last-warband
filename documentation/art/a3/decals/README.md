# A3 early test: ground decals (2026-12-15)

Handoff §4.2: single frame, flat on the ground, pivot at the centre, 128 × 64.
Gamelabs API text-to-image (1 credit each). The generator painted a soil patch around each
mark, so `tools/make_decals.py` keeps only the mark by colour (blood = saturated red;
scorch = charcoal/brown soot + embers), removes green, and squashes it to the ground's foreshortening.

| Sprite | Size | Source |
|---|---|---|
| `decal_blood_01` | 128 × 64 | `source/blood.png` |
| `decal_scorch_01` | 128 × 64 | `source/scorch.png` |
| `decal_blood_02` | 128 × 64 | `source/blood2.png` (flung streak) |
| `decal_blood_03` | 128 × 64 | `source/blood3.png` (small splash) |
| `decal_blood_pool_01` | 160 × 80 | `source/bloodpool.png` (death pool) |

All five decals in the handoff list are done. Check: `../check_battlemap_v3.png`.
