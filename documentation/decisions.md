# Decisions Log

Spec rule 10 / §1.0: every SHOULD-deviation and every default taken from Appendix A is recorded here.
Appendix A defaults (D-01 … D-20) apply until the director overrides them; overrides go in the table at the bottom.

## Engineering decisions (ENG-xx)

Status: **PROPOSED** = engineering's working default; it can be overturned by the director or by Phase 0/1 evidence.
**LOCKED** = other leads' work depends on it; changing it costs rework.

| ID | Decision | Status | Reason |
|---|---|---|---|
| ENG-01 | **Content is authored as JSON in `data_src/<type>/`**. An engineering import tool converts it to typed `.tres` Resources in `data/` (spec §22 is unchanged at runtime). Design never hand-edits `.tres`. | PROPOSED | The design lead works in a chat with no Godot editor. JSON diffs cleanly, can be validated in CI, and is easy to paste. |
| ENG-02 | Percentages in source JSON are **whole-percent integers** (field suffix `_pct`, e.g. `"armor_damage_pct": 90`). The engine stores percent × 100 as an int (spec §9.12). If a value needs a fraction of a percent, raise a CR. | LOCKED | Keeps content human-readable and integer math deterministic. |
| ENG-03 | Ids are `<type>.<snake_case>` (e.g. `weapon.kampilan_basic`). Ids never change once committed, even when the display name changes. Placeholder **display names** start with `PH_` (Rule 13); ids do not. | LOCKED | Saves and data references use ids. |
| ENG-04 | Player-facing text is written inline in English in the JSON (`name`, `desc`, `text`, …). The importer extracts it to string tables keyed by id + field (D-18). | PROPOSED | Translation-ready from day one without making design manage keys. |
| ENG-05 | Combat hexes are **flat-top, axial**, drawn vertically squashed (×0.75) for the isometric-inspired look. Footprint at zoom 1.0: **160 × 104 px**. One height level = **24 px** vertical offset. | LOCKED | Art needs fixed footprints before painting tiles. Flat-top suits landscape screens. |
| ENG-06 | Combat zoom 0.75–1.5, default 1.0. Hex picking resolves to the nearest hex centre and always goes through preview → confirm (spec §19.6). | PROPOSED | At zoom 0.75 a hex is 120 × 78 px: wide enough for 48 dp, not tall enough. Preview-confirm protects against mis-taps. Re-check on device in Phase 1. |
| ENG-07 | Paper-doll characters: **every layer shares one canvas, 192 × 256 px, pivot (96, 232), facing right**. The engine mirrors for left. Fixed neck, main-hand and off-hand points (see `handoff/art_handoff.md`). | LOCKED | Layers composite by plain stacking: no per-layer offsets, no rigging tool. |
| ENG-08 | Death = engine topples the composite (rotate and settle) plus a blood decal, then leaves it as the corpse. No bespoke corpse art at MVP. | PROPOSED | Cuts the corpse art count to zero. Art may request bespoke corpses later (CR). |
| ENG-09 | **Art filename = art id** (`category_subject_variant.png`, e.g. `armor_castilian_morion_01.png`). No `_vNN` revision suffix; revisions live in git history. | **LOCKED: approved by the director as D-22; spec §20.3 updated in v2.1** | Data files reference art ids. A version suffix would force a data edit on every repaint. The spec's own example (`armor_castilian_morion_01`) has no `v` either. |
| ENG-10 | The engine draws: ground shadows, team rings, hex highlights, selection outline, hit flash, night tint, height side-skirts tinting, and all tweened motion. Art paints none of these. | LOCKED | One source of truth, and it works with every layer combination. |
| ENG-11 | Art delivers individual PNGs (RGBA, sRGB, straight alpha). Engineering trims, packs atlases and compresses (ETC2/ASTC) at import. | LOCKED | Atlas layout is a build concern; art shouldn't hand-pack. |
| ENG-12 | UI base viewport **1920 × 1080**, landscape, stretch mode `canvas_items`, aspect `expand`. On the reference 6.1″ 1080p phone, 48 dp ≈ 120 px, so interactive controls are ≥ 120 px in their smaller dimension and body text is ≥ 28 px. | PROPOSED | Gives spec §19.6 and §24.1 measurable numbers. |
| ENG-13 | Optional **tint masks**: `<art_id>_mask.png`, same canvas. Channels: R = skin, G = primary cloth, B = secondary cloth or trim (black = don't tint). The engine applies skin tone and faction or band colours. | PROPOSED | One armor painting can serve several factions and bandit variants. |
| ENG-14 | Godot version: latest stable 4.x at Phase 0 start, pinned in `architecture.md`. | PROPOSED | Spec §21.0. |

## Appendix A overrides (director)

| ID | Override | Date | Notes |
|---|---|---|---|
| D-08 | Individual campaign mood deferred **and no company morale**. Economic hardship and desertion only (spec 7.0a). Individual combat morale (9.14) unchanged. No morale meter, mood events or happiness calculations. | 2026-12-11 | Supersedes Q-ENG-01 and the withdrawn v2.1 company morale text |
| D-23 | **REJECTED:** company morale must not set starting combat morale. Each warrior keeps the individual combat morale rules. | 2026-12-11 | |
| D-25 | Deserter equipment follows BB's difficulty-based behaviour: **default, equipment returns to the stash**. A harder difficulty MAY let deserters take it. Data parameter `deserter_takes_equipment`. | 2026-12-11 | Hard behaviour must not be the default |
| D-26 | Hardship and desertion values are **deferred to balancing**. All parameters are data-driven and PENDING; test placeholders are tagged `PLACEHOLDER`. | 2026-12-11 | No arbitrary final values |
| D-21 | **Male combat warriors only.** Male body sets only; shared rig and equipment compatibility kept; no gender-based stat modifiers. Female characters MAY appear in non-combat roles. | 2026-12-11 | Supersedes Q-ENG-02 and any earlier note or approval on this topic |
| D-22 | **No `_vNN` suffix in art filenames**; stable lowercase snake_case referenced by data; git holds history. | 2026-12-11 | Confirms ENG-09 |

## Open decisions (director)

| ID | Question | Status / working assumption |
|---|---|---|
| D-24 | Form of the ambition's company-wide morale-related reward | **None approved.** A temporary starting-morale bonus is a candidate, but only once its interaction with spec 9.14 is fully defined. Until then, ambitions grant renown only. |
| D-27 | Ritual-specialist recruit background (replaces generic "babaylan") | **None approved.** Pending research (`data/_sources.md`); candidate: region-specific backgrounds (*asog*, Visayas; *bayog*/*bayoguin*, Tagalog). Needs Filipino reader review. |
| D-01, D-11 and every other Appendix A row not listed above as an override | Open. Spec Appendix A defaults are working assumptions, **not approvals** | — |
| Q-ENG-03…09 (design handoff §3) | Open: arquebus reload, throwing ammo, currency and renown names, name lists, faction self-names, difficulty settings, hidden recruit stats | Engineering proposals in the handoff are **not** approved |
