# A0 last test: master-character removal chain

**Why:** painted pass 1 looked wrong. Each piece was painted alone from a crude guide, so nothing shared one design, scale or level of detail. In this test, one complete character is painted first, then items are removed one at a time. Each layer is the difference between two steps, so every layer comes from the same picture.

**Pass condition:** the reassembled layers match the painted master, every combination assembles at zoom 0.75, 1.0 and 1.5, and it doesn't look weird to the director. If it fails, AI is not used for the base body and heads (see the freelancer fallback).

- `t0_master_guide.png`: our own guide. It has compact proportions, a large head, a three-quarter pose and fists on the old handoff grip points (128, 152) and (66, 146); the painted master moved them, and CR-ART-03 records the measured ones, on a flat green background, because grey merges with steel.
- `selftest_check.png`: the pipeline run on a synthetic chain made from guide shapes. It proves the extraction, not the art.
- Tools: `../../tools/make_master_guide.py`, `../../tools/extract_chain.py`, `../../tools/a0_check.py`.

**CR-ART-02 (superseded by CR-ART-03 in `../../change_requests.md`, which covers the head line and all anchors):** move the head-top line from y = 52 to y = 42 and the head centre from (100, 72) to (100, 68), so heads can be large in line with the approved direction. The neck (98, 94), the grips and the pivot don't change. The guide already uses this. Blocking: A0 lock.

## Chain (fal Playground, done 2026-12-11)

Each step uploads the **previous step's result**, not the guide, except T1.

| Step | Upload | Save as |
|---|---|---|
| T1 | `t0_master_guide.png` | `t1_master` |
| T2 | T1 result | `t2_no_kit` |
| T3 | T2 result | `t3_no_helmet` |
| T4 | T3 result | `t4_no_armor` |
| T5 | T4 result | `t5_bald` |
| T6 (optional) | T5 result | `t6_head_02` |

**Model order:** Nano Banana 3 Edit first, then Krea 3 Edit, then FLUX.3 Klein Image Editing. Keep one model for the whole chain if the free generations allow it.

## Result (2026-12-11): PASS, director-approved ("looks okay")

> **Update 2026-12-15:** the layers in `layers/` have since been fixed (sword repainted, helmet brims cleaned, head_02 repainted) and clean-cut. See `../fixes/README.md` and `../fixes/check_clean_cut.png`. `a0_check_last_test.png` below shows the earlier, uncleaned layers.

- `a0_check_last_test.png`: every combination assembles at zoom 0.75, 1.0 and 1.5, facing right and mirrored. The reassembled figure matches the painted master.
- `layers/`: body, head_01, head_02, hair, beard, armor (+ tint mask), helmet (+ `hides_hair`), sword and shield, each on the 192 × 256 canvas.
- `painted_chain/`: the 6 source images (T1–T5 in Nano Banana 3 Edit / Krea 3 Edit, T6 in FLUX.3 Klein Image Editing). `extract_report.txt` has the alignment and the measured grip points.

**Known issues**

1. **The grip points moved.** *Now: CR-ART-03 filed, awaiting engineering.* The painted master holds the sword in the screen-left fist at about (87, 122) and the shield on the right at about (146, 125). The handoff rig has the main hand at (128, 152) and the off hand at (66, 146). To adopt this body, the anchors must change: a CR to engineering, possible only during A0.
2. *Now: engineering question Q-ART-01.* **The sword layer includes the gripping fist,** because the fist changes shape when the sword is removed. That's fine for one skin tone, but it needs an R (skin) mask or a skin-free grip before more skin tones exist.
3. **The scabbard was dropped,** because it changed with the sword. It belongs in an armor/belt layer.
4. *Fixed 2026-12-15: head_02 repainted as a clearly different man (`../fixes/`).* **head_02 was only slightly different** from head_01. It needs a stronger edit for real variety.
5. *Still open.* Not yet proven: equipment fitting a **second body**. Plan: make every new body by editing this body ("same pose, different build/skin"), and every new item by editing the bare body ("put on X"). The difference between the two images is then the new layer, in the same pose and on the same anchors.
