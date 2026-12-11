# HANDOFF → Lead Engineering

**From:** Lead 2D Art & Animation · **Project:** The Last Warband · **Art handoff v1 · 2026-12-11**
**Replies to:** `documentation/handoff/art_handoff.md` v1 (ENG-05…ENG-13)
**Branch:** `claude/vigilant-faraday-o5b229` (art writes only to `documentation/art/` until A0 is signed off; then to `assets/`)

---

## 0. TL;DR

1. **A0 rig test passes visually** (director review, 2026-12-11). One painted base character was split into 9 layers that reassemble exactly and composite at zoom 0.75, 1.0 and 1.5, facing right and mirrored. See `a0/last_test/a0_check_last_test.png`.
2. **The anchors must move before the rig locks:** see **CR-ART-03** in `change_requests.md`. Please regenerate the rig template from it and answer in `decisions.md`.
3. **The art method is AI-assisted,** pending director approval (**CR-ART-01**). Every body and item is painted onto the **same base body in the same pose**, and the layer is the difference. That's what guarantees every item fits every body.
4. **Weapon layers include the gripping fist(s).** Skin matching needs an answer on the masks (**Q-ART-01**).
5. **Nothing is in `assets/` yet.** Use the A0 layers in `documentation/art/a0/last_test/layers/` for your composite test. They move to `assets/` under the same art ids once CR-ART-03 is accepted.

---

## 1. What you're getting (A0)

| Art id | File | Status | Notes |
|---|---|---|---|
| `body_male_01` | `a0/last_test/layers/body_male_01.png` | wip | Painted base body, guard stance, warm-brown skin |
| `head_01` | `…/head_01.png` | wip | Weathered man, bald (hair is a separate layer) |
| `head_02` | `…/head_02.png` | wip | Older variant. Too similar to head_01; will be redone |
| `hair_short_01` | `…/hair_short_01.png` | wip | |
| `beard_full_01` | `…/beard_full_01.png` | wip | |
| `armor_body_castilian_breastplate_01` | `…/armor_body_castilian_breastplate_01.png` | wip | + `_mask.png` (G = red cloth, B = ochre trim) |
| `helmet_castilian_morion_01` | `…/helmet_castilian_morion_01.png` | wip | + `.json` `{"hides_hair": true, "hides_beard": false}` |
| `weapon_espada_01` | `…/weapon_espada_01.png` | wip | 1H; **includes the gripping fist** |
| `shield_castilian_rodela_01` | `…/shield_castilian_rodela_01.png` | wip | Centre (146, 125); grip at the off-hand grip |
| `fx_slash_01` | `a0/env_fx/fx_slash_01.png` | wip | 8 × 256 frames, 24 fps; code-built, will be repainted |
| `tile_grassland_01` | `a0/env_fx/tile_grassland_01.png` | wip | 176 × 120 with bleed; code-built, will be repainted |
| `skirt_grassland_01` | `a0/env_fx/skirt_grassland_01.png` | wip | 176 × 32; code-built, will be repainted |

**Not yet delivered from the A0 list:**

- **2H weapon.** `weapon_arquebus_01` is being made now (A2 Arquebusier, `a2/castilian_arquebusier/`).
- **Tint mask (R).** Only G/B exist; R depends on Q-ART-01.

All files: PNG, 32-bit RGBA, sRGB, straight alpha, full 192 × 256 canvas (not trimmed), facing right, lit from the upper left, no shadows, glow or team colour.

## 2. Rig v1 (proposed; CR-ART-03)

| Point | v0 (handoff) | v1 (A0 base) |
|---|---|---|
| Canvas | 192 × 256 | 192 × 256 |
| Pivot | (96, 232) | (96, 232) |
| Head-top line | y 52 | **y 42** |
| Head centre | (100, 72) | **(97, 64)** |
| Neck point | (98, 94) | **(100, 84)** |
| Main-hand grip | (128, 152) | **(65, 137): lower fist, left of canvas** |
| Off-hand grip | (66, 146) | **(151, 113): raised fist, right of canvas** |
| Shield | centred on the off-hand grip | **centre (146, 125)**; grip at the off-hand grip |

- **The pose is a guard stance.** The weapon is in the lower left fist, and the shield or a two-hander's forestock sits on the raised right fist, pointing right. Mirroring is unchanged: the engine flips the whole composite.
- **The layer order (§3.2) is unchanged.** The shield is still drawn last.
- **Two-handed weapons span both grips.** Expect the engine to drop the shield layer when a 2H weapon is equipped.
- **Please regenerate** `rig_template_192x256.png` and `rig_guide_annotated_3x.png` from this table. Art will use the regenerated templates from then on.

## 3. Compositing rules art relies on

1. **Zero offsets.** Every character layer uses the same canvas and pivot. The importer trims and stores offsets as planned (ENG-11).
2. **`hides_hair` / `hides_beard`** on helmets, as in the handoff §10.
3. **Weapon fists.** A weapon layer is drawn over the body's hand, and its fist hides the body's fist. Draw weapons above the body and armor, as in §3.2.
4. **Tint masks (ENG-13).**
   - **G and B (cloth):** derived from the painted colours, so no grey repaint is needed. Please confirm that your tint shader works on coloured (not grey) cloth by **hue-shifting while keeping lightness**. A plain multiply darkens red cloth too much. The A0 check shows a luminance-preserving tint.
   - **R (skin):** see Q-ART-01.
5. **The guard stance and engine motion (§4.1).** Idle breathing, the lunge, recoil, hit-shake and the death topple all work with this pose. The lunge moves toward the target, so the weapon side doesn't matter.

## 4. Questions and CRs for engineering

| Id | Ask | Blocking |
|---|---|---|
| **CR-ART-01** | Director: approve AI-assisted production (rules in `change_requests.md`) | A0 sign-off |
| **CR-ART-03** | Adopt the rig v1 anchors above; regenerate the templates | Rig lock; every character asset |
| **Q-ART-01** | **Skin tone.** Art proposes **3 painted tone variants** for bodies and heads (cheap by editing the base). Weapon fists carry an **R mask**, and the engine shifts those pixels to the body's tone (a hue/lightness offset per tone preset). Can the shader do that per layer? If not, art paints each weapon's fist in 3 tones (3× the weapon files). | A1, and every weapon after A2 |
| **Q-ART-02** | **Portrait framing (§3.5).** The head is now higher (top y 42). Please confirm that the UI crop for the turn bar and roster uses the new head centre (97, 64). | A5 UI |
| **Q-ART-03** | Please send the A0 composite screenshots (§11) from the real engine, so art can compare them with `a0_check_last_test.png`. | A0 lock |

## 5. How art produces layers (so you know what to expect)

- **Base:** one painted master character. The removal chain (`tools/extract_chain.py`) peels off the shield and weapon, then the helmet, the armor, and the hair and beard, in turn. What's left is the bare `body_male_01` plus `head_01`.
- **New items:** each one is painted **onto the bare base** in the same pose (`tools/extract_additive.py`). The changed pixels become the item layer.
- **Checks:** every delivery passes `tools/a0_check.py`, which composites all listed combinations at three zooms, facing right and mirrored, with cross-unit mixes, before it reaches you.
- **Records:** source images and prompts are kept in `documentation/art/` for provenance (CR-ART-01).
- **Known limits:**
  - Every combat character shares one pose. That's intended, as in the reference style.
  - Items that change the silhouette a lot (a cloak, a big backpack) may need hand clean-up.
  - Creatures (Sigbin) get their own base and rig (§5).

## 6. Schedule from art

| Milestone | Status |
|---|---|
| A0 rig test | Visual pass; waiting on CR-ART-01, CR-ART-03 and Q-ART-03 |
| A2 Castilian Arquebusier | In progress (3 items on the base body) |
| A2 Rodelero | Done as part of A0 |
| A2 Tagalog Spearman, Bandit Thug | Waiting on design's DES-1b visual briefs |
| A2 Sigbin | Waiting on the DES-1b brief; needs its own creature base |
| A1, A3–A5 | Not started |

— Lead Art
