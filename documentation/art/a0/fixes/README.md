# Worn-layer fixes and new head 2 (2026-12-15)

| Layer | Problem | Fix |
|---|---|---|
| `weapon_espada_01` | Step / notch in the blade (the master's blade crossed the body) | Repainted on the bare base body with Gamelabs (`painted/f1_sword_on_base.png`, reference `a2/icons/refs/ref_espada.png`), extracted with `extract_additive.py` (`:weapon`). Fist still included. |
| `helmet_castilian_morion_01` | Hair, skin and strap bits hanging under the brim | `tools/clean_helmet.py`: per column the helmet ends at its lowest steel pixel (smoothed across columns); warm skin/hair colour from the brim line down is cleared. Rivets and brim edge kept. |
| `helmet_castilian_cabasset_01` | Skin strip under the brim | Same script. |
| `head_02` | Too close to head_01 | New face painted with Gamelabs on the bald base (`painted/f2_head_02_v2.png`): younger, round face, flat nose, scar. Extracted as the chain's t6 (resized to 864 × 1152); all other chain layers came out byte-identical. |

Cost: 2 Gamelabs credits (the helmets were fixed in code). `check_fixes.png` shows every fix
in kit combinations at zoom 0.75 / 1.0 / 1.5, mirrored, with the old head 2 for comparison.
Older check sheets in `a0/` and `a2/` show the layers as they were before these fixes.
