# Asset manifest

Every equippable item has two rows: its worn layer and its `icon_item_*`.

Status: `todo` = not made yet; `wip` = delivered for testing, may be repainted under the same id; `final` = signed off. Files live in `documentation/art/…` until A0 sign-off, then in `assets/` under the same art id.

| art_id | category | used by (data id, if known) | milestone | status | notes |
|---|---|---|---|---|---|
| body_male_01 | body | all combat humans | A0 | wip | Painted base body; defines rig v1 (CR-ART-03) |
| head_01 | head | | A0 | wip | |
| head_02 | head | | A0 | wip | Repainted 2026-12-15 (a0/fixes) |
| hair_short_01 | hair | | A0 | wip | |
| beard_full_01 | beard | | A0 | wip | |
| armor_body_castilian_breastplate_01 | armor_body | armor (heavy metal body, DES-1) | A0/A2 | wip | + _mask (G/B) |
| helmet_castilian_morion_01 | helmet | armor (metal head, DES-1) | A0/A2 | wip | hides_hair. Brim cleaned 2026-12-15 (a0/fixes) |
| weapon_espada_01 | weapon | weapon (1H blade, DES-1) | A0/A2 | wip | Includes fist; R mask pending Q-ART-01. Blade repainted 2026-12-15 (a0/fixes) |
| shield_castilian_rodela_01 | shield | shield.rodela | A0/A2 | wip | Centre (146, 125) |
| armor_body_castilian_buffcoat_01 | armor_body | | A2 | wip | Arquebusier; + _mask (G sleeves). Boots fixed (source a1b) |
| helmet_castilian_cabasset_01 | helmet | | A2 | wip | hides_hair. Brim cleaned 2026-12-15 (a0/fixes) |
| weapon_arquebus_01 | weapon | weapon (arquebus, DES-1) | A2 | wip | 2H; stock in the main fist, barrel over the off fist; R mask pending |
| icon_item_espada | icon_item | weapon_espada_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons |
| icon_item_arquebus | icon_item | weapon_arquebus_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons |
| icon_item_rodela | icon_item | shield_castilian_rodela_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons |
| icon_item_morion | icon_item | helmet_castilian_morion_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons |
| icon_item_cabasset | icon_item | helmet_castilian_cabasset_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons |
| icon_item_breastplate | icon_item | armor_body_castilian_breastplate_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons |
| icon_item_buffcoat | icon_item | armor_body_castilian_buffcoat_01 (worn layer) | A2 | wip | Separate painting (Gamelabs); a2/icons |
| fx_slash_01 | fx | skills with damage_type cut | A0 | wip | Code-built; repaint |
| tile_grassland_01 | tile | biome.grassland | A0 | wip | Code-built; repaint |
| skirt_grassland_01 | skirt | biome.grassland | A0 | wip | Code-built; repaint |
