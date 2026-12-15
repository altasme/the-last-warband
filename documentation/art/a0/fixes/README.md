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

## Clean cut (2026-12-15, second pass)

The first fixes still left dirty layers: soft "maybe" alpha from background removal inside the
shapes (the sword was half see-through), up to 150 specks per layer, pinholes, skin painted into
the hair, and green or dark fringe from shrinking 4x art with background colour under it.

All Castilian layers are now re-cut from the 4x extractions by `tools/finalize_layers.py`:
one solid shape per layer (gaps closed, pinholes filled, specks dropped, outline smoothed),
fully opaque inside with a thin soft edge, edge colour pushed outward from solid pixels,
premultiplied downscale, despill. Helmets are brim-trimmed at 4x; hair and beard lose skin tones.

Rebuild:
```
HIRES_DIR=<hi> python tools/extract_chain.py <chain dir with t6_head_02_v2 as t6> a0/last_test <tmp>
HIRES_DIR=<hi> python tools/extract_additive.py a0/last_test/painted_chain/t5_bald.png <tmp> \
  armor_body_castilian_buffcoat_01=a2/castilian_arquebusier/painted/a1b_buffcoat_boots.png:armor \
  helmet_castilian_cabasset_01=a2/castilian_arquebusier/painted/a2_cabasset.png:helmet \
  weapon_arquebus_01=a2/castilian_arquebusier/painted/a3_arquebus.png:weapon \
  weapon_espada_01=a0/fixes/painted/f1_sword_on_base.png:weapon
python tools/finalize_layers.py <hi> <out> --helmet helmet_castilian_morion_01 --helmet helmet_castilian_cabasset_01
```
then `extract_chain_lib.tint_mask` for the two armour masks. Result: every layer is one piece,
no specks; `check_clean_cut.png` shows all units and kit mixes.
`clean_helmet.py` (1x) is superseded by the 4x trim inside `finalize_layers.py`.
