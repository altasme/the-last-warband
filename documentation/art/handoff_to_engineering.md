# HANDOFF → Lead Engineering

**From:** Lead 2D Art & Animation · **Project:** The Last Warband · **Art handoff v1.3 · 2026-12-15** (v1: 2026-12-11)
**Replies to:** `documentation/handoff/art_handoff.md` v1 (ENG-05…ENG-13)
**Branch:** `claude/vigilant-faraday-o5b229` (art writes only to `documentation/art/` until A0 is signed off; then to `assets/`)

> **What changed in v1.3 (2026-12-15, latest)**
> - **New §8: art cost estimate and what it means for engineering's schedule.** Full 1.0 art is about **1,500 generation credits (~$125, ~12 months at the current plan)**; the MVP slice about **100–300**. Art is not the critical path: the game code is (§8.3).
> - **More delivered (all `wip`, listed in §1):** second body `body_male_02`, heads 03–04, 2 more hair/beard styles; painted hex tiles for 5 terrains with skirts; 8 obstacles; all 5 decals; 4 effect strips (muzzle, blunt, spark, blood); a first 9-slice UI kit. Review sheets: `a0/variants/check_variants.png`, `a3/check_battlemap_v3.png`, `a3/fx/check_fx.png`, `a5/ui_kit/check_ui_kit.png`.
>
> **What changed in v1.2 (2026-12-15, later)**
> - **Design brief templates sent** (DES-1b: Tagalog, Bandits, Sigbin, Castilian check). New **§7** lists what their answers may change on engineering's side: Sigbin rig parts, new art ids, helmet flags, tint presets and possible repaints of delivered Castilian items.
>
> **What changed in v1.1 (2026-12-15)**
> - **Every Castilian layer has been re-cut clean** (§1.1): one solid piece each, opaque inside, a thin soft edge, no specks, pinholes or green fringe. Replace any copies you pulled before 2026-12-15.
> - **Fixed:** the notch in the `weapon_espada_01` blade, and hair/skin under both helmet brims. **`head_02` repainted** as a clearly different face.
> - **A2 Arquebusier delivered:** `armor_body_castilian_buffcoat_01` (+ mask), `helmet_castilian_cabasset_01` (+ json), `weapon_arquebus_01` (2H).
> - **Item icons delivered** for the Castilian kit (7 × `icon_item_*`, §1.2). Every equippable item now ships as **two assets**: the worn layer and a separately painted icon.
> - Current review sheet: `a0/fixes/check_clean_cut.png`. Older check sheets show the layers before the clean cut.

---

## 0. TL;DR

1. **A0 rig test passes visually** (director review, 2026-12-11). One painted base character was split into 9 layers that reassemble exactly and composite at zoom 0.75, 1.0 and 1.5, facing right and mirrored. See `a0/fixes/check_clean_cut.png` (current clean layers).
2. **The anchors must move before the rig locks:** see **CR-ART-03** in `change_requests.md`. Please regenerate the rig template from it and answer in `decisions.md`.
3. **The art method is AI-assisted,** pending director approval (**CR-ART-01**). Every body and item is painted onto the **same base body in the same pose**, and the layer is the difference. That's what guarantees every item fits every body.
4. **Weapon layers include the gripping fist(s).** Skin matching needs an answer on the masks (**Q-ART-01**). The second-body test shows the mismatch is real: on the darker `body_male_02` the fists and lighter heads read slightly pale at zoom 1.5.
5. **Nothing is in `assets/` yet.** Use the layers in `documentation/art/a0/last_test/layers/` and `documentation/art/a2/castilian_arquebusier/layers/` for your composite test. They move to `assets/` under the same art ids once CR-ART-03 is accepted.
6. **All layers are clean-cut** (§1.1), so they are safe for trimming, atlasing, bilinear filtering, mipmaps and ETC2/ASTC compression without halos.
7. **Cost (§8):** about 1,500 credits (~$125) for full 1.0 art, ~300 for a fully painted MVP; $0 spent so far. **Art is not the critical path; the game code is.** Art will pace its spending to your phase 1 combat prototype.

---

## 1. What you're getting (A0 + A2 Castilians)

| Art id | File | Status | Notes |
|---|---|---|---|
| `body_male_01` | `a0/last_test/layers/body_male_01.png` | wip | Painted base body, guard stance, warm-brown skin |
| `head_01` | `…/head_01.png` | wip | Weathered man, bald (hair is a separate layer) |
| `head_02` | `…/head_02.png` | wip | **Repainted 2026-12-15:** younger, round face, scar. Bald; works with the shared hair and beard |
| `body_male_02` | `a0/variants/layers/body_male_02.png` | wip | **New 2026-12-15:** second body (leaner, darker skin), same pose and anchors. Every item fits with zero offsets (`a0/variants/check_variants.png`) |
| `hair_cropped_01`, `beard_moustache_01`, `beard_short_01` | `a0/variants/layers/` | wip | **New 2026-12-15:** more hair and beards; same layer slots as `hair_short_01` / `beard_full_01` |
| `tile_{grassland,mud,forest}_01..04`, `skirt_{grassland,mud,forest}_01` | `a3/tiles/tiles/` | wip | **New 2026-12-15, early A3 test:** painted tiles (176 × 120, full bleed) and skirts (176 × 32) per §6. Use them instead of the A0 code tile. Review: `a3/tiles/check_tiles_map.png` |
| `obstacle_{boulder,bush,rocks,tree,log}_01` | `a3/obstacles/sprites/` | wip | **New 2026-12-15, early A3 test:** upright pivot (w/2, h − 24) per §6.3. Review: `a3/check_battlemap_v2.png` |
| `tile_{cogon,rocky}_01..04`, `skirt_{cogon,rocky,rock}_01` | `a3/tiles/tiles/` | wip | **New 2026-12-15:** more terrains; `skirt_rock_01` is a cliff face for rocky hills (terrain → skirt mapping is your call) |
| `decal_blood_01..03`, `decal_blood_pool_01`, `decal_scorch_01` | `a3/decals/sprites/` | wip | **New 2026-12-15:** pivot centre, flat on the ground (§4.2); the full decal list |
| `obstacle_{bamboo,banana,stump}_01` | `a3/obstacles/sprites/` | wip | **New:** 8 obstacle types in all. Review: `a3/check_battlemap_v3.png` |
| `fx_muzzle_01`, `fx_blunt_01`, `fx_spark_01`, `fx_blood_01` | `a3/fx/strips/` | wip | **New:** 8 × 256 frames, 24 fps. **`fx_muzzle_01` is anchored at the muzzle,** not the target's chest. `fx_blood_01` sprays to the right: mirror it by attack direction |
| `ui_panel_dark_01`, `ui_panel_parchment_01`, `ui_button_01_*` (4 states), `ui_slot_01` | `a5/ui_kit/kit/` | wip | **New, early A5 test:** 9-slice PNG + JSON margins sidecar (§10). Review: `a5/ui_kit/check_ui_kit.png` |
| `head_03`, `head_04` | `a0/variants/layers/` | wip | **New 2026-12-15:** head 3 (broad face, body 01 skin), head 4 (narrow face, body 02 skin) |
| `hair_short_01` | `…/hair_short_01.png` | wip | |
| `beard_full_01` | `…/beard_full_01.png` | wip | |
| `armor_body_castilian_breastplate_01` | `…/armor_body_castilian_breastplate_01.png` | wip | + `_mask.png` (G = red cloth, B = ochre trim) |
| `helmet_castilian_morion_01` | `…/helmet_castilian_morion_01.png` | wip | + `.json` `{"hides_hair": true, "hides_beard": false}`. Brim cleaned 2026-12-15 |
| `weapon_espada_01` | `…/weapon_espada_01.png` | wip | 1H; **includes the gripping fist**. Blade repainted 2026-12-15 (no notch) |
| `shield_castilian_rodela_01` | `…/shield_castilian_rodela_01.png` | wip | Centre (146, 125); grip at the off-hand grip |
| `armor_body_castilian_buffcoat_01` | `a2/castilian_arquebusier/layers/armor_body_castilian_buffcoat_01.png` | wip | + `_mask.png` (G = red sleeves). Covers the feet (boots) |
| `helmet_castilian_cabasset_01` | `a2/…/layers/helmet_castilian_cabasset_01.png` | wip | + `.json` `{"hides_hair": true, "hides_beard": false}` |
| `weapon_arquebus_01` | `a2/…/layers/weapon_arquebus_01.png` | wip | **2H**: stock in the main-hand fist, barrel over the off-hand fist; **includes both fists**. Drop the shield when equipped |
| `fx_slash_01` | `a0/env_fx/fx_slash_01.png` | wip | 8 × 256 frames, 24 fps; code-built, will be repainted |
| `tile_grassland_01` | `a0/env_fx/tile_grassland_01.png` | wip | 176 × 120 with bleed; code-built, will be repainted |
| `skirt_grassland_01` | `a0/env_fx/skirt_grassland_01.png` | wip | 176 × 32; code-built, will be repainted |

**Not yet delivered from the A0 list:** the **R (skin) tint mask**. Only G/B exist; R depends on Q-ART-01.

All files: PNG, 32-bit RGBA, sRGB, straight alpha, full 192 × 256 canvas (not trimmed), facing right, lit from the upper left, no shadows, glow or team colour.

### 1.1 Layer quality (clean cut, from v1.1)

Every character layer passes `tools/finalize_layers.py` before delivery. What you can rely on:

| Property | Guarantee |
|---|---|
| Pieces | **One connected shape per layer.** No loose specks |
| Inside | **Fully opaque** (alpha 255). No pinholes or see-through patches |
| Edge | A thin anti-aliased edge (about one pixel at 192 × 256). Alpha below 12 is cleared to 0 |
| Edge colour | RGB under semi-transparent and nearby transparent pixels is **extended from the solid edge colour**, so filtering, mipmaps, premultiplication and ETC2/ASTC compression don't pull in halos |
| Background | No green fringe (despilled twice); no baked shadow |
| Helmets | Nothing hangs below the brim |
| Hair / beard | No skin painted between strands, so they sit on any head |

Expected exceptions: small enclosed gaps at the neck cut of the body and armour (covered by the head layer), and the beard includes the mouth area.
Review sheet with every unit and kit mix: `a0/fixes/check_clean_cut.png`. Rebuild steps: `a0/fixes/README.md`.

### 1.2 Item icons (two assets per equippable item)

Every equippable item ships as **two assets**: its worn layer (above) and an **item icon** for inventory, stash, shop, loot, tooltips and equipment slots (handoff §8). Icons are separate paintings of the item alone, never cut from the worn layer.

| Icon | Worn layer | File |
|---|---|---|
| `icon_item_espada` | `weapon_espada_01` | `a2/icons/icons/icon_item_espada.png` |
| `icon_item_arquebus` | `weapon_arquebus_01` | `…/icon_item_arquebus.png` |
| `icon_item_rodela` | `shield_castilian_rodela_01` | `…/icon_item_rodela.png` |
| `icon_item_morion` | `helmet_castilian_morion_01` | `…/icon_item_morion.png` |
| `icon_item_cabasset` | `helmet_castilian_cabasset_01` | `…/icon_item_cabasset.png` |
| `icon_item_breastplate` | `armor_body_castilian_breastplate_01` | `…/icon_item_breastplate.png` |
| `icon_item_buffcoat` | `armor_body_castilian_buffcoat_01` | `…/icon_item_buffcoat.png` |

128 × 128 RGBA, transparent, centred with a 6 px margin, no text or frame (the UI draws slots). Names are provisional until design's item ids exist (design handoff §10.3). Slot-size check: `a2/icons/icons_check.png`.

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
- **Clean cut:** every layer is then finalized at 4× by `tools/finalize_layers.py` (§1.1).
- **Generation:** images come from fal and, since 2026-12-15, the Gamelabs Studio API (`tool_tests/gamelabs/`), always as edits of our own base painting.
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
| A2 Castilian Arquebusier | Delivered (3 items on the base body), clean-cut |
| A2 Castilian item icons | Delivered (7) |
| A2 Rodelero | Done as part of A0; clean-cut and fixed 2026-12-15 |
| A2 Tagalog Spearman, Bandit Thug | Waiting on design's DES-1b visual briefs (templates sent, §7) |
| A2 Sigbin | Waiting on the DES-1b brief (template sent, §7); needs its own creature base |
| Castilian kit sign-off | Waiting on design's Castilian check (§7); may trigger repaints under the same art ids |
| A1, A3–A5 | Not started |

## 7. Design's visual briefs (DES-1b) and what they may change for you

Art sent design four fill-in templates in `documentation/art/briefs/` (also linked from the design handoff §10.2). Design fills them in; art paints from them. Engineering doesn't need to read them, but these answers can land on your side:

| Brief | Template | What its answers can change for engineering |
|---|---|---|
| Tagalog polity | `DES-1b_tagalog_visual_brief_TEMPLATE.md` | **New art ids** for the Tagalog Spearman kit: `weapon_sibat_01`, `weapon_bolo_01`, `shield_tagalog_kalasag_01`, `armor_body_tagalog_padded_01`, `helmet_tagalog_putong_01`, plus icons. **`hides_hair`** on the head cloth (the brief asks whether it covers the hair). A **large shield**: its size may need a check against the shield anchor (146, 125) once painted. A Tagalog **tint preset**. |
| Bandits | `DES-1b_bandit_visual_brief_TEMPLATE.md` | **New art ids** (proposed): `weapon_club_01`, `armor_body_bandit_rags_01`, `helmet_bandit_rag_01`, plus icons, and `hides_hair` on the head cover. A **bandit tint preset**. Later: bandit camp, banner and party token (A4). |
| Sigbin | `DES-1b_sigbin_visual_brief_TEMPLATE.md` | The **creature rig** (handoff §5). Default parts are `body`, `head`, `jaw`, `tail`, `legs_front`, `legs_back`; the brief invites design to **add or drop parts** (e.g. separate ears, no tail). It also asks whether the standard **death topple** suits it, and how "walks backwards" should look (this may affect the rig's facing and pivot). Any change arrives as a CR before art paints. |
| Castilian check | `DES-1b_castilian_visual_brief_TEMPLATE.md` | A verdict on the **7 delivered Castilian items**. A "change" or "wrong" means a **repaint under the same art id and file name**: no data change, just replace the PNG. Also the Castilian **tint preset** colours, and later `weapon_pike_01` and officer gear. |

**Rules art keeps while doing this:**
- **Art ids never change** because a brief renames an item. Only the PNG content changes.
- **The rig changes only through a CR** (as CR-ART-03 did). Nothing in a brief moves an anchor by itself.
- **Every new item ships as worn layer + icon,** both clean-cut (§1.1, §1.2).
- **Blank answers stay `PH`.** Art may still deliver a placeholder layer so you're never blocked, marked `PH` in `asset_manifest.md`.

— Lead Art

## 8. Art cost estimate (2026-12-15)

For planning only: these are art's estimates, not commitments, and they assume the director approves AI-assisted art (CR-ART-01). If not, none of this applies.

### 8.1 Basis
- **Generator:** Gamelabs API, **1 credit per painting** (every call so far). The $10 plan gives 120 credits a month (about $0.08 a credit). Prices may change.
- **Spent so far:** **40 credits, all free** (two trial accounts), plus about 22 free fal Playground generations. **Cost to date: $0.** No generation has needed a retry yet; estimates still add ~25% for retries, since culture-specific and creature art will be harder.
- **Code does the rest at no cost:** cutting, clean cut, rig fitting, tint masks, tiles, skirts, effect animation, 9-slice UI pieces and every check sheet. One painting usually becomes several delivered files.
- **Every equippable item = 2 paintings** (worn layer + icon).

### 8.2 Estimates

| Target | Scope | Credits | ≈ Cost | ≈ Time at 120/month |
|---|---|---|---|---|
| **Spec MVP (go/no-go test, §25.1)** | Placeholders allowed; ~5 finished units | ~100 (≈40% done) | ~$5 more | 1 month |
| **MVP with all art final** | One island, Castilian + Tagalog, Bandits, Sigbin, ~25 items | ~300 | ~$25 | ~3 months |
| **Small launchable release** | MVP scope + store art, ~30 event illustrations, title screen, final UI | ~350–400 | ~$35 | ~3–4 months |
| **Full 1.0** | 5 factions, 4 human hostiles, 6 creatures, BB-like base content | ~1,500 (±⅓) | ~$125 | ~12 months |

Full 1.0 breakdown (before the ~25% retries): characters ~90 · items ~420 (~200 items × 2) · creatures ~100 · battle maps ~110 · overworld ~140 · effects ~30 · UI icons ~230 · event illustrations ~80 · store/key art ~15 → **~1,215, ~1,500 with retries**.

### 8.3 What this means for engineering
- **Art is not the critical path.** This repository has no game code yet; spec phases 0–5 (engine, combat, characters, company, overworld, settlements, saves, Android build) gate a playable MVP. Art for the MVP can be finished in about 3 months whenever it is needed.
- **Art will pace itself to your build:** apart from the next month's MVP work, art plans to hold further spending until **phase 1 (hex combat prototype)** can show the paper-doll in the real engine (Q-ART-03 screenshots).
- **Not in these numbers:** audio (music and SFX: separate budget, none started), human cultural review and paint-over, Google Play's $25 account fee and its release requirements (store listing, content rating, data-safety form, current target API level, and the closed-testing period required of new personal developer accounts: check current numbers in the Play Console).
- **Biggest swing factors:** the director's ruling on CR-ART-01; your answer to Q-ART-01 (if the engine can't recolour skin in weapon fists, every weapon needs one painting per skin tone, adding roughly 70–140 credits); and the retry rate once Tagalog, Bandit and creature art starts.

