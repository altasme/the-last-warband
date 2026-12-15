# Asset manifest

Every equippable item has two rows: its worn layer and its `icon_item_*`. Culture details stay `PH` until design's DES-1b brief for that group confirms them.

Status: `blocked` = waiting on a design brief (named in the notes column; brief status in the table at the end); `todo` = not made yet; `wip` = delivered for testing, may be repainted under the same id; `final` = signed off. Files live in `documentation/art/…` until A0 sign-off, then in `assets/` under the same art id.

| art_id | category | used by (data id, if known) | milestone | status | notes |
|---|---|---|---|---|---|
| body_male_01 | body | all combat humans | A0 | wip | Painted base body; defines rig v1 (CR-ART-03) |
| head_01 | head | | A0 | wip | |
| head_02 | head | | A0 | wip | Repainted 2026-12-15 (a0/fixes) |
| body_male_02 | body | all combat humans | A0 | wip | Leaner, darker skin, same pose; all items fit (a0/variants) |
| head_03 | head | | A0 | wip | Broad face, broken nose; body 01 skin (a0/variants) |
| head_04 | head | | A0 | wip | Narrow face; body 02 skin (a0/variants) |
| hair_cropped_01 | hair | | A0 | wip | Very short, receding (a0/variants) |
| beard_moustache_01 | beard | | A0 | wip | Moustache only (a0/variants) |
| beard_short_01 | beard | | A0 | wip | Short trimmed beard (a0/variants) |
| tile_grassland_01..04 | tile | combat | A3 | wip | Painted, early test (a3/tiles); replaces the code placeholder |
| tile_mud_01..04 | tile | combat | A3 | wip | Painted, early test (a3/tiles) |
| tile_forest_01..04 | tile | combat | A3 | wip | Painted forest floor, early test (a3/tiles) |
| skirt_grassland_01, skirt_mud_01, skirt_forest_01 | skirt | combat | A3 | wip | Generic soil face + terrain lip (a3/tiles) |
| obstacle_boulder_01 | obstacle | combat | A3 | wip | 112 × 132, pivot (56,108) (a3/obstacles) |
| obstacle_bush_01 | obstacle | combat | A3 | wip | 128 × 142, pivot (64,118) (a3/obstacles) |
| obstacle_rocks_01 | obstacle | combat | A3 | wip | 96 × 100, pivot (48,76) (a3/obstacles) |
| obstacle_tree_01 | obstacle | combat | A3 | wip | 240 × 332, pivot (120,308) (a3/obstacles) |
| obstacle_log_01 | obstacle | combat | A3 | wip | 144 × 112, pivot (72,88) (a3/obstacles) |
| tile_cogon_01..04, skirt_cogon_01 | tile/skirt | combat | A3 | wip | Tall cogon grass (a3/tiles) |
| tile_rocky_01..04, skirt_rocky_01 | tile/skirt | combat | A3 | wip | Stone slabs and gravel (a3/tiles) |
| skirt_rock_01 | skirt | combat | A3 | wip | Cliff face for rocky hills (a3/tiles) |
| decal_blood_01 | decal | combat | A3 | wip | 128 × 64 (a3/decals) |
| decal_blood_02, decal_blood_03 | decal | combat | A3 | wip | 128 × 64 (a3/decals) |
| decal_blood_pool_01 | decal | combat | A3 | wip | 160 × 80, death pool (a3/decals) |
| obstacle_bamboo_01, obstacle_banana_01, obstacle_stump_01 | obstacle | combat | A3 | wip | 8 obstacle types now (a3/obstacles) |
| fx_muzzle_01 | fx | combat | A3 | wip | 8 frames; anchor = muzzle (a3/fx) |
| fx_blunt_01 | fx | combat | A3 | wip | 8 frames; anchor = target chest (a3/fx) |
| fx_spark_01 | fx | combat | A3 | wip | 8 frames; metal hit (a3/fx) |
| fx_blood_01 | fx | combat | A3 | wip | 8 frames; spray to the right, mirror by direction (a3/fx) |
| ui_panel_dark_01, ui_panel_parchment_01 | ui | all | A5 | wip | 9-slice 256 × 256, margins 24 (a5/ui_kit) |
| ui_button_01_{normal,pressed,disabled,selected} | ui | all | A5 | wip | 9-slice 192 × 128, margins 28 (a5/ui_kit) |
| ui_slot_01 | ui | all | A5 | wip | 9-slice 128 × 128, margins 20 (a5/ui_kit) |
| decal_scorch_01 | decal | combat | A3 | wip | 128 × 64 (a3/decals) |
| hair_short_01 | hair | | A0 | wip | |
| beard_full_01 | beard | | A0 | wip | |
| armor_body_castilian_breastplate_01 | armor_body | armor (heavy metal body, DES-1) | A0/A2 | wip | + _mask (G/B). Pending Castilian check (brief §6) |
| helmet_castilian_morion_01 | helmet | armor (metal head, DES-1) | A0/A2 | wip | hides_hair. Brim cleaned 2026-12-15 (a0/fixes). Pending Castilian check (brief §6) |
| weapon_espada_01 | weapon | weapon (1H blade, DES-1) | A0/A2 | wip | Includes fist; R mask pending Q-ART-01. Blade repainted 2026-12-15 (a0/fixes). Pending Castilian check (brief §6) |
| shield_castilian_rodela_01 | shield | shield.rodela | A0/A2 | wip | Centre (146, 125). Pending Castilian check (brief §6) |
| armor_body_castilian_buffcoat_01 | armor_body | | A2 | wip | Arquebusier; + _mask (G sleeves). Boots fixed (source a1b). Pending Castilian check (brief §6) |
| helmet_castilian_cabasset_01 | helmet | | A2 | wip | hides_hair. Brim cleaned 2026-12-15 (a0/fixes). Pending Castilian check (brief §6) |
| weapon_arquebus_01 | weapon | weapon (arquebus, DES-1) | A2 | wip | 2H; stock in the main fist, barrel over the off fist; R mask pending. Pending Castilian check (brief §6) |
| icon_item_espada | icon_item | weapon_espada_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons. Pending Castilian check (brief §6) |
| icon_item_arquebus | icon_item | weapon_arquebus_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons. Pending Castilian check (brief §6) |
| icon_item_rodela | icon_item | shield_castilian_rodela_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons. Pending Castilian check (brief §6) |
| icon_item_morion | icon_item | helmet_castilian_morion_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons. Pending Castilian check (brief §6) |
| icon_item_cabasset | icon_item | helmet_castilian_cabasset_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons. Pending Castilian check (brief §6) |
| icon_item_breastplate | icon_item | armor_body_castilian_breastplate_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons. Pending Castilian check (brief §6) |
| icon_item_buffcoat | icon_item | armor_body_castilian_buffcoat_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons. Pending Castilian check (brief §6) |
| weapon_sibat_01 | weapon | weapon (1H spear, DES-1) | A2 | blocked | Tagalog brief §7.1 |
| icon_item_sibat | icon_item | weapon_sibat_01 (worn layer) | A2 | blocked | Tagalog brief §7.1 |
| weapon_bolo_01 | weapon | weapon (1H blade, local, DES-1) | A2 | blocked | Tagalog brief §7.2 |
| icon_item_bolo | icon_item | weapon_bolo_01 (worn layer) | A2 | blocked | Tagalog brief §7.2 |
| shield_tagalog_kalasag_01 | shield | shield (large, DES-1) | A2 | blocked | Tagalog brief §7.3; check size against the shield anchor |
| icon_item_kalasag | icon_item | shield_tagalog_kalasag_01 (worn layer) | A2 | blocked | Tagalog brief §7.3 |
| armor_body_tagalog_padded_01 | armor_body | armor (light body, DES-1) | A2 | blocked | Tagalog brief §7.4 |
| icon_item_padded | icon_item | armor_body_tagalog_padded_01 (worn layer) | A2 | blocked | Tagalog brief §7.4 |
| helmet_tagalog_putong_01 | helmet | armor (light head, DES-1) | A2 | blocked | Tagalog brief §7.5; hides_hair from the brief |
| icon_item_putong | icon_item | helmet_tagalog_putong_01 (worn layer) | A2 | blocked | Tagalog brief §7.5 |
| weapon_club_01 | weapon | weapon (1H blunt, DES-1) | A2 | blocked | Bandit brief §6.1 |
| icon_item_club | icon_item | weapon_club_01 (worn layer) | A2 | blocked | Bandit brief §6.1 |
| armor_body_bandit_rags_01 | armor_body | | A2 | blocked | Bandit brief §6.2; id proposed |
| icon_item_rags | icon_item | armor_body_bandit_rags_01 (worn layer) | A2 | blocked | Bandit brief §6.2 |
| helmet_bandit_rag_01 | helmet | | A2 | blocked | Bandit brief §6.3; id proposed; hides_hair from the brief |
| icon_item_rag | icon_item | helmet_bandit_rag_01 (worn layer) | A2 | blocked | Bandit brief §6.3 |
| creature_sigbin_body_01 | creature | Sigbin | A2 | blocked | Sigbin brief; rig parts may change (CR first) |
| creature_sigbin_head_01 | creature | Sigbin | A2 | blocked | Sigbin brief |
| creature_sigbin_jaw_01 | creature | Sigbin | A2 | blocked | Sigbin brief |
| creature_sigbin_tail_01 | creature | Sigbin | A2 | blocked | Sigbin brief; may be dropped |
| creature_sigbin_legs_front_01 | creature | Sigbin | A2 | blocked | Sigbin brief |
| creature_sigbin_legs_back_01 | creature | Sigbin | A2 | blocked | Sigbin brief |
| creature_sigbin_rig | rig json | Sigbin | A2 | blocked | Sigbin brief §3–§4 (parts, pivots, facing) |
| weapon_pike_01 | weapon | weapon (pike, DES-1) | A1+ | blocked | Castilian brief §7.1 |
| icon_item_pike | icon_item | weapon_pike_01 (worn layer) | A1+ | blocked | Castilian brief §7.1 |
| fx_slash_01 | fx | skills with damage_type cut | A0 | wip | Code-built; repaint |
| tile_grassland_01 | tile | biome.grassland | A0 | wip | Code-built; repaint |
| skirt_grassland_01 | skirt | biome.grassland | A0 | wip | Code-built; repaint |

## Tint presets (cloth colours per group, ENG-13)

| Preset | Status | Source |
|---|---|---|
| Castilian | todo | Castilian brief §3 (current art: red / ochre) |
| Tagalog | blocked | Tagalog brief §3 |
| Bandit | blocked | Bandit brief §3 |

## Design briefs (DES-1b)

Templates are in `documentation/art/briefs/`. Design fills them in; art paints from them. Status is updated here when a brief comes back.

| Brief | Template | Status | Unlocks | Priority |
|---|---|---|---|---|
| Tagalog polity | `DES-1b_tagalog_visual_brief_TEMPLATE.md` | Template sent 2026-12-15; waiting on design | Tagalog Spearman; sibat, bolo, kalasag, padded armour, putong (+ icons); Tagalog preset | 1 |
| Bandits | `DES-1b_bandit_visual_brief_TEMPLATE.md` | Template sent 2026-12-15; waiting on design | Bandit Thug; club, rags, rag head cover (+ icons); bandit preset | 2 |
| Sigbin | `DES-1b_sigbin_visual_brief_TEMPLATE.md` | Template sent 2026-12-15; waiting on design | Sigbin creature rig (6 parts + rig JSON) | 3 |
| Castilian check | `DES-1b_castilian_visual_brief_TEMPLATE.md` | Template sent 2026-12-15; waiting on design | Sign-off or repaint of the 7 Castilian items (+ icons); pike; Castilian preset | 4 |
