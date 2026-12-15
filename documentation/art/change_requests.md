# Art change requests

Format per `documentation/handoff/README.md`. Engineering answers in `documentation/decisions.md`.

**Status (2026-12-15)**

| CR | Subject | Status |
|---|---|---|
| CR-ART-01 | AI-assisted production | Waiting on director sign-off |
| CR-ART-02 | Head line | Superseded by CR-ART-03 |
| CR-ART-03 | Rig anchors from the approved base body | Filed; waiting on engineering's answer in `decisions.md` |

---

```
CR-ART-01
Area:      spec §1.3 (IP and originality), art production method
Ask:       Approve AI-assisted production: image-edit models (fal, Gamelabs API) edit our own
           painted base character one item at a time (master removal chain + additive edits on
           the bare base) and paint item icons from our own paintings; Claude extracts,
           clean-cuts, registers and checks the layers.
Why:       It's the only way to produce the paper-doll set inside the current budget. It must be
           approved before any of it becomes final art.
Proposal:  Allowed, with these rules: inputs are only our own guides, paintings and painted base
           (never Battle Brothers or any other game's art, never its name in prompts); every
           source image and prompt is kept in documentation/art/; store disclosure of AI use
           is handled at release. Purely AI-generated images get weak copyright protection;
           design, selection, layering and paint-over are the human contribution.
Blocking?: yes: A0 sign-off and anything after it
```

```
CR-ART-02  (superseded by CR-ART-03, which includes it)
Area:      art_handoff.md §3.1: head-top line and head centre
Ask:       Raise the unhelmeted head-top line from y = 52 to y = 42.
Why:       The approved direction calls for large, expressive heads and compact proportions.
Proposal:  See CR-ART-03.
Blocking?: see CR-ART-03
```

```
CR-ART-03
Area:      art_handoff.md §3.1 anchor table and rig_template_192x256.png (ENG-07, rig lock after A0)
Ask:       Re-base the rig anchors on the A0 painted base body (documentation/art/a0/last_test/).
Why:       A0 passed with a painted base character in the approved style. Its fists, neck
           and head don't sit on the v0 anchors. Every future body and item is made by
           editing this same base, in the same pose, so these measured points are what all
           art will share. Anchors can only move during A0.
Proposal:
           | Point                    | v0          | A0 base (proposed)                       |
           |--------------------------|-------------|------------------------------------------|
           | Canvas                   | 192 x 256   | 192 x 256 (unchanged)                    |
           | Pivot                    | (96, 232)   | (96, 232) (unchanged, between the feet)  |
           | Head-top line            | y = 52      | y = 42                                   |
           | Head centre              | (100, 72)   | (97, 64)                                 |
           | Neck point               | (98, 94)    | (100, 84)                                |
           | Main-hand grip           | (128, 152)  | (65, 137): lower fist, LEFT of canvas    |
           | Off-hand grip            | (66, 146)   | (151, 113): raised fist, RIGHT of canvas |
           | Shield placement         | centred on off-hand grip | shield centre (146, 125); its grip at the off-hand grip |
           The main hand changes sides: the weapon is held in the lower, left-of-canvas fist,
           and the shield or a two-hander's forestock sits on the raised right fist (a guard
           stance). The layer order in §3.2 is unchanged: the shield is still drawn last.
           Two-handed weapons span both grips (a stock at the main grip, a barrel or shaft
           through the off-hand grip, pointing right).
           Weapon layers include the gripping fist(s), because the hand closes differently around
           each weapon. Each weapon ships an R (skin) mask for its fist pixels (ENG-13), so the
           engine applies the body's skin tone. Art chooses neutral skin + R masks for all
           bodies, heads and weapon fists (§3.3).
           Measurements: documentation/art/a0/last_test/extract_report.txt and the layer PNGs.
           Engineering regenerates the rig template and annotated guide from this table.
Blocking?: yes: A0 lock, and every character asset after it
```
