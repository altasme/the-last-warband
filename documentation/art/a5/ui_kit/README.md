# A5 early test: UI kit (2026-12-15)

Two painted material textures (Gamelabs API, 1 credit each): dark weathered wood planks and old
parchment (`source/`). `tools/make_ui_kit.py` builds the 9-slice pieces in code so the edges are
exact; each PNG has a sidecar JSON with its margins (handoff §8, §10). No text or icons baked in.

| Piece | Size | Margins (l, t, r, b) |
|---|---|---|
| `ui_panel_dark_01` | 256 × 256 | 24, 24, 24, 24 (wood frame, bevel, iron corner rivets) |
| `ui_panel_parchment_01` | 256 × 256 | 24, 24, 24, 24 (parchment inset in a thin wood frame) |
| `ui_button_01_{normal,pressed,disabled,selected}` | 192 × 128 | 28, 28, 28, 28 |
| `ui_slot_01` | 128 × 128 | 20, 20, 20, 20 (recessed slot for item icons) |

**Check:** `check_ui_kit.png`: a 1920 × 1080 mock stash screen built only by 9-slicing these pieces
(`tools/ui_check.py`), with the 7 Castilian item icons in slots and the buttons at 120 px high
(the touch minimum, ENG-12). The labels on the sheet are review text drawn by the script.

Still to come for A5: fonts (OFL, Latin Extended-A), frames and tabs, scroll bars, tooltips, and the icon sets.
