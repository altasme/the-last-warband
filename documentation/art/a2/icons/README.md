# Castilian kit: item icons (`icon_item_*`, 128 × 128)

Rule (director, 2026-12-11): **every equippable item has two separate assets.**
1. **Worn layer:** the paper-doll layer on the 192 × 256 rig (e.g. `weapon_espada_01`).
2. **Item icon:** its own painting of the item alone, for inventory, stash, shop, loot,
   tooltips and equipment slots (`icon_item_<item>`, handoff §8).

The icon is never cropped out of the worn layer. It is generated separately, using the
worn layer as the design reference, so both show exactly the same item.

## Generation steps (one edit per item, square 1:1 output; run through the Gamelabs API)

Upload `refs/ref_<item>.png` (a crop of the original full painting, so the item is whole), paste the shared text below, then the item's line.
Model of record for icons: **Gamelabs Studio API** (GPT 6 Luna was the earlier Playground plan). Use one model for the whole set so it matches.

Shared text (paste first):
```
Hand-painted 2D game inventory icon, painterly gouache and oil brushwork, rich material textures, strong light from the upper left with pronounced contrast, muted earthy colours, crisp dark outline. The input image shows a man wearing or holding the item; take only the named item and leave the man out. Repaint that exact item: same design, shape, colours, materials and details. Show the item alone, centred, large, filling most of the square, slight three-quarter angle. No person, no body, no hands, no head. Plain flat green background. No shadow, no text, no frame.
```

| Item | Ref | Item line (paste after the shared text) |
|---|---|---|
| espada | ref_espada.png | The sword lying diagonally, point to the upper right. Remove the hand completely and paint the full dark leather grip and round pommel where the hand was. |
| arquebus | ref_arquebus.png | The matchlock arquebus lying diagonally, muzzle to the upper right. Remove the hand completely and paint the full walnut stock where the hand was. |
| rodela | ref_rodela.png | The round steel shield seen from the front, slightly turned, the whole rim visible. |
| morion | ref_morion.png | The morion helmet alone, empty, seen from the side and slightly below so its dark padded interior shows under the brim. No hair, no head, nothing hanging below the brim. |
| cabasset | ref_cabasset.png | The cabasset helmet alone, empty, seen from the side and slightly below so its dark padded interior shows under the brim. No hair, no head, nothing hanging below the brim. |
| breastplate | ref_breastplate.png | Only the steel breastplate with its attached red sleeves, empty, as if on an invisible stand, the openings for neck and arms showing the dark inside. No legs, no hose, no boots, no fists. |
| buffcoat | ref_buffcoat.png | Only the leather buff coat with its red sleeves, bandolier and belt, empty, as if on an invisible stand, the collar and sleeve openings showing the dark inside. No legs, no boots, no fists. |

Check before downloading: the item is whole (no cropped tips), no hand or body parts,
same colours as the reference. Send the 7 results back; art removes the background,
fits each to 128 × 128 and runs an icon sheet check at real slot size.

Icon names are provisional until design gives item ids (design handoff §10.3).

## Result (2026-12-15): done, `wip`
Generated through the Gamelabs API (7 credits, one try each; see `../../tool_tests/gamelabs/`),
1024 × 1024 on green, from the refs and prompts above. Sources in `painted/`, final icons in
`icons/` (made by `tools/make_icons.py`: background removal, despill, trim, fit with a 6 px
margin). `icons_check.png` shows them at 128 px, at 64 px and in a mock stash grid.
Note: the generations follow the references closely but are fresh paintings, so small
details (rivet counts, strap layout) can differ from the worn layers. They read as the same items.
