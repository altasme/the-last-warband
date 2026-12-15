# A2: Castilian Arquebusier (additive method)

> **Status 2026-12-15:** done (`wip`, pending design's Castilian check, brief §6). The layers have been clean-cut and the cabasset's brim cleaned (`../../a0/fixes/README.md`); `a2_check_arquebusier.png` shows the earlier, uncleaned layers, and `../../a0/fixes/check_clean_cut.png` shows the current ones. Icons: `../icons/`.

All three items are painted **onto the same bare A0 base** (`../../a0/last_test/painted_chain/t5_bald.png`), one item per image, never onto each other. Each layer is the difference from the base, so it lands on the A0 anchors (CR-ART-03) and fits every other layer.

| Step | Upload | Save as | Layer |
|---|---|---|---|
| A1 | t5_bald.png | `a1_buffcoat` | `armor_body_castilian_buffcoat_01` |
| A2 | t5_bald.png | `a2_cabasset` | `helmet_castilian_cabasset_01` (`hides_hair: true`) |
| A3 | t5_bald.png | `a3_arquebus` | `weapon_arquebus_01` (includes both fists; R mask needed) |

Model used (2026-12-11): Nano Banana 3 Edit in the fal Playground. Later additive edits use the Gamelabs API (see `../../tool_tests/gamelabs/`). Use the same model for all three if possible.

Extraction and check:
```
python documentation/art/tools/extract_additive.py <t5_bald.png> <layers_dir> \
  armor_body_castilian_buffcoat_01=a1_buffcoat.png:armor \
  helmet_castilian_cabasset_01=a2_cabasset.png:helmet \
  weapon_arquebus_01=a3_arquebus.png:weapon
python documentation/art/tools/a0_check.py <layers_dir> documentation/art/a0/env_fx check.png "A2 arquebusier" documentation/art/a2/castilian_arquebusier/combos.json
```
`combos.json` includes cross-mixes with the Rodelero's kit, to prove that items swap between units.

**Culture/history PH:** the buff coat, bandolier and cabasset are generic mid-16th-century Spanish arquebusier kit. Confirm against design's DES-1b Castilian brief.

## Result (2026-12-11)
- `a2_check_arquebusier.png`: the full kit, head 2, and cross-mixes with the A0 Rodelero kit (breastplate + cabasset + arquebus, buff coat + morion + sword + shield) all assemble at zoom 0.75, 1.0 and 1.5, facing right and mirrored. The G tint works on the sleeves.
- `layers/`: buff coat (+ mask), cabasset (+ `hides_hair`), arquebus. `painted/` holds the 3 sources. `extract_report.txt` has the alignment.
- **Fixed:** the boots now cover the feet. The coat is re-extracted from `painted/a1b_buffcoat_boots.png`, an edit of A1. The extractor keeps the bare fists at the rig grips out of armor layers, unless the change there is strong (gloves).
- The arquebus source came back at 2× resolution. A fine-alignment pass and speck removal handle it.
